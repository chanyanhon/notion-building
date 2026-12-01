"""Tests for the trace triage demo. Standard library only, fully deterministic.

Run from the demo root:  python3 -B -m unittest discover -s tests -v
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import re
import sys
import tempfile
import unittest
from math import ceil
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DEMO_ROOT / "tools"))

import capture_expected  # noqa: E402
import check_parity  # noqa: E402
import detect as D  # noqa: E402
import gen_logs as G  # noqa: E402
import latency as L  # noqa: E402
import logio  # noqa: E402
import report as RP  # noqa: E402
import run_demo  # noqa: E402
import schema as S  # noqa: E402
import trace as T  # noqa: E402
from common import SIM_NOTICE  # noqa: E402

ALL = list(G.SCENARIOS)


def cli(module, *argv: str) -> tuple[int, str]:
    """Run module.main in-process; return (exit code, stdout)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
        code = module.main(list(argv))
    return code, buffer.getvalue()


def summary_of(scenario: str, job: str | None = None, env: str = "dev"):
    data = G.generate(scenario)
    recs = logio.load_records(data.envs[env])
    job = job or data.intake["job_id"]
    return data, recs, T.summarise(logio.filter_job(recs, job), job)


def messages(scenario: str, env: str = "dev") -> list[dict]:
    out = []
    for e in G.generate(scenario).envs[env]:
        try:
            out.append(json.loads(e["message"]))
        except ValueError:  # the PH config-load line is plain text
            pass
    return out


class GeneratorTests(unittest.TestCase):
    def test_twelve_scenarios(self):
        self.assertEqual(len(G.SCENARIOS), 12)

    def test_every_scenario_is_deterministic(self):
        for name in ALL:
            a, b = G.generate(name), G.generate(name)
            self.assertEqual(a.envs, b.envs, name)
            self.assertEqual(a.jobs, b.jobs, name)

    def test_seed_changes_the_output(self):
        self.assertNotEqual(G.generate("healthy", 11).envs, G.generate("healthy", 12).envs)

    def test_unknown_scenario_raises(self):
        with self.assertRaises(KeyError):
            G.generate("nope")

    def test_cloudwatch_event_shape(self):
        for e in G.generate("healthy").envs["dev"]:
            self.assertEqual(set(e), {"timestamp", "logStreamName", "message"})
            self.assertIsInstance(e["timestamp"], int)

    def test_record_keys_follow_the_json_formatter(self):
        rec = next(r for r in messages("healthy") if r.get("event"))
        self.assertEqual(list(rec)[:6], ["timestamp", "level", "logger", "message", "job_id", "event"])
        self.assertEqual(rec["message"], "latency_event")
        self.assertEqual(rec["logger"], "ocr.latency")
        self.assertEqual(rec["job_id"], rec["event"]["job_id"])
        self.assertEqual(rec["event_name"], rec["event"]["event_name"])

    def test_flattened_keys_never_overwrite_the_record(self):
        rec = G.build_record(946684800000, "INFO", "x", "msg", "real-id", {"job_id": "other", "level": "WARN", "extra": 1})
        self.assertEqual(rec["job_id"], "real-id")
        self.assertEqual(rec["level"], "INFO")
        self.assertEqual(rec["extra"], 1)

    def test_timestamp_has_second_resolution(self):
        for rec in messages("healthy")[:20]:
            self.assertRegex(rec["timestamp"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d$")

    def test_every_event_name_and_dimension_is_in_the_schema(self):
        for name in ALL:
            for env in G.generate(name).envs:
                for rec in messages(name, env):
                    ev = rec.get("event")
                    if not isinstance(ev, dict):  # PH-shaped records have another layout
                        continue
                    self.assertIn(ev["event_name"], S.EVENTS)
                    component, stage, dims = S.EVENTS[ev["event_name"]]
                    self.assertEqual((ev["component"], ev["stage"]), (component, stage))
                    extra = set(ev) - set(S.COMMON_EVENT_FIELDS) - set(dims) - {"error_type"}
                    self.assertFalse(extra, f"{ev['event_name']}: {extra}")

    def test_common_fields_on_every_event(self):
        for rec in messages("truncated_validator"):
            if rec.get("event"):
                for key in ("latency_event_version", "event_name", "component", "stage", "status", "job_id"):
                    self.assertIn(key, rec["event"])
                self.assertEqual(rec["event"]["latency_event_version"], 1)

    def test_emitter_rejects_a_dimension_outside_the_schema(self):
        em = G.Emitter("j", 0.0)
        with self.assertRaises(ValueError):
            em.event(0.0, "worker_started", made_up_field=1)
        with self.assertRaises(KeyError):
            em.event(0.0, "not_an_event")

    def test_unbound_records_carry_a_dash(self):
        dashes = [r for r in messages("healthy") if r["job_id"] == "-"]
        self.assertEqual(len(dashes), 2)

    def test_events_are_written_at_completion_never_before_the_job_started(self):
        _, _, s = summary_of("healthy")
        for e in s["events"]:
            if e["dur"]:
                self.assertGreaterEqual(e["t"] - e["dur"], -0.06, e["name"])

    def test_the_final_celery_line_is_truncated_and_holds_no_values(self):
        lines = [r["message"] for r in messages("healthy") if r["logger"] == "celery.app.trace"]
        self.assertEqual(len(lines), 3)
        self.assertTrue(all("truncated" in m and "SYNVAL" not in m for m in lines))

    def test_retry_count_is_cumulative_per_lane(self):
        _, _, s = summary_of("retry_storm")
        self.assertTrue(s["retries"])
        for role, row in s["llm"].items():
            self.assertEqual(row["retry_count_max"], row["retry_events"], role)

    def test_retry_events_respect_the_attempt_limit(self):
        for name in ("retry_storm", "retry_storm"):
            for rec in messages(name):
                ev = rec.get("event")
                if ev and ev["event_name"] == "llm_retry":
                    self.assertLess(ev["attempt"], ev["max_retries"])
                    self.assertEqual(ev["max_retries"], 3)
                    self.assertEqual(ev["status"], "retry")

    def test_every_failed_attempt_writes_its_own_error_event(self):
        _, _, s = summary_of("retry_storm")
        errors = sum(r["err"] for r in s["llm"].values())
        self.assertGreaterEqual(errors, len(s["retries"]))

    def test_truncation_writes_a_usage_line_with_no_output(self):
        _, _, s = summary_of("truncated_validator")
        self.assertTrue(any(u["finish"] == "length" and u["output"] == "0" for u in s["reasoning_usage"]))

    def test_field_count_depends_on_the_profile(self):
        kw = dict(n=5, created_s=0.0, failed_segments=("r1c1",))
        for normalised, expected in ((True, 48), (False, 40)):
            events, _ = G.simulate_job(G.JobSpec(normalised=normalised, **kw))
            lane = next(json.loads(e["message"])["event"] for e in events
                        if '"lane_extraction_completed"' in e["message"] and '"primary"' in e["message"])
            self.assertEqual(lane["field_count"], expected)

    def test_old_build_has_no_lane_events(self):
        events, _ = G.simulate_job(G.JobSpec(n=6, created_s=0.0, build="old"))
        text = "".join(e["message"] for e in events)
        self.assertNotIn("lane_extraction_completed", text)
        self.assertNotIn("dual_lane_extraction_wall_s", text)

    def test_harness_page_is_four_thirds_larger(self):
        _, _, prod = summary_of("harness_pdf_wrap", None, "dev")
        data = G.generate("harness_pdf_wrap")
        other_id = data.intake["compare"]["job_id"]
        other = T.summarise(logio.filter_job(logio.load_records(data.envs["harness"]), other_id), other_id)
        ratio = ([x for x in other["segmenter"] if x["kind"] == "grid"][0]["page"][0]
                 / [x for x in prod["segmenter"] if x["kind"] == "grid"][0]["page"][0])
        self.assertAlmostEqual(ratio, 4 / 3, delta=0.01)

    def test_dataset_round_trip_through_files(self):
        data = G.generate("expired_logs")
        with tempfile.TemporaryDirectory() as tmp:
            data.write(Path(tmp))
            again = G.Dataset.read(Path(tmp))
        self.assertEqual(again.envs, data.envs)
        self.assertEqual(again.jobs, data.jobs)
        self.assertEqual(again.intake, data.intake)

    def test_cold_start_shape_has_no_job_id(self):
        events = G.generate("cold_start_model_cache").envs["dev"]
        self.assertTrue(any("getAppConfig resp content" in e["message"] for e in events))
        self.assertTrue(any('"primary_model"' in e["message"] for e in events))
        self.assertFalse(any('"job_id"' in e["message"] for e in events))

    def test_runs_have_the_stated_sizes(self):
        for name in ("base5", "base30"):
            data = G.generate_run(name)
            self.assertEqual(len(data.jobs["dev"]), G.RUNS[name]["n"])

    def test_stored_result_holds_only_placeholders(self):
        data = G.generate("healthy")
        result = json.loads(data.jobs["dev"][0]["result"])
        values = [v for v in result["fields"].values() if v is not None]
        self.assertTrue(all(v.startswith("SYNVAL-") for v in values))

    def test_model_family_prefix_rule(self):
        cases = {"gpt-5.2-sim": "reasoning", "gemini-sim-a": "gemini", "gpt-6": "reasoning", "gpt-7-sim": "gpt4", "o3-mini": "reasoning",
                 "openai/gpt-5-mini": "reasoning", "sim-x": "gpt4"}
        for model, family in cases.items():
            self.assertEqual(S.model_family(model), family, model)


class TraceTests(unittest.TestCase):
    def test_filter_by_job_id_excludes_the_neighbours(self):
        data = G.generate("healthy")
        recs = logio.load_records(data.envs["dev"])
        found = logio.filter_job(recs, data.intake["job_id"])
        self.assertTrue(found)
        self.assertTrue(all(r.job_id == data.intake["job_id"] for r in found))
        self.assertLess(len(found), len(recs))
        self.assertEqual(logio.unbound_count(recs), 2)

    def test_empty_job_id_matches_nothing(self):
        recs = logio.load_records(G.generate("healthy").envs["dev"])
        self.assertEqual(logio.filter_job(recs, ""), [])

    def test_records_are_sorted_by_millisecond_timestamp(self):
        recs = logio.load_records(list(reversed(G.generate("healthy").envs["dev"])))
        self.assertEqual([r.ts_ms for r in recs], sorted(r.ts_ms for r in recs))

    def test_not_found_exits_2_with_the_real_text(self):
        code, out = cli(T, "--scenario", "expired_logs")
        self.assertEqual(code, 2)
        self.assertEqual(out.strip(), S.NOT_FOUND_TEXT.format(job="sim-job-0003", env="dev"))

    def test_found_exits_0(self):
        code, out = cli(T, "--scenario", "healthy")
        self.assertEqual(code, 0)
        self.assertIn("start = end - duration_s", out)

    def test_start_is_end_minus_duration(self):
        _, _, s = summary_of("healthy")
        pipeline_start = s["pipeline_end_t"] - s["pipeline_s"]
        lane = next(row for row in s["lanes"] if row["kind"] == "extraction" and row["lane"] == "primary")
        self.assertAlmostEqual(lane["start"], lane["end"] - lane["dur"], places=6)
        self.assertLess(abs(lane["start"] - pipeline_start), 0.2)

    def test_streaming_segment_event_includes_the_model_calls(self):
        _, _, s = summary_of("healthy")
        lane = next(row for row in s["lanes"] if row["kind"] == "extraction" and row["lane"] == "primary")
        seg = next(p for p in s["segment_passes"] if p["label"] == "extraction:primary")
        self.assertTrue(seg["streaming"])
        self.assertAlmostEqual(seg["dur"], lane["dur"], delta=0.05)
        self.assertEqual(s["render_events"], 0)

    def test_the_validator_runs_in_parallel_when_it_is_not_slower(self):
        _, _, s = summary_of("healthy")
        self.assertLess(s["prefetch"]["end"], s["feature_end"][S.FEATURE_EXTRACTION])

    def test_a_slower_validator_costs_wall_time(self):
        _, _, s = summary_of("truncated_validator")
        self.assertGreater(s["prefetch"]["end"], s["feature_end"][S.FEATURE_EXTRACTION])

    def test_markers_are_exactly_the_six_of_the_real_tool(self):
        data = G.generate("healthy")
        recs = logio.filter_job(logio.load_records(data.envs["dev"]), data.intake["job_id"])
        m = T.markers_summary("dev", recs)
        self.assertEqual(list(m["markers"]), list(S.TRACE_MARKERS))
        self.assertEqual(m["markers"]["pipeline_completed"]["count"], 1)
        self.assertEqual(m["markers"]["validation_complete"]["count"], 1)
        self.assertEqual(m["markers"]["error"]["count"], 0)
        self.assertEqual(m["markers"]["lane_merge_completed"]["count"], 2)  # the event record and its flattened key

    def test_the_generic_error_marker_counts_the_failed_line_without_naming_it(self):
        data = G.generate("silent_segment_failure")
        recs = logio.filter_job(logio.load_records(data.envs["dev"]), data.intake["job_id"])
        m = T.markers_summary("dev", recs)
        self.assertEqual(m["markers"]["error"]["count"], 1)
        self.assertNotIn("FAILED", json.dumps(m))

    def test_markers_do_not_count_retries_or_waits(self):
        data = G.generate("retry_storm")
        recs = logio.filter_job(logio.load_records(data.envs["dev"]), data.intake["job_id"])
        m = T.markers_summary("dev", recs)
        self.assertEqual(set(m["markers"]), set(S.TRACE_MARKERS))
        self.assertGreater(sum(1 for r in recs if r.name == "llm_retry"), 0)

    def test_no_tool_prints_a_document_value_or_exception_text(self):
        for name in ALL:
            data = G.generate(name)
            for module in (T, D, RP):
                _, out = cli(module, "--scenario", name)
                self.assertNotIn("SYNVAL", out, f"{module.__name__} {name}")
                self.assertNotIn("Error code:", out)
                self.assertNotIn("Increase _REASONING", out)
            if data.intake.get("job_id"):
                _, out = cli(T, "--scenario", name, "--result")
                self.assertNotIn("SYNVAL", out)

    def test_failure_text_is_reduced_to_a_category(self):
        _, out = cli(T, "--scenario", "truncated_validator")
        self.assertIn("truncated_output:6", out)
        self.assertIn("text withheld", out)
        self.assertEqual(T.classify_failure("Error code: 429 - x"), "rate_limit")
        self.assertEqual(T.classify_failure("Request timed out."), "timeout")
        self.assertEqual(T.classify_failure("whatever"), "other")

    def test_stored_counts_without_values(self):
        data, _, _ = summary_of("truncated_validator")
        counts = T.stored_counts(T.find_record(data.jobs["dev"], data.intake["job_id"]))
        self.assertEqual((counts["fields"], counts["validator_value_null"], counts["pipeline_errors"]), (48, 45, 0))
        self.assertNotIn("SYNVAL", json.dumps(counts))

    def test_missing_stored_record_uses_the_real_wording(self):
        self.assertEqual(T.stored_counts(None), {"saved": False, "reason": S.RESULT_NOT_FOUND_TEXT})

    def test_trace_needs_a_job_id(self):
        data = G.generate("healthy")
        with tempfile.TemporaryDirectory() as tmp:
            data.write(Path(tmp))
            (Path(tmp) / "intake.json").unlink()
            code, out = cli(T, "--logs", tmp)
        self.assertEqual(code, 2)
        self.assertIn("cannot trace without a job id", out)

    def test_events_file_has_one_message_per_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "events.txt"
            code, _ = cli(T, "--scenario", "healthy", "--events-out", str(target))
            lines = target.read_text(encoding="utf-8").splitlines()
        data = G.generate("healthy")
        expected = len(logio.filter_job(logio.load_records(data.envs["dev"]), data.intake["job_id"]))
        self.assertEqual((code, len(lines)), (0, expected))

    def test_bad_source_choices_exit_2(self):
        self.assertEqual(cli(T)[0], 2)
        self.assertEqual(cli(T, "--scenario", "nope")[0], 2)
        self.assertEqual(cli(T, "--scenario", "healthy", "--logs", "/nonexistent")[0], 2)

    def test_the_trace_module_is_the_local_one(self):
        self.assertTrue(Path(T.__file__).resolve().is_relative_to(DEMO_ROOT / "tools"))


class DetectTests(unittest.TestCase):
    def diag(self, scenario: str, **kw):
        return D.diagnose(G.generate(scenario), kw.pop("job", None), kw.pop("env", None), **kw)

    def rules(self, scenario: str, status: str | None = None, **kw) -> set[str]:
        return {h.rule for h in self.diag(scenario, **kw)["hypotheses"] if status in (None, h.status)}

    def test_healthy_has_no_red_flag_and_exits_0(self):
        self.assertEqual(self.rules("healthy"), set())
        code, out = cli(D, "--scenario", "healthy")
        self.assertEqual(code, 0)
        self.assertIn("does not clear the report", out)

    def test_truncated_validator(self):
        self.assertEqual(self.rules("truncated_validator", D.SUPPORTED), {"R03"})

    def test_silent_segment_failure(self):
        self.assertEqual(self.rules("silent_segment_failure", D.SUPPORTED), {"R04"})

    def test_retry_storm_supports_two_hypotheses(self):
        self.assertEqual(self.rules("retry_storm", D.SUPPORTED), {"R04", "R05"})

    def test_retry_storm_for_a_job_outside_the_window_is_inconclusive(self):
        result = self.diag("retry_storm", job="sim-job-0001")
        self.assertEqual({h.rule: h.status for h in result["hypotheses"]}, {"R05": D.PARTIAL})
        code, out = cli(D, "--scenario", "retry_storm", "--job", "sim-job-0001")
        self.assertEqual(code, 3)
        self.assertIn("NOT ENOUGH EVIDENCE", out)

    def test_queue_backlog(self):
        self.assertEqual(self.rules("queue_backlog", D.SUPPORTED), {"R06"})

    def test_high_semaphore_wait(self):
        self.assertEqual(self.rules("high_semaphore_wait", D.SUPPORTED), {"R07"})

    def test_build_skew_finds_one_change_point(self):
        result = self.diag("build_skew")
        h = next(h for h in result["hypotheses"] if h.rule == "R08")
        self.assertEqual(h.status, D.SUPPORTED)
        self.assertTrue(any("one change point" in line for line in h.evidence))
        self.assertTrue(any("this job is in shape 1" in line for line in h.evidence))

    def test_cold_start_is_mixed(self):
        result = self.diag("cold_start_model_cache")
        self.assertEqual(result["kind"], "ph")
        self.assertEqual([h.rule for h in result["hypotheses"]], ["R09"])
        self.assertIn("verdict MIXED", result["hypotheses"][0].evidence[0])

    def test_cold_start_confirmed_model_gives_no_hypothesis(self):
        events = [{"timestamp": 1, "logStreamName": "x/abcdef01", "message": '{"fields": {"primary_model": "m"}}'}]
        ctx = D.Context("dev", "", [], [], None, None)
        self.assertIsNone(D.rule_cold_start(ctx, events, "m"))

    def test_cold_start_without_events_is_partial(self):
        ctx = D.Context("dev", "", [], [], None, None)
        h = D.rule_cold_start(ctx, [], "m")
        self.assertEqual(h.status, D.PARTIAL)

    def test_other_model_verdict(self):
        events = [{"timestamp": 1, "logStreamName": "x/abcdef01", "message": '{"primary_model": "old"}'}]
        h = D.rule_cold_start(D.Context("dev", "", [], [], None, None), events, "new")
        self.assertIn("OTHER_MODEL", h.evidence[0])

    def test_expired_logs_find_nothing_anywhere(self):
        result = self.diag("expired_logs")
        self.assertFalse(result["found"])
        self.assertEqual(result["elsewhere"], {})
        self.assertEqual(D.conclusion(result)[1], 3)

    def test_wrong_environment_is_found_elsewhere(self):
        result = self.diag("wrong_environment")
        self.assertEqual(list(result["elsewhere"]), ["uat"])
        self.assertIn("lookup problem", D.conclusion(result)[0])

    def test_wrong_job_id_needs_a_claim_to_fire(self):
        self.assertEqual(self.rules("wrong_job_id", D.SUPPORTED), {"R02"})
        self.assertEqual(self.rules("healthy", claim_doc_type="sim_form_x"), {"R02"})
        self.assertEqual(self.rules("healthy", claim_doc_type="sim_form_a"), set())

    def test_harness_wrap_is_recognised_by_the_ratio(self):
        data = G.generate("harness_pdf_wrap")
        against = data.intake["compare"]
        self.assertEqual(self.rules("harness_pdf_wrap", D.SUPPORTED, against=against["job_id"], against_env=against["env"]), {"R10"})
        self.assertEqual(self.rules("harness_pdf_wrap", D.SUPPORTED), set())  # without the second job there is nothing to compare
        ctx = D.Context("dev", "j", [], [], T.summarise(logio.filter_job(logio.load_records(data.envs["dev"]), data.intake["job_id"]), "j"), None)
        other = T.summarise(logio.filter_job(logio.load_records(data.envs["harness"]), data.intake["compare"]["job_id"]), "k")
        other["segmenter"] = [dict(x, page=(int(x["page"][0] * 1.2), x["page"][1])) for x in other["segmenter"]]
        ctx.against = other
        self.assertEqual(D.rule_harness_wrap(ctx).status, D.PARTIAL)

    def test_family_expectation(self):
        self.assertEqual(self.rules("healthy"), set())
        self.assertEqual(self.rules("healthy", expect_family="gemini"), {"R11"})
        events, record = G.simulate_job(G.JobSpec(n=8, created_s=0.0, validator_model="gpt-7-sim"))
        recs = logio.load_records(events)
        s = T.summarise(logio.filter_job(recs, "sim-job-0008"), "sim-job-0008")
        h = D.rule_family(D.Context("dev", "j", recs, recs, s, None, expect_family="reasoning"))
        self.assertEqual(h.status, D.SUPPORTED)
        self.assertIn("gpt4", h.evidence[0])

    def test_worker_death_and_pipeline_failure_rules(self):
        _, _, s = summary_of("healthy")
        ctx = D.Context("dev", "j", [], [], dict(s, worker_retry_number=1, recovery_lines=2), None)
        self.assertEqual(D.rule_worker_died(ctx).status, D.SUPPORTED)
        ctx = D.Context("dev", "j", [], [], dict(s, worker_retry_number=1), None)
        self.assertEqual(D.rule_worker_died(ctx).status, D.PARTIAL)
        ctx = D.Context("dev", "j", [], [], dict(s, pipeline_status="error", failed_step_count=1), None)
        self.assertEqual(D.rule_pipeline_failed(ctx).rule, "R13")

    def test_lane_b_empty_rule(self):
        events, _ = G.simulate_job(G.JobSpec(n=9, created_s=0.0, lane_b_fail=True))
        recs = logio.load_records(events)
        s = T.summarise(logio.filter_job(recs, "sim-job-0009"), "sim-job-0009")
        self.assertEqual(s["merge"], {"override": 3, "non_null": 0})
        h = D.rule_lane_b_empty(D.Context("dev", "j", recs, recs, s, None))
        self.assertEqual(h.status, D.PARTIAL)
        self.assertTrue(any("crop error" in line for line in h.evidence))

    def test_degraded_steps_are_partial_only(self):
        _, _, s = summary_of("healthy")
        s = dict(s, review={"status": "error"}, dpi_halved_lines=1)
        h = D.rule_degraded(D.Context("dev", "j", [], [], s, None))
        self.assertEqual(h.status, D.PARTIAL)

    def test_a_hypothesis_without_evidence_is_refused(self):
        with self.assertRaises(ValueError):
            D.Hypothesis("RX", "t", D.SUPPORTED, ["config"], "accuracy", [])

    def test_buckets_and_tracks_are_the_case_tools_values(self):
        for name in ALL:
            for h in self.diag(name)["hypotheses"]:
                self.assertTrue(set(h.buckets) <= set(S.ROOT_CAUSES), (name, h.buckets))
        with self.assertRaises(ValueError):
            D.Hypothesis("RX", "t", D.SUPPORTED, ["contract"], "accuracy", ["e"])
        with self.assertRaises(ValueError):
            D.Hypothesis("RX", "t", D.SUPPORTED, ["config"], "speed", ["e"])
        self.assertNotIn("contract", S.ROOT_CAUSES)
        self.assertIn("contract", S.TRACKS)

    def test_output_names_candidates_and_never_a_verdict(self):
        for name in ALL:
            _, out = cli(D, "--scenario", name)
            self.assertNotRegex(out.lower(), r"the root cause is|root cause:")
            self.assertIn("Not visible to this tool", out)

    def test_exit_codes(self):
        expected = {"healthy": 0, "truncated_validator": 0, "expired_logs": 3, "wrong_environment": 3, "cold_start_model_cache": 0}
        for name, code in expected.items():
            self.assertEqual(cli(D, "--scenario", name)[0], code, name)
        self.assertEqual(cli(D, "--scenario", "nope")[0], 2)

    def test_the_marked_thresholds_are_demo_choices(self):
        text = (DEMO_ROOT / "tools" / "detect.py").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"# \[demo\]", text)), 5)

    def test_matrix_covers_every_scenario(self):
        code, out = cli(run_demo, "matrix")
        self.assertEqual(code, 0)
        for name in ALL:
            self.assertIn(name, out)


class LatencyTests(unittest.TestCase):
    def test_nearest_rank_matches_the_formula(self):
        for n in range(1, 41):
            values = [float(i * 3 % 17) + i / 100 for i in range(n)]
            ordered = sorted(values)
            for p in (50, 90, 95, 99):
                self.assertEqual(L.nearest_rank(values, p), ordered[max(0, ceil(p / 100 * n) - 1)])
        self.assertEqual(L.nearest_rank([], 95), 0.0)

    def test_nearest_rank_matches_the_repository_function_when_present(self):
        path = DEMO_ROOT.parents[2] / "ocr_eval_mlflow" / "src" / "ocr_eval_mlflow" / "tracking" / "metrics.py"
        if not path.is_file():
            self.skipTest("no workspace checkout")
        spec = importlib.util.spec_from_file_location("real_metrics", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        values = [18.2, 19.5, 21.0, 22.4, 41.0, 3.3, 9.9]
        for p in (50, 90, 95, 99):
            self.assertEqual(L.nearest_rank(values, p), module.nearest_rank(values, p))
        self.assertEqual(L.timing_family(values)["p95"], module.summarize_timing(values, "x")["x.p95_s"])

    def test_with_five_documents_p95_is_the_maximum(self):
        values = [18.2, 19.5, 21.0, 22.4, 41.0]
        self.assertEqual(L.nearest_rank(values, 95), 41.0)
        self.assertEqual(L.nearest_rank(values[:4] + [22.9], 95), 22.9)

    def test_with_twenty_documents_p95_is_the_second_largest(self):
        values = [float(i) for i in range(1, 21)]
        self.assertEqual(L.nearest_rank(values, 95), 19.0)
        self.assertEqual(L.nearest_rank(values[:19], 95), 19.0)  # n=19: still the largest

    def test_the_warning_appears_below_twenty_only(self):
        self.assertIn("equals the maximum", L.p95_note(5))
        self.assertIn("equals the maximum", L.p95_note(19))
        self.assertIsNone(L.p95_note(20))

    def test_timing_family_keys(self):
        fam = L.timing_family([1.0, 2.0, 3.0])
        self.assertEqual(set(fam), {"n", "mean", "median", "p90", "p95", "p99", "max", "std"})
        self.assertEqual(L.timing_family([]), {})

    def test_contract_hash_needs_every_key(self):
        self.assertIsNone(L.contract_hash(None))
        self.assertIsNone(L.contract_hash({"parallel": True, "document_concurrency": 1}))
        self.assertIsNone(L.contract_hash({**G.BASE_CONTRACT, "max_retries": None}))
        self.assertEqual(L.contract_hash(G.BASE_CONTRACT), L.contract_hash(dict(G.BASE_CONTRACT)))
        self.assertNotEqual(L.contract_hash(G.BASE_CONTRACT), L.contract_hash({**G.BASE_CONTRACT, "document_concurrency": 4}))

    def test_comparability_statuses_and_precedence(self):
        base = {**G.BASE_IDENTITY, "execution_contract_hash": "h1"}
        self.assertEqual(L.compare_pair_context(base, dict(base))["status"], "PASS")
        self.assertEqual(L.compare_pair_context(base, {**base, "execution_contract_hash": "h2"})["status"], "NOT_COMPARABLE")
        self.assertEqual(L.compare_pair_context(base, {**base, "execution_contract_hash": None})["status"], "UNAVAILABLE")
        both = L.compare_pair_context(base, {**base, "document_set_hash": "x", "execution_contract_hash": None})
        self.assertEqual(both["status"], "UNAVAILABLE")  # unavailable wins over a mismatch
        self.assertEqual(both["checks"]["document_set_hash"], "FAIL")
        self.assertEqual(L.compare_pair_context({**base, "form": "a"}, {**base, "form": "b"})["checks"]["identity_scope"], "FAIL")

    def test_different_concurrency_is_not_comparable_and_prints_no_delta(self):
        result = L.compare_runs("base5", "cand5_conc4")
        self.assertEqual(result["verdict"], "NOT_COMPARABLE")
        self.assertIsNone(result["delta"])
        self.assertEqual(L.compare_exit(result), 3)
        text = L.render_compare(result)
        self.assertIn("No delta is printed", text)
        self.assertNotRegex(text, r"p95: [\d.]+ -> ")

    def test_missing_contract_is_unavailable(self):
        result = L.compare_runs("base5", "base5_nocontract")
        self.assertEqual(result["verdict"], "UNAVAILABLE")
        self.assertIn("execution_contract_hash unavailable", result["comparability"]["mismatches"])

    def test_another_document_set_is_not_comparable(self):
        result = L.compare_runs("base5", "cand5_otherset")
        self.assertEqual(result["verdict"], "NOT_COMPARABLE")
        self.assertIn("document_set_hash mismatch", result["comparability"]["mismatches"])

    def test_comparable_runs_get_a_delta_and_gates(self):
        result = L.compare_runs("base30", "cand30_same")
        self.assertEqual(result["verdict"], "PASS")
        self.assertTrue(result["gates"]["p95"] and result["gates"]["retry"])
        self.assertEqual(L.compare_exit(result), 0)

    def test_a_run_compared_with_itself_has_no_change(self):
        result = L.compare_runs("base5", "base5")
        self.assertEqual(result["verdict"], "PASS")
        self.assertEqual(result["delta"]["change"], 0.0)

    def test_the_p95_gate_fails_for_a_much_slower_model(self):
        result = L.compare_runs("base30", "cand30_slow")
        self.assertEqual(result["verdict"], "PASS")
        self.assertFalse(result["gates"]["p95"])
        self.assertEqual(L.compare_exit(result), 1)

    def test_the_retry_gate_fails_when_many_documents_retry(self):
        result = L.compare_runs("base30", "cand30_retries")
        self.assertFalse(result["gates"]["retry"])
        self.assertGreater(result["cand"]["docs_with_retry"] / 30, S.GATE_RETRY_RATE_MAX)

    def test_small_runs_carry_the_warning(self):
        result = L.compare_runs("base5", "cand5_conc4")
        self.assertEqual(len(result["warnings"]), 2)
        self.assertEqual(L.compare_runs("base30", "cand30_same")["warnings"], [])

    def test_stage_table_separates_queueing_from_pipeline_time(self):
        values = L.job_values(G.generate("queue_backlog"))
        self.assertGreater(L.nearest_rank(values["queue_wait_s"], 95), 2 * L.nearest_rank(values["pipeline_s"], 95))
        quiet = L.job_values(G.generate("high_semaphore_wait"))
        self.assertGreater(max(quiet["semaphore_wait_s"]), 20.0)

    def test_scenario_stage_output_says_the_contract_is_unavailable(self):
        code, out = cli(L, "stages", "--scenario", "queue_backlog")
        self.assertEqual(code, 0)
        self.assertIn("UNAVAILABLE", out)
        self.assertIn("equals the maximum", out)

    def test_run_stage_output_shows_the_contract(self):
        code, out = cli(L, "stages", "--run", "base30")
        self.assertEqual(code, 0)
        self.assertIn("document_concurrency=1", out)
        self.assertNotIn("WARNING", out)

    def test_p95_illustration_shows_the_swap(self):
        code, out = cli(L, "p95", "--values", "18.2", "19.5", "21.0", "22.4", "41.0", "--swap", "41.0", "22.9")
        self.assertEqual(code, 0)
        self.assertIn("p95 moved from 41 to 22.9", out)

    def test_compare_cli_exit_codes_and_usage(self):
        self.assertEqual(cli(L, "compare", "--base", "base30", "--cand", "cand30_same")[0], 0)
        self.assertEqual(cli(L, "compare", "--base", "base5", "--cand", "cand5_conc4")[0], 3)
        self.assertEqual(cli(L, "compare", "--base", "base30", "--cand", "cand30_slow")[0], 1)
        self.assertEqual(cli(L, "compare", "--base", "nope", "--cand", "base5")[0], 2)
        self.assertEqual(cli(L, "stages", "--run", "nope")[0], 2)


class ReportTests(unittest.TestCase):
    def test_no_id_and_no_value_survives_in_any_report(self):
        for name in ALL:
            _, out = cli(RP, "--scenario", name)
            self.assertNotRegex(out, r"sim-job-\d{4}", name)
            self.assertNotIn("SYNVAL", out, name)
            self.assertNotIn("sim-job-table", out)
            self.assertIn("(masked)", out)

    def test_the_job_gets_an_alias(self):
        _, out = cli(RP, "--scenario", "truncated_validator")
        self.assertIn("job-A", out)

    def test_masker_aliases_and_detects_leaks(self):
        m = RP.Masker(["sim-job-0042", "sim-job-0043"])
        text = m.mask("a sim-job-0042 b sim-job-0043 c sim-job-0099 d SYNVAL-0001-002 e sim-job-table")
        self.assertEqual(text, "a job-A b job-B c job-? d <value> e <job table>")
        self.assertEqual(m.leaks("still sim-job-0043 here"), ["sim-job-0043"])

    def test_the_report_states_what_was_not_done(self):
        _, out = cli(RP, "--scenario", "healthy")
        self.assertEqual(out.count("NOT DONE (outside this tool)"), 2)
        self.assertIn("root_cause stays 'unknown'", out)

    def test_the_report_for_a_missing_trace_asks_to_rerun(self):
        _, out = cli(RP, "--scenario", "expired_logs")
        self.assertIn("a new job id is then the evidence", out)
        self.assertIn("searched: dev, prod, uat", out)

    def test_containers_get_aliases_in_the_ph_report(self):
        _, out = cli(RP, "--scenario", "cold_start_model_cache")
        self.assertIn("container-1", out)
        self.assertNotRegex(out, r"\b[0-9a-f]{8}\b")

    def test_every_report_lists_the_questions_for_the_reporter(self):
        for name in ALL:
            _, out = cli(RP, "--scenario", name)
            self.assertIn("not a screenshot", out)


class CliTests(unittest.TestCase):
    def test_no_arguments_and_unknown_commands(self):
        self.assertEqual(cli(run_demo)[0], 2)
        self.assertEqual(cli(run_demo, "nope")[0], 2)
        self.assertEqual(cli(run_demo, "--help")[0], 0)

    def test_scenarios_lists_all_twelve_and_the_notice(self):
        code, out = cli(run_demo, "scenarios")
        self.assertEqual(code, 0)
        self.assertIn(SIM_NOTICE, out)
        for name in ALL:
            self.assertIn(name, out)

    def test_every_tool_prints_the_simulation_notice(self):
        for module, args in ((T, ["--scenario", "healthy"]), (D, ["--scenario", "healthy"]), (RP, ["--scenario", "healthy"]),
                             (L, ["stages", "--run", "base5"])):
            self.assertIn("SIMULATION", cli(module, *args)[1], module.__name__)

    def test_gen_writes_files_that_the_tools_read_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, out = cli(G, "--scenario", "silent_segment_failure", "--out", tmp)
            self.assertEqual(code, 0)
            self.assertTrue((Path(tmp) / "dev.jsonl").is_file())
            _, from_files = cli(T, "--logs", tmp, "--result")
            _, in_memory = cli(T, "--scenario", "silent_segment_failure", "--result")
            strip = lambda text: [line for line in text.splitlines() if not line.startswith("job:")]
            self.assertEqual(strip(from_files), strip(in_memory))
            self.assertEqual(cli(D, "--logs", tmp)[0], 0)

    def test_gen_rejects_an_unknown_scenario(self):
        self.assertEqual(cli(G, "--scenario", "nope")[0], 2)

    def test_triage_runs_trace_then_detect(self):
        code, out = cli(run_demo, "triage", "--scenario", "truncated_validator")
        self.assertEqual(code, 0)
        self.assertLess(out.index("STEP 1"), out.index("STEP 2"))
        self.assertIn("R03", out)

    def test_parity_with_a_checkout_when_one_exists(self):
        code, out = cli(check_parity)
        if code == 2:
            self.skipTest("no workspace checkout")
        self.assertEqual(code, 0, out)

    def test_expected_output_is_up_to_date(self):
        self.assertEqual(capture_expected.main(["--check"]), 0)

    def test_expected_output_has_one_block_per_moment(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"^## \d+\. ", text, re.M)), len(capture_expected.MOMENTS))
        self.assertEqual(text.count("Exit code: "), len(capture_expected.MOMENTS))

    def test_expected_output_holds_no_value_and_no_real_looking_id(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertNotIn("SYNVAL", text)
        self.assertNotRegex(text, r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
        self.assertNotRegex(text, r"https?://|amazonaws|arn:aws|AKIA")


if __name__ == "__main__":
    unittest.main()
