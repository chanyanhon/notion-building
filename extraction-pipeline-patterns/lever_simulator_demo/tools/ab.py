"""A/B runs with seeded repeats: noise band, gates, per-document regression gate and a verdict.

Both sides run on the same frozen documents; only the reader noise is redrawn per repeat (baseline repeats use
seeds 101, 102, ...; candidate repeats use 201, 202, ...). Rules, each printed with the verdict:

1. Noise band of a metric = minimum to maximum over the baseline repeats.
2. Target: ``improved`` only if the WHOLE candidate band lies above the whole baseline band; ``worse`` if it lies below;
   otherwise ``within noise``.
3. Gates compare the pooled candidate with the WORST baseline run. A violation inside the baseline spread is noise (PASS);
   beyond the spread but under a demo floor it is WITHIN_NOISE (measure more); beyond both it is FAIL. Floors are demo
   choices: 2 points for the rest of the form, 5 points for one field and for blank false positives.
4. Per-document regression gate: a cell (document, field) that was right in EVERY baseline repeat and is wrong in EVERY
   candidate repeat is a regression. Unaccepted regressions (``--accept DOC:FIELD`` records a written acceptance): none = PASS,
   one = WITHIN_NOISE (look at it; an A/A control can produce one), two or more = FAIL. The allowance of one is a demo choice.
5. Fewer than 3 repeats per side: the spread is unknown, so neither PASS nor FAIL is possible. The first pass is a screen:
   STOP unless the target gains at least 2 points and the rest of the form does not lose more than 2 points; a clear gain
   earns an audit (read the listed documents) and then the 3 + 3 run. The procedure never launches 3 + 3 automatically.
6. A PASS is not approval: latency, real documents, the owner and the BU pack are not in this simulation.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence

from evaluate import (BASELINE_SEEDS, CANDIDATE_SEEDS, Cell, Run, blank_false_positives, pooled, regressions,
                      improvements, run_repeats, same)
from levers import Config
from world import FIELDS, Doc

PASS, FAIL, INCONCLUSIVE = "PASS", "FAIL", "INCONCLUSIVE"
G_PASS, G_FAIL, G_NOISE, G_LISTED = "PASS", "FAIL", "WITHIN_NOISE", "LISTED"
G_CHECK = "CHECK"
MIN_REPEATS = 3
FLOOR = 0.05  # demo choice: a drop smaller than 5 points is never a FAIL on a per-field or blank gate
FORM_FLOOR = 0.02
FIRST_PASS_MIN_GAIN = 0.02


@dataclass
class Gate:
    name: str
    value: str
    limit: str
    status: str
    detail: str = ""


@dataclass
class ABResult:
    verdict: str
    target: str
    target_status: str
    repeats: int
    base_band: tuple[float, float]
    cand_band: tuple[float, float]
    cand_pooled: float
    gates: list[Gate]
    regressed: list[tuple[str, str, float, float]]
    improved: list[tuple[str, str, float, float]]
    accepted: list[str]
    reasons: list[str]
    latency: tuple[float, float]
    first_pass_hint: str = ""
    warnings: list[str] = field(default_factory=list)


def seeds_for(start: int, repeats: int) -> list[int]:
    return list(range(start, start + repeats))


def metric(run: Run | Sequence[Cell], target: str) -> float:
    cells = run.cells if isinstance(run, Run) else run
    chosen = [c for c in cells if target == "form" or c.field == target]
    return sum(1 for c in chosen if same(c.pred, c.ref)) / len(chosen)


def non_target(cells: Sequence[Cell], target: str) -> list[Cell]:
    return [c for c in cells if target == "form" or c.field != target]


def band(values: Sequence[float]) -> tuple[float, float, float]:
    return min(values), max(values), max(values) - min(values)


def target_status(base: Sequence[float], cand: Sequence[float]) -> str:
    b_min, b_max, _ = band(base)
    c_min, c_max, _ = band(cand)
    if c_min > b_max:
        return "improved"
    if c_max < b_min:
        return "worse"
    return "within noise"


def _gate(name: str, base_vals: Sequence[float], cand_pooled: float, floor: float, higher_is_better: bool, fmt=lambda v: f"{100 * v:.1f}%") -> Gate:
    worst = min(base_vals) if higher_is_better else max(base_vals)
    spread = max(base_vals) - min(base_vals)
    violation = (worst - cand_pooled) if higher_is_better else (cand_pooled - worst)
    limit = f"worst baseline {fmt(worst)}, spread {100 * spread:.1f} pts"
    if violation <= 1e-9:
        return Gate(name, fmt(cand_pooled), limit, G_PASS)
    if violation <= spread + 1e-9:
        return Gate(name, fmt(cand_pooled), limit, G_PASS, f"lower by {100 * violation:.1f} pts, inside the baseline spread")
    if violation <= floor + 1e-9:
        return Gate(name, fmt(cand_pooled), limit, G_NOISE, f"worse by {100 * violation:.1f} pts, beyond the spread but under the {100 * floor:.0f}-pt floor")
    return Gate(name, fmt(cand_pooled), limit, G_FAIL, f"worse by {100 * violation:.1f} pts")


def run_ab(base_cfg: Config, cand_cfg: Config, docs: Sequence[Doc], repeats: int = 3, target: str = "form",
           accept: Sequence[str] = ()) -> ABResult:
    """Run both sides with seeded repeats and judge them."""
    if target != "form" and target not in FIELDS:
        raise ValueError(f"unknown target {target!r}; use 'form' or one of {list(FIELDS)}")
    base_runs = run_repeats(base_cfg, docs, seeds_for(BASELINE_SEEDS[0], repeats))
    cand_runs = run_repeats(cand_cfg, docs, seeds_for(CANDIDATE_SEEDS[0], repeats))
    return judge(base_runs, cand_runs, base_cfg, cand_cfg, target, accept)


def judge(base_runs: Sequence[Run], cand_runs: Sequence[Run], base_cfg: Config, cand_cfg: Config, target: str,
          accept: Sequence[str] = ()) -> ABResult:
    first_pass = min(len(base_runs), len(cand_runs)) < MIN_REPEATS
    base_t = [metric(r, target) for r in base_runs]
    cand_t = [metric(r, target) for r in cand_runs]
    status = target_status(base_t, cand_t)
    if first_pass:
        gain = sum(cand_t) / len(cand_t) - sum(base_t) / len(base_t)
        status = "improved" if gain >= FIRST_PASS_MIN_GAIN else "worse" if gain <= -FIRST_PASS_MIN_GAIN else "within noise"
    pooled_cand = pooled(cand_runs)

    gates: list[Gate] = []
    base_form = [metric(non_target(r.cells, target), "form") for r in base_runs]
    gates.append(_gate("rest of the form", base_form, metric(non_target(pooled_cand, target), "form"), FORM_FLOOR, True))
    for name in FIELDS:
        if name == target:
            continue
        gates.append(_gate(f"field {name}", [metric(r, name) for r in base_runs], metric(pooled_cand, name), FLOOR, True))
    base_blank = []
    for r in base_runs:
        fp, n = blank_false_positives(r.cells)
        base_blank.append(fp / n)
    cfp, cn = blank_false_positives(pooled_cand)
    gates.append(_gate("blank false positives", base_blank, cfp / cn, FLOOR, False))

    accepted_set = set(accept)
    regressed = regressions(base_runs, cand_runs)
    improved = improvements(base_runs, cand_runs)
    unaccepted = [r for r in regressed if f"{r[0]}:{r[1]}" not in accepted_set]
    if first_pass:
        gates.append(Gate("per-document regressions (listed)", str(len(regressed)), "0 unaccepted at 3 + 3",
                          G_LISTED, "right became wrong on one repeat; one repeat cannot tell noise from a regression"))
    else:
        gates.append(Gate("per-document regressions",
                          f"{len(unaccepted)} unaccepted", "0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL",
                          G_PASS if not unaccepted else G_NOISE if len(unaccepted) == 1 else G_FAIL,
                          f"{len(regressed) - len(unaccepted)} accepted in writing" if len(regressed) != len(unaccepted) else ""))

    failed = [g.name for g in gates if g.status == G_FAIL]
    noisy = [g.name for g in gates if g.status == G_NOISE]
    reasons: list[str] = []
    hint = ""
    if first_pass:
        n = min(len(base_runs), len(cand_runs))
        rest_drop = gates[0].status == G_FAIL
        if status != "improved":
            hint = "STOP: the target did not clearly improve; record a negative result and take the next lever"
        elif rest_drop:
            hint = "STOP: the rest of the form lost more than the floor; record it and take the next lever"
        else:
            hint = f"CONTINUE: audit the listed documents and outputs, then run {MIN_REPEATS} + {MIN_REPEATS} (never automatically)"
        for g in gates:
            if g.status in (G_FAIL, G_NOISE):
                g.status = G_CHECK
                g.detail += " (one repeat: look at it in the audit)"
        reasons.append(f"only {n} repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. "
                       f"Rule: a first pass is a screen. First-pass hint: {hint}.")
        verdict = INCONCLUSIVE
    else:
        if failed:
            reasons.append(f"gate failed: {'; '.join(failed)}. Rule: take another lever, or the owner accepts the trade-off in writing.")
        if status == "worse":
            reasons.append("the target is worse and the bands do not overlap. Rule: a worse target is a failure.")
        if noisy:
            reasons.append(f"gate violation inside the noise: {'; '.join(noisy)}. Rule: within noise is not a verdict; measure more.")
        if status == "within noise":
            reasons.append("the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.")
        if failed or status == "worse":
            verdict = FAIL
        elif noisy or status == "within noise":
            verdict = INCONCLUSIVE
        else:
            verdict = PASS
            reasons.append("every gate passed and the target improved beyond the noise band. A PASS is not approval: "
                           "real documents, latency budget, owner decision and BU pack are outside this simulation.")
    b_lo, b_hi, _ = band(base_t)
    c_lo, c_hi, _ = band(cand_t)
    return ABResult(verdict, target, status, len(cand_runs), (b_lo, b_hi), (c_lo, c_hi), metric(pooled_cand, target), gates,
                    regressed, improved, sorted(accepted_set), reasons,
                    (base_runs[0].latency["wall_s"], cand_runs[0].latency["wall_s"]), hint)
