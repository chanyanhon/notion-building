"""Which frozen dataset versions are newer than the one a plan pinned. SIMULATION ledgers.

Mirrors the idea (and the parent-chain logic) of the real dataset pin check: a plan may pin
`dataset_version` as `<dataset>:<version>`; a version is newer when it is a FROZEN descendant of the pinned
version (parent chain). Drafts and unrelated branches are ignored, so the check fires only when a real
successor exists. Ledgers are plain JSON files: datasets/<dataset>/versions/<version>/lineage.json with the keys
dataset, version, parent, status. (The real ledgers sit in a deeper folder layout; the parity check lays the
demo ledgers out in that layout in a temporary folder to compare the two functions.)
"""

from __future__ import annotations

import json
from pathlib import Path

from .paths import ledger_root

LEDGER_GLOB = "datasets/*/versions/*/lineage.json"


def parse_pin(pin: str) -> tuple[str, str]:
    dataset, sep, version = (pin or "").partition(":")
    if not sep or not dataset or not version:
        raise ValueError("dataset_version must look like <dataset>:<version>, for example form_alpha:v1")
    return dataset, version


def read_ledgers(root: Path | None = None, glob: str = LEDGER_GLOB) -> list[dict]:
    base = root or ledger_root()
    return [json.loads(path.read_text(encoding="utf-8")) for path in sorted(base.glob(glob))]


def newer_frozen(dataset: str, pinned: str, root: Path | None = None) -> list[str]:
    """Frozen versions of `dataset` that descend from `pinned` through parent links, sorted."""
    ledgers = [data for data in read_ledgers(root) if data.get("dataset") == dataset]
    children: dict[str, list[str]] = {}
    status: dict[str, str] = {}
    for data in ledgers:
        children.setdefault(data.get("parent") or "", []).append(data["version"])
        status[data["version"]] = data.get("status", "")
    found: list[str] = []
    queue = list(children.get(pinned, []))
    while queue:
        version = queue.pop(0)
        if version in found:
            continue
        found.append(version)
        queue.extend(children.get(version, []))
    return sorted(version for version in found if status.get(version) == "frozen")


def pin_problem(pin: str | None, decisions: list[dict], root: Path | None = None) -> str | None:
    """A message when the pin is malformed, or an older version is pinned without a recorded decision."""
    if not pin:
        return None
    try:
        dataset, version = parse_pin(pin)
    except ValueError as exc:
        return str(exc)
    newer = newer_frozen(dataset, version, root)
    if newer and not any(item.get("key") == "dataset_version" for item in decisions):
        return (f"plan pins {pin} but newer frozen version(s) exist: {', '.join(newer)}; "
                "show them to the user and record the decision with: case.py decide <T> dataset_version ...")
    return None
