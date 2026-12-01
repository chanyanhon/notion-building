"""Run documents through a simulated pipeline and measure the result, per field, document and layout.

``simulate`` mirrors the order of the service: Lane A reads, Lane A rules run, Lane B crops read and are merged
(first non-null wins), Lane B rules run, then Lane B overrides Lane A for the override fields. The validator
(a second reader of the same bundle, run on the same hints) re-reads the page, applies the bundle's rules
and is compared with the final value: HIGH if the two agree after normalisation, LOW otherwise.

Everything is SIMULATION: effect sizes are invented.
"""

from __future__ import annotations

import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Iterable, Mapping, Sequence

from levers import Config, crop_strengths, simulated_latency, whole_page_effects
from merge import SegmentResult, fields_of_failed_crops, legacy_override_fields, merge_segments, override_fields
from rules import run_rules
from world import FIELDS, META_FIELDS, Doc, draws, read_crop, read_page

BASELINE_SEEDS = (101, 102, 103)
CANDIDATE_SEEDS = (201, 202, 203)


@dataclass
class Cell:
    """One (document, field) result of one run."""

    doc: str
    layout: str
    field: str
    truth: str | None
    ref: str | None          # what the ground truth file says
    pred: str | None
    validator: str | None
    confidence: str
    source: str              # A, or B when Lane B owns the field


@dataclass
class Run:
    """All cells of one simulated run plus its simulated latency."""

    seed: int
    config: str
    cells: list[Cell]
    latency: dict[str, float]
    failed_crops: int = 0
    notes: list[str] = field(default_factory=list)


def blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and value == "")


def same(a: Any, b: Any) -> bool:
    """Exact equality where null and empty are the same reading."""
    return (blank(a) and blank(b)) or a == b


def canonical(value: Any) -> str:
    """NFKC, case-folded, all whitespace and punctuation removed (the HIGH test and the format-only test)."""
    if blank(value):
        return ""
    text = unicodedata.normalize("NFKC", str(value)).casefold()
    return "".join(ch for ch in text if ch.isalnum())


def classify(pred: Any, ref: Any) -> str:
    """exact | empty | false_fill | format_only | wrong (a cell against its reference)."""
    if same(pred, ref):
        return "exact"
    if blank(ref):
        return "false_fill"
    if blank(pred):
        return "empty"
    if canonical(pred) == canonical(ref):
        return "format_only"
    return "wrong"


def _lane_b(cfg: Config, doc: Doc, seed: int, lane: str, allow_failures: bool) -> list[SegmentResult]:
    results: list[SegmentResult] = []
    strengths = crop_strengths(cfg)
    for crop in cfg.crops:
        failed = allow_failures and cfg.crop_fail_rate > 0 and draws(seed, doc.doc_id, "crop", crop.name)[0] < cfg.crop_fail_rate
        if failed:
            results.append(SegmentResult(crop.name, {}, "model call failed"))
            continue
        fields = read_crop(doc, lane, seed, crop.fields, crop.top, crop.bottom, cfg.margin,
                           scale=cfg.scale if lane == "B" else 1.0, strengths=strengths)
        results.append(SegmentResult(crop.name, fields))
    return results


@dataclass
class Stages:
    """Every intermediate result of one document, in the order the service produces them."""

    lane_a_raw: dict[str, Any]
    lane_a: dict[str, Any]
    segments: list[SegmentResult]
    lane_b_merged: dict[str, Any]
    lane_b: dict[str, Any]
    protected: set[str]
    final: dict[str, Any]
    validator: dict[str, Any]
    validator_b: dict[str, Any]


def process_document(cfg: Config, doc: Doc, seed: int, effects: tuple) -> Stages:
    """Lane A, Lane A rules, Lane B crops, crop merge, Lane B rules, lane merge, validator (each lane with its own rules)."""
    strengths, specific, forced = effects
    scope = list(cfg.override_fields)
    seg_map = {c.name: list(c.fields) for c in cfg.crops}
    lane_a_raw = read_page(doc, "A", seed, scale=cfg.scale, strengths=strengths, specific=specific, forced=forced)
    lane_a = run_rules(lane_a_raw, cfg.rules_a)
    final = dict(lane_a)
    validator = read_page(doc, "VA", seed, strengths=strengths, specific=specific, forced=forced)
    if cfg.validator_rules == "bundle":
        validator = run_rules(validator, cfg.rules_a)
    segs: list[SegmentResult] = []
    merged_b: dict[str, Any] = {}
    lane_b: dict[str, Any] = {}
    protected: set[str] = set()
    validator_b: dict[str, Any] = {}
    if cfg.second_lane:
        segs = _lane_b(cfg, doc, seed, "B", allow_failures=True)
        merged_b = merge_segments(segs)
        lane_b = run_rules(merged_b, cfg.rules_b)
        if cfg.merge_mode == "current":
            protected = fields_of_failed_crops(segs, seg_map, scope)
            final = override_fields(lane_a, lane_b, scope, no_clear_fields=protected)
        else:
            final = legacy_override_fields(lane_a, lane_b, scope)
        validator_b = merge_segments(_lane_b(cfg, doc, seed, "VB", allow_failures=False))
        if cfg.validator_rules == "bundle":
            validator_b = run_rules(validator_b, cfg.rules_b)
    return Stages(lane_a_raw, lane_a, segs, merged_b, lane_b, protected, final, validator, validator_b)


def simulate(cfg: Config, docs: Sequence[Doc], seed: int, include_meta: bool = False) -> Run:
    """One run of the whole set under ``cfg`` with noise seed ``seed``."""
    effects = whole_page_effects(cfg, docs)
    scope = list(cfg.override_fields)
    names = (*FIELDS, *META_FIELDS) if include_meta else FIELDS
    cells: list[Cell] = []
    failed_total = 0
    for doc in docs:
        st = process_document(cfg, doc, seed, effects)
        failed_total += sum(1 for s in st.segments if s.error)
        for name in names:
            owned = cfg.second_lane and name in scope
            reference = st.validator_b.get(name) if owned else st.validator.get(name)
            pred = st.final.get(name)
            conf = "HIGH" if canonical(pred) == canonical(reference) else "LOW"
            cells.append(Cell(doc.doc_id, doc.layout, name, doc.truth.get(name), doc.gt.get(name), pred, reference, conf,
                              "B" if owned else "A"))
    return Run(seed, cfg.name, cells, simulated_latency(cfg), failed_total)


def trace_document(cfg: Config, docs: Sequence[Doc], doc_id: str, seed: int) -> tuple[Doc, Stages]:
    """All stages of one document (what the agent reads in a trace)."""
    doc = next((d for d in docs if d.doc_id == doc_id), None)
    if doc is None:
        raise ValueError(f"unknown document {doc_id!r}")
    return doc, process_document(cfg, doc, seed, whole_page_effects(cfg, docs))


def run_repeats(cfg: Config, docs: Sequence[Doc], seeds: Sequence[int], include_meta: bool = False) -> list[Run]:
    return [simulate(cfg, docs, s, include_meta) for s in seeds]


# ----------------------------------------------------------------------------- measures

def pooled(runs: Sequence[Run]) -> list[Cell]:
    return [c for r in runs for c in r.cells]


def accuracy(cells: Iterable[Cell], against: str = "ref") -> tuple[int, int]:
    """(right, n) over the cells, against the ground truth file (ref) or the real truth."""
    right = n = 0
    for c in cells:
        n += 1
        right += same(c.pred, getattr(c, against))
    return right, n


def by_field(cells: Sequence[Cell], names: Sequence[str] = FIELDS) -> dict[str, tuple[int, int]]:
    return {f: accuracy([c for c in cells if c.field == f]) for f in names}


def by_layout(cells: Sequence[Cell]) -> dict[str, tuple[int, int]]:
    return {lay: accuracy([c for c in cells if c.layout == lay]) for lay in sorted({c.layout for c in cells})}


def by_document(cells: Sequence[Cell]) -> dict[str, tuple[int, int]]:
    return {d: accuracy([c for c in cells if c.doc == d]) for d in sorted({c.doc for c in cells})}


def blank_false_positives(cells: Iterable[Cell]) -> tuple[int, int]:
    """(cells that should be blank but are not, cells that should be blank)."""
    blank_cells = [c for c in cells if blank(c.ref)]
    return sum(1 for c in blank_cells if not blank(c.pred)), len(blank_cells)


def confidence_summary(cells: Sequence[Cell]) -> dict[str, int]:
    """LOW rows, and HIGH rows that are wrong against the ground truth file (escaped HIGH-wrong)."""
    return {"rows": len(cells), "low": sum(1 for c in cells if c.confidence == "LOW"),
            "high_wrong": sum(1 for c in cells if c.confidence == "HIGH" and not same(c.pred, c.ref))}


def crosstab(cells: Sequence[Cell], field_name: str) -> dict[str, Counter]:
    """Per layout: counts of exact / empty / wrong / format_only / false_fill for one field."""
    table: dict[str, Counter] = {}
    for c in cells:
        if c.field == field_name:
            table.setdefault(c.layout, Counter())[classify(c.pred, c.ref)] += 1
    return dict(sorted(table.items()))


def error_classes(cells: Sequence[Cell], field_name: str) -> Counter:
    return Counter(classify(c.pred, c.ref) for c in cells if c.field == field_name)


def cell_rates(runs: Sequence[Run]) -> dict[tuple[str, str], float]:
    """Pass rate of every (document, field) cell over the repeats."""
    counts: dict[tuple[str, str], list[int]] = {}
    for run in runs:
        for c in run.cells:
            counts.setdefault((c.doc, c.field), []).append(1 if same(c.pred, c.ref) else 0)
    return {k: sum(v) / len(v) for k, v in counts.items()}


def regressions(base: Sequence[Run], cand: Sequence[Run]) -> list[tuple[str, str, float, float]]:
    """Cells right in EVERY baseline repeat and wrong in EVERY candidate repeat (with one repeat: right became wrong)."""
    b, c = cell_rates(base), cell_rates(cand)
    return [(doc, name, b[(doc, name)], c[(doc, name)]) for (doc, name) in sorted(b)
            if b[(doc, name)] == 1.0 and c.get((doc, name), 1.0) == 0.0]


def improvements(base: Sequence[Run], cand: Sequence[Run]) -> list[tuple[str, str, float, float]]:
    """Cells wrong in EVERY baseline repeat and right in EVERY candidate repeat."""
    b, c = cell_rates(base), cell_rates(cand)
    return [(doc, name, b[(doc, name)], c[(doc, name)]) for (doc, name) in sorted(b)
            if b[(doc, name)] == 0.0 and c.get((doc, name), 0.0) == 1.0]


def stable_docs(docs: Sequence[Doc], field_name: str, exclude: Sequence[str] = (), seeds: Sequence[int] = BASELINE_SEEDS,
                scenario: str = "shipping_rules") -> list[str]:
    """Documents whose ``field_name`` the scenario (default: shipping rules) reads correctly in every baseline repeat."""
    from levers import get_scenario
    runs = run_repeats(get_scenario(scenario, docs), docs, seeds)
    good = None
    for run in runs:
        ok = {c.doc for c in run.cells if c.field == field_name and not blank(c.ref) and same(c.pred, c.ref)}
        good = ok if good is None else good & ok
    return [d.doc_id for d in docs if d.doc_id in (good or set()) and d.doc_id not in exclude]


def suspect_ground_truth(run: Run, field_name: str, min_rows: int = 10, share: float = 0.9) -> tuple[int, int, bool]:
    """Two independent readers agree with each other on (almost) every row and both disagree with the ground truth file.

    Returns (rows where primary and validator agree but differ from the ground truth, rows, suspect?). Run it on a
    baseline WITHOUT rules, so the agreement is the readers' own.
    """
    rows = [c for c in run.cells if c.field == field_name]
    hits = sum(1 for c in rows if canonical(c.pred) == canonical(c.validator) and not same(c.pred, c.ref)
               and not blank(c.pred))
    return hits, len(rows), len(rows) >= min_rows and hits / len(rows) >= share


def combined(by: Mapping[str, tuple[int, int]]) -> tuple[int, int]:
    return sum(r for r, _ in by.values()), sum(n for _, n in by.values())
