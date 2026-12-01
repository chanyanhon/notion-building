#!/usr/bin/env python3
"""Workspace map check: the map must match the real folder tree.

Checks, in order:
  * schema, enums (status, git) and required keys on every entry;
  * owner is a non-empty string;
  * every registered path exists and is registered once;
  * git flag is true: 'ignored' entries have no tracked files, 'tracked'
    entries have no ignored files (per .demo_gitignore);
  * restricted-data folders would ignore a new file dropped into them;
  * every top-level folder is registered (no orphans);
  * no Markdown file at the workspace root (when the map says so);
  * last_verified is not older than max_age_days (entry value, else the default).

Exit codes: 0 PASS, 1 FAIL, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (MAP_FILE, IgnoreRules, add_today_arg, add_workspace_arg,  # noqa: E402
                    date_or_none, finish, iter_files, load_json, require_workspace,
                    resolve_today, run_main)

REQUIRED_KEYS = ("path", "owner", "status", "git", "last_verified")


def _age_problem(label: str, value, limit: int, today) -> str | None:
    verified = date_or_none(value)
    if verified is None:
        return (f"[MAP] {label}: rule=last-verified-valid: last_verified {value!r} is not a "
                f"YYYY-MM-DD date. Fix: set the date you last checked this entry.")
    age = (today - verified).days
    if age < 0:
        return (f"[MAP] {label}: rule=last-verified-not-future: last_verified {value} is "
                f"{-age} day(s) after today ({today}). Fix: correct the date.")
    if age > limit:
        return (f"[MAP] {label}: rule=last-verified-fresh: last_verified {value} is {age} days "
                f"old (limit {limit}). Fix: re-check the folder, owner and git flag, then update the date.")
    return None


def check(workspace: Path, today) -> list[str]:
    """Return [MAP] problem lines; empty means the map is accurate."""
    map_path = workspace / MAP_FILE
    if not map_path.is_file():
        return [f"[MAP] {MAP_FILE}: rule=map-exists: the workspace map is missing. "
                f"Fix: create it (see README, template in the docs)."]
    data = load_json(map_path)
    problems: list[str] = []
    rules = IgnoreRules.from_workspace(workspace)
    all_files = iter_files(workspace)

    if data.get("schema") != "artifact-map-demo/v1":
        problems.append(f"[MAP] {MAP_FILE}: rule=schema: expected schema "
                        f"'artifact-map-demo/v1', found {data.get('schema')!r}. Fix: set the schema field.")
    status_values = data.get("status_values", [])
    git_values = data.get("git_values", [])
    default_age = data.get("max_age_days", 30)
    skip_names = set(data.get("ignored_names", []))

    problem = _age_problem(f"{MAP_FILE} (top-level)", data.get("last_verified"), default_age, today)
    if problem:
        problems.append(problem)

    seen: set[str] = set()
    top_registered: set[str] = set()
    for index, entry in enumerate(data.get("entries", [])):
        path = entry.get("path") if isinstance(entry.get("path"), str) else ""
        label = path or f"entries[{index}]"
        missing_keys = [k for k in REQUIRED_KEYS if k not in entry]
        if missing_keys:
            problems.append(f"[MAP] {label}: rule=required-keys: missing {', '.join(missing_keys)}. "
                            f"Fix: add the keys (path, owner, status, git, last_verified).")
        if not path:
            continue
        top_registered.add(path.split("/")[0])
        if path in seen:
            problems.append(f"[MAP] {label}: rule=unique-path: registered more than once. "
                            f"Fix: keep one entry per folder.")
        seen.add(path)

        owner = entry.get("owner")
        if not isinstance(owner, str) or not owner.strip():
            problems.append(f"[MAP] {label}: rule=owner-set: owner is empty. "
                            f"Fix: name the team or person who answers for this folder.")
        if status_values and entry.get("status") not in status_values:
            problems.append(f"[MAP] {label}: rule=status-valid: status {entry.get('status')!r} "
                            f"is not one of {', '.join(status_values)}. Fix: use a listed value.")
        git_flag = entry.get("git")
        if git_values and git_flag not in git_values:
            problems.append(f"[MAP] {label}: rule=git-valid: git {git_flag!r} is not one of "
                            f"{', '.join(git_values)}. Fix: use a listed value.")

        folder = workspace / path
        if not folder.is_dir():
            problems.append(f"[MAP] {label}: rule=path-exists: registered folder does not exist. "
                            f"Fix: create it, or remove the entry if it was deleted on purpose.")
        else:
            inside = [f for f in all_files if f.startswith(path + "/")]
            tracked = [f for f in inside if not rules.is_ignored(f)]
            ignored = [f for f in inside if rules.is_ignored(f)]
            if git_flag == "ignored" and tracked:
                problems.append(f"[MAP] {label}: rule=ignored-really-ignored: registered git=ignored "
                                f"but {len(tracked)} file(s) would be tracked (first: {tracked[0]}). "
                                f"Fix: add an ignore rule to .demo_gitignore.")
            if git_flag == "tracked" and ignored:
                problems.append(f"[MAP] {label}: rule=tracked-really-tracked: registered git=tracked "
                                f"but {len(ignored)} file(s) are ignored (first: {ignored[0]}). "
                                f"Fix: change the flag to mixed, or fix the ignore rules.")
            if entry.get("restricted") and not rules.is_ignored(f"{path}/_new_folder_/new_file.txt"):
                problems.append(f"[MAP] {label}: rule=restricted-ignored: restricted-data folder "
                                f"would accept tracked files (a new file here is not ignored). "
                                f"Fix: add `{path}/*` and the few `!` exceptions to .demo_gitignore.")

        limit = entry.get("max_age_days", default_age)
        problem = _age_problem(label, entry.get("last_verified"), limit, today)
        if problem:
            problems.append(problem)

    for child in sorted(workspace.iterdir()):
        if child.name in skip_names or child.name in {".DS_Store", ".git", "__pycache__"}:
            continue
        if child.is_dir() and child.name not in top_registered:
            problems.append(f"[MAP] {child.name}: rule=no-unregistered-folder: top-level folder has "
                            f"no map entry (no owner). Fix: register it in {MAP_FILE}, or move or delete it.")
        if child.is_file() and child.suffix == ".md" and data.get("no_markdown_at_workspace_root"):
            problems.append(f"[MAP] {child.name}: rule=no-markdown-at-root: Markdown file at the "
                            f"workspace root. Fix: move it into docs/.")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 PASS, 1 FAIL, 2 bad usage.")
    add_workspace_arg(parser)
    add_today_arg(parser)
    args = parser.parse_args(argv)
    workspace = require_workspace(args.workspace)
    return finish(check(workspace, resolve_today(args.today)))


if __name__ == "__main__":
    raise SystemExit(run_main(main))
