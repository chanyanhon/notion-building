"""Tests for the model selection demo. Standard library only, fully deterministic.

Run from the demo root:  python3 -B -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import unittest
from math import ceil, sqrt
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DEMO_ROOT / "tools"))
sys.dont_write_bytecode = True

import ab_noise as AB  # noqa: E402
import arms as A  # noqa: E402
import capture_expected  # noqa: E402
import catalogue as CAT  # noqa: E402
import check_parity  # noqa: E402
import contract as C  # noqa: E402
import failures as F  # noqa: E402
import p95 as P95  # noqa: E402
import pairing as PR  # noqa: E402
import pipeline_calc as PC  # noqa: E402
import report as RP  # noqa: E402
import routing as R  # noqa: E402
import run_demo  # noqa: E402
import screening as S  # noqa: E402
import selection as SEL  # noqa: E402
import simulate as SIM  # noqa: E402
from common import SIM_NOTICE, load_gates, nearest_rank, seeded  # noqa: E402

DOCS = 20


def cli(*argv: str) -> tuple[int, str]:
    """Run run_demo.main in-process; return (exit code, stdout)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
        code = run_demo.main(list(argv))
    return code, buffer.getvalue()


# ----------------------------------------------------------------------------- routing rules

class RoutingTests(unittest.TestCase):
    def test_unknown_name_is_the_default_family(self):
        self.assertEqual(R.model_family("never-heard-of-it"), R.FAMILY_DEFAULT)

    def test_every_reasoning_prefix_routes_to_reasoning(self):
        for prefix in R.REASONING_PREFIXES:
            self.assertEqual(R.model_family(prefix + "x"), R.FAMILY_REASONING, prefix)

    def test_provider_prefix_is_stripped_and_case_is_ignored(self):
        self.assertEqual(R.model_family("Vendor/RX.3-M3"), R.FAMILY_REASONING)
        self.assertEqual(R.model_family("a/b/GX-M1"), R.FAMILY_JSON)

    def test_json_prefix_is_checked_before_reasoning(self):
        self.assertEqual(R.model_family("gx-x", ("gx",), "gx"), R.FAMILY_JSON)

    def test_stale_table_sends_the_newest_prefix_to_default(self):
        self.assertEqual(R.model_family("rz-m5", R.STALE_REASONING_PREFIXES), R.FAMILY_DEFAULT)
        self.assertEqual(R.model_family("rz-m5"), R.FAMILY_REASONING)

    def test_effort_validation(self):
        self.assertEqual(R.validate_effort("HIGH"), "high")
        with self.assertRaises(ValueError):
            R.validate_effort("extreme")

    def test_effective_effort_chain(self):
        self.assertEqual(R.effective_effort(None, None), "low")
        self.assertEqual(R.effective_effort(None, "medium"), "medium")
        self.assertEqual(R.effective_effort("high", "medium"), "high")

    def test_budgets_and_fallback(self):
        self.assertEqual((R.budget_for("low"), R.budget_for("medium"), R.budget_for("high")), (8000, 20000, 40000))
        self.assertEqual(R.budget_for("unknown"), 8000)

    def test_reasoning_request_omits_temperature_and_sends_effort(self):
        req = R.build_request("rx.3-m3", "medium")
        self.assertEqual(req.family, R.FAMILY_REASONING)
        self.assertEqual(req.sent["reasoning_effort"], "medium")
        self.assertEqual(req.sent["max_completion_tokens"], 20000)
        self.assertIn("temperature", req.omitted)
        self.assertNotIn("temperature", req.sent)

    def test_default_family_sends_temperature_and_no_effort(self):
        req = R.build_request("sx-m6", "high", temperature=0.2)
        self.assertEqual(req.sent["temperature"], 0.2)
        self.assertIsNone(req.effort_in_effect)
        self.assertIn("reasoning_effort", req.omitted)

    def test_json_family_hint_and_enforce_schema(self):
        plain = R.build_request("gx-m1", "low")
        self.assertEqual(plain.style, "create_json_object_with_hint")
        strict = R.build_request("gx-m1", enforce_schema=True)
        self.assertEqual(strict.style, "create_json_schema_strict")
        with self.assertRaises(ValueError):
            R.build_request("gx-m1", structured=False, enforce_schema=True)

    def test_three_attempts_are_two_retries(self):
        res = R.run_with_retry(["timeout", "timeout", "timeout"], seeded("t"))
        self.assertEqual((res.attempts, res.retries, res.final), (3, 2, "timeout"))
        self.assertEqual(len(res.delays), 2)
        ok = R.run_with_retry(["timeout", "timeout", "ok"], seeded("t"))
        self.assertTrue(ok.ok)
        self.assertEqual(ok.retries, 2)

    def test_non_retryable_errors_propagate_at_once(self):
        for kind in ("bad_request", "unauthorized", "truncated"):
            res = R.run_with_retry([kind, "ok"], seeded("t"))
            self.assertEqual((res.attempts, res.retries, res.immediate), (1, 0, True), kind)

    def test_backoff_formula(self):
        self.assertEqual([R.backoff_s(a) for a in range(1, 7)], [2, 4, 8, 16, 32, 60])

    def test_delay_has_jitter_and_retry_after_replaces_backoff(self):
        rng = seeded("j")
        for attempt in (1, 2):
            d = R.retry_delay(attempt, rng)
            self.assertTrue(R.backoff_s(attempt) <= d < R.backoff_s(attempt) + 1.0)
        res = R.run_with_retry([("rate_limit", 20.0), "ok"], seeded("ra"))
        self.assertTrue(20.0 <= res.delays[0] < 21.0)
        timeout = R.run_with_retry([("timeout", 20.0), "ok"], seeded("ra"))   # Retry-After only applies to rate limits
        self.assertTrue(2.0 <= timeout.delays[0] < 3.0)

    def test_worst_case_call(self):
        self.assertEqual(R.worst_case_call_s(), 906.0)

    def test_token_bucket_starts_full_then_throttles(self):
        bucket = R.TokenBucket(60)
        grants = [bucket.acquire(0.0) for _ in range(61)]
        self.assertTrue(all(g == 0.0 for g in grants[:60]))
        self.assertAlmostEqual(grants[60], 1.0, places=6)

    def test_token_bucket_caps_idle_refill(self):
        bucket = R.TokenBucket(10)
        for _ in range(10):
            bucket.acquire(0.0)
        self.assertEqual(bucket.acquire(1000.0), 1000.0)
        self.assertLessEqual(bucket.tokens, 10.0)

    def test_slot_pool_blocks_the_sixth_call(self):
        pool = R.SlotPool(5)
        for _ in range(5):
            pool.hold(pool.acquire(0.0), 10.0)
        self.assertEqual(pool.acquire(0.0), 10.0)


# ----------------------------------------------------------------------------- catalogue and cells

class CatalogueTests(unittest.TestCase):
    def test_six_models(self):
        self.assertEqual(sorted(CAT.MODELS), ["M1", "M2", "M3", "M4", "M5", "M6"])

    def test_profiles_match_the_effort_setting(self):
        for label, m in CAT.MODELS.items():
            expected = {"low", "medium", "high", "default"} if m.reasoning_capable else {"none"}
            self.assertEqual(set(m.profiles), expected, label)

    def test_profile_key_rules(self):
        m5 = CAT.get_model("M5")
        self.assertEqual(CAT.profile_key(m5, "low", True), "low")
        self.assertEqual(CAT.profile_key(m5, None, False), "default")
        self.assertEqual(CAT.profile_key(CAT.get_model("M1"), "low", False), "none")

    def test_layout_has_twenty_fields(self):
        self.assertEqual(sum(CAT.FIELDS_PER_CLASS.values()), 20)
        self.assertEqual(len(SIM.field_layout()), 20)

    def test_call_counts_follow_the_formula(self):
        expected = {"form_w": 3, "form_x": 13, "form_y": 17, "form_z": 7, "form_s": 14}
        for form, total in expected.items():
            profile = A.make_profile(form, "M3:low", "M1", bbox="M1")
            roles = PC.resolve_profile(profile)
            self.assertEqual(sum(r.n_calls for r in roles), total, form)

    def test_parse_spec(self):
        self.assertEqual(CAT.parse_spec("m3:LOW"), ("M3", "low"))
        self.assertEqual(CAT.parse_spec("M1"), ("M1", None))

    def test_unknown_model_and_form(self):
        with self.assertRaises(KeyError):
            CAT.get_model("M9")
        with self.assertRaises(KeyError):
            CAT.get_form("nope")

    def test_call_cost_arithmetic(self):
        m, prof = CAT.get_model("M1"), CAT.get_model("M1").profile("none")
        tokens_in, tokens_out = CAT.KIND_TOKENS["whole_page"]
        self.assertAlmostEqual(CAT.call_cost(m, "whole_page", prof), (tokens_in * 0.13 + tokens_out * 0.52) / 1e6)

    def test_no_real_model_names_or_private_ids_anywhere(self):
        forbidden = re.compile(r"gemini|\bgpt|openai|claude|anthropic|litellm|\bo1\b|\bo3\b|\bo4|luna\b|terra\b|astra\b|\bsol\b|"
                               r"jac-?\d|vap-?\d|jcl-?\d|https?://|amazon" r"aws|\.atlas" r"sian", re.IGNORECASE)
        files = [p for p in (DEMO_ROOT / "tools").glob("*.py")] + [DEMO_ROOT / "README.md", DEMO_ROOT / "EXPECTED_OUTPUT.md",
                                                                   DEMO_ROOT / "gates.json"]
        for path in files:
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                self.assertIsNone(forbidden.search(text), f"{path.name}: {forbidden.search(text)}")


class SimulateTests(unittest.TestCase):
    def test_cells_are_deterministic_and_complete(self):
        a, b = SIM.make_cells(5), SIM.make_cells(5)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 100)
        self.assertTrue(all(c.truth == "" for c in a if c.cls == "blank_box"))

    def test_readings_are_deterministic(self):
        cells = SIM.make_cells(5)
        m = CAT.get_model("M2")
        self.assertEqual(SIM.read_all(m, 0.0, cells, 1, "primary", 0), SIM.read_all(m, 0.0, cells, 1, "primary", 0))
        self.assertNotEqual(SIM.read_all(m, 0.0, cells, 1, "primary", 0), SIM.read_all(m, 0.0, cells, 2, "primary", 0))

    def test_error_rates_preserve_the_class_error(self):
        m = CAT.get_model("M3")
        for cls in CAT.CLASSES:
            easy, hard = SIM.error_rates(m, 0.0, cls)
            h = CAT.HARD_SHARE[cls]
            self.assertAlmostEqual(easy * (1 - h) + hard * h, 1 - m.accuracy[cls], places=9)

    def test_agree_rule(self):
        self.assertTrue(SIM.agree("", ""))
        self.assertTrue(SIM.agree("a", "a"))
        self.assertFalse(SIM.agree("a", ""))
        self.assertFalse(SIM.agree("a", "b"))

    def test_stable_model_changes_fewer_cells_between_repeats(self):
        cells = SIM.make_cells(40)

        def flips(label):
            m = CAT.get_model(label)
            reads = [SIM.read_all(m, 0.0, cells, 7, "validator", r) for r in range(3)]
            return sum(len({r[i] for r in reads}) > 1 for i in range(len(cells)))
        self.assertLess(flips("M3"), flips("M2"))

    def test_blank_box_errors_are_the_default_fill(self):
        cells = [c for c in SIM.make_cells(60) if c.cls == "blank_box"]
        reads = SIM.read_all(CAT.get_model("M2"), 0.0, cells, 1, "validator", 0)
        wrong = {v for v in reads if v != ""}
        self.assertEqual(wrong, {"Y"})


# ----------------------------------------------------------------------------- pipeline calculator

class PipelineCalcTests(unittest.TestCase):
    def test_lane_b_and_bbox_counts(self):
        counts = PC.call_counts(CAT.get_form("form_s"), has_secondary=False, has_bbox=True)
        self.assertEqual(counts, {"primary": 6, "secondary": 0, "validator": 6, "secondary_validator": 0, "bbox": 2})

    def test_effort_is_ignored_with_a_note_for_non_reasoning_models(self):
        rc = PC.resolve_role("validator", CAT.RoleSetting("M6", "high"), "whole_page", 1)
        self.assertIsNone(rc.sent_effort)
        self.assertTrue(rc.notes)

    def test_stale_table_runs_the_provider_default(self):
        rc = PC.resolve_role("validator", CAT.RoleSetting("M5", "low"), "whole_page", 1, R.STALE_REASONING_PREFIXES)
        self.assertEqual((rc.family, rc.pkey, rc.sent_effort), (R.FAMILY_DEFAULT, "default", None))

    def test_bbox_in_the_reasoning_family_is_skipped_silently(self):
        profile = A.make_profile("form_x", "M3:low", "M1", bbox="M5:low")
        bbox = next(r for r in PC.resolve_profile(profile) if r.role == "bbox")
        self.assertEqual(bbox.n_calls, 0)
        self.assertTrue(any("SKIPPED" in n for n in bbox.notes))

    def test_expected_attempts(self):
        self.assertEqual(PC.expected_attempts(0.0), 1.0)
        self.assertAlmostEqual(PC.expected_attempts(0.1), 1.11)

    def test_path_latency_uses_batches_of_four(self):
        self.assertEqual(PC.path_latency([1, 1, 1, 1, 1]), 2)
        self.assertEqual(PC.path_latency([1, 5, 1, 1, 9]), 5 + 9)
        self.assertEqual(PC.path_latency([]), 0.0)

    def test_overlap_is_faster_than_serial_and_ceiling_follows_attempts(self):
        profile = A.make_profile("form_x", "M3:low", "M5:low", bbox="M1")
        exp = PC.expectation(profile, n_docs=150)
        self.assertLess(exp.latency_mean, exp.serial_mean)
        self.assertAlmostEqual(exp.docs_per_minute_ceiling, 60 / exp.attempts_expected)

    def test_truncation_is_mechanical_and_never_retried(self):
        rc = PC.resolve_role("validator", CAT.RoleSetting("M4", "high"), "whole_page", 1)
        tiny = {"low": 8000, "medium": 8000, "high": 2000}
        calls = [PC.simulate_call(rc, seeded("x", i), tiny) for i in range(50)]
        self.assertTrue(all(c.final == "truncated" and c.retries == 0 and c.attempts == 1 for c in calls))
        roomy = [PC.simulate_call(rc, seeded("y", i)) for i in range(50)]
        self.assertTrue(sum(c.final == "truncated" for c in roomy) < 10)

    def test_lognormal_mean(self):
        rng = seeded("ln")
        draws = [PC.lognormal(rng, 10.0, 3.0) for _ in range(4000)]
        self.assertAlmostEqual(sum(draws) / len(draws), 10.0, delta=0.5)


# ----------------------------------------------------------------------------- screening and pairing

class ScreeningTests(unittest.TestCase):
    def test_screening_is_deterministic_and_ranks_models(self):
        rows = S.screen_all(["M5:low", "M6", "M2:low"], 40, 3)
        again = S.screen_all(["M5:low", "M6", "M2:low"], 40, 3)
        self.assertEqual([r.accuracy for r in rows], [r.accuracy for r in again])
        acc = {r.spec: r.accuracy for r in rows}
        self.assertGreater(acc["M5:low"], acc["M6"])
        self.assertGreater(acc["M6"], acc["M2:low"])

    def test_unstable_model_has_more_inconsistent_cells(self):
        rows = {r.spec: r for r in S.screen_all(["M2:low", "M3:low"], 40, 3)}
        self.assertGreater(rows["M2:low"].inconsistent, rows["M3:low"].inconsistent)

    def test_repeats_for_overrides(self):
        rows = S.screen_all(["M3:low", "M4:low"], DOCS, 3, {"M4": 2})
        self.assertEqual([r.repeats for r in rows], [3, 2])

    def test_effort_screening_has_four_rows_and_a_rule(self):
        rows = S.screen_effort("M5", 40, 2)
        self.assertEqual([r.pkey for r in rows], ["low", "medium", "high", "default"])
        self.assertIsNone(rows[-1].effort_sent)
        self.assertIn("use low", S.effort_rule(rows))
        self.assertIn("ask the owner", S.effort_rule(rows, minimum=0.999))
        self.assertIn("does not apply", S.effort_rule(S.screen_effort("M1", DOCS, 2)))

    def test_higher_effort_costs_more_time_and_money(self):
        rows = S.screen_effort("M3", DOCS, 2)
        self.assertLess(rows[0].lat_mean_s, rows[2].lat_mean_s)
        self.assertLess(rows[0].cost_per_1k_docs, rows[2].cost_per_1k_docs)


class PairingTests(unittest.TestCase):
    def test_outcome_counts_hand_example(self):
        c = PR.OutcomeCounts(total=100, both_correct=70, primary_only_correct=10, validator_only_correct=15, both_wrong=5)
        d = c.to_dict()
        self.assertEqual(d["primary_error_count"], 20)
        self.assertAlmostEqual(d["validator_rescue_rate"], 15 / 20)
        self.assertAlmostEqual(d["shared_error_jaccard"], 5 / 30)
        self.assertAlmostEqual(d["phi_correlation"], 200 / sqrt(80 * 20 * 85 * 15))

    @staticmethod
    def row(doc, field, p, v, agree):
        return {"document_id": doc, "field_name": field, "primary_gt_canonical_match": p,
                "validator_gt_canonical_match": v, "primary_validator_canonical_match": agree}

    def test_confidence_block_counts_escaped_high_wrong(self):
        rows = [self.row("d1", "a", True, True, True), self.row("d1", "b", False, False, True),
                self.row("d2", "a", True, False, False), self.row("d2", "b", False, True, False)]
        out = PR.analyze_rows(rows)["confidence"]
        self.assertEqual((out["high"], out["low"]), (2, 2))
        self.assertEqual(out["escaped_high_wrong_count"], 1)
        self.assertAlmostEqual(out["high_precision"], 0.5)
        self.assertAlmostEqual(out["low_error_recall"], 1 / 2)   # one of the two primary errors sits in a LOW row

    def test_duplicate_rows_and_empty_evidence_raise(self):
        with self.assertRaises(PR.PairedAnalysisError):
            PR.analyze_rows([self.row("d1", "a", True, True, True)] * 2)
        with self.assertRaises(PR.PairedAnalysisError):
            PR.analyze_rows([self.row("d1", "a", None, True, True)])
        with self.assertRaises(PR.PairedAnalysisError):
            PR.analyze_rows([{"document_id": "", "field_name": "a"}])

    def test_unscored_rows_are_skipped_and_counted(self):
        out = PR.analyze_rows([self.row("d1", "a", True, True, True), self.row("d1", "b", None, True, True)])
        self.assertEqual((out["rows_input"], out["rows_scored"], out["rows_skipped_unscored"]), (2, 1, 1))

    def test_same_model_validator_escapes_more_high_wrong(self):
        same = PR.pooled(PR.predict("M3:low", "M3:low", 30))
        other = PR.pooled(PR.predict("M3:low", "M5:low", 30))
        self.assertGreater(same["escaped_high_wrong"], other["escaped_high_wrong"])
        self.assertLess(same["low_rate"], other["low_rate"])

    def test_prediction_is_close_to_full_arms(self):
        predicted = PR.pooled(PR.predict("M3:low", "M1", 40))["low_rate"]
        full = PR.full_arm_low_rates("M3:low", "M1", 40)
        self.assertTrue(min(full) - 0.01 <= predicted <= max(full) + 0.01, (predicted, full))


# ----------------------------------------------------------------------------- gates and selection

def summary(**kw):
    base = {"accuracy": 0.97, "high_precision": 0.995, "escaped_high_wrong": 0.004, "blank_fp_rate": 0.04, "high_coverage": 0.90,
            "latency_p95_s": 20.0, "retry_rate": 0.0, "failed_docs": 0, "cost_per_doc": 0.04}
    base.update(kw)
    return base


class GateTests(unittest.TestCase):
    def evaluate(self, cand, base=None):
        base = base or [summary(), summary(accuracy=0.968, latency_p95_s=21.0)]
        return {g.name: g for g in SEL.evaluate_gates(base, summary(), cand, load_gates())}

    def test_identical_candidate_passes_everything(self):
        self.assertTrue(all(g.status == SEL.PASS for g in self.evaluate(summary()).values()))

    def test_violation_inside_the_spread_is_within_noise(self):
        g = self.evaluate(summary(accuracy=0.9675))["accuracy_not_lower"]       # 0.0005 below the worst, spread 0.002
        self.assertEqual(g.status, SEL.WITHIN_NOISE)

    def test_violation_beyond_the_spread_fails(self):
        self.assertEqual(self.evaluate(summary(accuracy=0.95))["accuracy_not_lower"].status, SEL.FAIL)

    def test_p95_limit_is_25_percent_of_the_worst_baseline(self):
        self.assertEqual(self.evaluate(summary(latency_p95_s=26.0))["p95_increase"].status, SEL.PASS)   # worst 21 * 1.25 = 26.25
        self.assertEqual(self.evaluate(summary(latency_p95_s=27.0))["p95_increase"].status, SEL.WITHIN_NOISE)  # 0.75 s over, spread 1 s
        self.assertEqual(self.evaluate(summary(latency_p95_s=30.0))["p95_increase"].status, SEL.FAIL)

    def test_retry_and_failed_document_gates(self):
        out = self.evaluate(summary(retry_rate=0.06, failed_docs=1))
        self.assertEqual((out["retry_rate"].status, out["no_failed_documents"].status), (SEL.FAIL, SEL.FAIL))

    def test_cost_gate_is_labelled_demo_choice(self):
        out = self.evaluate(summary(cost_per_doc=0.2))["cost_per_doc"]
        self.assertEqual((out.status, out.origin), (SEL.FAIL, "DEMO CHOICE"))

    def test_gates_file_carries_the_repository_limits(self):
        g = load_gates()["candidate_gates"]
        self.assertEqual((g["max_high_coverage_drop"], g["min_overall_delta"], g["max_p95_increase"], g["max_retry_rate"]),
                         (0.02, -0.002, 0.25, 0.05))

    def test_gate_verdict_order(self):
        mk = lambda s: SEL.GateResult("g", "", "", s, "")  # noqa: E731
        self.assertEqual(SEL.gate_verdict([mk("PASS"), mk("WITHIN_NOISE")]), SEL.WITHIN_NOISE)
        self.assertEqual(SEL.gate_verdict([mk("WITHIN_NOISE"), mk("FAIL")]), SEL.FAIL)
        self.assertEqual(SEL.gate_verdict([mk("PASS")]), SEL.PASS)

    def test_dominance(self):
        a = {"validator_accuracy": 0.95, "inconsistent_per_1000": 10, "latency_p95_s": 20, "cost_per_doc": 0.01}
        b = {"validator_accuracy": 0.90, "inconsistent_per_1000": 20, "latency_p95_s": 30, "cost_per_doc": 0.02}
        c = dict(a, cost_per_doc=0.03)
        self.assertTrue(SEL.dominates(a, b))
        self.assertFalse(SEL.dominates(b, a))
        self.assertFalse(SEL.dominates(a, a))
        self.assertFalse(SEL.dominates(a, c) and SEL.dominates(c, a))
        self.assertEqual(SEL.pareto({"a": a, "b": b, "c": c})["b"], ["a"])
        self.assertEqual(SEL.pareto({"a": a, "b": b, "c": c})["a"], [])

    def test_evaluate_ranks_the_story_candidates(self):
        ev = SEL.evaluate("form_w", "M3:low", "M6", ["M3:low", "M4:low", "M5:low"], 40, 3)
        self.assertEqual(ev.candidates["M3:low"]["verdict"], SEL.FAIL)       # same model as the primary: shared errors
        self.assertEqual(ev.candidates["M4:low"]["verdict"], SEL.FAIL)       # p95 and cost
        self.assertEqual(ev.candidates["M5:low"]["verdict"], SEL.PASS)
        self.assertIn("p95_increase", [g.name for g in ev.candidates["M4:low"]["gates"] if g.status == SEL.FAIL])


# ----------------------------------------------------------------------------- A/B and noise

class ABTests(unittest.TestCase):
    def test_target_status_uses_whole_bands(self):
        self.assertEqual(AB.target_status([0.10, 0.12], [0.05, 0.06], "lower"), "improved")
        self.assertEqual(AB.target_status([0.10, 0.12], [0.11, 0.13], "lower"), "within noise")
        self.assertEqual(AB.target_status([0.10, 0.12], [0.13, 0.14], "lower"), "worse")
        self.assertEqual(AB.target_status([0.90, 0.92], [0.95, 0.96], "higher"), "improved")

    def test_unknown_target_raises(self):
        with self.assertRaises(ValueError):
            AB.judge([], [], "nope")

    def test_first_pass_is_inconclusive(self):
        res = AB.run_ab("form_w", "M3:low", "M6", "M5:low", repeats=1, n_docs=DOCS)
        self.assertEqual(res.verdict, AB.INCONCLUSIVE)

    def test_a_a_never_passes(self):
        res = AB.run_ab("form_w", "M3:low", "M6", "M6", repeats=3, n_docs=40)
        self.assertNotEqual(res.verdict, SEL.PASS)

    def test_clear_improvement_passes_and_shared_blind_spot_fails(self):
        self.assertEqual(AB.run_ab("form_w", "M3:low", "M6", "M5:low").verdict, SEL.PASS)
        self.assertEqual(AB.run_ab("form_w", "M3:low", "M6", "M3:low").verdict, SEL.FAIL)

    def test_aa_noise_moves_without_a_change(self):
        aa = AB.aa_noise("form_w", "M3:low", "M6", 4, 40)
        lows = {round(s["low_rate"], 6) for s in aa["summaries"]}
        self.assertGreater(len(lows), 1)
        self.assertGreater(aa["validator_flips"][0], 0)


# ----------------------------------------------------------------------------- execution contract

class ContractTests(unittest.TestCase):
    def verdict(self, name):
        sc = C.scenarios()[name]
        return C.compare_pair_context(sc["left"], sc["right"])

    def test_equal_runs_pass(self):
        self.assertEqual(self.verdict("identical")["status"], C.PASS)

    def test_a_difference_is_not_comparable(self):
        for name in ("concurrency", "timeout", "dataset_release"):
            self.assertEqual(self.verdict(name)["status"], C.NOT_COMPARABLE, name)

    def test_a_missing_item_is_unavailable_not_not_comparable(self):
        res = self.verdict("missing_baseline_contract")
        self.assertEqual(res["status"], C.UNAVAILABLE)
        self.assertEqual(res["checks"]["execution_contract_hash"], C.UNAVAILABLE)

    def test_unavailable_wins_over_a_mismatch(self):
        res = self.verdict("missing_and_mismatch")
        self.assertEqual(res["checks"]["dataset_release"], C.FAIL)
        self.assertEqual(res["status"], C.UNAVAILABLE)

    def test_empty_string_counts_as_missing(self):
        left = C.run_context("f", "r", C.DEFAULT_CONTRACT, evaluation_hash="")
        self.assertEqual(C.compare_pair_context(left, left)["checks"]["evaluation_hash"], C.UNAVAILABLE)

    def test_identity_scope_needs_form_and_release(self):
        res = self.verdict("dataset_release")
        self.assertEqual(res["checks"]["identity_scope"], C.FAIL)
        self.assertEqual(self.verdict("identical")["checks"]["identity_scope"], C.PASS)

    def test_six_compared_items_four_recorded_keys_eight_documented(self):
        self.assertEqual(len(C.COMPARED_ITEMS), 6)
        self.assertEqual(len(C.RECORDED_KEYS), 4)
        self.assertEqual(len(C.DOCUMENTED_ATTRIBUTES), 8)
        self.assertEqual(sum(1 for v in C.DOCUMENTED_ATTRIBUTES.values() if v is None), 4)

    def test_blind_spot_effort_is_not_in_the_hash(self):
        self.assertEqual(self.verdict("blind_spot")["status"], C.PASS)
        self.assertEqual(C.contract_hash({**C.DEFAULT_CONTRACT, "reasoning_effort": "high"}), C.contract_hash(C.DEFAULT_CONTRACT))

    def test_hash_is_none_without_a_contract(self):
        self.assertIsNone(C.contract_hash(None))
        self.assertIsNone(C.contract_hash({}))

    def test_latency_comparability_rules(self):
        base = C.DEFAULT_CONTRACT
        self.assertEqual(C.latency_comparability(base, base), "comparable")
        self.assertIn("missing", C.latency_comparability(None, base))
        self.assertIn("document_concurrency", C.latency_comparability(base, {**base, "document_concurrency": 3}))
        load = {**base, "document_concurrency": 3}
        self.assertIn("LOAD", C.latency_comparability(load, load))

    def test_exit_codes(self):
        self.assertEqual([C.exit_code_for(s) for s in (C.PASS, C.NOT_COMPARABLE, C.UNAVAILABLE)], [0, 1, 3])


# ----------------------------------------------------------------------------- p95

class P95Tests(unittest.TestCase):
    def test_nearest_rank_hand_values(self):
        values = list(range(1, 21))
        self.assertEqual(nearest_rank(values, 95), 19)
        self.assertEqual(nearest_rank(values, 50), 10)
        self.assertEqual(nearest_rank([5, 1, 3], 95), 5)
        self.assertEqual(nearest_rank([], 95), 0.0)

    def test_rank_for(self):
        self.assertEqual((P95.rank_for(5, 95), P95.rank_for(20, 95), P95.rank_for(21, 95), P95.rank_for(100, 95)), (5, 19, 20, 95))
        for n in range(1, 60):
            self.assertEqual(P95.rank_for(n, 95), max(1, ceil(0.95 * n)))

    def test_more_documents_in_flight_raise_p95_with_the_same_call_latency(self):
        res = P95.sweep_in_flight([1, 4, 16], 13, 6.0, 2.0)
        p95s = [r.p95_s for r in res]
        self.assertTrue(p95s[0] < p95s[1] < p95s[2])
        self.assertEqual({r.call_latency_mean_s for r in res}, {6.0})

    def test_single_document_waits_for_nothing(self):
        r = P95.simulate_queue(1, 4, 6.0, 0.0001)
        self.assertEqual((r.mean_limiter_wait_s, r.mean_semaphore_wait_s), (0.0, 0.0))

    def test_the_limiter_binds_when_slots_are_plentiful(self):
        r = P95.simulate_queue(30, 13, 1.0, 0.1, rpm=60, slots=50)
        self.assertGreater(r.mean_limiter_wait_s, 1.0)
        self.assertLess(r.docs_per_minute, 60 / 13 * 1.4)

    def test_semaphore_binds_when_the_limiter_is_loose(self):
        r = P95.simulate_queue(24, 13, 6.0, 1.0, rpm=6000, slots=5)
        self.assertEqual(r.mean_limiter_wait_s, 0.0)
        self.assertGreater(r.mean_semaphore_wait_s, 5.0)

    def test_ceiling(self):
        self.assertAlmostEqual(P95.ceiling_docs_per_minute(17, 60), 60 / 17)


# ----------------------------------------------------------------------------- silent failures

class FailureTests(unittest.TestCase):
    def test_unknown_family_changes_what_runs(self):
        d = F.unknown_family(DOCS, 2)
        self.assertEqual(d["request_current"].effort_in_effect, "low")
        self.assertIsNone(d["request_stale"].effort_in_effect)
        self.assertGreater(d["current"].accuracy, d["stale"].accuracy)
        self.assertLess(d["current"].lat_mean_s, d["stale"].lat_mean_s)
        self.assertTrue(d["detections"])

    def test_routing_audit_catches_the_stale_table(self):
        self.assertTrue(all(r[3] == "ok" for r in F.routing_audit(R.REASONING_PREFIXES)))
        bad = [r for r in F.routing_audit(R.STALE_REASONING_PREFIXES) if r[3] != "ok"]
        self.assertEqual([r[0] for r in bad], ["M5"])

    def test_probe_finds_no_detection_when_effort_is_applied(self):
        events = [F.call_event("M5", "low", R.REASONING_PREFIXES)]
        self.assertEqual(F.effort_not_applied(events, "low"), [])

    def test_primary_outage_is_blocked_by_the_field_count_check(self):
        d = F.primary_outage(0.4, 0, 20)
        self.assertEqual(d["status"], "BLOCKED")
        self.assertEqual(d["docs_failed_reported"], 0)
        self.assertEqual(len(d["below_minimum"]), 8)
        self.assertLess(d["sick"]["accuracy"], d["healthy"]["accuracy"] - 0.2)

    def test_partial_fallback_is_also_caught(self):
        d = F.primary_outage(0.4, 6, 20)
        self.assertEqual(d["status"], "BLOCKED")
        self.assertTrue(all(n == 6 for _, n in d["below_minimum"]))

    def test_truncation_is_not_retried_and_empties_the_validator(self):
        rows = F.truncation_rates(["M4:high"], {"low": 8000, "medium": 8000, "high": 8000}, 100)
        self.assertGreater(rows[0]["truncated"], 80)
        self.assertEqual(rows[0]["retries"], 0)
        eff = F.truncation_effect({"low": 8000, "medium": 8000, "high": 8000}, 20)
        self.assertGreater(eff["small"]["low_rate"], eff["ok"]["low_rate"] + 0.3)
        self.assertGreater(eff["small"]["failed_docs"], 0)

    def test_retry_table_matches_the_attempt_semantics(self):
        rows = {r["case"]: r for r in F.retry_table()}
        self.assertEqual((rows["timeout x3"]["attempts"], rows["timeout x3"]["retries"]), (3, 2))
        self.assertTrue(rows["bad request"]["immediate"])
        self.assertTrue(rows["truncated output (RuntimeError)"]["immediate"])
        self.assertEqual(rows["ok at once"]["retries"], 0)

    def test_model_verdicts(self):
        v = lambda ev: F.summarize_model_events(ev, "M5")["verdict"]  # noqa: E731
        self.assertEqual(v([]), "NO_EVENTS")
        self.assertEqual(v(F.container_events(6, 0)), "OTHER_MODEL")
        self.assertEqual(v(F.container_events(4, 2)), "MIXED")
        self.assertEqual(v(F.container_events(0, 6)), "MODEL_CONFIRMED")

    def test_stale_cache_arms_differ_only_by_noise(self):
        d = F.stale_cache(40)
        spread = max(d["baseline_low"]) - min(d["baseline_low"])
        self.assertLess(abs(sum(d["stale_low"]) / 3 - sum(d["baseline_low"]) / 3), 3 * spread + 0.01)
        self.assertGreater(sum(d["baseline_low"]) / 3 - sum(d["true_low"]) / 3, 0.03)

    def test_bbox_skip_after_a_prefix_update(self):
        d = F.bbox_skip()
        self.assertEqual(d["stale table (rz missing)"]["bbox_calls"], 1)
        self.assertEqual(d["current table"]["bbox_calls"], 0)


# ----------------------------------------------------------------------------- command line and documents

class CliTests(unittest.TestCase):
    def test_every_report_carries_the_simulation_notice(self):
        for argv in (["catalogue"], ["audit"], ["route", "--model", "gx-m1"], ["contract", "--scenario", "identical"],
                     ["p95", "--ranks"], ["calc", "--form", "form_w", "--docs", "50"], ["failures", "retry"],
                     ["screen", "--specs", "M1", "--docs", "10"]):
            code, out = cli(*argv)
            self.assertEqual(code, 0, argv)
            self.assertIn("SIMULATION", out, argv)

    def test_bad_usage_exits_2(self):
        self.assertEqual(cli("route", "--model", "rx.3-m3", "--effort", "extreme")[0], 2)
        self.assertEqual(cli("contract", "--scenario", "nope")[0], 2)
        self.assertEqual(cli("calc", "--form", "nope")[0], 2)
        self.assertEqual(cli("failures", "nope")[0], 2)
        self.assertEqual(cli("screen", "--specs", "M9")[0], 2)

    def test_exit_codes_of_the_decisions(self):
        self.assertEqual(cli("ab", "--candidate", "M5:low")[0], 0)
        self.assertEqual(cli("ab", "--candidate", "M3:low")[0], 1)
        self.assertEqual(cli("ab", "--candidate", "M5:low", "--repeats", "1")[0], 3)
        self.assertEqual(cli("audit", "--stale")[0], 1)
        self.assertEqual(cli("failures", "primary_outage", "--docs", "20")[0], 1)
        self.assertEqual(cli("contract", "--scenario", "missing_baseline_contract")[0], 3)
        self.assertEqual(cli("contract", "--scenario", "concurrency")[0], 1)

    def test_select_exit_code_reflects_the_candidates(self):
        self.assertEqual(cli("select", "--candidates", "M5:low", "--docs", "40")[0], 0)
        self.assertEqual(cli("select", "--candidates", "M4:low", "--docs", "40")[0], 1)

    def test_route_shows_the_wire_difference(self):
        _, current = cli("route", "--model", "rz-m5", "--effort", "low")
        _, stale = cli("route", "--model", "rz-m5", "--effort", "low", "--stale")
        self.assertIn("reasoning_effort=low", current)
        self.assertIn("temperature=0.0", stale)

    def test_readme_names_every_subcommand_and_tool(self):
        readme = (DEMO_ROOT / "README.md").read_text(encoding="utf-8")
        for word in ("catalogue", "route", "audit", "calc", "screen", "pair", "select", "decision", "ab", "contract", "p95", "failures",
                     "check_parity.py", "capture_expected.py", "selection.py", "SIMULATION", "ILLUSTRATIVE"):
            self.assertIn(word, readme, word)

    def test_expected_output_is_current(self):
        self.assertEqual(capture_expected.main(["--check"]), 0)

    def test_expected_output_has_every_moment(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("Exit code:"), len(capture_expected.MOMENTS))
        self.assertGreaterEqual(len(capture_expected.MOMENTS), 25)

    def test_parity_is_optional_and_passes_when_a_checkout_exists(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = check_parity.main([])
        self.assertIn(code, (0, 2), buffer.getvalue())

    def test_gitignore_and_no_timestamps(self):
        self.assertIn("__pycache__", (DEMO_ROOT / ".gitignore").read_text(encoding="utf-8"))
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\b20\d\d-\d\d-\d\d\b", text))
        self.assertIn(SIM_NOTICE.split(":")[0], text)

    def test_gates_json_is_valid(self):
        data = json.loads((DEMO_ROOT / "gates.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data), {"_readme", "candidate_gates", "demo_choices", "ab_settings"})

    def test_report_decision_record_without_a_winner(self):
        ev = SEL.evaluate("form_w", "M3:low", "M6", ["M4:low"], 20, 3)
        text = RP.decision_record(ev, None)
        self.assertIn("no candidate passes all gates", text)


if __name__ == "__main__":
    unittest.main()
