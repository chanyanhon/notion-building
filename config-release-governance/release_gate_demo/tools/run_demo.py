#!/usr/bin/env python3
"""Single entry point of the release gate demo (SIMULATION; stdlib only; everything synthetic).

Subcommands (run from the demo folder, `python3 -B tools/run_demo.py <subcommand> ...`):
  reset                     rebuild the synthetic world in ./work (repo + dev/uat/prod stores)
  state                     branches, checkout and store sizes
  scenarios                 the named promotion histories
  promote [--scenario N]    the promotion check (on ./work/repo.json, or on a named history)
  git ...                   tiny git simulation: log, state, checkout, ff, merge, edit      (gitsim.py)
  push profile|features     init-script-like push, no safety rails                          (push.py)
  safe-push                 push with backup, dry-run diff, branch check, read-back, job    (safe_push.py)
  snapshot backup|diff      backup and compare                                              (snapshot.py)
  parity envs|git|check     drift audit and profile check                                   (parity.py)
  rollback                  restore a backup, report leftovers and stale items              (rollback.py)
  job run|deploy-code       simulated real job; simulated code deploy                       (job.py)
  gate run|list|worked-example   the post-deployment regression gate                        (gate.py)
  faults [name|all|list]    seven fault injections, naive versus guarded                    (faults.py)
  walkthrough               the whole story: promote, push to uat, promote to prod, push, gate, roll back

Exit codes: those of the tool that ran (0 ok / PASS / SAFE / verified, 1 refused / FAIL / BLOCKED /
differences, 2 bad usage, 3 undecided). `walkthrough` exits 1 if any step returns an unexpected code.
"""

from __future__ import annotations

import io
import contextlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import faults  # noqa: E402
import gate  # noqa: E402
import gitsim  # noqa: E402
import job  # noqa: E402
import parity  # noqa: E402
import promote_check  # noqa: E402
import push  # noqa: E402
import rollback  # noqa: E402
import safe_push  # noqa: E402
import seed  # noqa: E402
import snapshot  # noqa: E402
from common import ENVS, EXIT_FAIL, EXIT_OK, EXIT_USAGE, SIMULATION_NOTE, work_dir  # noqa: E402
from store import Store  # noqa: E402

PASS_THROUGH = {
    "git": gitsim.main, "push": push.main, "safe-push": safe_push.main, "snapshot": snapshot.main,
    "parity": parity.main, "rollback": rollback.main, "job": job.main, "gate": gate.main,
}


def _split_work(argv: list[str]) -> tuple[Path, list[str]]:
    """Take a leading --work out of argv so that tools receive it as a global option."""
    if "--work" in argv:
        i = argv.index("--work")
        return work_dir(argv[i + 1]), argv[:i] + argv[i + 2:]
    return work_dir(), argv


def cmd_reset(work: Path) -> int:
    seed.build_world(work)
    for stale in ("evidence", "scenario_repo.json"):
        path = work / stale
        if path.is_dir():
            import shutil
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    print(f"synthetic world rebuilt ({SIMULATION_NOTE})")
    print("branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop")
    print("stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod")
    return EXIT_OK


def cmd_state(work: Path) -> int:
    repo, stores = seed.load_world(work)
    print("repository:")
    for branch in ("main", "uat", "develop"):
        print(f"  {branch:<8} tip {repo.tip(branch)}  commits {len(repo.branches[branch])}")
    extra = sorted(set(repo.branches) - {"main", "uat", "develop"})
    for branch in extra:
        print(f"  {branch:<8} tip {repo.tip(branch)}  commits {len(repo.branches[branch])}")
    print(f"  checkout: {repo.checkout_branch}; uncommitted edits: {len(repo.dirty)}")
    print("environments:")
    for env in ENVS:
        s = stores[env]
        print(f"  {env:<5} profiles {s.count('profiles')}  features {s.count('features')}  code supports {s.code_features}")
    return EXIT_OK


def cmd_scenarios() -> int:
    print("Promotion histories (SIMULATION); run: promote --scenario NAME")
    for name, note in seed.SCENARIO_NOTES.items():
        print(f"  {name:<22} {note}")
    return EXIT_OK


def cmd_promote(work: Path, argv: list[str]) -> int:
    scenario = None
    rest = list(argv)
    if "--scenario" in rest:
        i = rest.index("--scenario")
        scenario = rest[i + 1] if i + 1 < len(rest) else None
        del rest[i:i + 2]
    if scenario is None:
        return promote_check.main(["--work", str(work), *rest])
    if scenario not in seed.SCENARIO_NOTES:
        print(f"ERROR: unknown scenario '{scenario}' (choose from: {', '.join(seed.SCENARIO_NOTES)})", file=sys.stderr)
        return EXIT_USAGE
    path = work / "scenario_repo.json"
    seed.scenario_repo(scenario).save(path)
    if "--tickets" not in rest:
        rest += ["--tickets", seed.SCENARIO_TICKETS[scenario]]
    print(f"scenario {scenario}: {seed.SCENARIO_NOTES[scenario]}")
    return promote_check.main(["--repo", str(path), *rest])


# --- walkthrough ---------------------------------------------------------------------------

STEPS: list[tuple[str, list[str], int, str]] = [
    ("Start from a known synthetic world", ["reset"], 0, "Three environments; prod is behind uat, uat is behind develop."),
    ("Promotion check develop -> uat", ["promote", "--tickets", "TKT-B,TKT-C"], 0, "SAFE: uat is an ancestor of develop; both commits belong to the listed tickets."),
    ("Complete the promotion (Rebase and fast-forward)", ["git", "ff", "uat", "develop"], 0, "uat and develop now show the same head."),
    ("Code for TKT-C reaches uat first", ["job", "deploy-code", "--env", "uat", "--feature", "validator_hints_v2"], 0, "Code before config (page 3)."),
    ("Check out the target branch", ["git", "checkout", "uat"], 0, "A clean checkout of uat, never a feature branch."),
    ("TKT-B to uat: dry run", ["safe-push", "--env", "uat", "--login", "uat", "--ticket", "TKT-B", "--profile-id", "form_c.profile_v1", "--filter", "c1#form_c"], 0, "Three NEW keys: a new form. Stops before writing."),
    ("TKT-B to uat: confirmed", ["safe-push", "--env", "uat", "--login", "uat", "--ticket", "TKT-B", "--profile-id", "form_c.profile_v1", "--filter", "c1#form_c", "--confirm"], 0, "Backup, push, read-back, one job."),
    ("TKT-C to uat", ["safe-push", "--env", "uat", "--login", "uat", "--ticket", "TKT-C", "--profile-id", "form_b.profile_v1", "--filter", "c1#form_b", "--confirm"], 0, "One ticket at a time; code was deployed first."),
    ("uat against git", ["parity", "git", "--env", "uat", "--ref", "uat"], 0, "Identical: uat holds what branch uat says."),
    ("Promotion check uat -> main", ["promote", "--source", "uat", "--target", "main", "--tickets", "TKT-A,TKT-B,TKT-C"], 0, "Three commits go to production."),
    ("Complete the promotion to main", ["git", "ff", "main", "uat"], 0, "The pull request, simulated."),
    ("Code reaches production", ["job", "deploy-code", "--env", "prod", "--feature", "validator_hints_v2"], 0, "Deploy time is recorded in a real release."),
    ("Check out main", ["git", "checkout", "main"], 0, "The push source for prod is main (a pinned commit in the real release)."),
    ("TKT-A to prod", ["safe-push", "--env", "prod", "--login", "prod", "--ticket", "TKT-A", "--profile-id", "form_a.profile_v1", "--filter", "c1#form_a", "--confirm"], 0, "A changed profile; features unchanged."),
    ("TKT-B to prod", ["safe-push", "--env", "prod", "--login", "prod", "--ticket", "TKT-B", "--profile-id", "form_c.profile_v1", "--filter", "c1#form_c", "--confirm"], 0, "A new form again."),
    ("TKT-C to prod", ["safe-push", "--env", "prod", "--login", "prod", "--ticket", "TKT-C", "--profile-id", "form_b.profile_v1", "--filter", "c1#form_b", "--confirm"], 0, "Code is live, so the job runs."),
    ("Post-deployment gate", ["gate", "run", "--scenario", "pass"], 0, "Evidence for the owner's verdict, not approval."),
    ("Rollback of TKT-B: dry run", ["rollback", "--login", "prod", "--backup", "evidence/TKT-B/config_before_prod", "--post", "evidence/TKT-B/config_after_prod"], 1, "Exit 1: the backup is empty; the new form's three items are leftovers."),
    ("Rollback of TKT-B: restore only", ["rollback", "--login", "prod", "--backup", "evidence/TKT-B/config_before_prod", "--post", "evidence/TKT-B/config_after_prod", "--confirm"], 1, "Restored with leftovers: the new form is still live."),
    ("Rollback of TKT-B: manual delete step", ["rollback", "--login", "prod", "--backup", "evidence/TKT-B/config_before_prod", "--post", "evidence/TKT-B/config_after_prod", "--confirm", "--delete-leftovers"], 0, "Clean read-back; this step is not in the init scripts."),
]


def cmd_walkthrough(work: Path) -> int:
    print(f"WALKTHROUGH ({SIMULATION_NOTE})")
    bad = 0
    for number, (title, argv, expected, note) in enumerate(STEPS, 1):
        print(f"\n--- {number}. {title}")
        print(f"$ python3 tools/run_demo.py {' '.join(argv)}")
        code = main(["--work", str(work), *argv])
        print(f"[exit {code}] {note}")
        if code != expected:
            print(f"UNEXPECTED exit code (expected {expected})")
            bad += 1
    print(f"\nWALKTHROUGH {'COMPLETE' if not bad else f'FINISHED WITH {bad} UNEXPECTED STEP(S)'}")
    return EXIT_OK if not bad else EXIT_FAIL


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    work, argv = _split_work(argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return EXIT_OK if argv else EXIT_USAGE
    cmd, rest = argv[0], argv[1:]
    if cmd == "reset":
        return cmd_reset(work)
    if cmd == "state":
        return cmd_state(work)
    if cmd == "scenarios":
        return cmd_scenarios()
    if cmd == "promote":
        return cmd_promote(work, rest)
    if cmd == "walkthrough":
        return cmd_walkthrough(work)
    if cmd == "faults":
        return faults.main(["--work", str(work), *rest])
    if cmd == "gate":
        return gate.main(rest)
    if cmd in PASS_THROUGH:
        return PASS_THROUGH[cmd](["--work", str(work), *rest])
    print(f"ERROR: unknown subcommand '{cmd}'. Run with --help.", file=sys.stderr)
    return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
