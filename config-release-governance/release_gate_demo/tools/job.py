#!/usr/bin/env python3
"""Simulated jobs (SIMULATION): what a real job needs from an environment.

`service` mode reads the STORE strictly, like the service: a profile item, both feature-config
items of the form, strict value types, and a code that knows every setting the profile needs.
`local` mode reads the checkout files leniently (strings are coerced), like a local run.
This is how config that looks fine in git and in a read-back can still fail a real job.

Exit codes: 0 job would pass, 1 job would fail, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from typing import Any

from common import DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, ENVS, work_dir
from gitsim import Repo
from store import Store

REQUIRED_FEATURES = ("extraction", "validation")
INT_PROFILE_KEYS = ("dpi", "max_pages")
INT_FEATURE_KEYS = ("timeout_s",)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def service_job(store: Store, profile_id: str, feature_dir: str) -> list[str]:
    """Problems a strict service job would hit in this environment (empty list = the job runs)."""
    problems: list[str] = []
    profile = store.get("profiles", profile_id)
    if profile is None:
        problems.append(f"profile item '{profile_id}' is missing")
    elif profile.get("enabled") is not True:
        problems.append(f"profile item '{profile_id}' is disabled")
    else:
        payload = profile.get("payload") or {}
        for key in INT_PROFILE_KEYS:
            if key in payload and not _is_int(payload[key]):
                problems.append(f"type error: profile key '{key}' is {type(payload[key]).__name__}, expected int")
        need = payload.get("needs_code")
        if need and need not in store.code_features:
            problems.append(f"unknown setting: the deployed code does not support '{need}'")
    for feature in REQUIRED_FEATURES:
        key = f"{feature_dir}|*#{feature}"
        item = store.get("features", key)
        if item is None or item.get("enabled") is not True:
            problems.append(f"feature config missing: {key}")
            continue
        for ckey in INT_FEATURE_KEYS:
            value = (item.get("config") or {}).get(ckey)
            if value is not None and not _is_int(value):
                problems.append(f"type error: {key} key '{ckey}' is {type(value).__name__}, expected int")
    return problems


def local_job(repo: Repo, profile_id: str, feature_dir: str) -> list[str]:
    """A lenient local run on the checkout files: coerces numbers, ignores code support."""
    tree = repo.working_tree()
    problems: list[str] = []
    path = f"bundled_profiles/{profile_id}.json"
    if path not in tree:
        return [f"profile file '{path}' is missing"]
    for key in INT_PROFILE_KEYS:
        value = tree[path].get(key)
        try:
            int(value)
        except (TypeError, ValueError):
            problems.append(f"profile key '{key}' is not a number")
    for feature in REQUIRED_FEATURES:
        if f"feature_configs/{feature_dir}/*#{feature}.json" not in tree:
            problems.append(f"feature config file missing: {feature_dir}/*#{feature}")
    return problems


def report(label: str, problems: list[str]) -> int:
    print(f"{label}: {'PASS' if not problems else 'FAIL'}")
    for p in problems:
        print(f"  - {p}")
    return EXIT_OK if not problems else EXIT_FAIL


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 pass, 1 fail, 2 bad usage.")
    parser.add_argument("--work", default=None)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("run", help="simulate one real job")
    p.add_argument("--env", required=True, choices=ENVS)
    p.add_argument("--profile-id", required=True)
    p.add_argument("--filter", required=True, metavar="COUNTRY#DOCTYPE")
    p.add_argument("--mode", choices=("service", "local"), default="service")
    p = sub.add_parser("deploy-code", help="SIMULATION of a code deploy: the environment now supports a code feature")
    p.add_argument("--env", required=True, choices=ENVS)
    p.add_argument("--feature", required=True)
    args = parser.parse_args(argv)
    work = work_dir(args.work)
    try:
        if args.command == "deploy-code":
            store = Store.load(work, args.env)
            if args.feature not in store.code_features:
                store.code_features.append(args.feature)
                store.save(work)
            print(f"code deployed to {args.env}: supports {', '.join(store.code_features)}")
            return EXIT_OK
        if args.mode == "local":
            return report(f"local job ({args.filter})", local_job(Repo.load(work / "repo.json"), args.profile_id, args.filter))
        store = Store.load(work, args.env)
        return report(f"service job on {args.env} ({args.filter})", service_job(store, args.profile_id, args.filter))
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
