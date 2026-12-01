#!/usr/bin/env python3
"""Back up and compare deployed config (SIMULATION of ocr_eval_projects/scripts/bugfix/config_snapshot.py).

  backup: scan both tables of the environment, keep items whose JSON contains the --filter text,
          write them to the evidence folder; prints counts and paths, never values.
  diff:   compare two backup folders by item key (reports added/removed/changed keys, never values);
          exit 0 when nothing differs, 1 otherwise.
Read-only against the store (writes only local evidence files), as the real script is against the cloud.
Demo choices: `--filter` may be repeated (an item is kept if it matches any); the folder name has no
timestamp (so the output is reproducible); a manifest.json with counts and file hashes is added.
A diff of two EMPTY folders also exits 0 and proves nothing: the tool prints a warning for it.

Exit codes: backup 0; diff 0 identical, 1 differences; 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Callable

from common import (DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, ENVS, TABLES, TABLE_FILES, diff_items,
                    read_json, rel, sha256_file, work_dir, write_json)
from store import Store


def evidence_dir(work: Path, ticket: str, label: str, env: str) -> Path:
    return work / "evidence" / ticket / f"config_{label}_{env}"


def backup(store: Store, filters: list[str], out_dir: Path, ticket: str, label: str,
           work: Path, out: Callable[[str], None] = print) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    counts: dict[str, int] = {}
    hashes: dict[str, str] = {}
    for table in TABLES:
        items = store.scan(table, filters)
        path = out_dir / TABLE_FILES[table]
        write_json(path, items)
        counts[table] = len(items)
        hashes[table] = sha256_file(path)
        out(f"{TABLE_FILES[table][:-5]}: {len(items)} items matching filter -> {rel(path, work)}")
    manifest = {"env": store.env, "ticket": ticket, "label": label, "filters": filters,
                "counts": counts, "sha256_16": hashes}
    write_json(out_dir / "manifest.json", manifest)
    return manifest


def load_dir(path: Path) -> dict[str, list[dict]]:
    if not path.is_dir():
        raise DemoError(f"backup folder not found: {path.name}")
    return {table: read_json(path / TABLE_FILES[table]) for table in TABLES}


def diff_dirs(left: Path, right: Path) -> dict[str, dict[str, list[str]]]:
    a, b = load_dir(left), load_dir(right)
    return {table: diff_items(a[table], b[table]) for table in TABLES}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: backup 0; diff 0 identical / 1 differences; 2 bad usage.")
    parser.add_argument("--work", default=None)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("backup")
    b.add_argument("--env", required=True, choices=ENVS)
    b.add_argument("--ticket", required=True)
    b.add_argument("--filter", action="append", required=True,
                   help="substring that must appear in the item JSON, e.g. a profile id or c1#form_a")
    b.add_argument("--label", default="before")
    d = sub.add_parser("diff")
    d.add_argument("left", type=Path)
    d.add_argument("right", type=Path)
    args = parser.parse_args(argv)
    work = work_dir(args.work)
    try:
        if args.command == "backup":
            store = Store.load(work, args.env)
            out_dir = evidence_dir(work, args.ticket, args.label, args.env)
            backup(store, args.filter, out_dir, args.ticket, args.label, work)
            return EXIT_OK
        left = args.left if args.left.is_absolute() or args.left.exists() else work / args.left
        right = args.right if args.right.is_absolute() or args.right.exists() else work / args.right
        result = diff_dirs(left, right)
        for table in TABLES:
            print(f"{table}:")
            for name, keys in result[table].items():
                print(f"  {name}: {keys}")
        empty = all(not load_dir(p)[t] for p in (left, right) for t in TABLES)
        if empty:
            print("WARNING: both folders are empty: a diff of nothing proves nothing (check the counts and the filter)")
        differs = any(keys for t in TABLES for keys in result[t].values())
        return EXIT_FAIL if differs else EXIT_OK
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
