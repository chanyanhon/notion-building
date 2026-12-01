#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands.

Every command below is run from the demo root, in order, against one fresh temporary work folder
(DEMO_WORK), and its real output (and exit code) is written into EXPECTED_OUTPUT.md. With --check
nothing is written and the exit code is 1 when the file on disk is out of date (the test suite
uses this, so the documented output cannot silently go stale).
check_parity.py is NOT part of this file: it needs the real repository next to the demo.

Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DEMO_ROOT  # noqa: E402

TARGET = DEMO_ROOT / "EXPECTED_OUTPUT.md"
RD = "run_demo.py"
SAFE_B = [RD, "safe-push", "--env", "uat", "--login", "uat", "--ticket", "TKT-B", "--profile-id", "form_c.profile_v1", "--filter", "c1#form_c"]

# (heading, what to notice, arguments after tools/)
MOMENTS: list[tuple[str, str, list[str]]] = [
    ("Rebuild the synthetic world", "Three environment stores and one repository, all invented (SIMULATION). prod is behind uat, uat is behind develop; dev and prod each carry one hand edit that git does not know.",
     [RD, "reset"]),
    ("State", "Item counts per environment and the branch heads. dev supports the new code feature; uat and prod do not yet.",
     [RD, "state"]),
    ("The promotion histories", "Seven named histories for the promotion check.",
     [RD, "scenarios"]),
    ("Promotion check: SAFE", "uat is an ancestor of develop and both promoted commits belong to the listed tickets. Exit 0.",
     [RD, "promote", "--scenario", "safe"]),
    ("Promotion check: REVIEW", "Fast-forward is possible, but a commit of an unlisted ticket would come along. Exit 0: a person decides.",
     [RD, "promote", "--scenario", "review"]),
    ("Promotion check: NOTHING", "Nothing to promote. Exit 1 (the real script also exits 1 here).",
     [RD, "promote", "--scenario", "nothing"]),
    ("Promotion check: BLOCKED by a rebased copy", "The content difference is small, but uat holds a copy of TKT-A with a different hash, so the check sees a commit only on uat. Exit 1.",
     [RD, "promote", "--scenario", "blocked_rebased_copy"]),
    ("Promotion check: BLOCKED by a uat-only commit", "A commit that exists nowhere else. Exit 1.",
     [RD, "promote", "--scenario", "blocked_uat_only"]),
    ("Promotion check: BLOCKED after a merge commit", "Merging without fast-forward leaves a commit that the source lacks. Exit 1.",
     [RD, "promote", "--scenario", "merged_no_ff"]),
    ("Promotion check: after the back-merge", "The same history after uat was merged back into develop: NOTHING. The rule 'back-merge after a merge' is what removes the BLOCKED state.",
     [RD, "promote", "--scenario", "after_back_merge"]),
    ("Init-script-like push, dry run, profile only", "The script prints what it would put and nothing else: no diff against the live item, no branch, no environment check. The reminder at the end is the only hint that a second table exists.",
     [RD, "reset"]),
    ("", "", [RD, "push", "profile", "--login", "uat", "--profile-id", "form_c.profile_v1", "--dry-run"]),
    ("Init-script-like push, dry run, no filter", "Without --filter every folder is listed. Eight items for a change that touched one form.",
     [RD, "push", "features", "--login", "uat", "--dry-run"]),
    ("Backup before, push, backup after, diff", "The snapshot of a brand new form holds 0 items. After the (unguarded) profile push the diff lists exactly one key. Exit 1 means 'differences', which is what you expect here.",
     [RD, "snapshot", "backup", "--env", "uat", "--ticket", "TKT-B", "--filter", "form_c", "--label", "before"]),
    ("", "", [RD, "push", "profile", "--login", "uat", "--profile-id", "form_c.profile_v1"]),
    ("", "", [RD, "snapshot", "backup", "--env", "uat", "--ticket", "TKT-B", "--filter", "form_c", "--label", "after"]),
    ("", "", [RD, "snapshot", "diff", "evidence/TKT-B/config_before_uat", "evidence/TKT-B/config_after_uat"]),
    ("Profile check after the unguarded push", "The check passes: the item exists and equals the file. It says nothing about the feature configs.",
     [RD, "parity", "check", "--env", "uat", "--profile-id", "form_c.profile_v1", "--compare-local"]),
    ("A real job after the unguarded push", "The simulated service job fails: both feature configs are missing. Exit 1.",
     [RD, "job", "run", "--env", "uat", "--profile-id", "form_c.profile_v1", "--filter", "c1#form_c"]),
    ("Parity: dev against uat", "Four kinds of drift: items only in dev (the new form's feature configs), a profile that differs (TKT-C is not in uat), a feature config that differs (the hand edit in dev) and different code support. Exit 1.",
     [RD, "parity", "envs", "dev", "uat"]),
    ("Parity: prod against its branch", "The hand edit in production shows as a differing item; git does not know it. Exit 1.",
     [RD, "parity", "git", "--env", "prod", "--ref", "main"]),
    ("Safe push: refused (no feature folder)", "Refused at step 3. Nothing was written. Exit 1.",
     [RD, "reset"]),
    ("", "", [RD, "git", "ff", "uat", "develop"]),
    ("", "", [RD, "git", "checkout", "uat"]),
    ("", "", [RD, "safe-push", "--env", "uat", "--login", "uat", "--ticket", "TKT-B", "--profile-id", "form_c.profile_v1"]),
    ("Safe push: refused (code not live)", "TKT-C needs a code feature that uat does not run yet. Refused at step 4. Exit 1.",
     [RD, "safe-push", "--env", "uat", "--login", "uat", "--ticket", "TKT-C", "--profile-id", "form_b.profile_v1", "--filter", "c1#form_b"]),
    ("Safe push: refused (login does not match)", "The exported login is prod but the environment named is uat. Refused at step 1. Exit 1.",
     [RD, "safe-push", "--env", "uat", "--login", "prod", "--ticket", "TKT-B", "--profile-id", "form_c.profile_v1", "--filter", "c1#form_c"]),
    ("Safe push: dry run", "Steps 1 to 5; the diff lists three new keys. Stops before writing. Exit 0.",
     [RD, "job", "deploy-code", "--env", "uat", "--feature", "validator_hints_v2"]),
    ("", "", SAFE_B),
    ("Safe push: confirmed", "Backup, push, read-back and one real job. Exit 0.",
     SAFE_B + ["--confirm"]),
    ("The release walkthrough", "Promotion, code before config, one ticket at a time to uat, parity, promotion to prod, pushes, the gate, and a rollback that leaves items behind. Each step prints its exit code.",
     [RD, "walkthrough"]),
    ("Fault 1: missing feature config", "Only the profile is pushed. The profile check passes; the job fails.",
     [RD, "faults", "missing_feature_config"]),
    ("Fault 2: wrong value type", "The file and the store agree, the local run passes, the service job fails. The backup restores the old state because the push only changed items.",
     [RD, "faults", "wrong_value_type"]),
    ("Fault 3: push from the wrong branch", "No branch check exists in the scripts; the parity audit finds the difference afterwards.",
     [RD, "faults", "wrong_branch"]),
    ("Fault 4: stale backup", "A restore without a read-back folder overwrites a later change and reports success.",
     [RD, "faults", "stale_backup"]),
    ("Fault 5: filter omitted", "Eight items uploaded for a two-item change, and a hand edit in production is replaced.",
     [RD, "faults", "filter_omitted"]),
    ("Fault 6: pushed before code", "The profile needs a code feature that production does not run yet.",
     [RD, "faults", "pushed_before_code"]),
    ("Fault 7: items left after a restore", "A restore that only puts items cannot remove what the push created. Rollback of a new form needs a named manual delete.",
     [RD, "faults", "leftovers_after_restore"]),
    ("Gate scenarios", "Six synthetic scenarios for the post-deployment regression gate.",
     [RD, "gate", "list"]),
    ("Gate: PASS on the boundary", "d_AA 1.50 %, d_PU 2.25 %, allowance 2.50 %, 6 flips against a limit of 6. Exit 0. This is evidence, not approval.",
     [RD, "gate", "run", "--scenario", "pass"]),
    ("Gate: one confirmed field flipped", "The aggregate numbers are calm; clause 2 still fails. Exit 1, and the agent's rule says to send that document twice more before any rollback talk.",
     [RD, "gate", "run", "--scenario", "confirmed_flip"]),
    ("Gate: drift", "40 stable cells read wrong in production: clauses 1 and 3 fail. Exit 1.",
     [RD, "gate", "run", "--scenario", "drift"]),
    ("Gate: leniency of a noisy band", "Noisy UAT repeats widen the allowance; 20 flips to wrong still pass. A property of the rule as written (series reading).",
     [RD, "gate", "run", "--scenario", "lenient_noise"]),
    ("Gate: differences only where there are no repeats", "Reported as 'cannot tell run-to-run variation from a change'; neither regression nor pass.",
     [RD, "gate", "run", "--scenario", "no_repeats_signal"]),
    ("Gate: only two UAT repeats", "The band cannot be measured: undecided. Exit 3.",
     [RD, "gate", "run", "--scenario", "two_repeats"]),
    ("Gate: the page 5 arithmetic from counts", "The formula with the ILLUSTRATIVE numbers of page 5, with 390 stable cells, consistent with d_AA = 6 cells (flip limit 6).",
     [RD, "gate", "worked-example"]),
]


def run(args: list[str], work: Path) -> tuple[str, int]:
    """Run ``python3 -B tools/<args>`` from the demo root; return (stdout+stderr, exit code)."""
    env = dict(os.environ, DEMO_WORK=str(work), PYTHONDONTWRITEBYTECODE="1")
    result = subprocess.run([sys.executable, "-B", str(DEMO_ROOT / "tools" / args[0]), *args[1:]],
                            capture_output=True, text=True, cwd=DEMO_ROOT, env=env, check=False)
    return (result.stdout + result.stderr).rstrip("\n"), result.returncode


def build() -> str:
    """Run every command and return the Markdown text."""
    parts = [
        "# Expected output\n",
        "Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below, in this order, "
        "against one fresh temporary work folder, and writes this file). "
        "All commands run from the `release_gate_demo/` folder. Commit ids are derived from the commit content, "
        "nothing depends on the date, so the output is the same on any day. "
        "**SIMULATION: every store, commit, ticket letter and number is invented.** "
        "Several moments consist of more than one command: the commands of one moment are shown one after the other. "
        "A non-zero exit code is part of the lesson (1 is BLOCKED, refused, FAIL or differences; 3 is undecided) and is shown under each block.\n",
    ]
    number = 0
    with tempfile.TemporaryDirectory(prefix="gate_demo_capture_") as tmp:
        work = Path(tmp) / "work"
        for heading, notice, args in MOMENTS:
            output, code = run(args, work)
            command = "python3 -B tools/" + " ".join(args)
            if heading:
                number += 1
                parts.append(f"## {number}. {heading}\n")
                parts.append(f"{notice}\n")
            parts.append(f"```\n$ {command}\n{output}\n```\n")
            parts.append(f"Exit code: {code}\n")
    return "\n".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 ok, 1 out of date (--check), 2 bad usage.")
    parser.add_argument("--check", action="store_true", help="do not write; exit 1 if EXPECTED_OUTPUT.md is out of date")
    args = parser.parse_args(argv)
    text = build()
    if args.check:
        current = TARGET.read_text(encoding="utf-8") if TARGET.is_file() else ""
        print("PASS" if current == text else "FAIL: EXPECTED_OUTPUT.md is out of date; run capture_expected.py")
        return 0 if current == text else 1
    TARGET.write_text(text, encoding="utf-8")
    print(f"wrote {TARGET.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
