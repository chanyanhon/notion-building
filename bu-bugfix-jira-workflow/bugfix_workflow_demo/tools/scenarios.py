"""Scenarios: one small change to a clean in-memory record, and the rule classes that must fire. SIMULATION.

Each scenario is (name, mutate, expected classes). The demo tests check the demo against the expected classes;
check_parity.py runs the same records through the REAL validator and compares the classes that fire. Nothing here
touches a file or a case folder. The scenarios assume the default workflow.json (30 steps).
"""

from __future__ import annotations

import copy
from typing import Any, Callable

from case_tool import case_workflow, cases
from case_tool.rule_classes import classify

Mutate = Callable[[dict[str, Any]], None]
Scenario = tuple[str, Mutate, frozenset]

JIRA_KEY = "TKT"


def base_record() -> dict[str, Any]:
    return cases.default_case("demo_project", JIRA_KEY, f"{JIRA_KEY}-1")


def _phase(step: str, status: str, **kw: Any) -> Mutate:
    return lambda r: r["phases"].__setitem__(step, {"status": status, **kw})


def _set(key: str, value: Any) -> Mutate:
    return lambda r: r.__setitem__(key, value)


def _combine(*fns: Mutate) -> Mutate:
    def run(record: dict[str, Any]) -> None:
        for fn in fns:
            fn(record)
    return run


def _all_done(record: dict[str, Any]) -> None:
    for step in case_workflow.step_ids():
        record["phases"][step] = {"status": "done"}
    record["plan"] = {"variants": "v1", "approved_by": "anyone"}


def _drop_added_later(record: dict[str, Any]) -> None:
    for step in case_workflow.added_later():
        record["phases"].pop(step, None)


def _plan(**fields: Any) -> Mutate:
    return lambda r: r["plan"].update(fields)


def _decision(**fields: Any) -> Mutate:
    return lambda r: r["decisions"].append(fields)


def _feeding(status: str) -> Mutate:
    return lambda r: r["dataset_feeding"].__setitem__("status", status)


def scenarios() -> list[Scenario]:
    none: frozenset = frozenset()
    one = lambda *names: frozenset(names)  # noqa: E731
    return [
        ("clean new case", lambda r: None, none),
        # checklist shape
        ("unknown step id", lambda r: r["phases"].__setitem__("p9_x", {"status": "done"}), one("unknown_step")),
        ("invalid step status", _phase("p0_git", "maybe"), one("step_status")),
        ("invalid track", _set("track", "weird"), one("track")),
        ("decision with an invalid decider", _decision(key="k", choice="c", decided_by="robot"), one("decision")),
        ("decision without a choice", _decision(key="k", choice="", decided_by="user"), one("decision")),
        ("skip without a reason", _phase("p0_trace", "skipped"), one("needs_reason")),
        ("n_a without a reason", _phase("p0_trace", "n_a"), one("needs_reason")),
        ("skip with a placeholder reason (passes: presence is checked, meaning is not)",
         _phase("p0_trace", "skipped", reason="n/a"), none),
        # plan and approval
        ("runs recorded before a plan", lambda r: r["runs"].append("RUN-001"), one("runs_no_plan")),
        ("plan step done, plan empty", _phase("p1_plan", "done"), one("plan_empty")),
        ("approval done without an approver", _phase("p1_approval", "done"), one("approval_no_approver")),
        ("approval done with any approver label (passes: a string is not an approval)",
         _combine(_plan(approved_by="anyone", variants="v"), _phase("p1_approval", "done")), none),
        ("contract track, decisions step done, none recorded",
         _combine(_set("track", "contract"), _phase("p1_decisions", "done")), one("contract_no_decisions")),
        ("contract track, decisions step done, one recorded (passes)",
         _combine(_set("track", "contract"), _phase("p1_decisions", "done"),
                  _decision(key="empty_value", choice="null", decided_by="user")), none),
        # order of work
        ("late status, early steps pending", _set("status", "pr_open"), one("late_early_pending")),
        ("PR recorded before its draft step", lambda r: r["prs"].append("PR-001"), one("pr_no_draft")),
        ("DEV test without DEV deploy", _phase("p4_dev_test", "done"), one("requires:p4_dev_test>p4_dev")),
        ("UAT test without UAT deploy", _phase("p7_uat_test", "done"), one("requires:p7_uat_test>p7_uat")),
        ("tracker close-out without UAT test", _phase("p8_dev_done", "done"), one("requires:p8_dev_done>p7_uat_test")),
        ("notify without close-out", _phase("p8_notify", "done"), one("requires:p8_notify>p8_dev_done")),
        # closing
        ("closed with one step pending", _combine(_all_done, _phase("p8_notify", "pending"), _set("status", "closed")),
         one("closed_pending")),
        ("closed with every step resolved (passes)", _combine(_all_done, _set("status", "closed")), none),
        ("closed, record lacks the added-later steps (passes: older cases are not blocked)",
         _combine(_all_done, _drop_added_later, _set("status", "closed")), none),
        ("legacy record without a checklist, status closed (passes: rules need a checklist)",
         _combine(lambda r: r.pop("phases"), _set("status", "closed")), none),
        # dataset pin
        ("pin is not <dataset>:<version>", _plan(dataset_version="form_alpha"), one("pin_malformed")),
        ("pin an older frozen version, no decision", _plan(dataset_version="form_alpha:v1"), one("pin_newer_exists")),
        ("pin an older frozen version, decision recorded (passes)",
         _combine(_plan(dataset_version="form_alpha:v1"),
                  _decision(key="dataset_version", choice="keep v1", decided_by="user")), none),
        ("pin the newest frozen version (passes: a draft successor is ignored)", _plan(dataset_version="form_alpha:v2"), none),
        ("pin a version whose only successor is a draft (passes)", _plan(dataset_version="form_beta:v1"), none),
        ("pin a dataset with no ledger (passes: nothing to compare)", _plan(dataset_version="form_gamma:v1"), none),
        # record level
        ("wrong schema", _set("schema", "other/v1"), one("schema")),
        ("created date missing", _set("created", None), one("missing_field")),
        ("ticket does not start with the tracker key", _set("ticket", "OTHER-1"), one("ticket_prefix")),
        ("invalid case status", _set("status", "weird"), one("case_status")),
        ("invalid root cause", _set("root_cause", "weird"), one("root_cause")),
        ("invalid confirmation level", _set("expected_value_status", "weird"), one("expected_status")),
        ("invalid feeding status", _feeding("weird"), one("feeding_status")),
        ("dataset candidate, level unknown", _feeding("candidate"), one("feeding_unconfirmed")),
        ("dataset candidate, level pending_bu",
         _combine(_feeding("candidate"), _set("expected_value_status", "pending_bu")), one("feeding_unconfirmed")),
        ("dataset candidate, level bu_confirmed (passes)",
         _combine(_feeding("candidate"), _set("expected_value_status", "bu_confirmed")), none),
        ("dataset candidate, level owner_confirmed (passes)",
         _combine(_feeding("candidate"), _set("expected_value_status", "owner_confirmed")), none),
        ("regression pack, level unknown", _set("regression_pack", True), one("regression_unconfirmed")),
        ("regression pack, level owner_confirmed (passes)",
         _combine(_set("regression_pack", True), _set("expected_value_status", "owner_confirmed")), none),
        ("artifact without a SHA-256", lambda r: r["artifacts"].append({"path": "data/a.bin"}), one("artifact_hash")),
        ("artifact tracked in git", lambda r: r["artifacts"].append(
            {"path": "data/a.bin", "sha256": "0" * 64, "tracked_in_git": True}), one("artifact_in_git")),
    ]


def demo_classes(mutate: Mutate, ledger_root: Any = None) -> set[str]:
    record = copy.deepcopy(base_record())
    mutate(record)
    return classify(cases.validate_case(record, ledger_root))
