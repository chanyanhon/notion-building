#!/usr/bin/env python3
"""Safe push wrapper (SIMULATION; a DEMO CHOICE, not a script of the repository).

The real init scripts are plain upserts (see push.py). This wrapper adds the procedure of page 6:
  1  the login matches the environment you named
  2  the checkout is a CLEAN checkout of the target branch (develop for dev, uat for uat, main for prod)
  3  the scope is declared: one profile id AND one feature-config folder (both tables), never 'all'
  4  the code the profile needs is already live in that environment
  5  dry-run diff: which keys would be created, replaced or left unchanged
     (stops here unless --confirm; this is the 'ask before DynamoDB write' point)
  6  backup of the affected items, immediately before the push
  7  the push (the same upsert as push.py)
  8  read-back: backup again, diff before/after must list exactly the keys of step 5, and the
     stored items must equal the files of the checkout
  9  one real (simulated, strict) job on that environment
Every check before step 7 refuses with exit 1 and writes nothing. A failure after step 7 means the
push happened: the report says so and points at the backup.

Exit codes: 0 verified (or dry run only), 1 refused or verification failed, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Callable

from common import (DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, ENVS, ENV_BRANCH, canonical_json, item_key,
                    rel, work_dir)
from gitsim import Repo
from job import service_job
from push import collect_feature_items, collect_profile_items
from snapshot import backup, diff_dirs, evidence_dir
from store import Store

TOTAL = 9


class Steps:
    def __init__(self, out: Callable[[str], None]):
        self.out = out
        self.rows: list[tuple[int, str, bool]] = []

    def add(self, n: int, label: str, ok: bool, detail: str = "") -> bool:
        self.rows.append((n, label, ok))
        self.out(f"[{n}/{TOTAL}] {label:<44} {'PASS' if ok else 'FAIL'}" + (f"  {detail}" if detail else ""))
        return ok


def _refuse(out: Callable[[str], None], n: int, reason: str, steps: Steps) -> dict[str, Any]:
    out(f"RESULT: REFUSED at step {n}: {reason}. Nothing was written.")
    return {"exit": EXIT_FAIL, "outcome": "refused", "step": n, "reason": reason, "steps": steps.rows}


def safe_push(work: Path, env: str, login: str, ticket: str, profile_id: str | None,
              feature_filter: str | None, confirm: bool = False,
              out: Callable[[str], None] = print,
              between: Callable[[Path], None] | None = None) -> dict[str, Any]:
    out(f"SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env={env} ticket={ticket}")
    steps = Steps(out)
    repo = Repo.load(work / "repo.json")
    store = Store.load(work, env)

    # 1 login matches env
    if not steps.add(1, "login matches the environment", login == env, f"login={login} env={env}"):
        return _refuse(out, 1, f"the exported login is '{login}' but you named '{env}'", steps)

    # 2 clean checkout of the target branch
    want = ENV_BRANCH[env]
    branch, dirty = repo.checkout_branch, repo.dirty
    ok2 = branch == want and not dirty
    detail = f"checkout={branch} want={want} uncommitted={len(dirty)}"
    if not steps.add(2, "clean checkout of the target branch", ok2, detail):
        why = (f"checkout is '{branch}', the branch for {env} is '{want}'" if branch != want
               else f"the checkout has {len(dirty)} uncommitted edit(s)")
        return _refuse(out, 2, why, steps)
    tree = repo.working_tree()

    # 3 scope declared
    problems = []
    if not profile_id:
        problems.append("--profile-id missing")
    if not feature_filter:
        problems.append("--filter missing: the real feature script would then push every folder")
    if profile_id and f"bundled_profiles/{profile_id}.json" not in tree:
        problems.append(f"profile '{profile_id}' not in the checkout")
    if feature_filter and not any(p.startswith(f"feature_configs/{feature_filter}/") for p in tree):
        problems.append(f"folder '{feature_filter}' not in the checkout")
    if not steps.add(3, "scope declared (profile and feature folder)", not problems,
                     "; ".join(problems) or f"profile={profile_id} folder={feature_filter}"):
        return _refuse(out, 3, "; ".join(problems), steps)
    assert profile_id and feature_filter

    items_p = collect_profile_items(tree, profile_id)
    items_f = collect_feature_items(tree, feature_filter)
    if not items_f:
        steps.add(3, "scope declared (profile and feature folder)", False, "no feature config files in the folder")
        return _refuse(out, 3, f"no feature configs in '{feature_filter}'", steps)

    # 4 code live
    need = items_p[0]["payload"].get("needs_code")
    live = need is None or need in store.code_features
    if not steps.add(4, "code the config needs is live in the env", live,
                     f"needs={need or 'nothing special'} env supports {','.join(store.code_features)}"):
        return _refuse(out, 4, f"the profile needs code '{need}' which {env} does not run yet (deploy code first)", steps)

    # 5 dry-run diff
    plan = {"new": [], "changed": [], "unchanged": []}
    for table, items in (("profiles", items_p), ("features", items_f)):
        for item in items:
            current = store.get(table, item_key(item))
            state = "new" if current is None else ("unchanged" if canonical_json(current) == canonical_json(item) else "changed")
            plan[state].append(item_key(item))
    expected = set(plan["new"]) | set(plan["changed"])
    steps.add(5, "dry-run diff against the live items", True,
              f"new={len(plan['new'])} changed={len(plan['changed'])} unchanged={len(plan['unchanged'])}")
    for state in ("new", "changed", "unchanged"):
        for key in plan[state]:
            out(f"        {state:<9} {key}")
    if not confirm:
        out("RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves the diff above.")
        return {"exit": EXIT_OK, "outcome": "dry_run", "plan": plan, "steps": steps.rows}

    # 6 backup before
    before_dir = evidence_dir(work, ticket, "before", env)
    filters = [profile_id, feature_filter]
    manifest = backup(store, filters, before_dir, ticket, "before", work, out=lambda m: None)
    steps.add(6, "backup of the affected items", True,
              f"profiles={manifest['counts']['profiles']} features={manifest['counts']['features']} -> {rel(before_dir, work)}")
    if between is not None:
        between(work)  # a second writer between the backup and the push (used by the faults demo)
        store = Store.load(work, env)

    # 7 push (same upsert as push.py)
    for item in items_p:
        store.put("profiles", item)
    for item in items_f:
        store.put("features", item)
    store.save(work)
    steps.add(7, "push (upsert of whole items)", True, f"{len(items_p) + len(items_f)} item(s) put")

    # 8 read-back
    after_dir = evidence_dir(work, ticket, "after", env)
    backup(Store.load(work, env), filters, after_dir, ticket, "after", work, out=lambda m: None)
    delta = diff_dirs(before_dir, after_dir)
    touched = {k for table in delta.values() for name in ("only_right", "changed") for k in table[name]}
    removed = {k for table in delta.values() for k in table["only_left"]}
    live_store = Store.load(work, env)
    mismatch = [item_key(i) for t, items in (("profiles", items_p), ("features", items_f)) for i in items
                if canonical_json(live_store.get(t, item_key(i))) != canonical_json(i)]
    extra, missing = sorted(touched - expected), sorted(expected - touched)
    ok8 = not extra and not missing and not removed and not mismatch
    d8 = f"keys touched={len(touched)} expected={len(expected)}"
    if extra:
        d8 += f"; UNEXPECTED keys changed (another writer, or the filter was wider than meant): {extra}"
    if missing:
        d8 += f"; expected but not changed: {missing}"
    if removed:
        d8 += f"; keys gone: {sorted(removed)}"
    if mismatch:
        d8 += f"; stored item differs from the checkout: {mismatch}"
    steps.add(8, "read-back diff equals the dry-run diff", ok8, d8)

    # 9 real job
    problems9 = service_job(live_store, profile_id, feature_filter)
    steps.add(9, "one real job on the environment", not problems9,
              "job runs" if not problems9 else "; ".join(problems9))

    failed = [n for n, _, ok in steps.rows if not ok]
    if not failed:
        out(f"RESULT: PUSHED AND VERIFIED for {ticket}. This is evidence for the owner's decision, not approval.")
        return {"exit": EXIT_OK, "outcome": "verified", "plan": plan, "steps": steps.rows}
    out(f"RESULT: PUSHED BUT VERIFICATION FAILED at step {failed[0]}. The write happened. "
        f"Restore point: {rel(before_dir, work)} (see rollback.py). Decide with the owner.")
    return {"exit": EXIT_FAIL, "outcome": "verification_failed", "plan": plan, "failed": failed, "steps": steps.rows}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 verified or dry run, 1 refused or verification failed, 2 bad usage.")
    parser.add_argument("--work", default=None)
    parser.add_argument("--env", required=True, choices=ENVS)
    parser.add_argument("--login", required=True, choices=ENVS,
                        help="SIMULATION: the exported login (the real scripts have no such option)")
    parser.add_argument("--ticket", required=True)
    parser.add_argument("--profile-id", default=None)
    parser.add_argument("--filter", default=None, metavar="COUNTRY#DOCTYPE")
    parser.add_argument("--confirm", action="store_true", help="perform the write (default: dry run only)")
    args = parser.parse_args(argv)
    try:
        result = safe_push(work_dir(args.work), args.env, args.login, args.ticket, args.profile_id, args.filter, args.confirm)
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE
    return result["exit"]


if __name__ == "__main__":
    raise SystemExit(main())
