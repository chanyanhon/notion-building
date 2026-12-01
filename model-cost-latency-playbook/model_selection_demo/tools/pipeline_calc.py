"""Calls per document, cost and latency of a profile with lanes (SIMULATION).

The call-count model mirrors the derived formula of the playbook (page 6), read from the service code:

    calls per document = primary + secondary (lane B) + validator + secondary validator + bbox  (+ retries)

* primary calls: whole-document profile = one call per page; segmented profile = one call per region (per page);
* a lane's validator runs the same bundle, so it makes as many calls as that lane's extraction;
* bbox detection: one call per review segment (2 for a scan reviewed in halves, else 1 per page), started
  speculatively whether or not a LOW cell appears; skipped silently when the bbox model is in the reasoning family;
* retries: up to 2 extra attempts per call (3 attempts in total); a retried call is billed once here (ILLUSTRATIVE).

Latency: the lanes and the validators overlap (the executor starts the validator look-ahead while extraction runs),
so the document waits for the SLOWEST path, not the sum. Calls inside one path run in batches of ``segment_batch``
(default 4). This module ignores the process-wide limiter and semaphore: ``p95.py`` adds them.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Mapping, Sequence

import routing as R
from catalogue import (KIND_LATENCY_FACTOR, KIND_TOKENS, FormTemplate, Model, Profile, RoleSetting, call_cost,
                       get_form, get_model, profile_key)
from common import nearest_rank, seeded

ROLES = ("primary", "secondary", "validator", "secondary_validator", "bbox")
COMPARE_OVERHEAD_S = 0.2     # SIMULATION: comparison and merge after the slowest path
TRANSIENT_FAIL_S = 3.0       # SIMULATION: time lost by a failed (5xx / connection) attempt


@dataclass(frozen=True)
class RoleCalls:
    """A role resolved against the routing table: what it calls, how often, at what price and speed."""

    role: str
    model: str
    family: str
    sent_effort: str | None
    pkey: str
    kind: str
    n_calls: int
    cost_per_call: float
    lat_mean: float
    lat_sd: float
    reasoning_mean: int
    reasoning_sd: int
    transient_rate: float
    notes: tuple[str, ...] = ()

    @property
    def cost(self) -> float:
        return self.n_calls * self.cost_per_call


def lognormal(rng, mean: float, sd: float) -> float:
    """Lognormal draw with the given mean and standard deviation (not the parameters of the log)."""
    if mean <= 0:
        return 0.0
    sigma2 = math.log(1.0 + (sd / mean) ** 2)
    return rng.lognormvariate(math.log(mean) - sigma2 / 2.0, math.sqrt(sigma2))


def expected_attempts(p: float, max_attempts: int = R.DEFAULT_MAX_ATTEMPTS) -> float:
    """Expected attempts per call when each attempt fails (transiently) with probability ``p``: 1 + p + p^2 for 3 attempts."""
    return sum(p ** k for k in range(max_attempts))


def lane_kinds(form: FormTemplate) -> tuple[str, str]:
    """Call kind of lane A and lane B for this form."""
    return ("whole_page" if form.lane_a_regions == 0 else "region"), "region"


def call_counts(form: FormTemplate, has_secondary: bool, has_bbox: bool, bbox_family_ok: bool = True) -> dict[str, int]:
    """Calls per role for one document (no retries). The formula printed by ``calc``."""
    primary = form.pages * max(1, form.lane_a_regions)
    secondary = form.pages * form.lane_b_regions if has_secondary else 0
    bbox = form.pages * form.bbox_per_page if has_bbox and bbox_family_ok else 0
    return {"primary": primary, "secondary": secondary, "validator": primary,
            "secondary_validator": secondary, "bbox": bbox}


def resolve_role(role: str, setting: RoleSetting, kind: str, n_calls: int,
                 prefixes: Sequence[str] = R.REASONING_PREFIXES) -> RoleCalls:
    """Resolve a role setting against the routing table. The family decides whether an effort is sent."""
    model = get_model(setting.model)
    family = R.model_family(model.api_id, prefixes)
    reasoning = family == R.FAMILY_REASONING
    effort = R.effective_effort(setting.effort, "low") if reasoning else None
    key = profile_key(model, effort, reasoning)
    profile = model.profile(key)
    notes: list[str] = []
    if setting.effort and not reasoning:
        notes.append(f"effort {setting.effort!r} is NOT sent: {model.label} routes to the {family} family "
                     f"(provider default behaviour, profile {key!r})")
    if reasoning and not model.reasoning_capable:
        notes.append("reasoning route for a model without an effort setting")
    factor = KIND_LATENCY_FACTOR[kind]
    return RoleCalls(role, model.label, family, effort, key, kind, n_calls, call_cost(model, kind, profile),
                     profile.lat_mean * factor, profile.lat_sd * factor, profile.reasoning_tokens,
                     profile.reasoning_sd, model.transient_rate, tuple(notes))


def resolve_profile(profile: Profile, prefixes: Sequence[str] = R.REASONING_PREFIXES) -> list[RoleCalls]:
    """All roles of a profile with call counts. Roles without a setting make no calls."""
    form = get_form(profile.form)
    kind_a, kind_b = lane_kinds(form)
    has_secondary = profile.secondary is not None and form.lane_b_regions > 0
    bbox_setting = profile.bbox if profile.llm_bbox_detection else None
    bbox_reasoning = bool(bbox_setting) and R.model_family(get_model(bbox_setting.model).api_id,
                                                           prefixes) == R.FAMILY_REASONING
    counts = call_counts(form, has_secondary, bbox_setting is not None, bbox_family_ok=not bbox_reasoning)
    out = [resolve_role("primary", profile.primary, kind_a, counts["primary"], prefixes),
           resolve_role("validator", profile.validator, kind_a, counts["validator"], prefixes)]
    if has_secondary:
        out.append(resolve_role("secondary", profile.secondary, kind_b, counts["secondary"], prefixes))
        sv = profile.secondary_validator or profile.validator
        out.append(resolve_role("secondary_validator", sv, kind_b, counts["secondary_validator"], prefixes))
    if bbox_setting is not None:
        role = resolve_role("bbox", bbox_setting, "bbox", counts["bbox"], prefixes)
        if bbox_reasoning:
            role = RoleCalls(**{**role.__dict__, "n_calls": 0,
                                "notes": role.notes + ("bbox model is in the reasoning family: detection is SKIPPED "
                                                       "silently, no review images",)})
        out.append(role)
    return out


# ------------------------------------------------------------------ one simulated call and one document

@dataclass(frozen=True)
class CallSim:
    latency_s: float
    attempts: int
    retries: int
    final: str            # 'ok', 'truncated', or the last transient error kind
    billed: bool          # tokens were produced (success or truncation)

    @property
    def ok(self) -> bool:
        return self.final == "ok"


def simulate_call(rc: RoleCalls, rng, budgets: Mapping[str, int] | None = None) -> CallSim:
    """One call through the service rules: truncation check, then the retry loop with transient errors.

    Truncation is mechanical: hidden reasoning tokens plus output tokens above the budget of the effort mean
    ``finish_reason == length``, which raises a RuntimeError that is NOT retried (the segment ends empty).
    """
    call_latency = lognormal(rng, rc.lat_mean, rc.lat_sd)
    if rc.family == R.FAMILY_REASONING and rc.sent_effort:
        budget = (budgets or R.BUDGETS).get(rc.sent_effort, R.DEFAULT_BUDGET)
        reasoning = lognormal(rng, rc.reasoning_mean, rc.reasoning_sd)
        if reasoning + KIND_TOKENS[rc.kind][1] > budget:
            return CallSim(call_latency, 1, 0, "truncated", True)
    outcomes: list[str] = []
    for _ in range(R.DEFAULT_MAX_ATTEMPTS):
        failed = rng.random() < rc.transient_rate
        outcomes.append(rng.choice(("timeout", "server_error")) if failed else "ok")
        if not failed:
            break
    result = R.run_with_retry(outcomes, rng)
    waited = (result.attempts - 1 if result.ok else result.attempts) * TRANSIENT_FAIL_S + result.backoff_total_s
    return CallSim(waited + (call_latency if result.ok else 0.0), result.attempts, result.retries, result.final,
                   result.ok)


def path_latency(call_latencies: Sequence[float], batch: int = R.DEFAULT_SEGMENT_BATCH) -> float:
    """Calls of one path run in batches of ``batch``: the path takes the sum of the batch maxima."""
    return sum(max(call_latencies[i:i + batch]) for i in range(0, len(call_latencies), batch)) if call_latencies else 0.0


@dataclass
class DocSim:
    latency_s: float
    latency_serial_s: float
    calls: int = 0
    retries: int = 0
    cost: float = 0.0
    failed_roles: set[str] = field(default_factory=set)
    final_by_role: dict[str, list[str]] = field(default_factory=dict)


def simulate_document(roles: Sequence[RoleCalls], seed: int, doc: int,
                      budgets: Mapping[str, int] | None = None) -> DocSim:
    """One document: draw every call, build the five paths, take the slowest (overlap) or the sum (serial)."""
    paths: dict[str, float] = {}
    sim = DocSim(0.0, 0.0)
    for rc in roles:
        rng = seeded("doc", seed, doc, rc.role, rc.model, rc.pkey)
        latencies = []
        for _ in range(rc.n_calls):
            call = simulate_call(rc, rng, budgets)
            latencies.append(call.latency_s)
            sim.calls += 1
            sim.retries += call.retries
            if call.billed:
                sim.cost += rc.cost_per_call
            sim.final_by_role.setdefault(rc.role, []).append(call.final)
            if not call.ok:
                sim.failed_roles.add(rc.role)
        paths[rc.role] = path_latency(latencies)
    extraction = max(paths.get("primary", 0.0), paths.get("secondary", 0.0))
    validation = max(paths.get("validator", 0.0), paths.get("secondary_validator", 0.0))
    sim.latency_s = max(paths.values(), default=0.0) + COMPARE_OVERHEAD_S
    sim.latency_serial_s = extraction + validation + paths.get("bbox", 0.0) + COMPARE_OVERHEAD_S
    return sim


# ------------------------------------------------------------------ expectation over many documents

@dataclass(frozen=True)
class Expectation:
    roles: tuple[RoleCalls, ...]
    calls: int
    attempts_expected: float
    cost_per_doc: float
    latency_mean: float
    latency_p95: float
    serial_mean: float
    serial_p95: float
    docs_per_minute_ceiling: float


def expectation(profile: Profile, prefixes: Sequence[str] = R.REASONING_PREFIXES, n_docs: int = 600,
                seed: int = 1, rpm: float = R.DEFAULT_RATE_LIMIT_RPM) -> Expectation:
    """Calls, expected attempts, cost and latency of a profile, by Monte-Carlo over ``n_docs`` simulated documents."""
    roles = tuple(resolve_profile(profile, prefixes))
    docs = [simulate_document(roles, seed, d) for d in range(1, n_docs + 1)]
    calls = sum(r.n_calls for r in roles)
    attempts = sum(r.n_calls * expected_attempts(r.transient_rate) for r in roles)
    lat = [d.latency_s for d in docs]
    ser = [d.latency_serial_s for d in docs]
    ceiling = (rpm / attempts) if attempts else float("inf")
    return Expectation(roles, calls, attempts, sum(d.cost for d in docs) / n_docs, sum(lat) / n_docs,
                       nearest_rank(lat, 95), sum(ser) / n_docs, nearest_rank(ser, 95), ceiling)
