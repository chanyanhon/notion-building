"""Tests for the lever simulator demo. Standard library only, fully deterministic.

Run from the demo root:  python3 -B -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import unittest
from dataclasses import replace
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DEMO_ROOT / "tools"))

import ab as AB  # noqa: E402
import capture_expected  # noqa: E402
import check_parity  # noqa: E402
import evaluate as E  # noqa: E402
import ladder as L  # noqa: E402
import levers as LV  # noqa: E402
import merge as M  # noqa: E402
import rules as R  # noqa: E402
import run_demo  # noqa: E402
import world as W  # noqa: E402
from common import SIM_NOTICE, show  # noqa: E402

DOCS = W.with_reported(W.generate_docs())
IS = "\u3000"


def cli(*argv: str) -> tuple[int, str]:
    """Run run_demo.main in-process; return (exit code, stdout)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
        code = run_demo.main(list(argv))
    return code, buffer.getvalue()


def rule(kind: str, fields=None, **params) -> dict:
    return {"type": kind, "fields": fields, "params": params}


class RuleTests(unittest.TestCase):
    def test_at_least_eight_real_types(self):
        self.assertGreaterEqual(len(R.RULE_TYPES), 8)
        for name in ("char_map", "default_if_empty", "conditional_null", "era_date_convert", "ideographic_spacing",
                     "slash_split_value_map", "normalize_whitespace", "pin_by_pattern"):
            self.assertIn(name, R.RULE_TYPES)

    def test_normalize_whitespace_collapses_ideographic_and_runs(self):
        out = R.run_rules({"a": f" x{IS}  y\t z "}, [rule("normalize_whitespace", ["a"])])
        self.assertEqual(out["a"], "x y z")

    def test_normalize_whitespace_coerces_numbers(self):
        self.assertEqual(R.run_rules({"a": 5}, [rule("normalize_whitespace", ["a"])])["a"], "5")

    def test_ideographic_spacing_joins_tokens_but_leaves_single_token(self):
        self.assertEqual(R.run_rules({"a": "Aoki Mina"}, [rule("ideographic_spacing", ["a"])])["a"], f"Aoki{IS}Mina")
        self.assertEqual(R.run_rules({"a": "Aoki"}, [rule("ideographic_spacing", ["a"])])["a"], "Aoki")

    def test_char_map_maps_full_width_brackets(self):
        out = R.run_rules({"a": "x\uff08y\uff09"}, [rule("char_map", ["a"], map={"\uff08": "(", "\uff09": ")"})])
        self.assertEqual(out["a"], "x(y)")

    def test_default_if_empty_fills_null_and_blank_only(self):
        r = rule("default_if_empty", ["a", "b", "c"], value="No")
        out = R.run_rules({"a": None, "b": "  ", "c": "Yes"}, [r])
        self.assertEqual((out["a"], out["b"], out["c"]), ("No", "No", "Yes"))

    def test_value_map_is_case_insensitive_by_default(self):
        out = R.run_rules({"a": " Y "}, [rule("value_map", ["a"], map={"y": "Yes"})])
        self.assertEqual(out["a"], "Yes")

    def test_slash_split_value_map_normalises_list_but_not_commas(self):
        r = rule("slash_split_value_map", ["a"], map={"htn": "hypertension"})
        self.assertEqual(R.run_rules({"a": "HTN/diabetes"}, [r])["a"], "hypertension / diabetes")
        self.assertEqual(R.run_rules({"a": "HTN, diabetes"}, [r])["a"], "HTN, diabetes")

    def test_conditional_null_present_and_absent(self):
        present = rule("conditional_null", ["b"], when_field="a", when_present=True)
        absent = rule("conditional_null", ["b"], when_field="a", when_present=False)
        self.assertIsNone(R.run_rules({"a": "x", "b": "1"}, [present])["b"])
        self.assertEqual(R.run_rules({"a": "", "b": "1"}, [present])["b"], "1")
        self.assertIsNone(R.run_rules({"a": None, "b": "1"}, [absent])["b"])
        self.assertEqual(R.run_rules({"a": "x", "b": "1"}, [absent])["b"], "1")

    def test_conditional_null_by_value(self):
        r = rule("conditional_null", ["b"], when_field="a", when_values_in=["self"])
        self.assertIsNone(R.run_rules({"a": " Self ", "b": "sig"}, [r])["b"])
        self.assertEqual(R.run_rules({"a": "other", "b": "sig"}, [r])["b"], "sig")

    def test_era_date_plain_year_one_and_fullwidth(self):
        r = rule("era_date_convert", None, mappings=[{"raw_field": "raw", "target_field": "d"}], era_base_years=LV.ERA_BASE)
        self.assertEqual(R.run_rules({"raw": "S59\u5e743\u67087\u65e5"}, [r])["d"], "1984-03-07")
        self.assertEqual(R.run_rules({"raw": "R\u5143\u5e745\u670810\u65e5"}, [r])["d"], "2019-05-10")
        self.assertEqual(R.run_rules({"raw": "\uff28\uff12\u5e744\u670815\u65e5"}, [r])["d"], "1990-04-15")

    def test_era_date_unparseable_keeps_target_and_drops_raw(self):
        r = rule("era_date_convert", None, mappings=[{"raw_field": "raw", "target_field": "d"}], era_base_years=LV.ERA_BASE)
        out = R.run_rules({"raw": "S5?\u5e74", "d": "1984-04-04"}, [r])
        self.assertEqual(out, {"d": "1984-04-04"})

    def test_era_date_accepts_day_31_in_a_30_day_month(self):
        r = rule("era_date_convert", None, mappings=[{"raw_field": "raw", "target_field": "d"}], era_base_years=LV.ERA_BASE)
        self.assertEqual(R.run_rules({"raw": "H2\u5e744\u670831\u65e5"}, [r])["d"], "1990-04-31")

    def test_null_if_in_regex_replace_and_unicode(self):
        self.assertIsNone(R.run_rules({"a": " N/A "}, [rule("null_if_in", ["a"], values=["n/a"])])["a"])
        self.assertEqual(R.run_rules({"a": "5 days"}, [rule("regex_replace", ["a"], pattern=r"\s*days?$", repl="")])["a"], "5")
        self.assertEqual(R.run_rules({"a": "\uff11\uff12"}, [rule("unicode_normalize", ["a"])])["a"], "12")

    def test_pin_by_pattern_and_set_constant(self):
        pin = rule("pin_by_pattern", ["a"], pattern="Claim", canonical="Form X")
        self.assertEqual(R.run_rules({"a": "Claim form"}, [pin])["a"], "Form X")
        self.assertEqual(R.run_rules({"a": "claim form"}, [pin])["a"], "claim form")
        self.assertEqual(R.run_rules({"a": None}, [rule("set_constant", ["a"], value="K")])["a"], "K")

    def test_pad_slash_date_code_normalize_presence(self):
        self.assertEqual(R.run_rules({"a": "2025/2/7"}, [rule("pad_slash_date", ["a"])])["a"], "2025-02-07")
        self.assertEqual(R.run_rules({"a": "ab-12 34"}, [rule("code_normalize", ["a"])])["a"], "AB1234")
        self.assertEqual(R.run_rules({"a": "x"}, [rule("presence_to_label", ["a"])])["a"], "Signed")
        self.assertIsNone(R.run_rules({"a": "no"}, [rule("presence_to_label", ["a"])])["a"])

    def test_order_is_semantics(self):
        value = {"n": f"Aoki{IS} Mina"}
        good = R.run_rules(value, [rule("normalize_whitespace"), rule("ideographic_spacing")])
        bad = R.run_rules(value, [rule("ideographic_spacing"), rule("normalize_whitespace")])
        self.assertEqual(good["n"], f"Aoki{IS}Mina")
        self.assertEqual(bad["n"], "Aoki Mina")

    def test_trigger_field_is_read_at_its_current_value(self):
        trigger = rule("conditional_null", ["s"], when_field="t", when_values_in=["self"])
        rename = rule("value_map", ["t"], map={"self": "S"})
        self.assertIsNone(R.run_rules({"t": "Self", "s": "sig"}, [trigger, rename])["s"])
        self.assertEqual(R.run_rules({"t": "Self", "s": "sig"}, [rename, trigger])["s"], "sig")

    def test_unknown_type_raises_and_input_is_not_mutated(self):
        with self.assertRaises(ValueError):
            R.run_rules({"a": "1"}, [rule("strip_whitspace", ["a"])])
        original = {"a": " 1 "}
        R.run_rules(original, [rule("strip_whitespace", ["a"])])
        self.assertEqual(original, {"a": " 1 "})

    def test_rules_never_add_keys_and_null_fields_means_all(self):
        self.assertEqual(R.run_rules({"a": "1"}, [rule("set_constant", ["missing"], value="x")]), {"a": "1"})
        self.assertEqual(R.run_rules({"a": " 1 ", "b": " 2 "}, [rule("strip_whitespace", None)]), {"a": "1", "b": "2"})


class MergeTests(unittest.TestCase):
    def test_lane_b_null_replaces_lane_a(self):
        self.assertIsNone(M.override_fields({"f": "A"}, {"f": None}, ["f"])["f"])

    def test_failed_crop_protects_lane_a_from_a_null(self):
        self.assertEqual(M.override_fields({"f": "A"}, {"f": None}, ["f"], no_clear_fields=["f"])["f"], "A")

    def test_non_null_overlay_applies_even_when_protected(self):
        self.assertEqual(M.override_fields({"f": "A"}, {"f": "B"}, ["f"], no_clear_fields=["f"])["f"], "B")

    def test_missing_key_and_out_of_scope_never_change_base(self):
        self.assertEqual(M.override_fields({"f": "A"}, {}, ["f"])["f"], "A")
        self.assertEqual(M.override_fields({"f": "A"}, {"f": "B"}, [])["f"], "A")

    def test_legacy_merge_keeps_a_wrong_value_under_a_null(self):
        self.assertEqual(M.legacy_override_fields({"f": "wrong"}, {"f": None}, ["f"])["f"], "wrong")

    def test_merge_segments_first_non_null_wins_and_null_only_if_all_null(self):
        merged = M.merge_segments([M.SegmentResult("a", {"x": None, "y": "1"}), M.SegmentResult("b", {"x": "2", "y": "3", "z": None})])
        self.assertEqual(merged, {"y": "1", "x": "2", "z": None})

    def test_merge_segments_concat_fields(self):
        merged = M.merge_segments([M.SegmentResult("a", {"t": "one"}), M.SegmentResult("b", {"t": " two "})], concat_fields=["t"])
        self.assertEqual(merged["t"], "one || two")

    def test_fields_of_failed_crops(self):
        results = [M.SegmentResult("c1", {}, "boom"), M.SegmentResult("c2", {"x": 1})]
        self.assertEqual(M.fields_of_failed_crops(results, {"c1": ["f1", "f2"], "c2": ["x"]}, ["f1", "x"]), {"f1"})
        self.assertEqual(M.fields_of_failed_crops(results, {}, ["f1", "x"]), {"f1", "x"})

    def test_explain_cell_matches_both_merges(self):
        current, legacy, why = M.explain_cell("right-A", None, True, False)
        self.assertEqual((current, legacy), (None, "right-A"))
        self.assertIn("trusted reader", why)


class WorldTests(unittest.TestCase):
    def test_forty_documents_with_three_layouts(self):
        self.assertEqual(len(DOCS), 40)
        counts = {lay: sum(1 for d in DOCS if d.layout == lay) for lay in W.LAYOUTS}
        self.assertEqual(counts, {"A": 22, "B": 12, "C": 6})

    def test_generation_is_deterministic(self):
        self.assertEqual([d.truth for d in W.generate_docs()], [d.truth for d in W.generate_docs()])

    def test_eight_scored_fields_and_layout_c_is_missing_two(self):
        self.assertEqual(len(W.FIELDS), 8)
        for d in DOCS:
            if d.layout == "C":
                self.assertIsNone(d.truth["admissionDays"])
                self.assertIsNone(d.truth["witnessName"])

    def test_the_reported_document_is_hard_for_the_handwriting_field(self):
        rid = W.reported_doc_id(DOCS)
        doc = next(d for d in DOCS if d.doc_id == rid)
        self.assertEqual((doc.layout, doc.hard), ("A", ("witnessName",)))

    def test_cell_draws_are_fixed_per_seed_document_lane_field(self):
        self.assertEqual(W.draws(101, "D001", "A", "amount"), W.draws(101, "D001", "A", "amount"))
        self.assertNotEqual(W.draws(101, "D001", "A", "amount"), W.draws(102, "D001", "A", "amount"))

    def test_crop_geometry_full_partial_and_none(self):
        self.assertEqual(W.crop_overlap("A", "admissionDays", 0.55, 0.70), 1.0)
        self.assertEqual(W.crop_overlap("B", "admissionDays", 0.55, 0.70), 0.0)
        self.assertAlmostEqual(W.crop_overlap("B", "admissionDays", 0.50, 0.75), 0.25)
        self.assertIsNone(W.crop_overlap("C", "admissionDays", 0.0, 1.0))

    def test_crop_outside_the_row_reads_empty_and_clipped_reads_wrong(self):
        doc = next(d for d in DOCS if d.layout == "B")
        empty = W.read_crop(doc, "B", 101, ("admissionDays",), 0.55, 0.70, 0.0)
        self.assertIsNone(empty["admissionDays"])
        clipped = W.read_crop(doc, "B", 101, ("admissionDays",), 0.50, 0.75, 0.0)
        self.assertEqual(clipped["admissionDays"], doc.truth["admissionDays"][:-1])

    def test_substitute_always_changes_the_text(self):
        for u in (0.0, 0.3, 0.6, 0.99):
            self.assertNotEqual(W.substitute("Haru 12", u), "Haru 12")

    def test_every_era_text_round_trips_through_the_era_rule(self):
        r = rule("era_date_convert", None, mappings=[{"raw_field": "raw", "target_field": "d"}], era_base_years=LV.ERA_BASE)
        for d in DOCS:
            for spread in (-1.0, 0.1, 0.9):
                raw = W.era_text(d.truth["birthDate"], spread, 0.7 if spread > 0.5 else 0.2)
                self.assertEqual(R.run_rules({"raw": raw}, [r])["d"], d.truth["birthDate"], raw)

    def test_gt_typo_changes_only_the_ground_truth_title(self):
        typo = W.generate_docs(gt_typo=True)
        self.assertEqual(typo[0].gt["formTitle"], W.TITLE_TYPO)
        self.assertEqual(typo[0].truth["formTitle"], W.TITLE)


class LeverTests(unittest.TestCase):
    def test_levers_do_not_change_the_old_config(self):
        base = LV.Config("b", "")
        LV.add_rules(base, "A", LV.RULES_A)
        LV.set_margin(base, 0.2)
        self.assertEqual((base.rules_a, base.margin), ((), 0.0))

    def test_rules_are_placed_in_one_lane_only(self):
        cfg = LV.add_rules(LV.Config("b", ""), "B", LV.RULES_B)
        self.assertEqual((len(cfg.rules_a), len(cfg.rules_b)), (0, len(LV.RULES_B)))
        with self.assertRaises(ValueError):
            LV.add_rules(cfg, "C", [])

    def test_every_scenario_builds_and_has_a_description(self):
        for name in LV.SCENARIO_BUILDERS:
            cfg = LV.get_scenario(name, DOCS)
            self.assertEqual(cfg.name, name)
            self.assertTrue(cfg.description)
        with self.assertRaises(KeyError):
            LV.get_scenario("nope", DOCS)

    def test_three_of_four_shared_wordings_are_contaminating(self):
        flags = [LV.is_contaminating(LV.Hint(v, "witnessName", 0.5)) for v in LV.SHARED_VARIANTS]
        self.assertEqual(sum(flags), 3)

    def test_crop_hints_and_specific_hints_are_never_contaminating(self):
        self.assertFalse(LV.is_contaminating(LV.Hint("shared-1", "witnessName", 0.5, where="crop")))
        self.assertFalse(LV.is_contaminating(LV.Hint("shared-1", "witnessName", 0.5, specific_doc="D005")))

    def test_contaminated_fields_never_include_the_target(self):
        for v in LV.SHARED_VARIANTS:
            fields = LV.contaminated_fields(LV.Hint(v, "witnessName", 0.5))
            self.assertEqual(len(fields), LV.CONTAMINATED_FIELDS)
            self.assertNotIn("witnessName", fields)

    def test_move_edge_unknown_crop_raises(self):
        cfg = LV.get_scenario("second_lane_rules", DOCS)
        with self.assertRaises(ValueError):
            LV.move_edge(cfg, "noCrop", top=0.1)

    def test_latency_strong_model_slower_and_margin_makes_crops_slower(self):
        base = LV.simulated_latency(LV.get_scenario("shipping_rules", DOCS))
        strong = LV.simulated_latency(LV.get_scenario("strong_model", DOCS))
        self.assertGreater(strong["wall_s"], base["wall_s"])
        narrow = LV.simulated_latency(LV.get_scenario("second_lane_rules", DOCS))
        wide = LV.simulated_latency(LV.get_scenario("crop_margin", DOCS))
        self.assertGreater(wide["lane_b_s"], narrow["lane_b_s"])
        self.assertEqual(base["lane_b_s"], 0.0)

    def test_whole_page_dpi_is_not_wired(self):
        a = E.simulate(LV.get_scenario("shipping_rules", DOCS), DOCS, 101)
        b = E.simulate(replace(LV.get_scenario("shipping_rules", DOCS), dpi_a=600), DOCS, 101)
        self.assertEqual([c.pred for c in a.cells], [c.pred for c in b.cells])


class EvaluateTests(unittest.TestCase):
    def test_simulation_is_deterministic(self):
        cfg = LV.get_scenario("second_lane_failures", DOCS)
        a, b = E.simulate(cfg, DOCS, 101), E.simulate(cfg, DOCS, 101)
        self.assertEqual([(c.doc, c.field, c.pred, c.confidence) for c in a.cells], [(c.doc, c.field, c.pred, c.confidence) for c in b.cells])

    def test_different_seeds_move_some_cells(self):
        cfg = LV.get_scenario("baseline", DOCS)
        a, b = E.simulate(cfg, DOCS, 101), E.simulate(cfg, DOCS, 102)
        self.assertNotEqual([c.pred for c in a.cells], [c.pred for c in b.cells])

    def test_rules_beat_the_raw_baseline_on_the_format_fields(self):
        base = E.by_field(E.pooled(E.run_repeats(LV.get_scenario("baseline", DOCS), DOCS, E.BASELINE_SEEDS)))
        ship = E.by_field(E.pooled(E.run_repeats(LV.get_scenario("shipping_rules", DOCS), DOCS, E.BASELINE_SEEDS)))
        for name in ("holderName", "amount", "diagnoses", "tickMark", "remarks"):
            self.assertGreater(ship[name][0], base[name][0], name)

    def test_classify(self):
        self.assertEqual(E.classify("a", "a"), "exact")
        self.assertEqual(E.classify(None, ""), "exact")
        self.assertEqual(E.classify(None, "a"), "empty")
        self.assertEqual(E.classify("x", None), "false_fill")
        self.assertEqual(E.classify("1,200", "1200"), "format_only")
        self.assertEqual(E.classify("1300", "1200"), "wrong")

    def test_second_lane_without_lane_b_rules_regresses_checkbox_and_table(self):
        ship = E.by_field(E.pooled(E.run_repeats(LV.get_scenario("shipping_rules", DOCS), DOCS, E.BASELINE_SEEDS)))
        lane = E.by_field(E.pooled(E.run_repeats(LV.get_scenario("second_lane", DOCS), DOCS, E.BASELINE_SEEDS)))
        for name in ("tickMark", "admissionDays"):
            self.assertLess(lane[name][0], ship[name][0], name)

    def test_empty_reads_cluster_on_layout_b_with_the_calibrated_crop(self):
        cells = E.pooled(E.run_repeats(LV.get_scenario("second_lane_rules", DOCS), DOCS, E.BASELINE_SEEDS))
        table = E.crosstab(cells, "admissionDays")
        self.assertEqual(table["B"]["empty"], sum(table["B"].values()))
        self.assertLess(table["A"]["empty"], 5)

    def test_moving_one_edge_removes_the_cluster(self):
        cells = E.pooled(E.run_repeats(LV.get_scenario("crop_edge", DOCS), DOCS, E.BASELINE_SEEDS))
        self.assertEqual(E.crosstab(cells, "admissionDays")["B"]["empty"], 0)

    def test_default_for_the_blank_field_creates_false_positives(self):
        ship = E.pooled(E.run_repeats(LV.get_scenario("shipping_rules", DOCS), DOCS, E.BASELINE_SEEDS))
        bad = E.pooled(E.run_repeats(LV.get_scenario("rules_default_remarks", DOCS), DOCS, E.BASELINE_SEEDS))
        self.assertGreater(E.blank_false_positives(bad)[0], 5 * E.blank_false_positives(ship)[0])

    def test_failed_crop_protection_vs_legacy_merge(self):
        cfg = LV.get_scenario("second_lane_failures", DOCS)
        runs = E.run_repeats(cfg, DOCS, E.BASELINE_SEEDS)
        self.assertGreater(sum(r.failed_crops for r in runs), 0)
        st_cur = E.trace_document(cfg, DOCS, "D001", 101)[1]
        self.assertTrue(set(st_cur.protected) <= set(cfg.override_fields))

    def test_validator_runs_the_bundle_rules(self):
        cfg = LV.get_scenario("shipping_rules", DOCS)
        run = E.simulate(cfg, DOCS, 101)
        holder = [c for c in run.cells if c.field == "holderName"]
        self.assertTrue(all(IS in (c.validator or IS) for c in holder))

    def test_regressions_require_every_baseline_repeat_right_and_every_candidate_wrong(self):
        ship = E.run_repeats(LV.get_scenario("shipping_rules", DOCS), DOCS, (101, 102, 103))
        overfit = E.run_repeats(LV.get_scenario("hint_overfit", DOCS), DOCS, (201, 202, 203))
        reg = E.regressions(ship, overfit)
        self.assertEqual(len(reg), 3)
        self.assertTrue(all(f == "witnessName" and b == 1.0 and c == 0.0 for _, f, b, c in reg))

    def test_stable_docs_are_right_in_every_baseline_repeat(self):
        stable = E.stable_docs(DOCS, "witnessName")
        runs = E.run_repeats(LV.get_scenario("shipping_rules", DOCS), DOCS, E.BASELINE_SEEDS)
        for run in runs:
            for c in run.cells:
                if c.field == "witnessName" and c.doc in stable:
                    self.assertTrue(E.same(c.pred, c.ref))

    def test_suspect_ground_truth_detected_only_when_readers_agree_against_it(self):
        typo = W.with_reported(W.generate_docs(gt_typo=True))
        run = E.simulate(LV.get_scenario("baseline", typo), typo, 101, include_meta=True)
        hits, n, suspect = E.suspect_ground_truth(run, "formTitle")
        self.assertTrue(suspect)
        clean = E.simulate(LV.get_scenario("baseline", DOCS), DOCS, 101, include_meta=True)
        self.assertFalse(E.suspect_ground_truth(clean, "formTitle")[2])

    def test_pin_from_wrong_ground_truth_scores_100_against_it_and_0_against_the_form(self):
        typo = W.with_reported(W.generate_docs(gt_typo=True))
        run = E.simulate(LV.get_scenario("pin_gt_typo", typo), typo, 101, include_meta=True)
        cells = [c for c in run.cells if c.field == "formTitle"]
        self.assertEqual(sum(E.same(c.pred, c.ref) for c in cells), 40)
        self.assertEqual(sum(E.same(c.pred, c.truth) for c in cells), 0)
        self.assertTrue(all(c.confidence == "HIGH" for c in cells))
        older = E.simulate(replace(LV.get_scenario("pin_gt_typo", typo), validator_rules="none"), typo, 101, include_meta=True)
        self.assertTrue(all(c.confidence == "LOW" for c in older.cells if c.field == "formTitle"))

    def test_overfit_hint_fixes_the_reported_document_most_of_the_time(self):
        cfg = LV.get_scenario("hint_overfit", DOCS)
        rid = W.reported_doc_id(DOCS)
        good = sum(E.same(c.pred, c.ref) for s in (201, 202, 203, 204, 205) for c in E.simulate(cfg, DOCS, s).cells
                   if c.doc == rid and c.field == "witnessName")
        self.assertGreaterEqual(good, 4)


class ABTests(unittest.TestCase):
    def verdict(self, base, cand, target="form", repeats=3, accept=()):
        return AB.run_ab(LV.get_scenario(base, DOCS), LV.get_scenario(cand, DOCS), DOCS, repeats, target, accept)

    def test_a_a_control_is_never_pass(self):
        self.assertNotEqual(self.verdict("shipping_rules", "shipping_rules").verdict, AB.PASS)
        self.assertNotEqual(self.verdict("baseline", "baseline").verdict, AB.PASS)

    def test_first_pass_is_never_pass_or_fail(self):
        for cand in ("crop_edge", "hint_shared_a", "rules_default_remarks", "strong_model"):
            self.assertEqual(self.verdict("shipping_rules", cand, "witnessName", repeats=1).verdict, AB.INCONCLUSIVE, cand)

    def test_first_pass_hint_stop_or_continue(self):
        self.assertTrue(self.verdict("shipping_rules", "crop_edge", "witnessName", 1).first_pass_hint.startswith("CONTINUE"))
        self.assertTrue(self.verdict("shipping_rules", "hint_shared_a", "witnessName", 1).first_pass_hint.startswith("STOP"))

    def test_one_narrow_second_lane_passes(self):
        res = self.verdict("shipping_rules", "crop_edge", "witnessName")
        self.assertEqual((res.verdict, res.target_status, len(res.regressed)), (AB.PASS, "improved", 0))

    def test_contagion_hint_improves_target_but_fails_gates(self):
        res = self.verdict("shipping_rules", "hint_shared_a", "witnessName")
        self.assertEqual((res.verdict, res.target_status), (AB.FAIL, "improved"))
        self.assertGreater(len(res.regressed), 3)

    def test_clean_wording_of_the_same_hint_passes(self):
        self.assertEqual(self.verdict("shipping_rules", "hint_shared_b", "witnessName").verdict, AB.PASS)

    def test_overfit_hint_fails_on_three_regressing_documents(self):
        res = self.verdict("shipping_rules", "hint_overfit", "witnessName")
        self.assertEqual((res.verdict, len(res.regressed)), (AB.FAIL, 3))

    def test_wrong_crop_edge_fails_on_the_regression_gate(self):
        res = self.verdict("shipping_rules", "second_lane_rules")
        self.assertEqual(res.verdict, AB.FAIL)
        self.assertTrue(all(f == "admissionDays" for _, f, _, _ in res.regressed))

    def test_margin_fails_on_distractors_not_on_empties(self):
        res = self.verdict("shipping_rules", "crop_margin")
        self.assertEqual(res.verdict, AB.FAIL)
        self.assertEqual(len(res.regressed), 0)

    def test_missing_lane_b_rules_fail_the_whole_form(self):
        res = self.verdict("shipping_rules", "second_lane")
        self.assertEqual((res.verdict, res.target_status), (AB.FAIL, "worse"))

    def test_accepted_regression_is_listed_and_can_turn_inconclusive_into_pass(self):
        plain = self.verdict("baseline", "shipping_rules")
        self.assertEqual((plain.verdict, len(plain.regressed)), (AB.INCONCLUSIVE, 1))
        doc, name, _, _ = plain.regressed[0]
        accepted = self.verdict("baseline", "shipping_rules", accept=[f"{doc}:{name}"])
        self.assertEqual(accepted.verdict, AB.PASS)

    def test_rules_in_the_wrong_order_are_caught_by_the_field_gate(self):
        res = self.verdict("baseline", "rules_wrong_order")
        self.assertEqual(res.verdict, AB.FAIL)
        self.assertTrue(any(g.name == "field holderName" and g.status == AB.G_FAIL for g in res.gates))

    def test_unknown_target_raises(self):
        with self.assertRaises(ValueError):
            self.verdict("baseline", "baseline", "nope")

    def test_band_helpers(self):
        self.assertEqual(AB.band([0.5, 0.7, 0.6])[2], 0.19999999999999996)
        self.assertEqual(AB.target_status([0.5, 0.6], [0.7, 0.8]), "improved")
        self.assertEqual(AB.target_status([0.7, 0.8], [0.5, 0.6]), "worse")
        self.assertEqual(AB.target_status([0.5, 0.7], [0.6, 0.8]), "within noise")


class LadderTests(unittest.TestCase):
    def test_every_symptom_has_an_ordered_ladder_with_costs(self):
        for key in L.SYMPTOMS:
            steps = L.recommend(key)
            self.assertTrue(steps)
            self.assertEqual([s["order"] for s in steps], [str(i) for i in range(1, len(steps) + 1)])
        with self.assertRaises(KeyError):
            L.recommend("nope")

    def test_format_symptom_starts_with_a_rule_and_handwriting_ends_with_stop(self):
        self.assertEqual(L.recommend("format")[0]["lever"], "2")
        steps = L.recommend("handwriting_limit")
        self.assertIn("E", [s["lever"] for s in steps])
        self.assertEqual(steps[-1]["lever"], "STOP")

    def test_second_lane_cost_is_a_latency_delta_and_model_is_slower(self):
        costs = L.lever_costs()
        self.assertTrue(costs["4"]["latency"].startswith("+") or costs["4"]["latency"].startswith("-"))
        self.assertIn("+", costs["5"]["latency"])

    def test_diagnose_checkbox_finds_rules_first_then_empties(self):
        first = L.diagnose_field(DOCS, "tickMark")
        self.assertEqual(first.symptom, "format")
        after = L.diagnose_field(DOCS, "tickMark", "shipping_rules")
        self.assertIn(after.symptom, ("mark_empty", "empty_one_layout"))

    def test_diagnose_layout_cluster_after_adding_the_lane(self):
        d = L.diagnose_field(DOCS, "admissionDays", "second_lane_rules")
        self.assertEqual(d.symptom, "empty_one_layout")

    def test_diagnose_blank_field_and_handwriting(self):
        self.assertEqual(L.diagnose_field(DOCS, "remarks").symptom, "layout_contradiction")
        self.assertEqual(L.diagnose_field(DOCS, "witnessName", "shipping_rules").symptom, "handwriting_limit")

    def test_fisher_exact_known_values(self):
        self.assertAlmostEqual(L.fisher_exact_two_sided(0, 8, 8, 8), 2 / 12870, places=9)
        self.assertEqual(L.fisher_exact_two_sided(4, 8, 4, 8), 1.0)
        self.assertEqual(L.fisher_exact_two_sided(1, 0, 1, 8), 1.0)

    def test_escalation_runs_three_rounds_and_ends_with_a_negative_result(self):
        view, rounds, outcome = L.escalate(DOCS)
        self.assertEqual(len(rounds), 3)
        self.assertTrue(outcome.startswith("STOP"))
        self.assertFalse(rounds[0].clear)
        self.assertTrue(rounds[2].clear and rounds[2].regressed)

    def test_viewing_aid_changes_behaviour_and_breaks_release_documents(self):
        view, _, _ = L.escalate(DOCS)
        self.assertLess(view["p"], 0.10)
        self.assertGreater(view["diagnostic"], view["control"])
        self.assertTrue(any(view["release_diag"][d] < view["release_control"][d] for d in view["release_control"]))

    def test_probe_batch_is_deterministic(self):
        doc = next(d for d in DOCS if d.doc_id == W.reported_doc_id(DOCS))
        self.assertEqual(L.probe_batch(doc, 0.4), L.probe_batch(doc, 0.4))


class CliTests(unittest.TestCase):
    def test_every_subcommand_prints_the_simulation_notice(self):
        for argv in (["world"], ["levers"], ["rules"], ["merge"], ["evaluate"], ["ab", "--candidate", "crop_edge"],
                     ["ladder", "--symptom", "format"], ["ladder", "--escalate"], ["traps"]):
            code, out = cli(*argv)
            self.assertIn(SIM_NOTICE, out, argv)
            self.assertIn(code, (0, 1, 3))

    def test_exit_codes_pass_fail_inconclusive(self):
        self.assertEqual(cli("ab", "--candidate", "crop_edge")[0], 0)
        self.assertEqual(cli("ab", "--candidate", "second_lane")[0], 1)
        self.assertEqual(cli("ab", "--candidate", "shipping_rules")[0], 3)

    def test_unknown_scenario_and_symptom_are_usage_errors(self):
        self.assertEqual(cli("ab", "--candidate", "nope")[0], 2)
        self.assertEqual(cli("ladder", "--symptom", "nope")[0], 2)
        self.assertEqual(cli("merge", "--doc", "D999")[0], 2)

    def test_merge_trace_shows_the_empty_table_on_layout_b(self):
        doc = next(d for d in DOCS if d.layout == "B")
        code, out = cli("merge", "--doc", doc.doc_id, "--scenario", "second_lane_rules")
        self.assertEqual(code, 0)
        self.assertRegex(out, r"admissionDays\s+\S+\s+\S+\s+\S+\s+<null>\s+<null>\s+<null>")

    def test_evaluate_against_lists_regressions(self):
        code, out = cli("evaluate", "--scenario", "second_lane", "--against", "shipping_rules")
        self.assertIn("Regressions", out)
        self.assertEqual(code, 0)

    def test_traps_cover_all_four(self):
        _, out = cli("traps")
        for marker in ("TRAP 1", "TRAP 2", "TRAP 3", "TRAP 4"):
            self.assertIn(marker, out)

    def test_show_masks_nulls_and_ideographic_space(self):
        self.assertEqual(show(None), "<null>")
        self.assertEqual(show(""), "<empty>")
        self.assertEqual(show(f"a{IS}b"), "a<IS>b")

    def test_parity_tool_needs_a_service_root(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
            check_parity.main([])
        self.assertEqual(ctx.exception.code, 2)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(check_parity.main(["--service-root", "/nonexistent"]), 2)


class DocumentationTests(unittest.TestCase):
    def test_expected_output_is_up_to_date(self):
        self.assertEqual(capture_expected.main(["--check"]), 0)

    def test_expected_output_and_readme_have_no_forbidden_content(self):
        pattern = re.compile(r"JAC-|VAP-|JCL-|amazonaws|https?://|[0-9a-f]{24,}|\b\d{12}\b|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}", re.I)
        for name in ("README.md", "EXPECTED_OUTPUT.md"):
            text = (DEMO_ROOT / name).read_text(encoding="utf-8")
            self.assertIsNone(pattern.search(text), name)

    def test_every_expected_block_carries_the_simulation_notice_where_effects_are_shown(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```\n\$ (.*?)\n(.*?)\n```", text, re.S)
        self.assertEqual(len(blocks), len(capture_expected.MOMENTS))
        for command, body in blocks:
            self.assertIn(SIM_NOTICE, body, command)


if __name__ == "__main__":
    unittest.main()
