"""Audit log and evidence completeness for the toy harness (SIMULATION).

The production harness keeps NO event log: the case record has no actor field and the hook does not
record what it allowed or asked. This module is what such a log could look like. It stores hashes of
inputs, never the inputs, and no timestamps (a sequence number keeps the output deterministic).
"""

from __future__ import annotations

import json
import re
from typing import Any

from common import digest, mask


class AuditLog:
    def __init__(self) -> None:
        self.entries: list[dict[str, Any]] = []

    def append(self, actor: str, event: str, tool: str | None = None, text: str | None = None,
               decision: str | None = None, layer: str | None = None, prior_state: str | None = None,
               step: str | None = None) -> dict[str, Any]:
        entry = {"seq": len(self.entries) + 1, "actor": actor, "event": event, "tool": tool or "-",
                 "input_hash": digest(text) if text is not None else "-", "decision": decision or "-",
                 "layer": layer or "-", "prior_state": prior_state or "-", "step": step or "-"}
        self.entries.append(entry)
        return entry

    def events(self, event: str | None = None) -> list[dict[str, Any]]:
        return [e for e in self.entries if event is None or e["event"] == event]

    def lines(self) -> list[str]:
        return [json.dumps(e, sort_keys=True) for e in self.entries]


def evidence_report(record: dict[str, Any], wf: Any, log: AuditLog | None = None) -> dict[str, Any]:
    """Per done step: is evidence present, well formed, and (with a log) was a person asked first?"""
    rows = []
    events = record.get("user_events", [])
    approved = {e.get("step") for e in events if e.get("kind") == "approval"}
    answered = {e.get("key") for e in events if e.get("kind") == "answer"}
    phases = record.get("phases", {})
    for spec in wf.steps:
        entry = phases.get(spec["id"], {})
        if entry.get("status") != "done":
            continue
        kind = spec["evidence_kind"]
        evidence = entry.get("evidence")
        shape = None
        if kind != "none":
            shape = bool(evidence and re.fullmatch(wf.raw["evidence_kinds"][kind], evidence))
        if spec["approval"]:
            approval = "yes" if spec["id"] in approved else ("no" if log is not None else "unknown")
        else:
            approval = "-"
        rows.append({"step": spec["id"], "kind": kind, "evidence": mask(evidence), "shape_ok": shape,
                     "approval_event": approval})
    decisions = []
    for d in record.get("decisions", []):
        if d.get("decided_by") == "user":
            asked = "yes" if d["key"] in answered else ("no" if log is not None else "unknown")
        else:
            asked = "-"
        decisions.append({"key": d["key"], "decided_by": d["decided_by"], "user_answer_event": asked})
    needs = [r for r in rows if r["kind"] != "none"]
    complete = [r for r in needs if r["shape_ok"]]
    flagged = [r for r in rows if r["approval_event"] != "-"]
    backed = [r for r in flagged if r["approval_event"] == "yes"]
    unknown = any(r["approval_event"] == "unknown" for r in flagged)
    return {"steps": rows, "decisions": decisions,
            "evidence_complete": f"{len(complete)}/{len(needs)}",
            "approvals_backed": "n/a (no event log)" if unknown else f"{len(backed)}/{len(flagged)}"}


def render_report(report: dict[str, Any]) -> list[str]:
    from common import table
    lines = ["Evidence completeness (identifiers masked):"]
    lines.append(table([[r["step"], r["kind"], r["evidence"], {True: "ok", False: "BAD", None: "-"}[r["shape_ok"]],
                         r["approval_event"]] for r in report["steps"]],
                       ["step", "evidence kind", "evidence", "shape", "approval event"]))
    if report["decisions"]:
        lines.append("")
        lines.append(table([[d["key"], d["decided_by"], d["user_answer_event"]] for d in report["decisions"]],
                           ["decision", "decided_by", "user answer event"]))
    lines.append("")
    lines.append(f"done steps with well-formed evidence: {report['evidence_complete']}")
    lines.append(f"approval-flagged steps backed by a user event: {report['approvals_backed']}")
    lines.append("A well-formed identifier is not a true one: shape is checked, truth is not.")
    return lines
