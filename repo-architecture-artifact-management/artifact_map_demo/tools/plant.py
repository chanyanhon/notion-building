#!/usr/bin/env python3
"""Plant one named fault into a COPY of the demo workspace.

The copy goes to --out (a folder that must not exist or must be empty). The
original demo_workspace is never modified. Then point the checks at the copy:

    python3 tools/plant.py drift --out /tmp/ws_drift
    python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26

Use --list to see every fault and which check should catch it.

Exit codes: 0 planted, 2 bad usage (unknown fault, --out not empty, --out inside the workspace).
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (IGNORE_FILE, MAP_FILE, UsageError, add_workspace_arg, load_json,  # noqa: E402
                    require_workspace, run_main, write_json)

# Synthetic, never real: a made-up UUID, ticket-like id and document value.
FAKE_UUID = "123e4567-e89b-42d3-a456-426614174000"
FAKE_TICKET = "ZZZ-4821"
FAKE_VALUE = "Zephyr Holdings Ltd"


def _replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise UsageError(f"cannot plant: expected text not found in {path.name}")
    path.write_text(text.replace(old, new), encoding="utf-8")


def _edit_entry(root: Path, path: str, **changes) -> None:
    data = load_json(root / MAP_FILE)
    for entry in data["entries"]:
        if entry["path"] == path:
            entry.update(changes)
            write_json(root / MAP_FILE, data)
            return
    raise UsageError(f"cannot plant: no map entry for {path}")


def drift(root: Path) -> None:
    _replace(root / "experiment_layer/config/profiles/invoice_profile.json",
             '"temperature": 0.0', '"temperature": 0.7')


def copy_drift(root: Path) -> None:
    _replace(root / "project_layer/projects/invoice_project/config/invoice_form.json",
             '"min_confidence": 0.8', '"min_confidence": 0.5')


def leak(root: Path) -> None:
    with (root / "docs/troubleshooting.md").open("a", encoding="utf-8") as handle:
        handle.write(f"\nDebug note: job {FAKE_UUID} failed, see {FAKE_TICKET}.\n")


def leak_value(root: Path) -> None:
    with (root / "docs/troubleshooting.md").open("a", encoding="utf-8") as handle:
        handle.write(f"\nExample: the vendor was {FAKE_VALUE}.\n")


def stale_doc(root: Path) -> None:
    _replace(root / "docs/guide/where_things_live.md",
             "last_reviewed: 2026-11-20", "last_reviewed: 2026-08-01")


def dead_ref(root: Path) -> None:
    _replace(root / "docs/guide/change_a_profile.md",
             "service_layer/profiles/invoice_profile.json",
             "service_layer/profiles/invoice_profile_v2.json")


def unregistered_folder(root: Path) -> None:
    folder = root / "scratch_experiments"
    folder.mkdir()
    (folder / "notes.txt").write_text("Left behind by a quick experiment.\n", encoding="utf-8")


def missing_owner(root: Path) -> None:
    _edit_entry(root, "service_layer", owner="")


def stale_map_date(root: Path) -> None:
    _edit_entry(root, "experiment_layer", last_verified="2026-09-01")


def ignored_but_tracked(root: Path) -> None:
    ignore = root / IGNORE_FILE
    kept = [line for line in ignore.read_text(encoding="utf-8").splitlines()
            if "/cases/" not in line]
    ignore.write_text("\n".join(kept) + "\n", encoding="utf-8")


# name -> (function, what it does, check that should catch it)
FAULTS = {
    "drift": (drift, "edit a mirror file by hand", "check_mirror.py"),
    "copy-drift": (copy_drift, "edit a project config copy by hand", "check_project_copies.py"),
    "leak": (leak, "put a UUID and a ticket-like id in a tracked doc", "check_privacy.py"),
    "leak-value": (leak_value, "put a document value in a tracked doc", "check_privacy.py"),
    "stale-doc": (stale_doc, "set an old last_reviewed date", "check_docs.py"),
    "dead-ref": (dead_ref, "point a doc at a file that does not exist", "check_docs.py"),
    "unregistered-folder": (unregistered_folder, "add a top-level folder with no map entry",
                            "check_workspace_map.py"),
    "missing-owner": (missing_owner, "blank the owner of a map entry", "check_workspace_map.py"),
    "stale-map-date": (stale_map_date, "set an old last_verified date on a map entry",
                       "check_workspace_map.py"),
    "ignored-but-tracked": (ignored_but_tracked, "stop ignoring the case folders",
                            "check_workspace_map.py, check_privacy.py"),
}


def copy_workspace(source: Path, out: Path) -> Path:
    """Copy source to out; refuse when out is not empty or lies inside source."""
    source, out = source.resolve(), out.expanduser().resolve()
    if out == source or source in out.parents:
        raise UsageError("--out must be outside the workspace being copied")
    if out.exists() and any(out.iterdir()):
        raise UsageError(f"--out already exists and is not empty: {out}")
    shutil.copytree(source, out, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    return out


def plant(fault: str, source: Path, out: Path) -> Path:
    """Copy the workspace to out and inject one fault; return the planted copy."""
    if fault not in FAULTS:
        raise UsageError(f"unknown fault {fault!r}; use --list")
    target = copy_workspace(source, out)
    FAULTS[fault][0](target)
    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 planted, 2 bad usage.")
    add_workspace_arg(parser)
    parser.add_argument("fault", nargs="?", help="fault name (see --list)")
    parser.add_argument("--out", type=Path, help="folder for the planted copy (must not exist or be empty)")
    parser.add_argument("--list", action="store_true", help="list faults and the checks that catch them")
    args = parser.parse_args(argv)
    if args.list:
        for name, (_, text, caught_by) in FAULTS.items():
            print(f"{name:<22}{text}  [{caught_by}]")
        return 0
    if not args.fault or not args.out:
        parser.error("fault and --out are required (or use --list)")
    source = require_workspace(args.workspace)
    target = plant(args.fault, source, args.out)
    print(f"Planted '{args.fault}' in a copy: {target}")
    print(f"Expected to be caught by: {FAULTS[args.fault][2]}")
    print(f"Try: python3 tools/run_health_checks.py --workspace {args.out} --today 2026-11-26")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_main(main))
