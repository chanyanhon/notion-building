#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands.

Every command below is run from the demo root, in order, against one fresh temporary work folder (DEMO_WORK),
and its real output (and exit code) is written into EXPECTED_OUTPUT.md. With --check nothing is written and the
exit code is 1 when the file on disk is out of date (the test suite uses this, so the documented output cannot
silently go stale). check_parity.py is NOT part of this file: it needs the real repository.

Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "EXPECTED_OUTPUT.md"
RD, CASE = "run_demo.py", "case.py"
GENERIC = "workflows/generic_10_steps.json"

# (heading, what to notice, script and arguments after tools/)
MOMENTS: list[tuple[str, str, list[str]]] = [
    ("The workflow", "Nine phases, 30 steps, 9 flagged for approval. Five steps are marked 'added later' so that older records without them stay valid. The tracker gate needs the steps listed.",
     [RD, "workflow"]),
    ("The rules", "The classes of message a save can refuse. The last class stands for one rule per pair in `done_requires`. The advisory gaps are listed at the end: the machine checks that a field exists, not that it is true.",
     [RD, "rules"]),
    ("One small change per rule class", "Each row changes a clean record in memory and shows the classes that fire. Rows that say 'passes' are the advisory gaps: a placeholder reason, an approver label, an older case without the later steps.",
     [RD, "scenarios"]),
    ("The synthetic dataset ledgers", "A plan may pin a dataset version. Pinning an older frozen version is refused unless a decision named dataset_version is recorded. A draft successor does not count.",
     [RD, "datasets"]),
    ("A new case and its checklist", "`new` makes the folder and 30 pending steps. `next` prints the checklist (markers: [ ] pending, [x] done, [-] skipped, [~] n_a, [approval] a human must say yes) and the next mandatory step.",
     [CASE, "new", "TKT-1", "--environment", "prod", "--component", "invoice", "--item", "totalAmount"]),
    ("", "", [CASE, "next", "TKT-1"]),
    ("The save refuses a contradiction (exit 1, nothing written)", "Skip without a reason, a DEV test before the DEV deploy, an approval with no approver.",
     [CASE, "step", "TKT-1", "p0_trace", "skipped"]),
    ("", "", [CASE, "step", "TKT-1", "p4_dev_test", "done"]),
    ("", "", [CASE, "step", "TKT-1", "p1_approval", "done"]),
    ("The same machine accepts a label", "Write a plan, name any approver, mark the step done: accepted. Nothing shows that a person approved.",
     [CASE, "plan", "TKT-1", "--variants", "baseline,candidate", "--documents", "5", "--repeats", "3", "--gates", "no regression", "--approver", "owner"]),
    ("", "", [CASE, "plan", "TKT-1", "--approved-by", "anyone"]),
    ("", "", [CASE, "step", "TKT-1", "p1_approval", "done"]),
    ("A skip with a reason", "A reason must exist; its meaning is not checked. The row shows [-] and the reason.",
     [CASE, "step", "TKT-1", "p0_trace", "skipped", "--reason", "n/a"]),
    ("The case record", "ids, statuses, decisions, step evidence; fixed toy dates (no real clock).",
     [CASE, "show", "TKT-1"]),
    ("Board and validate", "", [CASE, "list"]),
    ("", "", [CASE, "validate"]),
    ("A closed status needs every step resolved", "Refused with the list of pending steps.",
     [CASE, "update", "TKT-1", "--status", "closed"]),
    ("A generic 10-step workflow", "Same engine, another JSON file. The plan reminder names this workflow's own approval step.",
     [CASE, "--workflow", GENERIC, "new", "TKT-2"]),
    ("", "", [CASE, "--workflow", GENERIC, "plan", "TKT-2", "--approved-by", "anyone"]),
    ("A legacy case without a checklist", "Older records are left alone; --init adds the checklist.",
     [RD, "legacy", "TKT-9"]),
    ("", "", [CASE, "checklist", "TKT-9"]),
    ("", "", [CASE, "checklist", "TKT-9", "--init"]),
    ("A broken workflow file is rejected (exit 2)", "A file that is valid JSON but is not a workflow (here the project settings file) is a clean error, not a traceback.",
     [CASE, "--workflow", "projects/demo_project/project.json", "list"]),
    ("The walkthrough", "One contract ticket from intake to a refused close, in a temporary folder. Checklist lines are hidden to keep it short.",
     [RD, "walkthrough"]),
]


def run(args: list[str], work: Path) -> tuple[str, int]:
    env = dict(os.environ, DEMO_WORK=str(work), PYTHONDONTWRITEBYTECODE="1")
    for key in ("CASE_WORKFLOW", "DEMO_TODAY", "DEMO_LEDGER_ROOT"):
        env.pop(key, None)
    result = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / args[0]), *args[1:]],
                            capture_output=True, text=True, cwd=ROOT, env=env, check=False)
    return (result.stdout + result.stderr).rstrip("\n"), result.returncode


def elide_checklist(text: str) -> str:
    """Collapse each run of checklist lines (`[x] step ...`) into one marked line; everything else is kept."""
    out: list[str] = []
    run = 0
    for line in text.splitlines():
        if re.match(r"^\[.\] \S+ ", line):
            run += 1
            continue
        if run:
            out.append(f"[... {run} checklist lines omitted: same layout as the `next` output above ...]")
            run = 0
        out.append(line)
    if run:
        out.append(f"[... {run} checklist lines omitted ...]")
    return "\n".join(out)


def is_brief(args: list[str]) -> bool:
    """Commands that print the whole checklist after a change are shown without it (the first `next` shows it)."""
    if args[0] != CASE:
        return False
    words = [a for a in args[1:] if not a.startswith("-") and a != GENERIC]
    return bool(words) and (words[0] in ("step", "plan", "decide") or "--init" in args)


def build() -> str:
    parts = [
        "# Expected output\n",
        "Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below, in this order, "
        "against one fresh temporary work folder, and writes this file). All commands run from the "
        "`bugfix_workflow_demo/` folder. **SIMULATION**: a toy ticket workflow, invented tickets (TKT-n), no network, "
        "no tracker. The output has no timestamps and no random numbers, so it is the same on every run. Where a command "
        "prints the whole checklist again after a change, the repeated checklist lines are replaced by one marked line.\n",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for heading, note, args in MOMENTS:
            if heading:
                parts.append(f"\n## {heading}\n")
                if note:
                    parts.append(note + "\n")
            command = "python3 -B tools/" + " ".join(a if " " not in a else repr(a) for a in args)
            text, code = run(args, work)
            if is_brief(args):
                text = elide_checklist(text)
            parts.append(f"```\n$ {command}\n{text}\n[exit {code}]\n```\n")
    return "\n".join(parts).rstrip("\n") + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if EXPECTED_OUTPUT.md is out of date")
    args = parser.parse_args(argv)
    text = build()
    if args.check:
        current = TARGET.read_text(encoding="utf-8") if TARGET.exists() else ""
        if current != text:
            print("EXPECTED_OUTPUT.md is out of date; run: python3 -B tools/capture_expected.py")
            return 1
        print("EXPECTED_OUTPUT.md is up to date")
        return 0
    TARGET.write_text(text, encoding="utf-8")
    print(f"wrote {TARGET.name} ({len(MOMENTS)} commands)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
