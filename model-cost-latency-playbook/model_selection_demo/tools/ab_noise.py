"""A/B runs with seeded repeats, an A/A noise check, and a PASS / FAIL / INCONCLUSIVE verdict (SIMULATION).

Model output is not deterministic, so one run of each side proves little. Each side runs several repeats on the same
frozen documents (baseline repeats use noise seeds 101, 102, ...; candidate repeats 201, 202, ...).

Verdict rules (printed with the verdict):

1. The noise band of a metric is the minimum to maximum over the baseline repeats.
2. The TARGET metric is ``improved`` only if the WHOLE candidate band lies beyond the whole baseline band, ``worse`` if
   it lies on the wrong side, otherwise ``within noise``.
3. Gates (selection.py) compare the pooled candidate with the WORST baseline run; a violation no larger than the
   baseline spread is WITHIN_NOISE, not FAIL.
4. FAIL = a gate failed, or the target is worse beyond the noise band.
   INCONCLUSIVE = nothing failed but the target is within noise, a gate is within noise, or fewer than 3 repeats ran.
   PASS = every modelled gate passed and the target improved beyond the noise band.
5. A PASS is not approval. Real-job checks, the per-document check and UAT repeats are outside this demo. Staged
   repeats rule of the repository: 1 baseline + 1 candidate first; 3 + 3 only if that pass improves and the outputs
   audit well. That rule is a convention of the bug-fix agent, not machine-enforced there.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

from arms import ArmConfig, ArmRun, make_profile, pool_counts, run_repeats, summarize
from common import load_gates, pct
from selection import (BASELINE_SEED_START, CANDIDATE_SEED_START, FAIL, PASS, WITHIN_NOISE, GateResult,
                       evaluate_gates, seeds_for)

INCONCLUSIVE = "INCONCLUSIVE"

# name -> (summary key, direction that counts as better, formatter kind)
TARGETS = {
    "low_rate": ("low_rate", "lower", "pct"),
    "escaped_high_wrong": ("escaped_high_wrong", "lower", "pct"),
    "high_precision": ("high_precision", "higher", "pct"),
    "accuracy": ("accuracy", "higher", "pct"),
    "latency_p95": ("latency_p95_s", "lower", "s"),
    "cost": ("cost_per_doc", "lower", "money"),
}

BAND_METRICS = (
    ("LOW rate", "low_rate", "pct"),
    ("HIGH precision", "high_precision", "pct"),
    ("Escaped HIGH-wrong (of all rows)", "escaped_high_wrong", "pct"),
    ("Primary accuracy", "accuracy", "pct"),
    ("Validator accuracy", "validator_accuracy", "pct"),
    ("Latency p95 (s)", "latency_p95_s", "s"),
    ("Cost per document (ILLUSTRATIVE)", "cost_per_doc", "money"),
)


def fmt(value: float, kind: str) -> str:
    return {"pct": pct(value), "s": f"{value:.1f}", "money": f"{value:.4f}"}[kind]


@dataclass
class ABResult:
    verdict: str
    target: str
    target_status: str
    repeats: int
    band_rows: list[list[Any]]
    gates: list[GateResult]
    reasons: list[str]
    warnings: list[str] = field(default_factory=list)


def band(values: Sequence[float]) -> tuple[float, float, float]:
    """(minimum, maximum, spread) of the repeat values."""
    return min(values), max(values), max(values) - min(values)


def target_status(base: Sequence[float], cand: Sequence[float], direction: str) -> str:
    """'improved', 'worse' or 'within noise' by comparing whole bands."""
    b_min, b_max, _ = band(base)
    c_min, c_max, _ = band(cand)
    if direction == "lower":
        if c_max < b_min:
            return "improved"
        if c_min > b_max:
            return "worse"
    else:
        if c_min > b_max:
            return "improved"
        if c_max < b_min:
            return "worse"
    return "within noise"


def judge(base_runs: Sequence[ArmRun], cand_runs: Sequence[ArmRun], target: str = "low_rate",
          gates: Mapping[str, Any] | None = None) -> ABResult:
    """Apply the verdict rules to two sets of repeats."""
    if target not in TARGETS:
        raise ValueError(f"unknown target {target!r}; choose one of {sorted(TARGETS)}")
    g = gates or load_gates()
    key, direction, kind = TARGETS[target]
    base = [summarize(r.counts) for r in base_runs]
    cand = [summarize(r.counts) for r in cand_runs]
    base_pooled = summarize(pool_counts([r.counts for r in base_runs]))
    cand_pooled = summarize(pool_counts([r.counts for r in cand_runs]))
    min_repeats = g["demo_choices"]["min_repeats"]
    first_pass = min(len(base_runs), len(cand_runs)) < min_repeats
    status = target_status([s[key] for s in base], [s[key] for s in cand], direction)
    results = evaluate_gates(base, base_pooled, cand_pooled, g)
    rows = []
    for label, metric, mkind in BAND_METRICS:
        b_min, b_max, b_spread = band([s[metric] for s in base])
        c_min, c_max, _ = band([s[metric] for s in cand])
        rows.append([label, f"{fmt(b_min, mkind)} .. {fmt(b_max, mkind)}", fmt(b_spread, mkind),
                     f"{fmt(c_min, mkind)} .. {fmt(c_max, mkind)}", fmt(cand_pooled[metric], mkind)])
    failed = [r.name for r in results if r.status == FAIL]
    noisy = [r.name for r in results if r.status == WITHIN_NOISE]
    reasons: list[str] = []
    if first_pass:
        n = min(len(base_runs), len(cand_runs))
        if status != "improved":
            hint = "STOP: the target did not clearly improve; record a negative result and try the next lever"
        elif failed or noisy:
            hint = (f"CONTINUE with care: a gate looks violated ({', '.join(failed + noisy)}); one repeat cannot "
                    f"separate that from noise, so check it in the {min_repeats} + {min_repeats} run")
        else:
            hint = f"CONTINUE: audit the raw outputs, then run {min_repeats} + {min_repeats}"
        reasons.append(f"only {n} repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. "
                       f"Rule: a first pass is a screen. First-pass hint: {hint}.")
        return ABResult(INCONCLUSIVE, target, status, len(cand_runs), rows, results, reasons)
    if failed:
        reasons.append(f"gate failed beyond the baseline spread: {', '.join(failed)}. "
                       "Rule: choose another lever, or the owner accepts the trade-off in writing.")
    if status == "worse":
        reasons.append(f"target '{target}' is worse and the bands do not overlap. Rule: a worse target is a failure.")
    if noisy:
        reasons.append(f"gate violation within the baseline spread: {', '.join(noisy)}. Rule: within noise is not a verdict; measure more.")
    if status == "within noise":
        reasons.append(f"target '{target}' is within the baseline noise band. Rule: a change smaller than the band is not evidence.")
    if failed or status == "worse":
        verdict = FAIL
    elif noisy or status == "within noise":
        verdict = INCONCLUSIVE
    else:
        verdict = PASS
        reasons.append(f"every modelled gate passed and target '{target}' improved beyond the noise band. "
                       "A PASS here is not approval: real jobs, the per-document check and UAT repeats are outside the demo.")
    return ABResult(verdict, target, status, len(cand_runs), rows, results, reasons)


def run_ab(form: str, primary: str, baseline_validator: str, candidate_validator: str,
           candidate_primary: str | None = None, repeats: int = 3, n_docs: int = 40,
           target: str = "low_rate") -> ABResult:
    """Run both sides with seeded repeats and judge them."""
    base_cfg = ArmConfig("baseline", make_profile(form, primary, baseline_validator), n_docs)
    cand_cfg = ArmConfig("candidate", make_profile(form, candidate_primary or primary, candidate_validator), n_docs)
    base_runs = run_repeats(base_cfg, seeds_for(BASELINE_SEED_START, repeats))
    cand_runs = run_repeats(cand_cfg, seeds_for(CANDIDATE_SEED_START, repeats))
    return judge(base_runs, cand_runs, target)


# ------------------------------------------------------------------------------- A/A noise

def flips(runs: Sequence[ArmRun], role: str = "primary") -> tuple[int, int]:
    """(cells whose ``role`` reading differs between repeats, cells compared). Same arm, same documents."""
    cells = len(runs[0].rows)
    changed = sum(1 for i in range(cells) if len({r.rows[i][role] for r in runs}) > 1)
    return changed, cells


def majority_accuracy(runs: Sequence[ArmRun], role: str = "primary") -> float:
    """Per-cell majority of the repeats scored against ground truth (ties: the first repeat's value)."""
    from collections import Counter
    ok = 0
    for i in range(len(runs[0].rows)):
        values = [r.rows[i][role] for r in runs]
        ok += Counter(values).most_common(1)[0][0] == runs[0].rows[i]["truth"]
    return ok / len(runs[0].rows)


def aa_noise(form: str, primary: str, validator: str, repeats: int = 5, n_docs: int = 40) -> dict[str, Any]:
    """Run the SAME arm several times: the spread is the noise any change must beat."""
    cfg = ArmConfig("A/A", make_profile(form, primary, validator), n_docs)
    runs = run_repeats(cfg, seeds_for(BASELINE_SEED_START, repeats))
    sums = [summarize(r.counts) for r in runs]
    return {"runs": runs, "summaries": sums, "primary_flips": flips(runs, "primary"),
            "validator_flips": flips(runs, "validator"), "primary_majority": majority_accuracy(runs, "primary"),
            "validator_majority": majority_accuracy(runs, "validator")}
