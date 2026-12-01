"""Gates against the worst baseline run, a four-axis scorecard and a Pareto view (SIMULATION).

Candidate gates mirror the repository list (docs/guide/metrics-and-privacy.md, BU Bugfix agent phase 2): against the
WORST baseline run, target recall not lost (not modelled), blank false positives not higher, accuracy and HIGH
precision not lower, HIGH coverage drop at most 2 points, overall delta at least -0.2 points, escaped HIGH-wrong not
higher, regressions within noise, p95 at most +25 percent, retries at most 5 percent, no failed documents.

Two things are DEMO CHOICES and are labelled so: the cost gate (the repository has no price per document and no cost
gate) and the definitions of "retry rate" and "failed document" (the repository does not define them).

A violation no larger than the spread of the baseline repeats is WITHIN_NOISE, not FAIL: one baseline repeat cannot
tell a regression from noise.

Four axes: accuracy, stability, latency, cost. A candidate is DOMINATED when another candidate is at least as good on
all four axes and strictly better on one. A gate pass and the Pareto front answer different questions: the gates say
"is this change safe against the baseline", the front says "is anything clearly better than this one".
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Sequence

from arms import ArmConfig, make_profile, pool_counts, run_repeats, summarize
from common import load_gates, pct
from screening import screen_model
from simulate import make_cells

PASS, FAIL, WITHIN_NOISE, SKIP = "PASS", "FAIL", "WITHIN_NOISE", "SKIP"
EPS = 1e-12
BASELINE_SEED_START = load_gates()["ab_settings"]["baseline_seed_start"]
CANDIDATE_SEED_START = load_gates()["ab_settings"]["candidate_seed_start"]


@dataclass(frozen=True)
class GateResult:
    name: str
    value: str
    limit: str
    status: str
    rule: str
    origin: str = "VERIFIED"
    detail: str = ""


def seeds_for(start: int, repeats: int) -> list[int]:
    return list(range(start, start + repeats))


def _judge(name: str, rule: str, values: Sequence[float], candidate: float, direction: str, slack: float,
           fmt, origin: str = "VERIFIED", ref_override: float | None = None) -> GateResult:
    """Compare ``candidate`` with the WORST baseline repeat (min if higher is better, max if lower is better)."""
    ref = ref_override if ref_override is not None else (min(values) if direction == "higher" else max(values))
    spread = max(values) - min(values)
    violation = (ref - candidate - slack) if direction == "higher" else (candidate - ref - slack)
    if violation <= EPS:
        status = PASS
    elif violation <= spread + EPS and spread > 0:
        status = WITHIN_NOISE
    else:
        status = FAIL
    limit = (ref - slack) if direction == "higher" else (ref + slack)
    sign = ">=" if direction == "higher" else "<="
    return GateResult(name, fmt(candidate), f"{sign} {fmt(limit)}", status, rule, origin,
                      f"violation {fmt(max(violation, 0.0))}, baseline spread {fmt(spread)}")


def evaluate_gates(base_summaries: Sequence[Mapping[str, Any]], base_pooled: Mapping[str, Any],
                   cand_pooled: Mapping[str, Any], gates: Mapping[str, Any] | None = None) -> list[GateResult]:
    """All gates for one candidate. ``base_summaries`` are the per-repeat baseline summaries; the pooled
    candidate and the pooled baseline are summaries of summed counts."""
    g = gates or load_gates()
    cg, dc = g["candidate_gates"], g["demo_choices"]

    def col(key: str) -> list[float]:
        return [s[key] for s in base_summaries]

    pc = lambda x: pct(x)  # noqa: E731
    sec = lambda x: f"{x:.1f} s"  # noqa: E731
    money = lambda x: f"{x:.4f}"  # noqa: E731
    out = [
        _judge("accuracy_not_lower", "accuracy not lower than the worst baseline run", col("accuracy"),
               cand_pooled["accuracy"], "higher", dc["accuracy_epsilon"], pc),
        _judge("high_precision_not_lower", "HIGH precision not lower than the worst baseline run",
               col("high_precision"), cand_pooled["high_precision"], "higher", 0.0, pc),
        _judge("escaped_high_wrong_not_higher", "escaped HIGH-wrong (of all rows) not higher than the worst baseline run",
               col("escaped_high_wrong"), cand_pooled["escaped_high_wrong"], "lower", 0.0, pc),
        _judge("blank_false_positives_not_higher", "values written into blank cells not higher than the worst baseline run",
               [s["blank_fp_rate"] for s in base_summaries], cand_pooled["blank_fp_rate"], "lower", 0.0, pc),
        _judge("high_coverage_drop", f"HIGH coverage drop at most {100 * cg['max_high_coverage_drop']:.0f} points "
               "vs the worst baseline run", col("high_coverage"), cand_pooled["high_coverage"], "higher",
               cg["max_high_coverage_drop"], pc),
        _judge("overall_delta", f"overall accuracy delta at least {100 * cg['min_overall_delta']:.1f} points vs the "
               "pooled baseline", [base_pooled["accuracy"]], cand_pooled["accuracy"], "higher",
               -cg["min_overall_delta"], pc),
    ]
    # regressions within noise is the WITHIN_NOISE status of the gates above; p95 needs a relative slack
    p95_values = col("latency_p95_s")
    p95_ref = max(p95_values)
    out.append(_judge("p95_increase", f"p95 at most +{100 * cg['max_p95_increase']:.0f} percent vs the worst baseline run",
                      p95_values, cand_pooled["latency_p95_s"], "lower", cg["max_p95_increase"] * p95_ref, sec))
    retry = cand_pooled["retry_rate"]
    out.append(GateResult("retry_rate", pc(retry), f"<= {pct(cg['max_retry_rate'])}",
                          PASS if retry <= cg["max_retry_rate"] + EPS else FAIL,
                          "retries at most 5 percent (definition NOT in the repository; demo: retries / calls)",
                          "VERIFIED limit, DEMO definition"))
    failed = cand_pooled["failed_docs"]
    out.append(GateResult("no_failed_documents", str(failed), "== 0", PASS if failed == 0 else FAIL,
                          "no failed documents (demo: a document with at least one call that ended in error)",
                          "VERIFIED rule, DEMO definition"))
    cost_ref = max(col("cost_per_doc"))
    out.append(_judge("cost_per_doc", f"cost per document at most +{100 * dc['max_cost_increase']:.0f} percent vs the "
                      "worst baseline run (ILLUSTRATIVE prices)", col("cost_per_doc"), cand_pooled["cost_per_doc"],
                      "lower", dc["max_cost_increase"] * cost_ref, money, origin="DEMO CHOICE"))
    return out


def gate_verdict(results: Sequence[GateResult]) -> str:
    """FAIL if any gate failed; WITHIN_NOISE if none failed but a violation sits inside the baseline spread; else PASS."""
    if any(r.status == FAIL for r in results):
        return FAIL
    if any(r.status == WITHIN_NOISE for r in results):
        return WITHIN_NOISE
    return PASS


# ------------------------------------------------------------------------------- Pareto and scorecard

AXES = (("accuracy", "validator_accuracy", "higher"), ("stability", "inconsistent_per_1000", "lower"),
        ("latency", "latency_p95_s", "lower"), ("cost", "cost_per_doc", "lower"))


def dominates(a: Mapping[str, float], b: Mapping[str, float]) -> bool:
    """a dominates b: at least as good on every axis and strictly better on one."""
    better = False
    for _, key, direction in AXES:
        x, y = a[key], b[key]
        if direction == "higher":
            if x < y - EPS:
                return False
            better |= x > y + EPS
        else:
            if x > y + EPS:
                return False
            better |= x < y - EPS
    return better


def pareto(cards: Mapping[str, Mapping[str, float]]) -> dict[str, list[str]]:
    """label -> the labels that dominate it (empty list = on the front)."""
    return {k: [o for o, other in cards.items() if o != k and dominates(other, card)] for k, card in cards.items()}


@dataclass
class Evaluation:
    form: str
    primary: str
    baseline: str
    repeats: int
    base_summaries: list[dict[str, Any]]
    base_pooled: dict[str, Any]
    candidates: dict[str, dict[str, Any]]    # spec -> {pooled, summaries, gates, verdict, card}
    dominated_by: dict[str, list[str]]
    base_card: dict[str, float]

    @property
    def first_pass(self) -> bool:
        return self.repeats < load_gates()["demo_choices"]["min_repeats"]


def evaluate(form: str, primary: str, baseline_validator: str, candidates: Sequence[str], n_docs: int = 40,
             repeats: int = 3) -> Evaluation:
    """Run the baseline and every candidate validator as full arms with seeded repeats, apply the gates, build the cards."""
    gates = load_gates()
    base_cfg = ArmConfig("baseline", make_profile(form, primary, baseline_validator), n_docs)
    base_runs = run_repeats(base_cfg, seeds_for(BASELINE_SEED_START, repeats))
    base_summaries = [summarize(r.counts) for r in base_runs]
    base_counts = pool_counts([r.counts for r in base_runs])
    base_pooled = summarize(base_counts)
    results: dict[str, dict[str, Any]] = {}
    for spec in candidates:
        cfg = ArmConfig(spec, make_profile(form, primary, spec), n_docs)
        runs = run_repeats(cfg, seeds_for(CANDIDATE_SEED_START, repeats))
        counts = pool_counts([r.counts for r in runs])
        pooled = summarize(counts)
        screen = screen_model(spec, runs[0].cells, max(repeats, 2), n_docs=n_docs)
        gate_results = evaluate_gates(base_summaries, base_pooled, pooled, gates)
        card = {"validator_accuracy": pooled["validator_accuracy"],
                "inconsistent_per_1000": 1000 * screen.inconsistent / screen.cells,
                "latency_p95_s": pooled["latency_p95_s"], "cost_per_doc": pooled["cost_per_doc"]}
        results[spec] = {"pooled": pooled, "gates": gate_results, "verdict": gate_verdict(gate_results), "card": card,
                         "screen": screen}
    base_screen = screen_model(baseline_validator, make_cells(n_docs), max(repeats, 2), n_docs=n_docs)
    base_card = {
        "validator_accuracy": base_pooled["validator_accuracy"],
        "inconsistent_per_1000": 1000 * base_screen.inconsistent / base_screen.cells,
        "latency_p95_s": base_pooled["latency_p95_s"], "cost_per_doc": base_pooled["cost_per_doc"]}
    cards = {spec: r["card"] for spec, r in results.items()}
    cards[f"{baseline_validator} (baseline)"] = base_card
    return Evaluation(form, primary, baseline_validator, repeats, base_summaries, base_pooled, results, pareto(cards), base_card)
