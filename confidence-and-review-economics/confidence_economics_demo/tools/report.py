"""Plain-text tables and CSV for the demo output. Deterministic: no timestamps, no paths."""

from __future__ import annotations

import csv
import io
from typing import Any, Sequence


def pct(value: float | None, digits: int = 1) -> str:
    """Percent with a fixed number of digits; ``n/a`` for None."""
    return "n/a" if value is None else f"{100 * value:.{digits}f}%"


def ratio_cell(numerator: int, denominator: int, tiny_below: int | None = None) -> str:
    """``66.7% (2/3)`` with a trailing ``*`` when the denominator is below ``tiny_below``.

    A zero denominator prints ``n/a (0/0)``: the rate is not defined, it is not zero.
    """
    if denominator == 0:
        return f"n/a ({numerator}/{denominator})"
    text = f"{100 * numerator / denominator:.1f}% ({numerator}/{denominator})"
    return text + ("*" if tiny_below is not None and denominator < tiny_below else "")


def format_table(headers: Sequence[str], rows: Sequence[Sequence[Any]], align: str | None = None) -> str:
    """Fixed-width table. ``align`` is a string of ``l``/``r`` per column (default: first left, rest right)."""
    cells = [[str(h) for h in headers]] + [[str(c) for c in row] for row in rows]
    align = align or "l" + "r" * (len(headers) - 1)
    widths = [max(len(row[i]) for row in cells) for i in range(len(headers))]

    def line(row: Sequence[str]) -> str:
        parts = [c.ljust(w) if a == "l" else c.rjust(w) for c, w, a in zip(row, widths, align)]
        return "  ".join(parts).rstrip()

    out = [line(cells[0]), "  ".join("-" * w for w in widths)]
    out.extend(line(row) for row in cells[1:])
    return "\n".join(out)


def to_csv(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> str:
    """CSV text with Unix line endings."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(headers)
    writer.writerows(rows)
    return buffer.getvalue().rstrip("\n")


def render(headers: Sequence[str], rows: Sequence[Sequence[Any]], as_csv: bool = False, align: str | None = None) -> str:
    """A table, or CSV when ``as_csv`` is true."""
    return to_csv(headers, rows) if as_csv else format_table(headers, rows, align)


def money(value: float) -> str:
    """Thousands separators, no decimals (cost units)."""
    return f"{value:,.0f}"
