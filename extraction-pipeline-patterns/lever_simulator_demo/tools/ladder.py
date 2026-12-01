"""The lever ladder: from a symptom to a lever order and a cost, plus the escalation loop in miniature.

Two parts:

* ``recommend`` / ``diagnose_field``: a symptom (from the page 2 table) or an error profile measured on the simulated
  baseline gives the owning layer and the order in which to try levers, with what each costs.
* ``escalate``: the diagnostic-probe loop (view, adjust, predict without the field, audit, repeat or stop) played on
  one hard document with invented effects. At most 3 rounds; a result that regresses a release document is not effective.

Costs are qualitative except the simulated latency, which is invented (SIMULATION).
"""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass
from typing import Sequence

from evaluate import classify, run_repeats, pooled, error_classes, crosstab, BASELINE_SEEDS
from levers import (CROPS_A, LEVERS, OVERRIDE, RULES_B, Config, enable_second_lane, get_scenario, set_model, simulated_latency)
from rules import run_rules
from world import FIELD_KIND, Doc, read_crop, reported_doc_id, stable_hash

# symptom key -> (symptom, owning bucket, ordered steps [(lever number or 'E' or 'STOP', why)])
SYMPTOMS: dict[str, tuple[str, str, list[tuple[str, str]]]] = {
    "format": ("The right characters but a wrong format (width, brackets, spaces, a trailing mark)", "Postprocess",
               [("2", "a rule computes it from the output: no variance, no model call"),
                ("1", "only if no rule can compute it (the model must see something differently)"),
                ("6", "only if no rule type fits: a new type is code")]),
    "era": ("Era text converted to a year wrongly, but the era marker was read", "Postprocess",
            [("2", "era conversion rule on the verbatim raw field"),
             ("3", "if the marker itself was lost (a letter read as a digit), the rule cannot parse it: look at the crop"),
             ("4", "a second lane at higher resolution for the raw date")]),
    "mark_empty": ("A mark or checkbox is read empty on one scan, correct on another", "Resolution or crop",
                   [("3", "higher DPI or a tighter crop on a whole-page profile has no effect; use crops"),
                    ("4", "a second lane with a high-DPI crop for the mark (and its own rules)"),
                    ("5", "a stronger model only if crops do not help: it moves every field")]),
    "empty_one_layout": ("Empty value with HIGH confidence only on one layout variant", "Crop miss",
                         [("3", "move the band edge; render the crop for every layout; cross-tabulate empty vs wrong by layout"),
                          ("6", "only if a failed crop is mistaken for an empty cell: that is the merge")]),
    "wrong_after_lane": ("A value is right on the whole page and wrong after a second lane was added", "Merge or crop",
                         [("3", "check crop height and edges first (is the row inside the crop?)"),
                          ("2", "check that the Lane B profile has its own rules (rules are per lane)"),
                          ("6", "the merge rule: Lane B null replaces Lane A for override fields")]),
    "wrong_place": ("The field reads another field's content (right text, wrong place)", "Hint",
                    [("1", "a positional hint: where, not what"),
                     ("3", "a crop that isolates the row")]),
    "layout_contradiction": ("Two fields contradict each other by layout (or filler where the form has nothing)", "Postprocess",
                             [("2", "conditional_null or null_if_in: the signal is already in the output"),
                              ("1", "a 'leave empty if' hint does not work; do not start here")]),
    "contract_shape": ("The consumer needs a list or another type; the value is right", "Contract",
                       [("6", "shape at the API boundary behind a config key: code plus config")]),
    "handwriting_limit": ("Handwriting is misread after crop, DPI and two hint attempts", "Model limit",
                          [("3", "crop and resolution first"), ("4", "second lane for the field"),
                           ("1", "two hint attempts, general wording"),
                           ("E", "escalation loop: at most 3 rounds, user told at the start of each"),
                           ("5", "a different model only with the owner's approval and a full-set run"),
                           ("STOP", "negative result: keep as known failure with LOW, change lever, or ask the owner")]),
    "report_mismatch": ("The report does not match the image or the form has no such field", "Data or scope",
                        [("STOP", "ask the reporter or the owner; no lever helps a wrong ticket")]),
}


def lever_costs() -> dict[str, dict[str, str]]:
    """Per lever number: qualitative cost, undo, and the simulated latency delta where it exists."""
    base = Config("b", "")
    second = enable_second_lane(base, CROPS_A, OVERRIDE, RULES_B)
    strong = set_model(base, "strong")
    delta_second = simulated_latency(second)["wall_s"] - simulated_latency(base)["wall_s"]
    delta_strong = simulated_latency(strong)["wall_s"] - simulated_latency(base)["wall_s"]
    out: dict[str, dict[str, str]] = {}
    for lever in LEVERS:
        latency = {"4": f"{delta_second:+.1f} s wall (lanes run concurrently)", "5": f"{delta_strong:+.1f} s wall (every call slower)"}.get(
            lever["n"], "0 s (no extra call)" if lever["n"] in ("1", "2", "6") else "crop height dependent (see crop_margin)")
        out[lever["n"]] = {"name": lever["lever"], "radius": lever["radius"], "undo": lever["undo"], "latency": latency,
                           "cost": lever["cost"]}
    out["E"] = {"name": "Escalation loop", "radius": "one field, one document (a probe is a hypothesis)", "undo": "n/a",
                "latency": "8 runs per arm, about 2 minutes per batch", "cost": "at most 3 rounds, then stop and ask"}
    out["STOP"] = {"name": "Stop and ask", "radius": "none", "undo": "n/a", "latency": "n/a",
                   "cost": "an outcome, not a failure"}
    return out


def recommend(symptom_key: str) -> list[dict[str, str]]:
    """The ordered ladder for a symptom, each step with its cost row."""
    if symptom_key not in SYMPTOMS:
        raise KeyError(f"unknown symptom {symptom_key!r}; choose one of {sorted(SYMPTOMS)}")
    costs = lever_costs()
    steps = []
    for order, (lever, why) in enumerate(SYMPTOMS[symptom_key][2], 1):
        row = costs[lever]
        steps.append({"order": str(order), "lever": lever, "name": row["name"], "why": why, "radius": row["radius"],
                      "undo": row["undo"], "latency": row["latency"]})
    return steps


@dataclass
class Diagnosis:
    field: str
    classes: Counter
    empties_by_layout: dict[str, tuple[int, int]]
    symptom: str
    reason: str


def diagnose_field(docs: Sequence[Doc], field_name: str, scenario: str = "baseline", seeds: Sequence[int] = BASELINE_SEEDS) -> Diagnosis:
    """Measure the error classes of one field and map them to a symptom of the page 2 table."""
    cfg = get_scenario(scenario, docs)
    cells = pooled(run_repeats(cfg, docs, seeds))
    classes = error_classes(cells, field_name)
    errors = sum(v for k, v in classes.items() if k != "exact")
    table = crosstab(cells, field_name)
    empties = {lay: (c["empty"], sum(c.values())) for lay, c in table.items()}
    if errors == 0:
        return Diagnosis(field_name, classes, empties, "none", "no errors: nothing to pull")
    share = {k: v / errors for k, v in classes.items() if k != "exact"}
    if not cfg.rules_a:
        # free check before any model lever: how many of these errors does the shipping rule set remove on its own?
        after = pooled(run_repeats(get_scenario("shipping_rules", docs), docs, seeds))
        left = sum(v for k, v in error_classes(after, field_name).items() if k != "exact")
        if errors - left >= 0.5 * errors:
            symptom = "era" if field_name == "birthDate" else "layout_contradiction" if share.get("false_fill", 0) >= 0.5 else "format"
            return Diagnosis(field_name, classes, empties, symptom,
                             f"a rule-only candidate removes {errors - left} of {errors} errors; {left} remain for the next lever")
    if share.get("format_only", 0) >= 0.5:
        return Diagnosis(field_name, classes, empties, "format", f"{100 * share['format_only']:.0f}% of the errors are equal to the reference after normalisation")
    if share.get("false_fill", 0) >= 0.5:
        return Diagnosis(field_name, classes, empties, "layout_contradiction", f"{100 * share['false_fill']:.0f}% of the errors are values written where the reference is blank")
    if share.get("empty", 0) >= 0.5:
        rates = {lay: e / n for lay, (e, n) in empties.items() if n}
        top = max(rates, key=rates.get)
        others = [r for lay, r in rates.items() if lay != top]
        if others and rates[top] >= 2 * (sum(others) / len(others)) and rates[top] > 0.2:
            return Diagnosis(field_name, classes, empties, "empty_one_layout", f"empties cluster on layout {top} ({100 * rates[top]:.0f}% of its rows)")
        return Diagnosis(field_name, classes, empties, "mark_empty", f"{100 * share['empty']:.0f}% of the errors are empty reads, spread over the layouts")
    if share.get("wrong", 0) >= 0.5:
        if "checkbox" in FIELD_KIND.get(field_name, ""):
            return Diagnosis(field_name, classes, empties, "mark_empty",
                             f"{100 * share['wrong']:.0f}% of the errors are 'wrong' values of a checkbox: ticked marks that were read empty and then defaulted to No")
        return Diagnosis(field_name, classes, empties, "handwriting_limit", f"{100 * share['wrong']:.0f}% of the errors are other characters: a rule cannot repair a misread")
    return Diagnosis(field_name, classes, empties, "wrong_place", "mixed error classes: read the rows before choosing")


# ----------------------------------------------------------------------------- escalation loop

PROBE_RUNS = 8
CLEAR_GAIN_P = 0.10          # demo choice: 'clearly better' = at least +3 exact and Fisher p below this
RELEASE_DROP = 3             # a release document regresses when it loses this many exact runs of 8
SEED_BASE = 700


def fisher_exact_two_sided(a_pass: int, a_total: int, b_pass: int, b_total: int) -> float:
    """Two-sided Fisher exact p-value for two pass/total groups (same method as the probe's pure-logic module)."""
    if min(a_total, b_total) <= 0:
        return 1.0
    k, n = a_pass + b_pass, a_total + b_total
    denom = math.comb(n, a_total)

    def prob(x: int) -> float:
        return math.comb(k, x) * math.comb(n - k, a_total - x) / denom

    observed = prob(a_pass)
    lo, hi = max(0, a_total - (n - k)), min(a_total, k)
    return min(1.0, sum(p for p in (prob(x) for x in range(lo, hi + 1)) if p <= observed + 1e-12))


def probe_batch(doc: Doc, strength: float, collateral: Sequence[str] = (), runs: int = PROBE_RUNS, seed_base: int = SEED_BASE,
                diagnostic: bool = False, release_ids: Sequence[str] = ()) -> tuple[int, Counter]:
    """One control batch on the sign crop of one document: (exact runs, failure classes).

    ``diagnostic`` simulates the viewing aid (the extra field): it helps the reported document and, as an observer effect,
    breaks hash-chosen release documents. Both effects are invented.
    """
    crop = next(c for c in CROPS_A if c.name == "signCrop")
    strengths = {"witnessName": strength}
    forced = frozenset((d, "witnessName") for d in collateral)
    specific: dict[str, str] = {}
    if diagnostic:
        specific = {"witnessName": doc.doc_id} if doc.doc_id not in release_ids else {}
        forced = forced | frozenset((d, "witnessName") for d in release_ids if stable_hash("diagnostic", d) % 100 < 60)
    exact, classes = 0, Counter()
    for i in range(runs):
        raw = read_crop(doc, "P", seed_base + i, crop.fields, crop.top, crop.bottom, 0.0, strengths=strengths,
                        specific=specific, forced=forced)
        value = run_rules(raw, RULES_B).get("witnessName")
        kind = classify(value, doc.truth["witnessName"])
        classes[kind] += 1
        exact += kind == "exact"
    return exact, classes


# invented hint attempts: (what it changes, strength, collateral release document index or None)
ATTEMPTS = (("positional wording", 0.25, None), ("step order", 0.40, None), ("scope wording", 0.70, 0))


def release_docs(docs: Sequence[Doc], reported: str, count: int = 5) -> list[Doc]:
    """Release documents of the same form: the first non-hard documents that have a witnessName row."""
    return [d for d in docs if d.doc_id != reported and d.truth.get("witnessName") and not d.hard][:count]


@dataclass
class Round:
    number: int
    what: str
    strength: float
    baseline_exact: int
    candidate_exact: int
    p: float
    clear: bool
    release_rows: list[tuple[str, int, int]]
    regressed: list[str]
    outcome: str


def escalate(docs: Sequence[Doc], max_rounds: int = 3) -> tuple[dict, list[Round], str]:
    """Play the loop. Returns (view step summary, rounds, final outcome line)."""
    reported = reported_doc_id(list(docs))
    doc = next(d for d in docs if d.doc_id == reported)
    releases = release_docs(docs, reported)
    release_ids = [d.doc_id for d in releases]
    control, c_classes = probe_batch(doc, 0.0)
    diag, d_classes = probe_batch(doc, 0.0, diagnostic=True, release_ids=release_ids)
    rel_control = {d.doc_id: probe_batch(d, 0.0)[0] for d in releases}
    rel_diag = {d.doc_id: probe_batch(d, 0.0, diagnostic=True, release_ids=release_ids)[0] for d in releases}
    view = {"doc": reported, "control": control, "control_classes": c_classes, "diagnostic": diag, "diagnostic_classes": d_classes,
            "p": fisher_exact_two_sided(control, PROBE_RUNS, diag, PROBE_RUNS),
            "release_control": rel_control, "release_diag": rel_diag}
    rounds: list[Round] = []
    outcome = ""
    for number, (what, strength, collateral_index) in enumerate(ATTEMPTS[:max_rounds], 1):
        collateral = (release_ids[collateral_index],) if collateral_index is not None else ()
        cand, _ = probe_batch(doc, strength, collateral)
        p = fisher_exact_two_sided(control, PROBE_RUNS, cand, PROBE_RUNS)
        clear = cand - control >= 3 and p < CLEAR_GAIN_P
        rows: list[tuple[str, int, int]] = []
        regressed: list[str] = []
        if not clear:
            result = "dropped after the single pass: not clearly better than the same-session baseline; written down"
        else:
            for d in releases:
                after = probe_batch(d, strength, collateral)[0]
                rows.append((d.doc_id, rel_control[d.doc_id], after))
                if rel_control[d.doc_id] - after >= RELEASE_DROP:
                    regressed.append(d.doc_id)
            result = ("candidate for the normal plan, staged A/B, gates and BU pack (a probe pass is a hypothesis)" if not regressed
                      else f"not effective: release document(s) {', '.join(regressed)} regressed")
        rounds.append(Round(number, what, strength, control, cand, p, clear, rows, regressed, result))
        if clear and not regressed:
            outcome = "candidate found"
            break
    if not outcome:
        outcome = (f"STOP after {len(rounds)} round(s): negative result. Ask the owner: keep as a known failure with LOW confidence, "
                   "change the lever, or ask about a model change.")
    return view, rounds, outcome
