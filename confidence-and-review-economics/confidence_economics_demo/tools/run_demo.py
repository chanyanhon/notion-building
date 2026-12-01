#!/usr/bin/env python3
"""Confidence economics demo: one entry point, seven subcommands.

  scenarios   list the named scenarios
  compare     show how the comparator tiers decide, service vs experiment mode
  metrics     confidence metrics (overall and per field) with every denominator
  economics   review workload and risk with ILLUSTRATIVE parameters; break-even
  gate        apply the verified gates (and ILLUSTRATIVE business thresholds)
  ab          seeded repeats of two scenarios: noise band, gates, verdict
  traps       the two denominator traps: form-wide dilution and tiny n

Everything is synthetic and deterministic (fixed seeds, no timestamps, no network).
Only counts and rates are printed for generated data, never the cell values.
Exit codes: 0 ok / PASS / eligible, 1 FAIL / blocked, 2 bad usage, 3 INCONCLUSIVE / provisional.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ab_noise  # noqa: E402
import economics as econ  # noqa: E402
import gate  # noqa: E402
from common import (DATA_DIR, EXIT_FAIL, EXIT_INCONCLUSIVE, EXIT_OK, load_economics, load_gates)  # noqa: E402
from confidence import EXPERIMENT, MODES, SERVICE, compare_field  # noqa: E402
from generate_data import CELLS_FILE, PAIRS_FILE, read_cells_csv, read_pairs_csv  # noqa: E402
from metrics import (is_tiny, per_field, pool_rows, rows_from_counts, score_cells, select, summarize,  # noqa: E402
                     wilson_interval)
from report import money, pct, ratio_cell, render  # noqa: E402
from scenarios import DEFAULT_DOCS, DEFAULT_SEED, FIELDS, SCENARIOS, generate_cells, get_scenario  # noqa: E402

MODE_NOTE = {
    SERVICE: "service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW",
    EXPERIMENT: "experiment comparator: exact, canonical -> HIGH; everything else -> LOW",
}
TINY_NOTE = "* denominator below {n}: directional only (the limit {n} is an ILLUSTRATIVE demo choice)"


# --------------------------------------------------------------------------- helpers

def _tiny(gates: dict[str, Any]) -> int:
    return gates["demo_settings"]["tiny_n_threshold"]


def _scored(scenario: str, seed: int, docs: int, comparator: str | None) -> tuple[list[dict[str, Any]], str]:
    mode = comparator or get_scenario(scenario).comparator
    return score_cells(generate_cells(scenario, seed=seed, n_docs=docs), mode), mode


def _pct_or_na(s: dict[str, Any], key: str, digits: int = 1) -> str:
    """Percent of a summary key; ``n/a`` when its denominator is zero (the rate is undefined, not 0.0%)."""
    if key in s["undefined"] or s["confidence.rows"] == 0:
        return "n/a"
    return pct(s[key], digits)


def _overall_rows(s: dict[str, Any]) -> list[list[str]]:
    n, h, low = s["confidence.rows"], s["count.high_total"], s["count.low_total"]
    wrong = s["count.total_wrong"]
    undefined = set(s["undefined"])

    def row(label: str, key: str, num: int, den: int, formula: str) -> list[str]:
        value = "n/a" if key in undefined else pct(s[key])
        return [label, value, formula, f"{num} / {den}"]

    return [
        row("HIGH coverage", "confidence.high_coverage", h, n, "HIGH rows / all rows"),
        row("LOW rate (LOW coverage)", "confidence.low_coverage", low, n, "LOW rows / all rows"),
        row("HIGH precision", "confidence.high_precision", s["count.high_correct"], h, "HIGH-correct / HIGH rows"),
        row("Escaped HIGH-wrong (of all rows)", "confidence.escaped_high_wrong", s["count.high_wrong"], n,
            "HIGH-wrong / all rows"),
        ["Escaped HIGH-wrong (of HIGH rows)", pct(s["count.high_wrong"] / h) if h else "n/a",
         "HIGH-wrong / HIGH rows = 1 - precision", f"{s['count.high_wrong']} / {h}"],
        row("LOW error recall", "confidence.low_error_recall", s["count.low_wrong"], wrong, "LOW-wrong / all wrong rows"),
        row("LOW false positive rate", "confidence.low_false_positive_rate", s["count.low_correct"], low,
            "LOW-correct / LOW rows"),
        ["Review rows per caught error", f"{low / s['count.low_wrong']:.1f}" if s["count.low_wrong"] else "n/a",
         "LOW rows / LOW-wrong rows (derived)", f"{low} / {s['count.low_wrong']}"],
    ]


def _outcome_line(s: dict[str, Any]) -> str:
    return (f"Four outcomes: HIGH-correct {s['count.high_correct']} | escaped HIGH-wrong {s['count.high_wrong']} | "
            f"false alarm (LOW, primary right) {s['count.low_correct']} | caught error (LOW, primary wrong) {s['count.low_wrong']}")


def _field_table(rows: Sequence[dict[str, Any]], tiny: int, as_csv: bool = False) -> str:
    headers = ["field", "rows", "LOW rate", "HIGH precision", "escaped HIGH-wrong", "LOW error recall"]
    body = []
    for name, s in per_field(rows, FIELDS).items():
        n = s["confidence.rows"]
        body.append([
            name, n,
            ratio_cell(s["count.low_total"], n, tiny),
            ratio_cell(s["count.high_correct"], s["count.high_total"], tiny),
            ratio_cell(s["count.high_wrong"], n, tiny),
            ratio_cell(s["count.low_wrong"], s["count.total_wrong"], tiny),
        ])
    return render(headers, body, as_csv, "lrrrrr")


# --------------------------------------------------------------------------- scenarios

def cmd_scenarios(args: argparse.Namespace) -> tuple[str, int]:
    rows = [[s.name, s.comparator, s.description] for s in SCENARIOS.values()]
    return render(["scenario", "comparator", "what it models"], rows, align="lll"), EXIT_OK


# --------------------------------------------------------------------------- compare

def cmd_compare(args: argparse.Namespace) -> tuple[str, int]:
    pairs = read_pairs_csv(Path(args.pairs))
    headers = ["case", "field", "primary", "validator", "service", "score", "experiment"]
    body, fuzzy_high = [], 0
    for label, field_name, primary, validator in pairs:
        svc = compare_field(field_name, primary, validator, SERVICE)
        exp = compare_field(field_name, primary, validator, EXPERIMENT)
        fuzzy_high += svc.match_type == "fuzzy" and svc.confidence == "HIGH"
        body.append([label, field_name, repr(primary), repr(validator),
                     f"{svc.confidence} {svc.match_type}", "" if svc.fuzzy_score is None else f"{svc.fuzzy_score:.1f}",
                     f"{exp.confidence} {exp.match_type}"])
    lines = [
        "Comparator tiers on synthetic reading pairs (null and empty are the same reading)",
        f"service    : {MODE_NOTE[SERVICE]}",
        f"experiment : {MODE_NOTE[EXPERIMENT]}",
        "",
        render(headers, body, args.csv, "lllllrl"),
    ]
    if not args.csv:
        fuzzy = [r for r in body if r[4].endswith("fuzzy")]
        lines += ["", f"Fuzzy rows: {len(fuzzy)}; fuzzy rows that are HIGH: {fuzzy_high}. "
                      "Rule: fuzzy never makes a value HIGH; it only labels a near miss.",
                  "Rule: the two comparators disagree on the normalised-only rows; "
                  "record which comparator produced the labels before comparing runs."]
    return "\n".join(lines), EXIT_OK


# --------------------------------------------------------------------------- metrics

def cmd_metrics(args: argparse.Namespace) -> tuple[str, int]:
    gates = load_gates()
    tiny = _tiny(gates)
    if args.counts or args.worked_example:
        hc, hw, lc, lw = args.counts or (82, 3, 10, 5)
        s = summarize(rows_from_counts(hc, hw, lc, lw))
        head = f"Worked example from the counts: HIGH-correct {hc}, escaped HIGH-wrong {hw}, false alarm {lc}, caught error {lw}"
        table = render(["metric", "value", "formula", "numerator / denominator"], _overall_rows(s), args.csv, "lrll")
        extra = [] if args.csv else ["", f"Primary accuracy: {_pct_or_na(s, 'quality.canonical_micro')} ({s['count.canonical_correct']} / {s['confidence.rows']})"]
        return "\n".join([head, "", table, *extra]), EXIT_OK

    if args.cells_csv:
        cells = read_cells_csv(Path(args.cells_csv))
        mode = args.comparator or SERVICE
        rows, source = score_cells(cells, mode), f"cells file {args.cells_csv}"
        scenario_name = "(from file)"
    else:
        rows, mode = _scored(args.scenario, args.seed, args.docs, args.comparator)
        scenario_name, source = args.scenario, f"seed {args.seed}"
    s = summarize(rows)
    overall = render(["metric", "value", "formula", "numerator / denominator"], _overall_rows(s), args.csv, "lrll")
    if args.csv:
        return overall + "\n\n" + _field_table(rows, tiny, True), EXIT_OK
    matches = " | ".join(f"{k} {s['match.' + k]}" for k in ("exact", "canonical", "normalized", "fuzzy", "none"))
    lines = [
        f"Scenario: {scenario_name} | {source} | documents: {s['count.documents']} | confidence rows: {s['confidence.rows']}",
        f"Comparator: {mode} ({MODE_NOTE[mode]})",
        "A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).",
        "",
        "Overall (every rate names its denominator)",
        overall,
        "",
        _outcome_line(s),
        f"Accuracy: primary canonical {_pct_or_na(s, 'quality.canonical_micro')} ({s['count.canonical_correct']} / {s['confidence.rows']}), "
        f"exact {_pct_or_na(s, 'quality.exact_micro')}",
        f"Match types: {matches}",
        f"Blank cells: missing prediction {ratio_cell(s['count.missing_predictions'], s['count.truth_non_null'])} of non-empty truth; "
        f"invented value {ratio_cell(s['count.hallucinated_non_null'], s['count.truth_blank'])} of blank truth",
        f"Data quality: documents with no validator output {s['quality.validator_missing_docs']}; "
        f"cells where the validator is empty but the primary is not {s['quality.validator_silent_cells']}",
        "",
        "Per field (LOW rate over the field's rows; the count is always next to the rate)",
        _field_table(rows, tiny),
        TINY_NOTE.format(n=tiny),
    ]
    return "\n".join(lines), EXIT_OK


# --------------------------------------------------------------------------- economics

def _num(value: float) -> str:
    """Integers as integers, everything else with two decimals."""
    return f"{value:g}" if abs(value - round(value)) < 1e-9 or abs(value * 2 - round(value * 2)) < 1e-9 else f"{value:.2f}"


def _fmt_results(results: dict[str, dict[str, Any]], names: list[str], params: dict[str, Any]) -> tuple[list[str], list[list[str]]]:
    def col(key: str, fmt: Any) -> list[str]:
        return [fmt(results[n][key]) for n in names]

    def with_delta(label: str, key: str, fmt: Any) -> list[str]:
        base = results[names[0]][key]
        row = [label] + col(key, fmt)
        row += [("+" if results[n][key] - base >= 0 else "-") + fmt(abs(results[n][key] - base)) for n in names[1:]]
        return row

    headers = ["quantity"] + names + [f"{n} minus {names[0]}" for n in names[1:]]
    rows = [
        with_delta("Review rows per period", "review_rows", money),
        with_delta("Review hours per period", "review_hours", lambda v: f"{v:,.1f}"),
        with_delta("Reviewers needed", "reviewers_needed", lambda v: f"{v:.2f}"),
        ["Feasible with %d reviewer(s)" % params["reviewers_available"]]
        + ["yes" if results[n]["feasible"] else "NO" for n in names] + [""] * (len(names) - 1),
        with_delta("Review cost", "review_cost", money),
        with_delta("Wrong values reaching the consumer", "silent_wrong", money),
        with_delta("Downstream cost", "downstream_cost", money),
        with_delta("TOTAL cost", "total_cost", money),
    ]
    return headers, rows


def cmd_economics(args: argparse.Namespace) -> tuple[str, int]:
    data = load_economics()
    params = data["params"]
    lines = [
        "ECONOMICS (ILLUSTRATIVE): " + data["notice"],
        "",
        render(["parameter", "value"], [[k, f"{v:,}"] for k, v in params.items()], args.csv, "lr"),
        f"Rows per period N = weeks x documents per week x fields per document = {econ.rows_per_period(params):,.0f}",
        "",
    ]
    if args.source == "worked-example":
        example = data["worked_example"]
        options = {k: example[k] for k in ("A", "B", "C")}
        rates = {k: {"low_rate": v["low_rate"], "escaped_high_wrong_rate": v["escaped_high_wrong_rate"]} for k, v in options.items()}
        lines.append(f"Rates (not measured): {example['label']}")
        lines.append(render(["option", "meaning", "LOW rate", "escaped HIGH-wrong rate (of all rows)"],
                            [[k, options[k]["name"], pct(v["low_rate"]), pct(v["escaped_high_wrong_rate"], 2)] for k, v in rates.items()],
                            args.csv, "llrr"))
    else:
        seeds = ab_noise.seeds_for(ab_noise.BASELINE_SEED_START, args.repeats)
        runs_a, runs_b = [], []
        for seed in seeds:
            cells = generate_cells(args.scenario, seed=seed, n_docs=args.docs)
            runs_a.append(score_cells(cells, SERVICE))
            runs_b.append(score_cells(cells, EXPERIMENT))
        sum_a, sum_b = summarize(pool_rows(runs_a)), summarize(pool_rows(runs_b))
        rates = {"A": econ.rates_from_summary(sum_a), "B": econ.rates_from_summary(sum_b)}
        lines.append(f"Rates MEASURED on synthetic data: scenario {args.scenario}, {args.repeats} repeats x {args.docs} documents "
                     f"x {len(FIELDS)} fields = {sum_a['confidence.rows']} rows (counts pooled), then scaled to N.")
        lines.append("A = lenient (service comparator); B = strict (experiment comparator); same cells, only the labels differ.")
        lines.append(render(["option", "LOW rate", "escaped HIGH-wrong (of all rows)", "HIGH precision", "LOW false positive rate"],
                            [["A", pct(sum_a["confidence.low_coverage"]), pct(sum_a["confidence.escaped_high_wrong"], 2),
                              _pct_or_na(sum_a, "confidence.high_precision"), _pct_or_na(sum_a, "confidence.low_false_positive_rate")],
                             ["B", pct(sum_b["confidence.low_coverage"]), pct(sum_b["confidence.escaped_high_wrong"], 2),
                              _pct_or_na(sum_b, "confidence.high_precision"), _pct_or_na(sum_b, "confidence.low_false_positive_rate")]],
                            args.csv, "lrrrr"))
    results = {name: econ.workload_and_risk(r, params) for name, r in rates.items()}
    names = list(results)
    headers, rows = _fmt_results(results, names, params)
    lines += ["", render(headers, rows, args.csv)]
    if args.csv:
        return "\n".join(lines), EXIT_OK

    a, b = results["A"], results["B"]
    c_star, m_star = econ.break_even_cost_per_wrong(a, b), econ.break_even_minutes(a, b, params)
    lines.append("")
    if c_star is None:
        lines.append("Break-even: B avoids no wrong values, so there is nothing to trade the extra review against.")
    else:
        extra = b["review_cost"] - a["review_cost"]
        avoided = econ.wrong_values(a) - econ.wrong_values(b)
        lines.append(f"Break-even cost of a wrong value c* = extra review cost {money(extra)} / wrong values avoided {money(avoided)} "
                     f"= {c_star:.2f} units (strict B wins above it, lenient A wins below it; assumed c = {params['cost_per_wrong_value']}).")
        if m_star is not None:
            lines.append(f"Break-even minutes per reviewed cell m* = {m_star:.2f} (strict B wins below it; assumed m = {params['minutes_per_reviewed_cell']}).")
    if "C" in results:
        c_total = results["C"]["total_cost"]
        lines.append(f"Option C (a better reader) costs {money(c_total)} against A {money(a['total_cost'])} and B {money(b['total_cost'])} "
                     f"with {results['C']['review_hours']:,.1f} review hours: improving a reader shifts the whole trade-off, "
                     "moving the comparator only slides along it.")
    lines.append("Capacity can overrule money: if reviewers needed exceed reviewers available, the option is not feasible.")

    sens = data["sensitivity"]
    for axis, label, stars in (("cost_per_wrong_value", "cost of one wrong value c", c_star),
                               ("minutes_per_reviewed_cell", "minutes per reviewed cell m", m_star)):
        values = sorted(set(list(sens[axis]) + ([stars] if stars is not None else [])))
        table = econ.sensitivity(rates["A"], rates["B"], params, axis, values)
        lines += ["", f"Sensitivity (ILLUSTRATIVE): {label}; other parameters as above",
                  render([axis, "total A", "total B", "cheaper"],
                         [[_num(r["value"]), money(r["total_a"]), money(r["total_b"]), r["cheaper"]] for r in table], False, "rrrl")]
    lines += ["", "Reading: the repository measures the rates; the business owner supplies m, h, c, q and capacity. "
                  "Replace every ILLUSTRATIVE value before drawing a conclusion."]
    return "\n".join(lines), EXIT_OK


# --------------------------------------------------------------------------- gate

def cmd_gate(args: argparse.Namespace) -> tuple[str, int]:
    gates = load_gates()
    seeds = ab_noise.seeds_for(ab_noise.BASELINE_SEED_START, args.repeats)
    runs = ab_noise.run_repeats(args.scenario, seeds, args.docs, args.comparator)
    mode = args.comparator or get_scenario(args.scenario).comparator
    results, status = gate.evaluate_condition(runs, gates)
    pooled = pool_rows(runs)
    business = gate.evaluate_business(summarize(pooled), per_field(pooled, FIELDS), gates)

    def table(items: list[gate.GateResult]) -> str:
        return render(["gate", "value", "limit", "status", "rule"], [[r.name, r.value, r.limit, r.status, r.rule] for r in items],
                      args.csv, "lrrll")

    lines = [
        f"Scenario: {args.scenario} | comparator: {mode} | repeats: {args.repeats} (seeds {seeds[0]}..{seeds[-1]}) | documents per repeat: {args.docs}",
        "",
        "Condition gates (VERIFIED defaults of the condition-summary tool; counts pooled over repeats)",
        table(results),
        f"Condition status: {status}",
        "",
        "Business thresholds (ILLUSTRATIVE: an owner decision; the repository sets none)",
        table(business),
        f"Business view (ILLUSTRATIVE): {gate.overall_status(business)}",
    ]
    code = {"eligible": EXIT_OK, "provisional": EXIT_INCONCLUSIVE}.get(status, EXIT_FAIL)
    return "\n".join(lines), code


# --------------------------------------------------------------------------- ab

def cmd_ab(args: argparse.Namespace) -> tuple[str, int]:
    gates = load_gates()
    result = ab_noise.run_ab(args.baseline, args.candidate, gates, args.repeats, args.docs, args.target, args.comparator)
    bseeds = ab_noise.seeds_for(ab_noise.BASELINE_SEED_START, args.repeats)
    cseeds = ab_noise.seeds_for(ab_noise.CANDIDATE_SEED_START, args.repeats)
    band_rows = [[label, pct(bmin), pct(bmax), f"{100 * spread:.2f} pts", pct(cmin), pct(cmax), pct(pooled)]
                 for label, bmin, bmax, spread, cmin, cmax, pooled in result.band_rows]
    lines = [
        f"A/B: baseline '{args.baseline}' (seeds {bseeds[0]}..{bseeds[-1]}) vs candidate '{args.candidate}' "
        f"(seeds {cseeds[0]}..{cseeds[-1]}) | {args.docs} documents x {len(FIELDS)} fields per repeat | target: {args.target}",
        "Same frozen documents; only the reader noise is redrawn per repeat.",
        "",
        "Noise band (min to max over repeats)",
        render(["metric", "base min", "base max", "base spread", "cand min", "cand max", "cand pooled"],
               band_rows, args.csv, "lrrrrrr"),
        "",
        f"Target '{args.target}': {result.target_status}",
        "",
        "Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)",
        render(["gate", "value", "limit", "status", "detail"],
               [[g.name, g.value, g.limit, g.status, g.detail or g.rule] for g in result.gates],
               args.csv, "lrrll"),
        "",
        *[f"Warning: {w}" for w in result.warnings],
        f"VERDICT: {result.verdict}",
        *[f"- {reason}" for reason in result.reasons],
    ]
    code = {ab_noise.PASS: EXIT_OK, ab_noise.INCONCLUSIVE: EXIT_INCONCLUSIVE}.get(result.verdict, EXIT_FAIL)
    return "\n".join(lines), code


# -----------------------s-------------- traps

def dilution_arithmetic(fields: int = 40, docs: int = 50, bad_field_low: int = 50, other_low: int = 40) -> dict[str, float]:
    """The page 4 example: one field with all rows LOW inside a large form."""
    total = fields * docs
    low = bad_field_low + other_low
    return {"rows": total, "low": low, "form_rate": low / total, "field_rate": bad_field_low / docs}


def cmd_traps(args: argparse.Namespace) -> tuple[str, int]:
    gates = load_gates()
    tiny = _tiny(gates)
    d = dilution_arithmetic()
    lines = [
        "TRAP 1: a form-wide denominator hides a field-level LOW problem",
        "",
        f"1a. Arithmetic: 40 fields x 50 documents = {d['rows']:,.0f} rows. One field is LOW on 50 of 50 rows; "
        f"the other fields have 40 LOW rows of 1,950.",
        f"    Form-wide LOW rate = ({50} + {40}) / {d['rows']:,.0f} = {pct(d['form_rate'])}. That field's own LOW rate = {pct(d['field_rate'])}.",
        "",
        f"1b. Synthetic data: scenario region_miss (extraction misses the amount region on layout variants B and C), seed {args.seed}, "
        f"service comparator.",
    ]
    table = []
    reg_rows = baseline_rows = None
    for name in ("baseline", "region_miss"):
        rows, _ = _scored(name, args.seed, args.docs, SERVICE)
        if name == "region_miss":
            reg_rows = rows
        else:
            baseline_rows = rows
        s, a = summarize(rows), summarize(select(rows, field="amount"))
        table.append([name, ratio_cell(s["count.low_total"], s["confidence.rows"]), ratio_cell(a["count.low_total"], a["confidence.rows"])])
    lines += [render(["scenario", "form-wide LOW rate", "field amount LOW rate"], table, False, "lrr"), ""]
    assert reg_rows is not None and baseline_rows is not None
    lines += ["Per field, region_miss:", _field_table(reg_rows, tiny), TINY_NOTE.format(n=tiny), ""]
    business = gate.evaluate_business(summarize(reg_rows), per_field(reg_rows, FIELDS), gates)
    lines += ["Illustrative business thresholds on region_miss:",
              render(["gate", "value", "limit", "status", "rule"], [[r.name, r.value, r.limit, r.status, r.rule] for r in business], False, "lrrll"),
              "Rule: report LOW per form-field pair, with the count. A form-wide PASS can sit next to a field FAIL.",
              "",
              "TRAP 2: tiny n, 100 percent on 3 rows",
              "",
              f"2a. Scenario region_miss, field amount, by layout variant (seed {args.seed}); interval = Wilson 95 percent (demo addition)."]
    body = []
    for layout in ("A", "B", "C", None):
        rows = select(reg_rows, field="amount") if layout is None else select(reg_rows, field="amount", layout=layout)
        low = sum(r["confidence"] == "LOW" for r in rows)
        lo, hi = wilson_interval(low, len(rows))
        body.append([layout or "all", len(rows), low, pct(low / len(rows)) if rows else "n/a",
                     f"[{pct(lo)}, {pct(hi)}]" if rows else "n/a",
                     f"TINY-N ({len(rows)} < {tiny})" if is_tiny(len(rows), tiny) else ""])
    lines += [render(["layout", "rows", "LOW", "LOW rate", "95% interval", "flag"], body, False, "lrrrrl"), ""]
    p3, p4 = summarize(rows_from_counts(3, 0, 0, 0)), summarize(rows_from_counts(3, 1, 0, 0))
    lines += [
        f"2b. HIGH precision on 3 HIGH rows, all correct: {pct(p3['confidence.high_precision'])} (3/3). One more HIGH row that is wrong: "
        f"{pct(p4['confidence.high_precision'])} (3/4). One row moves the rate by {pct(1 / 3)} at n=3 and by {pct(1 / 60)} at n=60.",
        "Rule: always print the count; with a small denominator say 'directional', not 'proven'.",
    ]
    return "\n".join(lines), EXIT_OK


# --------------------------------------------------------------------------- CLI

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="run_demo.py", description=__doc__.split("\n\n")[0],
        epilog="Exit codes: 0 ok / PASS / eligible, 1 FAIL / blocked, 2 bad usage, 3 INCONCLUSIVE / provisional.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    names = sorted(SCENARIOS)

    def common(p: argparse.ArgumentParser, scenario: bool = True, comparator_help: str | None = None) -> None:
        if scenario:
            p.add_argument("--scenario", default="baseline", choices=names, help="named scenario (default: baseline)")
        p.add_argument("--comparator", choices=MODES, default=None,
                       help=comparator_help or "override the scenario's default comparator")
        p.add_argument("--docs", type=int, default=DEFAULT_DOCS, help="documents per repeat (default: %(default)s)")
        p.add_argument("--csv", action="store_true", help="print CSV instead of tables")

    sub.add_parser("scenarios", help="list the named scenarios").set_defaults(func=cmd_scenarios)

    p = sub.add_parser("compare", help="comparator tiers, service vs experiment")
    p.add_argument("--pairs", default=str(DATA_DIR / PAIRS_FILE), help="CSV of synthetic pairs (default: data/%s)" % PAIRS_FILE)
    p.add_argument("--csv", action="store_true", help="print CSV instead of a table")
    p.set_defaults(func=cmd_compare)

    p = sub.add_parser("metrics", help="confidence metrics with denominators")
    common(p)
    p.add_argument("--seed", type=int, default=DEFAULT_SEED, help="noise seed of the repeat (default: %(default)s)")
    p.add_argument("--cells-csv", help="score a cells CSV instead of generating (e.g. data/%s)" % CELLS_FILE)
    p.add_argument("--counts", type=int, nargs=4, metavar=("HIGH_OK", "HIGH_WRONG", "LOW_OK", "LOW_WRONG"),
                   help="compute the metrics from the four outcome counts")
    p.add_argument("--worked-example", action="store_true", help="the page 4 example: --counts 82 3 10 5")
    p.set_defaults(func=cmd_metrics)

    p = sub.add_parser("economics", help="review workload and risk (ILLUSTRATIVE parameters)")
    common(p, comparator_help="does not apply to economics (A is always service, B always experiment); rejected with exit 2")
    p.add_argument("--source", choices=("scenario", "worked-example"), default="scenario",
                   help="measured rates from a scenario (A service vs B experiment), or the page 5 worked example")
    p.add_argument("--repeats", type=int, default=3, help="repeats pooled for measured rates (default: %(default)s)")
    p.set_defaults(func=cmd_economics)

    p = sub.add_parser("gate", help="verified gates and ILLUSTRATIVE business thresholds for a scenario")
    common(p)
    p.add_argument("--repeats", type=int, default=3, help="repeats (default: %(default)s; fewer is provisional)")
    p.set_defaults(func=cmd_gate)

    p = sub.add_parser("ab", help="seeded repeats of baseline and candidate with a verdict")
    p.add_argument("--baseline", default="baseline", choices=names, help="baseline scenario (default: baseline)")
    p.add_argument("--candidate", required=True, choices=names, help="candidate scenario (use 'baseline' for an A/A check)")
    p.add_argument("--target", default="low_rate", choices=sorted(ab_noise.TARGETS), help="metric the change should improve")
    p.add_argument("--repeats", type=int, default=3, help="repeats per side (default: %(default)s; 1 = first pass only)")
    common(p, scenario=False)
    p.set_defaults(func=cmd_ab)

    p = sub.add_parser("traps", help="form-wide dilution and tiny n")
    p.add_argument("--seed", type=int, default=DEFAULT_SEED, help="noise seed (default: %(default)s)")
    p.add_argument("--docs", type=int, default=DEFAULT_DOCS, help="documents (default: %(default)s)")
    p.set_defaults(func=cmd_traps)
    return parser


def _usage_error(args: argparse.Namespace) -> str | None:
    """One-line message for an invalid option value, or None when the options are valid."""
    docs = getattr(args, "docs", None)
    if docs is not None and docs < 1:
        return "--docs must be at least 1"
    counts = getattr(args, "counts", None)
    if counts is not None:
        if min(counts) < 0:
            return "--counts values must be integers >= 0"
        if sum(counts) == 0:
            return "--counts must have at least one value >= 1 (all four are 0)"
    if args.command == "economics" and args.comparator is not None:
        return "--comparator does not apply to economics (A is always service, B always experiment)"
    return None


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if getattr(args, "repeats", 1) < 1:
        print("error: --repeats must be at least 1", file=sys.stderr)
        return 2
    message = _usage_error(args)
    if message:
        print(f"error: {message}", file=sys.stderr)
        return 2
    try:
        text, code = args.func(args)
    except (KeyError, ValueError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(text)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
