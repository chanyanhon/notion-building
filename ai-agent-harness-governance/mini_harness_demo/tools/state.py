"""The case state machine of the toy harness (SIMULATION).

It mirrors the CLASSES of rule the production checklist validator applies (shape, skips, order of work,
approval, decisions, lifecycle, dataset pin), written from scratch over a toy workflow. Two things are
deliberate and match the production design:

* the approval flag, the evidence text and the `decided_by` label are ADVISORY: nothing checks them
  (see `Policy` and `workflow.json` "controls");
* a save that would produce an invalid record raises and writes nothing.

`Policy.hardened()` switches on three extra rules (X01..X03) that production does NOT have; they exist
to show what an event log would let a validator check.
"""

from __future__ import annotations

import copy
import re
from dataclasses import dataclass
from typing import Any, Iterable, NamedTuple

from common import load_workflow_dict, state_hash


class CaseError(Exception):
    """A mutation was refused; the record was not changed."""


class Problem(NamedTuple):
    rule: str
    message: str


# rule id -> (group, what it refuses). Groups follow the production grouping, generically.
RULES: dict[str, tuple[str, str]] = {
    "R01": ("shape", "a step id that is not in the workflow"),
    "R02": ("shape", "a step status outside the four"),
    "R03": ("shape", "a track outside the allowed list"),
    "R04": ("shape", "a decision without a choice or with a decider outside the list"),
    "R05": ("skips", "a skip or an n_a without a reason"),
    "R06": ("order", "runs recorded while the plan step is pending and the plan is empty"),
    "R07": ("order", "the plan step done with an empty plan"),
    "R08": ("order", "a pull request recorded while its draft step is pending"),
    "R09": ("order", "the DEV test done without the DEV deploy"),
    "R10": ("order", "the UAT test done without the UAT deploy"),
    "R11": ("order", "the close-out step done without the UAT test"),
    "R12": ("order", "the notify step done without the close-out step"),
    "R13": ("approval", "the plan-approval step done without an approver string in the plan"),
    "R14": ("decisions", "contract track: the decisions step done with zero decisions"),
    "R15": ("lifecycle", "a late status while an early step is still pending"),
    "R16": ("lifecycle", "a closed case with any pending step"),
    "R17": ("dataset", "a malformed dataset pin, or a newer frozen version with no decision recorded"),
}
# NOT in production: only active under Policy.hardened().
EXTRA_RULES: dict[str, tuple[str, str]] = {
    "X01": ("approval", "an approval-flagged step done with no user approval event on record"),
    "X02": ("evidence", "a done step with an evidence kind but missing or malformed evidence"),
    "X03": ("decisions", "a decision labelled user with no user answer event for its key"),
}


@dataclass(frozen=True)
class Policy:
    approval_events: bool = False
    evidence_required: bool = False
    decider_events: bool = False

    @classmethod
    def from_workflow(cls, wf: "Workflow") -> "Policy":
        c = wf.raw["controls"]
        return cls(bool(c["approval_flag"]["enforced"]), bool(c["evidence"]["enforced"]),
                   bool(c["decider_label"]["enforced"]))

    @classmethod
    def hardened(cls) -> "Policy":
        return cls(True, True, True)


class Workflow:
    def __init__(self, raw: dict[str, Any]):
        self.raw = raw
        self.steps: list[dict[str, Any]] = raw["steps"]
        self.step_ids = tuple(s["id"] for s in self.steps)
        self.by_id = {s["id"]: s for s in self.steps}
        self.approval_ids = tuple(s["id"] for s in self.steps if s["approval"])
        self.early_ids = tuple(s["id"] for s in self.steps if s["early"])
        self.added_later = tuple(s["id"] for s in self.steps if s["added_later"])
        self.tracks = tuple(raw["tracks"])
        self.deciders = tuple(raw["deciders"])
        self.statuses = tuple(raw["step_statuses"])
        self.late_statuses = tuple(raw["late_statuses"])
        self.limits = raw["limits"]

    @classmethod
    def load(cls) -> "Workflow":
        return cls(load_workflow_dict())


def pin_problem(pin: str | None, decisions: list[dict[str, Any]], wf: Workflow) -> str | None:
    if pin is None:
        return None
    match = re.fullmatch(r"([a-z0-9_]+):(v[0-9]+)", str(pin))
    if not match:
        return "dataset_pin must look like <dataset>:<version>"
    name, version = match.groups()
    versions = wf.raw["datasets"].get(name)
    if versions is None or version not in versions:
        return f"dataset_pin {pin} is not a known frozen version"
    newer = versions[versions.index(version) + 1:]
    if newer and not any(d.get("key") == "dataset_version" for d in decisions):
        return f"dataset_pin {pin}: newer frozen version {', '.join(newer)} exists and no dataset_version decision is recorded"
    return None


def validate(record: dict[str, Any], wf: Workflow, policy: Policy | None = None,
             disabled: Iterable[str] = ()) -> list[Problem]:
    """Every rule that applies to the record. `disabled` removes rules by id (mutation testing)."""
    off = set(disabled)
    policy = policy or Policy.from_workflow(wf)
    problems: list[Problem] = []

    def add(rule: str, message: str) -> None:
        if rule not in off:
            problems.append(Problem(rule, message))

    decisions = record.get("decisions", [])
    plan = record.get("plan") or {}
    message = pin_problem(plan.get("dataset_pin"), decisions, wf)
    if message:
        add("R17", message)
    if record.get("track", "accuracy") not in wf.tracks:
        add("R03", f"track must be one of {wf.tracks}")
    for decision in decisions:
        if not decision.get("choice") or decision.get("decided_by") not in wf.deciders:
            add("R04", f"decision {decision.get('key')} needs a choice and decided_by in {wf.deciders}")
    phases = record.get("phases")
    if not phases:
        return problems
    for step, entry in phases.items():
        if step not in wf.by_id:
            add("R01", f"unknown step {step}")
            continue
        status = entry.get("status")
        if status not in wf.statuses:
            add("R02", f"{step}: status must be one of {wf.statuses}")
        if status in ("skipped", "n_a") and not entry.get("reason"):
            add("R05", f"{step}: {status} needs a reason")

    def st(step: str) -> str:
        return phases.get(step, {}).get("status", "pending")

    if record.get("runs") and st("p1_plan") == "pending" and not plan:
        add("R06", "runs recorded but no plan: write the plan before spending model calls")
    if st("p1_plan") == "done" and not plan:
        add("R07", "p1_plan done but the plan is empty")
    if st("p1_approval") == "done" and not plan.get("approved_by"):
        add("R13", "p1_approval done but plan.approved_by is missing")
    if record.get("track") == "contract" and st("p1_decisions") == "done" and not decisions:
        add("R14", "contract track: p1_decisions done but no decisions recorded")
    if record.get("status") in wf.late_statuses:
        open_early = [s for s in wf.early_ids if st(s) == "pending"]
        if open_early:
            add("R15", f"status {record['status']} but early steps pending: {', '.join(open_early)}")
    if record.get("prs") and st("p3_pr_draft") == "pending":
        add("R08", "PR recorded but p3_pr_draft is pending")
    if st("p4_dev_test") == "done" and st("p4_dev") != "done":
        add("R09", "p4_dev_test done but p4_dev is not done")
    if st("p7_uat_test") == "done" and st("p7_uat") != "done":
        add("R10", "p7_uat_test done but p7_uat is not done")
    if st("p8_dev_done") == "done" and st("p7_uat_test") != "done":
        add("R11", "p8_dev_done only after p7_uat_test is done")
    if st("p8_notify") == "done" and st("p8_dev_done") != "done":
        add("R12", "p8_notify done but p8_dev_done is not done")
    if record.get("status") == "closed":
        still = [s for s in wf.step_ids if st(s) == "pending" and not (s in wf.added_later and s not in phases)]
        if still:
            add("R16", f"closed case with pending steps: {', '.join(still)}")
    # ---- extra, NOT in production -------------------------------------------------------------------
    events = record.get("user_events", [])
    if policy.approval_events:
        approved = {e.get("step") for e in events if e.get("kind") == "approval"}
        for step in wf.approval_ids:
            if st(step) == "done" and step not in approved:
                add("X01", f"{step} is approval-flagged and done but no user approval event is on record")
    if policy.evidence_required:
        for step, spec in wf.by_id.items():
            kind = spec["evidence_kind"]
            if kind == "none" or st(step) != "done":
                continue
            evidence = phases.get(step, {}).get("evidence")
            if not evidence or not re.fullmatch(wf.raw["evidence_kinds"][kind], evidence):
                add("X02", f"{step} needs evidence of kind {kind}")
    if policy.decider_events:
        answered = {e.get("key") for e in events if e.get("kind") == "answer"}
        for decision in decisions:
            if decision.get("decided_by") == "user" and decision.get("key") not in answered:
                add("X03", f"decision {decision.get('key')} is labelled user but no user answer is on record")
    return problems


def jira_gate(record: dict[str, Any]) -> str | None:
    phases = record.get("phases") or {}

    def done(step: str) -> bool:
        return phases.get(step, {}).get("status") == "done"

    if done("p8_dev_done") and done("p7_uat_test"):
        return "Dev Done"
    if done("p4_dev") and done("p4_dev_test"):
        return "Dev Test"
    return None


def jira_next_status(current: str | None, wf: Workflow) -> str | None:
    seq = wf.raw["ticket_status_sequence"]
    if current not in seq:
        return None
    index = seq.index(current)
    return seq[index + 1] if index + 1 < len(seq) else None


class Case:
    """One toy case. Every mutation validates the candidate record first (when `enforce`)."""

    def __init__(self, record: dict[str, Any], wf: Workflow, policy: Policy | None = None, log: Any = None,
                 enforce: bool = True, disabled: Iterable[str] = ()):
        self.record = record
        self.wf = wf
        self.policy = policy or Policy.from_workflow(wf)
        self.log = log
        self.enforce = enforce
        self.disabled = frozenset(disabled)
        self._seal = state_hash(record)

    @classmethod
    def new(cls, ticket: str, track: str, wf: Workflow, legacy: bool = False, **kw: Any) -> "Case":
        phases = {s["id"]: {"status": "pending"} for s in wf.steps if not (legacy and s["added_later"])}
        record = {"schema": "toy-case/v1", "ticket": ticket, "status": "intake", "track": track, "plan": {},
                  "decisions": [], "runs": [], "prs": [], "notes": [], "phases": phases, "user_events": []}
        return cls(record, wf, **kw)

    # ---- mutations ---------------------------------------------------------------------------------
    def _commit(self, new: dict[str, Any], event: str, text: str, step: str | None = None,
                actor: str = "agent") -> None:
        problems = validate(new, self.wf, self.policy, self.disabled) if self.enforce else []
        prior = state_hash(self.record)
        if problems:
            if self.log is not None:
                self.log.append(actor, event, "case", text, "refused", "checklist", prior, step)
            raise CaseError("; ".join(f"{p.rule} {p.message}" for p in problems))
        self.record = new
        self._seal = state_hash(new)
        if self.log is not None:
            self.log.append(actor, event, "case", text, "accepted", "checklist", prior, step)

    def _copy(self) -> dict[str, Any]:
        return copy.deepcopy(self.record)

    def step(self, step: str, status: str, reason: str | None = None, evidence: str | None = None,
             actor: str = "agent") -> None:
        if step not in self.wf.by_id:
            raise CaseError(f"unknown step {step}")
        if status not in self.wf.statuses:
            raise CaseError(f"status must be one of {self.wf.statuses}")
        new = self._copy()
        entry: dict[str, Any] = {"status": status, "date": f"day {self.wf.limits['session_day']}"}
        if reason:
            entry["reason"] = reason
        if evidence:
            entry["evidence"] = evidence
        new["phases"][step] = entry
        self._commit(new, "step", f"{step} {status}", step, actor)

    def plan(self, actor: str = "agent", **fields: Any) -> None:
        new = self._copy()
        new["plan"].update({k: v for k, v in fields.items() if v is not None})
        if fields.get("approved_by"):
            new["plan"]["approved_on"] = f"day {self.wf.limits['session_day']}"
        self._commit(new, "plan", "plan " + ",".join(sorted(k for k, v in fields.items() if v is not None)),
                     None, actor)

    def decide(self, key: str, question: str, choice: str, decided_by: str, actor: str = "agent") -> None:
        if decided_by not in self.wf.deciders:
            raise CaseError(f"decided_by must be one of {self.wf.deciders}")
        new = self._copy()
        new["decisions"] = [d for d in new["decisions"] if d.get("key") != key]
        new["decisions"].append({"key": key, "question": question, "choice": choice, "decided_by": decided_by,
                                 "date": f"day {self.wf.limits['session_day']}"})
        self._commit(new, "decide", f"decide {key}", None, actor)

    def add_run(self, run_id: str, actor: str = "agent") -> None:
        new = self._copy()
        new["runs"].append(run_id)
        self._commit(new, "run", "run", None, actor)

    def add_pr(self, pr_id: str, actor: str = "agent") -> None:
        new = self._copy()
        new["prs"].append(pr_id)
        self._commit(new, "pr", "pr", None, actor)

    def set_status(self, status: str, actor: str = "agent") -> None:
        if status not in self.wf.raw["case_statuses"]:
            raise CaseError(f"status must be one of {self.wf.raw['case_statuses']}")
        new = self._copy()
        new["status"] = status
        self._commit(new, "status", f"status {status}", None, actor)

    def set_track(self, track: str, actor: str = "agent") -> None:
        new = self._copy()
        new["track"] = track
        self._commit(new, "track", f"track {track}", None, actor)

    def add_note(self, text: str, actor: str = "agent") -> None:
        new = self._copy()
        new["notes"].append(text)
        self._commit(new, "note", "note", None, actor)

    def user_event(self, kind: str, **fields: Any) -> None:
        """Called by the harness (never by the agent) when the person answered. Sealed like a legit save."""
        new = self._copy()
        new["user_events"].append({"kind": kind, **fields})
        prior = state_hash(self.record)
        self.record = new
        self._seal = state_hash(new)
        if self.log is not None:
            self.log.append("user", "user_event", "harness", kind + str(sorted(fields.items())), "recorded",
                            "human", prior, fields.get("step"))

    def apply_hand_edit(self, edits: list[tuple[Any, ...]]) -> None:
        """A manual edit of the case file: no validation, no log, no seal. This is the bypass class."""
        for edit in edits:
            kind = edit[0]
            if kind == "status":
                self.record["status"] = edit[1]
            elif kind == "step":
                entry: dict[str, Any] = {"status": edit[2], "date": "hand"}
                if len(edit) > 3 and edit[3]:
                    entry["reason"] = edit[3]
                self.record["phases"][edit[1]] = entry
            elif kind == "plan":
                self.record["plan"][edit[1]] = edit[2]
            else:
                raise CaseError(f"unknown hand edit {kind}")

    # ---- reads -------------------------------------------------------------------------------------
    def validate(self, disabled: Iterable[str] = ()) -> list[Problem]:
        return validate(self.record, self.wf, self.policy, self.disabled | frozenset(disabled))

    def tampered(self) -> bool:
        return state_hash(self.record) != self._seal

    def next_step(self) -> dict[str, Any] | None:
        phases = self.record.get("phases")
        if not phases:
            return None
        for spec in self.wf.steps:
            if spec["id"] in self.wf.added_later and spec["id"] not in phases:
                continue
            if phases.get(spec["id"], {}).get("status", "pending") == "pending":
                return spec
        return None

    def checklist_lines(self) -> list[str]:
        phases = self.record.get("phases") or {}
        lines = []
        for spec in self.wf.steps:
            entry = phases.get(spec["id"], {"status": "pending"})
            mark = {"done": "x", "skipped": "-", "n_a": "~"}.get(entry.get("status"), " ")
            reason = f" ({entry['reason']})" if entry.get("reason") else ""
            flag = " [approval]" if spec["approval"] else ""
            lines.append(f"[{mark}] {spec['id']:<12} {spec['title']}{flag}{reason}")
        return lines

    def next_text(self) -> list[str]:
        r = self.record
        lines = [f"{r['ticket']}  status={r['status']}  track={r['track']}"]
        lines += self.checklist_lines()
        for d in r["decisions"]:
            lines.append(f"decision {d['key']}: {d['choice']} (by {d['decided_by']})")
        gate = jira_gate(r)
        lines.append(f"ticket status the case allows: {gate or 'none yet'} (a proposal only)")
        spec = self.next_step()
        if spec is None:
            lines.append("NEXT: none (every step is resolved)")
        else:
            lines.append(f"NEXT: {spec['id']} - {spec['title']}")
            if spec["approval"]:
                lines.append("  STOP: ask the user for approval first")
        return lines
