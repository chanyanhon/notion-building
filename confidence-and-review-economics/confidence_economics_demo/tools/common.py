"""Shared paths and small helpers for the confidence economics demo.

Python 3 standard library only. Everything in this demo is synthetic.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DEMO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = DEMO_ROOT / "data"
GATES_PATH = DEMO_ROOT / "gates.json"
ECONOMICS_PATH = DEMO_ROOT / "economics_params.json"

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2
EXIT_INCONCLUSIVE = 3


def load_json(path: Path) -> Any:
    """Read a UTF-8 JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def load_gates(path: Path | None = None) -> dict[str, Any]:
    """Load gates.json (verified gates plus ILLUSTRATIVE business thresholds)."""
    return load_json(path or GATES_PATH)


def load_economics(path: Path | None = None) -> dict[str, Any]:
    """Load economics_params.json and flatten every ``{"value": x}`` entry to ``x``.

    Returns a dict with the flat parameters under ``"params"`` and the
    worked-example and sensitivity sections unchanged.
    """
    raw = load_json(path or ECONOMICS_PATH)
    params = {name: entry["value"] for name, entry in raw["parameters"].items()}
    return {
        "params": params,
        "sensitivity": raw["sensitivity"],
        "worked_example": raw["worked_example"],
        "notice": raw["notice"],
    }
