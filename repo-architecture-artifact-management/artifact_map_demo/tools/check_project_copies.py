#!/usr/bin/env python3
"""Project copy check: each project config copy must equal its owner file.

Every project keeps copies of config whose editable owner lives in the
experiment layer. <project>/registry.json lists each copy, its owner and the
owner's SHA-256 at registration time. A copy is correct only when its bytes
equal the owner's bytes AND the registry hash equals the owner's hash.

Messages are [DRIFT] lines. --write refreshes copies from their owners and
updates the registry hashes; it never edits an owner.

Exit codes: 0 PASS, 1 FAIL, 2 bad usage.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (UsageError, add_workspace_arg, finish, iter_files, load_json,  # noqa: E402
                    require_workspace, run_main, sha256_file, short, write_json)

FIX_WRITE = "then run `python3 tools/check_project_copies.py --write`"


def _registries(workspace: Path) -> list[Path]:
    return sorted(workspace.glob("project_layer/projects/*/registry.json"))


def check(workspace: Path) -> list[str]:
    """Return [DRIFT] problem lines; empty means all copies match their owners."""
    problems: list[str] = []
    registered: set[str] = set()
    for registry_path in _registries(workspace):
        registry = load_json(registry_path)
        project_dir = registry_path.parent
        for entry in registry.get("copies", []):
            copy_rel, owner_rel = entry["copy"], entry["owner"]
            registered.add(copy_rel)
            copy_path, owner_path = workspace / copy_rel, workspace / owner_rel
            if not owner_path.is_file():
                problems.append(f"[DRIFT] {copy_rel}: rule=owner-exists: owner {owner_rel} "
                                f"is gone. Fix: restore the owner or remove the copy and its registry entry.")
                continue
            if not copy_path.is_file():
                problems.append(f"[DRIFT] {copy_rel}: rule=copy-exists: copy is missing. "
                                f"Fix: refresh it from the owner {FIX_WRITE}.")
                continue
            owner_h, copy_h = sha256_file(owner_path), sha256_file(copy_path)
            reg_h = entry.get("sha256", "")
            if copy_h == owner_h:
                if reg_h != owner_h:
                    problems.append(
                        f"[DRIFT] {copy_rel}: rule=registry-current: copy equals owner but the "
                        f"registry hash {short(reg_h)} is stale (owner {short(owner_h)}). "
                        f"Fix: update the registry {FIX_WRITE}.")
                continue
            if reg_h == owner_h:
                why = "the copy was edited by hand after registration"
            elif reg_h == copy_h:
                why = "the owner changed after the copy was made (copy is stale)"
            else:
                why = "both the copy and the owner changed since registration"
            problems.append(
                f"[DRIFT] {copy_rel}: rule=copy-equals-owner: {why} "
                f"(copy {short(copy_h)}, owner {short(owner_h)} = {owner_rel}). "
                f"Fix: edit the owner, never the copy, {FIX_WRITE}.")
        config_dir = project_dir.relative_to(workspace).as_posix() + "/config/"
        for rel in iter_files(workspace):
            if rel.startswith(config_dir) and rel not in registered:
                problems.append(f"[DRIFT] {rel}: rule=copy-registered: file is in a project config "
                                f"folder but not in registry.json. Fix: register it with its owner, or delete it.")
    return problems


def write(workspace: Path) -> list[str]:
    """Refresh copies from owners and update registry hashes; return action lines."""
    actions: list[str] = []
    for registry_path in _registries(workspace):
        registry = load_json(registry_path)
        changed = False
        for entry in registry.get("copies", []):
            owner_path, copy_path = workspace / entry["owner"], workspace / entry["copy"]
            if not owner_path.is_file():
                raise UsageError(f"owner file not found: {entry['owner']}")
            if not copy_path.is_file() or sha256_file(copy_path) != sha256_file(owner_path):
                copy_path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(owner_path, copy_path)
                actions.append(f"[WRITE] {entry['copy']}")
            owner_h = sha256_file(owner_path)
            if entry.get("sha256") != owner_h:
                entry["sha256"] = owner_h
                changed = True
                actions.append(f"[WRITE] {registry_path.relative_to(workspace).as_posix()}: "
                               f"hash for {entry['copy']}")
        if changed:
            write_json(registry_path, registry)
    return actions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 PASS, 1 FAIL, 2 bad usage.")
    add_workspace_arg(parser)
    parser.add_argument("--write", action="store_true",
                        help="refresh copies from their owners and update registry hashes")
    args = parser.parse_args(argv)
    workspace = require_workspace(args.workspace)
    if args.write:
        for line in write(workspace):
            print(line)
    return finish(check(workspace))


if __name__ == "__main__":
    raise SystemExit(run_main(main))
