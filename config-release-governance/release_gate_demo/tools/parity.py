#!/usr/bin/env python3
"""Parity and drift audit (SIMULATION). Read-only; never writes to a store.

  envs  : compare two environments table by table (keys only here, only in there, differing).
  git   : compare one environment with the files of a git ref, like compare_deployed_config.py:
          keys missing in the environment, keys that differ, and environment-only keys
          (hand edits, leftovers of a push, items git does not know). Without --ref the
          WORKING TREE of the checkout is used, including uncommitted edits (the caution of page 4).
  check : like check_dynamodb.py: one profile item exists, its key matches, enabled is true, the
          version is not empty, the payload is not empty and a dictionary; --compare-local also
          compares it with the checkout file and names the first differing top-level keys.
Never prints values: differing items are shown as the top-level keys that differ plus a short hash.

Exit codes: 0 identical / passed, 1 differences / failed, 2 cannot read.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Callable

from common import (DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, ENVS, TABLES, canonical_json, diff_items,
                    item_key, short_hash, work_dir)
from gitsim import Repo
from push import collect_feature_items, collect_profile_items
from store import Store

CAP = 20


def _differing_keys(a: dict[str, Any], b: dict[str, Any]) -> list[str]:
    inner_a = a.get("payload", a.get("config", a))
    inner_b = b.get("payload", b.get("config", b))
    keys = sorted(k for k in set(inner_a) | set(inner_b) if inner_a.get(k) != inner_b.get(k))
    outer = sorted(k for k in ("enabled", "version") if a.get(k) != b.get(k))
    return keys + outer


def _print_diff(label: str, result: dict[str, list[str]], left_name: str, right_name: str,
                left_items: dict[str, dict], right_items: dict[str, dict], out: Callable[[str], None]) -> bool:
    out(f"{label}:")
    out(f"  only in {left_name}: {len(result['only_left'])}")
    for key in result["only_left"][:CAP]:
        out(f"    {key}")
    out(f"  only in {right_name}: {len(result['only_right'])}")
    for key in result["only_right"][:CAP]:
        out(f"    {key}")
    out(f"  differing: {len(result['changed'])}")
    for key in result["changed"][:CAP]:
        keys = _differing_keys(left_items[key], right_items[key])
        out(f"    {key}  differing keys: {keys}  hash {short_hash(left_items[key])} vs {short_hash(right_items[key])}")
    return any(result.values())


def compare_envs(work: Path, left: str, right: str, out: Callable[[str], None] = print) -> int:
    a, b = Store.load(work, left), Store.load(work, right)
    out(f"PARITY {left} vs {right} (SIMULATION)")
    differs = False
    for table in TABLES:
        la = {item_key(i): i for i in a.scan(table)}
        lb = {item_key(i): i for i in b.scan(table)}
        res = diff_items(list(la.values()), list(lb.values()))
        differs |= _print_diff(table, res, left, right, la, lb, out)
    if a.code_features != b.code_features:
        out(f"code features differ: {left}={a.code_features} {right}={b.code_features}")
        differs = True
    out("RESULT: " + ("DIFFERENCES FOUND" if differs else "IDENTICAL"))
    return EXIT_FAIL if differs else EXIT_OK


def compare_git(work: Path, env: str, ref: str | None, out: Callable[[str], None] = print) -> int:
    repo = Repo.load(work / "repo.json")
    tree = repo.working_tree() if not ref else repo.tree(ref)
    store = Store.load(work, env)
    source = "working tree (uncommitted edits included)" if not ref else f"ref {ref} (tip {repo.tip(ref)})"
    out(f"GIT PARITY {env} vs {source} (SIMULATION)")
    expected_p = {item_key(i): i for pid in sorted(p.split("/")[1][:-5] for p in tree if p.startswith("bundled_profiles/"))
                  for i in collect_profile_items(tree, pid)}
    expected_f = {item_key(i): i for i in collect_feature_items(tree)}
    differs = False
    for table, expected in (("profiles", expected_p), ("features", expected_f)):
        live = {item_key(i): i for i in store.scan(table)}
        res = diff_items(list(expected.values()), list(live.values()))
        out(f"{table}: git has {len(expected)}, {env} has {len(live)}")
        differs |= _print_diff(table, res, "git", env, expected, live, out)
    out("RESULT: " + ("DIFFERENCES FOUND" if differs else "IDENTICAL"))
    return EXIT_FAIL if differs else EXIT_OK


def check_profile(work: Path, env: str, profile_id: str, compare_local: bool,
                  out: Callable[[str], None] = print) -> tuple[int, list[str]]:
    """Mirror of check_dynamodb.py for one profile item. Returns (exit code, errors)."""
    store = Store.load(work, env)
    label = f"bundled_profile/{profile_id}"
    errors: list[str] = []
    out(f"CHECK PROFILE on {env} (SIMULATION of check_dynamodb.py)")
    item = store.get("profiles", profile_id)
    if item is None:
        errors.append(f"MISSING: {label}")
        out(f"  X {label} - NOT FOUND")
    elif item.get("profile_id") != item.get("config_key"):
        errors.append(f"PROFILE ID MISMATCH: {label}")
        out(f"  X {label} - profile_id does not match config_key")
    elif item.get("enabled") is not True:
        errors.append(f"DISABLED: {label}")
        out(f"  X {label} - enabled is not true")
    elif not item.get("version"):
        errors.append(f"MISSING VERSION: {label}")
        out(f"  X {label} - version is missing")
    elif not item.get("payload"):
        errors.append(f"EMPTY PAYLOAD: {label}")
        out(f"  X {label} - payload is empty")
    elif not isinstance(item["payload"], dict):
        errors.append(f"INVALID PAYLOAD TYPE: {label}")
        out(f"  X {label} - invalid payload type")
    else:
        payload = item["payload"]
        out(f"  OK {label} - {len(canonical_json(payload))} chars, {len(payload)} keys")
        if compare_local:
            repo = Repo.load(work / "repo.json")
            local = repo.working_tree().get(f"bundled_profiles/{profile_id}.json")
            if local is None:
                out("    WARNING: local file not found")
            elif payload == local:
                out("    OK matches local file")
            else:
                diff_keys = sorted(k for k in set(payload) | set(local) if payload.get(k) != local.get(k))
                errors.append(f"MISMATCH: {label} - differs in {len(diff_keys)} key(s): {diff_keys[:5]}")
                out(f"    X mismatch - {len(diff_keys)} differing key(s): {diff_keys[:5]}")
    if errors:
        out(f"FAILED - {len(errors)} error(s):")
        for e in errors:
            out(f"  {e}")
        return EXIT_FAIL, errors
    out("PASSED - item valid. (This covers the profile item only: not the feature configs, not a real job.)")
    return EXIT_OK, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 identical/passed, 1 differences/failed, 2 cannot read.")
    parser.add_argument("--work", default=None)
    sub = parser.add_subparsers(dest="command", required=True)
    e = sub.add_parser("envs")
    e.add_argument("left", choices=ENVS)
    e.add_argument("right", choices=ENVS)
    g = sub.add_parser("git")
    g.add_argument("--env", required=True, choices=ENVS)
    g.add_argument("--ref", default=None, help="branch to compare with; default: the working tree of the checkout")
    c = sub.add_parser("check")
    c.add_argument("--env", required=True, choices=ENVS)
    c.add_argument("--profile-id", required=True)
    c.add_argument("--compare-local", action="store_true")
    args = parser.parse_args(argv)
    work = work_dir(args.work)
    try:
        if args.command == "envs":
            return compare_envs(work, args.left, args.right)
        if args.command == "git":
            return compare_git(work, args.env, args.ref)
        return check_profile(work, args.env, args.profile_id, args.compare_local)[0]
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
