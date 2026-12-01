"""Confidence metrics: the repository formulas, on synthetic rows.

``confidence_metrics`` mirrors ``evaluate_confidence_rows`` (experiment package,
evaluation/metrics.py): same metric names, same denominators, same convention that
an undefined rate (zero denominator) is returned as 0.0. Because 0.0 can be read as
a real zero, this module also returns the list of undefined metric names under the
key ``"undefined"``; reports print those as ``n/a``.

A *scored row* is one field of one document that has a HIGH or LOW label and a
ground truth. Correctness always means exact or canonical equality of the primary
value with the ground truth (the evaluation policy), whatever comparator labelled
the row.

Denominators (N = all rows, H = HIGH rows, L = LOW rows, W = wrong rows):

* high_coverage          = H / N
* low_coverage (LOW rate) = L / N
* high_precision          = HIGH-correct / H
* escaped_high_wrong      = HIGH-wrong / N          (over ALL rows)
* low_error_recall        = LOW-wrong / W
* low_false_positive_rate = LOW-correct / L          (the false-alarm share of the review queue)
"""

from __future__ import annotations

import math
from typing import Any, Iterable, Mapping, Sequence

from confidence import SERVICE, compare_field, score_against_truth, to_text

TINY_N_DEFAULT = 30  # ILLUSTRATIVE demo choice; the repository only says "always print the count"

Row = dict[str, Any]


def score_cells(cells: Iterable[Any], mode: str = SERVICE, fuzzy_threshold: float = 85) -> list[Row]:
    """Label every cell with the comparator ``mode`` and check the primary value against truth."""
    rows: list[Row] = []
    for cell in cells:
        comparison = compare_field(cell.field, cell.primary, cell.validator, mode, fuzzy_threshold)
        exact, canonical = score_against_truth(cell.field, cell.primary, cell.truth)
        rows.append({
            "doc": cell.doc, "layout": cell.layout, "field": cell.field,
            "primary": cell.primary, "validator": cell.validator, "truth": cell.truth,
            "predicted": cell.primary,
            "confidence": comparison.confidence, "match_type": comparison.match_type,
            "fuzzy_score": comparison.fuzzy_score,
            "exact_match": exact, "canonical_match": canonical,
        })
    return rows


def ratio(numerator: int, denominator: int) -> float:
    """Division that returns 0.0 on a zero denominator (the repository convention)."""
    return numerator / denominator if denominator else 0.0


def _non_null(value: Any) -> bool:
    return to_text(value).strip() != ""


def confidence_metrics(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Aggregate HIGH/LOW confidence rows (formulas of ``evaluate_confidence_rows``)."""
    values = list(rows)
    high = [r for r in values if r["confidence"] == "HIGH"]
    low = [r for r in values if r["confidence"] == "LOW"]
    n, n_high, n_low = len(values), len(high), len(low)
    high_correct = sum(r["canonical_match"] for r in high)
    low_correct = sum(r["canonical_match"] for r in low)
    low_wrong = n_low - low_correct
    high_wrong = n_high - high_correct
    total_wrong = high_wrong + low_wrong
    high_non_null = [r for r in high if _non_null(r["predicted"])]
    high_null = [r for r in high if not _non_null(r["predicted"])]
    high_nn_correct = sum(r["canonical_match"] for r in high_non_null)
    high_null_correct = sum(r["canonical_match"] for r in high_null)
    metrics: dict[str, Any] = {
        "confidence.rows": n,
        "confidence.high_coverage": ratio(n_high, n),
        "confidence.low_coverage": ratio(n_low, n),
        "confidence.high_precision": ratio(high_correct, n_high),
        "confidence.high_precision_non_null": ratio(high_nn_correct, len(high_non_null)),
        "confidence.high_null_correctness": ratio(high_null_correct, len(high_null)),
        "confidence.escaped_high_wrong": ratio(high_wrong, n),
        "confidence.low_error_recall": ratio(low_wrong, total_wrong),
        "confidence.low_false_positive_rate": ratio(low_correct, n_low),
        "count.high_correct": high_correct,
        "count.high_wrong": high_wrong,
        "count.low_correct": low_correct,
        "count.low_wrong": low_wrong,
        "count.high_total": n_high,
        "count.low_total": n_low,
        "count.total_wrong": total_wrong,
        "count.high_non_null_total": len(high_non_null),
        "count.high_null_total": len(high_null),
    }
    undefined = []
    if n == 0:
        undefined += [k for k in metrics if k.startswith("confidence.") and k != "confidence.rows"]
    else:
        if n_high == 0:
            undefined += ["confidence.high_precision"]
        if n_low == 0:
            undefined += ["confidence.low_false_positive_rate"]
        if total_wrong == 0:
            undefined += ["confidence.low_error_recall"]
        if not high_non_null:
            undefined += ["confidence.high_precision_non_null"]
        if not high_null:
            undefined += ["confidence.high_null_correctness"]
    metrics["undefined"] = undefined
    return metrics


def summarize(rows: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Confidence metrics plus accuracy, blank/presence coverage, match types and data quality."""
    metrics = confidence_metrics(rows)
    n = len(rows)
    canonical = sum(r["canonical_match"] for r in rows)
    truth_non_null = [r for r in rows if _non_null(r["truth"])]
    truth_blank = [r for r in rows if not _non_null(r["truth"])]
    missing_prediction = sum(not _non_null(r["predicted"]) for r in truth_non_null)
    hallucinated = sum(_non_null(r["predicted"]) for r in truth_blank)
    metrics.update({
        "quality.canonical_micro": ratio(canonical, n),
        "quality.exact_micro": ratio(sum(r["exact_match"] for r in rows), n),
        "count.canonical_correct": canonical,
        "coverage.missing_prediction": ratio(missing_prediction, len(truth_non_null)),
        "coverage.hallucinated_non_null": ratio(hallucinated, len(truth_blank)),
        "count.missing_predictions": missing_prediction,
        "count.truth_non_null": len(truth_non_null),
        "count.hallucinated_non_null": hallucinated,
        "count.truth_blank": len(truth_blank),
    })
    for match_type in ("exact", "canonical", "normalized", "fuzzy", "none"):
        metrics[f"match.{match_type}"] = sum(r["match_type"] == match_type for r in rows)
    metrics.update(data_quality(rows))
    return metrics


def data_quality(rows: Sequence[Mapping[str, Any]]) -> dict[str, int]:
    """Counts that say whether the validator delivered anything.

    * ``quality.validator_missing_docs``: documents where the validator returned
      nothing for any field although the primary returned at least one value.
    * ``quality.validator_silent_cells``: cells where the validator is empty and the
      primary is not (a LOW row caused by missing validator output, not by disagreement).
    """
    by_doc: dict[str, list[Mapping[str, Any]]] = {}
    for row in rows:
        by_doc.setdefault(row["doc"], []).append(row)
    missing_docs = sum(
        1 for cells in by_doc.values()
        if any(_non_null(c["primary"]) for c in cells) and not any(_non_null(c["validator"]) for c in cells)
    )
    silent = sum(1 for r in rows if _non_null(r["primary"]) and not _non_null(r["validator"]))
    return {
        "quality.validator_missing_docs": missing_docs,
        "quality.validator_silent_cells": silent,
        "count.documents": len(by_doc),
    }


def pool_rows(runs: Sequence[Sequence[Mapping[str, Any]]]) -> list[Row]:
    """Concatenate the rows of several repeats (counts are pooled, then divided).

    Document ids are prefixed with the repeat number so that per-document data-quality
    counts do not merge documents of different repeats.
    """
    return [dict(row, doc=f"r{k}:{row['doc']}") for k, rows in enumerate(runs, 1) for row in rows]


def per_field(rows: Sequence[Mapping[str, Any]], fields: Sequence[str]) -> dict[str, dict[str, Any]]:
    """Summary per field (the form-field pair denominator the repository asks for)."""
    return {name: summarize([r for r in rows if r["field"] == name]) for name in fields}


def select(rows: Iterable[Mapping[str, Any]], **criteria: Any) -> list[Mapping[str, Any]]:
    """Rows whose columns equal every given value, e.g. ``select(rows, field="amount", layout="C")``."""
    return [r for r in rows if all(r[key] == value for key, value in criteria.items())]


def is_tiny(denominator: int, threshold: int = TINY_N_DEFAULT) -> bool:
    """Tiny-n warning flag: the denominator is below ``threshold``."""
    return denominator < threshold


def wilson_interval(successes: int, trials: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a proportion (demo addition, same formula as the repository's)."""
    if trials <= 0:
        return 0.0, 0.0
    p = successes / trials
    denom = 1 + z * z / trials
    centre = (p + z * z / (2 * trials)) / denom
    margin = z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials)) / denom
    return max(0.0, centre - margin), min(1.0, centre + margin)


def rows_from_counts(high_correct: int, high_wrong: int, low_correct: int, low_wrong: int) -> list[Row]:
    """Build abstract rows from the four outcome counts (to reproduce a hand-computed table)."""
    rows: list[Row] = []
    plan = (("HIGH", True, high_correct), ("HIGH", False, high_wrong),
            ("LOW", True, low_correct), ("LOW", False, low_wrong))
    for label, correct, count in plan:
        for i in range(count):
            rows.append({
                "doc": f"{label}-{correct}-{i}", "layout": "A", "field": "example",
                "primary": "x", "validator": "x", "truth": "x", "predicted": "x",
                "confidence": label, "match_type": "exact", "fuzzy_score": None,
                "exact_match": correct, "canonical_match": correct,
            })
    return rows
