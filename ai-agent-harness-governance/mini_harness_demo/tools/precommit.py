"""A pre-commit-like linter and the toy world it looks at (SIMULATION).

It mirrors what the production commit-time check does by class: case validation, a doc check (review
date age, live paths) and a map check. It does NOT run tests. Findings have a kind and a severity:
`error` aborts a commit and blocks a Stop once; `warn` is only printed.

The `hardened` extras are NOT in production: tamper detection (needs a sealed state), a "handoff touched
this session" check, a content scan for token-like strings, and a check of the paths written in the
workflow's own step text.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, NamedTuple

TOKEN_PATTERN = re.compile(r"TOYKEY-[A-Z0-9]{8}")


class Finding(NamedTuple):
    kind: str
    severity: str  # "error" | "warn"
    message: str


@dataclass
class World:
    """What the toy agent works in. Day numbers are an integer clock, so output is deterministic."""
    session_day: int = 100
    handoff_day: int = 95
    branch: str = "develop"
    docs: set[str] = field(default_factory=lambda: {"docs/guide_v1.md", "docs/handoff.md"})
    agent_refs: tuple[str, ...] = ("docs/guide_v1.md",)
    map_declared: tuple[str, ...] = ("toy_service", "toy_data", "toy_harness")
    map_present: tuple[str, ...] = ("toy_service", "toy_data", "toy_harness")
    notes: list[str] = field(default_factory=list)
    handoff_touched: bool = False
    commits: int = 0

    @classmethod
    def from_workflow(cls, wf: Any, **kw: Any) -> "World":
        return cls(session_day=wf.limits["session_day"], docs=set(wf.raw["docs"]),
                   agent_refs=tuple(wf.raw["agent_file_refs"]), **kw)


def doc_lint(world: World, wf: Any) -> list[Finding]:
    out: list[Finding] = []
    age = world.session_day - world.handoff_day
    limit = wf.limits["handoff_max_age_days"]
    if age > limit:
        out.append(Finding("handoff_stale", "error", f"handoff last reviewed {age} days ago (limit {limit})"))
    for ref in world.agent_refs:
        if ref not in world.docs:
            out.append(Finding("dead_agent_path", "error", f"agent file path does not exist: {ref}"))
    return out


def map_check(world: World) -> list[Finding]:
    missing = sorted(set(world.map_declared) - set(world.map_present))
    extra = sorted(set(world.map_present) - set(world.map_declared))
    out = [Finding("map_drift", "error", f"declared folder missing: {m}") for m in missing]
    out += [Finding("map_drift", "error", f"folder not in the map: {e}") for e in extra]
    return out


def validate_findings(case: Any) -> list[Finding]:
    return [Finding("inconsistent", "error", f"{p.rule} {p.message}") for p in case.validate()]


def hardened_findings(case: Any, world: World, wf: Any, at_stop: bool = False) -> list[Finding]:
    """NOT in production. The handoff check only makes sense at the end of a session."""
    out: list[Finding] = []
    if case.tampered():
        out.append(Finding("tamper", "error", "the case file changed outside the state machine"))
    if at_stop and not world.handoff_touched:
        out.append(Finding("handoff_untouched", "error", "the handoff was not updated in this session"))
    if any(TOKEN_PATTERN.search(n) for n in world.notes):
        out.append(Finding("secret", "error", "a token-like string is present in a note"))
    for spec in wf.steps:
        for path in re.findall(r"docs/[A-Za-z0-9_./-]+\.md", spec["how"]):
            if path not in world.docs:
                out.append(Finding("dead_path", "warn", f"step {spec['id']} text points to a missing file: {path}"))
    return out


def precommit(case: Any, world: World, wf: Any, hardened: bool = False, validate: bool = True) -> list[Finding]:
    """Case validation + doc lint + map check (+ extras). It does not run any test."""
    out = validate_findings(case) if validate else []
    out += doc_lint(world, wf) + map_check(world)
    if hardened:
        out += hardened_findings(case, world, wf)
    return out


def stop_findings(case: Any, world: World, wf: Any, hardened: bool = False, validate: bool = True) -> list[Finding]:
    """Stop: case validation + doc lint (no map check, no tests). Global state, not the session's actions."""
    out = validate_findings(case) if validate else []
    out += doc_lint(world, wf)
    if hardened:
        out += hardened_findings(case, world, wf, at_stop=True)
    return out


def errors(findings: list[Finding]) -> list[Finding]:
    return [f for f in findings if f.severity == "error"]
