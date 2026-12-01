"""Shared paths, exit codes, seeded random streams and printing helpers for the model selection demo.

Python 3 standard library only. Everything in this demo is SIMULATION: invented models M1..M6,
invented accuracies, latencies, prices, token counts and failure rates. The routing, retry,
limiter and verdict RULES mirror the service and workbench code (see README, "Mapping to production").
"""

from __future__ import annotations

import hashlib
import json
import random
from math import ceil
from pathlib import Path
from typing import Any, Sequence

DEMO_ROOT = Path(__file__).resolve().parent.parent
GATES_PATH = DEMO_ROOT / "gates.json"

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2
EXIT_INCONCLUSIVE = 3

SIM_NOTICE = ("SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented "
              "(prices and costs ILLUSTRATIVE); the rules mirror the service code")


def seeded(*parts: Any) -> random.Random:
    """A random stream fixed by its parts (stable across runs and Python minor versions).

    Streams are keyed, not sequential, so changing one thing (a validator model) leaves every other
    draw (the primary readings) exactly as it was: baseline and candidate share their noise.
    """
    key = "|".join(str(p) for p in parts).encode("utf-8")
    return random.Random(int.from_bytes(hashlib.sha256(key).digest()[:8], "big"))


def nearest_rank(values: Sequence[float], percentile: float) -> float:
    """Nearest-rank percentile, the same rule as the repository's ``nearest_rank`` timing helper.

    index = max(0, ceil(p / 100 * n) - 1) on the sorted values; no interpolation; empty gives 0.0.
    """
    ordered = sorted(float(v) for v in values)
    if not ordered:
        return 0.0
    index = max(0, ceil(percentile / 100 * len(ordered)) - 1)
    return ordered[index]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_gates(path: Path | None = None) -> dict[str, Any]:
    """Load gates.json (repository gates marked VERIFIED, demo choices marked DEMO CHOICE)."""
    return load_json(path or GATES_PATH)


def pct(value: float | None, digits: int = 2) -> str:
    """Percent with fixed digits, or a dash."""
    if value is None:
        return "-"
    return f"{100 * value:.{digits}f}%"


def fmt_s(value: float | None, digits: int = 1) -> str:
    if value is None:
        return "-"
    return f"{value:.{digits}f}"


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


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def short_hash(value: Any, length: int = 12) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()[:length]
