"""Trace triage demo: one entry point for the key moments.

SIMULATION: every id, value and timing is invented. Event and field names mirror the service; see README.md.

  python3 -B tools/run_demo.py scenarios
  python3 -B tools/run_demo.py gen --scenario truncated_validator --out work/demo
  python3 -B tools/run_demo.py trace --scenario truncated_validator --result
  python3 -B tools/run_demo.py detect --scenario truncated_validator
  python3 -B tools/run_demo.py report --scenario retry_storm
  python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
  python3 -B tools/run_demo.py matrix

Exit codes: 0 ok, 1 a gate failed (latency), 2 bad usage or trace not found, 3 inconclusive (detect, latency compare).
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import detect as detect_mod  # noqa: E402
import gen_logs  # noqa: E402
import latency as latency_mod  # noqa: E402
import report as report_mod  # noqa: E402
import trace as trace_mod  # noqa: E402
from common import EXIT_OK, EXIT_USAGE, SIM_NOTICE, render  # noqa: E402

COMMANDS = ("scenarios", "gen", "trace", "detect", "report", "latency", "matrix", "triage")


def cmd_scenarios() -> int:
    print(f"SCENARIOS\n{SIM_NOTICE}")
    rows = [[name, sc.title, sc.injected, "no" if sc.target is None else "yes"] for name, sc in gen_logs.SCENARIOS.items()]
    print(render(["scenario", "title", "what the generator injects", "a job id is reported"], rows))
    print("\nsimulated latency runs (python3 -B tools/run_demo.py latency runs): " + ", ".join(gen_logs.RUNS))
    return EXIT_OK


def cmd_matrix(rest: list[str]) -> int:
    """Run detect on every scenario and print the rules that fired: the funnel at a glance."""
    print(f"MATRIX: detect on every scenario\n{SIM_NOTICE}")
    rows = []
    for name in gen_logs.SCENARIOS:
        data = gen_logs.generate(name)
        against = against_env = None
        if data.intake.get("compare"):
            against, against_env = data.intake["compare"]["job_id"], data.intake["compare"]["env"]
        result = detect_mod.diagnose(data, None, None, against=against, against_env=against_env)
        text, code = detect_mod.conclusion(result)
        fired = ", ".join(f"{h.rule}:{h.status[:4]}" for h in result["hypotheses"]) or ("no trace" if not result["found"] else "none")
        cands = sorted({b for h in result["hypotheses"] if h.status == detect_mod.SUPPORTED for b in h.buckets})
        rows.append([name, fired, ",".join(cands) or "-", code])
    print(render(["scenario", "rules that fired", "candidate root_cause values", "exit"], rows))
    print("\nSUPP = SUPPORTED, PART = PARTIAL. Candidates are not buckets: every bucket still needs its proof (page 6).")
    return EXIT_OK


def cmd_triage(rest: list[str]) -> int:
    print("STEP 1: the trace\n")
    code = trace_mod.main(rest + ["--result"])
    if code != 0:
        print("\nSTEP 2: the trace failed, so detect runs on what exists\n")
    else:
        print("\nSTEP 2: hypotheses\n")
    detect_code = detect_mod.main([a for a in rest])
    return detect_code if code == 0 else code


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        print("commands: " + ", ".join(COMMANDS))
        return EXIT_OK if argv else EXIT_USAGE
    command, rest = argv[0], argv[1:]
    if command == "scenarios":
        return cmd_scenarios()
    if command == "gen":
        return gen_logs.main(rest)
    if command == "trace":
        return trace_mod.main(rest)
    if command == "detect":
        return detect_mod.main(rest)
    if command == "report":
        return report_mod.main(rest)
    if command == "latency":
        return latency_mod.main(rest)
    if command == "matrix":
        return cmd_matrix(rest)
    if command == "triage":
        return cmd_triage(rest)
    print(f"error: unknown command {command!r}; choose one of: {', '.join(COMMANDS)}")
    return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
