#!/usr/bin/env python3
"""Privacy check: scan TRACKED files for things that must never enter git.

"Tracked" is decided by <workspace>/.demo_gitignore: ignored files (case
folders, dataset contents, reports, .local) are not scanned, because they are
allowed to hold such things locally. Everything else is scanned for:

  uuid            job or request ids (8-4-4-4-12 hex)
  key-like        a long token after key / token / secret and ':' or '='
  ticket-id       ticket-like ids such as ABC-123 (SHA-256, UTF-8 style names are allowed)
  twelve-digit    12-digit numbers (account-id shaped)
  document-value  any line of the local values file (default .local/document_values.txt)

The tool prints file:line and the rule name. It NEVER prints the matched text:
a report that repeats the leak would be a second leak.

Exit codes: 0 PASS, 1 FAIL, 2 bad usage.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import add_workspace_arg, finish, require_workspace, run_main, tracked_files  # noqa: E402

RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("uuid", re.compile(r"(?<![0-9A-Fa-f])[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-"
                        r"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}(?![0-9A-Fa-f])")),
    ("key-like", re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?key|secret|token|key)\b[\"']?\s*[:=]\s*"
                            r"[\"']?[A-Za-z0-9+/_\-=]{20,}")),
    ("ticket-id", re.compile(r"(?<![A-Za-z0-9])[A-Z]{2,6}-\d{2,6}(?![A-Za-z0-9])")),
    ("twelve-digit", re.compile(r"(?<!\d)\d{12}(?!\d)")),
)

# Standard names that look like ticket ids (prefix before the dash).
TICKET_ALLOWLIST = frozenset({"SHA", "UTF", "ISO", "RFC", "AES", "TLS", "SSL", "MD"})

FIXES = {
    "uuid": "remove the id; ids belong in local case files, tracked files keep only counts or hashes",
    "key-like": "remove the secret and rotate it; keep secrets in a local, ignored env file",
    "ticket-id": "remove the ticket id; tracked docs describe the lesson, the ticket stays in the local case",
    "twelve-digit": "remove the number; account-like ids belong in the local profile, not in git",
    "document-value": "remove the value; describe it by field name and count, never by content",
}


def default_values_file(workspace: Path) -> Path:
    """Where the local list of synthetic document values lives."""
    return workspace / ".local" / "document_values.txt"


def load_values(path: Path | None) -> list[str]:
    """Read the local values list (one value per line, '#' comments allowed)."""
    if path is None or not path.is_file():
        return []
    values = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            values.append(line)
    return values


def scan_text(text: str, values: list[str]) -> list[tuple[int, str, int]]:
    """Return (line number, rule, matched length) for every finding, in file order.

    The matched text is deliberately not returned, only its length.
    """
    findings: list[tuple[int, str, int]] = []
    lowered_values = [v.lower() for v in values]
    for lineno, line in enumerate(text.splitlines(), start=1):
        taken: list[tuple[int, int]] = []

        def free(span: tuple[int, int]) -> bool:
            return all(span[1] <= a or span[0] >= b for a, b in taken)

        for rule, pattern in RULES:
            for match in pattern.finditer(line):
                if rule == "ticket-id" and match.group(0).split("-")[0] in TICKET_ALLOWLIST:
                    continue
                if free(match.span()):
                    taken.append(match.span())
                    findings.append((lineno, rule, len(match.group(0))))
        lowered = line.lower()
        for value in lowered_values:
            start = lowered.find(value)
            while start != -1:
                span = (start, start + len(value))
                if free(span):
                    taken.append(span)
                    findings.append((lineno, "document-value", len(value)))
                start = lowered.find(value, start + len(value))
    return sorted(findings, key=lambda f: f[0])


def check(workspace: Path, values_file: Path | None = None) -> tuple[list[str], list[str]]:
    """Return (problem lines, note lines) for the tracked files of a workspace."""
    notes: list[str] = []
    values_path = values_file if values_file is not None else default_values_file(workspace)
    values = load_values(values_path)
    if not values:
        notes.append("[NOTE] no local document values found; the document-value rule was skipped "
                     "(create .local/document_values.txt or pass --values-file)")
    problems: list[str] = []
    for rel in tracked_files(workspace):
        try:
            text = (workspace / rel).read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue  # binary file: out of scope for this demo
        for lineno, rule, length in scan_text(text, values):
            problems.append(f"[PRIVACY] {rel}:{lineno}: rule={rule}: value=[masked, {length} chars]. "
                            f"Fix: {FIXES[rule]}.")
    return problems, notes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 PASS, 1 FAIL, 2 bad usage. "
                                            "Matched values are never printed.")
    add_workspace_arg(parser)
    parser.add_argument("--values-file", type=Path, default=None,
                        help="file with one local document value per line "
                             "(default: <workspace>/.local/document_values.txt)")
    args = parser.parse_args(argv)
    workspace = require_workspace(args.workspace)
    problems, notes = check(workspace, args.values_file)
    for note in notes:
        print(note)
    return finish(problems)


if __name__ == "__main__":
    raise SystemExit(run_main(main))
