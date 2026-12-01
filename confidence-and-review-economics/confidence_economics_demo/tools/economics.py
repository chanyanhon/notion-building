"""Review workload and risk model (ILLUSTRATIVE parameters, repository formulas).

The repository measures rates. It does not know the minutes a reviewer needs or the
cost of a wrong value reaching the consumer: those come from the business owner and
live in ``economics_params.json``, every one labelled illustrative and fictional.

Let N be the confidence rows per period.

    review rows        = N x LOW rate
    review hours       = review rows x m / 60                     (m = minutes per reviewed cell)
    review cost        = review hours x h                         (h = cost of a reviewer hour)
    silent wrong       = N x escaped HIGH-wrong rate              (rate over ALL rows)
    residual wrong     = N x LOW-wrong rate x (1 - q)             (q = share a reviewer fixes)
    downstream cost    = (silent + residual) x c                  (c = cost of one wrong value)
    total              = review cost + downstream cost
    reviewers needed   = review hours / productive hours per reviewer

Break-even between a lenient option A and a strict option B (B reviews more and lets
fewer wrong values through):

    cost per wrong value  c* = extra review cost of B / wrong values B avoids
    minutes per cell      m* = wrong avoided x c x 60 / (extra review rows x h)
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

TIE_TOLERANCE = 1e-6


def rows_per_period(params: Mapping[str, Any]) -> float:
    """Confidence rows per period = weeks x documents per week x fields per document."""
    return params["weeks_per_period"] * params["documents_per_week"] * params["fields_per_document"]


def workload_and_risk(
    rates: Mapping[str, float],
    params: Mapping[str, Any],
    n_rows: float | None = None,
) -> dict[str, float | bool]:
    """Workload and risk for one option.

    ``rates`` has ``low_rate`` and ``escaped_high_wrong_rate`` (both over all rows) and
    optionally ``low_wrong_rate`` (LOW-wrong rows over all rows) for the residual term.
    """
    n = rows_per_period(params) if n_rows is None else n_rows
    review_rows = n * rates["low_rate"]
    review_hours = review_rows * params["minutes_per_reviewed_cell"] / 60
    review_cost = review_hours * params["cost_per_reviewer_hour"]
    silent = n * rates["escaped_high_wrong_rate"]
    residual = n * rates.get("low_wrong_rate", 0.0) * (1 - params["share_of_wrong_fixed_by_reviewer"])
    downstream = (silent + residual) * params["cost_per_wrong_value"]
    reviewers = review_hours / params["productive_hours_per_reviewer"]
    return {
        "n_rows": n,
        "review_rows": review_rows,
        "review_hours": review_hours,
        "reviewers_needed": reviewers,
        "feasible": reviewers <= params["reviewers_available"] + 1e-9,
        "review_cost": review_cost,
        "silent_wrong": silent,
        "residual_wrong": residual,
        "downstream_cost": downstream,
        "total_cost": review_cost + downstream,
    }


def wrong_values(result: Mapping[str, float | bool]) -> float:
    """Wrong values reaching the consumer: silent plus residual after review."""
    return float(result["silent_wrong"]) + float(result["residual_wrong"])


def break_even_cost_per_wrong(a: Mapping[str, Any], b: Mapping[str, Any]) -> float | None:
    """Cost of one wrong value at which strict option B and lenient option A cost the same.

    ``a`` and ``b`` are ``workload_and_risk`` results. Returns None when B avoids no
    wrong values (there is nothing to trade the extra review against).
    """
    avoided = wrong_values(a) - wrong_values(b)
    if avoided <= TIE_TOLERANCE:
        return None
    return (float(b["review_cost"]) - float(a["review_cost"])) / avoided


def break_even_minutes(a: Mapping[str, Any], b: Mapping[str, Any], params: Mapping[str, Any]) -> float | None:
    """Minutes per reviewed cell at which A and B cost the same (None if no trade-off exists)."""
    avoided = wrong_values(a) - wrong_values(b)
    extra_rows = float(b["review_rows"]) - float(a["review_rows"])
    if avoided <= TIE_TOLERANCE or extra_rows <= TIE_TOLERANCE:
        return None
    return avoided * params["cost_per_wrong_value"] * 60 / (extra_rows * params["cost_per_reviewer_hour"])


def cheaper(total_a: float, total_b: float) -> str:
    """Words for which option is cheaper (A lenient, B strict)."""
    diff = total_a - total_b
    if abs(diff) <= TIE_TOLERANCE:
        return "tie (break-even)"
    return f"B by {diff:,.0f}" if diff > 0 else f"A by {-diff:,.0f}"


def sensitivity(
    rates_a: Mapping[str, float],
    rates_b: Mapping[str, float],
    params: Mapping[str, Any],
    axis: str,
    values: Sequence[float],
) -> list[dict[str, Any]]:
    """Totals of A and B while one parameter (``axis``) takes each value in ``values``."""
    rows = []
    for value in values:
        varied = dict(params, **{axis: value})
        total_a = workload_and_risk(rates_a, varied)["total_cost"]
        total_b = workload_and_risk(rates_b, varied)["total_cost"]
        rows.append({"value": value, "total_a": total_a, "total_b": total_b, "cheaper": cheaper(total_a, total_b)})
    return rows


def rates_from_summary(summary: Mapping[str, Any]) -> dict[str, float]:
    """Rates for the model from a ``metrics.summarize`` result (counts pooled by the caller)."""
    n = summary["confidence.rows"]
    return {
        "low_rate": summary["confidence.low_coverage"],
        "escaped_high_wrong_rate": summary["confidence.escaped_high_wrong"],
        "low_wrong_rate": summary["count.low_wrong"] / n if n else 0.0,
    }
