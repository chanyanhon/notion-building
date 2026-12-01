#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands.

Every command below is run from the demo root with the same fixed seeds, and its real output (and exit code) is written
into EXPECTED_OUTPUT.md. With --check nothing is written and the exit code is 1 when the file on disk is out of date (the
test suite uses this, so the documented output cannot silently go stale).

Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
TARGET = DEMO_ROOT / "EXPECTED_OUTPUT.md"

R = "run_demo.py"
MOMENTS: list[tuple[str, str, list[str]]] = [
    ("The scenarios", "Twelve injected situations; the generator, not the tools, knows which one you are looking at.",
     [R, "scenarios"]),
    ("A healthy trace", "Events are written at completion; the table subtracts duration_s to rebuild the timeline. The validator look-ahead "
     "runs in parallel. Note the dash records that carry no job id.", [R, "trace", "--scenario", "healthy", "--result"]),
    ("Healthy does not mean cleared", "No rule fires. The tool says so and refuses to call it an answer: a wrong value with a clean trace "
     "needs the original, the config snapshot and a reproduction.", [R, "detect", "--scenario", "healthy"]),
    ("What the real trace tool counts", "Six regular expressions over the events file, nothing else. The generic error marker also matches "
     "the ERROR-level [V3] FAILED line, without naming it; retries, waits and truncation are not counted.",
     [R, "trace", "--scenario", "silent_segment_failure", "--markers"]),
    ("Truncated validator: the trace", "Every primary validator segment failed, yet the lane event says success and the job is done. "
     "Exception texts are reduced to a category.", [R, "trace", "--scenario", "truncated_validator", "--result"]),
    ("Truncated validator: hypotheses", "Candidates, evidence, what is still needed. Not the comparator.",
     [R, "detect", "--scenario", "truncated_validator"]),
    ("Silent segment failure", "One segment failed and was swallowed; the job ended done with null fields. The lane field_count is only a hint.",
     [R, "detect", "--scenario", "silent_segment_failure"]),
    ("Retry storm", "Retries across six of ten jobs. Two hypotheses are supported and they are not exclusive.",
     [R, "detect", "--scenario", "retry_storm"]),
    ("Retry storm: a job outside the window", "The window exists in the file, but this job has no retry: only PARTIAL evidence, so the "
     "answer is 'not enough evidence'. Exit code 3.", [R, "detect", "--scenario", "retry_storm", "--job", "sim-job-0001"]),
    ("Queue backlog", "The job waited longer than it ran. Capacity, not the model.", [R, "detect", "--scenario", "queue_backlog"]),
    ("High semaphore wait", "Latency that is queueing on the per-process limits.", [R, "detect", "--scenario", "high_semaphore_wait"]),
    ("Build skew", "Two shapes of events in one file with one change point. The logs show the shape, not the image.",
     [R, "detect", "--scenario", "build_skew"]),
    ("Cold start and cached model config (PH shape)", "No job id exists here. A port of the model check: containers that loaded the old "
     "config kept serving it.", [R, "detect", "--scenario", "cold_start_model_cache"]),
    ("Expired logs: the trace", "The real tool prints the same text and exits 2.", [R, "trace", "--scenario", "expired_logs", "--result"]),
    ("Expired logs: hypotheses", "Nothing can be classified. The tool lists what could explain it and what to ask.",
     [R, "detect", "--scenario", "expired_logs"]),
    ("Wrong environment", "Not found in DEV, found in UAT: a lookup problem, not a cause.", [R, "detect", "--scenario", "wrong_environment"]),
    ("Wrong job id", "The job exists but is another form than the one described. Only metadata can show it; the original must confirm.",
     [R, "detect", "--scenario", "wrong_job_id"]),
    ("Harness PDF wrap", "The page-size line differs by 4/3 between the harness job and the production-like job. Not a model difference yet.",
     [R, "detect", "--scenario", "harness_pdf_wrap"]),
    ("The masked report", "Aliases for ids, counts only, a checklist of what was not done, and what to ask the reporter.",
     [R, "report", "--scenario", "retry_storm"]),
    ("The funnel at a glance", "Detect on every scenario: which rules fired and which candidate root_cause values they name.",
     [R, "matrix"]),
    ("Stage latency from production-like logs", "The execution contract is UNAVAILABLE: production logs do not carry it. n=10 jobs, so p95 "
     "is the maximum.", [R, "latency", "stages", "--scenario", "queue_backlog"]),
    ("The n=5 trap", "p95 of five documents is the maximum; swap one slow document and the p95 halves with no change in code.",
     [R, "latency", "p95", "--values", "18.2", "19.5", "21.0", "22.4", "41.0", "--swap", "41.0", "22.9"]),
    ("The simulated runs", "Each run carries its contract and identity beside its numbers.", [R, "latency", "runs"]),
    ("Comparable runs", "Identical contract and identity: a delta is allowed, with gates.",
     [R, "latency", "compare", "--base", "base30", "--cand", "cand30_same"]),
    ("Different concurrency: NOT_COMPARABLE", "Same documents, four at once. The verdict comes first and no delta is printed.",
     [R, "latency", "compare", "--base", "base5", "--cand", "cand5_conc4"]),
    ("Contract not recorded: UNAVAILABLE", "A missing value is never read as equal.",
     [R, "latency", "compare", "--base", "base5", "--cand", "base5_nocontract"]),
    ("Another document set: NOT_COMPARABLE", "The identity items count as much as the contract.",
     [R, "latency", "compare", "--base", "base5", "--cand", "cand5_otherset"]),
    ("Comparable, and a gate fails", "Same contract, a much slower model: p95 beyond +25 percent. Exit code 1.",
     [R, "latency", "compare", "--base", "base30", "--cand", "cand30_slow"]),
    ("Comparable, and the retry gate fails", "Same contract; many documents needed a retry. Exit code 1.",
     [R, "latency", "compare", "--base", "base30", "--cand", "cand30_retries"]),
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
        "All commands run from the `trace_triage_demo/` folder. Seeds are fixed and nothing depends on the date, so the output "
        "is the same on any day. All data is synthetic. **SIMULATION: ids, values and timings are invented; event and field names "
        "mirror the service.** A non-zero exit code is part of the lesson (1 gate fails, 2 not found, 3 inconclusive or not "
        "comparable) and is shown under each block.\n",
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
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.")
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
