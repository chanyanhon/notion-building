"""Ticket case records: projects/<project>/cases/<TICKET>/case.json. SIMULATION toy of the real record.

Keep case.json small: ids, hashes, decisions, step evidence. Never store customer or document values here.
Original inputs and evidence files live next to the case in data/ and evidence/ (keep them out of git).

Confirmation levels of the expected value (as in the real record): unknown, pending_bu, bu_confirmed and
owner_confirmed. Ground truth that may feed a regression set or a dataset is confirmed by the requester
(bu_confirmed) or by the workspace owner through a recorded decision (owner_confirmed).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from . import case_workflow
from .paths import case_dir, cases_root, today

CASE_SCHEMA = "ticket-case/v1"
EXPECTED_VALUE_STATUS = ("unknown", "pending_bu", "bu_confirmed", "owner_confirmed")
CONFIRMED_STATUS = ("bu_confirmed", "owner_confirmed")
FEEDING_STATUS = ("not_candidate", "candidate", "added", "rejected")

__all__ = ["CASE_SCHEMA", "CaseError", "case_dir", "default_case", "upgrade_case", "validate_case", "load_case",
           "save_case", "new_case", "update_case", "list_cases"]


class CaseError(ValueError):
    """Raised for invalid case operations. Nothing is written when it is raised."""

    def __init__(self, problems: str | list[str]) -> None:
        self.problems = [problems] if isinstance(problems, str) else list(problems)
        super().__init__("; ".join(self.problems))


def default_case(project_id: str, jira_project: str, ticket: str) -> dict[str, Any]:
    return {
        "schema": CASE_SCHEMA,
        "ticket": ticket,
        "project_id": project_id,
        "jira_project": jira_project,
        "status": case_workflow.statuses()[0],
        "created": today(),
        "updated": today(),
        "environment": "unknown",
        "reference_id": None,
        "component": None,
        "item": None,
        "root_cause": "unknown",
        "expected_value_status": "unknown",
        "artifacts": [],
        "prs": [],
        "runs": [],
        "regression_pack": False,
        "dataset_feeding": {"status": "not_candidate"},
        "notes": [],
        "track": case_workflow.tracks()[0],
        "decisions": [],
        "plan": {},
        "phases": case_workflow.default_phases(),
    }


def upgrade_case(payload: dict[str, Any]) -> dict[str, Any]:
    """Fill missing keys. A legacy case without a phase checklist stays without one until `checklist --init`."""
    base = default_case(payload.get("project_id", ""), payload.get("jira_project", ""), payload.get("ticket", ""))
    if "phases" not in payload:
        base.pop("phases")
    merged = {**base, **payload}
    if merged.get("phases"):
        merged["phases"] = case_workflow.migrate_phases(merged["phases"])
    merged["schema"] = CASE_SCHEMA
    return merged


def validate_case(payload: dict[str, Any], ledger_root: Path | None = None) -> list[str]:
    problems: list[str] = []
    if payload.get("schema") != CASE_SCHEMA:
        problems.append(f"schema must be {CASE_SCHEMA}")
    for key in ("ticket", "project_id", "jira_project", "created"):
        if not payload.get(key):
            problems.append(f"missing {key}")
    ticket = str(payload.get("ticket", ""))
    if payload.get("jira_project") and not ticket.startswith(f"{payload['jira_project']}-"):
        problems.append("ticket does not start with jira_project key")
    if payload.get("status") not in case_workflow.statuses():
        problems.append(f"status must be one of {case_workflow.statuses()}")
    if payload.get("root_cause") not in case_workflow.root_causes():
        problems.append(f"root_cause must be one of {case_workflow.root_causes()}")
    if payload.get("expected_value_status") not in EXPECTED_VALUE_STATUS:
        problems.append(f"expected_value_status must be one of {EXPECTED_VALUE_STATUS}")
    feeding = payload.get("dataset_feeding", {})
    if feeding.get("status") not in FEEDING_STATUS:
        problems.append(f"dataset_feeding.status must be one of {FEEDING_STATUS}")
    if feeding.get("status") in ("candidate", "added") and payload.get("expected_value_status") not in CONFIRMED_STATUS:
        problems.append("only BU-confirmed or owner-confirmed ground truth can become a dataset candidate")
    if payload.get("regression_pack") and payload.get("expected_value_status") not in CONFIRMED_STATUS:
        problems.append("regression_pack requires expected_value_status bu_confirmed or owner_confirmed")
    for artifact in payload.get("artifacts", []):
        if artifact.get("tracked_in_git"):
            problems.append(f"artifact must not be tracked in git: {artifact.get('path')}")
        if not artifact.get("sha256"):
            problems.append(f"artifact without sha256: {artifact.get('path')}")
    problems.extend(case_workflow.validate_workflow(payload, ledger_root))
    return problems


def load_case(path: Path) -> dict[str, Any]:
    return upgrade_case(json.loads(path.read_text(encoding="utf-8")))


def save_case(path: Path, payload: dict[str, Any]) -> None:
    payload = dict(payload)
    payload["updated"] = today()
    problems = validate_case(payload)
    if problems:
        raise CaseError(problems)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=False) + "\n", encoding="utf-8")


def new_case(project_id: str, jira_project: str, ticket: str, **fields: Any) -> Path:
    directory = case_dir(project_id, ticket)
    path = directory / "case.json"
    if path.exists():
        raise CaseError(f"case already exists: {path.name} for {ticket}")
    payload = default_case(project_id, jira_project, ticket)
    payload.update({key: value for key, value in fields.items() if value is not None})
    save_case(path, payload)
    (directory / "data").mkdir(exist_ok=True)
    (directory / "evidence").mkdir(exist_ok=True)
    return path


def update_case(path: Path, **changes: Any) -> dict[str, Any]:
    """Apply scalar changes; prs, runs and notes are appended to; dataset_feeding is merged."""
    payload = load_case(path)
    for key, value in changes.items():
        if value is None:
            continue
        if key in ("prs", "runs", "notes"):
            payload[key] = list(payload[key]) + (list(value) if isinstance(value, (list, tuple)) else [value])
        elif key == "dataset_feeding":
            payload[key] = {**payload[key], **value}
        else:
            payload[key] = value
    save_case(path, payload)
    return payload


def list_cases(project_id: str) -> list[dict[str, Any]]:
    root = cases_root(project_id)
    if not root.is_dir():
        return []
    return [load_case(path) for path in sorted(root.glob("*/case.json"))]
