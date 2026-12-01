"""Shared helpers for the release gate demo. Standard library only. SIMULATION: every store,
repository and number in this demo is synthetic.

Mirrors (from the real ocr_eval_projects bugfix helpers): canonical_json, item_key, diff_items.
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any

DEMO_ROOT = Path(__file__).resolve().parents[1]

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2
EXIT_UNDECIDED = 3

ENVS = ("dev", "uat", "prod")
# DEMO CHOICE (matches page 4): the branch a push for each environment must come from.
ENV_BRANCH = {"dev": "develop", "uat": "uat", "prod": "main"}
# Both real init scripts stamp every item with the same constant text.
VERSION_STAMP = "1.0"
TABLES = ("profiles", "features")
TABLE_FILES = {"profiles": "profile_table.json", "features": "feature_table.json"}

SIMULATION_NOTE = "SIMULATION: stores, commits and numbers are invented; nothing here is real data."


class DemoError(Exception):
    """A usage or data error (exit code 2)."""


def work_dir(override: str | Path | None = None) -> Path:
    if override:
        return Path(override)
    return Path(os.environ.get("DEMO_WORK", str(DEMO_ROOT / "work")))


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)


def item_key(item: dict[str, Any]) -> str:
    """Stable identity of an item: pk|sk when present, else profile_id (as the real helper)."""
    if "pk" in item:
        return f"{item['pk']}|{item.get('sk', '')}"
    return str(item.get("profile_id", item.get("id", "")))


def diff_items(left: list[dict], right: list[dict]) -> dict[str, list[str]]:
    """Compare two item lists by key; report added, removed and changed keys (never values)."""
    left_map = {item_key(i): canonical_json(i) for i in left}
    right_map = {item_key(i): canonical_json(i) for i in right}
    return {
        "only_left": sorted(set(left_map) - set(right_map)),
        "only_right": sorted(set(right_map) - set(left_map)),
        "changed": sorted(k for k in set(left_map) & set(right_map) if left_map[k] != right_map[k]),
    }


def short_hash(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()[:8]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise DemoError(f"cannot read {path.name}: not found") from exc
    except json.JSONDecodeError as exc:
        raise DemoError(f"cannot read {path.name}: invalid JSON ({exc.msg})") from exc


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(canonical_json(value) + "\n", encoding="utf-8")


def rel(path: Path, base: Path) -> str:
    try:
        return str(path.relative_to(base))
    except ValueError:
        return path.name


def matches_any(item: dict, filters: list[str]) -> bool:
    """Backup filter semantics of the real snapshot script: substring of the item's JSON."""
    text = canonical_json(item)
    return any(f in text for f in filters)
