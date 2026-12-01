#!/usr/bin/env python3
"""Run all five health checks and print a summary table.

Checks (in this order): mirror, project-copies, workspace-map, privacy, docs.
Each runs as its own process, exactly as you would run it by hand.

--pre-commit runs only the cheap subset (workspace-map, privacy, docs), the way
a real git hook would, and says which checks the hook does NOT run. Run the
full set before you push.

Exit codes: 0 all passed, 1 at least one check failed, 2 bad usage.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (TOOLS_DIR, add_today_arg, add_workspace_arg,  # noqa: E402
                    require_workspace, run_main)

# (name, script, accepts --today)
CHECKS = (
    ("mirror", "check_mirror.py", False),
    ("project-copies", "check_project_copies.py", False),
    ("workspace-map", "check_workspace_map.py", True),
    ("privacy", "check_privacy.py", False),
    ("docs", "check_docs.py", True),
)
PRE_COMMIT = ("workspace-map", "privacy", "docs")
PROBLEM_LINE = re.compile(r"^\[(MISSING|EXTRA|CHANGED|DRIFT|MAP|PRIVACY|DOCS)\]")


def run_check(script: str, workspace: Path, today: str | None) -> tuple[int, list[str]]:
    """Run one tool; return (exit code, output lines)."""
    command = [sys.executable, str(TOOLS_DIR / script), "--workspace", str(workspace)]
    if today:
        command += ["--today", today]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    lines = (result.stdout + result.stderr).splitlines()
    return result.returncode, lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 all passed, 1 a check failed, 2 bad usage.")
    add_workspace_arg(parser)
    add_today_arg(parser)
    parser.add_argument("--pre-commit", action="store_true",
                        help="run only the cheap subset a git hook would run (workspace-map, privacy, docs)")
    args = parser.parse_args(argv)
    workspace = require_workspace(args.workspace)
    today = args.today.isoformat() if args.today else None

    selected = [c for c in CHECKS if not args.pre_commit or c[0] in PRE_COMMIT]
    rows, details, failed = [], [], False
    for name, script, uses_today in selected:
        code, lines = run_check(script, workspace, today if uses_today else None)
        status = lines[-1].strip() if lines and code in (0, 1) else "ERROR"
        count = sum(1 for line in lines if PROBLEM_LINE.match(line))
        rows.append((name, status, count))
        if code != 0:
            failed = True
            details.append((name, [line for line in lines if line.strip() not in {"PASS", "FAIL", "BLOCKED"}]))

    mode = "pre-commit subset" if args.pre_commit else "full"
    print(f"Health checks ({mode}) workspace={workspace.name}" + (f" today={today}" if today else ""))
    print(f"{'check':<16}{'result':<10}problems")
    for name, status, count in rows:
        print(f"{name:<16}{status:<10}{count}")
    for name, lines in details:
        print(f"\n--- {name} ---")
        for line in lines:
            print(line)
    if args.pre_commit:
        skipped = [c[0] for c in CHECKS if c[0] not in PRE_COMMIT]
        print(f"\nNot run by --pre-commit: {', '.join(skipped)}. They compare whole trees; run the "
              f"full check (without --pre-commit) before you push. The production hook also "
              f"leaves out the test suites and the config sync check.")
    print("\nOVERALL: " + ("FAIL" if failed else "PASS"))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(run_main(main))
