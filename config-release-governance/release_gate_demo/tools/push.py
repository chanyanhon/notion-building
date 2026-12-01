#!/usr/bin/env python3
"""Init-script-like push (SIMULATION of init_dynamodb.py and init_feature_config.py).

What the real scripts do, as read in the service repository, and what this tool copies:
  * they build whole items from the files of the checkout in your hands and PUT them (upsert);
  * profile push: one profile per run, chosen by --profile-id (the script has a default id);
  * feature-config push: --filter is an EXACT folder name (country#docType); without it every
    folder is uploaded;
  * --dry-run prints each put with a payload preview and writes nothing; without it the write is real;
  * every item gets enabled=true and the constant version text '1.0';
  * NO backup, NO read-back, NO check of branch, commit or clean tree, NO delete of stale items,
    NO environment argument: the exported login decides which environment is hit.
DEMO CHOICE: because the demo has no cloud login, `--login` stands for the exported SSO login
(the real scripts have no such option). The checkout is the working tree of <work>/repo.json.

Exit codes: 0 done (or dry run), 1 nothing to upload or file missing, 2 bad usage.
"""

from __future__ import annotations

import argparse
import json
import sys
from typing import Any, Callable

from common import DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, ENVS, work_dir
from gitsim import Repo
from store import Store, make_feature_item, make_profile_item

DEFAULT_PROFILE_ID = "form_a.profile_v1"  # the real script also has a default id: omit --profile-id only on purpose


def collect_profile_items(tree: dict[str, Any], profile_id: str) -> list[dict[str, Any]]:
    path = f"bundled_profiles/{profile_id}.json"
    if path not in tree:
        raise FileNotFoundError(f"Bundled profile not found: {path}")
    return [make_profile_item(profile_id, tree[path])]


def collect_feature_items(tree: dict[str, Any], filter_dir: str | None = None,
                          warn: Callable[[str], None] | None = None) -> list[dict[str, Any]]:
    """Scan feature_configs/ like the real script: exact folder filter, sorted, bad names skipped."""
    folders = sorted({p.split("/")[1] for p in tree if p.startswith("feature_configs/")})
    items: list[dict[str, Any]] = []
    for folder in folders:
        if filter_dir and folder != filter_dir:
            continue
        if "#" not in folder:
            if warn:
                warn(f"Skipping directory '{folder}': Expected format: {{country}}#{{docType}}")
            continue
        country, doc = folder.split("#", 1)
        for path in sorted(p for p in tree if p.startswith(f"feature_configs/{folder}/")):
            name = path.split("/")[2]
            stem = name[:-5]
            if "#" not in stem:
                if warn:
                    warn(f"Skipping file '{name}': Expected format: {{channel}}#{{featureId}}.json")
                continue
            channel, feature = stem.split("#", 1)
            items.append(make_feature_item(country, doc, channel, feature, tree[path]))
    return items


def _preview(text: str, limit: int) -> str:
    return text[:limit] + ("..." if len(text) > limit else "")


def upload(store: Store, table: str, items: list[dict[str, Any]], dry_run: bool,
           out: Callable[[str], None]) -> None:
    for item in items:
        if table == "profiles":
            if dry_run:
                payload = json.dumps(item["payload"], ensure_ascii=False)
                out(f"[dry-run] PUT  config_type={item['config_type']!r}  config_key={item['config_key']!r}")
                out(f"          profile_id={item['profile_id']!r} enabled=True version={item['version']!r}")
                out(f"          payload ({len(payload)} chars): {_preview(payload, 120)}")
                out("")
            else:
                store.put(table, item)
                out(f"Uploaded {item['config_type']}/{item['config_key']}")
        else:
            if dry_run:
                config = json.dumps(item["config"], default=str)
                out(f"[dry-run] PUT  pk={item['pk']!r}  sk={item['sk']!r}")
                out(f"          config: {_preview(config, 100)}")
                out("")
            else:
                store.put(table, item)
                out(f"Uploaded  pk={item['pk']!r}  sk={item['sk']!r}")


def run_profile(work, login: str, profile_id: str, dry_run: bool, out: Callable[[str], None] = print) -> int:
    repo = Repo.load(work / "repo.json")
    store = Store.load(work, login)
    out(f"Source      : working tree of the checkout")
    out(f"Login       : {login} (SIMULATION: stands for the exported login; the real script prints only a table name)")
    out(f"Profile ID  : {profile_id}")
    out("")
    try:
        items = collect_profile_items(repo.working_tree(), profile_id)
    except FileNotFoundError as exc:
        out(str(exc))
        return EXIT_FAIL
    out(f"Resolved {len(items)} config item(s) to upload:")
    for item in items:
        out(f"  {item['config_type']}/{item['config_key']}")
    out("")
    upload(store, "profiles", items, dry_run, out)
    if not dry_run:
        store.save(work)
    out("Done.")
    out("")
    out("Reminder: this script only pushes the BUNDLED PROFILE. Feature configs live in a SEPARATE table")
    out("and are pushed by a SEPARATE script.")
    return EXIT_OK


def run_features(work, login: str, filter_dir: str | None, dry_run: bool,
                 out: Callable[[str], None] = print) -> int:
    repo = Repo.load(work / "repo.json")
    store = Store.load(work, login)
    out("Source      : working tree of the checkout")
    out(f"Login       : {login} (SIMULATION: stands for the exported login)")
    if filter_dir:
        out(f"Filter      : {filter_dir}")
    out("")
    items = collect_feature_items(repo.working_tree(), filter_dir, warn=lambda m: out(m))
    if not items:
        out("No feature config files found - nothing to upload.")
        return EXIT_FAIL
    out(f"Found {len(items)} feature config(s) to upload:")
    for item in items:
        out(f"  pk={item['pk']!r:30s}  sk={item['sk']!r}")
    out("")
    upload(store, "features", items, dry_run, out)
    if not dry_run:
        store.save(work)
    out(f"\nDone - {len(items)} item(s) processed.")
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 done, 1 nothing to upload or file missing, 2 bad usage.")
    parser.add_argument("--work", default=None)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("profile", "features"):
        p = sub.add_parser(name, help=("like init_dynamodb.py" if name == "profile" else "like init_feature_config.py"))
        p.add_argument("--login", required=True, choices=ENVS,
                       help="SIMULATION: the exported login that decides the target (the real scripts have no such option)")
        p.add_argument("--dry-run", action="store_true")
        if name == "profile":
            p.add_argument("--profile-id", default=DEFAULT_PROFILE_ID)
        else:
            p.add_argument("--filter", metavar="COUNTRY#DOCTYPE", default=None,
                           help="exact folder name; uploads all folders if omitted")
    args = parser.parse_args(argv)
    work = work_dir(args.work)
    try:
        if args.command == "profile":
            return run_profile(work, args.login, args.profile_id, args.dry_run)
        return run_features(work, args.login, args.filter, args.dry_run)
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
