"""Tests for the confidence economics demo. Standard library only, fully deterministic.

Run from the demo root:  python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import unittest
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DEMO_ROOT / "tools"))

import ab_noise  # noqa: E402
import capture_expected  # noqa: E402
import confidence as conf  # noqa: E402
import economics as econ  # noqa: E402
import gate  # noqa: E402
import generate_data  # noqa: E402
import metrics as M  # noqa: E402
import report  # noqa: E402
import run_demo  # noqa: E402
import scenarios as S  # noqa: E402
from common import load_economics, load_gates  # noqa: E402

GATES = load_gates()
ECON = load_economics()
PARAMS = ECON["params"]


def cli(*argv: str) -> tuple[int, str]:
    """Run run_demo.main in-process; return (exit code, stdout)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = run_demo.main(list(argv))
    return code, buffer.getvalue()


def cell(field: str, primary: str, validator: str, truth: str, doc: str = "D") -> S.Cell:
    return S.Cell(doc, "A", field, primary, validator, truth)


class ComparatorTests(unittest.TestCase):
    def test_both_empty_is_high_exact(self):
        r = conf.compare_field("remarks", "", "", conf.SERVICE)
        self.assertEqual((r.confidence, r.match_type), ("HIGH", "exact"))

    def test_null_and_empty_are_the_same_reading(self):
        r = conf.compare_field("remarks", None, "", conf.SERVICE)
        self.assertEqual((r.confidence, r.match_type), ("HIGH", "exact"))
        r = conf.compare_field("remarks", None, "", conf.EXPERIMENT)
        self.assertEqual((r.confidence, r.match_type), ("HIGH", "canonical"))

    def test_identical_text_is_exact(self):
        self.assertEqual(conf.compare_field("policyNo", "ZX-1", "ZX-1").match_type, "exact")

    def test_date_variants_are_canonical_in_both_modes(self):
        for mode in conf.MODES:
            r = conf.compare_field("claimDate", "2026/01/15", "2026-01-15", mode)
            self.assertEqual((r.confidence, r.match_type), ("HIGH", "canonical"), mode)

    def test_canonicalize_dates(self):
        for text in ("2026/1/5", "2026.01.05", "2026年1月5日", "2026-01-05"):
            self.assertEqual(conf.canonicalize(text, "claimDate"), "2026-01-05")

    def test_fullwidth_digits_are_canonical(self):
        r = conf.compare_field("amount", "１,２００.００", "1,200.00", conf.EXPERIMENT)
        self.assertEqual(r.match_type, "canonical")

    def test_name_field_whitespace_is_canonical_other_fields_are_not(self):
        name = conf.compare_field("claimantName", "Orla Pemberton", "OrlaPemberton", conf.EXPERIMENT)
        other = conf.compare_field("hospitalName", "Test Wing", "TestWing", conf.EXPERIMENT)
        self.assertEqual((name.confidence, name.match_type), ("HIGH", "canonical"))
        self.assertEqual((other.confidence, other.match_type), ("LOW", "none"))

    def test_case_only_difference_is_normalised_in_service_and_low_in_experiment(self):
        svc = conf.compare_field("hospitalName", "ABC Clinic", "abc clinic", conf.SERVICE)
        exp = conf.compare_field("hospitalName", "ABC Clinic", "abc clinic", conf.EXPERIMENT)
        self.assertEqual((svc.confidence, svc.match_type), ("HIGH", "normalized"))
        self.assertEqual((exp.confidence, exp.match_type), ("LOW", "none"))

    def test_fuzzy_is_low_even_at_high_similarity(self):
        r = conf.compare_field("diagnosisText", "AAAAAABBBBBB", "AAAAAABBBBBC", conf.SERVICE)
        self.assertEqual((r.confidence, r.match_type, r.fuzzy_score), ("LOW", "fuzzy", 91.7))

    def test_fuzzy_never_makes_high_for_any_demo_pair(self):
        for _label, name, a, b in S.COMPARE_PAIRS:
            r = conf.compare_field(name, a, b, conf.SERVICE)
            if r.match_type == "fuzzy":
                self.assertEqual(r.confidence, "LOW")

    def test_short_numbers_below_fuzzy_threshold(self):
        r = conf.compare_field("amount", "10", "100", conf.SERVICE)
        self.assertEqual((r.confidence, r.match_type, r.fuzzy_score), ("LOW", "none", 80.0))

    def test_fuzzy_threshold_is_a_parameter(self):
        r = conf.compare_field("diagnosisText", "AAAAAABBBBBB", "AAAAAABBBBBC", conf.SERVICE, fuzzy_threshold=95)
        self.assertEqual(r.match_type, "none")

    def test_blank_versus_value_is_low_in_both_directions(self):
        for a, b in (("urgent", ""), ("", "urgent")):
            for mode in conf.MODES:
                self.assertEqual(conf.compare_field("remarks", a, b, mode).confidence, "LOW")

    def test_misplaced_decimal_is_high_in_service_and_low_in_experiment(self):
        svc = conf.compare_field("amount", "1,200.00", "120,000", conf.SERVICE)
        exp = conf.compare_field("amount", "1,200.00", "120,000", conf.EXPERIMENT)
        self.assertEqual((svc.confidence, svc.match_type), ("HIGH", "normalized"))
        self.assertEqual(exp.confidence, "LOW")

    def test_currency_sign_is_a_fuzzy_low_in_service(self):
        r = conf.compare_field("amount", "$1,200.00", "1,200.00", conf.SERVICE)
        self.assertEqual((r.confidence, r.match_type), ("LOW", "fuzzy"))

    def test_experiment_mode_has_no_fuzzy_score(self):
        r = conf.compare_field("amount", "10", "100", conf.EXPERIMENT)
        self.assertEqual((r.match_type, r.fuzzy_score), ("none", None))

    def test_unknown_mode_raises(self):
        with self.assertRaises(ValueError):
            conf.compare_field("amount", "1", "1", "lenient")

    def test_token_sort_ignores_word_order(self):
        self.assertEqual(conf.token_sort_ratio("left wrist", "wrist left"), 100.0)

    def test_correctness_never_uses_the_normalised_tier(self):
        exact, canonical = conf.score_against_truth("hospitalName", "abc clinic", "ABC Clinic")
        self.assertEqual((exact, canonical), (False, False))

    def test_service_never_labels_less_high_than_experiment(self):
        # Every HIGH of the experiment comparator is also HIGH in the service comparator.
        for _label, name, a, b in S.COMPARE_PAIRS:
            if conf.compare_field(name, a, b, conf.EXPERIMENT).confidence == "HIGH":
                self.assertEqual(conf.compare_field(name, a, b, conf.SERVICE).confidence, "HIGH")


class MetricTests(unittest.TestCase):
    def setUp(self):
        # The hand-computed table: N=6, HIGH-correct 2, escaped 1, false alarm 2, caught 1.
        self.cells = [
            cell("policyNo", "A", "A", "A", "d1"),   # HIGH, right
            cell("policyNo", "B", "B", "C", "d2"),   # HIGH, wrong (both readers agree and are wrong)
            cell("policyNo", "D", "E", "D", "d3"),   # LOW, right (false alarm)
            cell("policyNo", "F", "G", "H", "d4"),   # LOW, wrong (caught error)
            cell("remarks", "", "", "", "d5"),       # HIGH, both blank, right
            cell("remarks", "x", "", "x", "d6"),     # LOW, right (validator silent)
        ]
        self.rows = M.score_cells(self.cells, conf.SERVICE)
        self.m = M.summarize(self.rows)

    def test_four_outcomes(self):
        self.assertEqual((self.m["count.high_correct"], self.m["count.high_wrong"],
                          self.m["count.low_correct"], self.m["count.low_wrong"]), (2, 1, 2, 1))

    def test_coverage_and_low_rate(self):
        self.assertAlmostEqual(self.m["confidence.high_coverage"], 3 / 6)
        self.assertAlmostEqual(self.m["confidence.low_coverage"], 3 / 6)

    def test_high_precision(self):
        self.assertAlmostEqual(self.m["confidence.high_precision"], 2 / 3)

    def test_escaped_high_wrong_is_over_all_rows(self):
        self.assertAlmostEqual(self.m["confidence.escaped_high_wrong"], 1 / 6)

    def test_low_error_recall_is_over_all_wrong_rows(self):
        self.assertAlmostEqual(self.m["confidence.low_error_recall"], 1 / 2)

    def test_low_false_positive_rate_is_over_low_rows(self):
        self.assertAlmostEqual(self.m["confidence.low_false_positive_rate"], 2 / 3)

    def test_identities(self):
        m = self.m
        self.assertAlmostEqual(m["confidence.escaped_high_wrong"],
                               (1 - m["confidence.high_precision"]) * m["confidence.high_coverage"])
        self.assertAlmostEqual(m["confidence.low_coverage"], 1 - m["confidence.high_coverage"])

    def test_non_null_split_of_high_rows(self):
        self.assertAlmostEqual(self.m["confidence.high_precision_non_null"], 1 / 2)
        self.assertAlmostEqual(self.m["confidence.high_null_correctness"], 1.0)

    def test_page_4_worked_example_from_counts(self):
        m = M.summarize(M.rows_from_counts(82, 3, 10, 5))
        self.assertAlmostEqual(m["confidence.high_coverage"], 0.85)
        self.assertAlmostEqual(m["confidence.low_coverage"], 0.15)
        self.assertAlmostEqual(m["confidence.high_precision"], 82 / 85)
        self.assertAlmostEqual(m["confidence.escaped_high_wrong"], 0.03)
        self.assertAlmostEqual(m["confidence.low_error_recall"], 5 / 8)
        self.assertAlmostEqual(m["confidence.low_false_positive_rate"], 10 / 15)
        self.assertAlmostEqual(m["quality.canonical_micro"], 0.92)

    def test_zero_denominators_return_zero_and_are_flagged_undefined(self):
        m = M.confidence_metrics(M.rows_from_counts(0, 0, 4, 2))      # no HIGH rows
        self.assertEqual(m["confidence.high_precision"], 0.0)
        self.assertIn("confidence.high_precision", m["undefined"])
        m = M.confidence_metrics(M.rows_from_counts(5, 0, 1, 0))      # no wrong rows
        self.assertEqual(m["confidence.low_error_recall"], 0.0)
        self.assertIn("confidence.low_error_recall", m["undefined"])

    def test_empty_input_does_not_crash(self):
        m = M.confidence_metrics([])
        self.assertEqual(m["confidence.rows"], 0)
        self.assertIn("confidence.high_precision", m["undefined"])

    def test_per_field_rows_add_up_to_the_total(self):
        rows = M.score_cells(S.generate_cells("baseline", seed=1), conf.SERVICE)
        fields = M.per_field(rows, S.FIELDS)
        self.assertEqual(sum(f["confidence.rows"] for f in fields.values()), len(rows))
        self.assertEqual(sum(f["count.low_total"] for f in fields.values()), sum(r["confidence"] == "LOW" for r in rows))

    def test_tiny_n_flag(self):
        self.assertTrue(M.is_tiny(3))
        self.assertTrue(M.is_tiny(29))
        self.assertFalse(M.is_tiny(30))

    def test_wilson_interval(self):
        lo, hi = M.wilson_interval(3, 3)
        self.assertAlmostEqual(lo, 0.4385, places=3)
        self.assertEqual(hi, 1.0)
        self.assertEqual(M.wilson_interval(0, 0), (0.0, 0.0))

    def test_data_quality_counts_missing_validator_documents(self):
        cells = [cell("policyNo", "A", "", "A", "d1"), cell("remarks", "x", "", "x", "d1"),
                 cell("policyNo", "B", "B", "B", "d2")]
        q = M.data_quality(M.score_cells(cells))
        self.assertEqual((q["quality.validator_missing_docs"], q["quality.validator_silent_cells"]), (1, 2))

    def test_normalised_tier_can_create_an_escaped_high_wrong(self):
        cells = [cell("hospitalName", "abc clinic", "ABC Clinic", "ABC Clinic")]
        service = M.summarize(M.score_cells(cells, conf.SERVICE))
        experiment = M.summarize(M.score_cells(cells, conf.EXPERIMENT))
        self.assertEqual(service["count.high_wrong"], 1)
        self.assertEqual((experiment["count.high_wrong"], experiment["count.low_wrong"]), (0, 1))

    def test_pooling_counts_not_averaging_rates(self):
        run_a = M.rows_from_counts(9, 1, 0, 0)     # precision 0.9 on 10 HIGH rows
        run_b = M.rows_from_counts(10, 30, 0, 0)   # precision 0.25 on 40 HIGH rows
        pooled = M.summarize(M.pool_rows([run_a, run_b]))
        self.assertAlmostEqual(pooled["confidence.high_precision"], 19 / 50)
        self.assertNotAlmostEqual(pooled["confidence.high_precision"], (0.9 + 0.25) / 2)


class ScenarioTests(unittest.TestCase):
    def test_generation_is_reproducible(self):
        self.assertEqual(S.generate_cells("baseline", seed=3), S.generate_cells("baseline", seed=3))

    def test_other_seed_gives_other_readings_but_the_same_truth(self):
        a, b = S.generate_cells("baseline", seed=1), S.generate_cells("baseline", seed=2)
        self.assertNotEqual([c.primary for c in a], [c.primary for c in b])
        self.assertEqual([c.truth for c in a], [c.truth for c in b])

    def test_cell_count_and_layout_split(self):
        cells = S.generate_cells("baseline", seed=1, n_docs=60)
        self.assertEqual(len(cells), 60 * len(S.FIELDS))
        layouts = {c.doc: c.layout for c in cells}
        self.assertEqual([list(layouts.values()).count(x) for x in "ABC"], [36, 21, 3])

    def test_every_scenario_generates_complete_string_cells(self):
        for name in S.SCENARIOS:
            cells = S.generate_cells(name, seed=1, n_docs=20)
            self.assertEqual(len(cells), 20 * len(S.FIELDS), name)
            self.assertTrue(all(isinstance(c.primary, str) and isinstance(c.validator, str) for c in cells), name)

    def test_unknown_scenario_names_the_valid_ones(self):
        with self.assertRaises(KeyError) as ctx:
            S.get_scenario("nope")
        self.assertIn("baseline", str(ctx.exception))

    def test_corrupt_is_always_wrong_even_after_normalising(self):
        import random
        rng = random.Random(0)
        for i in range(300):
            truth = S.make_truth(i)
            for name, value in truth.items():
                if value:
                    wrong = S.corrupt(value, name, rng)
                    self.assertNotEqual(conf.normalise(wrong), conf.normalise(value), (name, value, wrong))

    def test_paired_scenarios_share_the_primary_reader(self):
        base = S.generate_cells("baseline", seed=5)
        strong = S.generate_cells("stronger_validator", seed=5)
        self.assertEqual([c.primary for c in base], [c.primary for c in strong])
        self.assertNotEqual([c.validator for c in base], [c.validator for c in strong])

    def test_stronger_validator_lowers_the_low_rate(self):
        base = M.summarize(M.score_cells(S.generate_cells("baseline", seed=1)))
        strong = M.summarize(M.score_cells(S.generate_cells("stronger_validator", seed=1)))
        self.assertLess(strong["confidence.low_coverage"], base["confidence.low_coverage"])

    def test_shared_bias_adds_agreeing_wrong_cells(self):
        def agree_wrong(name: str) -> int:
            return sum(1 for c in S.generate_cells(name, seed=1) if c.primary == c.validator != c.truth)
        self.assertGreater(agree_wrong("shared_bias"), agree_wrong("baseline"))

    def test_truncated_validator_leaves_documents_without_output(self):
        m = M.summarize(M.score_cells(S.generate_cells("truncated_validator", seed=1)))
        self.assertGreater(m["quality.validator_missing_docs"], 0)
        base = M.summarize(M.score_cells(S.generate_cells("baseline", seed=1)))
        self.assertEqual(base["quality.validator_missing_docs"], 0)

    def test_region_miss_empties_amount_on_layout_c(self):
        cells = [c for c in S.generate_cells("region_miss", seed=1) if c.field == "amount" and c.layout == "C"]
        self.assertEqual(len(cells), 3)
        self.assertTrue(all(c.primary == "" and c.truth != "" for c in cells))

    def test_normalisation_fix_removes_format_noise(self):
        base = M.summarize(M.score_cells(S.generate_cells("baseline", seed=1)))
        fixed = M.summarize(M.score_cells(S.generate_cells("normalisation_fix", seed=1)))
        self.assertGreater(fixed["quality.canonical_micro"], base["quality.canonical_micro"])

    def test_stricter_comparator_trades_low_rate_for_escapes(self):
        cells = S.generate_cells("baseline", seed=1)
        lenient = M.summarize(M.score_cells(cells, conf.SERVICE))
        strict = M.summarize(M.score_cells(cells, conf.EXPERIMENT))
        self.assertGreater(strict["confidence.low_coverage"], lenient["confidence.low_coverage"])
        self.assertLess(strict["confidence.escaped_high_wrong"], lenient["confidence.escaped_high_wrong"])

    def test_data_files_match_the_generator(self):
        for path, text in generate_data.expected_files().items():
            self.assertEqual(path.read_text(encoding="utf-8"), text, path.name)

    def test_cells_csv_round_trips(self):
        cells = S.generate_cells("baseline", seed=1)
        read = generate_data.read_cells_csv(DEMO_ROOT / "data" / generate_data.CELLS_FILE)
        self.assertEqual(read, cells)


class EconomicsTests(unittest.TestCase):
    def setUp(self):
        ex = ECON["worked_example"]
        self.rates = {k: {"low_rate": ex[k]["low_rate"], "escaped_high_wrong_rate": ex[k]["escaped_high_wrong_rate"]}
                      for k in "ABC"}
        self.res = {k: econ.workload_and_risk(r, PARAMS) for k, r in self.rates.items()}

    def test_rows_per_period(self):
        self.assertEqual(econ.rows_per_period(PARAMS), 100_000)

    def test_page_5_volumes(self):
        self.assertEqual([self.res[k]["review_rows"] for k in "ABC"], [8000, 12000, 4000])
        self.assertAlmostEqual(self.res["A"]["review_hours"], 133.33, places=2)
        self.assertAlmostEqual(self.res["B"]["review_hours"], 200.0)
        self.assertAlmostEqual(self.res["C"]["review_hours"], 66.67, places=2)
        self.assertAlmostEqual(self.res["A"]["reviewers_needed"], 0.952, places=3)
        self.assertAlmostEqual(self.res["B"]["reviewers_needed"], 1.4286, places=4)

    def test_page_5_costs(self):
        self.assertEqual([round(self.res[k]["review_cost"]) for k in "ABC"], [4000, 6000, 2000])
        self.assertEqual([round(self.res[k]["silent_wrong"]) for k in "ABC"], [2000, 1500, 1900])
        self.assertEqual([round(self.res[k]["downstream_cost"]) for k in "ABC"], [20000, 15000, 19000])
        self.assertEqual([round(self.res[k]["total_cost"]) for k in "ABC"], [24000, 21000, 21000])

    def test_break_even_values(self):
        self.assertAlmostEqual(econ.break_even_cost_per_wrong(self.res["A"], self.res["B"]), 4.0)
        self.assertAlmostEqual(econ.break_even_minutes(self.res["A"], self.res["B"], PARAMS), 2.5)

    def test_break_even_is_the_tie_point(self):
        c_star = econ.break_even_cost_per_wrong(self.res["A"], self.res["B"])
        a = econ.workload_and_risk(self.rates["A"], dict(PARAMS, cost_per_wrong_value=c_star))
        b = econ.workload_and_risk(self.rates["B"], dict(PARAMS, cost_per_wrong_value=c_star))
        self.assertAlmostEqual(a["total_cost"], b["total_cost"])

    def test_break_even_is_none_without_a_trade_off(self):
        self.assertIsNone(econ.break_even_cost_per_wrong(self.res["B"], self.res["A"]))   # "B" avoids nothing
        self.assertIsNone(econ.break_even_minutes(self.res["B"], self.res["A"], PARAMS))

    def test_sensitivity_cost_of_a_wrong_value(self):
        rows = econ.sensitivity(self.rates["A"], self.rates["B"], PARAMS, "cost_per_wrong_value", ECON["sensitivity"]["cost_per_wrong_value"])
        self.assertEqual([round(r["total_a"]) for r in rows], [8000, 12000, 24000, 54000])
        self.assertEqual([round(r["total_b"]) for r in rows], [9000, 12000, 21000, 43500])
        self.assertEqual([r["cheaper"] for r in rows], ["A by 1,000", "tie (break-even)", "B by 3,000", "B by 10,500"])

    def test_sensitivity_minutes_per_cell(self):
        rows = econ.sensitivity(self.rates["A"], self.rates["B"], PARAMS, "minutes_per_reviewed_cell", ECON["sensitivity"]["minutes_per_reviewed_cell"])
        self.assertEqual([round(r["total_a"]) for r in rows], [22000, 24000, 28000, 30000, 36000])
        self.assertEqual([round(r["total_b"]) for r in rows], [18000, 21000, 27000, 30000, 39000])
        self.assertEqual([r["cheaper"] for r in rows],
                         ["B by 4,000", "B by 3,000", "B by 1,000", "tie (break-even)", "A by 3,000"])

    def test_capacity_can_overrule_money(self):
        self.assertTrue(self.res["A"]["feasible"])
        self.assertFalse(self.res["B"]["feasible"])
        self.assertLess(self.res["B"]["total_cost"], self.res["A"]["total_cost"])

    def test_residual_wrong_values_when_reviewers_miss_some(self):
        params = dict(PARAMS, share_of_wrong_fixed_by_reviewer=0.5)
        r = econ.workload_and_risk({"low_rate": 0.1, "escaped_high_wrong_rate": 0.01, "low_wrong_rate": 0.02}, params)
        self.assertAlmostEqual(r["residual_wrong"], 100_000 * 0.02 * 0.5)
        self.assertAlmostEqual(r["downstream_cost"], (1000 + 1000) * PARAMS["cost_per_wrong_value"])

    def test_every_parameter_is_labelled_illustrative(self):
        raw = (DEMO_ROOT / "economics_params.json").read_text(encoding="utf-8")
        self.assertIn("ILLUSTRATIVE", ECON["notice"])
        import json
        for name, entry in json.loads(raw)["parameters"].items():
            self.assertIn("ILLUSTRATIVE", entry["status"], name)
            self.assertIn("fictional", entry["status"], name)
        self.assertIn("ILLUSTRATIVE", ECON["worked_example"]["label"])


class GateTests(unittest.TestCase):
    def test_verified_gate_values_are_mirrored(self):
        c = GATES["condition_gates"]
        self.assertEqual((c["required_repeats"], c["min_mean_canonical_accuracy"], c["min_canonical_accuracy"],
                          c["max_canonical_range"], c["min_high_precision"], c["max_escaped_high_wrong"],
                          c["min_low_error_recall"], c["max_missing_validator_output"], c["min_confidence_coverage"]),
                         (3, 0.90, 0.87, 0.03, 0.96, 0.04, 0.20, 0, 1.0))
        g = GATES["candidate_gates"]
        self.assertEqual((g["max_high_coverage_drop"], g["min_overall_delta"]), (0.02, -0.002))

    def test_business_thresholds_are_labelled_illustrative(self):
        self.assertIn("business_thresholds_ILLUSTRATIVE", GATES)
        self.assertIn("ILLUSTRATIVE", GATES["business_thresholds_ILLUSTRATIVE"]["source"])
        self.assertIn("VERIFIED", GATES["condition_gates"]["source"])

    def test_baseline_is_eligible_with_three_repeats(self):
        runs = ab_noise.run_repeats("baseline", ab_noise.seeds_for(101, 3), 60)
        results, status = gate.evaluate_condition(runs, GATES)
        self.assertEqual(status, "eligible")
        self.assertTrue(all(r.status in (gate.PASS, gate.SKIP) for r in results))

    def test_fewer_repeats_is_provisional(self):
        runs = ab_noise.run_repeats("baseline", [101], 60)
        _, status = gate.evaluate_condition(runs, GATES)
        self.assertEqual(status, "provisional")

    def test_shared_bias_is_blocked_on_precision(self):
        runs = ab_noise.run_repeats("shared_bias", ab_noise.seeds_for(101, 3), 60)
        results, status = gate.evaluate_condition(runs, GATES)
        self.assertEqual(status, "blocked")
        failed = {r.name for r in results if r.status == gate.FAIL}
        self.assertIn("high_precision", failed)

    def test_missing_validator_output_blocks(self):
        runs = ab_noise.run_repeats("truncated_validator", ab_noise.seeds_for(101, 3), 60)
        results, status = gate.evaluate_condition(runs, GATES)
        self.assertEqual(status, "blocked")
        self.assertEqual({r.name: r.status for r in results}["missing_validator_output"], gate.FAIL)

    def test_unmodelled_gates_are_listed_as_skip(self):
        runs = ab_noise.run_repeats("baseline", ab_noise.seeds_for(101, 3), 60)
        results, _ = gate.evaluate_condition(runs, GATES)
        skipped = {r.name for r in results if r.status == gate.SKIP}
        self.assertEqual(skipped, {"max_latency_mean_s", "max_retry_total_mean", "all_repeats_finished"})

    def test_candidate_identical_to_baseline_passes_every_gate(self):
        runs = ab_noise.run_repeats("baseline", ab_noise.seeds_for(101, 3), 60)
        results = gate.evaluate_candidate(runs, runs, GATES)
        self.assertTrue(all(r.status in (gate.PASS, gate.SKIP) for r in results))

    def test_clearly_worse_candidate_fails_gates(self):
        base = [M.rows_from_counts(90, 2, 5, 3), M.rows_from_counts(91, 1, 5, 3), M.rows_from_counts(90, 2, 5, 3)]
        bad = [M.rows_from_counts(70, 20, 5, 5)] * 3
        statuses = {r.name: r.status for r in gate.evaluate_candidate(base, bad, GATES)}
        self.assertEqual(statuses["high_precision_not_lower"], gate.FAIL)
        self.assertEqual(statuses["escaped_high_wrong_not_higher"], gate.FAIL)

    def test_violation_inside_the_baseline_spread_is_within_noise(self):
        base = [M.rows_from_counts(90, 2, 5, 3), M.rows_from_counts(88, 4, 5, 3), M.rows_from_counts(90, 2, 5, 3)]
        cand = [M.rows_from_counts(87, 5, 5, 3)] * 3      # slightly worse than the worst baseline, inside the spread
        statuses = {r.name: r.status for r in gate.evaluate_candidate(base, cand, GATES)}
        self.assertEqual(statuses["high_precision_not_lower"], gate.WITHIN_NOISE)
        self.assertEqual(statuses["escaped_high_wrong_not_higher"], gate.WITHIN_NOISE)

    def test_business_form_wide_passes_while_a_field_fails(self):
        rows = M.score_cells(S.generate_cells("region_miss", seed=1))
        results = {r.name: r.status for r in gate.evaluate_business(M.summarize(rows), M.per_field(rows, S.FIELDS), GATES)}
        self.assertEqual(results["low_rate_form_wide (ILLUSTRATIVE)"], gate.PASS)
        self.assertEqual(results["low_rate_per_field (ILLUSTRATIVE)"], gate.FAIL)


class ABTests(unittest.TestCase):
    def test_band(self):
        self.assertEqual(ab_noise.band([0.1, 0.3, 0.2]), (0.1, 0.3, 0.3 - 0.1))

    def test_target_status_uses_whole_bands(self):
        self.assertEqual(ab_noise.target_status([0.10, 0.12], [0.05, 0.07], "lower"), "improved")
        self.assertEqual(ab_noise.target_status([0.10, 0.12], [0.11, 0.07], "lower"), "within noise")
        self.assertEqual(ab_noise.target_status([0.10, 0.12], [0.15, 0.20], "lower"), "worse")
        self.assertEqual(ab_noise.target_status([0.90, 0.92], [0.95, 0.97], "higher"), "improved")

    def test_seeds_are_consecutive_and_separate(self):
        self.assertEqual(ab_noise.seeds_for(ab_noise.BASELINE_SEED_START, 3), [101, 102, 103])
        self.assertTrue(set(ab_noise.seeds_for(101, 3)).isdisjoint(ab_noise.seeds_for(201, 3)))

    def test_a_a_run_is_inconclusive(self):
        r = ab_noise.run_ab("baseline", "baseline", GATES)
        self.assertEqual(r.verdict, ab_noise.INCONCLUSIVE)
        self.assertEqual(r.target_status, "within noise")

    def test_stronger_validator_passes(self):
        r = ab_noise.run_ab("baseline", "stronger_validator", GATES)
        self.assertEqual((r.verdict, r.target_status), (ab_noise.PASS, "improved"))

    def test_first_pass_is_never_pass_or_fail(self):
        r = ab_noise.run_ab("baseline", "stronger_validator", GATES, repeats=1)
        self.assertEqual(r.verdict, ab_noise.INCONCLUSIVE)
        self.assertTrue(any("first pass" in reason for reason in r.reasons))

    def test_shared_bias_fails(self):
        r = ab_noise.run_ab("baseline", "shared_bias", GATES, target="escaped_high_wrong")
        self.assertEqual(r.verdict, ab_noise.FAIL)

    def test_truncated_validator_fails(self):
        self.assertEqual(ab_noise.run_ab("baseline", "truncated_validator", GATES).verdict, ab_noise.FAIL)

    def test_stricter_comparator_fails_the_coverage_gate_and_warns_about_comparators(self):
        r = ab_noise.run_ab("baseline", "stricter_comparator", GATES, target="escaped_high_wrong")
        self.assertEqual(r.target_status, "improved")
        self.assertEqual(r.verdict, ab_noise.FAIL)
        self.assertEqual({g.name: g.status for g in r.gates}["high_coverage_drop"], gate.FAIL)
        self.assertTrue(r.warnings and "comparators" in r.warnings[0])

    def test_verdict_names_the_rule(self):
        r = ab_noise.run_ab("baseline", "baseline", GATES)
        self.assertTrue(all("Rule:" in reason for reason in r.reasons))

    def test_unknown_target_raises(self):
        with self.assertRaises(ValueError):
            ab_noise.judge([M.rows_from_counts(1, 0, 0, 0)], [M.rows_from_counts(1, 0, 0, 0)], GATES, target="speed")

    def test_pass_requires_the_target_to_improve(self):
        base = [M.rows_from_counts(90, 2, 5, 3)] * 3
        same = [M.rows_from_counts(90, 2, 5, 3)] * 3
        self.assertEqual(ab_noise.judge(base, same, GATES).verdict, ab_noise.INCONCLUSIVE)


class ReportTests(unittest.TestCase):
    def test_ratio_cell(self):
        self.assertEqual(report.ratio_cell(2, 3, 30), "66.7% (2/3)*")
        self.assertEqual(report.ratio_cell(30, 60, 30), "50.0% (30/60)")
        self.assertEqual(report.ratio_cell(0, 0), "n/a (0/0)")

    def test_format_table_aligns_columns(self):
        text = report.format_table(["a", "bb"], [["x", 1], ["yyy", 22]])
        self.assertEqual(text.splitlines()[0], "a    bb")
        self.assertEqual(text.splitlines()[3], "yyy  22")

    def test_csv_output(self):
        self.assertEqual(report.to_csv(["a", "b"], [["x", 1]]), "a,b\nx,1")
        self.assertEqual(report.render(["a"], [["x"]], as_csv=True), "a\nx")

    def test_pct(self):
        self.assertEqual(report.pct(0.12345), "12.3%")
        self.assertEqual(report.pct(None), "n/a")


class CliTests(unittest.TestCase):
    def test_exit_codes(self):
        self.assertEqual(cli("gate")[0], 0)
        self.assertEqual(cli("gate", "--scenario", "shared_bias")[0], 1)
        self.assertEqual(cli("gate", "--repeats", "1")[0], 3)
        self.assertEqual(cli("ab", "--candidate", "baseline")[0], 3)
        self.assertEqual(cli("ab", "--candidate", "stronger_validator")[0], 0)

    def test_bad_usage_exits_2(self):
        for argv in (["metrics", "--scenario", "nope"], ["ab"], ["economics", "--source", "x"]):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as ctx:
                cli(*argv)
            self.assertEqual(ctx.exception.code, 2, argv)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cli("gate", "--repeats", "0")[0], 2)

    def test_every_subcommand_has_help(self):
        for name in ("scenarios", "compare", "metrics", "economics", "gate", "ab", "traps"):
            with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as ctx:
                run_demo.main([name, "--help"])
            self.assertEqual(ctx.exception.code, 0, name)

    def test_output_is_deterministic(self):
        for argv in (("metrics",), ("economics",), ("ab", "--candidate", "stronger_validator"), ("traps",)):
            self.assertEqual(cli(*argv), cli(*argv), argv)

    def test_csv_flag(self):
        _, text = cli("metrics", "--csv")
        self.assertTrue(text.startswith("metric,value,formula,numerator / denominator"))

    def test_metrics_from_cells_csv_equals_generated_baseline(self):
        _, from_file = cli("metrics", "--cells-csv", str(DEMO_ROOT / "data" / "baseline_cells.csv"))
        _, generated = cli("metrics")
        body = lambda t: t.split("\n", 1)[1].split("\n", 1)[1]  # drop the two header lines that name the source  # noqa: E731
        self.assertEqual(body(from_file), body(generated))

    def test_traps_print_both_traps(self):
        code, text = cli("traps")
        self.assertEqual(code, 0)
        self.assertIn("TRAP 1", text)
        self.assertIn("TRAP 2", text)
        self.assertIn("4.5%", text)                      # page 4: (50 + 40) / 2,000
        self.assertIn("TINY-N (3 < 30)", text)
        self.assertRegex(text, r"low_rate_form_wide \(ILLUSTRATIVE\)\s+\S+\s+<= 20.00%\s+PASS")
        self.assertRegex(text, r"low_rate_per_field \(ILLUSTRATIVE\).*FAIL")

    def test_compare_shows_both_comparators(self):
        _, text = cli("compare")
        self.assertIn("HIGH normalized", text)
        self.assertIn("fuzzy rows that are HIGH: 0", text)

    def test_economics_worked_example_reproduces_page_5(self):
        _, text = cli("economics", "--source", "worked-example")
        for expected in ("24,000", "21,000", "c* =", "= 4.00 units", "m* = 2.50"):
            self.assertIn(expected, text)

    def test_no_generated_cell_values_are_printed(self):
        truths = {c.truth for c in S.generate_cells("baseline", seed=1) if c.field in ("policyNo", "claimantName", "diagnosisText")}
        outputs = [cli(*argv)[1] for argv in (("metrics",), ("metrics", "--scenario", "region_miss"), ("economics",),
                                               ("gate",), ("ab", "--candidate", "shared_bias"), ("traps",), ("scenarios",))]
        for text in outputs:
            for value in truths:
                self.assertNotIn(value, text)

    def test_outputs_contain_no_paths_urls_or_ticket_ids(self):
        texts = [cli(*argv)[1] for argv in (("metrics",), ("gate",), ("traps",), ("compare",))]
        texts.append((DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8"))
        for text in texts:
            self.assertNotRegex(text, r"/Users/|/tmp/|https?://|JAC-|VAP-|arn:aws")


class RobustnessTests(unittest.TestCase):
    def usage_error(self, *argv: str) -> str:
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, out = cli(*argv)
        self.assertEqual(code, 2, argv)
        self.assertEqual(out, "")
        self.assertEqual(len(err.getvalue().strip().splitlines()), 1, argv)
        return err.getvalue()

    def test_docs_must_be_positive(self):
        for argv in (("metrics", "--docs", "0"), ("metrics", "--docs", "-3"), ("economics", "--docs", "0"),
                     ("gate", "--docs", "0"), ("ab", "--candidate", "baseline", "--docs", "0"), ("traps", "--docs", "0")):
            self.assertIn("--docs must be at least 1", self.usage_error(*argv))

    def test_counts_must_be_non_negative_and_not_all_zero(self):
        self.assertIn("--counts", self.usage_error("metrics", "--counts", "5", "-1", "0", "0"))
        self.assertIn("--counts", self.usage_error("metrics", "--counts", "0", "0", "0", "0"))
        self.assertEqual(cli("metrics", "--counts", "0", "0", "0", "1")[0], 0)

    def _write(self, text: str) -> Path:
        import tempfile
        handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
        handle.write(text)
        handle.close()
        self.addCleanup(Path(handle.name).unlink)
        return Path(handle.name)

    def test_cells_csv_missing_columns_are_named(self):
        path = self._write("doc,field,primary,validator,truth\nd1,amount,1,1,1\n")
        message = self.usage_error("metrics", "--cells-csv", str(path))
        self.assertIn("layout", message)
        self.assertIn("missing required column", message)
        path = self._write("doc,primary\n")
        message = self.usage_error("metrics", "--cells-csv", str(path))
        for col in ("layout", "field", "validator", "truth"):
            self.assertIn(col, message)

    def test_pairs_csv_missing_column_is_named(self):
        path = self._write("label,field,primary\nx,amount,1\n")
        self.assertIn("validator", self.usage_error("compare", "--pairs", str(path)))

    def test_economics_rejects_comparator(self):
        self.assertIn("--comparator does not apply to economics", self.usage_error("economics", "--comparator", "experiment"))
        self.assertEqual(cli("economics")[0], 0)

    def test_economics_help_says_comparator_not_used(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit):
            run_demo.main(["economics", "--help"])
        self.assertIn("does not apply to economics", " ".join(out.getvalue().split()))

    def test_zero_denominator_prints_na(self):
        path = self._write("doc,layout,field,primary,validator,truth\n")
        code, text = cli("metrics", "--cells-csv", str(path))
        self.assertEqual(code, 0)
        self.assertIn("Accuracy: primary canonical n/a (0 / 0), exact n/a", text)

    def test_zero_denominator_in_traps_and_economics_does_not_crash(self):
        code, text = cli("traps", "--docs", "1")
        self.assertEqual(code, 0)
        self.assertEqual(cli("economics", "--docs", "1", "--repeats", "1")[0], 0)

    def test_pct_or_na_keeps_non_zero_values(self):
        s = M.summarize(M.rows_from_counts(82, 3, 10, 5))
        self.assertEqual(run_demo._pct_or_na(s, "quality.canonical_micro"), report.pct(s["quality.canonical_micro"]))
        self.assertEqual(run_demo._pct_or_na(M.summarize(M.rows_from_counts(0, 0, 1, 0)), "confidence.high_precision"), "n/a")


class ExpectedOutputTests(unittest.TestCase):
    def test_expected_output_is_up_to_date(self):
        current = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertEqual(current, capture_expected.build(), "run: python3 tools/capture_expected.py")

    def test_expected_output_has_the_key_demo_moments(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        for heading in ("Compare tiers", "A/B: A/A check", "Traps", "shared bias", "truncated validator"):
            self.assertIn(heading, text)
        self.assertEqual(len(re.findall(r"^## \d+\. ", text, flags=re.M)), len(capture_expected.MOMENTS))


if __name__ == "__main__":
    unittest.main()
