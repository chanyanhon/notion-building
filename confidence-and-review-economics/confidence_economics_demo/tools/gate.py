"""Apply gates.json to metrics: list each gate with value, limit and PASS/FAIL.

Three gate families (see gates.json):

* condition gates  - absolute limits for a finished condition of 3 repeats. Mirrors the
                     condition-summary tool: counts are pooled over repeats, then divided.
                     Status: eligible, provisional (too few repeats) or blocked.
* candidate gates  - a candidate change against the WORST baseline run. A violation
                     smaller than the baseline spread (max minus min over baseline
                     repeats) is reported as WITHIN_NOISE, not as FAIL.
* business thresholds (ILLUSTRATIVE) - owner decisions; shown separately and labelled.

Latency, retries and failed-document gates are listed as SKIP: the demo simulates
no latency.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Sequence

from metrics import pool_rows, summarize

EPS = 1e-12

PASS, FAIL, SKIP, WITHIN_NOISE = "PASS", "FAIL", "SKIP", "WITHIN_NOISE"


@dataclass(frozen=True)
class GateResult:
    """One gate line: the value, the limit, the status and the rule that decided."""

    name: str
    value: str
    limit: str
    status: str
    rule: str
    detail: str = ""


def _pct(x: float) -> str:
    return f"{100 * x:.2f}%"


# --------------------------------------------------------------------------- condition gates

def evaluate_condition(
    runs: Sequence[Sequence[Mapping[str, Any]]],
    gates: Mapping[str, Any],
) -> tuple[list[GateResult], str]:
    """Condition gates over repeats (each repeat is a list of scored rows)."""
    g = gates["condition_gates"]
    per_run = [summarize(list(rows)) for rows in runs]
    accuracies = [s["quality.canonical_micro"] for s in per_run]
    total_rows = sum(s["confidence.rows"] for s in per_run)
    pooled = _pooled(per_run)
    results = [
        _ge("minimum_repeats", len(runs), g["required_repeats"], "need the required number of repeats"),
        _ge("mean_canonical_accuracy", pooled["accuracy"], g["min_mean_canonical_accuracy"], "pooled canonical accuracy", True),
        _ge("minimum_canonical_accuracy", min(accuracies), g["min_canonical_accuracy"], "worst single repeat", True),
        _le("canonical_accuracy_range", max(accuracies) - min(accuracies), g["max_canonical_range"], "max minus min over repeats", True),
        _ge("high_precision", pooled["high_precision"], g["min_high_precision"], "pooled HIGH-correct / HIGH rows", True),
        _le("escaped_high_wrong", pooled["escaped"], g["max_escaped_high_wrong"], "pooled HIGH-wrong / all rows", True),
        _ge("low_error_recall", pooled["recall"], g["min_low_error_recall"], "pooled LOW-wrong / all wrong rows", True),
        _le("missing_validator_output", sum(s["quality.validator_missing_docs"] for s in per_run),
            g["max_missing_validator_output"], "documents where the validator returned nothing"),
        _ge("confidence_coverage", 1.0 if total_rows else 0.0, g["min_confidence_coverage"], "rows with a label / rows scored", True),
    ]
    for name in g["not_modelled_in_this_demo"]:
        results.append(GateResult(name, "n/a", "n/a", SKIP, "not simulated in this demo"))
    modelled = [r for r in results if r.status != SKIP]
    if len(runs) < g["required_repeats"]:
        status = "provisional"
    elif all(r.status == PASS for r in modelled):
        status = "eligible"
    else:
        status = "blocked"
    return results, status


def _pooled(per_run: Sequence[Mapping[str, Any]]) -> dict[str, float]:
    n = sum(s["confidence.rows"] for s in per_run)
    high = sum(s["count.high_total"] for s in per_run)
    high_correct = sum(s["count.high_correct"] for s in per_run)
    high_wrong = sum(s["count.high_wrong"] for s in per_run)
    low_wrong = sum(s["count.low_wrong"] for s in per_run)
    wrong = sum(s["count.total_wrong"] for s in per_run)
    return {
        "accuracy": sum(s["count.canonical_correct"] for s in per_run) / n if n else 0.0,
        "high_precision": high_correct / high if high else 0.0,
        "escaped": high_wrong / n if n else 0.0,
        "recall": low_wrong / wrong if wrong else 0.0,
    }


def _ge(name: str, value: float, limit: float, rule: str, as_pct: bool = False) -> GateResult:
    fmt = _pct if as_pct else (lambda x: f"{x}")
    return GateResult(name, fmt(value), f">= {fmt(limit)}", PASS if value >= limit - EPS else FAIL, rule)


def _le(name: str, value: float, limit: float, rule: str, as_pct: bool = False) -> GateResult:
    fmt = _pct if as_pct else (lambda x: f"{x}")
    return GateResult(name, fmt(value), f"<= {fmt(limit)}", PASS if value <= limit + EPS else FAIL, rule)


# --------------------------------------------------------------------------- candidate gates

# (gate name, metric key, direction, rule text); "worst" baseline run = the lowest value
# for a higher-is-better metric, the highest value for a lower-is-better metric.
_CANDIDATE_CHECKS = (
    ("accuracy_not_lower", "quality.canonical_micro", "higher", "accuracy not lower than the worst baseline run"),
    ("high_precision_not_lower", "confidence.high_precision", "higher", "HIGH precision not lower than the worst baseline run"),
    ("escaped_high_wrong_not_higher", "confidence.escaped_high_wrong", "lower", "escaped HIGH-wrong not higher than the worst baseline run"),
    ("blank_false_positives_not_higher", "coverage.hallucinated_non_null", "lower", "values invented on blank cells not higher than the worst baseline run"),
)


def baseline_spread(baseline_runs: Sequence[Sequence[Mapping[str, Any]]], key: str) -> tuple[float, float]:
    """(min, max) of a metric over the baseline repeats: the first estimate of noise."""
    values = [summarize(list(rows))[key] for rows in baseline_runs]
    return min(values), max(values)


def evaluate_candidate(
    baseline_runs: Sequence[Sequence[Mapping[str, Any]]],
    candidate_runs: Sequence[Sequence[Mapping[str, Any]]],
    gates: Mapping[str, Any],
) -> list[GateResult]:
    """Candidate gates against the worst baseline run, with the baseline spread as noise."""
    g = gates["candidate_gates"]
    base = [summarize(list(rows)) for rows in baseline_runs]
    cand = _pooled_summary(candidate_runs)
    base_pooled = _pooled_summary(baseline_runs)
    results: list[GateResult] = []

    def judge(name: str, key: str, direction: str, ref: float, value: float, slack: float, rule: str,
              limit_text: str) -> None:
        values = [s[key] for s in base]
        spread = max(values) - min(values)
        violation = (ref - value - slack) if direction == "higher" else (value - ref - slack)
        if violation <= EPS:
            status = PASS
        elif violation <= spread + EPS and spread > 0:
            status = WITHIN_NOISE
        else:
            status = FAIL
        detail = f"violation {100 * max(violation, 0):.2f} pts, baseline spread {100 * spread:.2f} pts"
        results.append(GateResult(name, _pct(value), limit_text, status, rule, detail))

    for name, key, direction, rule in _CANDIDATE_CHECKS:
        values = [s[key] for s in base]
        ref = min(values) if direction == "higher" else max(values)
        sign = ">=" if direction == "higher" else "<="
        judge(name, key, direction, ref, cand[key], 0.0, rule, f"{sign} {_pct(ref)} (worst baseline)")
    values = [s["confidence.high_coverage"] for s in base]
    ref = min(values)
    judge("high_coverage_drop", "confidence.high_coverage", "higher", ref, cand["confidence.high_coverage"],
          g["max_high_coverage_drop"], f"HIGH coverage drop at most {100 * g['max_high_coverage_drop']:.0f} points vs the worst baseline run",
          f">= {_pct(ref - g['max_high_coverage_drop'])} (worst baseline - {100 * g['max_high_coverage_drop']:.0f} pts)")
    judge("overall_delta", "quality.canonical_micro", "higher", base_pooled["quality.canonical_micro"],
          cand["quality.canonical_micro"], -g["min_overall_delta"],
          f"overall accuracy delta at least {100 * g['min_overall_delta']:.1f} points vs the pooled baseline",
          f">= {_pct(base_pooled['quality.canonical_micro'] + g['min_overall_delta'])} (pooled baseline {100 * g['min_overall_delta']:.1f} pts)")
    for name in g["not_modelled_in_this_demo"]:
        results.append(GateResult(name, "n/a", "n/a", SKIP, "not simulated in this demo"))
    return results


def _pooled_summary(runs: Sequence[Sequence[Mapping[str, Any]]]) -> dict[str, Any]:
    return summarize(pool_rows(runs))


# --------------------------------------------------------------------------- business thresholds

def evaluate_business(
    overall: Mapping[str, Any],
    by_field: Mapping[str, Mapping[str, Any]],
    gates: Mapping[str, Any],
) -> list[GateResult]:
    """ILLUSTRATIVE business thresholds: form-wide limits and the per-field LOW limit."""
    t = gates["business_thresholds_ILLUSTRATIVE"]
    results = [
        _le("low_rate_form_wide (ILLUSTRATIVE)", overall["confidence.low_coverage"], t["max_low_rate_form_wide"],
            "LOW rows / all rows of the form", True),
        _le("escaped_high_wrong_form_wide (ILLUSTRATIVE)", overall["confidence.escaped_high_wrong"],
            t["max_escaped_high_wrong_form_wide"], "HIGH-wrong rows / all rows of the form", True),
    ]
    eligible = {f: s for f, s in by_field.items() if s["confidence.rows"] >= t["min_rows_for_per_field_check"]}
    if eligible:
        worst_field = max(eligible, key=lambda f: eligible[f]["confidence.low_coverage"])
        worst = eligible[worst_field]
        status = PASS if worst["confidence.low_coverage"] <= t["max_low_rate_per_field"] + EPS else FAIL
        failing = sorted(f for f, s in eligible.items() if s["confidence.low_coverage"] > t["max_low_rate_per_field"] + EPS)
        value = f"{_pct(worst['confidence.low_coverage'])} ({worst_field}, {worst['count.low_total']}/{worst['confidence.rows']} rows)"
        rule = "LOW rows / field rows, per field" + (f"; failing: {', '.join(failing)}" if failing else "")
        results.append(GateResult("low_rate_per_field (ILLUSTRATIVE)", value, f"<= {_pct(t['max_low_rate_per_field'])}", status, rule))
    return results


def overall_status(results: Sequence[GateResult]) -> str:
    """PASS when no modelled gate failed, FAIL otherwise (SKIP lines never decide)."""
    return FAIL if any(r.status == FAIL for r in results) else PASS
