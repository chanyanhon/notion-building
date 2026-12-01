"""Shared paths, exit codes and printing helpers for the lever simulator demo.

Python 3 standard library only. Everything in this demo is synthetic and every
effect size is invented.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Sequence

DEMO_ROOT = Path(__file__).resolve().parent.parent

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2
EXIT_INCONCLUSIVE = 3

SIM_NOTICE = "SIMULATION: effect sizes are invented"

IDEOGRAPHIC_SPACE = "\u3000"


def show(value: Any) -> str:
    """Printable form of a cell value: nulls and blanks are named, U+3000 is visible."""
    if value is None:
        return "<null>"
    if value == "":
        return "<empty>"
    return str(value).replace(IDEOGRAPHIC_SPACE, "<IS>")


def pct(value: float, digits: int = 1) -> str:
    """Rate as a percentage string."""
    return f"{100 * value:.{digits}f}%"


def ratio(num: int, den: int) -> str:
    """'num/den (pct)' with the denominator always visible."""
    if den == 0:
        return f"{num}/{den} (n/a)"
    return f"{num}/{den} ({100 * num / den:.1f}%)"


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
