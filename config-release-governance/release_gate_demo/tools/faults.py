#!/usr/bin/env python3
"""Fault injection (SIMULATION): seven ways a config release goes wrong, each shown twice.

NAIVE   = what the init-script-like push.py (or a plain restore) does: it reports success.
GUARDED = what the procedure of page 6 (safe_push.py, parity.py, rollback.py) says instead.

  missing_feature_config   only the profile is pushed; the real job needs both tables
  wrong_value_type         a string where a number is expected; passes git and read-back, fails the real job
  wrong_branch             pushed from a feature-branch checkout to a shared environment
  stale_backup             a restore from an old backup overwrites a later change by another writer
  filter_omitted           the feature push without --filter uploads every folder, including a hand edit
  pushed_before_code       config that needs code which is not live yet
  leftovers_after_restore  the push created new items; a put-only restore cannot remove them

Each fault starts from a fresh synthetic world (the work folder is rebuilt). Nothing is real.
Exit codes: 0 every fault reproduced and the guard caught it as designed, 1 a fault or a guard
behaved unexpectedly, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Callable

from common import DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, diff_items, work_dir
from gitsim import Repo
from job import local_job, service_job
from parity import check_profile, compare_git
from push import run_features, run_profile
from rollback import restore
from safe_push import safe_push
from seed import NEW_CODE, build_world, profile_file, profile_payload
from snapshot import evidence_dir
from store import Store, make_profile_item


def _quiet() -> tuple[list[str], Callable[[str], None]]:
    lines: list[str] = []
    return lines, lines.append


def _uploaded(lines: list[str]) -> int:
    return sum(1 for ln in lines if ln.startswith("Uploaded"))


def _say(text: str = "") -> None:
    print(text)


def _indent(text: str) -> None:
    print("          " + text)


def _head(name: str, text: str) -> None:
    _say(f"=== FAULT {name} (SIMULATION) ===")
    _say(text)


def _prep(work: Path, promote: bool = True, prod: bool = False, code_uat: bool = False) -> Repo:
    """Fresh world; optionally promote develop to uat (and uat to main) and check out that branch."""
    repo, stores = build_world(work)
    if promote:
        repo.fast_forward("uat", "develop")
    if prod:
        repo.fast_forward("main", "uat")
    repo.checkout("main" if prod else "uat")
    repo.save(work / "repo.json")
    if code_uat:
        stores["uat"].code_features.append(NEW_CODE)
        stores["uat"].save(work)
    return repo


def _stage_type(work: Path) -> Repo:
    """uat is promoted, its code supports the new setting, and a later commit writes max_pages as text."""
    repo = _prep(work, code_uat=True)
    repo.checkout("develop")
    repo.commit("develop", "TKT-D: form_b max_pages",
                {profile_file("form_b.profile_v1"): profile_payload(200, "3", "hint set 3", NEW_CODE)})
    repo.fast_forward("uat", "develop")
    repo.checkout("uat")
    repo.save(work / "repo.json")
    return repo


def _stage_branch(work: Path) -> Repo:
    """uat unchanged; a feature branch based on develop is checked out."""
    repo = _prep(work, promote=False)
    repo.new_branch("fix/tkt-e", "develop")
    repo.commit("fix/tkt-e", "TKT-E: experimental hints",
                {profile_file("form_a.profile_v1"): profile_payload(200, 3, "experimental hints")})
    repo.checkout("fix/tkt-e")
    repo.save(work / "repo.json")
    return repo


def _stage_stale(work: Path) -> tuple[Path, Path]:
    """TKT-F pushed and verified; then another writer changes the same profile."""
    repo = _prep(work)
    repo.checkout("develop")
    repo.commit("develop", "TKT-F: form_a hints", {profile_file("form_a.profile_v1"): profile_payload(200, 3, "hint set 4")})
    repo.fast_forward("uat", "develop")
    repo.checkout("uat")
    repo.save(work / "repo.json")
    res = safe_push(work, "uat", "uat", "TKT-F", "form_a.profile_v1", "c1#form_a", True, out=lambda m: None)
    assert res["outcome"] == "verified", res
    store = Store.load(work, "uat")
    store.put("profiles", make_profile_item("form_a.profile_v1", profile_payload(200, 3, "hint set 5 (other ticket)")))
    store.save(work)
    return evidence_dir(work, "TKT-F", "before", "uat"), evidence_dir(work, "TKT-F", "after", "uat")


def fault_missing_feature_config(work: Path) -> bool:
    _head("missing_feature_config", "TKT-B adds form_c: one profile and two feature configs. The push scripts are separate.")
    _prep(work)
    lines, out = _quiet()
    run_profile(work, "uat", "form_c.profile_v1", False, out)
    _say(f"NAIVE   push profile only: the script printed {_uploaded(lines)} 'Uploaded' line(s) and 'Done.'")
    code, _ = check_profile(work, "uat", "form_c.profile_v1", True, _quiet()[1])
    _say(f"NAIVE   check_dynamodb-style read-back (profile item vs file): exit {code} (PASSED)")
    problems = service_job(Store.load(work, "uat"), "form_c.profile_v1", "c1#form_c")
    for p in problems:
        _say(f"NAIVE   real job: FAIL - {p}")
    _prep(work)
    _say("GUARDED safe_push with a profile and NO feature folder:")
    refused = safe_push(work, "uat", "uat", "TKT-B", "form_c.profile_v1", None, True, out=_indent)
    _say("GUARDED safe_push with both:")
    ok = safe_push(work, "uat", "uat", "TKT-B", "form_c.profile_v1", "c1#form_c", True, out=_indent)
    _say("CAUGHT BY: the scope rule (both tables) and the real job, not by the profile read-back.")
    return bool(problems) and code == 0 and refused["outcome"] == "refused" and ok["outcome"] == "verified"


def fault_wrong_value_type(work: Path) -> bool:
    _head("wrong_value_type", "A later commit (TKT-D) writes max_pages as the text \"3\". A local run coerces it; the service does not.")
    repo = _stage_type(work)
    local = local_job(repo, "form_b.profile_v1", "c1#form_b")
    _say(f"LOCAL   lenient local run on the checkout: {'PASS' if not local else 'FAIL'}")
    run_profile(work, "uat", "form_b.profile_v1", False, _quiet()[1])
    code, _ = check_profile(work, "uat", "form_b.profile_v1", True, _quiet()[1])
    _say(f"NAIVE   profile push, then read-back against the file: exit {code} (PASSED: the file and the store agree)")
    problems = service_job(Store.load(work, "uat"), "form_b.profile_v1", "c1#form_b")
    for p in problems:
        _say(f"NAIVE   real job: FAIL - {p}")
    _stage_type(work)
    _say("GUARDED safe_push:")
    res = safe_push(work, "uat", "uat", "TKT-D", "form_b.profile_v1", "c1#form_b", True, out=_indent)
    before = evidence_dir(work, "TKT-D", "before", "uat")
    post = evidence_dir(work, "TKT-D", "after", "uat")
    _say("GUARDED restore from the backup taken before the push (the push only changed items, so a put-back works):")
    rest = restore(work, "uat", before, post, True, out=_indent)
    _say("CAUGHT BY: the real job (step 9). The read-back (step 8) passes because the store equals git; the bug is in git.")
    return not local and code == 0 and bool(problems) and res["outcome"] == "verification_failed" and rest["outcome"] == "clean"


def fault_wrong_branch(work: Path) -> bool:
    _head("wrong_branch", "A feature branch (TKT-E) is still checked out; the push goes to the shared UAT environment.")
    _stage_branch(work)
    lines, out = _quiet()
    run_profile(work, "uat", "form_a.profile_v1", False, out)
    _say(f"NAIVE   push from the feature checkout: {_uploaded(lines)} 'Uploaded' line(s); no branch check exists")
    _say("NAIVE   parity of uat against its own branch afterwards:")
    code = compare_git(work, "uat", "uat", out=_indent)
    _stage_branch(work)
    _say("GUARDED safe_push from the same checkout:")
    res = safe_push(work, "uat", "uat", "TKT-E", "form_a.profile_v1", "c1#form_a", True, out=_indent)
    _say("CAUGHT BY: the clean-checkout-of-the-target-branch check (step 2); afterwards, a parity audit against the branch.")
    return code == EXIT_FAIL and res["outcome"] == "refused" and res["step"] == 2


def fault_stale_backup(work: Path) -> bool:
    _head("stale_backup", "TKT-F is pushed and backed up. Later another writer changes the same profile. Then someone restores TKT-F's backup.")
    before, post = _stage_stale(work)
    _say("NAIVE   restore without a read-back folder:")
    res1 = restore(work, "uat", before, None, True, out=_indent)
    hints = Store.load(work, "uat").get("profiles", "form_a.profile_v1")["payload"]["hints"]
    _say(f"NAIVE   hints now: '{hints}' - the other writer's change is gone and nothing said so")
    before, post = _stage_stale(work)
    _say("GUARDED restore with the read-back folder of the same push:")
    res2 = restore(work, "uat", before, post, True, out=_indent)
    hints2 = Store.load(work, "uat").get("profiles", "form_a.profile_v1")["payload"]["hints"]
    _say(f"GUARDED hints now: '{hints2}' - untouched")
    _say("CAUGHT BY: comparing the live items with the read-back taken right after the push.")
    return (hints == "hint set 2" and res1["outcome"] == "clean" and res2["outcome"] == "refused_stale"
            and hints2.startswith("hint set 5"))


def fault_filter_omitted(work: Path) -> bool:
    _head("filter_omitted", "Intent: push the feature configs of one form to production. The --filter option was left out.")
    _prep(work, prod=True)
    before = Store.load(work, "prod")
    lines, out = _quiet()
    run_features(work, "prod", None, False, out)
    after = Store.load(work, "prod")
    delta = diff_items(before.scan("features"), after.scan("features"))
    _say(f"NAIVE   uploaded {_uploaded(lines)} item(s) across every folder (intended: 2)")
    _say(f"NAIVE   keys created: {len(delta['only_right'])}, replaced with different content: {len(delta['changed'])}")
    for key in delta["only_right"] + delta["changed"]:
        _indent(key)
    _say("NAIVE   the replaced item was a hand edit in production that git never knew: it is gone, with no backup")
    _prep(work, prod=True)
    _say("GUARDED safe_push without --filter:")
    res = safe_push(work, "prod", "prod", "TKT-B", "form_c.profile_v1", None, True, out=_indent)
    _say("CAUGHT BY: the declared-scope rule (step 3). Even then, compare the release files with a backup of LIVE production, not only with git.")
    return (len(delta["only_right"]) + len(delta["changed"]) > 2 and "c2#form_x|*#extraction" in delta["changed"]
            and res["outcome"] == "refused")


def fault_pushed_before_code(work: Path) -> bool:
    _head("pushed_before_code", "TKT-C needs the code feature validator_hints_v2. Production code does not have it yet.")
    _prep(work, prod=True)
    run_profile(work, "prod", "form_b.profile_v1", False, _quiet()[1])
    run_features(work, "prod", "c1#form_b", False, _quiet()[1])
    problems = service_job(Store.load(work, "prod"), "form_b.profile_v1", "c1#form_b")
    _say("NAIVE   both pushes printed Uploaded; the real job now:")
    for p in problems:
        _indent(f"FAIL - {p}")
    _prep(work, prod=True)
    _say("GUARDED safe_push:")
    res = safe_push(work, "prod", "prod", "TKT-C", "form_b.profile_v1", "c1#form_b", True, out=_indent)
    _say("CAUGHT BY: step 4, 'is the code the config needs live?'. Deploy code first, then config.")
    return bool(problems) and res["outcome"] == "refused" and res["step"] == 4


def fault_leftovers_after_restore(work: Path) -> bool:
    _head("leftovers_after_restore", "TKT-B creates new items (a new form). Rolling back means restoring the backup taken before the push.")
    _prep(work, code_uat=True)
    res = safe_push(work, "uat", "uat", "TKT-B", "form_c.profile_v1", "c1#form_c", True, out=lambda m: None)
    before = evidence_dir(work, "TKT-B", "before", "uat")
    post = evidence_dir(work, "TKT-B", "after", "uat")
    _say(f"push: {res['outcome']}; the backup holds 0 item(s) of the new form (it did not exist)")
    _say("RESTORE dry run:")
    dry = restore(work, "uat", before, post, False, out=_indent)
    _say("RESTORE --confirm:")
    rest = restore(work, "uat", before, post, True, out=_indent)
    live = not service_job(Store.load(work, "uat"), "form_c.profile_v1", "c1#form_c")
    _say(f"job for the new form after the 'rollback': {'still runs (the new form is still live)' if live else 'fails'}")
    _say("RESTORE --confirm --delete-leftovers (the manual step the plan must name):")
    fin = restore(work, "uat", before, post, True, True, out=_indent)
    gone = bool(service_job(Store.load(work, "uat"), "form_c.profile_v1", "c1#form_c"))
    _say(f"job for the new form after the manual delete: {'fails, as intended' if gone else 'still runs'}")
    _say("CAUGHT BY: the leftovers report and a read-back. HYPOTHESIS of page 7: the real restore may behave the same; ask DevOps.")
    return (res["outcome"] == "verified" and dry["exit"] == EXIT_FAIL and rest["outcome"] == "leftovers"
            and live and fin["outcome"] == "clean" and gone)


FAULTS: dict[str, Callable[[Path], bool]] = {
    "missing_feature_config": fault_missing_feature_config,
    "wrong_value_type": fault_wrong_value_type,
    "wrong_branch": fault_wrong_branch,
    "stale_backup": fault_stale_backup,
    "filter_omitted": fault_filter_omitted,
    "pushed_before_code": fault_pushed_before_code,
    "leftovers_after_restore": fault_leftovers_after_restore,
}


def run(name: str, work: Path) -> bool:
    if name not in FAULTS:
        raise DemoError(f"unknown fault '{name}' (choose from: {', '.join(FAULTS)}, list or all)")
    ok = FAULTS[name](work)
    _say(f"FAULT {name}: {'reproduced and caught as designed' if ok else 'UNEXPECTED behaviour'}")
    _say()
    return ok


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 as designed, 1 unexpected, 2 bad usage.")
    parser.add_argument("--work", default=None)
    parser.add_argument("name", nargs="?", default="all", help="fault name, 'list' or 'all'")
    args = parser.parse_args(argv)
    work = work_dir(args.work)
    try:
        if args.name == "list":
            for n in FAULTS:
                print(n)
            return EXIT_OK
        names = list(FAULTS) if args.name == "all" else [args.name]
        results = [run(n, work) for n in names]
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE
    return EXIT_OK if all(results) else EXIT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
