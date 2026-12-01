#!/usr/bin/env python3
"""Mirror check: compare service originals with their mirror by SHA-256.

The service layer owns profiles and feature configs. The experiment layer keeps
a byte-for-byte mirror so experiments run against what is deployed. The mirror
is derived, so it is checked, never trusted and never edited by hand.

Reports MISSING (in the original, not in the mirror), EXTRA (in the mirror, not
in the original) and CHANGED (different bytes). Status is PASS or BLOCKED.
--write overwrites the mirror from the originals; it never touches originals.

Exit codes: 0 PASS, 1 BLOCKED, 2 bad usage.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (MIRROR_PAIRS, add_workspace_arg, finish, require_workspace,  # noqa: E402
                    run_main, sha256_file, short, UsageError)

FIX_WRITE = "run `python3 tools/check_mirror.py --write` after the original is correct"


def _inventory(folder: Path) -> dict[str, Path]:
    """Map relative JSON file name -> path for every *.json under folder."""
    return {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob("*.json"))}


def check(workspace: Path) -> list[str]:
    """Return problem lines; empty means the mirror equals the originals."""
    problems: list[str] = []
    for src_rel, mir_rel in MIRROR_PAIRS:
        src_dir, mir_dir = workspace / src_rel, workspace / mir_rel
        if not src_dir.is_dir():
            raise UsageError(f"original folder not found: {src_rel}")
        originals = _inventory(src_dir)
        mirrored = _inventory(mir_dir) if mir_dir.is_dir() else {}
        for name in sorted(originals.keys() - mirrored.keys()):
            problems.append(
                f"[MISSING] {mir_rel}/{name}: rule=mirror-complete: exists in {src_rel} "
                f"but not in the mirror. Fix: {FIX_WRITE}.")
        for name in sorted(mirrored.keys() - originals.keys()):
            problems.append(
                f"[EXTRA] {mir_rel}/{name}: rule=mirror-no-extras: not in {src_rel} "
                f"(deleted or renamed upstream, or created by hand). "
                f"Fix: restore the original, or {FIX_WRITE}.")
        for name in sorted(originals.keys() & mirrored.keys()):
            original_hash, mirror_hash = sha256_file(originals[name]), sha256_file(mirrored[name])
            if original_hash != mirror_hash:
                problems.append(
                    f"[CHANGED] {mir_rel}/{name}: rule=mirror-equals-original: "
                    f"sha256 {short(mirror_hash)} (mirror) != {short(original_hash)} (original). "
                    f"Fix: never edit the mirror; change the original in {src_rel}, then {FIX_WRITE}.")
    return problems


def write(workspace: Path) -> list[str]:
    """Make the mirror equal to the originals; return one [WRITE]/[REMOVE] line per change."""
    actions: list[str] = []
    for src_rel, mir_rel in MIRROR_PAIRS:
        src_dir, mir_dir = workspace / src_rel, workspace / mir_rel
        if not src_dir.is_dir():
            raise UsageError(f"original folder not found: {src_rel}")
        originals = _inventory(src_dir)
        mirrored = _inventory(mir_dir) if mir_dir.is_dir() else {}
        for name, source in originals.items():
            target = mir_dir / name
            if name not in mirrored or sha256_file(source) != sha256_file(mirrored[name]):
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
                actions.append(f"[WRITE] {mir_rel}/{name}")
        for name in sorted(mirrored.keys() - originals.keys()):
            mirrored[name].unlink()
            actions.append(f"[REMOVE] {mir_rel}/{name}")
    return actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 PASS, 1 BLOCKED, 2 bad usage.")
    add_workspace_arg(parser)
    parser.add_argument("--write", action="store_true",
                        help="overwrite the mirror from the originals (never edits originals)")
    args = parser.parse_args(argv)
    workspace = require_workspace(args.workspace)
    if args.write:
        for line in write(workspace):
            print(line)
    return finish(check(workspace), bad_word="BLOCKED")


if __name__ == "__main__":
    raise SystemExit(run_main(main))
