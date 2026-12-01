"""A masked triage report: counts, names of steps and categories, never a field value, never a real id.

SIMULATION. Job ids are replaced by aliases (job-A, job-B), container suffixes by container-1..., and the masker is applied
to the whole text at the end, so a line added later cannot leak an id. The report states what was checked, what was not,
what the evidence supports, what is still needed before a bucket is written, and what to ask the reporter.

Exit codes: 0 report printed, 2 bad usage.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schema as S  # noqa: E402
from common import EXIT_OK, EXIT_USAGE, SIM_NOTICE, fmt_s, render  # noqa: E402
from detect import SUPPORTED, conclusion, diagnose  # noqa: E402
from sources import add_source_args, load_source  # noqa: E402

ID_PATTERN = re.compile(r"sim-job-\d{4}")
VALUE_PATTERN = re.compile(r"SYNVAL-\S+")
CONTAINER_PATTERN = re.compile(r"\b[0-9a-f]{8}\b")
STREAM_PATTERN = re.compile(r"sim-(?:api|worker)-release|sim/ph-lambda")
TABLE_PATTERN = re.compile(r"sim-job-table")


class Masker:
    """Stable aliases for ids. ``mask`` is applied to the final text; ``leaks`` lists any known id that survived."""

    def __init__(self, ids: list[str]) -> None:
        self.ids = list(dict.fromkeys(i for i in ids if i))
        self.aliases = {i: f"job-{chr(ord('A') + n)}" for n, i in enumerate(self.ids)}
        self.containers: dict[str, str] = {}

    def mask(self, text: str) -> str:
        text = TABLE_PATTERN.sub("<job table>", text)
        for real, alias in self.aliases.items():
            text = text.replace(real, alias)
        text = ID_PATTERN.sub("job-?", text)
        text = VALUE_PATTERN.sub("<value>", text)
        text = STREAM_PATTERN.sub("<stream>", text)

        def container(match: re.Match[str]) -> str:
            return self.containers.setdefault(match.group(0), f"container-{len(self.containers) + 1}")

        return CONTAINER_PATTERN.sub(container, text)

    def leaks(self, text: str) -> list[str]:
        return [i for i in self.ids if i in text] + VALUE_PATTERN.findall(text)


def _summary_lines(s: dict[str, Any]) -> list[str]:
    lanes = ", ".join(f"{row['kind']}:{row['lane']} {fmt_s(row['dur'], 1)} s" for row in s["lanes"]) or "no lane events"
    failed = sum(len(v["failed"]) for v in s["v3"].values())
    return [f"doc_type {s['doc_type']}; queue wait {fmt_s(s['queue_wait_s'], 1)} s; pipeline {fmt_s(s['pipeline_s'], 1)} s; worker {fmt_s(s['worker_s'], 1)} s",
            f"lanes: {lanes}",
            f"model calls: {sum(r['ok'] for r in s['llm'].values())} ok, {sum(r['err'] for r in s['llm'].values())} failed attempts, "
            f"{len(s['retries'])} retries; waiting share of call time {100 * s['wait_share']:.0f}%",
            f"segments failed (caught per segment): {failed}; pipeline status {s['pipeline_status']}, failed_step_count {s['failed_step_count']}",
            "page size lines: " + (", ".join(sorted({f"{x['page'][0]}x{x['page'][1]}" for x in s["segmenter"]})) or "none")]


def build_report(data, job: str | None, env: str | None, **options: Any) -> str:
    result = diagnose(data, job, env, **options)
    ids = [result.get("job")] + ([data.intake.get("compare", {}).get("job_id")] if data.intake.get("compare") else [])
    masker = Masker(ids)
    out = [f"TRIAGE REPORT (masked)\n{SIM_NOTICE}",
           "Privacy: no field value, no real id, no stream or table name. Counts, step names, failure categories and aliases only.",
           ""]
    out.append(f"reported id: {result.get('job') or 'none'}   environment named: {result['env']}   "
               f"symptom as reported: {data.intake.get('symptom', 'not recorded')}")
    out += ["", "1. EVIDENCE CHECKLIST (the four first artifacts)"]
    rows = [["job id recorded", "yes" if result.get("job") else "NO"],
            ["trace found", "yes" if result["found"] else "NO"],
            ["stored result (counts)", "n/a"],
            ["original fetched and hashed", "NOT DONE (outside this tool)"],
            ["deployed config snapshot", "NOT DONE (outside this tool)"]]
    if result["found"] and result["kind"] == "job":
        stored = result["stored"]
        rows[2][1] = (f"{stored['fields']} fields, {stored['non_null']} non-null, {stored['null']} null; confidence HIGH {stored['confidence_high']} / "
                      f"LOW {stored['confidence_low']}") if stored and stored["saved"] else "not found (records expire)"
    out.append(render(["artifact", "state"], rows))
    if result["kind"] == "job" and result["found"]:
        out += ["", "2. TRACE SUMMARY"] + [f"  {line}" for line in _summary_lines(result["summary"])]
    elif result["kind"] == "ph":
        out += ["", f"2. PH LOGS: {result['events']} events, no job id; expected model '{result['expected_model']}'"]
    else:
        out += ["", f"2. TRACE: {S.NOT_FOUND_TEXT.format(job=result['job'], env=result['env'])}"]
        if result.get("elsewhere"):
            out.append("   found in another environment: " + ", ".join(sorted(result["elsewhere"])))
        else:
            out.append(f"   searched: {', '.join(result['searched'])}")
    out += ["", "3. HYPOTHESES (candidates, not verdicts)"]
    if not result["hypotheses"]:
        out.append("  none supported by the logs")
    for h in result["hypotheses"]:
        out.append(f"  {h.rule} {h.status}: {h.title}")
        out.append(f"      root_cause candidates: {', '.join(h.buckets)}; track: {h.track}")
        out += [f"      evidence: {line}" for line in h.evidence[:4]]
        if len(h.evidence) > 4:
            out.append(f"      ... {len(h.evidence) - 4} more evidence line(s)")
        out += [f"      next: {line}" for line in h.next_checks[:2]]
    text, _ = conclusion(result)
    out += ["", f"4. CONCLUSION: {text}", "   case record: root_cause stays 'unknown' until the proof listed under 'still needed' exists"]
    out += ["", "5. WHAT TO ASK THE REPORTER"]
    asks = ["the id copied from the response of the call, not retyped", "the environment and the time of the call",
            "the original file, not a screenshot, if they hold it", "whether the same file fails again, and how often"]
    if not result["found"]:
        asks.insert(0, "(the trace is missing) whether the document can be run again now; a new job id is then the evidence")
    out += [f"  - {a}" for a in asks]
    text_out = masker.mask("\n".join(out))
    if masker.leaks(text_out):
        raise RuntimeError("masking failed")
    return text_out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 ok, 2 bad usage.")
    add_source_args(parser)
    parser.add_argument("--job")
    parser.add_argument("--env")
    parser.add_argument("--claim-doc-type")
    parser.add_argument("--expect-model")
    args = parser.parse_args(argv)
    try:
        data = load_source(args.scenario, args.logs, args.seed)
    except ValueError as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    against = against_env = None
    if data.intake.get("compare"):
        against, against_env = data.intake["compare"]["job_id"], data.intake["compare"]["env"]
    print(build_report(data, args.job, args.env, claim_doc_type=args.claim_doc_type, expect_model=args.expect_model,
                       against=against, against_env=against_env))
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
