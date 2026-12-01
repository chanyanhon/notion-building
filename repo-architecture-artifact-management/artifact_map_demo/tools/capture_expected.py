#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the tools.

Runs the clean health check, the pre-commit subset and every planted fault
(each in a temporary copy, with --today 2026-11-26 for determinism) and writes
the real output into EXPECTED_OUTPUT.md. With --check it writes nothing and
exits 1 when the file on disk is out of date (the test suite uses this, so the
documented output cannot silently go stale).

Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DEMO_ROOT, run_main  # noqa: E402

TODAY = "2026-11-26"
TARGET = DEMO_ROOT / "EXPECTED_OUTPUT.md"

# fault -> what to notice
NOTICE = {
    "drift": "The mirror file was edited by hand. Only the mirror check fails, and it prints both hashes and the fix.",
    "copy-drift": "A project config copy was edited. The registry hash still equals the owner, so the tool says the copy was edited by hand.",
    "leak": "Two rules fire on one line. The report gives file, line, rule and length, never the value.",
    "leak-value": "A document value from the local list was found in a tracked doc. Again the value is masked.",
    "stale-doc": "A page not reviewed for 117 days. Freshness is a rule, not a hope.",
    "dead-ref": "A doc points at a file that does not exist. The line number is reported.",
    "unregistered-folder": "A folder without a map entry has no owner. The map check names it.",
    "missing-owner": "An entry with an empty owner fails. No owner, no entry.",
    "stale-map-date": "A map entry not re-verified for 86 days (limit 30).",
    "ignored-but-tracked": "Removing the ignore rules makes case folders trackable. The map check and the privacy check both catch it.",
}


def run(args: list[str], tmp_root: Path) -> str:
    """Run a tool from the demo root; return stdout+stderr with the temp path replaced by /tmp."""
    result = subprocess.run([sys.executable, *args], capture_output=True, text=True,
                            cwd=DEMO_ROOT, check=False)
    text = result.stdout + result.stderr
    # Longest first: the resolved path (/private/var/...) contains the short one (/var/...).
    for variant in sorted({str(tmp_root), str(tmp_root.resolve())}, key=len, reverse=True):
        text = text.replace(variant, "/tmp")
    return text.rstrip("\n")


def block(command: str, output: str) -> str:
    return f"```\n$ {command}\n{output}\n```\n"


def build() -> str:
    """Run everything and return the Markdown text."""
    # Import here so the module can be imported without side effects.
    from plant import FAULTS

    parts = [
        "# Expected output\n",
        "Real output captured by `python3 tools/capture_expected.py` (it runs every command below and "
        "writes this file). All commands run from the `artifact_map_demo/` folder with "
        f"`--today {TODAY}` so the age checks give the same result on any day. Planted copies live in "
        "a temporary folder; the folder is shown as `/tmp/planted_workspace`.\n",
        "## 1. Clean workspace, full health check\n",
        block(f"python3 tools/run_health_checks.py --today {TODAY}",
              run(["tools/run_health_checks.py", "--today", TODAY], Path("/nonexistent"))),
        "## 2. Clean workspace, pre-commit subset\n",
        block(f"python3 tools/run_health_checks.py --today {TODAY} --pre-commit",
              run(["tools/run_health_checks.py", "--today", TODAY, "--pre-commit"], Path("/nonexistent"))),
    ]
    number = 3
    for fault in FAULTS:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            out = tmp_root / "planted_workspace"
            parts.append(f"## {number}. Planted fault: {fault}\n")
            parts.append(f"{NOTICE[fault]}\n")
            parts.append(block(f"python3 tools/plant.py {fault} --out /tmp/planted_workspace",
                               run(["tools/plant.py", fault, "--out", str(out)], tmp_root)))
            parts.append(block(
                f"python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today {TODAY}",
                run(["tools/run_health_checks.py", "--workspace", str(out), "--today", TODAY], tmp_root)))
            if fault == "drift":
                parts.append("Repair: the mirror is derived, so refresh it from the original.\n")
                parts.append(block("python3 tools/check_mirror.py --workspace /tmp/planted_workspace --write",
                                   run(["tools/check_mirror.py", "--workspace", str(out), "--write"], tmp_root)))
            if fault == "copy-drift":
                parts.append("Repair: refresh the copy from its owner.\n")
                parts.append(block("python3 tools/check_project_copies.py --workspace /tmp/planted_workspace --write",
                                   run(["tools/check_project_copies.py", "--workspace", str(out), "--write"], tmp_root)))
        number += 1
    return "\n".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 ok, 1 out of date (--check), 2 bad usage.")
    parser.add_argument("--check", action="store_true",
                        help="do not write; exit 1 if EXPECTED_OUTPUT.md is out of date")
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
    raise SystemExit(run_main(main))
