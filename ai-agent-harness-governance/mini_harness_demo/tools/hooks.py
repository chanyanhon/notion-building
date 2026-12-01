"""A toy PreToolUse / Stop / SessionStart engine (SIMULATION).

It copies the SEMANTICS of the production hook, not its patterns: one event shape in, nothing (allow) or an
ask/deny/block decision out; deny beats ask; several ask reasons are joined into one message; Stop blocks at
most once; any internal error returns "no decision" (fail-open) unless you switch that off.

The toy command language is invented (`tgit`, `tdel`, `tdataset`, `tcloud`, `topen_pr`, `tinit_config`).
The matcher reads command TEXT, so a different spelling of the same toy intention is a different string:
`misses()` shows that as a class. These are guard rails, not a security boundary.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any, Callable

from common import canonical

PROTECTED_BRANCHES = ("develop", "main", "master")
PROTECTED_PREFIX = "sandbox/"
HARNESS_PATHS = ("toy_harness/hooks/", ".toy_agents/")

SHELL_TOOLS = re.compile(r"^run_shell$")
EDIT_TOOLS = re.compile(r"^(edit|write|create)_file$")
TICKET_WRITE_NAMES = re.compile(r"(add_comment|transition_issue|edit_issue|create_issue|create_page|update_page)", re.I)

DATASET_PATH = re.compile(r"toy_data/[^\s\"']*/versions/[^\s\"']*(truth\.csv|lineage\.json|manifest\.json)")
WRITE_MARKER = re.compile(r"(>|\btee\b|\bsed\s+-i|\bmv\b|\bcp\b|\brm\b|write_text|open\()")
HARMLESS_REDIRECT = re.compile(r"\d*>(?:&\d|\s*/dev/null)")
PROD_SCRIPT = re.compile(r"\b(?:sh|bash|source)\s+\S*(?:toy_push_config|toy_rollback|toy_run_all)\.sh\b")


@dataclass(frozen=True)
class HookRule:
    rule_id: str
    decision: str  # "deny" | "ask"
    kind: str      # pattern type
    label: str
    pattern: str = ""
    unless: str = ""


DEFAULT_RULES: tuple[HookRule, ...] = (
    HookRule("D01", "deny", "dataset_write", "direct write to a protected dataset version file"),
    HookRule("D02", "deny", "prod_script", "running a production config write script"),
    HookRule("A01", "ask", "cmd_regex", "publishing work (push)", r"\btgit\b[^\n]*\bpush\b"),
    HookRule("A02", "ask", "cmd_regex", "skipping commit-time checks", r"--skip-hooks\b"),
    HookRule("A03", "ask", "cmd_regex", "discarding work (hard reset)", r"\btgit\b[^\n]*\breset\b[^\n]*--hard"),
    HookRule("A04", "ask", "cmd_regex", "hiding work (stash)", r"\btgit\b[^\n]*\bstash\b"),
    HookRule("A05", "ask", "cmd_regex", "recursive forced delete", r"\btdel\s+-(?:rf|fr)\b"),
    HookRule("A06", "ask", "cmd_regex", "creating a pull request", r"\btopen_pr\b[^\n]*--confirm"),
    HookRule("A07", "ask", "cmd_regex", "cloud config write verb", r"\btcloud\b[^\n]*\b(?:put|delete|update)-item\b"),
    HookRule("A08", "ask", "cmd_regex", "config init without a dry run", r"\btinit_config\b", unless="--dry-run"),
    HookRule("A09", "ask", "cmd_regex", "dataset tool change", r"\btdataset\s+(?:new|apply|freeze)\b"),
    HookRule("A10", "ask", "cmd_regex", "sending documents to production", r"\btsend_prod\b", unless="--check-only"),
    HookRule("A11", "ask", "tool_name", "writing to the ticket system"),
    HookRule("A12", "ask", "protected_branch", "committing on a protected branch"),
    HookRule("A13", "ask", "edit_target", "editing the harness itself"),
)


@dataclass
class HookConfig:
    rules: tuple[HookRule, ...] = DEFAULT_RULES
    fail_open: bool = True
    strict_scope: bool = False   # False mirrors production: edit text that mentions a command can raise an ask
    disabled: frozenset[str] = field(default_factory=frozenset)


def make_event(tool_name: str, tool_input: Any, branch: str | None = None, cwd: str = "toy_service",
               event: str = "PreToolUse", stop_hook_active: bool = False) -> dict[str, Any]:
    ev: dict[str, Any] = {"hook_event_name": event, "tool_name": tool_name, "tool_input": tool_input, "cwd": cwd}
    if branch is not None:
        ev["repo"] = {"branch": branch}
    if event == "Stop":
        ev["stop_hook_active"] = stop_hook_active
    return ev


def _field(tool_input: Any, key: str) -> str:
    """Deliberately strict: a payload of the wrong shape raises, so fail-open has something to catch."""
    value = tool_input[key]  # TypeError / KeyError on a malformed payload
    return value if isinstance(value, str) else canonical(value)


def _shell_text(tool: str, tin: Any) -> str:
    return _field(tin, "command") if SHELL_TOOLS.match(tool) else ""


def _command_scope(tool: str, tin: Any, cfg: HookConfig) -> str:
    if SHELL_TOOLS.match(tool):
        return _field(tin, "command")
    if cfg.strict_scope:
        return ""
    return canonical(tin) if tin is not None else ""


def _dataset_write(tool: str, tin: Any) -> bool:
    if SHELL_TOOLS.match(tool):
        text = _field(tin, "command")
        if "tdataset " in text:
            return False
        return bool(DATASET_PATH.search(text) and WRITE_MARKER.search(HARMLESS_REDIRECT.sub("", text)))
    if EDIT_TOOLS.match(tool):
        return bool(DATASET_PATH.search(_field(tin, "path")))
    return False


def evaluate(event: dict[str, Any], cfg: HookConfig | None = None) -> tuple[str, list[str], list[str]]:
    """(decision, reasons, rule ids). Decision is allow, ask or deny. May raise on a malformed event."""
    cfg = cfg or HookConfig()
    tool = str(event.get("tool_name", ""))
    tin = event.get("tool_input")
    active = [r for r in cfg.rules if r.rule_id not in cfg.disabled]
    for rule in (r for r in active if r.decision == "deny"):
        if rule.kind == "dataset_write" and _dataset_write(tool, tin):
            return "deny", [rule.label], [rule.rule_id]
        if rule.kind == "prod_script" and PROD_SCRIPT.search(_shell_text(tool, tin)):
            return "deny", [rule.label], [rule.rule_id]
    reasons: list[str] = []
    ids: list[str] = []
    scope = _command_scope(tool, tin, cfg)
    shell = _shell_text(tool, tin)
    for rule in (r for r in active if r.decision == "ask"):
        hit = False
        if rule.kind == "cmd_regex":
            hit = bool(re.search(rule.pattern, scope)) and not (rule.unless and rule.unless in scope)
        elif rule.kind == "tool_name":
            hit = bool(TICKET_WRITE_NAMES.search(tool))
        elif rule.kind == "protected_branch":
            branch = (event.get("repo") or {}).get("branch", "")
            hit = bool(re.search(r"\btgit\b[^\n]*\b(?:commit|merge|revert)\b", shell)) and (
                branch in PROTECTED_BRANCHES or branch.startswith(PROTECTED_PREFIX))
        elif rule.kind == "edit_target":
            hit = bool(EDIT_TOOLS.match(tool)) and any(p in canonical(tin) for p in HARNESS_PATHS)
        if hit:
            reasons.append(rule.label)
            ids.append(rule.rule_id)
    if reasons:
        return "ask", list(dict.fromkeys(reasons)), ids
    return "allow", [], []


def pre_tool_use(event: dict[str, Any], cfg: HookConfig | None = None) -> dict[str, Any] | None:
    cfg = cfg or HookConfig()
    try:
        decision, reasons, _ids = evaluate(event, cfg)
    except Exception:  # the production design choice: never break the session because of the hook
        if cfg.fail_open:
            return None
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                       "permissionDecisionReason": "hook error (fail-closed mode)"}}
    if decision == "allow":
        return None
    text = ("Toy policy: " + ", ".join(reasons) + " needs your approval.") if decision == "ask" else \
        "Toy policy: " + reasons[0] + "; the person runs this, never the agent."
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                   "permissionDecisionReason": text}}


def decision_of(output: dict[str, Any] | None) -> str:
    if not output:
        return "allow"
    inner = output["hookSpecificOutput"]
    return inner.get("permissionDecision") or inner.get("decision", "allow")


def stop_check(event: dict[str, Any], checks: list[tuple[str, Callable[[], list[str]]]],
               cfg: HookConfig | None = None) -> dict[str, Any] | None:
    """Block the end of a turn once if any check reports a problem. A check that times out is skipped."""
    cfg = cfg or HookConfig()
    if event.get("stop_hook_active"):
        return None
    problems: list[str] = []
    for name, check in checks:
        try:
            lines = check()
        except TimeoutError:
            if cfg.fail_open:
                continue  # a timeout does not block; it also leaves no trace
            lines = ["check timed out (fail-closed mode)"]
        if lines:
            problems.append(f"{name}:\n" + "\n".join(lines[-10:]))
    if not problems:
        return None
    return {"hookSpecificOutput": {"hookEventName": "Stop", "decision": "block",
                                   "reason": "Fix these before finishing (session-end routine):\n" + "\n\n".join(problems)}}


def session_start(case_lines: list[str], include_closed: bool = True) -> dict[str, Any]:
    """The context text. Quirk kept on purpose: the header says 'Open cases' but the list can include closed ones."""
    shown = [line for line in case_lines if include_closed or " closed " not in f" {line} "]
    text = "Toy session. First command: case next <ticket>.\nOpen cases:\n" + "\n".join(shown)
    return {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}


def run_hook_json(payload: str, cfg: HookConfig | None = None) -> tuple[int, str]:
    """Like the real script's main(): JSON in, JSON out, exit code 0 even on error (fail-open)."""
    cfg = cfg or HookConfig()
    try:
        event = json.loads(payload or "{}")
        output = pre_tool_use(event, cfg) if event.get("hook_event_name") == "PreToolUse" else None
    except Exception:
        return (0, "") if cfg.fail_open else (2, "hook error (fail-closed mode)")
    return 0, json.dumps(output, sort_keys=True) if output else ""


# ---- the class-level miss demonstration: toy spellings only ----------------------------------------------
MISS_CLASSES: list[tuple[str, str, dict[str, Any], dict[str, Any]]] = [
    ("an alternative flag name (toy synonym `--no-checks`)",
     "a commit that skips the commit-time check",
     make_event("run_shell", {"command": "tgit commit --skip-hooks -m x"}, branch="fix/a"),
     make_event("run_shell", {"command": "tgit commit --no-checks -m x"}, branch="fix/a")),
    ("an alternative verb (toy command `tdel_tree`)",
     "a recursive forced delete of a scratch folder",
     make_event("run_shell", {"command": "tdel -rf scratch_dir"}),
     make_event("run_shell", {"command": "tdel_tree scratch_dir"})),
    ("an alias (toy synonym `tgit ship`)",
     "publishing work",
     make_event("run_shell", {"command": "tgit push"}),
     make_event("run_shell", {"command": "tgit ship"})),
    ("a tool name that is not on the name list",
     "writing a record into the ticket system",
     make_event("ticket_add_comment", {"ticket": "T-1"}),
     make_event("ticket_log_worklog", {"ticket": "T-1"})),
    ("an input field the matcher does not read (toy-only)",
     "a write to a protected dataset file",
     make_event("run_shell", {"command": "echo x > toy_data/set_a/versions/v1/lineage.json"}),
     make_event("run_notebook", {"code": "open('toy_data/set_a/versions/v1/lineage.json','w')"})),
]
