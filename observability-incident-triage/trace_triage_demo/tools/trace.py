"""Trace one job: filter by job id, reconstruct the timeline from completion events, summarise stages, lanes, retries,
waits, validator and reasoning usage, and the final status.

SIMULATION. Mirrors what ``trace_job.py`` + a careful reader of the events file would do. Events are written at COMPLETION
with ``duration_s``; there are no start events, so start = end - duration_s. No document value is ever printed; exception
texts are reduced to a category.

Exit codes: 0 trace found, 2 not found (the real tool exits 2 as well) or bad usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schema as S  # noqa: E402
from common import EXIT_OK, EXIT_USAGE, SIM_NOTICE, fmt_s, render  # noqa: E402
from logio import Rec, events_text, filter_job, load_records, unbound_count  # noqa: E402
from sources import add_source_args, load_source  # noqa: E402

V3_OK = re.compile(r"^\[V3\] (?P<job>.+?)\[(?P<role>[a-z_]+)\]/(?P<seg>\S+): (?P<n>\d+) fields in (?P<s>[\d.]+)s$")
V3_FAIL = re.compile(r"^\[V3\] (?P<job>.+?)\[(?P<role>[a-z_]+)\]/(?P<seg>\S+): FAILED \S+ (?P<exc>.*) \((?P<s>[\d.]+)s\)$")
SEG_GRID = re.compile(r"\[Segmenter\] page=(?P<page>\d+)\s+grid=(?P<cols>\d+)x(?P<rows>\d+)\s+overlap=(?P<ov>\d+)%\s+\S+ (?P<n>\d+) segments"
                      r"\s+\(page: (?P<w>\d+)x(?P<h>\d+), seg avg: (?P<sw>\d+)x(?P<sh>\d+)\)")
SEG_CUSTOM = re.compile(r"\[Segmenter\] page=(?P<page>\d+)\s+custom=(?P<n>\d+) regions\s+dpi=(?P<dpi>\d+)\s+\(page: (?P<w>\d+)x(?P<h>\d+)\)")
SEG_HALVED = re.compile(r"\[Segmenter\] Page .*retry \d+ at dpi/2")
USAGE = re.compile(r"\[LLM\] reasoning usage\s+\S+\s+effort=(?P<effort>\w+)\s+total_budget=(?P<budget>\d+)\s+completion=(?P<completion>\S+)"
                   r"\s+reasoning=(?P<reasoning>\S+)\s+output=(?P<output>\S+)\s+finish=(?P<finish>\w+)")
VALIDATION = re.compile(r"Validation complete: HIGH=(\d+) LOW=(\d+) total=(\d+)")
ROLE_TO_LANE = {"extraction": "primary", "extraction_secondary": "secondary", "validator": "validator", "validator_secondary": "secondary_validator"}


def classify_failure(text: str) -> str:
    """Reduce an exception text to a category. The text itself is never printed (it could echo input values)."""
    low = text.lower()
    if "truncated" in low:
        return "truncated_output"
    if "empty content" in low:
        return "empty_content"
    if "429" in low or "rate limit" in low:
        return "rate_limit"
    if "timed out" in low:
        return "timeout"
    if "connection error" in low:
        return "connection"
    if "500" in low or "server error" in low:
        return "server_error"
    if "400" in low or "bad request" in low:
        return "bad_request"
    return "other"


def _percent(part: float, whole: float) -> str:
    return f"{100 * part / whole:.0f}%" if whole else "n/a"


def summarise(job_recs: list[Rec], job: str) -> dict[str, Any]:
    """Everything the other tools need about one job, as plain data (no values)."""
    t0 = min(r.ts_ms for r in job_recs)

    def rel(ms: int) -> float:
        return (ms - t0) / 1000

    events: list[dict[str, Any]] = []
    lines: list[dict[str, Any]] = []
    for r in job_recs:
        ev = r.event
        if ev:
            dims = {k: v for k, v in ev.items() if k not in S.COMMON_EVENT_FIELDS}
            events.append({"t": rel(r.ts_ms), "name": ev.get("event_name"), "dur": ev.get("duration_s"), "status": ev.get("status"),
                           "stream": r.stream, "dims": dims, "component": ev.get("component"), "stage": ev.get("stage")})
        else:
            lines.append({"t": rel(r.ts_ms), "level": r.level, "logger": r.logger, "text": r.text, "stream": r.stream})
    by_name: dict[str, list[dict[str, Any]]] = {}
    for e in events:
        by_name.setdefault(e["name"], []).append(e)

    def first(name: str) -> dict[str, Any] | None:
        return by_name.get(name, [None])[0]

    streams: dict[str, int] = {}
    for r in job_recs:
        streams[r.stream] = streams.get(r.stream, 0) + 1

    out: dict[str, Any] = {"job": job, "records": len(job_recs), "streams": streams, "first_ts_ms": t0,
                           "span_s": rel(max(r.ts_ms for r in job_recs)), "event_names": sorted(by_name)}
    sub, started = first("api_submit_received"), first("worker_started")
    out["doc_type"] = ((sub or started or {}).get("dims") or {}).get("doc_type")
    out["queue_wait_s"] = started["dims"].get("queue_wait_s") if started else None
    out["worker_retry_number"] = max((e["dims"].get("retry_number", 0) for e in by_name.get("worker_started", [])), default=None)
    out["worker_pids"] = sorted({e["dims"].get("worker_pid") for e in by_name.get("worker_started", []) if e["dims"].get("worker_pid") is not None})
    for key, name in (("api_submit_s", "api_submit_completed"), ("worker_s", "worker_completed"), ("pipeline_s", "pipeline_completed")):
        ev = first(name)
        out[key] = ev["dur"] if ev else None
    wc, pc = first("worker_completed"), first("pipeline_completed")
    out["worker_overhead_s"] = wc["dims"].get("worker_overhead_s") if wc else None
    out["pipeline_status"] = pc["status"] if pc else None
    out["failed_step_count"] = pc["dims"].get("failed_step_count") if pc else None
    out["pipeline_dims"] = pc["dims"] if pc else {}
    out["pipeline_end_t"] = pc["t"] if pc else None
    out["worker_failed"] = len(by_name.get("worker_failed", []))
    out["job_error_events"] = len(by_name.get("dynamodb_job_error", []))
    out["job_done_events"] = len(by_name.get("dynamodb_job_done", []))
    polls = by_name.get("api_result_completed", [])
    out["result_statuses"] = [p["dims"].get("result_status") for p in polls]
    out["lookups_not_found"] = sum(1 for e in by_name.get("api_result_lookup", []) if e["dims"].get("found") is False)

    # ---- lanes
    lanes = []
    for name, kind in (("lane_extraction_completed", "extraction"), ("lane_validator_completed", "validator")):
        for e in by_name.get(name, []):
            d = e["dims"]
            lanes.append({"kind": kind, "lane": d.get("lane"), "dur": e["dur"], "end": e["t"], "start": e["t"] - (e["dur"] or 0.0),
                          "field_count": d.get("field_count"), "segment_count": d.get("segment_count"), "retry_count": d.get("retry_count"),
                          "status": e["status"], "error_type": d.get("error_type")})
    lanes.sort(key=lambda row: (row["start"], row["kind"], row["lane"] or ""))
    out["lanes"] = lanes
    merge = first("lane_merge_completed")
    out["merge"] = {"override": merge["dims"].get("override_field_count"), "non_null": merge["dims"].get("overlay_non_null_count")} if merge else None
    cmp_ev = first("lane_confidence_compare_completed")
    out["compare"] = {"high": cmp_ev["dims"].get("high_count"), "low": cmp_ev["dims"].get("low_count")} if cmp_ev else None
    out["lane_events_present"] = bool(lanes)
    bbox, review = first("bbox_detection_completed"), first("review_images_completed")
    out["bbox"] = bbox["dims"] if bbox else None
    out["review"] = {"status": review["status"], **review["dims"]} if review else None
    out["feature_s"] = {e["dims"].get("feature_id"): e["dur"] for e in by_name.get("feature_completed", [])}
    out["feature_end"] = {e["dims"].get("feature_id"): e["t"] for e in by_name.get("feature_completed", [])}
    out["feature_status"] = {e["dims"].get("feature_id"): e["status"] for e in by_name.get("feature_completed", [])}
    prefetch = first("feature_prefetch_completed")
    out["prefetch"] = {"dur": prefetch["dur"], "end": prefetch["t"], "status": prefetch["status"]} if prefetch else None

    # ---- model calls
    llm: dict[str, dict[str, Any]] = {}
    for e in by_name.get("llm_call_completed", []):
        d = e["dims"]
        role = d.get("feature_role", "unknown")
        row = llm.setdefault(role, {"ok": 0, "err": 0, "dur_sum": 0.0, "dur_max": 0.0, "sem_sum": 0.0, "sem_max": 0.0, "rate_sum": 0.0,
                                    "rate_max": 0.0, "retry_events": 0, "retry_delay_sum": 0.0, "retry_count_max": 0, "models": set(),
                                    "families": set(), "efforts": set(), "errors": {}})
        row["models"].add(d.get("model"))
        row["families"].add(d.get("model_family"))
        row["efforts"].add(d.get("reasoning_effort"))
        row["retry_count_max"] = max(row["retry_count_max"], d.get("retry_count", 0))
        if e["status"] == "error":
            row["err"] += 1
            row["errors"][d.get("error_type")] = row["errors"].get(d.get("error_type"), 0) + 1
            continue
        row["ok"] += 1
        row["dur_sum"] += e["dur"] or 0.0
        row["dur_max"] = max(row["dur_max"], e["dur"] or 0.0)
        row["sem_sum"] += d.get("semaphore_wait_s", 0.0)
        row["sem_max"] = max(row["sem_max"], d.get("semaphore_wait_s", 0.0))
        row["rate_sum"] += d.get("rate_limiter_wait_s", 0.0)
        row["rate_max"] = max(row["rate_max"], d.get("rate_limiter_wait_s", 0.0))
    retries = []
    for e in by_name.get("llm_retry", []):
        d = e["dims"]
        retries.append({"t": e["t"], "role": d.get("feature_role"), "attempt": d.get("attempt"), "max": d.get("max_retries"),
                        "delay": d.get("retry_delay_s"), "error_type": d.get("error_type")})
        row = llm.setdefault(d.get("feature_role", "unknown"), {"ok": 0, "err": 0, "dur_sum": 0.0, "dur_max": 0.0, "sem_sum": 0.0, "sem_max": 0.0,
                                                               "rate_sum": 0.0, "rate_max": 0.0, "retry_events": 0, "retry_delay_sum": 0.0,
                                                               "retry_count_max": 0, "models": set(), "families": set(), "efforts": set(), "errors": {}})
        row["retry_events"] += 1
        row["retry_delay_sum"] += d.get("retry_delay_s") or 0.0
    out["retries"] = retries
    for row in llm.values():
        row["models"], row["families"] = sorted(map(str, row["models"])), sorted(map(str, row["families"]))
        row["efforts"] = sorted(str(x) for x in row["efforts"] if x is not None)
    out["llm"] = llm
    waits_total = sum(r["sem_sum"] + r["rate_sum"] for r in llm.values())
    dur_total = sum(r["dur_sum"] for r in llm.values())
    out["wait_share"] = (waits_total / dur_total) if dur_total else 0.0
    out["sem_max_s"] = max((r["sem_max"] for r in llm.values()), default=0.0)

    # ---- free text lines
    v3: dict[str, dict[str, Any]] = {}
    segmenter, usage, halved, fallback, warnings = [], [], 0, 0, []
    validation = None
    recovery = 0
    for ln in lines:
        text = ln["text"]
        m = V3_OK.match(text)
        if m:
            row = v3.setdefault(m["role"], {"ok": 0, "fields": 0, "failed": [], "categories": {}})
            row["ok"] += 1
            row["fields"] += int(m["n"])
            continue
        m = V3_FAIL.match(text)
        if m:
            row = v3.setdefault(m["role"], {"ok": 0, "fields": 0, "failed": [], "categories": {}})
            row["failed"].append(m["seg"])
            cat = classify_failure(m["exc"])
            row["categories"][cat] = row["categories"].get(cat, 0) + 1
            continue
        m = SEG_GRID.search(text)
        if m:
            segmenter.append({"t": ln["t"], "kind": "grid", "page": (int(m["w"]), int(m["h"])), "segments": int(m["n"]),
                              "detail": f"grid={m['cols']}x{m['rows']} overlap={m['ov']}%"})
            continue
        m = SEG_CUSTOM.search(text)
        if m:
            segmenter.append({"t": ln["t"], "kind": "custom", "page": (int(m["w"]), int(m["h"])), "segments": int(m["n"]),
                              "detail": f"custom regions dpi={m['dpi']}"})
            continue
        if SEG_HALVED.search(text):
            halved += 1
        elif "[Segmenter] FALLBACK" in text:
            fallback += 1
        m = USAGE.search(text)
        if m:
            usage.append({k: m[k] for k in ("effort", "budget", "completion", "reasoning", "output", "finish")})
            continue
        m = VALIDATION.search(text)
        if m:
            validation = {"high": int(m[1]), "low": int(m[2]), "total": int(m[3])}
        if "TRUNCATED" in text and not text.startswith("[V3]"):
            warnings.append("truncated_text")
        if "presumed dead" in text or "exhausted" in text and "recovery" in text:
            recovery += 1
        if "Lane B crop error" in text:
            warnings.append("lane_b_crop_error")
    out.update({"v3": v3, "segmenter": segmenter, "reasoning_usage": usage, "dpi_halved_lines": halved, "fallback_lines": fallback,
                "validation": validation, "recovery_lines": recovery, "text_warnings": warnings})

    # ---- segmentation passes: pdf_segment_completed has no lane field, so match each one to the lane event that follows it
    lane_ends = sorted(((row["end"], f"{row['kind']}:{row['lane']}") for row in lanes))
    passes = []
    for e in by_name.get("pdf_segment_completed", []):
        label = None
        for end, name in lane_ends:
            if e["t"] <= end <= e["t"] + 0.05:
                label = name
                break
        if label is None:
            label = "review pass" if lane_ends and e["t"] > lane_ends[-1][0] else "unmatched"
        passes.append({"end": e["t"], "dur": e["dur"], "start": e["t"] - (e["dur"] or 0.0), "label": label,
                       "segments": e["dims"].get("segment_count"), "streaming": e["dims"].get("streaming"), "dpi": e["dims"].get("dpi")})
    out["segment_passes"] = passes
    out["render_events"] = len(by_name.get("pdf_render_completed", []))
    out["events"] = events
    return out


def stored_counts(record: dict[str, Any] | None) -> dict[str, Any]:
    """Counts from a job-table record, like ``trace_job.py --result`` (it prints fields and non-null) plus confidence counts. No values."""
    if record is None:
        return {"saved": False, "reason": S.RESULT_NOT_FOUND_TEXT}
    result = record.get("result")
    if isinstance(result, str):
        result = json.loads(result)
    result = result or {}
    fields = result.get("fields", {}) if isinstance(result, dict) else {}
    conf = result.get("confidenceResults", {}) or {}
    errors = result.get("pipelineErrors") or []
    return {"saved": True, "status": record.get("status"), "fields": len(fields), "non_null": sum(1 for v in fields.values() if v is not None),
            "null": sum(1 for v in fields.values() if v is None),
            "confidence_high": sum(1 for c in conf.values() if c.get("confidence") == "HIGH"),
            "confidence_low": sum(1 for c in conf.values() if c.get("confidence") == "LOW"),
            "validator_value_null": sum(1 for c in conf.values() if c.get("validator_value") is None),
            "pipeline_errors": len(errors), "timing_keys": sorted((result.get("pipelineTimings") or {}).keys())}


def markers_summary(env: str, recs: list[Rec]) -> dict[str, Any]:
    """What the real trace tool prints: event count, first event time (UTC+8), six marker counts and first matches."""
    text = events_text(recs)
    markers = {}
    for name, pattern in S.TRACE_MARKERS.items():
        matches = [m.group(0) for m in re.finditer(pattern, text)]
        markers[name] = {"count": len(matches), "first": matches[0][:200] if matches else None}
    first_ms = recs[0].ts_ms
    stamp = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(first_ms / 1000 + 8 * 3600)) + "+08:00"
    return {"environment": env, "events": len(recs), "first_event_utc8": stamp, "markers": markers}


def find_record(records: list[dict[str, Any]], job: str) -> dict[str, Any] | None:
    return next((r for r in records if r.get("uuid") == job), None)


def stage_rows(s: dict[str, Any]) -> list[list[str]]:
    rows: list[tuple[float, list[str]]] = []

    def add(label: str, start: float, end: float, dur: float | None, note: str = "") -> None:
        rows.append((start, [label, fmt_s(start), fmt_s(end), fmt_s(dur), note]))

    if s["queue_wait_s"] is not None:
        add("queue wait (worker_started)", 0.0, s["queue_wait_s"], s["queue_wait_s"], "job created to worker pick-up")
    for p in s["segment_passes"]:
        note = "streaming: includes the segment model calls" if p["streaming"] else ""
        add(f"segmentation pass: {p['label']}", p["start"], p["end"], p["dur"], note)
    lane_max = max((row["end"] for row in s["lanes"] if row["kind"] == "extraction"), default=None)
    for row in s["lanes"]:
        note = ""
        if row["kind"] == "extraction" and lane_max is not None and abs(row["end"] - lane_max) < 1e-9:
            note = "longest extraction lane"
        if row["status"] == "error":
            note = f"error: {row['error_type']}"
        add(f"{row['kind']} lane: {row['lane']}", row["start"], row["end"], row["dur"], note)
    if s["prefetch"]:
        add("validator look-ahead (feature_prefetch)", s["prefetch"]["end"] - (s["prefetch"]["dur"] or 0), s["prefetch"]["end"], s["prefetch"]["dur"],
            "runs during extraction")
    for fid, dur in s["feature_s"].items():
        end = s["feature_end"][fid]
        add(f"feature: {fid.replace('general_genai_', '')}", end - (dur or 0), end, dur)
    if s["pipeline_s"] is not None:
        add("pipeline (pipeline_completed)", s["pipeline_end_t"] - s["pipeline_s"], s["pipeline_end_t"], s["pipeline_s"])
    wc = next((e for e in s["events"] if e["name"] == "worker_completed"), None)
    if wc:
        add("worker wall time (worker_completed)", wc["t"] - (wc["dur"] or 0), wc["t"], wc["dur"], f"overhead {fmt_s(s['worker_overhead_s'])} s")
    rows.sort(key=lambda item: item[0])
    return [r for _, r in rows]


def render_trace(s: dict[str, Any], env: str, source: str, unbound: int, stored: dict[str, Any] | None = None, full: bool = False) -> str:
    out = [f"TRACE of one job, rebuilt from completion events\n{SIM_NOTICE}",
           f"job: {s['job']}   environment: {env}   source: {source}",
           f"records for this job: {s['records']} (" + ", ".join(f"{k} {v}" for k, v in sorted(s['streams'].items())) + f"); "
           f"records with job_id '-': {unbound} (written before the id is bound; not attributable, excluded)",
           f"doc_type: {s['doc_type']}   first record: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(s['first_ts_ms'] / 1000))}   "
           f"span: {fmt_s(s['span_s'], 1)} s",
           "Events are written at COMPLETION with duration_s: start = end - duration_s. There are no start events. "
           "Times are seconds from the first record."]
    out += ["", "STAGES (reconstructed, sorted by start)",
            render(["stage", "start", "end", "dur", "reading"], stage_rows(s), "lrrrl")]
    ext_end = s["feature_end"].get(S.FEATURE_EXTRACTION)
    if s["prefetch"] and ext_end is not None:
        gap = s["prefetch"]["end"] - ext_end
        out.append(f"validator look-ahead ended {abs(gap):.1f} s {'after' if gap > 0 else 'before'} extraction: "
                   + ("it cost wall time" if gap > 0 else "it ran in parallel and cost no extra wall time"))
    if s["render_events"] == 0:
        out.append("no pdf_render_completed event: the extraction path renders pages inside the segmentation generator "
                   "(by reading the code; that event comes from the whole-list path only)")

    out += ["", "LANES (the lane event carries retry_count, cumulative per lane)"]
    if s["lanes"]:
        rows = []
        for row in s["lanes"]:
            role = {("extraction", "primary"): "extraction", ("extraction", "secondary"): "extraction_secondary",
                    ("validator", "primary"): "validator", ("validator", "secondary"): "validator_secondary"}.get((row["kind"], row["lane"]), "-")
            failed = sorted(s["v3"].get(role, {}).get("failed", []))
            rows.append([f"{row['kind']}:{row['lane']}", fmt_s(row["dur"]), row["field_count"] if row["field_count"] is not None else "-",
                         row["segment_count"] if row["segment_count"] is not None else "-", row["retry_count"], row["status"],
                         ",".join(failed) if failed else "-"])
        out.append(render(["lane", "dur", "fields", "segments", "retry_count", "status", "failed segments (V3 lines)"], rows, "lrrrrll"))
        if s["merge"]:
            out.append(f"lane merge: Lane B delivered {s['merge']['non_null']} non-null of {s['merge']['override']} fields in its scope")
    else:
        out.append("no lane_* events in this job (an older build, or a profile without lanes): lane timing and merge counts are not available")

    out += ["", "MODEL CALLS by feature_role (llm_call_completed; duration_s covers the FINAL attempt only)"]
    rows = []
    for role, r in sorted(s["llm"].items()):
        rows.append([role, "/".join(r["families"]), r["ok"], r["err"], r["retry_events"], fmt_s(r["retry_delay_sum"], 1), fmt_s(r["dur_sum"], 1),
                     fmt_s(r["sem_max"]), fmt_s(r["rate_max"]), r["retry_count_max"]])
    out.append(render(["role", "family", "ok", "err", "retry", "delay", "dur sum", "sem max", "rate max", "rc max"], rows, "llrrrrrrrr"))
    out.append(f"waiting share of summed call time (semaphore + rate limiter): {100 * s['wait_share']:.0f}%")
    out.append("err = failed attempts (status=error events); retry = llm_retry events; delay = sum of retry_delay_s; "
               "rc max = highest retry_count seen")
    out.append("note: retry_count on a call event is cumulative for that lane's service object, not 'this call retried n times'")
    if s["retries"]:
        out.append("retries (each failed attempt also wrote its own llm_call_completed with status=error):")
        out.append(render(["t", "role", "attempt", "delay_s", "error_type"],
                          [[fmt_s(r["t"], 1), r["role"], f"{r['attempt']}/{r['max']}", fmt_s(r["delay"], 1), r["error_type"]] for r in s["retries"]], "rlrrl"))

    out += ["", "SEGMENTS (the [V3] lines; a failed segment is caught, logged, and returns no fields)"]
    if s["v3"]:
        rows = [[role, v["ok"], len(v["failed"]), ",".join(sorted(v["failed"])) or "-",
                 ",".join(f"{k}:{n}" for k, n in sorted(v["categories"].items())) or "-"] for role, v in sorted(s["v3"].items())]
        out.append(render(["role", "segments ok", "failed", "failed ids", "failure category (text withheld)"], rows, "lrrll"))
    else:
        out.append("no [V3] lines")
    if s["reasoning_usage"]:
        out.append("reasoning usage lines: " + "; ".join(
            f"effort={u['effort']} budget={u['budget']} reasoning={u['reasoning']} output={u['output']} finish={u['finish']}" for u in
            _compress_usage(s["reasoning_usage"])))
    out.append("segmenter lines (page size is the quick check for the input path):")
    out.append(render(["t", "kind", "page", "segments", "detail"], [[fmt_s(x["t"], 1), x["kind"], f"{x['page'][0]}x{x['page'][1]}", x["segments"], x["detail"]]
                                                                 for x in s["segmenter"]], "lllrl"))
    if s["validation"]:
        v = s["validation"]
        out.append(f"confidence: HIGH={v['high']} LOW={v['low']} total={v['total']}")
    if s["bbox"]:
        out.append(f"bbox detection: detected {s['bbox'].get('detected_count')} missed {s['bbox'].get('missed_count')}; "
                   f"review images: {s['review']['status'] if s['review'] else 'n/a'}")

    out += ["", "FINAL STATUS (from events)"]
    out.append(f"pipeline_completed: status={s['pipeline_status']} failed_step_count={s['failed_step_count']}   "
               f"worker_failed events: {s['worker_failed']}   dynamodb_job_error events: {s['job_error_events']}   "
               f"dynamodb_job_done events: {s['job_done_events']}")
    out.append("client polls (api_result_completed result_status): " + (", ".join(_runs(s["result_statuses"])) or "none"))
    out.append("The final worker success line is truncated in the log, so the stored result is NOT in the trace.")
    if stored is not None:
        out += ["", "STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)"]
        if not stored["saved"]:
            out.append(stored["reason"])
        else:
            out.append(f"status={stored['status']}  fields={stored['fields']}  non_null={stored['non_null']}  null={stored['null']}  "
                       f"confidence HIGH={stored['confidence_high']} LOW={stored['confidence_low']}  "
                       f"validator_value null={stored['validator_value_null']}  pipelineErrors={stored['pipeline_errors']}")
    if full:
        out += ["", "ALL EVENTS (end time, name, duration, status)"]
        out.append(render(["t", "event", "dur", "status"], [[fmt_s(e["t"]), e["name"], fmt_s(e["dur"], 3), e["status"]] for e in s["events"]], "lrrl"))
    return "\n".join(out)


def _runs(values: list[str]) -> list[str]:
    out: list[str] = []
    for v in values:
        if out and out[-1].split(" x")[0] == v:
            count = int(out[-1].split(" x")[1]) + 1 if " x" in out[-1] else 2
            out[-1] = f"{v} x{count}"
        else:
            out.append(str(v))
    return out


def _compress_usage(usage: list[dict[str, str]]) -> list[dict[str, str]]:
    """Collapse identical usage lines into one (the lines repeat per segment)."""
    seen, out = set(), []
    for u in usage:
        key = (u["effort"], u["budget"], u["output"] == "0", u["finish"])
        if key not in seen:
            seen.add(key)
            out.append(u)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 found, 2 not found or bad usage.")
    add_source_args(parser)
    parser.add_argument("--job", help="job id (default: the id in the data set's intake note)")
    parser.add_argument("--env", help="environment file to read: dev, uat, prod, ... (default: intake env or dev)")
    parser.add_argument("--result", action="store_true", help="also read the stored job record (counts only)")
    parser.add_argument("--markers", action="store_true", help="print what the real trace tool prints (six marker counts) instead")
    parser.add_argument("--full", action="store_true", help="list every event")
    parser.add_argument("--events-out", help="write the events file (one message per line), like the real tool's evidence file")
    args = parser.parse_args(argv)
    try:
        data = load_source(args.scenario, args.logs, args.seed)
    except ValueError as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    job = args.job or data.intake.get("job_id") or ""
    env = args.env or data.intake.get("env") or "dev"
    if not job:
        print("error: cannot trace without a job id (ask the reporter to copy it from the response of the call)")
        return EXIT_USAGE
    recs = load_records(data.envs.get(env, []))
    found = filter_job(recs, job)
    if not found:
        print(S.NOT_FOUND_TEXT.format(job=job, env=env))
        if args.result:
            print(S.RESULT_NOT_FOUND_TEXT if find_record(data.jobs.get(env, []), job) is None else "stored record exists")
        return EXIT_USAGE
    if args.events_out:
        Path(args.events_out).write_text(events_text(found), encoding="utf-8")
    if args.markers:
        print(json.dumps(markers_summary(env, found), indent=2))
        return EXIT_OK
    summary = summarise(found, job)
    stored = stored_counts(find_record(data.jobs.get(env, []), job)) if args.result else None
    print(render_trace(summary, env, args.scenario or f"folder {args.logs}", unbound_count(recs), stored, args.full))
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
