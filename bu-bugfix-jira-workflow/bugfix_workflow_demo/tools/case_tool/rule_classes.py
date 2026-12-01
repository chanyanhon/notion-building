"""Names for the classes of validate messages, so rules can be counted, listed and compared with the real code.

A rule CLASS is a short stable id. The demo and the real validator word most messages the same way; this table
maps a message to its class by a pattern. Rules that make one step depend on another get the class
`requires:<step>><prerequisite>` (read it as: <step> needs <prerequisite>). SIMULATION: the patterns are written
for the demo and the wording of the real messages at the time of writing; the parity check reports a message
that matches no class as `?`.
"""

from __future__ import annotations

import re

# (class id, level, pattern, meaning). Order matters: the first pattern that matches wins.
CLASSES: tuple[tuple[str, str, str, str], ...] = (
    ("pin_malformed", "plan", r"dataset_version must look like", "the pinned dataset version is not <dataset>:<version>"),
    ("pin_newer_exists", "plan", r"^plan pins .* but newer frozen", "an older frozen version is pinned and no decision names why"),
    ("schema", "record", r"^schema must be", "wrong record schema"),
    ("missing_field", "record", r"^missing ", "ticket, project, tracker key or created date missing"),
    ("ticket_prefix", "record", r"ticket does not start with jira_project key", "ticket id does not start with the project's tracker key"),
    ("expected_status", "record", r"^expected_value_status must be", "unknown confirmation level"),
    ("feeding_status", "record", r"^dataset_feeding\.status must be", "unknown dataset-feeding status"),
    ("root_cause", "record", r"^root_cause must be", "root cause not in the workflow list"),
    ("case_status", "record", r"^status must be one of", "case status not in the workflow list"),
    ("feeding_unconfirmed", "record", r"only BU-confirmed or owner-confirmed", "a dataset candidate needs confirmed ground truth"),
    ("regression_unconfirmed", "record", r"^regression_pack requires", "a regression-pack case needs confirmed ground truth"),
    ("artifact_in_git", "record", r"^artifact must not be tracked", "evidence files must stay out of git"),
    ("artifact_hash", "record", r"^artifact without sha256", "every artifact carries a SHA-256"),
    ("track", "checklist", r"^track must be one of", "track not in the workflow list"),
    ("decision", "checklist", r"^decision .* needs a choice and decided_by", "a decision needs a choice and a valid decider"),
    ("unknown_step", "checklist", r"^unknown phase step", "a step id that is not in the workflow"),
    ("step_status", "checklist", r"^\S+: status must be one of", "step status not pending, done, skipped or n_a"),
    ("needs_reason", "checklist", r"^\S+: (skipped|n_a) needs a reason", "a skipped or n_a step needs a reason"),
    ("runs_no_plan", "checklist", r"recorded but no plan \(", "runs recorded before any plan"),
    ("plan_empty", "checklist", r" done but plan is empty", "the plan step is done and the plan is empty"),
    ("approval_no_approver", "checklist", r"done but plan\.approved_by is missing", "the approval step is done and nobody is named"),
    ("contract_no_decisions", "checklist", r"^contract track: \S+ done but no decisions recorded", "the contract track needs recorded decisions"),
    ("late_early_pending", "checklist", r"intake/plan steps still pending", "a late status needs the early steps resolved"),
    ("pr_no_draft", "checklist", r"^PR recorded but \S+ is pending", "a PR is recorded but its draft step is pending"),
    ("closed_pending", "checklist", r"^closed case with pending steps", "a closed case has pending steps"),
)

_REQUIRES = (
    re.compile(r"^(?P<a>\w+) done but (?P<b>\w+)(?: \(.*\))? is not done"),
    re.compile(r"^(?P<a>\w+): Jira 'Dev Done' is only allowed after (?P<b>\w+) is done"),
)

LEVELS = ("record", "plan", "checklist")


def classify_message(message: str) -> str:
    for rule_id, _level, pattern, _meaning in CLASSES:
        if re.search(pattern, message):
            return rule_id
    for pattern in _REQUIRES:
        found = pattern.match(message)
        if found:
            return f"requires:{found.group('a')}>{found.group('b')}"
    return "?"


def classify(messages: list[str]) -> set[str]:
    return {classify_message(message) for message in messages}
