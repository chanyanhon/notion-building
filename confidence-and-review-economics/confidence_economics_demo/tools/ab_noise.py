"""A/B runs with seeded repeats: noise band, gates and a PASS / FAIL / INCONCLUSIVE verdict.

Language-model runs are not deterministic, so one run of each side proves nothing. Here
each side is repeated with different noise seeds on the same frozen documents (a
baseline repeat uses seeds 101, 102, ...; a candidate repeat uses 201, 202, ...).

Verdict rules (each is printed with the verdict):

1. Noise band of a metric = minimum to maximum over the baseline repeats.
2. Target metric: ``improved`` only if the WHOLE candidate band lies beyond the whole
   baseline band; ``worse`` if it lies on the wrong side; otherwise ``within noise``.
3. Candidate gates (gate.py) compare the pooled candidate with the WORST baseline run.
   A violation larger than the baseline spread is FAIL; a smaller one is WITHIN_NOISE.
4. FAIL    = a gate failed, or the target got worse beyond the noise band.
   INCONCLUSIVE = no failure, but the target is within noise, a gate is within noise,
   or fewer than 3 repeats were run (noise unknown: audit, then run 3 + 3).
   PASS    = every modelled gate passed and the target improved beyond the noise band.
5. A PASS is not approval. Latency, retries and a per-document check are not modelled.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

from gate import FAIL as GATE_FAIL, PASS as GATE_PASS, WITHIN_NOISE, GateResult, evaluate_candidate
from metrics import pool_rows, score_cells, summarize
from scenarios import generate_cells, get_scenario

PASS, FAIL, INCONCLUSIVE = "PASS", "FAIL", "INCONCLUSIVE"
BASELINE_SEED_START = 101
CANDIDATE_SEED_START = 201

# name -> (metric key, direction that counts as better)
TARGETS = {
    "low_rate": ("confidence.low_coverage", "lower"),
    "escaped_high_wrong": ("confidence.escaped_high_wrong", "lower"),
    "high_precision": ("confidence.high_precision", "higher"),
    "low_false_positive_rate": ("confidence.low_false_positive_rate", "lower"),
    "accuracy": ("quality.canonical_micro", "higher"),
}

BAND_METRICS = (
    ("LOW rate", "confidence.low_coverage"),
    ("HIGH precision", "confidence.high_precision"),
    ("Escaped HIGH-wrong (of all rows)", "confidence.escaped_high_wrong"),
    ("LOW error recall", "confidence.low_error_recall"),
    ("LOW false positive rate", "confidence.low_false_positive_rate"),
    ("Primary accuracy", "quality.canonical_micro"),
)


@dataclass
class ABResult:
    """Everything the report prints about one A/B comparison."""

    verdict: str
    target: str
    target_status: str
    repeats: int
    band_rows: list[list[Any]]
    gates: list[GateResult]
    reasons: list[str]
    warnings: list[str] = field(default_factory=list)


def seeds_for(start: int, repeats: int) -> list[int]:
    """Consecutive seeds, one per repeat."""
    return list(range(start, start + repeats))


def run_repeats(scenario_name: str, seeds: Sequence[int], n_docs: int, comparator: str | None = None) -> list[list[dict[str, Any]]]:
    """Scored rows of each repeat. ``comparator`` overrides the scenario default."""
    scenario = get_scenario(scenario_name)
    mode = comparator or scenario.comparator
    return [score_cells(generate_cells(scenario, seed=seed, n_docs=n_docs), mode) for seed in seeds]


def band(values: Sequence[float]) -> tuple[float, float, float]:
    """(minimum, maximum, spread) of a list of repeat values."""
    return min(values), max(values), max(values) - min(values)


def target_status(base: Sequence[float], cand: Sequence[float], direction: str) -> str:
    """``improved``, ``worse`` or ``within noise`` by comparing whole bands."""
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


def judge(
    baseline_runs: Sequence[Sequence[Mapping[str, Any]]],
    candidate_runs: Sequence[Sequence[Mapping[str, Any]]],
    gates: Mapping[str, Any],
    target: str = "low_rate",
) -> ABResult:
    """Apply the verdict rules to two sets of repeats."""
    if target not in TARGETS:
        raise ValueError(f"unknown target {target!r}; choose one of {sorted(TARGETS)}")
    key, direction = TARGETS[target]
    base_sum = [summarize(list(rows)) for rows in baseline_runs]
    cand_sum = [summarize(list(rows)) for rows in candidate_runs]
    pooled_cand = summarize(pool_rows(candidate_runs))
    min_repeats = gates["demo_settings"]["min_repeats"]
    first_pass = min(len(baseline_runs), len(candidate_runs)) < min_repeats

    status = target_status([s[key] for s in base_sum], [s[key] for s in cand_sum], direction)
    gate_results = evaluate_candidate(baseline_runs, candidate_runs, gates)

    band_rows = []
    for label, metric in BAND_METRICS:
        b_min, b_max, b_spread = band([s[metric] for s in base_sum])
        c_min, c_max, _ = band([s[metric] for s in cand_sum])
        band_rows.append([label, b_min, b_max, b_spread, c_min, c_max, pooled_cand[metric]])

    failed = [r.name for r in gate_results if r.status == GATE_FAIL]
    noisy = [r.name for r in gate_results if r.status == WITHIN_NOISE]
    reasons: list[str] = []
    if first_pass:
        n_rep = min(len(baseline_runs), len(candidate_runs))
        if status != "improved":
            hint = "STOP: the target did not clearly improve; record a negative result and try the next lever"
        elif failed or noisy:
            hint = (f"CONTINUE with care: a gate looks violated ({', '.join(failed + noisy)}); one repeat cannot "
                    f"separate that from noise, so check it in the {min_repeats} + {min_repeats} run")
        else:
            hint = f"CONTINUE: audit the outputs, then run {min_repeats} + {min_repeats}"
        reasons.append(f"only {n_rep} repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. "
                       f"Rule: a first pass is a screen. First-pass hint: {hint}.")
        return ABResult(INCONCLUSIVE, target, status, len(candidate_runs), band_rows, gate_results, reasons)
    if failed:
        reasons.append(f"gate failed beyond the baseline spread: {', '.join(failed)}. "
                       "Rule: choose another lever, or the owner accepts the trade-off in writing.")
    if status == "worse":
        reasons.append(f"target '{target}' is worse and the bands do not overlap. Rule: a worse target is a failure.")
    if noisy:
        reasons.append(f"gate violation within the baseline spread: {', '.join(noisy)}. Rule: within noise is not a verdict; measure more.")
    if status == "within noise":
        reasons.append(f"target '{target}' is within the baseline noise band. "
                       "Rule: a change smaller than the band is not evidence.")

    if failed or status == "worse":
        verdict = FAIL
    elif noisy or status == "within noise":
        verdict = INCONCLUSIVE
    else:
        verdict = PASS
        reasons.append(f"every modelled gate passed and target '{target}' improved beyond the noise band. "
                       "A PASS here is not approval: latency, retries and the per-document check are not modelled.")
    return ABResult(verdict, target, status, len(candidate_runs), band_rows, gate_results, reasons)


def run_ab(
    baseline: str,
    candidate: str,
    gates: Mapping[str, Any],
    repeats: int = 3,
    n_docs: int = 60,
    target: str = "low_rate",
    comparator: str | None = None,
) -> ABResult:
    """Run both sides with seeded repeats and judge them."""
    base_runs = run_repeats(baseline, seeds_for(BASELINE_SEED_START, repeats), n_docs, comparator)
    cand_runs = run_repeats(candidate, seeds_for(CANDIDATE_SEED_START, repeats), n_docs, comparator)
    result = judge(base_runs, cand_runs, gates, target)
    base_mode = comparator or get_scenario(baseline).comparator
    cand_mode = comparator or get_scenario(candidate).comparator
    if base_mode != cand_mode:
        result.warnings.append(
            f"the two sides use different comparators ({base_mode} vs {cand_mode}): this is a deliberate "
            "trade-off experiment, not a like-for-like run (page 3: do not compare labels across comparators).")
    return result
