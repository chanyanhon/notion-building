"""The workflow definition (steps, statuses, rules) and the checklist logic. SIMULATION toy of a real checklist.

The workflow is data, not code. It is read from a JSON file:
  1. the path in the environment variable CASE_WORKFLOW (or `case.py --workflow <file>`), else
  2. workflow.json in the repo root.

A step is pending, done, skipped (with a reason) or n_a (with a reason). `next_step` returns the first pending
step. Steps flagged needs_approval tell the user to stop and ask a human first.

Rules (all optional keys of workflow["rules"], all data):
  plan_step, approval_step      the plan must exist when its step is done; approval needs plan.approved_by
  done_requires                 step X cannot be done before step Y is done
  late_statuses + late_requires_resolved   a late case status needs the early steps resolved
  contract_track                {track, decisions_step}: that track needs recorded decisions before the step is done
  pr_step                       a recorded PR needs this step (the PR draft) to be resolved
  added_later                   steps introduced after cases existed: only expected in cases that already carry them
  legacy_step_ids               old step id -> current id, migrated when a case is loaded
The dataset pin rule (plan.dataset_version) is built in, as in the real checklist.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

from . import dataset_pin
from .paths import ROOT, today

STEP_STATUSES = ("pending", "done", "skipped", "n_a")
DECIDERS = ("user", "default", "bu", "owner")
CLOSED_STATUS = "closed"


class WorkflowError(ValueError):
    """Raised when the workflow file is invalid."""


_CACHE: dict[str, dict[str, Any]] = {}


def workflow_path() -> Path:
    return Path(os.environ.get("CASE_WORKFLOW") or ROOT / "workflow.json").expanduser().resolve()


def _label(path: Path) -> str:
    """A path for messages: relative to the demo root when inside it, else just the file name (no absolute paths)."""
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return path.name


def _check(definition: dict[str, Any], path: Path | str) -> None:
    if isinstance(path, Path):
        path = _label(path)
    steps = definition.get("steps")
    if not isinstance(steps, list) or not steps:
        raise WorkflowError(f"{path}: 'steps' must be a non-empty list")
    ids: list[str] = []
    for step in steps:
        for key in ("id", "title", "how"):
            if not isinstance(step.get(key), str) or not step[key]:
                raise WorkflowError(f"{path}: every step needs a text '{key}': {step}")
        if not isinstance(step.get("needs_approval"), bool):
            raise WorkflowError(f"{path}: step {step['id']} needs a true/false 'needs_approval'")
        ids.append(step["id"])
    if len(set(ids)) != len(ids):
        raise WorkflowError(f"{path}: step ids must be unique")
    for key in ("statuses", "root_causes", "tracks"):
        if not definition.get(key):
            raise WorkflowError(f"{path}: '{key}' must be a non-empty list")
    rules = definition.get("rules", {})
    referenced = [rules.get("plan_step"), rules.get("approval_step"), rules.get("pr_step")]
    referenced += [step for step in rules.get("done_requires", {})]
    referenced += [prereq for prereqs in rules.get("done_requires", {}).values() for prereq in prereqs]
    referenced += rules.get("late_requires_resolved", [])
    referenced += rules.get("added_later", [])
    referenced += list(rules.get("legacy_step_ids", {}).values())
    contract = rules.get("contract_track")
    if contract is not None:
        if contract.get("track") not in definition["tracks"]:
            raise WorkflowError(f"{path}: contract_track.track must be one of the tracks")
        referenced.append(contract.get("decisions_step"))
    referenced += [need for gate in definition.get("jira_gates", []) for need in gate["requires"]]
    unknown = sorted({item for item in referenced if item and item not in ids})
    if unknown:
        raise WorkflowError(f"{path}: rules refer to unknown step ids: {', '.join(unknown)}")


def workflow() -> dict[str, Any]:
    path = workflow_path()
    key = str(path)
    if key not in _CACHE:
        if not path.exists():
            raise WorkflowError(f"workflow file not found: {_label(path)}")
        try:
            definition = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise WorkflowError(f"{_label(path)}: not valid JSON ({exc.msg})") from exc
        _check(definition, path)
        _CACHE[key] = definition
    return _CACHE[key]


def rules() -> dict[str, Any]:
    return workflow().get("rules", {})


def steps() -> list[dict[str, Any]]:
    return workflow()["steps"]


def step_ids() -> tuple[str, ...]:
    return tuple(step["id"] for step in steps())


def phase_of(step_id: str) -> str:
    match = re.match(r"(p\d)_", step_id)
    return match.group(1) if match else "-"


def statuses() -> tuple[str, ...]:
    return tuple(workflow()["statuses"])


def root_causes() -> tuple[str, ...]:
    return tuple(workflow()["root_causes"])


def tracks() -> tuple[str, ...]:
    return tuple(workflow()["tracks"])


def jira_sequence() -> tuple[str, ...]:
    return tuple(workflow().get("jira_status_sequence", ()))


def added_later() -> tuple[str, ...]:
    return tuple(rules().get("added_later", ()))


def default_phases() -> dict[str, dict[str, Any]]:
    return {step: {"status": "pending"} for step in step_ids()}


def migrate_phases(phases: dict[str, Any]) -> dict[str, Any]:
    """Rename legacy step ids to the current ones; the new id wins if both exist."""
    migrated = dict(phases)
    for old, new in rules().get("legacy_step_ids", {}).items():
        if old in migrated:
            entry = migrated.pop(old)
            migrated.setdefault(new, entry)
    return migrated


def set_step(payload: dict[str, Any], step: str, status: str, reason: str | None = None,
             evidence: str | None = None) -> dict[str, Any]:
    if step not in step_ids():
        raise ValueError(f"unknown step {step}; one of {step_ids()}")
    if status not in STEP_STATUSES:
        raise ValueError(f"status must be one of {STEP_STATUSES}")
    phases = {**default_phases(), **payload.get("phases", {})}
    entry: dict[str, Any] = {"status": status, "date": today()}
    if reason:
        entry["reason"] = reason
    if evidence:
        entry["evidence"] = evidence
    phases[step] = entry
    payload["phases"] = phases
    return payload


def set_plan(payload: dict[str, Any], **fields: Any) -> dict[str, Any]:
    plan = dict(payload.get("plan") or {})
    plan.update({key: value for key, value in fields.items() if value is not None})
    if fields.get("approved_by"):
        plan["approved_on"] = today()
    payload["plan"] = plan
    return payload


def add_decision(payload: dict[str, Any], key: str, question: str, choice: str, decided_by: str) -> dict[str, Any]:
    if decided_by not in DECIDERS:
        raise ValueError(f"decided_by must be one of {DECIDERS}")
    decisions = [item for item in payload.get("decisions", []) if item.get("key") != key]
    decisions.append({"key": key, "question": question, "choice": choice, "decided_by": decided_by,
                      "date": today()})
    payload["decisions"] = decisions
    return payload


def next_step(payload: dict[str, Any]) -> dict[str, Any] | None:
    """First step that is still pending, with its guidance; None when every step is resolved.

    Steps listed in rules.added_later are skipped when the case does not carry them (older cases)."""
    phases = payload.get("phases")
    if not phases:
        return None
    later = added_later()
    for step in steps():
        if step["id"] in later and step["id"] not in phases:
            continue
        if phases.get(step["id"], {}).get("status", "pending") == "pending":
            return {"step": step["id"], "title": step["title"], "how": step["how"],
                    "needs_approval": step["needs_approval"]}
    return None


def checklist_lines(payload: dict[str, Any]) -> list[str]:
    phases = payload.get("phases") or {}
    width = max(len(step["id"]) for step in steps())
    lines = []
    for step in steps():
        entry = phases.get(step["id"], {"status": "pending"})
        mark = {"done": "x", "skipped": "-", "n_a": "~"}.get(entry.get("status"), " ")
        suffix = f" ({entry['reason']})" if entry.get("reason") else ""
        flag = " [approval]" if step["needs_approval"] else ""
        lines.append(f"[{mark}] {step['id']:<{width}} {step['title']}{flag}{suffix}")
    return lines


def jira_gate(payload: dict[str, Any]) -> dict[str, str] | None:
    """The tracker status the case currently allows (a proposal only; changing the tracker needs approval)."""
    phases = payload.get("phases") or {}
    allowed = None
    for gate in workflow().get("jira_gates", []):
        if all(phases.get(need, {}).get("status") == "done" for need in gate["requires"]):
            allowed = {"status": gate["status"]}
    return allowed


def validate_workflow(payload: dict[str, Any], ledger_root: Path | None = None) -> list[str]:
    """Rules only apply to cases that carry a phase checklist (legacy cases are left alone)."""
    problems: list[str] = []
    pin_message = dataset_pin.pin_problem((payload.get("plan") or {}).get("dataset_version"),
                                          payload.get("decisions", []), ledger_root)
    if pin_message:
        problems.append(pin_message)
    if payload.get("track", tracks()[0]) not in tracks():
        problems.append(f"track must be one of {tracks()}")
    for decision in payload.get("decisions", []):
        if not decision.get("choice") or decision.get("decided_by") not in DECIDERS:
            problems.append(f"decision {decision.get('key')} needs a choice and decided_by in {DECIDERS}")
    phases = payload.get("phases")
    if not phases:
        return problems
    ids = step_ids()
    for step, entry in phases.items():
        if step not in ids:
            problems.append(f"unknown phase step {step}")
            continue
        status = entry.get("status")
        if status not in STEP_STATUSES:
            problems.append(f"{step}: status must be one of {STEP_STATUSES}")
        if status in ("skipped", "n_a") and not entry.get("reason"):
            problems.append(f"{step}: {status} needs a reason")

    def status_of(step: str) -> str:
        return phases.get(step, {}).get("status", "pending")

    rule = rules()
    plan = payload.get("plan") or {}
    plan_step, approval_step = rule.get("plan_step"), rule.get("approval_step")
    if plan_step and payload.get("runs") and status_of(plan_step) == "pending" and not plan:
        problems.append(f"runs recorded but no plan ({plan_step}): write the plan before spending effort")
    if plan_step and status_of(plan_step) == "done" and not plan:
        problems.append(f"{plan_step} done but plan is empty")
    if approval_step and status_of(approval_step) == "done" and not plan.get("approved_by"):
        problems.append(f"{approval_step} done but plan.approved_by is missing")
    contract = rule.get("contract_track")
    if (contract and payload.get("track") == contract["track"]
            and status_of(contract["decisions_step"]) == "done" and not payload.get("decisions")):
        problems.append(f"{contract['track']} track: {contract['decisions_step']} done but no decisions recorded")
    if payload.get("status") in rule.get("late_statuses", []):
        open_early = [step for step in rule.get("late_requires_resolved", []) if status_of(step) == "pending"]
        if open_early:
            problems.append(f"status {payload['status']} but intake/plan steps still pending: {', '.join(open_early)}")
    pr_step = rule.get("pr_step")
    if pr_step and payload.get("prs") and status_of(pr_step) == "pending":
        problems.append(f"PR recorded but {pr_step} is pending")
    for step, prerequisites in rule.get("done_requires", {}).items():
        if status_of(step) == "done":
            for prerequisite in prerequisites:
                if status_of(prerequisite) != "done":
                    problems.append(f"{step} done but {prerequisite} is not done")
    if payload.get("status") == CLOSED_STATUS:
        later = added_later()
        still_open = [step for step in ids
                      if status_of(step) == "pending" and not (step in later and step not in phases)]
        if still_open:
            problems.append(f"closed case with pending steps: {', '.join(still_open)}")
    return problems
