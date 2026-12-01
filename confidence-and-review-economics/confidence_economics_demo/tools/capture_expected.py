#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands.

Every command below is run from the demo root with the same fixed seeds, and its real
output (and exit code) is written into EXPECTED_OUTPUT.md. With --check nothing is
written and the exit code is 1 when the file on disk is out of date (the test suite
uses this, so the documented output cannot silently go stale).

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
    ("The scenarios", "Seven named conditions. Each one changes one thing about the readers, the comparator or the failure mode.",
     ["run_demo.py", "scenarios"]),
    ("Compare tiers", "Same pairs, two comparators. The rows that differ are the normalised-only rows. Fuzzy rows are LOW in both: "
     "fuzzy never makes a value HIGH. The misplaced decimal is HIGH in the service comparator because the normalised tier strips punctuation.",
     ["run_demo.py", "compare"]),
    ("Page 4 worked example from counts", "82 / 3 / 10 / 5 reproduces the hand-computed table: 85.0, 15.0, 96.5, 3.0, 62.5, 66.7 percent, accuracy 92.0 and 3.0 review rows per caught error.",
     ["run_demo.py", "metrics", "--worked-example"]),
    ("Metrics: baseline", "Every rate shows its numerator and denominator. The per-field table shows the count next to every rate; a star marks a denominator below 30.",
     ["run_demo.py", "metrics"]),
    ("Metrics: stronger validator", "LOW rate and the false-alarm share fall. Escaped HIGH-wrong does not move: the primary is unchanged and the new reader does not remove values on which the two readers already agree.",
     ["run_demo.py", "metrics", "--scenario", "stronger_validator"]),
    ("Metrics: stricter comparator (same readers, experiment comparator)", "LOW rate rises, escaped HIGH-wrong falls: the trade-off, on the same cells.",
     ["run_demo.py", "metrics", "--comparator", "experiment"]),
    ("Metrics: shared bias", "Both readers make the same wrong read on some cells. HIGH precision falls and LOW error recall falls: agreement is not truth, and LOW cannot see these values.",
     ["run_demo.py", "metrics", "--scenario", "shared_bias"]),
    ("Metrics: truncated validator", "LOW rate jumps and documents with no validator output appear. The new LOW rows are caused by missing output, not by disagreement.",
     ["run_demo.py", "metrics", "--scenario", "truncated_validator"]),
    ("Metrics: region miss", "One field is LOW on most rows of two layout variants. The form-wide LOW rate moves much less than that field's own LOW rate.",
     ["run_demo.py", "metrics", "--scenario", "region_miss"]),
    ("Economics: the page 5 worked example", "The ILLUSTRATIVE rates of page 5 give totals 24,000 / 21,000 / 21,000 and a break-even cost of a wrong value of 4.",
     ["run_demo.py", "economics", "--source", "worked-example"]),
    ("Economics: measured rates, lenient vs strict comparator", "Same cells, two comparators. Under ILLUSTRATIVE parameters the decision flips at the printed break-even values: change them and the answer changes.",
     ["run_demo.py", "economics"]),
    ("Gate: baseline (condition gates and ILLUSTRATIVE business thresholds)", "The verified absolute gates, pooled over 3 repeats.",
     ["run_demo.py", "gate"]),
    ("Gate: shared bias", "Blocked on HIGH precision and escaped HIGH-wrong.",
     ["run_demo.py", "gate", "--scenario", "shared_bias"]),
    ("Gate: truncated validator", "Blocked: documents with no validator output are a gate of their own.",
     ["run_demo.py", "gate", "--scenario", "truncated_validator"]),
    ("A/B: A/A check (baseline against itself)", "The honest first test: no change, so the verdict must not be PASS. INCONCLUSIVE, with the noise band printed.",
     ["run_demo.py", "ab", "--candidate", "baseline"]),
    ("A/B: stronger validator", "Target LOW rate improved beyond the noise band and no gate fails: PASS (not approval).",
     ["run_demo.py", "ab", "--candidate", "stronger_validator"]),
    ("A/B: stronger validator, first pass only (1 + 1)", "One repeat per side: the spread is unknown, so the verdict cannot be PASS or FAIL.",
     ["run_demo.py", "ab", "--candidate", "stronger_validator", "--repeats", "1"]),
    ("A/B: stricter comparator (target: escaped HIGH-wrong)", "The target improves, but HIGH coverage drops by more than 2 points: FAIL. Rule: another lever, or the owner accepts the trade-off in writing.",
     ["run_demo.py", "ab", "--candidate", "stricter_comparator", "--target", "escaped_high_wrong"]),
    ("A/B: shared bias (target: escaped HIGH-wrong)", "Worse beyond the noise band, with several gates failing.",
     ["run_demo.py", "ab", "--candidate", "shared_bias", "--target", "escaped_high_wrong"]),
    ("A/B: normalisation fix (target: escaped HIGH-wrong)", "Format noise removed from both lanes: fewer values agree only after the normalised tier.",
     ["run_demo.py", "ab", "--candidate", "normalisation_fix", "--target", "escaped_high_wrong"]),
    ("A/B: truncated validator", "LOW rate worse, HIGH coverage drop beyond the limit: FAIL.",
     ["run_demo.py", "ab", "--candidate", "truncated_validator"]),
    ("Traps: form-wide denominator and tiny n", "Trap 1: form-wide PASS next to a field FAIL. Trap 2: 3 of 3 LOW is 100 percent on 3 rows, and the 95 percent interval is wide.",
     ["run_demo.py", "traps"]),
    ("Data files are reproducible", "The generator reproduces data/ exactly.",
     ["generate_data.py", "--check"]),
    ("Score the generated cells file", "Same numbers as the baseline metrics above: the CSV holds every cell of the baseline, seed 1.",
     ["run_demo.py", "metrics", "--cells-csv", "data/baseline_cells.csv"]),
]


def run(args: list[str]) -> tuple[str, int]:
    """Run ``python3 tools/<args>`` from the demo root; return (stdout+stderr, exit code)."""
    result = subprocess.run([sys.executable, str(DEMO_ROOT / "tools" / args[0]), *args[1:]],
                            capture_output=True, text=True, cwd=DEMO_ROOT, check=False)
    return (result.stdout + result.stderr).rstrip("\n"), result.returncode


def build() -> str:
    """Run every command and return the Markdown text."""
    parts = [
        "# Expected output\n",
        "Real output captured by `python3 tools/capture_expected.py` (it runs every command below and writes this file). "
        "All commands run from the `confidence_economics_demo/` folder. Seeds are fixed and nothing depends on the date, "
        "so the output is the same on any day. All data is synthetic; economics parameters are ILLUSTRATIVE and fictional. "
        "A non-zero exit code is part of the lesson (1 FAIL or blocked, 3 INCONCLUSIVE or provisional) and is shown under each block.\n",
    ]
    for number, (heading, notice, args) in enumerate(MOMENTS, 1):
        output, code = run(args)
        command = "python3 tools/" + " ".join(args)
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
