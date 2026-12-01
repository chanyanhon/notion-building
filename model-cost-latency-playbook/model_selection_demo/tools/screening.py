"""Validator-only screening with stability over repeats (SIMULATION).

The cheapest rung of the evaluation ladder: run only the validator call (no primary, no confidence step) on frozen
documents, several repeats, and score the readings against ground truth. It measures accuracy, how many cells
change between repeats (self-inconsistency), retries, latency and an ILLUSTRATIVE cost, per model and effort.

This is a method, not a repository tool: the real screening scripts were scratch files, and the only committed
tool of the ladder is the pairing analysis (``pairing.py``). Screening ranks candidates; it does not approve them.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Mapping, Sequence

import routing as R
from catalogue import CLASSES, FIELDS_PER_CLASS, RoleSetting, get_model, parse_spec
from common import nearest_rank, seeded
from pipeline_calc import resolve_role, simulate_call
from simulate import Cell, make_cells, read_all

SCREEN_SEED = 31
# ILLUSTRATIVE decision rule shape (a recorded rule used one such threshold; the number here is a demo choice).
EFFORT_RULE_MIN_ACCURACY = 0.96
DEFAULT_SPECS = ("M1", "M2:low", "M3:low", "M4:low", "M5:low", "M6")


@dataclass
class ScreenRow:
    spec: str
    label: str
    effort_sent: str | None
    pkey: str
    repeats: int
    cells: int
    accuracy: float
    majority_accuracy: float
    inconsistent: int
    class_accuracy: Mapping[str, float]
    calls: int
    retries: int
    failed_calls: int
    lat_mean_s: float
    lat_p95_s: float
    cost_per_1k_docs: float
    notes: tuple[str, ...]


def screen_model(spec: str, cells: Sequence[Cell], repeats: int, seed: int = SCREEN_SEED,
                 prefixes: Sequence[str] = R.REASONING_PREFIXES, n_docs: int | None = None) -> ScreenRow:
    """Screen one model (and effort) for ``repeats`` repeats on the given cells."""
    label, effort = parse_spec(spec)
    model = get_model(label)
    docs = n_docs or max(c.doc for c in cells)
    rc = resolve_role("validator", RoleSetting(label, effort), "whole_page", 1, prefixes)
    delta = model.profile(rc.pkey).acc_delta
    readings: list[list[str]] = []
    latencies: list[float] = []
    retries = failed = calls = 0
    for repeat in range(repeats):
        values = read_all(model, delta, cells, seed, "validator", repeat)
        rng_doc = {}
        for doc in range(1, docs + 1):
            rng = rng_doc.setdefault(doc, seeded("screen-call", seed, repeat, doc, spec))
            call = simulate_call(rc, rng)
            calls += 1
            retries += call.retries
            latencies.append(call.latency_s)
            if not call.ok:
                failed += 1
                for i, c in enumerate(cells):
                    if c.doc == doc:
                        values[i] = ""
        readings.append(values)
    total = len(cells) * repeats
    correct = sum(v == c.truth for vals in readings for v, c in zip(vals, cells))
    inconsistent = majority_ok = 0
    class_ok = Counter()
    for i, cell in enumerate(cells):
        seen = [vals[i] for vals in readings]
        if len(set(seen)) > 1:
            inconsistent += 1
        top = Counter(seen).most_common(1)[0][0]
        majority_ok += top == cell.truth
        class_ok[cell.cls] += sum(v == cell.truth for v in seen)
    per_class_total = {c: sum(1 for x in cells if x.cls == c) * repeats for c in CLASSES}
    return ScreenRow(spec, label, rc.sent_effort, rc.pkey, repeats, len(cells), correct / total,
                     majority_ok / len(cells), inconsistent,
                     {c: class_ok[c] / per_class_total[c] for c in CLASSES}, calls, retries, failed,
                     sum(latencies) / len(latencies), nearest_rank(latencies, 95), rc.cost_per_call * 1000, rc.notes)


def screen_all(specs: Sequence[str], n_docs: int, repeats: int, repeats_for: Mapping[str, int] | None = None,
               prefixes: Sequence[str] = R.REASONING_PREFIXES) -> list[ScreenRow]:
    """Screen several candidates; ``repeats_for`` lets an expensive model run fewer repeats (as the recorded study did)."""
    cells = make_cells(n_docs)
    rows = []
    for spec in specs:
        label, _ = parse_spec(spec)
        rows.append(screen_model(spec, cells, (repeats_for or {}).get(label, repeats), prefixes=prefixes, n_docs=n_docs))
    return rows


def screen_effort(label: str, n_docs: int, repeats: int,
                  prefixes: Sequence[str] = R.REASONING_PREFIXES) -> list[ScreenRow]:
    """The same model at low, medium, high and with NO effort sent (provider default), for the effort decision."""
    model = get_model(label)
    cells = make_cells(n_docs)
    if not model.reasoning_capable:
        return [screen_model(label, cells, repeats, prefixes=prefixes, n_docs=n_docs)]
    rows = [screen_model(f"{label}:{e}", cells, repeats, prefixes=prefixes, n_docs=n_docs) for e in R.VALID_EFFORTS]
    # No effort on the wire = the model is reached through a non-reasoning route (stale table): provider default.
    rows.append(screen_model(label, cells, repeats, prefixes=tuple(p for p in prefixes if not model.api_id.startswith(p)),
                             n_docs=n_docs))
    return rows


def effort_rule(rows: Sequence[ScreenRow], minimum: float = EFFORT_RULE_MIN_ACCURACY) -> str:
    """ILLUSTRATIVE rule: use low if validator-only accuracy at low is at least ``minimum``, else ask the owner."""
    low = next((r for r in rows if r.effort_sent == "low"), None)
    if low is None:
        return "no reasoning effort for this model: the rule does not apply"
    verdict = "use low" if low.accuracy >= minimum else "ask the owner (medium may be worth testing)"
    return (f"rule (ILLUSTRATIVE threshold {100 * minimum:.1f}%): accuracy at low {100 * low.accuracy:.1f}% -> {verdict}")


def layout_note() -> str:
    return "cells per document: " + ", ".join(f"{c} {FIELDS_PER_CLASS[c]}" for c in CLASSES)
