#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands.

Every command below is run from the demo root with the same fixed seeds, and its real output (and exit code) is
written into EXPECTED_OUTPUT.md. With --check nothing is written and the exit code is 1 when the file on disk is
out of date (the test suite uses this, so the documented output cannot silently go stale).

Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DEMO_ROOT  # noqa: E402

TARGET = DEMO_ROOT / "EXPECTED_OUTPUT.md"

# (heading, what to notice, arguments after tools/)
MOMENTS: list[tuple[str, str, list[str]]] = [
    ("The world", "Forty invented documents, three layouts, eight scored fields. Layout B prints the table field higher than the crops assume; "
     "layout C has no table and no witness row. Every error rate is invented.",
     ["run_demo.py", "world"]),
    ("The levers", "Six levers ordered by cost, blast radius and undo. A scenario is a chain of levers.",
     ["run_demo.py", "levers"]),
    ("A scenario in detail", "One config: its rules per lane, crops, margin and simulated latency.",
     ["run_demo.py", "levers", "--scenario", "crop_edge"]),
    ("The rule engine", "Seventeen real rule types, worked examples, order is semantics, a typo is loud.",
     ["run_demo.py", "rules"]),
    ("Merge semantics", "Lane B's null replaces Lane A unless the crop failed; the legacy merge hides the miss; each lane has its own rules.",
     ["run_demo.py", "merge"]),
    ("Trace one document through two lanes", "Layout B document: the table crop reads nothing, and that null replaces Lane A's correct value.",
     ["run_demo.py", "merge", "--doc", "D004", "--scenario", "second_lane_failures"]),
    ("Evaluate the raw baseline", "Per field, per layout, blank false positives. The format fields are the cheapest to fix.",
     ["run_demo.py", "evaluate", "--scenario", "baseline"]),
    ("Evaluate the second lane without Lane B rules", "Lane B values arrive unformatted and replace Lane A's clean ones: 22 regressions.",
     ["run_demo.py", "evaluate", "--scenario", "second_lane", "--against", "shipping_rules"]),
    ("Ladder: a symptom", "Order of levers for a handwriting problem, with cost and undo.",
     ["run_demo.py", "ladder", "--symptom", "handwriting_limit"]),
    ("Ladder: measured from a field", "The checkbox looks like an empty-read problem but most of its errors are removed by rules first.",
     ["run_demo.py", "ladder", "--field", "tickMark"]),
    ("A/A control", "The same configuration on both sides: the verdict must not be PASS. One flipped cell is noise-sized.",
     ["run_demo.py", "ab", "--candidate", "shipping_rules"]),
    ("A/B: rules against the raw baseline", "A huge gain, yet one document regressed in every repeat: INCONCLUSIVE until someone looks at it.",
     ["run_demo.py", "ab", "--baseline", "baseline", "--candidate", "shipping_rules"]),
    ("A/B: the same, with the regression accepted in writing", "The owner has read the document and accepts it: PASS (not approval).",
     ["run_demo.py", "ab", "--baseline", "baseline", "--candidate", "shipping_rules", "--accept", "D009:witnessName"]),
    ("A/B: rules in the wrong order", "The target improves but the field the rules should fix is now worse than the raw baseline.",
     ["run_demo.py", "ab", "--baseline", "baseline", "--candidate", "rules_wrong_order"]),
    ("A/B: second lane for the handwriting field, first pass (1 + 1)", "One repeat each: a screen, never PASS or FAIL. Gains at least 2 points, "
     "so the hint is CONTINUE: audit, then 3 + 3.",
     ["run_demo.py", "ab", "--candidate", "crop_edge", "--target", "witnessName", "--repeats", "1"]),
    ("A/B: second lane for the handwriting field (3 + 3)", "Target improved beyond the noise band, no gate failed: PASS.",
     ["run_demo.py", "ab", "--candidate", "crop_edge", "--target", "witnessName"]),
    ("A/B: second lane with Lane B but no Lane B rules", "Whole-form FAIL: Lane B values are unformatted and override Lane A.",
     ["run_demo.py", "ab", "--candidate", "second_lane"]),
    ("A/B: second lane, crops calibrated on layout A", "Layout B's table field is empty after the merge: the regression gate fails.",
     ["run_demo.py", "ab", "--candidate", "second_lane_rules"]),
    ("A/B: crop margin instead of an edge", "Reaches layout B, but taller crops add distractors: the field gate fails.",
     ["run_demo.py", "ab", "--candidate", "crop_margin"]),
    ("A/B: one edge moved", "The cheap, narrow fix: PASS.",
     ["run_demo.py", "ab", "--candidate", "crop_edge"]),
    ("A/B: shared-prompt hint for one field", "The target improves; other fields flip deterministically: FAIL.",
     ["run_demo.py", "ab", "--candidate", "hint_shared_a", "--target", "witnessName"]),
    ("A/B: a hint that names the reported document", "The reported document is fixed, three others regress in every repeat: FAIL.",
     ["run_demo.py", "ab", "--candidate", "hint_overfit", "--target", "witnessName"]),
    ("A/B: a default for the blank-expected field", "Blank false positives explode: FAIL.",
     ["run_demo.py", "ab", "--candidate", "rules_default_remarks"]),
    ("A/B: a stronger model", "PASS on accuracy; look at the latency line: the owner decides.",
     ["run_demo.py", "ab", "--candidate", "strong_model"]),
    ("A/B: DPI on a whole-page profile", "A dead parameter: same configuration under another name, so the result is an A/A. It does not pass.",
     ["run_demo.py", "ab", "--candidate", "dpi_lane_a"]),
    ("A/B: the current merge against the legacy merge", "Switching to the current null rule exposes crop misses that the legacy merge hid.",
     ["run_demo.py", "ab", "--baseline", "second_lane_legacy", "--candidate", "second_lane_failures"]),
    ("The escalation loop", "View, adjust, predict without the field, audit, repeat or stop. Three rounds, then a negative result.",
     ["run_demo.py", "ladder", "--escalate"]),
    ("The four traps", "Reported document, contagion, a pin from wrong ground truth, empty versus wrong by layout.",
     ["run_demo.py", "traps"]),
]


def run(args: list[str]) -> tuple[str, int]:
    """Run ``python3 -B tools/<args>`` from the demo root; return (stdout+stderr, exit code)."""
    result = subprocess.run([sys.executable, "-B", str(DEMO_ROOT / "tools" / args[0]), *args[1:]],
                            capture_output=True, text=True, cwd=DEMO_ROOT, check=False)
    return (result.stdout + result.stderr).rstrip("\n"), result.returncode


def build() -> str:
    """Run every command and return the Markdown text."""
    parts = [
        "# Expected output\n",
        "Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below and writes this file). "
        "All commands run from the `lever_simulator_demo/` folder. Seeds are fixed and nothing depends on the date, so the output "
        "is the same on any day. All data is synthetic. **SIMULATION: effect sizes are invented.** "
        "A non-zero exit code is part of the lesson (1 FAIL, 3 INCONCLUSIVE) and is shown under each block.\n",
    ]
    for number, (heading, notice, args) in enumerate(MOMENTS, 1):
        output, code = run(args)
        command = "python3 -B tools/" + " ".join(args)
        parts.append(f"## {number}. {heading}\n")
        parts.append(f"{notice}\n")
        parts.append(f"```\n$ {command}\n{output}\n```\n")
        parts.append(f"Exit code: {code}\n")
    return "\n".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 ok, 1 out of date (--check), 2 bad usage.")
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
