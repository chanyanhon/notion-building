"""Shared paths, exit codes and printing helpers for the trace triage demo.

Python 3 standard library only. Everything in this demo is synthetic: invented ids,
invented values, invented timings, seeded noise. SIMULATION.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Sequence

DEMO_ROOT = Path(__file__).resolve().parent.parent

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2  # also: trace not found (the real trace tool exits 2 as well)
EXIT_INCONCLUSIVE = 3

SIM_NOTICE = "SIMULATION: ids, values and timings are invented; event and field names mirror the service"

DEFAULT_SEED = 11


def fmt_s(value: float | None, digits: int = 2) -> str:
    """Seconds with a fixed number of digits, or a dash."""
    if value is None:
        return "-"
    return f"{value:.{digits}f}"


def ratio(num: int, den: int) -> str:
    """'num/den (pct)' with the denominator always visible."""
    if den == 0:
        return f"{num}/{den} (n/a)"
    return f"{num}/{den} ({100 * num / den:.0f}%)"


def render(headers: Sequence[str], rows: Sequence[Sequence[Any]], align: str | None = None) -> str:
    """Plain-text table. ``align`` is one letter per column: l or r (default l)."""
    cells = [[str(h) for h in headers]] + [[str(c) for c in row] for row in rows]
    widths = [max(len(r[i]) for r in cells) for i in range(len(headers))]
    align = align or "l" * len(headers)

    def line(row: list[str]) -> str:
        parts = [(c.rjust(w) if a == "r" else c.ljust(w)) for c, w, a in zip(row, widths, align)]
        return "  ".join(parts).rstrip()

    out = [line(cells[0]), "  ".join("-" * w for w in widths)]
    out += [line(r) for r in cells[1:]]
    return "\n".join(out)


def banner(text: str) -> str:
    """A title line followed by the simulation notice."""
    return f"{text}\n{SIM_NOTICE}"


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def short_hash(value: Any, length: int = 12) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()[:length]
