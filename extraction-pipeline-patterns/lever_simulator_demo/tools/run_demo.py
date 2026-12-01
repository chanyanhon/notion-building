#!/usr/bin/env python3
"""Lever simulator demo: one entry point, eight subcommands.

    world     the synthetic documents, layouts and reader error profiles
    levers    the six levers and the named scenarios (a scenario is a chain of levers)
    rules     the rule engine: types, parameters, worked examples, order and traps
    merge     lane merge semantics and a one-document trace
    evaluate  per-field, per-document, per-layout measures; regressions between two scenarios
    ab        A/A control, staged repeats (1 + 1, then 3 + 3), verdict PASS / FAIL / INCONCLUSIVE
    ladder    symptom to lever order and cost; the escalation loop in miniature
    traps     the four traps: reported document, contagion, pin from wrong ground truth, empty vs wrong by layout

Everything is synthetic. SIMULATION: effect sizes are invented.
Exit codes: 0 ok / PASS, 1 FAIL, 2 bad usage, 3 INCONCLUSIVE.
"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ab as ab_mod  # noqa: E402
import evaluate as E  # noqa: E402
import ladder  # noqa: E402
import levers as LV  # noqa: E402
import merge as M  # noqa: E402
import rules as R  # noqa: E402
import world as W  # noqa: E402
from common import (EXIT_FAIL, EXIT_INCONCLUSIVE, EXIT_OK, EXIT_USAGE, banner, pct, ratio, render, show)  # noqa: E402


def docs_default(gt_typo: bool = False) -> list[W.Doc]:
    return W.with_reported(W.generate_docs(gt_typo=gt_typo))


def _seeds(start: int, repeats: int) -> list[int]:
    return list(range(start, start + repeats))


# ----------------------------------------------------------------------------- world

def cmd_world(args: argparse.Namespace) -> tuple[str, int]:
    docs = docs_default()
    counts = {lay: sum(1 for d in docs if d.layout == lay) for lay in W.LAYOUTS}
    lines = [
        banner("WORLD: synthetic documents, layouts and noisy readers"),
        f"{len(docs)} documents (data seed {W.DATA_SEED}): " + ", ".join(f"layout {k} {v}" for k, v in counts.items())
        + f"; {len(W.FIELDS)} scored fields plus the meta field formTitle (used by trap 3 only).",
        f"Reported document: {W.reported_doc_id(docs)} (layout A, flagged hard for witnessName: the reader misses it most of the time).",
        "Readers: Lane A = whole page (also the validator); Lane B = crops. Every cell draws from its own stream seeded by "
        "(noise seed, document, lane, field), so runs are reproducible and a rate change moves a cell only where it crosses its draw.",
        "",
        "Fields and invented reader profiles  (fmt = right characters in the reader's own wrong format, a rule can fix it; "
        "wrong = misread, a rule cannot; empty = nothing read)",
    ]
    rows = []
    for name in W.FIELDS:
        a, b = W.RATES_A[name], W.RATES_B[name]
        present = " ".join(lay for lay in W.LAYOUTS if name in W.ROWS[lay])
        rows.append([name, W.FIELD_KIND[name], present, f"{a['fmt']:.2f} / {a['wrong']:.2f} / {a['empty']:.2f}",
                     f"{b['fmt']:.2f} / {b['wrong']:.2f} / {b['empty']:.2f}"])
    lines.append(render(["field", "kind", "printed on", "Lane A fmt/wrong/empty", "Lane B fmt/wrong/empty"], rows))
    lines += ["", "Row position of the crop-able fields (fraction of page height); the crops are calibrated on layout A"]
    pos = []
    for name in ("tickMark", "admissionDays", "witnessName"):
        pos.append([name] + [("%.2f-%.2f" % W.ROWS[lay][name]) if name in W.ROWS[lay] else "absent" for lay in W.LAYOUTS])
    lines.append(render(["field", *[f"layout {lay}" for lay in W.LAYOUTS]], pos))
    lines += ["", "Default Lane B crops (top-bottom, DPI 300): "
              + "; ".join(f"{c.name} {c.top:.2f}-{c.bottom:.2f} -> {', '.join(c.fields)}" for c in LV.CROPS_A),
              f"A crop taller than {W.DISTRACTOR_HEIGHT:.2f} of the page includes neighbouring rows (+{W.DISTRACTOR_WRONG:.2f} misread chance); "
              "a row only partly inside the crop is read clipped (wrong, not empty); a row fully outside is read empty."]
    lines += ["", f"First {args.show} documents (truth values; <IS> is the ideographic space U+3000, <null> is blank)"]
    sample = []
    for d in docs[: args.show]:
        sample.append([d.doc_id, d.layout] + [show(d.truth[f]) for f in ("holderName", "birthDate", "tickMark", "amount", "diagnoses",
                                                                      "witnessName", "admissionDays", "remarks")])
    lines.append(render(["doc", "lay", *W.FIELDS], sample))
    return "\n".join(lines), EXIT_OK


# ----------------------------------------------------------------------------- levers

def cmd_levers(args: argparse.Namespace) -> tuple[str, int]:
    docs = docs_default()
    lines = [banner("LEVERS: six levers, cheapest first; a scenario is a chain of levers")]
    lines.append(render(["#", "lever", "function", "lives in"], [[l["n"], l["lever"], l["function"], l["lives"]] for l in LV.LEVERS]))
    lines += [""]
    lines.append(render(["#", "blast radius", "undo"], [[l["n"], l["radius"], l["undo"]] for l in LV.LEVERS]))
    lines += [""]
    lines.append(render(["#", "cost"], [[l["n"], l["cost"]] for l in LV.LEVERS]))
    lines += ["", "Named scenarios"]
    lines.append(render(["scenario", "what it does"], [[n, LV.get_scenario(n, docs).description] for n in LV.SCENARIO_BUILDERS]))
    if args.scenario:
        cfg = LV.get_scenario(args.scenario, docs)
        lat = LV.simulated_latency(cfg)
        lines += ["", f"Scenario {cfg.name}: {cfg.description}",
                  f"  hints          : {', '.join(f'{h.hint_id}->{h.target} ({h.where}, strength {h.strength})' for h in cfg.hints) or 'none'}",
                  f"  Lane A rules   : {len(cfg.rules_a)} ({', '.join(sorted({r['type'] for r in cfg.rules_a})) or 'none'})",
                  f"  Lane B rules   : {len(cfg.rules_b)} ({', '.join(sorted({r['type'] for r in cfg.rules_b})) or 'none'})",
                  f"  second lane    : {'yes' if cfg.second_lane else 'no'}; crops: "
                  + (", ".join(f"{c.name} {c.top:.2f}-{c.bottom:.2f}" for c in cfg.crops) or "none")
                  + f"; margin {cfg.margin:.2f}; override fields: {', '.join(cfg.override_fields) or 'none'}",
                  f"  model          : {cfg.model}; Lane A DPI {cfg.dpi_a} (not wired for a whole-page profile: no effect)",
                  f"  code switches  : merge mode {cfg.merge_mode}; validator rules {cfg.validator_rules}; crop failure rate {cfg.crop_fail_rate}",
                  f"  simulated wall : {lat['wall_s']:.1f} s per document (Lane A {lat['lane_a_s']:.1f} s, Lane B {lat['lane_b_s']:.1f} s, {int(lat['crops'])} crop calls)"]
    return "\n".join(lines), EXIT_OK


# ----------------------------------------------------------------------------- rules

RULE_DOCS = {
    "strip_whitespace": ("(none)", "strip both ends of string values"),
    "normalize_whitespace": ("(none)", "coerce to str, U+3000 and any whitespace run become one space, strip"),
    "char_map": ("map", "replace single characters 1:1 (e.g. full-width brackets)"),
    "ideographic_spacing": ("(none)", "join space-separated tokens with U+3000 (one token: unchanged)"),
    "value_map": ("map, case_insensitive=true", "exact lookup on the stripped value, then lower-cased"),
    "slash_split_value_map": ("map, separator='/', join_with=' / '", "split, map each token (lower-cased key), rejoin: a list normaliser"),
    "pin_by_pattern": ("pattern, canonical, branches", "if the value matches, replace it with a fixed string"),
    "null_if_in": ("values, case_insensitive=true", "stripped value in the set becomes null"),
    "regex_replace": ("pattern, repl", "re.sub on every string target"),
    "code_normalize": ("strip_chars_pattern, uppercase=true", "drop whitespace and hyphens, upper-case"),
    "conditional_null": ("when_field + when_values_in | when_present", "null the targets when another field matches or is present/absent"),
    "presence_to_label": ("true_label='Signed', false_values", "mark to label, false-ish to null"),
    "unicode_normalize": ("form='NFKC'", "unicodedata.normalize"),
    "pad_slash_date": ("pattern", "2025/2/7 to 2025-02-07 (zero-pads)"),
    "set_constant": ("value", "overwrite with a literal, even when the value is null"),
    "default_if_empty": ("value", "null or blank becomes the literal; non-empty values untouched"),
    "era_date_convert": ("mappings, era_base_years, drop_source_fields=true", "era text to ISO into the target field if it parses; drop the raw field"),
}


def _rule_examples() -> list[tuple[str, dict, dict]]:
    ie = "\u3000"
    return [
        ("whitespace", {"type": "normalize_whitespace", "fields": ["a"]}, {"a": f" Aoki{ie} Mina "}),
        ("ideographic spacing", {"type": "ideographic_spacing", "fields": ["a"]}, {"a": "Aoki Mina"}),
        ("width / char map", {"type": "char_map", "fields": ["a"], "params": {"map": {"\uff08": "(", "\uff09": ")"}}}, {"a": "x\uff08y\uff09"}),
        ("width normalisation", {"type": "unicode_normalize", "fields": ["a"]}, {"a": "\uff11\uff12\uff13"}),
        ("default_if_empty", {"type": "default_if_empty", "fields": ["a"], "params": {"value": "No"}}, {"a": None}),
        ("default_if_empty (blank text)", {"type": "default_if_empty", "fields": ["a"], "params": {"value": "No"}}, {"a": "  "}),
        ("list split + map", {"type": "slash_split_value_map", "fields": ["a"], "params": {"map": {"htn": "hypertension"}}}, {"a": "HTN/diabetes"}),
        ("list split (comma: not handled)", {"type": "slash_split_value_map", "fields": ["a"], "params": {"map": {"htn": "hypertension"}}}, {"a": "HTN, diabetes"}),
        ("conditional_null (present)", {"type": "conditional_null", "fields": ["b"], "params": {"when_field": "a", "when_present": True}}, {"a": "03-1234", "b": "old"}),
        ("conditional_null (value)", {"type": "conditional_null", "fields": ["b"], "params": {"when_field": "a", "when_values_in": ["self"]}}, {"a": "Self", "b": "sig"}),
        ("era date", {"type": "era_date_convert", "params": {"mappings": [{"raw_field": "raw", "target_field": "d"}], "era_base_years": LV.ERA_BASE}},
         {"raw": "S59\u5e743\u67087\u65e5", "d": "1990-01-01"}),
        ("era date, year one", {"type": "era_date_convert", "params": {"mappings": [{"raw_field": "raw", "target_field": "d"}], "era_base_years": LV.ERA_BASE}},
         {"raw": "R\u5143\u5e745\u670810\u65e5", "d": None}),
        ("era date, unparseable keeps own value", {"type": "era_date_convert", "params": {"mappings": [{"raw_field": "raw", "target_field": "d"}], "era_base_years": LV.ERA_BASE}},
         {"raw": "S5?\u5e74", "d": "1984-04-04"}),
        ("era date, day 31 in a 30-day month passes", {"type": "era_date_convert", "params": {"mappings": [{"raw_field": "raw", "target_field": "d"}], "era_base_years": LV.ERA_BASE}},
         {"raw": "H2\u5e744\u670831\u65e5", "d": None}),
        ("value_map", {"type": "value_map", "fields": ["a"], "params": {"map": LV.TICK_MAP}}, {"a": "Y"}),
        ("null_if_in", {"type": "null_if_in", "fields": ["a"], "params": {"values": ["n/a", "none", "-"]}}, {"a": " N/A "}),
        ("regex_replace", {"type": "regex_replace", "fields": ["a"], "params": {"pattern": r"\s*days?$", "repl": ""}}, {"a": "5 days"}),
        ("code_normalize", {"type": "code_normalize", "fields": ["a"]}, {"a": "ab-12 34"}),
        ("pad_slash_date", {"type": "pad_slash_date", "fields": ["a"]}, {"a": "2025/2/7"}),
        ("set_constant", {"type": "set_constant", "fields": ["a"], "params": {"value": "Claim"}}, {"a": None}),
        ("pin_by_pattern (match)", {"type": "pin_by_pattern", "fields": ["a"], "params": {"pattern": "Claim", "canonical": "Medical Claim Form"}}, {"a": "Claim form"}),
        ("pin_by_pattern (no match: case differs)", {"type": "pin_by_pattern", "fields": ["a"], "params": {"pattern": "Claim", "canonical": "Medical Claim Form"}}, {"a": "claim form"}),
        ("presence_to_label", {"type": "presence_to_label", "fields": ["a"]}, {"a": "x"}),
        ("no new keys", {"type": "set_constant", "fields": ["missing"], "params": {"value": "x"}}, {"a": "1"}),
        ("fields null = every key", {"type": "strip_whitespace", "fields": None}, {"a": " 1 ", "b": " 2 "}),
    ]


def cmd_rules(args: argparse.Namespace) -> tuple[str, int]:
    lines = [banner("RULES: a small engine that mirrors the service's rule registry (17 of the 23 registered types)")]
    lines += ["Rules run strictly in list order; `fields` null means every key present; a rule never adds a key (the era rule writes its target "
              "on purpose); an unknown type raises an error. Each lane and the validator run the rules of their OWN bundle.",
              "Not implemented here (product-line specific or date dependent): strip_cjk_inner_spaces, strip_trailing_cjk_note, "
              "confusable_date_normalize, policy_backdating, hk_id_normalize, fna_objectives.",
              "At the time of writing no bundled profile of the service uses pin_by_pattern or set_constant (checked by searching the profile JSON).",
              "", "Implemented types and parameters"]
    lines.append(render(["type", "params", "what it does"], [[t, *RULE_DOCS[t]] for t in R.RULE_TYPES]))
    lines += ["", "Worked examples (invented data; <IS> = ideographic space U+3000, <null> = null)"]
    rows = []
    for label, rule, fields in _rule_examples():
        out = R.run_rules(fields, [rule])
        rows.append([label, rule["type"], ", ".join(f"{k}={show(v)}" for k, v in fields.items()), ", ".join(f"{k}={show(v)}" for k, v in out.items())])
    lines.append(render(["case", "rule", "input", "output"], rows))
    ie = "\u3000"
    right = R.run_rules({"n": f"Aoki{ie} Mina"}, [{"type": "normalize_whitespace"}, {"type": "ideographic_spacing"}])
    wrong = R.run_rules({"n": f"Aoki{ie} Mina"}, [{"type": "ideographic_spacing"}, {"type": "normalize_whitespace"}])
    lines += ["", "Order is semantics (same two rules, same input " + show(f"Aoki{ie} Mina") + ")",
              f"  normalize_whitespace then ideographic_spacing -> {show(right['n'])}",
              f"  ideographic_spacing then normalize_whitespace -> {show(wrong['n'])}   (the second rule destroys the first rule's work)"]
    cond_before = R.run_rules({"t": "Self", "s": "sig"}, [{"type": "conditional_null", "fields": ["s"], "params": {"when_field": "t", "when_values_in": ["self"]}},
                                                         {"type": "value_map", "fields": ["t"], "params": {"map": {"self": "S"}}}])
    cond_after = R.run_rules({"t": "Self", "s": "sig"}, [{"type": "value_map", "fields": ["t"], "params": {"map": {"self": "S"}}},
                                                        {"type": "conditional_null", "fields": ["s"], "params": {"when_field": "t", "when_values_in": ["self"]}}])
    lines += ["A rule that reads another field sees the CURRENT value of that field (trigger 'self', then a value_map renames it to S)",
              f"  conditional_null first, value_map after  -> s={show(cond_before['s'])}",
              f"  value_map first, conditional_null after -> s={show(cond_after['s'])}   (the trigger no longer matches)"]
    try:
        R.run_rules({"a": "1"}, [{"type": "strip_whitspace", "fields": ["a"]}])
    except ValueError as exc:
        lines += ["", f"A typo in a rule type is loud: ValueError: {exc}"]
    lines += ["", f"The shipping rule set of this demo (Lane A, {len(LV.RULES_A)} rules, in order): "
              + "; ".join(f"{r['type']}({', '.join(r['fields']) if r.get('fields') else 'all'})" for r in LV.RULES_A),
              f"The Lane B rule set ({len(LV.RULES_B)} rules): " + "; ".join(f"{r['type']}({', '.join(r['fields'])})" for r in LV.RULES_B)]
    return "\n".join(lines), EXIT_OK


# ----------------------------------------------------------------------------- merge

def cmd_merge(args: argparse.Namespace) -> tuple[str, int]:
    lines = [banner("MERGE: the two merges of the two-lane design")]
    if args.doc:
        docs = docs_default()
        cfg = LV.get_scenario(args.scenario, docs)
        doc, st = E.trace_document(cfg, docs, args.doc, args.seed)
        lines += [f"Trace of {doc.doc_id} (layout {doc.layout}) under scenario {cfg.name}, noise seed {args.seed}", ""]
        names = [n for n in (*W.FIELDS, *W.SCAFFOLD_FIELDS) if n in st.lane_a_raw]
        def cell(values: dict, name: str) -> str:
            return show(values[name]) if name in values else "(absent)"

        rows = [[n, show(doc.truth.get(n)), cell(st.lane_a_raw, n), cell(st.lane_a, n), cell(st.lane_b_merged, n),
                 cell(st.lane_b, n), cell(st.final, n)] for n in names]
        lines.append(render(["field", "truth", "A raw", "A after A-rules", "B crops merged", "B after B-rules", "final"], rows))
        if st.segments:
            lines += ["", "Crop calls: " + "; ".join(f"{s.segment_id}: " + (f"ERROR ({s.error})" if s.error else ", ".join(f"{k}={show(v)}" for k, v in s.fields.items()))
                                                       for s in st.segments)]
            lines.append(f"Override scope: {', '.join(cfg.override_fields)}; protected (failed crops): {', '.join(sorted(st.protected)) or 'none'}")
        return "\n".join(lines), EXIT_OK

    lines += ["", "1. Across lanes: override_fields (current service rule) against the older non-null-only merge",
              "   Lane B is the trusted reader for the override fields: its value replaces Lane A's even when it is null,",
              "   except for the fields of a crop whose model call failed (a failed call is not 'the cell is empty')."]
    cases = [("Lane B reads a value", "wrong-A", "right-B", True, False), ("Lane B reads null (crop ran, row not inside)", "right-A", None, True, False),
             ("Lane B null, crop call FAILED", "right-A", None, True, True),
             ("Field outside the override scope", "right-A", None, False, False), ("Lane B did not return the key", "right-A", None, True, False)]
    rows = []
    for label, base, overlay, scope, failed in cases:
        has_key = label != "Lane B did not return the key"
        cur, leg, why = M.explain_cell(base, overlay, scope, failed, overlay_has_key=has_key)
        rows.append([label, show(base), show(overlay) if has_key else "(key missing)", "yes" if scope else "no", "yes" if failed else "no", show(cur), show(leg), why])
    lines.append(render(["case", "Lane A", "Lane B", "in scope", "crop failed", "current", "legacy", "why (current)"], rows))
    lines += ["", "   The legacy merge keeps a wrong Lane A value when Lane B returns null, so a crop that misses a layout is silent;",
              "   the current merge makes the miss loud (an empty field). Numbers measured under the legacy rule are not comparable with new runs."]
    segs = [M.SegmentResult("topBand", {"x": None, "y": "from-top"}), M.SegmentResult("bottomBand", {"x": "from-bottom", "y": "from-bottom"}),
            M.SegmentResult("extraBand", {"x": None, "y": None, "z": None})]
    merged = M.merge_segments(segs)
    lines += ["", "2. Inside one lane: merge_segments (first non-null value in segment order wins; null only if every segment is null)",
              "   segments: topBand {x null, y 'from-top'}; bottomBand {x 'from-bottom', y 'from-bottom'}; extraBand {x, y, z all null}",
              "   merged: " + ", ".join(f"{k}={show(v)}" for k, v in merged.items()) + "   (y: the earlier band wins when both read something)"]
    raw_b = {"witnessName": "Kato  Haru "}
    with_rules = R.run_rules(raw_b, [{"type": "normalize_whitespace", "fields": ["witnessName"]}])
    lines += ["", "3. Each lane applies its OWN rules before the merge (a rule in Lane A's bundle does nothing for a Lane B value)",
              f"   Lane A rules normalise whitespace; Lane B raw value '{raw_b['witnessName']}' (two spaces inside, one trailing)",
              f"   Lane B profile without the rule: overlay = '{raw_b['witnessName']}' replaces Lane A's clean value",
              f"   Lane B profile with the rule   : overlay = '{with_rules['witnessName']}'",
              "   Try: python3 tools/run_demo.py evaluate --scenario second_lane   (no Lane B rules: tickMark and admissionDays regress)"]
    lines += ["", "Trace one document: python3 tools/run_demo.py merge --doc D004 --scenario second_lane_failures --seed 101"]
    return "\n".join(lines), EXIT_OK


# ----------------------------------------------------------------------------- evaluate

def _pooled_for(cfg: LV.Config, docs: Sequence[W.Doc], seeds: Sequence[int], include_meta: bool = False):
    runs = E.run_repeats(cfg, docs, seeds, include_meta)
    return runs, E.pooled(runs)


def cmd_evaluate(args: argparse.Namespace) -> tuple[str, int]:
    docs = docs_default()
    seeds = [args.seed] if args.seed is not None else _seeds(E.BASELINE_SEEDS[0], args.repeats)
    cfg = LV.get_scenario(args.scenario, docs)
    runs, cells = _pooled_for(cfg, docs, seeds)
    n_run = len(runs)
    lines = [banner(f"EVALUATE: scenario {cfg.name}"), cfg.description,
             f"Seeds {seeds[0]}..{seeds[-1]} ({n_run} run(s), counts pooled) | {len(docs)} documents x {len(W.FIELDS)} fields per run | reference: the ground truth file",
             ""]
    right, n = E.combined(E.by_field(cells))
    lines.append(f"Overall exact: {ratio(right, n)}")
    conf = E.confidence_summary(cells)
    rows = []
    for name in W.FIELDS:
        fc = [c for c in cells if c.field == name]
        r, k = E.accuracy(fc)
        low = sum(1 for c in fc if c.confidence == "LOW")
        hw = sum(1 for c in fc if c.confidence == "HIGH" and not E.same(c.pred, c.ref))
        rows.append([name, ratio(r, k), f"{low}/{k}", f"{hw}/{k}"])
    lines += ["", "Per field (the count is always next to the rate)", render(["field", "exact", "LOW rows", "HIGH-wrong rows"], rows, "lrrr")]
    lay_rows = [[lay, ratio(r, k)] for lay, (r, k) in E.by_layout(cells).items()]
    lines += ["", "Per layout", render(["layout", "exact"], lay_rows, "lr")]
    fp, bn = E.blank_false_positives(cells)
    lines += ["", f"Blank false positives (the reference is blank, a value was written): {ratio(fp, bn)}",
              f"Confidence: LOW rows {ratio(conf['low'], conf['rows'])}; escaped HIGH-wrong {ratio(conf['high_wrong'], conf['rows'])}"]
    classes = Counter(E.classify(c.pred, c.ref) for c in cells)
    lines.append("Cell classes: " + ", ".join(f"{k} {v}" for k, v in sorted(classes.items())))
    per_doc = sorted(E.by_document(cells).items(), key=lambda kv: (kv[1][0] / kv[1][1], kv[0]))[:5]
    layout_of = {d.doc_id: d.layout for d in docs}
    lines += ["", "Lowest five documents", render(["document", "layout", "exact"], [[d, layout_of[d], ratio(r, k)] for d, (r, k) in per_doc], "llr")]
    lat = runs[0].latency
    lines.append(f"Simulated wall time per document: {lat['wall_s']:.1f} s (Lane A {lat['lane_a_s']:.1f} s, Lane B {lat['lane_b_s']:.1f} s); failed crop calls: {sum(r.failed_crops for r in runs)}")
    if args.against:
        base_cfg = LV.get_scenario(args.against, docs)
        base_runs = E.run_repeats(base_cfg, docs, seeds)
        # the comparison sides must not share noise streams: shift the candidate seeds by 100 like the A/B tool does
        cand_runs = E.run_repeats(cfg, docs, [s + 100 for s in seeds])
        reg, imp = E.regressions(base_runs, cand_runs), E.improvements(base_runs, cand_runs)
        lines += ["", f"Against {base_cfg.name} (baseline seeds {seeds[0]}..{seeds[-1]}, candidate seeds {seeds[0] + 100}..{seeds[-1] + 100})",
                  f"Regressions (right in every baseline repeat, wrong in every candidate repeat): {len(reg)}",
                  *(f"  {d} {f}: baseline {b:.2f} -> candidate {c:.2f}" for d, f, b, c in reg[:20]),
                  f"Improvements (wrong in every baseline repeat, right in every candidate repeat): {len(imp)}"]
        by_f = Counter(f for _, f, _, _ in imp)
        lines.append("  by field: " + (", ".join(f"{k} {v}" for k, v in sorted(by_f.items())) or "none"))
    return "\n".join(lines), EXIT_OK


# ----------------------------------------------------------------------------- ab

def cmd_ab(args: argparse.Namespace) -> tuple[str, int]:
    docs = docs_default()
    base_cfg, cand_cfg = LV.get_scenario(args.baseline, docs), LV.get_scenario(args.candidate, docs)
    res = ab_mod.run_ab(base_cfg, cand_cfg, docs, args.repeats, args.target, args.accept or ())
    bs, cs = _seeds(E.BASELINE_SEEDS[0], args.repeats), _seeds(E.CANDIDATE_SEEDS[0], args.repeats)
    kind = " (A/A control: the same configuration on both sides)" if args.baseline == args.candidate else ""
    lines = [banner(f"A/B: baseline '{args.baseline}' vs candidate '{args.candidate}'{kind}"),
             f"Baseline seeds {bs[0]}..{bs[-1]} | candidate seeds {cs[0]}..{cs[-1]} | {len(docs)} documents x {len(W.FIELDS)} fields per repeat | target: {args.target}",
             "Same frozen documents; only the reader noise is redrawn per repeat.", "",
             "Noise band of the target (min to max over repeats)",
             render(["", "min", "max", "spread"], [["baseline", pct(res.base_band[0]), pct(res.base_band[1]), f"{100 * (res.base_band[1] - res.base_band[0]):.1f} pts"],
                                                  ["candidate", pct(res.cand_band[0]), pct(res.cand_band[1]), f"{100 * (res.cand_band[1] - res.cand_band[0]):.1f} pts"]], "lrrr"),
             f"Candidate pooled target: {pct(res.cand_pooled)}", "", f"Target '{args.target}': {res.target_status}", "",
             "Gates (candidate pooled against the WORST baseline run)",
             render(["gate", "value", "limit", "status", "detail"], [[g.name, g.value, g.limit, g.status, g.detail] for g in res.gates], "lrlll")]
    if res.regressed:
        lines += ["", f"Regressing cells ({len(res.regressed)}): " + ", ".join(f"{d}:{f}" + (" [accepted]" if f"{d}:{f}" in res.accepted else "") for d, f, _, _ in res.regressed[:12])
                  + (" ..." if len(res.regressed) > 12 else "")]
    if res.improved:
        by_f = Counter(f for _, f, _, _ in res.improved)
        lines.append(f"Improving cells ({len(res.improved)}): " + ", ".join(f"{k} {v}" for k, v in sorted(by_f.items())))
    lines += ["", f"Simulated wall time per document: baseline {res.latency[0]:.1f} s, candidate {res.latency[1]:.1f} s",
              f"VERDICT: {res.verdict}", *[f"- {r}" for r in res.reasons]]
    code = {ab_mod.PASS: EXIT_OK, ab_mod.INCONCLUSIVE: EXIT_INCONCLUSIVE}.get(res.verdict, EXIT_FAIL)
    return "\n".join(lines), code


# ----------------------------------------------------------------------------- ladder

def cmd_ladder(args: argparse.Namespace) -> tuple[str, int]:
    docs = docs_default()
    lines = [banner("LADDER: symptom to lever order and cost")]
    if args.escalate:
        view, rounds, outcome = ladder.escalate(docs)
        lines += [f"ESCALATION LOOP on {view['doc']} (reported document, hard for witnessName), signCrop, {ladder.PROBE_RUNS} runs per arm; at most 3 rounds, "
                  "the user is told at the start of each round. A probe pass is a hypothesis, not a fix.", "",
                  "Step 1. View: control arm and diagnostic arm (the extra viewing field), same session",
                  f"  control    : {view['control']}/{ladder.PROBE_RUNS} exact, classes {dict(sorted(view['control_classes'].items()))}",
                  f"  diagnostic : {view['diagnostic']}/{ladder.PROBE_RUNS} exact, classes {dict(sorted(view['diagnostic_classes'].items()))}",
                  f"  Fisher exact p = {view['p']:.4f}  ->  observer effect: the viewing aid itself changes behaviour (p < 0.10 with 8+ runs per arm)",
                  "  release documents, 8 runs each, control vs diagnostic: "
                  + ", ".join(f"{d} {view['release_control'][d]}->{view['release_diag'][d]}" for d in view['release_control']),
                  "  The diagnostic arm explains where to look; it never scores and is never shipped (it broke release documents).", ""]
        for r in rounds:
            lines += [f"Round {r.number}: hint change '{r.what}' (strength {r.strength:.2f}, one change per round, keep the hint file and its hash)",
                      f"  Step 3. Predict without the field, ONE pass: candidate {r.candidate_exact}/{ladder.PROBE_RUNS} vs same-session baseline {r.baseline_exact}/{ladder.PROBE_RUNS}, "
                      f"Fisher p = {r.p:.4f}; clearly better (>= +3 exact and p < {ladder.CLEAR_GAIN_P}): {'yes' if r.clear else 'no'}"]
            if r.release_rows:
                lines.append("  Step 4. Audit, then 5 release documents x 8 runs, baseline -> candidate: "
                             + ", ".join(f"{d} {b}->{a}" for d, b, a in r.release_rows))
            lines.append(f"  Outcome: {r.outcome}")
        lines += ["", outcome, "Record each round: hint hash, n, exact rates, failure classes, hypothesis (no values), regressing documents."]
        return "\n".join(lines), EXIT_OK
    if args.field:
        diag = ladder.diagnose_field(docs, args.field, args.scenario)
        lines += [f"Field {args.field} under scenario {args.scenario}: error classes over seeds {E.BASELINE_SEEDS[0]}..{E.BASELINE_SEEDS[-1]}: "
                  + ", ".join(f"{k} {v}" for k, v in sorted(diag.classes.items())),
                  "Empty reads per layout: " + ", ".join(f"{lay} {e}/{n}" for lay, (e, n) in diag.empties_by_layout.items()),
                  f"Diagnosis: {diag.symptom} ({diag.reason})", ""]
        if args.scenario == "baseline" and diag.symptom in ("format", "era", "layout_contradiction"):
            after = ladder.diagnose_field(docs, args.field, "shipping_rules")
            lines[-1:] = ["After the rule lever (scenario shipping_rules) the field reads: " + ", ".join(f"{k} {v}" for k, v in sorted(after.classes.items())),
                          f"Re-measured diagnosis: {after.symptom} ({after.reason}); the next lever follows that symptom: "
                          f"python3 tools/run_demo.py ladder --symptom {after.symptom}" if after.symptom != "none" else "Re-measured: no errors left.", ""]
        symptom = diag.symptom
    else:
        symptom = args.symptom
    if symptom == "none":
        return "\n".join(lines + ["Nothing to pull."]), EXIT_OK
    if symptom is None:
        lines += ["Symptoms (page 2 table)", render(["key", "symptom", "owning layer", "first step"],
                                                   [[k, v[0], v[1], v[2][0][0] + (" " + LV_name(v[2][0][0]))] for k, v in ladder.SYMPTOMS.items()])]
        return "\n".join(lines), EXIT_OK
    try:
        steps = ladder.recommend(symptom)
    except KeyError as exc:
        return str(exc), EXIT_USAGE
    text, bucket, _ = ladder.SYMPTOMS[symptom]
    lines += [f"Symptom: {text}", f"Owning layer: {bucket}", "Recommended order (stop as soon as it works for every document; measure every document):",
              render(["step", "lever", "name", "why", "undo", "simulated latency"],
                     [[s["order"], s["lever"], s["name"], s["why"], s["undo"], s["latency"]] for s in steps])]
    return "\n".join(lines), EXIT_OK


def LV_name(key: str) -> str:
    return {l["n"]: l["lever"] for l in LV.LEVERS}.get(key, {"E": "Escalation loop", "STOP": "Stop and ask"}.get(key, key))


# ----------------------------------------------------------------------------- traps

def _non_target_rate(cells: Sequence[E.Cell], target: str) -> float:
    chosen = [c for c in cells if c.field != target]
    return sum(1 for c in chosen if E.same(c.pred, c.ref)) / len(chosen)


def cmd_traps(args: argparse.Namespace) -> tuple[str, int]:
    docs = docs_default()
    ship = LV.get_scenario("shipping_rules", docs)
    lines = [banner("TRAPS: four ways a lever looks good and is not")]

    # ---- trap 1
    overfit = LV.get_scenario("hint_overfit", docs)
    reported = W.reported_doc_id(docs)
    res1 = ab_mod.run_ab(ship, overfit, docs, 3, "witnessName")
    base_runs, cand_runs = E.run_repeats(ship, docs, _seeds(101, 3)), E.run_repeats(overfit, docs, _seeds(201, 3))
    truth = next(d for d in docs if d.doc_id == reported).truth["witnessName"]

    def reads(runs, doc_id):
        return [next(c for c in r.cells if c.doc == doc_id and c.field == "witnessName") for r in runs]

    rb, rc = reads(base_runs, reported), reads(cand_runs, reported)
    lines += ["", "TRAP 1: fix the reported document (a hint that uses its own characters)",
              f"Reported document {reported}, field witnessName, truth {show(truth)}",
              f"  baseline reads : {' | '.join(show(c.pred) for c in rb)}   -> {sum(E.same(c.pred, c.ref) for c in rb)}/3 right",
              f"  candidate reads: {' | '.join(show(c.pred) for c in rc)}   -> {sum(E.same(c.pred, c.ref) for c in rc)}/3 right",
              "  On the reported document alone the hint looks like a clean fix. Now the whole set, every document:"]
    reg_rows = []
    for d, f, b, c in res1.regressed:
        doc = next(x for x in docs if x.doc_id == d)
        cand_read = next(x for x in cand_runs[0].cells if x.doc == d and x.field == f)
        reg_rows.append([d, doc.layout, f, show(doc.truth[f]), show(cand_read.pred)])
    lines.append(render(["regressing document", "layout", "field", "truth", "candidate read"], reg_rows))
    lines += [f"  Documents that regressed in every repeat: {len(res1.regressed)}. Target accuracy {pct(res1.base_band[0])}..{pct(res1.base_band[1])} (baseline band) vs "
              f"{pct(res1.cand_band[0])}..{pct(res1.cand_band[1])} (candidate band): {res1.target_status}.",
              f"  A/B verdict on the whole set: {res1.verdict} ({len(res1.regressed)} documents regressed in every repeat; the per-document regression gate is {[g.status for g in res1.gates if g.name.startswith('per-document')][0]}).",
              "  Rule: a pass on the reported document is a hypothesis; the other documents decide. A hint that names this document's characters is overfitting."]

    # ---- trap 2
    lines += ["", "TRAP 2: contagion through a shared prompt (the same general hint, four wordings; target witnessName)"]
    rows = []
    aa = ab_mod.run_ab(ship, ship, docs, 3, "witnessName")
    rows.append(["A/A control (no change)", "-", "-", pct(aa.cand_pooled), f"{len(aa.regressed)}", aa.verdict])
    for variant in LV.SHARED_VARIANTS:
        cfg = LV.shared_hint_config(docs, variant)
        hint = cfg.hints[0]
        res = ab_mod.run_ab(ship, cfg, docs, 3, "witnessName")
        moved = ", ".join(LV.contaminated_fields(hint)) if LV.is_contaminating(hint) else "none"
        rows.append([f"{variant} (shared prompt)", "yes" if LV.is_contaminating(hint) else "no", moved, pct(res.cand_pooled), f"{len(res.regressed)}", res.verdict])
    lever4 = ab_mod.run_ab(ship, LV.get_scenario("crop_edge", docs), docs, 3, "witnessName")
    rows.append(["second lane crop for the field (config only)", "n/a", "none (override fields only)", pct(lever4.cand_pooled), f"{len(lever4.regressed)}", lever4.verdict])
    lines.append(render(["candidate", "flips other fields", "fields moved", "target pooled", "regressing cells", "verdict"], rows))
    lines += [f"  Baseline target band {pct(aa.base_band[0])}..{pct(aa.base_band[1])}. In this simulation {sum(LV.is_contaminating(LV.shared_hint_config(docs, v).hints[0]) for v in LV.SHARED_VARIANTS)} of 4 wordings "
              "flip other fields (page 5 quotes one case where 3 of 4 did; here the split is set by the hint id). The flips are deterministic: the same cells move in every repeat.",
              "  Rule: any edit of a shared prompt needs the whole-form numbers and an A/A control; one sparse field belongs in a crop, not in the shared prompt."]

    # ---- trap 3
    typo_docs = docs_default(gt_typo=True)
    base3 = LV.get_scenario("baseline", typo_docs)
    pin3 = LV.get_scenario("pin_gt_typo", typo_docs)
    run_b = E.simulate(base3, typo_docs, 101, include_meta=True)
    hits, rows_n, suspect = E.suspect_ground_truth(run_b, "formTitle")

    def title_stats(cfg):
        run = E.simulate(cfg, typo_docs, 101, include_meta=True)
        cells = [c for c in run.cells if c.field == "formTitle"]
        vs_gt = sum(E.same(c.pred, c.ref) for c in cells)
        vs_truth = sum(E.same(c.pred, c.truth) for c in cells)
        high = sum(1 for c in cells if c.confidence == "HIGH")
        high_wrong = sum(1 for c in cells if c.confidence == "HIGH" and not E.same(c.pred, c.truth))
        return len(cells), vs_gt, vs_truth, high, high_wrong

    older = replace(pin3, name="pin_gt_typo (validator without rules)", validator_rules="none")
    rows = []
    for label, cfg in (("no pin", base3), ("pin copied from the ground truth", pin3), ("same pin, older validator that skipped rules", older)):
        n, gt, tr, hi, hw = title_stats(cfg)
        rows.append([label, ratio(gt, n), ratio(tr, n), f"{hi}/{n}", f"{hw}/{n}"])
    lines += ["", "TRAP 3: a pin copied from wrong ground truth (formTitle; the ground truth file has the same typo on every row)",
              render(["configuration", "exact vs ground truth file", "exact vs the real form", "HIGH rows", "HIGH and wrong vs the real form"], rows, "lrrrr"),
              f"  Ground-truth audit on the no-pin run: primary and validator agree with each other and differ from the ground truth on {hits}/{rows_n} rows: suspect ground truth = {suspect}.",
              "  The pin raises the score to 100 percent against the ground truth while the real form is now wrong on every row; with the current service the validator runs the same rules, "
              "so it agrees and the wrong title is HIGH.",
              "  With a validator that skipped the rules (the older behaviour page 6 describes) the same pin made every row LOW. Either way: check the reference before copying a value out of it."]

    # ---- trap 4
    lines += ["", "TRAP 4: empty vs wrong by layout (field admissionDays: its row sits higher on layout B than the crops assume)"]
    rows = []
    summary = []
    for name in ("second_lane_rules", "crop_margin", "crop_edge"):
        cfg = LV.get_scenario(name, docs)
        runs, cells = _pooled_for(cfg, docs, _seeds(101, 3))
        table = E.crosstab(cells, "admissionDays")
        for lay, counts in table.items():
            n = sum(counts.values())
            rows.append([name, lay, n, counts["exact"], counts["empty"], counts["wrong"], counts["false_fill"]])
        r, k = E.accuracy([c for c in cells if c.field == "admissionDays"])
        fr, fk = E.combined(E.by_field(cells))
        if name == "second_lane_rules":
            empty_b, cells_b = table["B"]["empty"], sum(table["B"].values())
        summary.append([name, ratio(r, k), ratio(fr, fk), f"{runs[0].latency['lane_b_s']:.1f} s", f"{runs[0].latency['wall_s']:.1f} s"])
    lines.append(render(["scenario", "layout", "cells", "exact", "empty", "wrong", "false fill"], rows, "llrrrrr"))
    lines += ["", render(["scenario", "admissionDays exact (all layouts)", "form exact (all fields)", "Lane B time", "wall"], summary, "lrrrr"),
              f"  Wrong reads scatter; EMPTY reads cluster on one layout: in second_lane_rules admissionDays is {empty_b}/{cells_b} empty on layout B and fine elsewhere, "
              f"yet the all-layout figure ({summary[0][1]}) only looks mediocre. crop_margin reaches layout B but its taller crops add distractors (wrong on layout A rises) and Lane B time; "
              "crop_edge moves one edge, reads layout B and keeps the crop under the distractor height. Wall time stays the same while Lane B is faster than Lane A: concurrency hides the cost until it does not.",
              "  Rule: after adding or moving a crop, cross-tabulate empty vs wrong by layout, and render the crop for one document of every layout."]
    return "\n".join(lines), EXIT_OK


# ----------------------------------------------------------------------------- main

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 ok / PASS, 1 FAIL, 2 usage, 3 INCONCLUSIVE.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("world", help="documents, layouts and reader profiles")
    p.add_argument("--show", type=int, default=6, help="how many documents to list (default 6)")
    p = sub.add_parser("levers", help="the six levers and the scenarios")
    p.add_argument("--scenario", help="describe one scenario in detail")
    sub.add_parser("rules", help="the rule engine")
    p = sub.add_parser("merge", help="merge semantics; --doc traces one document")
    p.add_argument("--doc")
    p.add_argument("--scenario", default="second_lane_rules")
    p.add_argument("--seed", type=int, default=101)
    p = sub.add_parser("evaluate", help="measure one scenario")
    p.add_argument("--scenario", default="baseline")
    p.add_argument("--repeats", type=int, default=3, help="repeats with seeds 101.. (default 3)")
    p.add_argument("--seed", type=int, help="one single run with this seed")
    p.add_argument("--against", help="list regressions and improvements against this scenario")
    p = sub.add_parser("ab", help="A/B with seeded repeats and a verdict")
    p.add_argument("--baseline", default="shipping_rules")
    p.add_argument("--candidate", required=True)
    p.add_argument("--target", default="form", help="'form' or a field name")
    p.add_argument("--repeats", type=int, default=3, help="1 = first pass screen; 3 = full run (default 3)")
    p.add_argument("--accept", action="append", metavar="DOC:FIELD", help="a regression the owner accepted in writing")
    p = sub.add_parser("ladder", help="symptom to lever order; --escalate plays the loop")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--symptom")
    g.add_argument("--field")
    g.add_argument("--escalate", action="store_true")
    p.add_argument("--scenario", default="baseline", help="scenario to measure with --field")
    sub.add_parser("traps", help="the four traps")
    return parser


COMMANDS = {"world": cmd_world, "levers": cmd_levers, "rules": cmd_rules, "merge": cmd_merge, "evaluate": cmd_evaluate,
            "ab": cmd_ab, "ladder": cmd_ladder, "traps": cmd_traps}


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command == "ab" and args.repeats < 1:
        parser.error("--repeats must be at least 1")
    try:
        text, code = COMMANDS[args.command](args)
    except (KeyError, ValueError, StopIteration) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_USAGE
    print(text)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
