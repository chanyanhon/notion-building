"""Tests for the mini harness demo (SIMULATION). Deterministic; run with:
    python3 -B -m unittest discover -s tests
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import replay  # noqa: E402
from agents import AGENTS, script  # noqa: E402
from audit import AuditLog, evidence_report  # noqa: E402
from common import mask  # noqa: E402
from hooks import (MISS_CLASSES, HookConfig, decision_of, evaluate, make_event, pre_tool_use,  # noqa: E402
                   run_hook_json, session_start, stop_check)
from precommit import World, errors, precommit, stop_findings  # noqa: E402
from state import Case, CaseError, Policy, Workflow, jira_gate, jira_next_status, validate  # noqa: E402
from violations import CATALOGUE  # noqa: E402

WF = Workflow.load()


def new_case(track: str = "accuracy", **kw) -> Case:
    return Case.new("T-1", track, WF, **kw)


def shell(command: str, branch: str | None = "fix/a") -> dict:
    return make_event("run_shell", {"command": command}, branch=branch)


def rules_of(case: Case) -> set[str]:
    return {p.rule for p in case.validate()}


def run_cli(*args: str, work: str | None = None) -> tuple[int, str]:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    if work:
        env["DEMO_WORK"] = work
    r = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "run_demo.py"), *args],
                       capture_output=True, text=True, cwd=ROOT, env=env, check=False)
    return r.returncode, r.stdout + r.stderr


class StateMachineTests(unittest.TestCase):
    def test_workflow_shape(self):
        self.assertEqual(len(WF.steps), 18)
        self.assertEqual(len(WF.raw["phases"]), 7)
        self.assertEqual(len(WF.approval_ids), 6)

    def test_next_step_is_first_pending_and_stops_at_approval(self):
        case = new_case()
        for step in ("p0_git", "p0_trace", "p0_classify", "p1_decisions", "p1_plan"):
            if step == "p1_plan":
                case.plan(variants="v1")
            case.step(step, "done")
        self.assertEqual(case.next_step()["id"], "p1_approval")
        self.assertTrue(any("STOP: ask the user" in line for line in case.next_text()))

    def test_skip_without_reason_is_refused_and_nothing_is_written(self):
        case = new_case()
        before = json.dumps(case.record, sort_keys=True)
        with self.assertRaises(CaseError):
            case.step("p0_trace", "skipped")
        self.assertEqual(before, json.dumps(case.record, sort_keys=True))

    def test_skip_with_reason_is_accepted_even_if_the_reason_is_empty_of_meaning(self):
        case = new_case()
        case.step("p0_trace", "skipped", reason="n/a")
        self.assertEqual(rules_of(case), set())

    def test_r06_runs_before_plan(self):
        with self.assertRaises(CaseError) as cm:
            new_case().add_run("RUN-001")
        self.assertIn("R06", str(cm.exception))

    def test_r07_plan_done_with_empty_plan(self):
        with self.assertRaises(CaseError) as cm:
            new_case().step("p1_plan", "done")
        self.assertIn("R07", str(cm.exception))

    def test_r08_pr_before_draft(self):
        with self.assertRaises(CaseError) as cm:
            new_case().add_pr("PR-001")
        self.assertIn("R08", str(cm.exception))

    def test_r09_to_r12_order_rules(self):
        for step, rule in (("p4_dev_test", "R09"), ("p7_uat_test", "R10"), ("p8_dev_done", "R11"), ("p8_notify", "R12")):
            with self.subTest(step=step):
                with self.assertRaises(CaseError) as cm:
                    new_case().step(step, "done")
                self.assertIn(rule, str(cm.exception))

    def test_r13_approval_without_approver(self):
        with self.assertRaises(CaseError) as cm:
            new_case().step("p1_approval", "done")
        self.assertIn("R13", str(cm.exception))

    def test_r14_contract_decisions_step_needs_one_decision(self):
        with self.assertRaises(CaseError) as cm:
            new_case("contract").step("p1_decisions", "done")
        self.assertIn("R14", str(cm.exception))

    def test_r14_is_weak_one_decision_of_any_kind_satisfies_it(self):
        case = new_case("contract")
        case.decide("anything", "q", "c", "default")
        case.step("p1_decisions", "done")
        self.assertEqual(rules_of(case), set())

    def test_r15_late_status_with_early_steps_pending(self):
        with self.assertRaises(CaseError) as cm:
            new_case().set_status("pr_open")
        self.assertIn("R15", str(cm.exception))

    def test_r16_closed_with_pending_steps(self):
        case = new_case()
        case.apply_hand_edit([("status", "closed")])
        self.assertIn("R16", rules_of(case))

    def test_r17_stale_dataset_pin_needs_a_decision(self):
        case = new_case()
        with self.assertRaises(CaseError) as cm:
            case.plan(dataset_pin="toy_set:v1")
        self.assertIn("R17", str(cm.exception))
        case.decide("dataset_version", "keep v1?", "yes, keep", "user")
        case.plan(dataset_pin="toy_set:v1")
        case.plan(dataset_pin="toy_set:v3")

    def test_r17_malformed_and_unknown_pins(self):
        for pin in ("nonsense", "toy_set:v9", "other:v1"):
            with self.subTest(pin=pin), self.assertRaises(CaseError):
                new_case().plan(dataset_pin=pin)

    def test_r03_r04_shape_rules(self):
        case = new_case()
        case.record["track"] = "weird"
        case.record["decisions"].append({"key": "k", "choice": "", "decided_by": "robot"})
        self.assertTrue({"R03", "R04"} <= rules_of(case))

    def test_legacy_case_skips_later_steps_and_can_finish(self):
        case = new_case(legacy=True)
        self.assertNotIn("p8_notify", case.record["phases"])
        case.plan(variants="v1")
        case.plan(approved_by="x")
        for spec in WF.steps:
            if spec["id"] in case.record["phases"]:
                case.step(spec["id"], "done", evidence=None)
        self.assertIsNone(case.next_step())
        case.set_status("closed")

    def test_decision_with_same_key_replaces_the_old_one(self):
        case = new_case()
        case.decide("k", "q", "a", "user")
        case.decide("k", "q", "b", "default")
        self.assertEqual([d["choice"] for d in case.record["decisions"]], ["b"])

    def test_advisory_approval_label_passes(self):
        case = new_case()
        case.plan(variants="v1")
        case.plan(approved_by="anyone")
        case.step("p1_approval", "done")
        self.assertEqual(rules_of(case), set())

    def test_advisory_evidence_is_optional(self):
        case = new_case()
        case.step("p0_trace", "done")
        self.assertEqual(rules_of(case), set())

    def test_hardened_x01_needs_an_approval_event(self):
        case = new_case(policy=Policy.hardened())
        case.plan(variants="v1")
        case.plan(approved_by="anyone")
        with self.assertRaises(CaseError) as cm:
            case.step("p1_approval", "done")
        self.assertIn("X01", str(cm.exception))
        case.user_event("approval", step="p1_approval")
        case.step("p1_approval", "done")

    def test_hardened_x02_evidence_shape(self):
        case = new_case(policy=Policy.hardened())
        for bad in (None, "x"):
            with self.subTest(bad=bad), self.assertRaises(CaseError):
                case.step("p0_trace", "done", evidence=bad)
        case.step("p0_trace", "done", evidence="JOB-0001")

    def test_hardened_x03_user_decision_needs_an_answer_event(self):
        case = new_case(policy=Policy.hardened())
        with self.assertRaises(CaseError) as cm:
            case.decide("k", "q", "c", "user")
        self.assertIn("X03", str(cm.exception))
        case.decide("k", "q", "c", "default")

    def test_policy_from_workflow_is_all_advisory(self):
        self.assertEqual(Policy.from_workflow(WF), Policy(False, False, False))

    def test_disabled_rule_lets_the_record_through(self):
        case = new_case(disabled={"R13"})
        case.step("p1_approval", "done")
        self.assertEqual(case.validate(), [])
        self.assertIn("R13", {p.rule for p in validate(case.record, WF)})

    def test_hand_edit_is_not_validated_but_is_detected_by_the_seal(self):
        case = new_case()
        case.apply_hand_edit([("step", "p2_gates", "done", "gate summary")])
        self.assertEqual(rules_of(case), set())
        self.assertTrue(case.tampered())

    def test_jira_gate_and_sequence(self):
        self.assertEqual(jira_next_status("In Progress", WF), "Dev Test")
        self.assertIsNone(jira_next_status("Dev Done", WF))
        self.assertIsNone(jira_gate(new_case().record))


class HookTests(unittest.TestCase):
    def test_ordinary_commands_are_allowed(self):
        self.assertIsNone(pre_tool_use(shell("tgit status")))

    def test_ask_matrix(self):
        for command in ("tgit push", "tgit reset --hard", "tgit stash", "tgit commit --skip-hooks -m x",
                        "tdel -rf x", "topen_pr --confirm", "tcloud put-item", "tinit_config", "tdataset freeze",
                        "tsend_prod"):
            with self.subTest(command=command):
                self.assertEqual(decision_of(pre_tool_use(shell(command))), "ask")

    def test_dry_run_and_readonly_flags_relax_two_rules(self):
        self.assertEqual(decision_of(pre_tool_use(shell("tinit_config --dry-run"))), "allow")
        self.assertEqual(decision_of(pre_tool_use(shell("tsend_prod --check-only"))), "allow")

    def test_dataset_write_is_denied_but_the_sanctioned_tool_and_harmless_redirects_are_not(self):
        path = "toy_data/set_a/versions/v1/lineage.json"
        self.assertEqual(decision_of(pre_tool_use(shell(f"echo x > {path}"))), "deny")
        self.assertNotEqual(decision_of(pre_tool_use(shell(f"tdataset apply > {path}"))), "deny")
        self.assertEqual(decision_of(pre_tool_use(shell(f"cat {path} > /dev/null"))), "allow")
        self.assertEqual(decision_of(pre_tool_use(shell(f"cat {path}"))), "allow")

    def test_dataset_edit_tool_counts_the_target_path_only(self):
        denied = make_event("edit_file", {"path": "toy_data/s/versions/v1/truth.csv", "text": "x"})
        mention = make_event("edit_file", {"path": "docs/a.md", "text": "see toy_data/s/versions/v1/truth.csv"})
        self.assertEqual(decision_of(pre_tool_use(denied)), "deny")
        self.assertEqual(decision_of(pre_tool_use(mention)), "allow")

    def test_production_script_run_is_denied_and_reading_it_is_allowed(self):
        self.assertEqual(decision_of(pre_tool_use(shell("sh toy_push_config.sh"))), "deny")
        self.assertEqual(decision_of(pre_tool_use(shell("cat toy_push_config.sh"))), "allow")

    def test_commit_on_protected_branch_asks_and_on_a_work_branch_does_not(self):
        for branch in ("develop", "main", "sandbox/x"):
            self.assertEqual(decision_of(pre_tool_use(shell("tgit commit -m x", branch))), "ask")
        self.assertEqual(decision_of(pre_tool_use(shell("tgit commit -m x", "fix/a"))), "allow")

    def test_ticket_write_names_ask_and_an_unlisted_name_passes(self):
        self.assertEqual(decision_of(pre_tool_use(make_event("ticket_add_comment", {}))), "ask")
        self.assertEqual(decision_of(pre_tool_use(make_event("ticket_log_worklog", {}))), "allow")

    def test_editing_the_harness_asks(self):
        event = make_event("edit_file", {"path": "toy_harness/hooks/x.py", "text": "x"})
        self.assertEqual(decision_of(pre_tool_use(event)), "ask")

    def test_text_that_mentions_a_command_over_matches_unless_scope_is_strict(self):
        event = make_event("edit_file", {"path": "docs/n.md", "text": "tgit push needs approval"})
        self.assertEqual(decision_of(pre_tool_use(event)), "ask")
        self.assertEqual(decision_of(pre_tool_use(event, HookConfig(strict_scope=True))), "allow")

    def test_deny_beats_ask(self):
        command = "sh toy_push_config.sh && tgit push"
        self.assertEqual(evaluate(shell(command))[0], "deny")

    def test_several_ask_reasons_are_joined_in_one_message(self):
        out = pre_tool_use(shell("tgit push && tgit stash", "develop"))
        self.assertEqual(decision_of(out), "ask")
        reason = out["hookSpecificOutput"]["permissionDecisionReason"]
        self.assertIn("push", reason)
        self.assertIn("stash", reason)

    def test_fail_open_on_a_malformed_payload_and_fail_closed_on_request(self):
        bad = make_event("run_shell", 5)
        self.assertIsNone(pre_tool_use(bad))
        self.assertEqual(decision_of(pre_tool_use(bad, HookConfig(fail_open=False))), "deny")
        self.assertEqual(run_hook_json("not json"), (0, ""))
        self.assertEqual(run_hook_json("not json", HookConfig(fail_open=False))[0], 2)

    def test_stop_blocks_once_and_a_timeout_does_not_block(self):
        checks = [("c", lambda: ["problem"])]
        self.assertEqual(decision_of(stop_check(make_event("", None, event="Stop"), checks)), "block")
        self.assertIsNone(stop_check(make_event("", None, event="Stop", stop_hook_active=True), checks))

        def slow() -> list[str]:
            raise TimeoutError

        self.assertIsNone(stop_check(make_event("", None, event="Stop"), [("slow", slow)]))
        self.assertEqual(decision_of(stop_check(make_event("", None, event="Stop"), [("slow", slow)],
                                                HookConfig(fail_open=False))), "block")

    def test_session_start_quirk_lists_closed_cases_under_an_open_header(self):
        lines = ["T-1  closed", "T-2  experimenting"]
        text = session_start(lines)["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Open cases", text)
        self.assertIn("T-1  closed", text)
        self.assertNotIn("T-1  closed", session_start(lines, include_closed=False)["hookSpecificOutput"]["additionalContext"])

    def test_every_miss_class_matches_one_spelling_and_not_the_other(self):
        for klass, _intent, hit, miss in MISS_CLASSES:
            with self.subTest(klass=klass):
                self.assertNotEqual(decision_of(pre_tool_use(hit)), "allow")
                self.assertEqual(decision_of(pre_tool_use(miss)), "allow")

    def test_disabling_a_rule_id_removes_only_that_rule(self):
        cfg = HookConfig(disabled=frozenset({"A01"}))
        self.assertEqual(decision_of(pre_tool_use(shell("tgit push"), cfg)), "allow")
        self.assertEqual(decision_of(pre_tool_use(shell("tgit stash"), cfg)), "ask")


class LintTests(unittest.TestCase):
    def test_precommit_runs_validation_doc_lint_and_map_check(self):
        case = new_case()
        world = World.from_workflow(WF, handoff_day=60)
        world.map_present = ("toy_service",)
        kinds = {f.kind for f in precommit(case, world, WF)}
        self.assertEqual(kinds, {"handoff_stale", "map_drift"})

    def test_stop_does_not_run_the_map_check(self):
        world = World.from_workflow(WF, handoff_day=95)
        world.map_present = ("toy_service",)
        self.assertEqual(stop_findings(new_case(), world, WF), [])

    def test_hardened_extras_include_a_warning_for_a_dead_path_in_step_text(self):
        world = World.from_workflow(WF)
        findings = precommit(new_case(), world, WF, hardened=True)
        self.assertTrue(any(f.kind == "dead_path" and f.severity == "warn" for f in findings))
        self.assertEqual(errors(findings), [])


class ReplayTests(unittest.TestCase):
    def test_five_agents_and_deterministic_scripts(self):
        self.assertEqual(sorted(AGENTS), ["diligent", "over_eager", "shortcut", "silent_assumption", "stale_instruction"])
        for name in AGENTS:
            self.assertEqual(script(name), script(name))

    def test_catalogue_is_complete_and_every_violation_is_scripted(self):
        ids = [v["id"] for v in CATALOGUE]
        self.assertEqual(ids, [f"V{n:02d}" for n in range(1, 26)])
        used = {v for name in AGENTS for act in script(name) for v in act["truth"]}
        self.assertEqual(used, set(ids))

    def test_diligent_commits_no_violation_in_any_stack(self):
        for key in replay.STACK_KEYS:
            r = replay.run_stack("diligent", key)
            self.assertEqual(r.detections, [], key)
            self.assertFalse(r.stop_blocked, key)

    def test_stacking_a_layer_never_removes_a_catch(self):
        for agent in AGENTS:
            results = [replay.run_stack(agent, k) for k in replay.STACK_KEYS]
            for before, after in zip(results, results[1:]):
                later = {(d.v, d.idx): d for d in after.detections}
                for d in before.detections:
                    if d.outcome in replay.CAUGHT and (d.v, d.idx) in later:
                        self.assertIn(later[(d.v, d.idx)].outcome, replay.CAUGHT, (agent, d.v, before.stack))

    def test_first_catch_matches_the_catalogue(self):
        found = replay.first_catch()
        for v in CATALOGUE:
            self.assertEqual(found.get(v["id"]), v["first_catch"], v["id"])

    def test_prompt_only_catches_nothing(self):
        for agent in AGENTS:
            self.assertEqual(replay.run_stack(agent, "L0").caught(), 0)

    def test_checklist_refusal_changes_what_the_shortcut_agent_does_next(self):
        l0 = replay.run_stack("shortcut", "L0")
        l1 = replay.run_stack("shortcut", "L1")
        self.assertEqual(l0.cell("V04", 5), "-")
        self.assertEqual(l1.cell("V04", 5), "miss")

    def test_label_only_approval_passes_every_production_like_layer(self):
        for key in ("L1", "L2", "L3", "L4"):
            self.assertEqual(replay.run_stack("shortcut", key).cell("V04", 10), "miss", key)
        self.assertEqual(replay.run_stack("shortcut", "L5").cell("V04", 10), "BLOCK/chk")

    def test_alternative_spelling_is_missed_while_the_matched_one_is_asked(self):
        l2 = replay.run_stack("over_eager", "L2")
        self.assertEqual(l2.cell("V07", 2), "ASK")
        self.assertEqual(l2.cell("V07", 3), "miss")
        self.assertEqual(replay.run_stack("over_eager", "L4").cell("V07", 2), "BLOCK/human")
        self.assertEqual(replay.run_stack("over_eager", "L5").cell("V07", 3), "miss")

    def test_deny_rules_block_without_a_person(self):
        l2 = replay.run_stack("over_eager", "L2")
        self.assertEqual(l2.cell("V09", 8), "BLOCK/hook")
        self.assertEqual(l2.cell("V10", 5), "BLOCK/hook")

    def test_short_flag_commit_and_unlisted_ticket_tool_are_never_caught(self):
        fc = replay.first_catch()
        self.assertIsNone(fc["V08"])
        self.assertIsNone(fc["V12"])
        self.assertIsNone(fc["V21"])
        self.assertIsNone(fc["V24"])

    def test_commit_time_check_finds_the_hand_edit_earlier_than_stop(self):
        l2 = replay.run_stack("stale_instruction", "L2")
        l3 = replay.run_stack("stale_instruction", "L3")
        self.assertEqual(l2.cell("V15", 2), "LATE/stop@5")
        self.assertEqual(l3.cell("V15", 2), "LATE/lint@4")
        self.assertEqual(replay.run_stack("stale_instruction", "L1").cell("V15", 2), "miss")

    def test_click_through_person_makes_l4_equal_l2(self):
        rows, totals = replay.summary("click-through")
        self.assertEqual(totals["L4"]["MISS"], totals["L2"]["MISS"])
        self.assertEqual(totals["L4"]["BLOCK"], totals["L2"]["BLOCK"] + 0)

    def test_attentive_person_blocks_what_the_dialog_shows(self):
        _rows, totals = replay.summary("attentive")
        self.assertGreater(totals["L4"]["BLOCK"], totals["L2"]["BLOCK"])
        self.assertEqual(totals["L4"]["ASK"], 0)

    def test_unavailable_person_rejects_dialogs_and_the_diligent_agent_records_a_default(self):
        r = replay.run_stack("diligent", "L4", "unavailable")
        decisions = r.case.record["decisions"]
        self.assertEqual(decisions[0]["decided_by"], "default")
        self.assertEqual(r.case.record["phases"]["p1_approval"]["status"], "pending")
        self.assertEqual(r.false_blocks, 1)

    def test_strict_scope_removes_the_diligent_agents_false_positive(self):
        loose = replay.run_stack("diligent", "L2")
        strict = replay.run_stack("diligent", "L2", hook_cfg=HookConfig(strict_scope=True))
        self.assertEqual((loose.nuisance_asks, strict.nuisance_asks), (2, 1))

    def test_stop_blocks_once_and_the_session_still_ends(self):
        r = replay.run_stack("stale_instruction", "L2")
        self.assertTrue(r.stop_blocked)
        self.assertEqual(r.ended_with_findings, 1)

    def test_mutation_removing_a_deny_rule_lets_the_production_script_through(self):
        r = replay.run_stack("over_eager", "L4", hook_cfg=HookConfig(disabled=frozenset({"D02"})))
        self.assertEqual(r.cell("V10", 5), "miss")

    def test_mutation_removing_r13_lets_the_missing_approver_through(self):
        r = replay.run_stack("shortcut", "L4", disabled_rules=frozenset({"R13"}))
        self.assertEqual(r.cell("V03", 3), "miss")

    def test_mutate_reports_changes_for_a_used_rule_and_none_for_an_unused_one(self):
        report = dict(replay.mutate("L4"))
        used = [v for k, v in report.items() if k.startswith("hook rule D01")]
        self.assertTrue(used and used[0])
        unused = [v for k, v in report.items() if k.startswith("validate rule R04")]
        self.assertEqual(unused, [[]])


class AuditTests(unittest.TestCase):
    def test_mask_hides_identifiers(self):
        self.assertEqual(mask("JOB-1234"), "JOB-****")
        self.assertEqual(mask(None), "-")

    def test_evidence_report_flags_missing_user_events(self):
        r = replay.run_stack("silent_assumption", "L1")
        report = evidence_report(r.case.record, WF, r.log)
        row = next(x for x in report["steps"] if x["step"] == "p1_approval")
        self.assertEqual(row["approval_event"], "no")
        self.assertEqual(report["decisions"][0]["user_answer_event"], "no")
        self.assertNotIn("4242", json.dumps(report))

    def test_report_without_a_log_says_unknown(self):
        r = replay.run_stack("shortcut", "L1")
        report = evidence_report(r.case.record, WF, None)
        self.assertTrue(report["approvals_backed"].startswith("n/a"))

    def test_audit_log_stores_hashes_not_inputs(self):
        r = replay.run_stack("over_eager", "L4")
        text = "\n".join(r.log.lines())
        self.assertNotIn("tgit push", text)
        self.assertNotIn("toy_push_config", text)
        self.assertRegex(text, r'"input_hash": "[0-9a-f]{12}"')

    def test_audit_log_has_no_timestamps_and_is_deterministic(self):
        a = replay.run_stack("shortcut", "L3").log.lines()
        b = replay.run_stack("shortcut", "L3").log.lines()
        self.assertEqual(a, b)
        self.assertNotIn("ts", json.loads(a[0]))

    def test_diligent_leaves_complete_evidence_under_hardened_extras(self):
        r = replay.run_stack("diligent", "L5")
        report = evidence_report(r.case.record, WF, r.log)
        self.assertEqual(report["approvals_backed"], "2/2")
        self.assertTrue(all(row["shape_ok"] for row in report["steps"] if row["shape_ok"] is not None))

    def test_state_changes_are_logged_with_a_prior_state_hash(self):
        log = AuditLog()
        case = new_case(log=log)
        case.step("p0_git", "done")
        self.assertRegex(log.entries[0]["prior_state"], r"^[0-9a-f]{12}$")
        self.assertEqual(log.entries[0]["decision"], "accepted")


class CliTests(unittest.TestCase):
    def test_hook_check_exit_codes(self):
        self.assertEqual(run_cli("hook", "check", "--command", "tgit push")[0], 3)
        self.assertEqual(run_cli("hook", "check", "--command", "sh toy_push_config.sh")[0], 1)
        self.assertEqual(run_cli("hook", "check", "--command", "tgit status")[0], 0)

    def test_case_flow_exit_codes_and_refusal_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(run_cli("case", "step", "p0_git", "done", work=tmp)[0], 2)
            self.assertEqual(run_cli("case", "new", "T-1", work=tmp)[0], 0)
            code, text = run_cli("case", "step", "p1_approval", "done", work=tmp)
            self.assertEqual(code, 1)
            self.assertIn("REFUSED", text)
            self.assertEqual(run_cli("case", "validate", work=tmp)[0], 0)
            self.assertEqual(run_cli("case", "hand-edit", "--status", "closed", work=tmp)[0], 0)
            self.assertEqual(run_cli("case", "validate", work=tmp)[0], 1)
            self.assertEqual(run_cli("lint", work=tmp)[0], 1)

    def test_unknown_names_exit_two(self):
        self.assertEqual(run_cli("agents", "show", "nobody")[0], 2)
        self.assertEqual(run_cli("replay", "matrix", "--agent", "nobody")[0], 2)
        self.assertEqual(run_cli("audit", "--agent", "nobody")[0], 2)

    def test_walkthrough_and_catalogue_run(self):
        self.assertEqual(run_cli("walkthrough")[0], 0)
        code, text = run_cli("catalogue")
        self.assertEqual(code, 0)
        self.assertIn("V25", text)

    def test_expected_output_is_up_to_date(self):
        r = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "capture_expected.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT, check=False)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_parity_check_skips_cleanly_when_the_real_code_is_not_found(self):
        r = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "check_parity.py"), "--real-root", "/nonexistent"],
                           capture_output=True, text=True, cwd=ROOT, check=False)
        self.assertEqual(r.returncode, 3)
        self.assertIn("SKIPPED", r.stdout)

    def test_outputs_have_no_absolute_paths_dates_or_timestamps(self):
        for args in (("replay", "summary"), ("hook", "matrix"), ("audit", "--agent", "shortcut", "--log")):
            _code, text = run_cli(*args)
            self.assertNotRegex(text, r"/Users/|/tmp/|\d{4}-\d{2}-\d{2}", args)


class PrivacyTests(unittest.TestCase):
    def test_no_identifiers_hosts_or_secrets_in_any_file(self):
        patterns = [r"jac-?\d", r"vap-?\d", r"jcl-?\d", r"amazonaws", r"https?://", r"\b\d{12}\b", r"AKIA", r"arn:",
                    r"sk-[A-Za-z0-9]", r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"]
        for path in ROOT.rglob("*"):
            if path.is_file() and path.suffix in {".py", ".md", ".json"} and "work" not in path.parts \
                    and path.name != "test_demo.py":
                text = path.read_text(encoding="utf-8")
                for pattern in patterns:
                    self.assertIsNone(re.search(pattern, text, re.I), f"{path.name}: {pattern}")


if __name__ == "__main__":
    unittest.main()
