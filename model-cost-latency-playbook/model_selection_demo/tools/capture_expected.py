#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands.

Every command below is run from the demo root, and its real output (and exit code) is written into
EXPECTED_OUTPUT.md. With --check nothing is written and the exit code is 1 when the file on disk is out of date (the
test suite uses this, so the documented output cannot silently go stale). check_parity.py is NOT captured: its output
depends on the checkout next to the demo.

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
    ("The invented catalogue", "Six invented models, no real name. No column wins every axis: M1 is cheap and fast but weaker on handwriting, M4 is slow and expensive, M5 is the most accurate at low effort, M2 is cheap and unstable, M6 is weak on blank boxes.",
     ["run_demo.py", "catalogue"]),
    ("Routing audit with the current prefix table", "A config test: every reasoning-capable model must route to the reasoning family. Exit 0.",
     ["run_demo.py", "audit"]),
    ("Routing audit with the stale table", "The newest generation's prefix is missing: M5 silently becomes the default family. The audit turns that into exit code 1.",
     ["run_demo.py", "audit", "--stale"]),
    ("What one call sends: reasoning family (M5, effort low)", "Effort and a completion budget are sent; temperature is omitted.",
     ["run_demo.py", "route", "--model", "rz-m5", "--effort", "low"]),
    ("What one call sends: stale table", "Same call, same intent, different wire: no effort, no budget, temperature sent. Nothing raises.",
     ["run_demo.py", "route", "--model", "rz-m5", "--effort", "low", "--stale"]),
    ("Calls, cost and latency of a profile with a second lane", "Calls per document = primary + secondary + validator + secondary validator + bbox. The slowest path sets the latency (overlap); serial latency is shown for contrast. Cost is ILLUSTRATIVE.",
     ["run_demo.py", "calc", "--form", "form_x", "--primary", "M3:low", "--validator", "M5:low", "--bbox", "M1"]),
    ("A scan reviewed in two halves", "form_s has no second lane and 2 bbox calls per scan.",
     ["run_demo.py", "calc", "--form", "form_s", "--primary", "M3:low", "--validator", "M5:low", "--bbox", "M1"]),
    ("Bbox model in the reasoning family", "Same profile with the bbox model M5 under the current table: bbox calls drop to 0 and a note says why. No error anywhere.",
     ["run_demo.py", "calc", "--form", "form_x", "--primary", "M3:low", "--validator", "M1", "--bbox", "M5:low"]),
    ("Validator-only screening", "Accuracy, stability (cells that change between repeats), retries, latency and ILLUSTRATIVE cost per model. M4 runs 2 repeats, as an expensive model did in the recorded study. Screening ranks candidates; it approves nothing.",
     ["run_demo.py", "screen", "--repeats-for", "M4=2"]),
    ("Effort screening: low, medium, high and NO effort sent", "Higher effort costs latency and money for a small accuracy gain on this data; the last row is the provider default that a stale routing table would run.",
     ["run_demo.py", "screen", "--effort", "M5"]),
    ("Offline pairing and its check against full arms", "Cheap prediction of LOW rate and escaped HIGH-wrong from saved outputs, then the same numbers from full arms with fresh noise. M3 as its own validator gives almost no LOW rows and the most escaped HIGH-wrong: two readers with the same blind spots.",
     ["run_demo.py", "pair", "--check"]),
    ("Four-axis scorecard, gates and Pareto view", "Gates against the worst baseline run, with WITHIN_NOISE for violations inside the baseline spread. M3 and M2 fail the precision and escaped-HIGH-wrong gates; M4 fails p95 and cost; exit 0 when at least one candidate passes.",
     ["run_demo.py", "select"]),
    ("Decision record", "The template filled from the run: change, evidence, numbers, what is not covered, rollback, verification, and an explicit 'approval not given'.",
     ["run_demo.py", "decision"]),
    ("A/B: M5 as validator", "Target LOW rate improves beyond the noise band and every modelled gate passes: PASS (not approval).",
     ["run_demo.py", "ab", "--candidate", "M5:low"]),
    ("A/B: M3 as validator", "The target improves but escaped HIGH-wrong rises far beyond the baseline spread: FAIL. A better LOW rate is not a better pipeline.",
     ["run_demo.py", "ab", "--candidate", "M3:low"]),
    ("A/B: first pass only (1 + 1)", "One repeat per side: the spread is unknown, so the verdict can only be INCONCLUSIVE, whatever the gates say.",
     ["run_demo.py", "ab", "--candidate", "M5:low", "--repeats", "1"]),
    ("A/B: slow premium validator (target: latency p95)", "A reasoning model with a long tail fails the p95 and the cost gates.",
     ["run_demo.py", "ab", "--candidate", "M4:low", "--target", "latency_p95"]),
    ("A/A check: the baseline against itself", "The honest first test: no change, so the verdict must not be PASS.",
     ["run_demo.py", "ab"]),
    ("A/A noise made visible", "The same arm three times: every metric moves although nothing changed.",
     ["run_demo.py", "ab", "--noise"]),
    ("Execution contract and comparability", "Seven pairs of runs with the real verdict semantics: PASS, NOT_COMPARABLE for a mismatch, UNAVAILABLE for a missing item (which wins over a mismatch), and a blind spot: four documented attributes are not recorded.",
     ["run_demo.py", "contract"]),
    ("p95 by nearest rank", "With 5 to 20 documents p95 is the maximum or second largest value.",
     ["run_demo.py", "p95", "--ranks"]),
    ("Concurrency raises p95 without a slower model", "Same call latency (6 s mean); more documents in flight push the document p95 up through the semaphore and the limiter.",
     ["run_demo.py", "p95", "--sweep"]),
    ("Which limit binds", "Rate limit against slots: loosening the one that does not bind changes nothing.",
     ["run_demo.py", "p95", "--limits"]),
    ("Failure: unknown family", "A model labelled low ran at the provider default; accuracy, latency and cost all moved, and only the log probe and the routing audit see it.",
     ["run_demo.py", "failures", "unknown_family"]),
    ("Failure: the primary fails silently", "40 percent of documents have an empty or partial primary, the error list is empty, and the field-count check marks the arm BLOCKED (exit 1).",
     ["run_demo.py", "failures", "primary_outage"]),
    ("Failure: truncation", "Hidden reasoning tokens plus output tokens against the budget: truncation is never retried, and a truncated validator turns every cell LOW.",
     ["run_demo.py", "failures", "truncation"]),
    ("Failure: retry semantics", "3 attempts are 2 retries; non-retryable errors and truncation propagate at once; worst case for one call is about 906 s.",
     ["run_demo.py", "failures", "retry"]),
    ("Failure: stale cache", "Four log windows and the model verdicts: only MODEL_CONFIRMED lets an arm count. The arm that never served the candidate differs from the baseline only by noise.",
     ["run_demo.py", "failures", "stale_cache"]),
    ("Failure: bbox skipped after a prefix update", "Fixing the routing of the newest generation removes review images when that generation is the bbox model.",
     ["run_demo.py", "failures", "bbox_skip"]),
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
        "All commands run from the `model_selection_demo/` folder. Seeds are fixed and nothing depends on the date, "
        "so the output is the same on any day. Every model, number, price and latency is SIMULATION (prices and costs ILLUSTRATIVE). "
        "A non-zero exit code is part of the lesson (1 FAIL, NOT_COMPARABLE, BLOCKED or no candidate passes; 3 INCONCLUSIVE or UNAVAILABLE) "
        "and is shown under each block.\n",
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
