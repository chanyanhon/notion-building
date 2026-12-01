#!/usr/bin/env python3
"""Restore a backup (SIMULATION; a DEMO CHOICE that follows the HYPOTHESIS of page 7).

The real restore script belongs to the release kit, is local to each release and was not read for
this series. The demo therefore implements the simplest thing the rest of the toolset allows: a
restore that only PUTS the backed-up items (the store has no delete). Consequences shown here:
  * items changed by the push are put back;
  * items CREATED by the push (for example a new form) are not in the backup, so they stay:
    they are reported as leftovers; removing them is a separate manual step (--delete-leftovers,
    which stands for the raw cloud command line; the init scripts have no delete);
  * a stale backup overwrites later changes of another writer: pass --post (the read-back folder
    taken right after the push) and the tool refuses when an item changed since the push;
    without --post it cannot tell and says so.
Default is a dry run; --confirm performs the writes. The backup must belong to the login's environment.

Exit codes: 0 restored clean (or dry run with nothing to report), 1 refused, or leftovers remain,
or dry run found leftovers/stale items, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Callable

from common import (DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, ENVS, TABLES, canonical_json, item_key,
                    read_json, rel, work_dir)
from snapshot import load_dir
from store import Store, raw_delete_via_cli


def restore(work: Path, login: str, backup_dir: Path, post_dir: Path | None = None, confirm: bool = False,
            delete_leftovers: bool = False, allow_stale: bool = False,
            out: Callable[[str], None] = print) -> dict:
    manifest = read_json(backup_dir / "manifest.json")
    backup = load_dir(backup_dir)
    filters = manifest["filters"]
    out(f"RESTORE (SIMULATION; the real restore script was not read) backup={rel(backup_dir, work)} login={login}")
    if manifest["env"] != login:
        out(f"RESULT: REFUSED: the backup is from '{manifest['env']}' but the login is '{login}'. Nothing was written.")
        return {"exit": EXIT_FAIL, "outcome": "refused_env"}
    store = Store.load(work, login)

    plan_put, plan_same, leftovers = [], [], []
    for table in TABLES:
        saved = {item_key(i): i for i in backup[table]}
        for key, item in saved.items():
            cur = store.get(table, key)
            (plan_same if cur is not None and canonical_json(cur) == canonical_json(item) else plan_put).append((table, key))
        for item in store.scan(table, filters):
            if item_key(item) not in saved:
                leftovers.append((table, item_key(item)))
    out(f"  backup holds {sum(len(backup[t]) for t in TABLES)} item(s): {len(plan_put)} would change, {len(plan_same)} already equal")
    for _, key in plan_put:
        out(f"    put back  {key}")

    stale: list[str] = []
    if post_dir is not None:
        post = load_dir(post_dir)
        for table in TABLES:
            post_items = {item_key(i): i for i in post[table]}
            for key, item in post_items.items():
                cur = store.get(table, key)
                if cur is None or canonical_json(cur) != canonical_json(item):
                    stale.append(key)
            for key in {item_key(i) for i in store.scan(table, filters)} - set(post_items):
                if (table, key) not in leftovers:
                    stale.append(key)
        stale = sorted(set(stale))
        out(f"  stale check against the read-back folder: {len(stale)} item(s) changed since the push")
        for key in stale:
            out(f"    changed after the push: {key}")
    else:
        out("  stale check: NOT POSSIBLE (no --post folder): a later change by someone else would be overwritten silently")

    out(f"  leftovers (match the filter, not in the backup; created by the push or by someone else): {len(leftovers)}")
    for _, key in leftovers:
        out(f"    leftover: {key}")

    if stale and not allow_stale:
        out("RESULT: REFUSED: the backup is stale for the items above (restoring would overwrite later changes). Nothing was written.")
        return {"exit": EXIT_FAIL, "outcome": "refused_stale", "stale": stale}
    if not confirm:
        out("RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves.")
        return {"exit": EXIT_FAIL if leftovers else EXIT_OK, "outcome": "dry_run", "leftovers": [k for _, k in leftovers]}

    for table in TABLES:
        for item in backup[table]:
            store.put(table, item)
    deleted: list[str] = []
    if delete_leftovers:
        for table, key in leftovers:
            if raw_delete_via_cli(store, table, key):
                deleted.append(key)
        out(f"  manual step: removed {len(deleted)} leftover item(s) with the raw cloud CLI (stand-in)")
    store.save(work)

    remaining = [k for t, k in leftovers if store.get(t, k) is not None]
    verify_bad = [key for t in TABLES for key in
                  {item_key(i) for i in backup[t] if canonical_json(store.get(t, item_key(i))) != canonical_json(i)}]
    if remaining or verify_bad:
        out(f"RESULT: RESTORED WITH LEFTOVERS: {len(remaining)} item(s) the backup cannot remove. The old state is NOT fully back.")
        return {"exit": EXIT_FAIL, "outcome": "leftovers", "leftovers": remaining}
    out("RESULT: RESTORED CLEAN: every backed-up item equals the backup and no leftover remains (read-back). "
        "Re-run the same documents before calling it done.")
    return {"exit": EXIT_OK, "outcome": "clean", "deleted": deleted}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 clean, 1 refused or leftovers remain, 2 bad usage.")
    parser.add_argument("--work", default=None)
    parser.add_argument("--login", required=True, choices=ENVS, help="SIMULATION: the exported login")
    parser.add_argument("--backup", type=Path, required=True, help="the 'before' evidence folder of the push")
    parser.add_argument("--post", type=Path, default=None, help="the read-back ('after') folder of the same push")
    parser.add_argument("--confirm", action="store_true")
    parser.add_argument("--delete-leftovers", action="store_true", help="manual step: delete items the push created")
    parser.add_argument("--allow-stale", action="store_true")
    args = parser.parse_args(argv)
    work = work_dir(args.work)

    def resolve(p: Path | None) -> Path | None:
        return None if p is None else (p if p.is_absolute() or p.exists() else work / p)

    try:
        res = restore(work, args.login, resolve(args.backup), resolve(args.post), args.confirm,
                      args.delete_leftovers, args.allow_stale)
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE
    return res["exit"]


if __name__ == "__main__":
    raise SystemExit(main())
