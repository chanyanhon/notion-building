"""Shared helpers for the mini harness demo (SIMULATION: a toy, no model is called)."""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Sequence

DEMO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = DEMO_ROOT / "workflow.json"

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2
EXIT_UNDECIDED = 3

BANNER = "SIMULATION: toy harness, invented tickets and values, no model is called."


def load_workflow_dict(path: Path | None = None) -> dict[str, Any]:
    return json.loads((path or WORKFLOW_PATH).read_text(encoding="utf-8"))


def work_dir() -> Path:
    return Path(os.environ.get("DEMO_WORK") or (DEMO_ROOT / "work"))


def canonical(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def state_hash(record: Any) -> str:
    return digest(canonical(record))


def mask(value: str | None) -> str:
    """Show the kind of an identifier but never the identifier itself."""
    if not value:
        return "-"
    if "-" in value:
        prefix, _, rest = value.partition("-")
        return f"{prefix}-{'*' * len(rest)}"
    return value[:2] + "*" * max(len(value) - 2, 0)


def table(rows: Sequence[Sequence[Any]], headers: Sequence[str]) -> str:
    cells = [[str(c) for c in headers]] + [[str(c) for c in row] for row in rows]
    widths = [max(len(row[i]) for row in cells) for i in range(len(headers))]
    lines = []
    for number, row in enumerate(cells):
        lines.append("  ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)).rstrip())
        if number == 0:
            lines.append("  ".join("-" * w for w in widths))
    return "\n".join(lines)
