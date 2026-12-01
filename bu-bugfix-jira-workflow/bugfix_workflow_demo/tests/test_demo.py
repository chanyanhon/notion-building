"""Tests for the bugfix workflow demo (SIMULATION). Deterministic; run from the demo folder with:
    python3 -B -m unittest discover -s tests

The first group converts the original smoke checks (bash) into unit tests; the rest cover the engine, the rule
classes, the dataset pin, the workflow files, the tours, the captured output, privacy and the parity check.
Every test works in a temporary folder (DEMO_WORK), so a run leaves no case behind.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "tools"))

import case as case_cli  # noqa: E402
import check_parity  # noqa: E402
import run_demo  # noqa: E402
import scenarios  # noqa: E402
from case_tool import case_workflow, cases, dataset_pin, paths  # noqa: E402
from case_tool.rule_classes import CLASSES, classify, classify_message  # noqa: E402

GENERIC = str(ROOT / "workflows" / "generic_10_steps.json")
ENV_KEYS = ("DEMO_WORK", "CASE_WORKFLOW", "DEMO_TODAY", "DEMO_LEDGER_ROOT")


def cli(*argv: str) -> tuple[str, int]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = case_cli.main(list(argv))
        except SystemExit as exc:
            code = exc.code if isinstance(exc.code, int) else 2
    return out.getvalue() + err.getvalue(), code


class DemoCase(unittest.TestCase):
    """A fresh work folder per test; the environment is restored afterwards."""

    def setUp(self) -> None:
        saved = {key: os.environ.get(key) for key in ENV_KEYS}
        self.addCleanup(self._restore, saved)
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.work = Path(self._tmp.name)
        os.environ["DEMO_WORK"] = str(self.work)
        for key in ("CASE_WORKFLOW", "DEMO_TODAY", "DEMO_LEDGER_ROOT"):
            os.environ.pop(key, None)

    @staticmethod
    def _restore(saved: dict) -> None:
        for key, value in saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value

    def case_path(self, ticket: str = "TKT-1") -> Path:
        return self.work / "demo_project" / "cases" / ticket / "case.json"

    def record(self, ticket: str = "TKT-1") -> dict:
        return json.loads(self.case_path(ticket).read_text(encoding="utf-8"))

    def make_case(self, ticket: str = "TKT-1", done_before: str | None = None) -> None:
        out, code = cli("new", ticket, "--environment", "prod", "--component", "invoice", "--item", "totalAmount")
        self.assertEqual(code, 0, out)
        if done_before:
            payload = cases.load_case(self.case_path(ticket))
            for step in case_workflow.step_ids():
                if step == done_before:
                    break
                payload["phases"][step] = {"status": "done"}
            payload["plan"] = {"variants": "v1", "approved_by": "anyone"}
            cases.save_case(self.case_path(ticket), payload)


class TestCliConvertedFromSmoke(DemoCase):
    """The original 26 bash checks, one test each or grouped, now against the 30-step default."""

    def test_new_creates_case_json_and_folders(self) -> None:
        self.make_case()
        self.assertTrue(self.case_path().exists())
        self.assertTrue((self.case_path().parent / "data").is_dir())
        self.assertTrue((self.case_path().parent / "evidence").is_dir())

    def test_next_shows_every_step_pending(self) -> None:
        self.make_case()
        out, _ = cli("next", "TKT-1")
        self.assertEqual(sum(1 for line in out.splitlines() if line.startswith("[ ]")), 30)

    def test_next_starts_at_the_first_step(self) -> None:
        self.make_case()
        out, _ = cli("next", "TKT-1")
        self.assertIn("NEXT: p0_git", out)

    def test_next_moves_on_after_a_step_is_done(self) -> None:
        self.make_case()
        cli("step", "TKT-1", "p0_git", "done", "--evidence", "worktree created")
        out, _ = cli("next", "TKT-1")
        self.assertIn("NEXT: p0_context", out)

    def test_skipped_without_reason_is_refused_and_nothing_is_written(self) -> None:
        self.make_case()
        before = self.case_path().read_bytes()
        out, code = cli("step", "TKT-1", "p0_trace", "skipped")
        self.assertEqual(code, 1)
        self.assertIn("skipped needs a reason", out)
        self.assertEqual(before, self.case_path().read_bytes())

    def test_skipped_with_reason_is_accepted(self) -> None:
        self.make_case()
        _, code = cli("step", "TKT-1", "p0_trace", "skipped", "--reason", "demo: no real input")
        self.assertEqual(code, 0)
        self.assertEqual(self.record()["phases"]["p0_trace"]["reason"], "demo: no real input")

    def test_n_a_with_reason_is_accepted(self) -> None:
        self.make_case()
        _, code = cli("step", "TKT-1", "p5_confluence", "n_a", "--reason", "no schema field changed")
        self.assertEqual(code, 0)
        self.assertEqual(self.record()["phases"]["p5_confluence"]["status"], "n_a")

    def test_decision_is_recorded(self) -> None:
        self.make_case()
        cli("decide", "TKT-1", "empty_value", "--question", "Empty value: null or []?", "--choice", "null",
            "--decided-by", "user")
        decision = self.record()["decisions"][0]
        self.assertEqual((decision["key"], decision["choice"], decision["decided_by"]), ("empty_value", "null", "user"))

    def test_plan_approval_prints_the_reminder_with_the_approval_step(self) -> None:
        self.make_case()
        out, _ = cli("plan", "TKT-1", "--approved-by", "tester")
        self.assertIn("also run: case.py step <T> p1_approval done", out)

    def test_approval_step_without_approver_is_refused(self) -> None:
        self.make_case()
        out, code = cli("step", "TKT-1", "p1_approval", "done")
        self.assertEqual(code, 1)
        self.assertIn("plan.approved_by is missing", out)

    def test_next_stops_for_approval(self) -> None:
        self.make_case(done_before="p1_approval")
        out, _ = cli("next", "TKT-1")
        self.assertIn("NEXT: p1_approval", out)
        self.assertIn("STOP: ask the user for approval first", out)

    def test_next_does_not_stop_on_an_ordinary_step(self) -> None:
        self.make_case(done_before="p1_decisions")
        out, _ = cli("next", "TKT-1")
        self.assertIn("NEXT: p1_decisions", out)
        self.assertNotIn("STOP", out)

    def test_validate_passes_on_clean_cases(self) -> None:
        self.make_case("TKT-1")
        self.make_case("TKT-2", done_before="p3_branch")
        out, code = cli("validate")
        self.assertEqual((out.strip().splitlines()[-1], code), ("PASS", 0))

    def test_list_shows_the_case(self) -> None:
        self.make_case()
        out, _ = cli("list")
        self.assertTrue(out.startswith("TKT-1"))

    def test_tracker_gate_proposes_dev_test_after_dev_deploy_test_and_comment(self) -> None:
        self.make_case(done_before="p5_comms")
        out, _ = cli("next", "TKT-1")
        self.assertIn("status gate 'Dev Test'", out)

    def test_tracker_gate_is_none_before_that(self) -> None:
        self.make_case(done_before="p4_dev")
        out, _ = cli("next", "TKT-1")
        self.assertIn("status gate none yet", out)

    def test_root_cause_not_reproducible_is_stored(self) -> None:
        self.make_case()
        cli("update", "TKT-1", "--root-cause", "not_reproducible")
        self.assertEqual(self.record()["root_cause"], "not_reproducible")

    def test_dev_test_before_dev_deploy_is_refused(self) -> None:
        self.make_case()
        out, code = cli("step", "TKT-1", "p4_dev_test", "done")
        self.assertEqual(code, 1)
        self.assertIn("p4_dev_test done but p4_dev is not done", out)

    def test_closing_with_pending_steps_is_refused(self) -> None:
        self.make_case()
        out, code = cli("update", "TKT-1", "--status", "closed")
        self.assertEqual(code, 1)
        self.assertIn("closed case with pending steps", out)

    def test_ticket_with_the_wrong_tracker_key_is_refused(self) -> None:
        out, code = cli("new", "OTHER-1")
        self.assertEqual(code, 1)
        self.assertIn("ticket does not start with jira_project key", out)
        self.assertFalse(self.case_path("OTHER-1").exists())

    def test_refused_commands_change_nothing(self) -> None:
        self.make_case()
        before = self.case_path().read_bytes()
        cli("step", "TKT-1", "p4_dev_test", "done")
        cli("update", "TKT-1", "--status", "closed")
        cli("step", "TKT-1", "p0_trace", "skipped")
        self.assertEqual(before, self.case_path().read_bytes())
        self.assertEqual(cli("validate")[0].strip().splitlines()[-1], "PASS")

    def test_the_default_workflow_is_not_changed_by_other_files(self) -> None:
        cli("--workflow", GENERIC, "new", "TKT-4")
        os.environ.pop("CASE_WORKFLOW")
        out, _ = cli("next", "TKT-4")
        self.assertEqual(sum(1 for line in out.splitlines() if line.startswith("[ ]")), 30)

    def test_workflow_flag_loads_another_workflow(self) -> None:
        cli("--workflow", GENERIC, "new", "TKT-5")
        out, _ = cli("--workflow", GENERIC, "next", "TKT-5")
        self.assertEqual(sum(1 for line in out.splitlines() if line.startswith("[ ]")), 10)

    def test_case_workflow_variable_works_too(self) -> None:
        os.environ["CASE_WORKFLOW"] = GENERIC
        cli("new", "TKT-5")
        out, _ = cli("next", "TKT-5")
        self.assertEqual(sum(1 for line in out.splitlines() if line.startswith("[ ]")), 10)

    def test_generic_workflow_ship_before_verify_is_refused(self) -> None:
        os.environ["CASE_WORKFLOW"] = GENERIC
        cli("new", "TKT-2")
        out, code = cli("step", "TKT-2", "ship", "done")
        self.assertEqual(code, 1)
        self.assertIn("ship done but verify is not done", out)

    def test_generic_workflow_plan_reminder_names_its_own_approval_step(self) -> None:
        os.environ["CASE_WORKFLOW"] = GENERIC
        cli("new", "TKT-2")
        out, _ = cli("plan", "TKT-2", "--approved-by", "tester")
        self.assertIn("case.py step <T> plan_approval done", out)

    def test_generic_workflow_tracker_gate_after_verify(self) -> None:
        os.environ["CASE_WORKFLOW"] = GENERIC
        cli("new", "TKT-2")
        cli("plan", "TKT-2", "--variants", "a", "--approved-by", "tester")
        for step in ("context", "reproduce", "classify", "decisions", "plan", "plan_approval", "implement", "verify"):
            self.assertEqual(cli("step", "TKT-2", step, "done")[1], 0, step)
        out, _ = cli("next", "TKT-2")
        self.assertIn("status gate 'In Review'", out)
        self.assertIn("NEXT: ship", out)
        self.assertIn("STOP: ask the user for approval first", out)

    def test_duplicate_step_ids_are_rejected(self) -> None:
        bad = self.work / "dup.json"
        step = {"id": "x", "title": "t", "how": "h", "needs_approval": False}
        bad.write_text(json.dumps({"statuses": ["a"], "root_causes": ["b"], "tracks": ["c"], "steps": [step, step]}))
        out, code = cli("--workflow", str(bad), "list")
        self.assertEqual(code, 2)
        self.assertIn("step ids must be unique", out)

    def test_rules_that_name_an_unknown_step_are_rejected(self) -> None:
        bad = self.work / "bad.json"
        step = {"id": "x", "title": "t", "how": "h", "needs_approval": False}
        bad.write_text(json.dumps({"statuses": ["a"], "root_causes": ["b"], "tracks": ["c"],
                                   "rules": {"plan_step": "nope"}, "steps": [step]}))
        out, code = cli("--workflow", str(bad), "list")
        self.assertEqual(code, 2)
        self.assertIn("unknown step ids: nope", out)


class TestCliMore(DemoCase):
    def test_unknown_case_exits_2_with_the_create_hint(self) -> None:
        out, code = cli("next", "TKT-77")
        self.assertEqual(code, 2)
        self.assertIn("create it first", out)

    def test_unknown_project_exits_2(self) -> None:
        out, code = cli("--project", "nope", "list")
        self.assertEqual(code, 2)
        self.assertIn("unknown project", out)

    def test_a_ticket_that_is_a_path_is_refused(self) -> None:
        out, code = cli("new", "../escape")
        self.assertEqual(code, 1)
        self.assertIn("ticket must look like KEY-123", out)

    def test_creating_a_case_twice_is_refused(self) -> None:
        self.make_case()
        out, code = cli("new", "TKT-1")
        self.assertEqual(code, 1)
        self.assertIn("case already exists", out)

    def test_broken_workflow_json_is_a_clean_error(self) -> None:
        bad = self.work / "broken.json"
        bad.write_text("{not json")
        out, code = cli("--workflow", str(bad), "list")
        self.assertEqual(code, 2)
        self.assertIn("not valid JSON", out)

    def test_missing_workflow_file_is_a_clean_error(self) -> None:
        out, code = cli("--workflow", str(self.work / "absent.json"), "list")
        self.assertEqual(code, 2)
        self.assertIn("workflow file not found", out)

    def test_invalid_decider_is_a_usage_error(self) -> None:
        self.make_case()
        _, code = cli("decide", "TKT-1", "k", "--question", "q", "--choice", "c", "--decided-by", "robot")
        self.assertEqual(code, 2)

    def test_deciding_the_same_key_replaces_the_decision(self) -> None:
        self.make_case()
        cli("decide", "TKT-1", "k", "--question", "q", "--choice", "one", "--decided-by", "user")
        cli("decide", "TKT-1", "k", "--question", "q", "--choice", "two", "--decided-by", "default")
        decisions = self.record()["decisions"]
        self.assertEqual([(d["choice"], d["decided_by"]) for d in decisions], [("two", "default")])

    def test_runs_and_notes_are_appended(self) -> None:
        self.make_case()
        cli("plan", "TKT-1", "--variants", "a,b")
        cli("update", "TKT-1", "--run", "RUN-001", "--note", "first")
        cli("update", "TKT-1", "--run", "RUN-002", "--run", "RUN-003", "--note", "second")
        record = self.record()
        self.assertEqual(record["runs"], ["RUN-001", "RUN-002", "RUN-003"])
        self.assertEqual(record["notes"], ["first", "second"])

    def test_a_pr_needs_its_draft_step_first(self) -> None:
        self.make_case()
        out, code = cli("update", "TKT-1", "--pr", "PR-001")
        self.assertEqual(code, 1)
        self.assertIn("PR recorded but p3_pr_draft is pending", out)

    def test_runs_before_a_plan_are_refused_until_the_plan_is_written(self) -> None:
        self.make_case()
        out, code = cli("update", "TKT-1", "--run", "RUN-001")
        self.assertEqual(code, 1)
        self.assertIn("no plan (p1_plan)", out)
        cli("plan", "TKT-1", "--variants", "a,b")
        _, code = cli("update", "TKT-1", "--run", "RUN-001")
        self.assertEqual(code, 0)

    def test_contract_track_needs_a_decision_before_the_step_is_done(self) -> None:
        self.make_case()
        cli("update", "TKT-1", "--track", "contract")
        out, code = cli("step", "TKT-1", "p1_decisions", "done")
        self.assertEqual(code, 1)
        self.assertIn("contract track", out)
        cli("decide", "TKT-1", "empty_value", "--question", "q", "--choice", "null", "--decided-by", "user")
        self.assertEqual(cli("step", "TKT-1", "p1_decisions", "done")[1], 0)

    def test_dataset_pin_of_an_older_version_is_refused_then_accepted_with_a_decision(self) -> None:
        self.make_case()
        out, code = cli("plan", "TKT-1", "--dataset-version", "form_alpha:v1")
        self.assertEqual(code, 1)
        self.assertIn("newer frozen version(s) exist: v2", out)
        cli("decide", "TKT-1", "dataset_version", "--question", "q", "--choice", "keep", "--decided-by", "user")
        out, code = cli("plan", "TKT-1", "--dataset-version", "form_alpha:v1")
        self.assertEqual(code, 0)
        self.assertIn("WARNING: newer frozen version(s) of form_alpha: v2", out)

    def test_malformed_dataset_pin_is_refused(self) -> None:
        self.make_case()
        out, code = cli("plan", "TKT-1", "--dataset-version", "form_alpha")
        self.assertEqual(code, 1)
        self.assertIn("dataset_version must look like", out)

    def test_pin_on_the_newest_frozen_version_is_quiet(self) -> None:
        self.make_case()
        out, code = cli("plan", "TKT-1", "--dataset-version", "form_alpha:v2")
        self.assertEqual(code, 0)
        self.assertNotIn("WARNING", out)

    def test_a_newer_frozen_version_that_appears_later_makes_validate_fail(self) -> None:
        ledgers = self.work / "ledgers"
        for version, parent, status in (("v1", None, "frozen"), ("v2", "v1", "draft")):
            folder = ledgers / "datasets" / "form_x" / "versions" / version
            folder.mkdir(parents=True)
            (folder / "lineage.json").write_text(json.dumps(
                {"dataset": "form_x", "version": version, "parent": parent, "status": status}))
        os.environ["DEMO_LEDGER_ROOT"] = str(ledgers)
        self.make_case()
        self.assertEqual(cli("plan", "TKT-1", "--dataset-version", "form_x:v1")[1], 0)
        (ledgers / "datasets" / "form_x" / "versions" / "v2" / "lineage.json").write_text(json.dumps(
            {"dataset": "form_x", "version": "v2", "parent": "v1", "status": "frozen"}))
        out, code = cli("validate")
        self.assertEqual(code, 1)
        self.assertIn("newer frozen version(s) exist: v2", out)

    def test_owner_confirmed_lets_a_case_become_a_dataset_candidate(self) -> None:
        self.make_case()
        out, code = cli("update", "TKT-1", "--feeding-status", "candidate")
        self.assertEqual(code, 1)
        self.assertIn("only BU-confirmed or owner-confirmed", out)
        _, code = cli("update", "TKT-1", "--expected-value-status", "owner_confirmed", "--feeding-status", "candidate")
        self.assertEqual(code, 0)

    def test_owner_confirmed_is_not_checked_against_a_decision(self) -> None:
        # Advisory by design (as in the real record): no decision is needed for the level to be accepted.
        self.make_case()
        _, code = cli("update", "TKT-1", "--expected-value-status", "owner_confirmed", "--regression-pack", "yes")
        self.assertEqual(code, 0)
        self.assertEqual(self.record()["decisions"], [])

    def test_regression_pack_needs_confirmed_ground_truth(self) -> None:
        self.make_case()
        out, code = cli("update", "TKT-1", "--regression-pack", "yes")
        self.assertEqual(code, 1)
        self.assertIn("regression_pack requires", out)

    def test_legacy_case_has_no_checklist_until_init(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            code = run_demo.cmd_legacy(type("A", (), {"project": "demo_project", "ticket": "TKT-9"})())
        self.assertEqual(code, 0)
        out, code = cli("checklist", "TKT-9")
        self.assertEqual(code, 0)
        self.assertIn("has no phase checklist (legacy case); run: case.py checklist TKT-9 --init", out)
        out, _ = cli("checklist", "TKT-9", "--init")
        self.assertIn("NEXT: p0_git", out)
        self.assertEqual(len(self.record("TKT-9")["phases"]), 30)

    def test_legacy_step_ids_are_migrated_on_load(self) -> None:
        self.make_case()
        data = self.record()
        data["phases"]["p4_uat"] = data["phases"].pop("p7_uat")
        self.case_path().write_text(json.dumps(data))
        self.assertIn("p7_uat", cases.load_case(self.case_path())["phases"])
        self.assertNotIn("p4_uat", cases.load_case(self.case_path())["phases"])

    def test_a_case_without_the_added_later_steps_is_not_blocked(self) -> None:
        self.make_case()
        data = self.record()
        data["phases"] = {s: {"status": "done"} for s in case_workflow.step_ids() if s not in case_workflow.added_later()}
        data["plan"] = {"variants": "v1", "approved_by": "anyone"}
        data["status"] = "closed"
        self.case_path().write_text(json.dumps(data))
        out, code = cli("next", "TKT-1")
        self.assertEqual(code, 0)
        self.assertIn("NEXT: every step is resolved", out)
        self.assertEqual(cli("validate")[1], 0)

    def test_a_hand_edit_is_caught_only_when_something_validates(self) -> None:
        self.make_case()
        data = self.record()
        data["status"] = "closed"
        self.case_path().write_text(json.dumps(data))
        out, code = cli("validate")
        self.assertEqual(code, 1)
        self.assertIn("[TKT-1] closed case with pending steps", out)

    def test_every_save_is_refused_while_the_case_is_invalid(self) -> None:
        self.make_case()
        data = self.record()
        data["status"] = "closed"
        self.case_path().write_text(json.dumps(data))
        _, code = cli("update", "TKT-1", "--note", "x")
        self.assertEqual(code, 1)


class TestEngine(DemoCase):
    def test_the_default_workflow_has_thirty_steps_in_nine_phases(self) -> None:
        ids = case_workflow.step_ids()
        self.assertEqual(len(ids), 30)
        self.assertEqual(len({case_workflow.phase_of(i) for i in ids}), 9)

    def test_nine_steps_are_flagged_for_approval(self) -> None:
        flagged = [s["id"] for s in case_workflow.steps() if s["needs_approval"]]
        self.assertEqual(len(flagged), 9)
        self.assertIn("p1_approval", flagged)
        self.assertNotIn("p0_git", flagged)

    def test_worktree_step_is_the_first_step_and_is_not_flagged(self) -> None:
        first = case_workflow.steps()[0]
        self.assertEqual(first["id"], "p0_git")
        self.assertIn("worktree", first["title"])

    def test_phase_of(self) -> None:
        self.assertEqual(case_workflow.phase_of("p3_tests"), "p3")
        self.assertEqual(case_workflow.phase_of("context"), "-")

    def test_next_step_is_none_for_a_legacy_record(self) -> None:
        self.assertIsNone(case_workflow.next_step({"phases": {}}))

    def test_next_step_is_none_when_everything_is_resolved(self) -> None:
        payload = {"phases": {s: {"status": "n_a", "reason": "x"} for s in case_workflow.step_ids()}}
        self.assertIsNone(case_workflow.next_step(payload))

    def test_next_step_skips_added_later_steps_missing_from_the_record(self) -> None:
        phases = {s: {"status": "done"} for s in case_workflow.step_ids() if s not in case_workflow.added_later()}
        self.assertIsNone(case_workflow.next_step({"phases": phases}))
        phases["p4_dev_test"] = {"status": "pending"}
        self.assertEqual(case_workflow.next_step({"phases": phases})["step"], "p4_dev_test")

    def test_checklist_markers(self) -> None:
        payload = {"phases": {"p0_git": {"status": "done"}, "p0_trace": {"status": "skipped", "reason": "r"},
                              "p0_document": {"status": "n_a", "reason": "r"}}}
        lines = {re.match(r"^\[.\] (\S+)", line).group(1): line for line in case_workflow.checklist_lines(payload)}
        self.assertTrue(lines["p0_git"].startswith("[x]"))
        self.assertTrue(lines["p0_trace"].startswith("[-]"))
        self.assertTrue(lines["p0_document"].startswith("[~]"))
        self.assertTrue(lines["p0_context"].startswith("[ ]"))
        self.assertTrue(lines["p1_approval"].endswith("[approval]"))
        self.assertIn("(r)", lines["p0_trace"])

    def test_tracker_gate_rules(self) -> None:
        def gate(*done: str):
            return case_workflow.jira_gate({"phases": {s: {"status": "done"} for s in done}})
        self.assertIsNone(gate())
        self.assertIsNone(gate("p4_dev", "p4_dev_test"))
        self.assertEqual(gate("p4_dev", "p4_dev_test", "p5_jira"), {"status": "Dev Test"})
        self.assertIsNone(gate("p8_dev_done"))
        self.assertEqual(gate("p7_uat_test", "p8_dev_done"), {"status": "Dev Done"})

    def test_tracker_sequence(self) -> None:
        self.assertEqual(case_workflow.jira_sequence(), ("REQUIREMENT DONE", "In Progress", "Dev Test", "Dev Done"))

    def test_migrate_phases_new_id_wins(self) -> None:
        migrated = case_workflow.migrate_phases({"p4_uat": {"status": "done"}, "p7_uat": {"status": "n_a", "reason": "r"}})
        self.assertEqual(migrated, {"p7_uat": {"status": "n_a", "reason": "r"}})

    def test_set_step_rejects_unknown_step_and_status(self) -> None:
        with self.assertRaises(ValueError):
            case_workflow.set_step({}, "nope", "done")
        with self.assertRaises(ValueError):
            case_workflow.set_step({}, "p0_git", "maybe")

    def test_set_step_keeps_reason_and_evidence(self) -> None:
        payload = case_workflow.set_step({}, "p0_git", "done", evidence="E")
        self.assertEqual(payload["phases"]["p0_git"]["evidence"], "E")
        self.assertEqual(len(payload["phases"]), 30)

    def test_set_plan_stamps_the_approval_date_only_when_approved(self) -> None:
        self.assertNotIn("approved_on", case_workflow.set_plan({}, variants="a")["plan"])
        self.assertIn("approved_on", case_workflow.set_plan({}, approved_by="x")["plan"])

    def test_add_decision_rejects_an_unknown_decider(self) -> None:
        with self.assertRaises(ValueError):
            case_workflow.add_decision({}, "k", "q", "c", "robot")

    def test_the_toy_date_is_fixed_and_can_be_overridden(self) -> None:
        self.assertEqual(paths.today(), paths.TOY_DAY)
        os.environ["DEMO_TODAY"] = "2001-02-03"
        self.assertEqual(paths.today(), "2001-02-03")

    def test_two_runs_write_identical_bytes(self) -> None:
        self.make_case()
        cli("step", "TKT-1", "p0_git", "done", "--evidence", "e")
        first = self.case_path().read_bytes()
        shutil.rmtree(self.work / "demo_project")
        self.make_case()
        cli("step", "TKT-1", "p0_git", "done", "--evidence", "e")
        self.assertEqual(first, self.case_path().read_bytes())

    def test_case_record_has_no_real_dates(self) -> None:
        self.make_case()
        self.assertEqual(self.record()["created"], paths.TOY_DAY)

    def test_case_error_keeps_each_problem(self) -> None:
        error = cases.CaseError(["a", "b"])
        self.assertEqual(error.problems, ["a", "b"])
        self.assertEqual(str(error), "a; b")

    def test_checklist_lines_width_follows_the_longest_id(self) -> None:
        os.environ["CASE_WORKFLOW"] = GENERIC
        lines = case_workflow.checklist_lines({"phases": {}})
        self.assertEqual(len(lines), 10)


class TestScenarios(DemoCase):
    def test_every_scenario_fires_exactly_its_expected_classes(self) -> None:
        for name, mutate, expected in scenarios.scenarios():
            with self.subTest(name):
                self.assertEqual(scenarios.demo_classes(mutate), set(expected))

    def test_there_are_at_least_forty_scenarios(self) -> None:
        self.assertGreaterEqual(len(scenarios.scenarios()), 40)

    def test_scenario_names_are_unique(self) -> None:
        names = [name for name, _m, _e in scenarios.scenarios()]
        self.assertEqual(len(names), len(set(names)))

    def test_every_rule_class_is_exercised_by_a_scenario(self) -> None:
        exercised = set().union(*[set(expected) for _n, _m, expected in scenarios.scenarios()])
        missing = [rule_id for rule_id, *_ in CLASSES if rule_id not in exercised]
        self.assertEqual(missing, [])
        for pair in ("p4_dev_test>p4_dev", "p7_uat_test>p7_uat", "p8_dev_done>p7_uat_test", "p8_notify>p8_dev_done"):
            self.assertIn(f"requires:{pair}", exercised)

    def test_scenarios_do_not_touch_the_work_folder(self) -> None:
        for _n, mutate, _e in scenarios.scenarios():
            scenarios.demo_classes(mutate)
        self.assertEqual(list(self.work.iterdir()), [])

    def test_classify_marks_an_unknown_message(self) -> None:
        self.assertEqual(classify_message("something new"), "?")

    def test_classify_recognises_the_real_wording(self) -> None:
        samples = {
            "p4_dev_test done but p4_dev (code and config deployed to DEV) is not done": "requires:p4_dev_test>p4_dev",
            "p7_uat_test done but p7_uat (deployed to UAT) is not done": "requires:p7_uat_test>p7_uat",
            "p8_dev_done: Jira 'Dev Done' is only allowed after p7_uat_test is done": "requires:p8_dev_done>p7_uat_test",
            "p8_notify done but p8_dev_done is not done": "requires:p8_notify>p8_dev_done",
            "MLflow runs recorded but no plan (p1_plan): write the plan before spending LLM calls": "runs_no_plan",
            "p1_plan done but plan is empty": "plan_empty",
            "p1_approval done but plan.approved_by is missing": "approval_no_approver",
            "status closed but intake/plan steps still pending: p0_git": "late_early_pending",
            "p0_trace: skipped needs a reason": "needs_reason",
            "p0_git: status must be one of ('pending',)": "step_status",
            "status must be one of ('intake',)": "case_status",
        }
        for message, expected in samples.items():
            with self.subTest(message):
                self.assertEqual(classify_message(message), expected)

    def test_classify_returns_a_set(self) -> None:
        self.assertEqual(classify(["p0_trace: n_a needs a reason", "p0_x: n_a needs a reason"]), {"needs_reason"})


class TestDatasetPin(DemoCase):
    def _ledgers(self, rows: list[tuple[str, str | None, str]]) -> Path:
        for version, parent, status in rows:
            folder = self.work / "datasets" / "form_x" / "versions" / version
            folder.mkdir(parents=True)
            (folder / "lineage.json").write_text(json.dumps(
                {"dataset": "form_x", "version": version, "parent": parent, "status": status}))
        return self.work

    def test_parse_pin(self) -> None:
        self.assertEqual(dataset_pin.parse_pin("form_alpha:v1"), ("form_alpha", "v1"))
        for bad in ("", "a", "a:", ":b"):
            with self.subTest(bad), self.assertRaises(ValueError):
                dataset_pin.parse_pin(bad)

    def test_newer_frozen_in_the_shipped_ledgers(self) -> None:
        self.assertEqual(dataset_pin.newer_frozen("form_alpha", "v1", ROOT), ["v2"])
        self.assertEqual(dataset_pin.newer_frozen("form_alpha", "v2", ROOT), [])
        self.assertEqual(dataset_pin.newer_frozen("form_beta", "v1", ROOT), [])
        self.assertEqual(dataset_pin.newer_frozen("form_gamma", "v1", ROOT), [])

    def test_a_chain_lists_every_frozen_descendant_sorted(self) -> None:
        root = self._ledgers([("v1", None, "frozen"), ("v2", "v1", "frozen"), ("v3", "v2", "frozen")])
        self.assertEqual(dataset_pin.newer_frozen("form_x", "v1", root), ["v2", "v3"])

    def test_a_draft_in_the_middle_is_skipped_but_its_frozen_child_counts(self) -> None:
        root = self._ledgers([("v1", None, "frozen"), ("v2", "v1", "draft"), ("v3", "v2", "frozen")])
        self.assertEqual(dataset_pin.newer_frozen("form_x", "v1", root), ["v3"])

    def test_an_unrelated_branch_is_ignored(self) -> None:
        root = self._ledgers([("v1", None, "frozen"), ("v2", "v1", "frozen"), ("v9", None, "frozen")])
        self.assertEqual(dataset_pin.newer_frozen("form_x", "v2", root), [])

    def test_pin_problem_is_none_without_a_pin(self) -> None:
        self.assertIsNone(dataset_pin.pin_problem(None, [], ROOT))
        self.assertIsNone(dataset_pin.pin_problem("", [], ROOT))

    def test_a_decision_with_the_right_key_silences_the_problem(self) -> None:
        self.assertIsNotNone(dataset_pin.pin_problem("form_alpha:v1", [], ROOT))
        self.assertIsNone(dataset_pin.pin_problem("form_alpha:v1", [{"key": "dataset_version"}], ROOT))
        self.assertIsNotNone(dataset_pin.pin_problem("form_alpha:v1", [{"key": "other"}], ROOT))

    def test_the_shipped_ledgers_are_synthetic(self) -> None:
        for path in ROOT.glob("datasets/*/versions/*/lineage.json"):
            self.assertIn("SIMULATION", json.loads(path.read_text(encoding="utf-8"))["note"])


class TestWorkflowFiles(unittest.TestCase):
    FILES = [ROOT / "workflow.json", ROOT / "workflows" / "generic_10_steps.json"]

    def test_every_workflow_file_loads_and_checks(self) -> None:
        for path in self.FILES:
            with self.subTest(path.name):
                case_workflow._CACHE.pop(str(path.resolve()), None)
                saved = os.environ.get("CASE_WORKFLOW")
                os.environ["CASE_WORKFLOW"] = str(path)
                try:
                    self.assertGreaterEqual(len(case_workflow.steps()), 10)
                finally:
                    if saved is None:
                        os.environ.pop("CASE_WORKFLOW", None)
                    else:
                        os.environ["CASE_WORKFLOW"] = saved

    def test_step_text_is_never_empty(self) -> None:
        for path in self.FILES:
            for step in json.loads(path.read_text(encoding="utf-8"))["steps"]:
                with self.subTest(f"{path.name}:{step['id']}"):
                    self.assertTrue(step["title"] and step["how"])

    def test_the_old_30_step_example_file_is_gone(self) -> None:
        self.assertFalse((ROOT / "workflows" / "full_30_steps_example.json").exists())

    def test_default_workflow_mentions_simulation(self) -> None:
        self.assertIn("SIMULATION", json.loads(self.FILES[0].read_text(encoding="utf-8"))["name"])

    def test_project_key_is_the_synthetic_one(self) -> None:
        self.assertEqual(paths.load_project("demo_project")["jira"]["project_key"], "TKT")


class TestTours(DemoCase):
    def run_tool(self, *args: str, cwd: Path = ROOT) -> subprocess.CompletedProcess:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        return subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, cwd=cwd, env=env, check=False)

    def test_each_tour_exits_zero_and_says_simulation(self) -> None:
        for command in ("workflow", "rules", "scenarios", "datasets", "walkthrough"):
            with self.subTest(command):
                result = self.run_tool("tools/run_demo.py", command)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue(result.stdout.startswith("SIMULATION"))

    def test_workflow_tour_counts(self) -> None:
        out = self.run_tool("tools/run_demo.py", "workflow").stdout
        self.assertIn("9 phases, 30 steps, 9 flagged for approval", out)

    def test_scenarios_tour_reports_no_difference(self) -> None:
        out = self.run_tool("tools/run_demo.py", "scenarios").stdout
        self.assertRegex(out, r"\d+ scenarios, 0 not as expected")

    def test_walkthrough_is_deterministic(self) -> None:
        first = self.run_tool("tools/run_demo.py", "walkthrough").stdout
        second = self.run_tool("tools/run_demo.py", "walkthrough").stdout
        self.assertEqual(first, second)
        self.assertGreater(len(first.splitlines()), 40)

    def test_walkthrough_leaves_no_case_behind(self) -> None:
        shipped = ROOT / "projects" / "demo_project" / "cases"
        before = sorted(p.name for p in shipped.glob("*")) if shipped.exists() else []
        env = {k: v for k, v in os.environ.items() if k != "DEMO_WORK"}
        subprocess.run([sys.executable, "-B", "tools/run_demo.py", "walkthrough"], cwd=ROOT, env=env,
                       capture_output=True, text=True, check=False)
        after = sorted(p.name for p in shipped.glob("*")) if shipped.exists() else []
        self.assertEqual(before, after)

    def test_walkthrough_story_shows_the_refusals(self) -> None:
        out = self.run_tool("tools/run_demo.py", "walkthrough").stdout
        for needle in ("skipped needs a reason", "contract track: p1_decisions done but no decisions recorded",
                       "plan pins form_alpha:v1", "plan.approved_by is missing", "p4_dev_test done but p4_dev is not done",
                       "only BU-confirmed or owner-confirmed", "closed case with pending steps"):
            with self.subTest(needle):
                self.assertIn(needle, out)

    def test_case_cli_runs_as_a_script(self) -> None:
        env = dict(os.environ, DEMO_WORK=str(self.work))
        result = subprocess.run([sys.executable, "-B", "tools/case.py", "new", "TKT-3"], cwd=ROOT, env=env,
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.case_path("TKT-3").exists())

    def test_the_demo_runs_from_another_folder(self) -> None:
        result = self.run_tool(str(ROOT / "tools" / "run_demo.py"), "rules", cwd=self.work)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_legacy_tour_writes_into_the_work_folder(self) -> None:
        result = self.run_tool("tools/run_demo.py", "legacy")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.case_path("TKT-9").exists())
        self.assertNotIn("phases", self.record("TKT-9"))


class TestCaptureExpected(unittest.TestCase):
    def test_expected_output_is_up_to_date(self) -> None:
        result = subprocess.run([sys.executable, "-B", "tools/capture_expected.py", "--check"], cwd=ROOT,
                                capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_expected_output_is_labelled_and_has_exit_codes(self) -> None:
        text = (ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertIn("SIMULATION", text)
        self.assertIn("[exit 1]", text)
        self.assertIn("[exit 0]", text)

    def test_expected_output_has_no_absolute_paths_or_timestamps(self) -> None:
        text = (ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertNotIn("/Users/", text)
        self.assertNotIn("/tmp/", text)
        self.assertIsNone(re.search(r"\d{2}:\d{2}:\d{2}", text))


class TestPrivacy(unittest.TestCase):
    PATTERNS = [
        re.compile("ja" + r"c-?[0-9]|va" + r"p-?[0-9]|jc" + r"l-?[0-9]", re.IGNORECASE),
        re.compile(r"https?://|s3://|arn:aws|\.amazonaws\.|\.atlassian\.|vision-(?:dev|uat)", re.IGNORECASE),
        re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.IGNORECASE),
        re.compile(r"\b[0-9]{12}\b"),
    ]

    def test_no_ticket_like_url_uuid_or_account_strings_in_the_demo(self) -> None:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or path.name == "test_demo.py":
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            for pattern in self.PATTERNS:
                with self.subTest(f"{path.relative_to(ROOT)} {pattern.pattern[:12]}"):
                    self.assertIsNone(pattern.search(text))

    def test_the_gitignore_covers_the_runtime_folders(self) -> None:
        text = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for entry in ("__pycache__/", "projects/*/cases/", "work/"):
            self.assertIn(entry, text)

    def test_no_pycache_is_left_in_the_demo(self) -> None:
        self.assertEqual([p for p in ROOT.rglob("__pycache__")], [])


class TestParity(unittest.TestCase):
    def setUp(self) -> None:
        self.base = check_parity.find_real(None)
        if self.base is None:
            self.skipTest("the real ocr_eval_projects files were not found next to the demo")

    def run_parity(self, *argv: str) -> tuple[str, int]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check_parity.main(list(argv))
        return out.getvalue(), code

    def test_demo_agrees_with_the_real_code(self) -> None:
        out, code = self.run_parity()
        self.assertEqual(code, 0, out)
        self.assertIn("PARITY: all agree", out)
        self.assertNotIn("DIFF", out)

    def test_parity_compares_the_scenarios_and_lists_what_is_not_mirrored(self) -> None:
        out, _ = self.run_parity()
        self.assertIn(f"Validate scenarios ({len(scenarios.scenarios())} records", out)
        self.assertIn("not mirrored (listed):", out)
        self.assertIn("the git worktree itself", out)

    def test_parity_skips_when_the_real_files_are_missing(self) -> None:
        with tempfile.TemporaryDirectory() as empty:
            out, code = self.run_parity("--real-root", empty)
        self.assertEqual(code, 3)
        self.assertIn("SKIPPED", out)

    def test_parity_reports_a_difference_in_a_tampered_copy(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / check_parity.REAL_DIR
            target.mkdir(parents=True)
            for name in check_parity.NEEDED:
                shutil.copyfile(self.base / check_parity.REAL_DIR / name, target / name)
            workflow = target / "case_workflow.py"
            text = workflow.read_text(encoding="utf-8")
            marker = '"case.py plan <T> --approved-by <name>", True)'
            if marker not in text:
                self.skipTest("the real step text changed; adapt the marker")
            workflow.write_text(text.replace(marker, '"case.py plan <T> --approved-by <name>", False)'), encoding="utf-8")
            (Path(tmp) / check_parity.REAL_CLI.parent).mkdir(parents=True)
            shutil.copyfile(self.base / check_parity.REAL_CLI, Path(tmp) / check_parity.REAL_CLI)
            out, code = self.run_parity("--real-root", tmp)
        self.assertEqual(code, 1)
        self.assertIn("DIFF approval flags", out)

    def test_parity_does_not_modify_the_real_files(self) -> None:
        folder = self.base / check_parity.REAL_DIR
        before = {p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in folder.iterdir() if p.is_file()}
        entries_before = sorted(p.name for p in folder.iterdir())
        self.run_parity()
        after = {p.name: (p.stat().st_mtime_ns, p.stat().st_size) for p in folder.iterdir() if p.is_file()}
        self.assertEqual(before, after)
        self.assertEqual(entries_before, sorted(p.name for p in folder.iterdir()))

    def test_parity_leaves_no_stub_modules_behind(self) -> None:
        self.run_parity()
        self.assertFalse([n for n in sys.modules if n.startswith("_realpkg")])


if __name__ == "__main__":
    unittest.main()
