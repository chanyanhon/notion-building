"""Silent failures of model changes, as runnable scenarios (SIMULATION).

Each scenario reproduces a failure class that produces a RESULT (often a plausible one) instead of an error:

* ``unknown_family``   a model whose prefix is missing from the routing table falls into the default family: no effort
                       is sent, a temperature is, and the run is labelled "low" while the provider default ran;
* ``primary_outage``   the primary fails (provider strips images, or a proxy guard rejects a large payload) and the
                       pipeline carries on with empty or partial fields and an EMPTY error list; caught by a minimum
                       primary field count and by the BLOCKED rule;
* ``truncation``       the completion budget (hidden reasoning plus output) is too small for the effort: the call raises,
                       is NOT retried and the segment ends empty;
* ``retry``            3 attempts are 2 retries; what is retried and what propagates at once;
* ``stale_cache``      a candidate model never served (warm containers kept the old config): the model verdicts
                       MODEL_CONFIRMED / MIXED / OTHER_MODEL / NO_EVENTS of the repository's eKYC model check, mirrored;
* ``bbox_skip``        a prefix-table update that fixes effort for one model silently disables bbox detection when the
                       bbox model is that model (reasoning family: detection skipped, no review images).

The point of every scenario is the DETECTION: the check that turns a silent result into a visible failure.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Any, Mapping, Sequence

import routing as R
from arms import ArmConfig, ArmRun, counts_of, make_profile, run_arm, summarize
from catalogue import MODELS, RoleSetting, get_model
from common import seeded
from pipeline_calc import resolve_profile, resolve_role, simulate_call
from screening import screen_model
from simulate import make_cells

MIN_PRIMARY_FIELDS = 14   # DEMO CHOICE: of the 17 cells with a non-blank truth (the recorded check used a threshold of its own)


# ----------------------------------------------------------------------------- unknown family

def call_event(label: str, effort: str | None, prefixes: Sequence[str], role: str = "validator") -> dict[str, Any]:
    """The per-call log event of the service (fields mirrored): effort is logged ONLY for the reasoning family."""
    model = get_model(label)
    family = R.model_family(model.api_id, prefixes)
    sent = R.effective_effort(effort, "low") if family == R.FAMILY_REASONING else None
    return {"event": "llm_call_completed", "model": model.api_id, "feature_role": role, "model_family": family,
            "reasoning_effort": sent}


def effort_not_applied(events: Sequence[Mapping[str, Any]], intended_effort: str) -> list[str]:
    """Events whose model family dropped the intended effort: the probe that finds the unknown-family trap."""
    return [f"{e['model']} ({e['feature_role']}): intended effort {intended_effort!r}, logged {e['reasoning_effort']!r}, "
            f"family {e['model_family']}" for e in events if e["reasoning_effort"] != intended_effort]


def routing_audit(prefixes: Sequence[str], expect_reasoning: Sequence[str] | None = None) -> list[tuple[str, str, str, str]]:
    """(model, api id, family, verdict) for every catalogue model: a config test that would have caught the trap."""
    expect = set(expect_reasoning if expect_reasoning is not None else [m for m, v in MODELS.items() if v.reasoning_capable])
    rows = []
    for label, model in MODELS.items():
        family = R.model_family(model.api_id, prefixes)
        want = R.FAMILY_REASONING if label in expect else None
        verdict = "ok" if want is None or family == want else f"WRONG: expected {want}"
        rows.append((label, model.api_id, family, verdict))
    return rows


def unknown_family(n_docs: int = 40, repeats: int = 3) -> dict[str, Any]:
    cells = make_cells(n_docs)
    current = screen_model("M5:low", cells, repeats, prefixes=R.REASONING_PREFIXES, n_docs=n_docs)
    stale = screen_model("M5:low", cells, repeats, prefixes=R.STALE_REASONING_PREFIXES, n_docs=n_docs)
    events = [call_event("M5", "low", R.STALE_REASONING_PREFIXES)]
    return {"request_current": R.build_request(get_model("M5").api_id, "low", prefixes=R.REASONING_PREFIXES),
            "request_stale": R.build_request(get_model("M5").api_id, "low", prefixes=R.STALE_REASONING_PREFIXES),
            "current": current, "stale": stale, "events": events,
            "detections": effort_not_applied(events, "low"),
            "audit_stale": routing_audit(R.STALE_REASONING_PREFIXES)}


# ----------------------------------------------------------------------------- primary outage

def apply_outage(run: ArmRun, docs: Sequence[int], kept_fields: int = 0) -> ArmRun:
    """Empty the primary readings of ``docs`` except the first ``kept_fields`` fields (a lane B fallback keeps some).

    No error is recorded anywhere: the document still counts as succeeded.
    """
    names = [c.field for c in run.cells[:20]]
    keep = set(names[:kept_fields])
    wanted = set(docs)
    for row in run.rows:
        if row["doc"] in wanted and row["field"] not in keep:
            row["primary"] = ""
        row["primary_ok"] = row["primary"] == row["truth"]
        row["high"] = (not row["primary"] and not row["validator"]) or row["primary"] == row["validator"]
    run.counts = counts_of(run)
    return run


def primary_field_count(run: ArmRun, doc: int) -> int:
    return sum(1 for r in run.rows if r["doc"] == doc and r["primary"] != "")


def field_count_check(run: ArmRun, minimum: int = MIN_PRIMARY_FIELDS) -> list[tuple[int, int]]:
    """(document, non-empty primary fields) for every document below the minimum."""
    docs = sorted({r["doc"] for r in run.rows})
    return [(d, n) for d in docs if (n := primary_field_count(run, d)) < minimum]


def primary_outage(share: float = 0.4, kept_fields: int = 0, n_docs: int = 40, seed: int = 101) -> dict[str, Any]:
    """A healthy arm, and the same arm with the primary failing silently on a share of documents."""
    cfg = ArmConfig("outage", make_profile("form_w", "M3:low", "M1"), n_docs)
    healthy = run_arm(cfg, seed)
    sick = run_arm(cfg, seed)
    bad_docs = list(range(1, int(n_docs * share) + 1))
    apply_outage(sick, bad_docs, kept_fields)
    below = field_count_check(sick)
    return {"healthy": summarize(healthy.counts), "sick": summarize(sick.counts), "bad_docs": len(bad_docs),
            "n_docs": n_docs, "below_minimum": below, "error_list_empty": True,
            "docs_failed_reported": summarize(sick.counts)["failed_docs"],
            "status": "BLOCKED" if below else "ok"}


# ----------------------------------------------------------------------------- truncation

def truncation_rates(specs: Sequence[str], budgets: Mapping[str, int] | None, calls: int = 400) -> list[dict[str, Any]]:
    """Share of whole-page validator calls that end ``truncated`` (never retried) under the given budgets."""
    rows = []
    for spec in specs:
        label, effort = spec.split(":")
        rc = resolve_role("validator", RoleSetting(label, effort), "whole_page", 1)
        rng = seeded("trunc", spec)
        finals = Counter()
        retries = 0
        for _ in range(calls):
            call = simulate_call(rc, rng, budgets)
            finals[call.final] += 1
            retries += call.retries
        eff = rc.sent_effort or effort
        rows.append({"spec": spec, "budget": (budgets or R.BUDGETS)[eff], "reasoning_mean": rc.reasoning_mean,
                     "truncated": finals["truncated"], "calls": calls, "retries": retries})
    return rows


def truncation_effect(budgets: Mapping[str, int], n_docs: int = 40, seed: int = 101) -> dict[str, Any]:
    """An arm whose validator (M4 at high) truncates: every truncated document gets an empty validator, so every cell is LOW."""
    ok_cfg = ArmConfig("budget-ok", make_profile("form_w", "M3:low", "M4:high"), n_docs)
    bad_cfg = ArmConfig("budget-small", make_profile("form_w", "M3:low", "M4:high"), n_docs, budgets=budgets)
    ok, bad = run_arm(ok_cfg, seed), run_arm(bad_cfg, seed)
    return {"ok": summarize(ok.counts), "small": summarize(bad.counts)}


# ----------------------------------------------------------------------------- retry semantics

def retry_cases() -> list[tuple[str, list[Any]]]:
    return [("ok at once", ["ok"]),
            ("timeout, ok", ["timeout", "ok"]),
            ("timeout, timeout, ok", ["timeout", "timeout", "ok"]),
            ("timeout x3", ["timeout", "timeout", "timeout"]),
            ("server error, then ok", ["server_error", "ok"]),
            ("rate limit with Retry-After 20 s, ok", [("rate_limit", 20.0), "ok"]),
            ("bad request", ["bad_request"]),
            ("truncated output (RuntimeError)", ["truncated"]),
            ("timeout, bad request", ["timeout", "bad_request"])]


def retry_table(seed: int = 3) -> list[dict[str, Any]]:
    rows = []
    for name, outcomes in retry_cases():
        res = R.run_with_retry(outcomes, seeded("retry", seed, name))
        rows.append({"case": name, "attempts": res.attempts, "retries": res.retries, "final": res.final,
                     "immediate": res.immediate, "delays": res.delays})
    return rows


# ----------------------------------------------------------------------------- stale cache (model identity)

def summarize_model_events(events: Sequence[Mapping[str, Any]], expected_model: str) -> dict[str, Any]:
    """Mirror of the eKYC model check verdicts: counts of the model named in each event.

    MODEL_CONFIRMED only when events exist and every one names the expected model; MIXED when the expected model and
    others both appear; OTHER_MODEL when the expected model never appears; NO_EVENTS when nothing was logged.
    """
    models: Counter[str] = Counter(e["model"] for e in events if e.get("model"))
    total = sum(models.values())
    if total == 0:
        verdict = "NO_EVENTS"
    elif models.get(expected_model, 0) == total:
        verdict = "MODEL_CONFIRMED"
    elif models.get(expected_model, 0) > 0:
        verdict = "MIXED"
    else:
        verdict = "OTHER_MODEL"
    return {"expected_model": expected_model, "verdict": verdict, "primary_model_events": dict(sorted(models.items())),
            "events_total": total}


def container_events(loaded_before_deploy: int, loaded_after_deploy: int, calls_each: int = 5,
                     old: str = "M6", new: str = "M5") -> list[dict[str, Any]]:
    """Each warm container keeps the config it loaded first: containers up before the deploy serve ``old`` all window."""
    events = [{"container": f"warm-{i}", "model": old} for i in range(loaded_before_deploy) for _ in range(calls_each)]
    events += [{"container": f"cold-{i}", "model": new} for i in range(loaded_after_deploy) for _ in range(calls_each)]
    return events


def stale_cache(n_docs: int = 40) -> dict[str, Any]:
    """Four log windows, and the A/B consequence: two 'different' arms that served the same model."""
    windows = {
        "no events logged in the window": [],
        "6 warm containers, deploy ignored": container_events(6, 0),
        "4 warm + 2 cold containers": container_events(4, 2),
        "after forced cold starts": container_events(0, 6),
    }
    verdicts = {name: summarize_model_events(ev, "M5") for name, ev in windows.items()}
    # What the stale arm measured: the baseline validator M6 against a "candidate" that served M6 again.
    primary = "M3:low"
    base_cfg = ArmConfig("baseline", make_profile("form_w", primary, "M6"), n_docs)
    true_cfg = ArmConfig("true", make_profile("form_w", primary, "M5:low"), n_docs)
    base_runs = [run_arm(base_cfg, 301 + i, i) for i in range(3)]
    stale_runs = [run_arm(base_cfg, 311 + i, i) for i in range(3)]   # the candidate arm that served M6
    true_runs = [run_arm(true_cfg, 311 + i, i) for i in range(3)]
    return {"verdicts": verdicts,
            "baseline_low": [summarize(r.counts)["low_rate"] for r in base_runs],
            "stale_low": [summarize(r.counts)["low_rate"] for r in stale_runs],
            "true_low": [summarize(r.counts)["low_rate"] for r in true_runs]}


# ----------------------------------------------------------------------------- bbox skipped

def bbox_skip(form: str = "form_x") -> dict[str, Any]:
    """The same profile with bbox on M5 under the stale and the current prefix table."""
    profile = make_profile(form, "M3:low", "M1", bbox="M5:low")
    out = {}
    for name, prefixes in (("stale table (rz missing)", R.STALE_REASONING_PREFIXES), ("current table", R.REASONING_PREFIXES)):
        roles = resolve_profile(profile, prefixes)
        bbox = next(r for r in roles if r.role == "bbox")
        out[name] = {"bbox_calls": bbox.n_calls, "family": bbox.family, "notes": bbox.notes,
                     "total_calls": sum(r.n_calls for r in roles)}
    return out
