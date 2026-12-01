"""Shared helpers for the artifact map demo tools.

Python standard library only. No network access. All data is synthetic.

Output convention (same as the other demos in this series):
  * one line per problem, starting with a bracketed tag such as ``[CHANGED]``;
  * the last line is the status word (``PASS``, ``FAIL`` or ``BLOCKED``);
  * exit code 0 = pass, 1 = a rule failed, 2 = bad usage or unreadable input.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
DEMO_ROOT = TOOLS_DIR.parent
DEFAULT_WORKSPACE = DEMO_ROOT / "demo_workspace"

MAP_FILE = ".workspace-map.json"
IGNORE_FILE = ".demo_gitignore"

# Never listed, never scanned (editor and OS noise, like a global gitignore).
ALWAYS_SKIP = frozenset({".DS_Store", "__pycache__", ".git"})

# Derived copies: (original folder, mirror folder), both relative to the workspace.
MIRROR_PAIRS = (
    ("service_layer/profiles", "experiment_layer/config/profiles"),
    ("service_layer/feature_configs", "experiment_layer/config/feature_configs"),
)


class UsageError(Exception):
    """Raised for bad usage or unreadable input; the tool exits with code 2."""


# --------------------------------------------------------------------------
# Hashing and JSON
# --------------------------------------------------------------------------

def sha256_file(path: Path) -> str:
    """Return the hex SHA-256 of a file's bytes."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def short(digest: str) -> str:
    """First 12 hex characters, enough to compare by eye in a message."""
    return digest[:12]


def load_json(path: Path):
    """Load a JSON file or raise UsageError with the file name."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise UsageError(f"file not found: {path.name}") from None
    except json.JSONDecodeError as exc:
        raise UsageError(f"{path.name} is not valid JSON: {exc.msg} (line {exc.lineno})") from None


def write_json(path: Path, data) -> None:
    """Write JSON with two-space indent and a trailing newline."""
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# Command line helpers
# --------------------------------------------------------------------------

def parse_iso_date(text: str) -> date:
    """argparse type for YYYY-MM-DD dates."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        raise argparse.ArgumentTypeError(f"expected YYYY-MM-DD, got {text!r}")
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from None


def date_or_none(value) -> date | None:
    """Parse a date found in data; return None when it is not a valid date."""
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def add_workspace_arg(parser: argparse.ArgumentParser) -> None:
    """Add --workspace (default: the bundled demo_workspace)."""
    parser.add_argument(
        "--workspace", type=Path, default=DEFAULT_WORKSPACE,
        help="workspace folder to check (default: demo_workspace next to tools/)")


def add_today_arg(parser: argparse.ArgumentParser) -> None:
    """Add --today so age checks are reproducible."""
    parser.add_argument(
        "--today", type=parse_iso_date, default=None, metavar="YYYY-MM-DD",
        help="reference date for age checks (default: the real date; "
             "pass a fixed date for reproducible output)")


def resolve_today(value: date | None) -> date:
    """Return the fixed date if given, else the real date."""
    return value or date.today()


def require_workspace(path: Path) -> Path:
    """Return the resolved workspace folder or raise UsageError."""
    resolved = Path(path).expanduser().resolve()
    if not resolved.is_dir():
        raise UsageError(f"workspace folder not found: {path}")
    return resolved


# --------------------------------------------------------------------------
# File listing and ignore rules
# --------------------------------------------------------------------------

def iter_files(root: Path) -> list[str]:
    """Sorted POSIX paths (relative to root) of every file under root."""
    found: list[str] = []
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in ALWAYS_SKIP)
        for name in files:
            if name in ALWAYS_SKIP:
                continue
            full = Path(current) / name
            found.append(full.relative_to(root).as_posix())
    return sorted(found)


class _Rule:
    """One compiled ignore line."""

    def __init__(self, line: str) -> None:
        self.negate = line.startswith("!")
        body = line[1:] if self.negate else line
        self.dir_only = body.endswith("/")
        body = body.rstrip("/").lstrip("/")
        self.basename_only = "/" not in body
        parts = []
        for char in body:
            if char == "*":
                parts.append("[^/]*")
            elif char == "?":
                parts.append("[^/]")
            else:
                parts.append(re.escape(char))
        self.regex = re.compile("".join(parts))


class IgnoreRules:
    """A small subset of gitignore semantics, enough to decide what is tracked.

    Supported: ``*`` and ``?`` inside one path segment, ``!`` re-include,
    trailing ``/`` for directories, comments and blank lines. A path is ignored
    when it or any parent folder is ignored (git cannot re-include a file whose
    parent folder is ignored). Not supported: ``**`` and character classes.
    """

    def __init__(self, lines: list[str]) -> None:
        self.rules = [
            _Rule(line.strip()) for line in lines
            if line.strip() and not line.strip().startswith("#")
        ]

    @classmethod
    def from_workspace(cls, workspace: Path) -> "IgnoreRules":
        """Read <workspace>/.demo_gitignore (an empty rule set if it is absent)."""
        path = workspace / IGNORE_FILE
        if not path.is_file():
            return cls([])
        return cls(path.read_text(encoding="utf-8").splitlines())

    def is_ignored(self, rel_path: str, is_dir: bool = False) -> bool:
        """True when rel_path (POSIX, relative to the workspace) is not tracked."""
        parts = rel_path.strip("/").split("/")
        for depth in range(1, len(parts) + 1):
            prefix = "/".join(parts[:depth])
            prefix_is_dir = depth < len(parts) or is_dir
            state = False
            for rule in self.rules:
                if rule.dir_only and not prefix_is_dir:
                    continue
                target = parts[depth - 1] if rule.basename_only else prefix
                if rule.regex.fullmatch(target):
                    state = not rule.negate
            if state:
                return True
        return False


def tracked_files(workspace: Path, rules: IgnoreRules | None = None) -> list[str]:
    """Files git would track in this workspace according to .demo_gitignore."""
    rules = rules or IgnoreRules.from_workspace(workspace)
    return [f for f in iter_files(workspace) if not rules.is_ignored(f)]


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------

def finish(problems: list[str], ok_word: str = "PASS", bad_word: str = "FAIL") -> int:
    """Print problems then the status word; return the exit code."""
    for line in problems:
        print(line)
    print(ok_word if not problems else bad_word)
    return 0 if not problems else 1


def run_main(func, argv: list[str] | None = None) -> int:
    """Call func(argv); convert UsageError into exit code 2."""
    try:
        return func(argv)
    except UsageError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
