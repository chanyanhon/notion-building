"""A full-pipeline ARM in simulation: primary and validator read the same cells, calls cost money and time.

An arm = one profile on one set of invented documents with one noise seed (a "repeat"). It returns the rows
(per cell: both readings, correctness, HIGH/LOW), per-document latency, call counts, retries, cost and failed
roles, and a metric summary with the names the repository uses (accuracy, HIGH coverage, HIGH precision,
escaped HIGH-wrong, LOW error recall, blank false positives, latency mean and p95, retry rate).

Simplifications (SIMULATION): lane B and bbox calls cost money and time but read no cells of their own (every cell
is read by the lane A primary and validator models); a failed call (truncated or out of retries) empties ALL cells
of that role for the document; one document is processed at a time (document concurrency 1), so the process-wide
limiter and semaphore are not modelled here (``p95.py`` models them).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

import routing as R
from catalogue import Profile, get_model, profile_key
from common import nearest_rank
from pipeline_calc import DocSim, RoleCalls, resolve_profile, simulate_document
from simulate import DATA_SEED, Cell, agree, make_cells, read_all


@dataclass(frozen=True)
class ArmConfig:
    name: str
    profile: Profile
    n_docs: int = 40
    prefixes: tuple[str, ...] = R.REASONING_PREFIXES
    budgets: Mapping[str, int] | None = None
    data_seed: int = DATA_SEED


@dataclass
class ArmRun:
    config: ArmConfig
    seed: int
    cells: list[Cell]
    rows: list[dict[str, Any]]
    docs: list[DocSim]
    roles: list[RoleCalls]
    counts: dict[str, Any] = field(default_factory=dict)

    @property
    def latencies(self) -> list[float]:
        return [d.latency_s for d in self.docs]


def _acc_delta(rc: RoleCalls) -> float:
    return get_model(rc.model).profile(rc.pkey).acc_delta


def run_arm(config: ArmConfig, seed: int, repeat: int = 0) -> ArmRun:
    """One repeat of one arm."""
    cells = make_cells(config.n_docs, config.data_seed)
    roles = resolve_profile(config.profile, config.prefixes)
    by_role = {r.role: r for r in roles}
    primary, validator = by_role["primary"], by_role["validator"]
    p_read = read_all(get_model(primary.model), _acc_delta(primary), cells, seed, "primary", repeat)
    v_read = read_all(get_model(validator.model), _acc_delta(validator), cells, seed, "validator", repeat)
    docs = [simulate_document(roles, seed, d, config.budgets) for d in range(1, config.n_docs + 1)]
    lane_a_failed = {i + 1: bool(d.failed_roles & {"primary", "secondary"}) for i, d in enumerate(docs)}
    validation_failed = {i + 1: bool(d.failed_roles & {"validator", "secondary_validator"}) for i, d in enumerate(docs)}
    rows: list[dict[str, Any]] = []
    for cell, p, v in zip(cells, p_read, v_read):
        if lane_a_failed[cell.doc]:
            p = ""
        if validation_failed[cell.doc]:
            v = ""
        rows.append({"doc": cell.doc, "field": cell.field, "cls": cell.cls, "truth": cell.truth,
                     "primary": p, "validator": v, "primary_ok": p == cell.truth, "validator_ok": v == cell.truth,
                     "high": agree(p, v)})
    run = ArmRun(config, seed, cells, rows, docs, roles)
    run.counts = counts_of(run)
    return run


def counts_of(run: ArmRun) -> dict[str, Any]:
    """Raw counts of one run. Pooled over repeats by summing, then divided (never a mean of rates)."""
    rows = run.rows
    high = [r for r in rows if r["high"]]
    low = [r for r in rows if not r["high"]]
    blank = [r for r in rows if r["truth"] == ""]
    return {
        "rows": len(rows),
        "primary_correct": sum(r["primary_ok"] for r in rows),
        "validator_correct": sum(r["validator_ok"] for r in rows),
        "high": len(high),
        "low": len(low),
        "high_correct": sum(r["primary_ok"] for r in high),
        "high_wrong": sum(not r["primary_ok"] for r in high),
        "low_wrong": sum(not r["primary_ok"] for r in low),
        "wrong": sum(not r["primary_ok"] for r in rows),
        "blank_cells": len(blank),
        "blank_false_positives": sum(r["primary"] != "" for r in blank),
        "docs": len(run.docs),
        "docs_failed": sum(bool(d.failed_roles) for d in run.docs),
        "calls": sum(d.calls for d in run.docs),
        "retries": sum(d.retries for d in run.docs),
        "cost": sum(d.cost for d in run.docs),
        "latencies": list(run.latencies),
    }


def pool_counts(all_counts: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Sum counts over repeats (latencies are concatenated)."""
    pooled: dict[str, Any] = {}
    for counts in all_counts:
        for key, value in counts.items():
            if key == "latencies":
                pooled.setdefault(key, []).extend(value)
            else:
                pooled[key] = pooled.get(key, 0) + value
    return pooled


def _div(num: float, den: float) -> float:
    return num / den if den else 0.0


def summarize(counts: Mapping[str, Any]) -> dict[str, Any]:
    """Metric names follow the repository (docs/guide/metrics-and-privacy.md); the denominators are in the counts."""
    n = counts["rows"]
    lat = counts["latencies"]
    return {
        "accuracy": _div(counts["primary_correct"], n),
        "validator_accuracy": _div(counts["validator_correct"], n),
        "low_rate": _div(counts["low"], n),
        "high_coverage": _div(counts["high"], n),
        "high_precision": _div(counts["high_correct"], counts["high"]),
        "escaped_high_wrong": _div(counts["high_wrong"], n),
        "low_error_recall": _div(counts["low_wrong"], counts["wrong"]),
        "blank_false_positives": counts["blank_false_positives"],
        "blank_fp_rate": _div(counts["blank_false_positives"], counts["blank_cells"]),
        "latency_mean_s": _div(sum(lat), len(lat)),
        "latency_p95_s": nearest_rank(lat, 95),
        "cost_per_doc": _div(counts["cost"], counts["docs"]),
        "retry_rate": _div(counts["retries"], counts["calls"]),
        "failed_docs": counts["docs_failed"],
        "calls_per_doc": _div(counts["calls"], counts["docs"]),
    }


def run_repeats(config: ArmConfig, seeds: Sequence[int]) -> list[ArmRun]:
    """One arm repeated with one noise seed per repeat (repeat index = position)."""
    return [run_arm(config, seed, i) for i, seed in enumerate(seeds)]


def primary_field_count(run: ArmRun, doc: int) -> int:
    """Non-empty primary values of a document: the check that caught an arm whose primary silently failed."""
    return sum(1 for r in run.rows if r["doc"] == doc and r["primary"] != "")


def make_profile(form: str, primary: str, validator: str, secondary: str | None = None,
                 secondary_validator: str | None = None, bbox: str | None = None) -> Profile:
    """Build a Profile from specs like 'M3:low'. A second lane defaults to the same roles as lane A."""
    from catalogue import RoleSetting, get_form, parse_spec

    def role(spec: str | None) -> RoleSetting | None:
        if spec is None:
            return None
        label, effort = parse_spec(spec)
        get_model(label)
        return RoleSetting(label, effort)

    has_lane_b = get_form(form).lane_b_regions > 0
    sec = role(secondary) or (role(primary) if has_lane_b else None)
    sec_val = role(secondary_validator) or (role(validator) if has_lane_b else None)
    return Profile(form, role(primary), role(validator), sec, sec_val, role(bbox) if bbox else None)
