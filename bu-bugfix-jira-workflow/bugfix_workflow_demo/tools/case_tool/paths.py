"""Paths, exit codes and the toy clock shared by the demo tools. SIMULATION: no network, no tracker, no real clock.

The repo root is two folders above this file. Cases live in projects/<project>/cases/<TICKET>/case.json unless the
environment variable DEMO_WORK points at another folder (tests and capture_expected.py use that, so no run leaves
files behind). Dataset ledgers are read from the repo root unless DEMO_LEDGER_ROOT is set.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]

EXIT_OK = 0
EXIT_REFUSED = 1   # a rule refused the change (nothing written), or validate failed
EXIT_USAGE = 2     # bad usage, unknown case, unknown project, broken workflow file
EXIT_SKIPPED = 3   # check_parity.py only: the real files were not found

BANNER = "SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker."
TOY_DAY = "2000-01-01"

_TICKET = re.compile(r"^[A-Za-z][A-Za-z0-9]*-[0-9]+$")
_PROJECT = re.compile(r"^[a-z0-9_]+$")


def today() -> str:
    """A fixed toy date, so every run writes the same bytes. Set DEMO_TODAY to see another value."""
    return os.environ.get("DEMO_TODAY") or TOY_DAY


def projects_root() -> Path:
    return ROOT / "projects"


def ledger_root() -> Path:
    return Path(os.environ.get("DEMO_LEDGER_ROOT") or ROOT)


def cases_root(project_id: str) -> Path:
    if not _PROJECT.match(project_id):
        raise ValueError(f"project id must match {_PROJECT.pattern}: {project_id!r}")
    work = os.environ.get("DEMO_WORK")
    base = Path(work) / project_id if work else projects_root() / project_id
    return base / "cases"


def case_dir(project_id: str, ticket: str) -> Path:
    if not _TICKET.match(ticket):
        raise ValueError(f"ticket must look like KEY-123 (letters, dash, digits): {ticket!r}")
    return cases_root(project_id) / ticket


def project_file(project_id: str) -> Path:
    return projects_root() / project_id / "project.json"


def load_project(project_id: str) -> dict[str, Any]:
    """Read projects/<project>/project.json (must contain jira.project_key)."""
    path = project_file(project_id)
    if not path.exists():
        raise FileNotFoundError(f"unknown project {project_id!r}: {path.relative_to(ROOT)} does not exist")
    return json.loads(path.read_text(encoding="utf-8"))
