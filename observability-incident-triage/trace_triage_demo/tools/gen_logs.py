"""Seeded generator of synthetic service logs in the REAL record shape.

SIMULATION. One log line is one CloudWatch-style event: ``{"timestamp": <ms>, "logStreamName": ..., "message": "<json>"}``
(the shape ``filter_log_events`` returns and ``trace_job.py`` reads). The ``message`` is a JSON record built exactly like
``_JsonFormatter`` in the service: ``timestamp`` (second resolution), ``level``, ``logger``, ``message``, ``job_id``, then for
latency records ``event`` plus the same keys flattened. Event and field names come from ``schema.py``. Ids are synthetic.

Not every real line is generated (for example the prompt-building lines of the segment service and the upload lines of
review images are left out); the lines that are generated use the real text, including the EM DASH and ARROW characters.

Usage:  python3 -B tools/gen_logs.py --scenario truncated_validator --out work/demo
"""

from __future__ import annotations

import argparse
import heapq
import json
import random
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schema as S  # noqa: E402
from common import DEFAULT_SEED, DEMO_ROOT, EXIT_OK, EXIT_USAGE, SIM_NOTICE  # noqa: E402

BASE_MS = 946_684_800_000  # 2000-01-01T00:00:00Z: a fixed, obviously synthetic origin
JOB_TABLE = "sim-job-table"
COUNTRY = "JP"
CHANNEL = "sim_channel"
LOGGERS = {
    "router": "app.routers.ocr", "worker": "app.worker.tasks", "executor": "app.pipeline.executor",
    "segmenter": "app.pipeline.pdf_segmenter", "service": "app.pipeline.service", "llm": "app.pipeline.llm_service",
    "extraction": "app.pipeline.features.extraction", "confidence": "app.pipeline.features.confidence",
    "celery": "celery.app.trace",
}
SEG_IDS = ("r0c0", "r0c1", "r1c0", "r1c1", "r2c0", "r2c1")
FIELDS_PER_SEG = 8
N_FIELDS = FIELDS_PER_SEG * len(SEG_IDS)          # 48
LANE_B_FIELDS = tuple(range(N_FIELDS - 2, N_FIELDS + 1))  # the last three fields are Lane B's scope
LANE_B_SEG = "crop_b1"
GRID = (2, 3)  # columns, rows
OVERLAP = 0.10
ERROR_TEXT = {
    "RateLimitError": "Error code: 429 - simulated rate limit",
    "APITimeoutError": "Request timed out.",
    "APIConnectionError": "Connection error.",
    "InternalServerError": "Error code: 500 - simulated server error",
    "BadRequestError": "Error code: 400 - simulated bad request",
}


# ------------------------------------------------------------------------------------------------- records
def format_ts(ms: int) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(ms / 1000))


def build_record(ms: int, level: str, logger: str, message: str, job_id: str, event: dict[str, Any] | None = None) -> dict[str, Any]:
    """The JSON payload, built like _JsonFormatter.format (keys already present are not overwritten)."""
    payload: dict[str, Any] = {"timestamp": format_ts(ms), "level": level, "logger": logger, "message": message, "job_id": job_id}
    if event is not None:
        payload["event"] = event
        for key, value in event.items():
            if key not in payload:
                payload[key] = value
    return payload


def wrap(ms: int, stream: str, payload: dict[str, Any]) -> dict[str, Any]:
    """A CloudWatch-style event around the JSON message."""
    return {"timestamp": ms, "logStreamName": stream, "message": json.dumps(payload, ensure_ascii=False)}


class Emitter:
    """Collects the records of one job with job-relative completion times."""

    def __init__(self, job_id: str, created_s: float) -> None:
        self.job_id = job_id
        self.base_ms = BASE_MS + round(created_s * 1000)
        self.items: list[tuple[float, int, str, dict[str, Any]]] = []

    def _add(self, t: float, stream: str, level: str, logger: str, message: str, event: dict[str, Any] | None) -> None:
        ms = self.base_ms + round(t * 1000)
        payload = build_record(ms, level, logger, message, self.job_id, event)
        self.items.append((t, len(self.items), stream, {"ms": ms, "payload": payload}))

    def text(self, t: float, logger: str, message: str, *, level: str = "INFO", stream: str = S.STREAM_WORKER) -> None:
        self._add(t, stream, level, LOGGERS.get(logger, logger), message, None)

    def event(self, t: float, name: str, *, duration: float | None = None, status: str = "success",
              stream: str = S.STREAM_WORKER, **dims: Any) -> None:
        component, stage, allowed = S.EVENTS[name]
        unknown = set(dims) - set(allowed) - {S.ERROR_DIMENSION}
        if unknown:
            raise ValueError(f"{name}: dimensions not in the schema: {sorted(unknown)}")
        event: dict[str, Any] = {
            "latency_event_version": S.LATENCY_EVENT_VERSION, "event_name": name, "component": component,
            "stage": stage, "status": status, "job_id": self.job_id,
        }
        if duration is not None:
            event["duration_s"] = round(max(0.0, float(duration)), 3)
        event.update({key: value for key, value in dims.items() if value is not None})
        level = "INFO"
        self._add(t, stream, level, S.LATENCY_LOGGER, S.LATENCY_MESSAGE, event)

    def sorted_events(self) -> list[dict[str, Any]]:
        ordered = sorted(self.items, key=lambda item: (item[0], item[1]))
        return [wrap(item[3]["ms"], item[2], item[3]["payload"]) for item in ordered]


# ------------------------------------------------------------------------------------------------- job simulation
@dataclass
class JobSpec:
    n: int
    created_s: float
    doc_type: str = "sim_form_a"
    queue_wait: float | None = None
    pid: int = 7
    build: str = "new"                 # "new" has lane events and the full pipeline_completed; "old" has neither
    normalised: bool = False           # profile normalises with the contract model: lane field_count stays full
    dpi: int = 200
    page_wh: tuple[int, int] = (1654, 2339)
    truncated_validator: bool = False
    failed_segments: tuple[str, ...] = ()
    failed_error: str = "BadRequestError"
    lane_b_fail: bool = False
    retry_prob: float = 0.0
    plans: dict[tuple[str, str], list[str]] = field(default_factory=dict)
    sem_scale: float = 1.0
    sem_extra: float = 0.0             # extra semaphore wait per call, drawn from U(0.5, 1.0) * sem_extra
    rate_scale: float = 1.0
    provider_scale: float = 1.0
    low_base: int = 4
    extra_null_fields: int = 0
    primary_model: str = "gemini-sim-a"
    validator_model: str = "gpt-5.2-sim"
    seed: int = DEFAULT_SEED


def grid_segment_size(page_wh: tuple[int, int]) -> tuple[int, int]:
    """Width and height of the first grid segment, as _segment_grid computes it."""
    width, height = page_wh
    cols, rows = GRID
    seg_w, seg_h = width / cols, height / rows
    return int(seg_w) + int(seg_w * OVERLAP), int(seg_h) + int(seg_h * OVERLAP)


def field_name(index: int) -> str:
    return f"field_{index:03d}"


def simulate_job(spec: JobSpec) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """One job: its CloudWatch-style events (sorted by time) and the job-table record."""
    rng = random.Random(f"{spec.seed}:{spec.n}")
    job = f"sim-job-{spec.n:04d}"
    em = Emitter(job, spec.created_s)
    pdf_size = rng.randint(900_000, 1_400_000)
    features = [S.FEATURE_EXTRACTION, S.FEATURE_CONFIDENCE]
    counters = {"primary": 0, "secondary": 0, "validator": 0, "secondary_validator": 0}
    rss = [640.0 + 2.5 * spec.n]
    state = {"calls": 0}
    api, worker = S.STREAM_API, S.STREAM_WORKER

    def mem() -> str:
        rss[0] += 0.7
        return f"{{'pid': {spec.pid}, 'rss_mb': {rss[0]:.2f}}}"

    def waits() -> tuple[float, float]:
        u = rng.random()
        sem = rng.uniform(0.0, 0.05) if u < 0.70 else rng.uniform(0.2, 1.2) if u < 0.95 else rng.uniform(1.5, 3.0)
        rate = 0.0 if rng.random() < 0.90 else rng.uniform(0.2, 1.0)
        extra = rng.uniform(0.5, 1.0) * spec.sem_extra
        return round(sem * spec.sem_scale + extra, 2), round(rate * spec.rate_scale, 2)

    def plan_for(lane: str, seg: str) -> list[str]:
        if (lane, seg) in spec.plans:
            return list(spec.plans[(lane, seg)])
        if lane == "validator" and spec.truncated_validator:
            return ["TRUNCATED"]
        if lane == "primary" and seg in spec.failed_segments:
            return [spec.failed_error]
        if lane == "secondary" and spec.lane_b_fail:
            return ["BadRequestError"]
        roll = rng.random()
        if roll < spec.retry_prob:
            return ["RateLimitError", "ok"] if rng.random() < 0.7 else ["RateLimitError", "APITimeoutError", "ok"]
        return ["ok"]

    # --- one model call (all attempts of one segment); returns (end time, ok, exception text)
    def call(lane: str, doc: str, model: str, t_start: float, base_provider: float, plan: list[str]) -> tuple[float, bool, str | None]:
        family = S.model_family(model)
        effort = "low" if family == "reasoning" else None
        payload_bytes = rng.randint(180_000, 420_000)
        t = t_start
        last_exc = None
        for attempt, outcome in enumerate(plan, start=1):
            state["calls"] += 1
            sem, rate = waits()
            em.text(t, "llm", f"[LLM_TRACE] about to call model={model} family={family} structured=True "
                    f"payload_bytes={payload_bytes} payload_mb={payload_bytes / 1048576:.2f} image_blocks=1 memory={mem()}")
            enter = t + rate + sem
            em.text(enter, "llm", f"[LLM_TRACE] model={model} entering request call after wait: rate_limit_wait_s={rate:.2f} "
                    f"semaphore_wait_s={sem:.2f} memory={mem()}")
            if outcome == "ok":
                provider = base_provider * spec.provider_scale * rng.uniform(0.85, 1.2)
            elif outcome == "TRUNCATED":
                provider = base_provider * spec.provider_scale * 1.4
            elif outcome in S.RETRYABLE_ERRORS:
                provider = rng.uniform(0.8, 3.2)
            else:
                provider = rng.uniform(0.4, 1.0)
            end = enter + provider
            if family == "reasoning" and outcome in ("ok", "TRUNCATED"):
                budget = S.REASONING_MAX_COMPLETION_TOKENS[effort]
                if outcome == "TRUNCATED":
                    completion, reasoning, finish = budget, budget, "length"
                else:
                    reasoning = rng.randint(900, 2400)
                    completion, finish = reasoning + rng.randint(1500, 2400), "stop"
                em.text(end - 0.001, "llm", f"[LLM] reasoning usage {S.DASH} effort={effort}  total_budget={budget}  "
                        f"completion={completion}  reasoning={reasoning}  output={completion - reasoning}  finish={finish}")
            dims = dict(model=model, feature_role=lane, model_family=family, reasoning_effort=effort,
                        response_format="SegmentModel", structured_output=True)
            if outcome == "ok":
                em.event(end, "llm_call_completed", duration=end - t, message_count=2, image_payload=True,
                         rate_limiter_wait_s=rate, semaphore_wait_s=sem, retry_count=counters[lane], **dims)
                return end, True, None
            error_type = "RuntimeError" if outcome == "TRUNCATED" else outcome
            if outcome == "TRUNCATED":
                last_exc = (f"[LLM] Reasoning model output was TRUNCATED (finish_reason='length'). effort={effort!r}  "
                            f"max_completion_tokens={S.REASONING_MAX_COMPLETION_TOKENS[effort]}  "
                            f"completion_tokens={S.REASONING_MAX_COMPLETION_TOKENS[effort]}. "
                            f"Increase _REASONING_MAX_COMPLETION_TOKENS['{effort}'] or switch to a lower reasoning_effort.")
            else:
                last_exc = ERROR_TEXT.get(outcome, "simulated failure")
            em.event(end, "llm_call_completed", duration=end - t, status="error", error_type=error_type,
                     retry_count=counters[lane], **dims)
            if outcome in S.RETRYABLE_ERRORS and attempt < S.LLM_MAX_RETRIES and attempt < len(plan):
                delay = round(min(S.LLM_BASE_DELAY_S * 2 ** (attempt - 1), S.LLM_MAX_DELAY_S) + rng.uniform(0, S.LLM_RETRY_JITTER_S), 3)
                counters[lane] += 1
                em.event(end + 0.001, "llm_retry", status="retry", model=model, feature_role=lane, model_family=family,
                         attempt=attempt, max_retries=S.LLM_MAX_RETRIES, retry_delay_s=delay, error_type=error_type)
                em.text(end + 0.001, "llm", f"[LLM] Attempt {attempt}/{S.LLM_MAX_RETRIES} failed ({error_type}: {last_exc}) "
                        f"{S.DASH} retrying in {delay:.1f}s", level="WARNING")
                t = end + delay
                continue
            return end, False, last_exc
        return t, False, last_exc

    # --- one lane: render + segment, segments on 4 slots, segment events, lane summary
    def run_lane(lane: str, suffix: str, segs: tuple[str, ...], fields_each: int, model: str, t_start: float, base_provider: float,
                 dpi: int, page_wh: tuple[int, int], custom: bool) -> dict[str, Any]:
        doc = f"{job}[{suffix}]"
        render = rng.uniform(0.8, 1.2)
        t_seg = t_start + render
        if custom:
            em.text(t_seg, "segmenter", f"[Segmenter] page=0  custom={len(segs)} regions  dpi={dpi}  (page: {page_wh[0]}x{page_wh[1]})")
            seg_w, seg_h = page_wh[0] // 3, page_wh[1] // 6
        else:
            seg_w, seg_h = grid_segment_size(page_wh)
            em.text(t_seg, "segmenter", f"[Segmenter] page=0  grid={GRID[0]}x{GRID[1]}  overlap={OVERLAP * 100:.0f}%  {S.ARROW} {len(segs)} segments  "
                    f"(page: {page_wh[0]}x{page_wh[1]}, seg avg: {seg_w}x{seg_h})")
        slots = [t_seg] * min(S.MAX_CONCURRENT_SEGMENTS, len(segs))
        heapq.heapify(slots)
        end_all = t_seg
        failed: list[str] = []
        ok_fields = 0
        for seg in segs:
            t0 = heapq.heappop(slots)
            image_bytes = rng.randint(150_000, 400_000)
            em.text(t0, "service", f"[V3] {doc}/{seg}: {fields_each} fields, {seg_w}x{seg_h} px, image_bytes={image_bytes}, memory={mem()}")
            end, ok, exc = call(lane, doc, model, t0 + 0.05, base_provider, plan_for(lane, seg))
            elapsed = end - t0
            if ok:
                ok_fields += fields_each
                em.text(end + 0.001, "service", f"[V3] {doc}/{seg}: {fields_each} fields in {elapsed:.1f}s")
            else:
                failed.append(seg)
                em.text(end + 0.001, "service", f"[V3] {doc}/{seg}: FAILED {S.DASH} {exc} ({elapsed:.1f}s)", level="ERROR")
            heapq.heappush(slots, end + 0.001)
            end_all = max(end_all, end + 0.001)
        em.event(end_all, "pdf_segment_completed", duration=end_all - t_start, dpi=dpi,
                 layout="sim_crop_b" if custom else "sim_grid_2x3", page_count=1, segment_count=len(segs),
                 segment_bytes=len(segs) * 260_000, input_bytes=pdf_size, streaming=True)
        return {"end": end_all + 0.002, "failed": failed, "ok_fields": ok_fields, "segments": len(segs)}

    # ---------------------------------------------------------------- API side
    em.event(0.0, "api_submit_received", stream=api, doc_type=spec.doc_type, file_size_bytes=pdf_size, feature_count=len(features))
    em.event(0.02, "dynamodb_job_create", duration=0.02, stream=api, operation="put_item", table=JOB_TABLE,
             doc_type=spec.doc_type, file_size_bytes=pdf_size)
    em.event(0.22, "input_document_upload", duration=0.20, stream=api, operation="put_object", file_size_bytes=pdf_size)
    em.text(0.225, "router", f"Dispatching job to Celery worker: job={job} country={COUNTRY} channel={CHANNEL} doc_type={spec.doc_type} "
            f"features={features} pdf_size={pdf_size}", stream=api)
    em.event(0.24, "celery_dispatch", duration=0.015, stream=api, operation="apply_async", doc_type=spec.doc_type,
             feature_count=len(features), payload_bytes=pdf_size)
    em.event(0.25, "api_submit_completed", duration=0.25, stream=api, doc_type=spec.doc_type, file_size_bytes=pdf_size,
             feature_count=len(features), execution_mode="celery")

    # ---------------------------------------------------------------- worker side
    queue_wait = spec.queue_wait if spec.queue_wait is not None else round(rng.uniform(0.4, 1.6), 2)
    t_ws = queue_wait
    em.event(t_ws - 0.04, "dynamodb_job_read", duration=0.02, operation="get_item", table=JOB_TABLE)
    em.event(t_ws - 0.01, "dynamodb_job_read", duration=0.02, operation="get_item", table=JOB_TABLE)
    em.event(t_ws, "worker_started", doc_type=spec.doc_type, task_type="ocr", retry_number=0, queue_wait_s=round(queue_wait, 3),
             worker_pid=spec.pid)
    em.event(t_ws + 0.05, "dynamodb_job_started", duration=0.05, operation="update_item", table=JOB_TABLE)
    em.text(t_ws + 0.06, "worker", f"Task received: job={job} country={COUNTRY} channel={CHANNEL} doc_type={spec.doc_type} "
            f"features={features} pdf_size={pdf_size} pdf_mb={pdf_size / 1048576:.2f} retry=0/3 memory={mem()}")
    em.text(t_ws + 0.07, "worker", f"Job {job} invoking PipelineExecutor: pdf_size={pdf_size} pdf_mb={pdf_size / 1048576:.2f} memory={mem()}")
    t_ps = t_ws + 0.1
    em.text(t_ps, "executor", f"Pipeline started: job={job} country={COUNTRY} channel={CHANNEL} doc_type={spec.doc_type} features={features}")
    dual = spec.build == "new"
    em.text(t_ps, "confidence", f"[Confidence] Prefetch: starting validator LLM call for job={job}")
    em.text(t_ps + 0.01, "executor", f"Executing feature '{S.FEATURE_EXTRACTION}'")
    t_lane = t_ps + 0.02
    page_b = (spec.page_wh[0] * 3 // 2, spec.page_wh[1] * 3 // 2)

    lane_a = run_lane("primary", "extraction", SEG_IDS, FIELDS_PER_SEG, spec.primary_model, t_lane, 6.5, spec.dpi, spec.page_wh, False)
    lane_b = run_lane("secondary", "extraction_secondary", (LANE_B_SEG,), len(LANE_B_FIELDS), spec.primary_model, t_lane, 11.5,
                      300, page_b, True) if dual else None
    val_a = run_lane("validator", "validator", SEG_IDS, FIELDS_PER_SEG, spec.validator_model, t_lane + 0.01, 5.0, spec.dpi,
                     spec.page_wh, False)
    val_b = run_lane("secondary_validator", "validator_secondary", (LANE_B_SEG,), len(LANE_B_FIELDS), spec.validator_model,
                     t_lane + 0.01, 6.0, 300, page_b, True) if dual else None

    def lane_fields(result: dict[str, Any], full: int) -> int:
        return full if spec.normalised else result["ok_fields"]

    profile = dict(profile_id="sim_profile_a", pipeline_group="sim_group")
    profile_b = dict(profile_id="sim_profile_b", pipeline_group="sim_group")
    if dual:
        em.event(lane_a["end"], "lane_extraction_completed", duration=lane_a["end"] - t_lane, lane="primary", **profile,
                 field_count=lane_fields(lane_a, N_FIELDS), segment_count=lane_a["segments"], retry_count=counters["primary"])
        em.event(lane_b["end"], "lane_extraction_completed", duration=lane_b["end"] - t_lane, lane="secondary", **profile_b,
                 field_count=lane_b["ok_fields"] if not spec.normalised else len(LANE_B_FIELDS), segment_count=1,
                 retry_count=counters["secondary"])
        em.event(val_a["end"], "lane_validator_completed", duration=val_a["end"] - t_lane, lane="primary", **profile,
                 field_count=lane_fields(val_a, N_FIELDS), retry_count=counters["validator"])
        em.event(val_b["end"], "lane_validator_completed", duration=val_b["end"] - t_lane, lane="secondary", **profile_b,
                 field_count=val_b["ok_fields"] if not spec.normalised else len(LANE_B_FIELDS), retry_count=counters["secondary_validator"])
    t_prefetch_end = max(val_a["end"], val_b["end"] if val_b else 0.0) + 0.005
    em.text(t_prefetch_end, "confidence", f"[Confidence] Prefetch: primary + secondary validator LLM calls completed for job={job}"
            if dual else f"[Confidence] Prefetch: validator LLM call completed for job={job}")
    em.event(t_prefetch_end, "feature_prefetch_completed", duration=t_prefetch_end - t_ps, feature_id=S.FEATURE_CONFIDENCE)

    t_ext_end = max(lane_a["end"], lane_b["end"] if lane_b else 0.0) + 0.005
    primary_extraction_s = lane_a["end"] - t_lane
    secondary_extraction_s = (lane_b["end"] - t_lane) if lane_b else None
    if dual:
        if spec.lane_b_fail:
            em.text(t_ext_end, "extraction", "[Extraction] Lane B crop error: null Lane B results will not clear Lane A for "
                    f"{[field_name(i) for i in LANE_B_FIELDS]} (job {job})", level="WARNING")
        em.event(t_ext_end, "lane_merge_completed", duration=0.001, lane="secondary", **profile_b, field_count=len(LANE_B_FIELDS),
                 override_field_count=len(LANE_B_FIELDS), overlay_non_null_count=lane_b["ok_fields"])
    em.text(t_ext_end + 0.001, "extraction", f"[Extraction] Completed: {N_FIELDS} fields extracted for job {job}")
    ext_elapsed = t_ext_end + 0.002 - (t_ps + 0.01)
    em.text(t_ext_end + 0.002, "executor", f"Feature '{S.FEATURE_EXTRACTION}' completed in {ext_elapsed:.1f}s")
    em.event(t_ext_end + 0.002, "feature_completed", duration=ext_elapsed, feature_id=S.FEATURE_EXTRACTION)

    t_c0 = max(t_ext_end, t_prefetch_end) + 0.01
    validator_elapsed = t_prefetch_end - t_ps
    em.text(t_c0, "executor", f"Prefetch for '{S.FEATURE_CONFIDENCE}' completed in {validator_elapsed:.1f}s")
    em.text(t_c0 + 0.001, "executor", f"Executing feature '{S.FEATURE_CONFIDENCE}'")
    em.text(t_c0 + 0.002, "confidence", f"[Confidence] Starting: job={job} primary_fields={N_FIELDS}")
    em.text(t_c0 + 0.003, "confidence", f"[Confidence] Using pre-fetched validator fields for job={job}")

    # HIGH / LOW arithmetic (simulated)
    low_fields = {5, 17, 29, 41}
    low_fields = set(sorted(low_fields)[: spec.low_base])
    failed_index = {SEG_IDS.index(seg) * FIELDS_PER_SEG + i + 1 for seg in lane_a["failed"] for i in range(FIELDS_PER_SEG)}
    lane_b_scope = LANE_B_FIELDS if dual else ()
    primary_scope = [i for i in range(1, N_FIELDS + 1) if i not in lane_b_scope]
    if spec.truncated_validator:
        low = set(primary_scope)
    else:
        low = low_fields | {i for i in failed_index if i in primary_scope}
    low_count_total = len(low)
    high_count_total = N_FIELDS - low_count_total
    t_cmp = t_c0 + 0.05
    if dual:
        em.event(t_cmp, "lane_confidence_compare_completed", duration=0.02, lane="secondary", **profile_b,
                 field_count=len(LANE_B_FIELDS), high_count=len(LANE_B_FIELDS), low_count=0, retry_count=counters["secondary_validator"])
    em.text(t_cmp + 0.01, "confidence", f"[Confidence] Validation complete: HIGH={high_count_total} LOW={low_count_total} total={N_FIELDS}")
    t_end_c = t_cmp + 0.02
    bbox_s = review_s = 0.0
    if low_count_total:
        requested = min(low_count_total, 12)
        segs_with_low = len({(i - 1) // FIELDS_PER_SEG for i in low})
        bbox_s = round(rng.uniform(1.6, 2.6), 3)
        t_bbox = t_end_c + bbox_s
        em.event(t_bbox, "bbox_detection_completed", duration=bbox_s, model="gemini-sim-box", segment_count=segs_with_low,
                 detected_count=requested, missed_count=0)
        em.text(t_bbox + 0.001, "confidence", f"[Confidence] LLM bbox detection complete for job={job}: segments={segs_with_low} "
                f"requested={requested} detected={requested} missed=0")
        seg_w, seg_h = grid_segment_size(spec.page_wh)
        review_s = round(rng.uniform(0.5, 0.9), 3)
        em.text(t_bbox + 0.2, "segmenter", f"[Segmenter] page=0  grid={GRID[0]}x{GRID[1]}  overlap={OVERLAP * 100:.0f}%  {S.ARROW} {len(SEG_IDS)} segments  "
                f"(page: {spec.page_wh[0]}x{spec.page_wh[1]}, seg avg: {seg_w}x{seg_h})")
        em.event(t_bbox + review_s - 0.01, "pdf_segment_completed", duration=0.55, dpi=spec.dpi, layout="sim_grid_2x3", page_count=1,
                 segment_count=len(SEG_IDS), segment_bytes=len(SEG_IDS) * 260_000, input_bytes=pdf_size, streaming=True)
        t_end_c = t_bbox + review_s
        em.event(t_end_c, "review_images_completed", duration=review_s, image_count=requested, low_confidence_field_count=requested)
    conf_elapsed = t_end_c - t_c0
    em.text(t_end_c + 0.001, "executor", f"Feature '{S.FEATURE_CONFIDENCE}' completed in {conf_elapsed:.1f}s")
    em.event(t_end_c + 0.001, "feature_completed", duration=conf_elapsed, feature_id=S.FEATURE_CONFIDENCE)
    pipeline_elapsed = t_end_c + 0.002 - t_ps
    n_fields_out = N_FIELDS
    em.text(t_end_c + 0.002, "executor", f"Pipeline completed: job={job} elapsed={pipeline_elapsed:.1f}s steps=2 fields={n_fields_out}")

    timings: dict[str, Any] = {
        "pipeline_elapsed_s": round(pipeline_elapsed, 3),
        "feature_elapsed_s": {S.FEATURE_EXTRACTION: round(ext_elapsed, 3), S.FEATURE_CONFIDENCE: round(conf_elapsed, 3)},
        "primary_elapsed_s": round(ext_elapsed, 3), "primary_field_count": N_FIELDS,
        "primary_extraction_elapsed_s": round(primary_extraction_s, 3), "primary_retry_count": counters["primary"],
        "validator_elapsed_s": round(validator_elapsed, 3),
        "validator_field_count": 0 if (spec.truncated_validator and not spec.normalised) else (N_FIELDS if spec.normalised else val_a["ok_fields"]),
        "validator_retry_count": counters["validator"], "confidence_execute_s": round(conf_elapsed, 3),
        "confidence_compare_s": 0.04, "confidence_enabled": True, "confidence_field_count": N_FIELDS,
        "confidence_high_count": high_count_total, "confidence_low_count": low_count_total,
        "bbox_detection_s": bbox_s, "review_upload_s": round(review_s * 0.6, 3), "review_images_total_s": review_s,
        "parallel_extract_wall_s": round(max(t_prefetch_end, t_ext_end) - t_ps, 3),
    }
    pipeline_dims: dict[str, Any] = dict(
        doc_type=spec.doc_type, country=COUNTRY, channel=CHANNEL, feature_count=2, features=",".join(features),
        segment_count=len(SEG_IDS), field_count=n_fields_out, confidence_enabled=True,
        primary_elapsed_s=timings["primary_elapsed_s"], validator_elapsed_s=timings["validator_elapsed_s"],
        parallel_extract_wall_s=timings["parallel_extract_wall_s"], confidence_compare_s=0.04,
        review_images_total_s=review_s, primary_retry_count=counters["primary"], validator_retry_count=counters["validator"],
        failed_step_count=0)
    if dual:
        timings.update({
            "secondary_extraction_elapsed_s": round(secondary_extraction_s, 3), "dual_lane_extraction_wall_s":
            round(max(primary_extraction_s, secondary_extraction_s), 3), "secondary_field_count": lane_b["ok_fields"],
            "secondary_retry_count": counters["secondary"], "secondary_validator_elapsed_s": round(val_b["end"] - t_lane, 3),
            "secondary_validator_retry_count": counters["secondary_validator"], "secondary_confidence_compare_s": 0.02})
        pipeline_dims.update(
            secondary_extraction_elapsed_s=timings["secondary_extraction_elapsed_s"],
            dual_lane_extraction_wall_s=timings["dual_lane_extraction_wall_s"],
            secondary_validator_elapsed_s=timings["secondary_validator_elapsed_s"],
            secondary_confidence_compare_s=0.02, secondary_retry_count=counters["secondary"],
            secondary_validator_retry_count=counters["secondary_validator"])
    em.event(t_end_c + 0.003, "pipeline_completed", duration=pipeline_elapsed, **pipeline_dims)

    # --- stored result and the end of the job (values are placeholders; the demo never prints them)
    fields: dict[str, Any] = {}
    confidence: dict[str, Any] = {}
    null_extra = spec.extra_null_fields
    for i in range(1, N_FIELDS + 1):
        name = field_name(i)
        is_null = i in failed_index or (null_extra and i > N_FIELDS - 6 - null_extra and i <= N_FIELDS - 6)
        value = None if is_null else f"SYNVAL-{spec.n:04d}-{i:03d}"
        fields[name] = value
        if i in lane_b_scope:
            validator_value = f"SYNVAL-{spec.n:04d}-{i:03d}" if (val_b and val_b["ok_fields"]) else None
        elif spec.truncated_validator and val_a["ok_fields"] == 0:
            validator_value = None
        elif i in failed_index and val_a["ok_fields"]:
            validator_value = f"SYNVAL-{spec.n:04d}-{i:03d}"
        else:
            validator_value = value if i not in low else f"SYNVAL-V{spec.n:04d}-{i:03d}"
        level = "LOW" if i in low else "HIGH"
        confidence[name] = {"value": value, "confidence": level, "match_type": "no_match" if level == "LOW" else "exact",
                            "fuzzy_score": 0.0 if level == "LOW" else 100.0, "validator_value": validator_value}
    result = {"fields": fields, "segments_processed": len(SEG_IDS), "elapsed_s": round(pipeline_elapsed, 2),
              "confidenceResults": confidence, "pipelineTimings": timings}
    result_json = json.dumps(result, ensure_ascii=False)
    t_done = t_end_c + 0.1
    em.event(t_done, "dynamodb_job_done", duration=0.09, operation="update_item", table=JOB_TABLE,
             result_bytes=len(result_json.encode("utf-8")), pipeline_elapsed_s=timings["pipeline_elapsed_s"])
    worker_s = t_done + 0.01 - t_ws
    overhead = max(0.0, worker_s - round(pipeline_elapsed, 2))
    em.event(t_done + 0.01, "worker_completed", duration=worker_s, doc_type=spec.doc_type, task_type="ocr", retry_number=0,
             pipeline_elapsed_s=round(pipeline_elapsed, 2), worker_overhead_s=round(overhead, 3), field_count=n_fields_out,
             segment_count=len(SEG_IDS))
    em.text(t_done + 0.011, "worker", f"Job {job} completed in {pipeline_elapsed:.1f}s {S.DASH} {n_fields_out} fields (celery task)")
    em.text(t_done + 0.012, "celery", f"Task vision_document_ocr.process_document[{job}] succeeded in {worker_s:.2f}s: "
            "{'fields': {'field_001': '<value>', 'field_002': '<value>', ... (result line truncated in the log)")

    # --- the client polls the result endpoint (API stream)
    interval = 5.0 if t_done < 60 else 20.0
    tp = 3.0
    while True:
        status = "pending" if tp < t_ws + 0.05 else "started" if tp < t_done else "done"
        em.event(tp + 0.02, "dynamodb_job_read", duration=0.02, stream=api, operation="get_item", table=JOB_TABLE)
        em.event(tp + 0.021, "api_result_lookup", duration=0.021, stream=api, operation="get_job", found=True, result_status=status)
        em.event(tp + 0.03, "api_result_completed", duration=0.03, stream=api, result_status="completed" if status == "done" else "pending",
                 doc_type=spec.doc_type, low_confidence_image_count=min(low_count_total, 12) if status == "done" else 0)
        if status == "done":
            break
        tp += interval

    record = {"uuid": job, "status": "done", "doc_type": spec.doc_type, "file_size": pdf_size, "country": COUNTRY, "channel": CHANNEL,
              "features": features, "created_at": BASE_MS / 1000 + spec.created_s,
              "started_at": BASE_MS / 1000 + spec.created_s + t_ws, "completed_at": BASE_MS / 1000 + spec.created_s + t_done,
              "result": result_json}
    return em.sorted_events(), record


# ------------------------------------------------------------------------------------------------- data set
@dataclass
class Dataset:
    scenario: str
    envs: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    jobs: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    intake: dict[str, Any] = field(default_factory=dict)

    def add_job(self, env: str, spec: JobSpec) -> str:
        events, record = simulate_job(spec)
        self.envs.setdefault(env, []).extend(events)
        self.jobs.setdefault(env, []).append(record)
        return record["uuid"]

    def add_unbound(self, env: str, at_s: float, count: int = 2) -> None:
        """Records emitted before a job id is bound carry job_id '-'."""
        for i in range(count):
            ms = BASE_MS + round((at_s + i) * 1000)
            payload = build_record(ms, "INFO", "celery.worker.consumer", f"Connected to broker (simulated, line {i + 1})", S.UNBOUND_JOB_ID)
            self.envs.setdefault(env, []).append(wrap(ms, S.STREAM_WORKER, payload))

    def sort(self) -> None:
        for env, events in self.envs.items():
            events.sort(key=lambda e: e["timestamp"])

    def write(self, out: Path) -> list[Path]:
        out.mkdir(parents=True, exist_ok=True)
        written: list[Path] = []
        self.sort()
        for env, events in self.envs.items():
            path = out / f"{env}.jsonl"
            path.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in events) + "\n", encoding="utf-8")
            written.append(path)
        for env, records in self.jobs.items():
            path = out / f"jobs_{env}.json"
            path.write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")
            written.append(path)
        meta = out / "intake.json"
        meta.write_text(json.dumps({"scenario": self.scenario, **self.intake}, ensure_ascii=False, indent=1), encoding="utf-8")
        written.append(meta)
        return written

    @classmethod
    def read(cls, directory: Path) -> "Dataset":
        directory = Path(directory)
        intake = json.loads((directory / "intake.json").read_text(encoding="utf-8")) if (directory / "intake.json").is_file() else {}
        data = cls(scenario=intake.pop("scenario", directory.name), intake=intake)
        for path in sorted(directory.glob("*.jsonl")):
            data.envs[path.stem] = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        for path in sorted(directory.glob("jobs_*.json")):
            data.jobs[path.stem[len("jobs_"):]] = json.loads(path.read_text(encoding="utf-8"))
        return data


# ------------------------------------------------------------------------------------------------- PH (Lambda) shape
PH_OLD_MODEL = "sim-model-old"
PH_NEW_MODEL = "sim-model-new"


def build_cold_start(seed: int) -> Dataset:
    """PH-shaped logs: provider events with primary_model and one config-load line per cold start. No job id.

    Shape follows the profile note and ocr_eval_projects ekyc_checks.py; the code that emits the provider events was not
    located when this demo was written, so the JSON layout below is a simulation.
    """
    rng = random.Random(f"{seed}:cold")
    data = Dataset("cold_start_model_cache", intake={
        "kind": "ph", "expected_model": PH_NEW_MODEL, "note": "candidate model switched at t=600 s; arm window 600..1800 s"})
    containers = [("a1b2c3d4", 0), ("b2c3d4e5", 120), ("c3d4e5f6", 300), ("d4e5f6a7", 700), ("e5f6a7b8", 1100), ("f6a7b8c9", 1500)]
    events: list[dict[str, Any]] = []
    for name, start in containers:
        stream = f"sim/ph-lambda/{name}"
        model = PH_OLD_MODEL if start < 600 else PH_NEW_MODEL
        ms = BASE_MS + start * 1000
        events.append({"timestamp": ms, "logStreamName": stream,
                       "message": f'getAppConfig resp content {{"model": "{model}", "version": "sim-{1 if start < 600 else 2}"}}'})
        count = {"a1b2c3d4": 9, "b2c3d4e5": 7, "c3d4e5f6": 6, "d4e5f6a7": 5, "e5f6a7b8": 4, "f6a7b8c9": 4}[name]
        for i in range(count):
            at = BASE_MS + (start + 5 + i * rng.randint(55, 140)) * 1000
            events.append({"timestamp": at, "logStreamName": stream, "message": json.dumps(
                {"event": "provider_attempt_completed", "fields": {"primary_model": model, "attempt": 1, "status": "success"}})})
    events.sort(key=lambda e: e["timestamp"])
    data.envs["dev"] = events
    return data


# ------------------------------------------------------------------------------------------------- scenarios
@dataclass(frozen=True)
class Scenario:
    title: str
    injected: str
    build: Any
    target: int | None = 2  # job number of the reported job (None: no job)


def _neighbours(data: Dataset, env: str, target: JobSpec, seed: int, spacing: float = 90.0) -> int:
    """A healthy job before and after the target, so a filter by job id has something to exclude."""
    data.add_job(env, JobSpec(n=1, created_s=0.0, pid=7, seed=seed))
    tid = data.add_job(env, target)
    data.add_job(env, JobSpec(n=3, created_s=target.created_s + spacing, pid=7, seed=seed))
    data.add_unbound(env, 0.0)
    return tid


def build_healthy(seed: int) -> Dataset:
    data = Dataset("healthy")
    tid = _neighbours(data, "dev", JobSpec(n=2, created_s=90.0, seed=seed), seed)
    data.intake = {"job_id": tid, "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "reporter says one field looks wrong (no value recorded here)"}
    return data


def build_truncated_validator(seed: int) -> Dataset:
    data = Dataset("truncated_validator")
    tid = _neighbours(data, "dev", JobSpec(n=2, created_s=90.0, truncated_validator=True, seed=seed), seed)
    data.intake = {"job_id": tid, "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "every confidence value is LOW; the validator column is empty"}
    return data


def build_silent_segment_failure(seed: int) -> Dataset:
    data = Dataset("silent_segment_failure")
    tid = _neighbours(data, "dev", JobSpec(n=2, created_s=90.0, failed_segments=("r1c1",), normalised=True, seed=seed), seed)
    data.intake = {"job_id": tid, "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "a group of fields came back null; the job says done"}
    return data


def build_retry_storm(seed: int) -> Dataset:
    data = Dataset("retry_storm")
    ids = {}
    for n in range(1, 11):
        spec = JobSpec(n=n, created_s=(n - 1) * 75.0, seed=seed)
        if 3 <= n <= 8:
            spec.retry_prob = 0.45
        if n == 5:
            spec.plans = {("primary", "r2c1"): ["RateLimitError"] * 3}
        if n == 7:
            spec.plans = {("validator", "r0c1"): ["RateLimitError"] * 3}
        ids[n] = data.add_job("dev", spec)
    data.add_unbound("dev", 0.0)
    data.intake = {"job_id": ids[5], "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "it failed again; slow; one region is empty"}
    return data


def build_queue_backlog(seed: int) -> Dataset:
    data = Dataset("queue_backlog")
    worker_free = 0.0
    ids = {}
    for n in range(1, 11):
        created = (n - 1) * 12.0
        start = max(created + 0.8, worker_free)
        spec = JobSpec(n=n, created_s=created, queue_wait=round(start - created, 2), seed=seed)
        ids[n] = data.add_job("dev", spec)
        # the worker is busy until the job ends: read the end from the generated events
        worker_free = max((e["timestamp"] - BASE_MS) / 1000
                          for e in data.envs["dev"] if '"worker_completed"' in e["message"] and ids[n] in e["message"])
    data.add_unbound("dev", 0.0)
    data.intake = {"job_id": ids[8], "env": "dev", "claimed_doc_type": "sim_form_a", "symptom": "it took minutes to come back"}
    return data


def build_build_skew(seed: int) -> Dataset:
    data = Dataset("build_skew")
    ids = {}
    for n in range(1, 9):
        ids[n] = data.add_job("dev", JobSpec(n=n, created_s=(n - 1) * 80.0, build="old" if n <= 4 else "new", seed=seed))
    data.add_unbound("dev", 0.0)
    data.intake = {"job_id": ids[3], "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "the schema has the field but the stored value is null / missing"}
    return data


def build_expired_logs(seed: int) -> Dataset:
    data = Dataset("expired_logs")
    for n in (11, 12):
        data.add_job("dev", JobSpec(n=n, created_s=(n - 11) * 90.0, seed=seed))
    data.add_job("uat", JobSpec(n=13, created_s=0.0, seed=seed))
    data.add_job("prod", JobSpec(n=14, created_s=0.0, seed=seed))
    data.add_unbound("dev", 0.0)
    data.intake = {"job_id": "sim-job-0003", "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "reported a week ago; job id copied from an old ticket"}
    return data


def build_wrong_environment(seed: int) -> Dataset:
    data = Dataset("wrong_environment")
    data.add_job("dev", JobSpec(n=21, created_s=0.0, seed=seed))
    tid = data.add_job("uat", JobSpec(n=22, created_s=0.0, seed=seed))
    data.add_unbound("dev", 0.0)
    data.intake = {"job_id": tid, "env": "dev", "claimed_doc_type": "sim_form_a", "symptom": "reporter named the dev environment"}
    return data


def build_wrong_job_id(seed: int) -> Dataset:
    data = Dataset("wrong_job_id")
    tid = _neighbours(data, "dev", JobSpec(n=2, created_s=90.0, doc_type="sim_form_b", seed=seed), seed)
    data.intake = {"job_id": tid, "env": "dev", "claimed_doc_type": "sim_form_a",
                   "symptom": "reporter describes a field of form A; the job id may belong to something else"}
    return data


def build_high_semaphore_wait(seed: int) -> Dataset:
    data = Dataset("high_semaphore_wait")
    tid = _neighbours(data, "dev", JobSpec(n=2, created_s=90.0, sem_scale=6.0, rate_scale=4.0, sem_extra=7.0, seed=seed), seed, spacing=160.0)
    data.intake = {"job_id": tid, "env": "dev", "claimed_doc_type": "sim_form_a", "symptom": "slow, but it finished"}
    return data


def build_harness_pdf_wrap(seed: int) -> Dataset:
    data = Dataset("harness_pdf_wrap")
    prod = data.add_job("dev", JobSpec(n=31, created_s=0.0, seed=seed))
    harness = data.add_job("harness", JobSpec(n=32, created_s=0.0, page_wh=(2206, 3119), extra_null_fields=1, seed=seed))
    data.add_unbound("dev", 0.0)
    data.intake = {"job_id": prod, "env": "dev", "claimed_doc_type": "sim_form_a", "compare": {"env": "harness", "job_id": harness},
                   "symptom": "the evaluation harness reads a small mark as null; production read it"}
    return data


SCENARIOS: dict[str, Scenario] = {
    "healthy": Scenario("A healthy job", "nothing; a reporter's complaint with no red flag in the logs", build_healthy),
    "truncated_validator": Scenario("Truncated validator output", "reasoning validator runs out of output budget on every segment of the primary lane", build_truncated_validator),
    "retry_storm": Scenario("Retry storm", "rate-limit errors across several jobs in one window; two calls use all three attempts", build_retry_storm),
    "queue_backlog": Scenario("Queue backlog", "jobs created faster than a single worker finishes them; pipeline time is normal", build_queue_backlog),
    "build_skew": Scenario("Build skew", "jobs before a deployment run an older build that lacks the lane events", build_build_skew),
    "silent_segment_failure": Scenario("Silent segment failure", "one segment of the primary lane fails with a non-retryable error; the job ends done", build_silent_segment_failure),
    "cold_start_model_cache": Scenario("Cold start and cached model config", "containers keep the old model after a config switch (PH shape, no job id)", build_cold_start, None),
    "expired_logs": Scenario("Expired logs", "the reported job id exists in no environment's logs", build_expired_logs, None),
    "wrong_environment": Scenario("Wrong environment", "the job exists in UAT only; the reporter named DEV", build_wrong_environment),
    "wrong_job_id": Scenario("Wrong job id", "the job exists but belongs to another form than the one described", build_wrong_job_id),
    "high_semaphore_wait": Scenario("High semaphore wait", "model calls queue on the per-process limits", build_high_semaphore_wait),
    "harness_pdf_wrap": Scenario("Harness PDF wrap", "an evaluation harness renders the page 4/3 larger than production", build_harness_pdf_wrap, 1),
}


def generate(scenario: str, seed: int = DEFAULT_SEED) -> Dataset:
    if scenario not in SCENARIOS:
        raise KeyError(f"unknown scenario {scenario!r}; choose one of: {', '.join(SCENARIOS)}")
    data = SCENARIOS[scenario].build(seed)
    data.sort()
    return data


# ------------------------------------------------------------------------------------------------- latency runs
BASE_CONTRACT = {"parallel": True, "document_concurrency": 1, "request_timeout_s": 300.0, "max_retries": 3}
BASE_IDENTITY = {"form": "sim_form_a", "dataset_release": "sim-ds-v1", "evaluation_hash": "sim-eval-0001",
                 "document_set_hash": "sim-docs-0001", "field_policy_hash": "sim-policy-0001"}
RUNS: dict[str, dict[str, Any]] = {
    "base5": {"n": 5, "contract": BASE_CONTRACT, "identity": BASE_IDENTITY, "spec": {}, "note": "5 documents, concurrency 1"},
    "cand5_same": {"n": 5, "contract": BASE_CONTRACT, "identity": BASE_IDENTITY, "spec": {"provider_scale": 1.1, "seed": 41},
                   "note": "slightly slower model, same contract"},
    "cand5_conc4": {"n": 5, "contract": {**BASE_CONTRACT, "document_concurrency": 4}, "identity": BASE_IDENTITY,
                    "spec": {"sem_scale": 4.0, "rate_scale": 2.0, "sem_extra": 2.5, "seed": 42}, "note": "4 documents at once: more queueing"},
    "base5_nocontract": {"n": 5, "contract": None, "identity": BASE_IDENTITY, "spec": {"seed": 43},
                         "note": "contract not recorded"},
    "cand5_otherset": {"n": 5, "contract": BASE_CONTRACT, "identity": {**BASE_IDENTITY, "document_set_hash": "sim-docs-0002"},
                       "spec": {"seed": 44}, "note": "another set of documents"},
    "base30": {"n": 30, "contract": BASE_CONTRACT, "identity": BASE_IDENTITY, "spec": {"seed": 51}, "note": "30 documents, concurrency 1"},
    "cand30_same": {"n": 30, "contract": BASE_CONTRACT, "identity": BASE_IDENTITY, "spec": {"provider_scale": 1.08, "seed": 52},
                    "note": "30 documents, a little slower"},
    "cand30_slow": {"n": 30, "contract": BASE_CONTRACT, "identity": BASE_IDENTITY, "spec": {"provider_scale": 1.9, "seed": 53},
                    "note": "30 documents, much slower model"},
    "cand30_retries": {"n": 30, "contract": BASE_CONTRACT, "identity": BASE_IDENTITY,
                       "spec": {"retry_prob": 0.12, "seed": 54}, "note": "30 documents, many retries"},
}


def generate_run(name: str) -> Dataset:
    """A run of n documents on one worker, spaced so that no job queues behind another."""
    if name not in RUNS:
        raise KeyError(f"unknown run {name!r}; choose one of: {', '.join(RUNS)}")
    cfg = RUNS[name]
    data = Dataset(f"run:{name}", intake={"run": name, "contract": cfg["contract"], "identity": cfg["identity"], "note": cfg["note"]})
    for n in range(1, cfg["n"] + 1):
        kwargs = dict(cfg["spec"])
        kwargs.setdefault("seed", DEFAULT_SEED)
        data.add_job("dev", JobSpec(n=n, created_s=(n - 1) * 150.0, **kwargs))
    data.sort()
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 ok, 2 bad usage.")
    parser.add_argument("--scenario", required=True, help="one of: " + ", ".join(SCENARIOS))
    parser.add_argument("--out", default=str(DEMO_ROOT / "work" / "demo"), help="output folder (default work/demo)")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args(argv)
    try:
        data = generate(args.scenario, args.seed)
    except KeyError as exc:
        print(f"error: {exc.args[0]}")
        return EXIT_USAGE
    paths = data.write(Path(args.out))
    total = sum(len(v) for v in data.envs.values())
    print(f"{SIM_NOTICE}\nwrote {total} events and {len(paths)} files to {args.out}")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
