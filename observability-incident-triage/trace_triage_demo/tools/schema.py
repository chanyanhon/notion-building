"""The event schema, the text-line templates and the lists the demo mirrors.

Every name below was read from the service code (app/core/latency_logging.py, app/clients/cloudwatch.py,
app/pipeline, app/worker, app/routers) or from the bug-fix tooling (ocr_eval_projects bugfix.py, cases.py,
case_workflow.py, ekyc_checks.py) when this demo was written. ``tools/check_parity.py`` compares the event
table with a real service checkout when one is available. Values are NEVER copied from real logs.
"""

from __future__ import annotations

from math import ceil

# ---------------------------------------------------------------- the JSON record (as in _JsonFormatter)
RECORD_KEYS = ("timestamp", "level", "logger", "message", "job_id")  # then "event", then the flattened event keys
COMMON_EVENT_FIELDS = ("latency_event_version", "event_name", "component", "stage", "status", "job_id", "duration_s")
LATENCY_LOGGER = "ocr.latency"
LATENCY_MESSAGE = "latency_event"
LATENCY_EVENT_VERSION = 1
STATUS_VALUES = ("success", "error", "retry")
UNBOUND_JOB_ID = "-"  # a record emitted before the job id is bound carries a dash

# ---------------------------------------------------------------- emitted events: (component, stage, dimensions)
EVENTS: dict[str, tuple[str, str, tuple[str, ...]]] = {
    "api_submit_received": ("fastapi", "request", ("doc_type", "file_size_bytes", "feature_count")),
    "dynamodb_job_create": ("dynamodb", "job_store", ("operation", "table", "doc_type", "file_size_bytes")),
    "input_document_upload": ("s3", "input_storage", ("operation", "file_size_bytes")),
    "celery_dispatch": ("redis_celery", "queue", ("operation", "doc_type", "feature_count", "payload_bytes")),
    "background_task_scheduled": ("fastapi_background_tasks", "queue", ("doc_type",)),
    "api_submit_completed": ("fastapi", "request", ("doc_type", "file_size_bytes", "feature_count", "execution_mode")),
    "api_result_lookup": ("fastapi", "result", ("operation", "found", "result_status")),
    "api_result_completed": ("fastapi", "result", ("result_status", "doc_type", "low_confidence_image_count")),
    "dynamodb_job_read": ("dynamodb", "job_store", ("operation", "table")),
    "dynamodb_job_started": ("dynamodb", "job_store", ("operation", "table")),
    "dynamodb_job_done": ("dynamodb", "job_store", ("operation", "table", "result_bytes", "pipeline_elapsed_s")),
    "dynamodb_job_error": ("dynamodb", "job_store", ("operation", "table", "error_present")),
    "dynamodb_job_acquire": ("dynamodb", "job_store", ("operation", "table")),
    "worker_started": ("celery_worker", "worker", ("doc_type", "task_type", "retry_number", "queue_wait_s", "worker_pid")),
    "worker_completed": ("celery_worker", "worker", ("doc_type", "task_type", "retry_number", "pipeline_elapsed_s",
                                                      "worker_overhead_s", "field_count", "segment_count")),
    "worker_failed": ("celery_worker", "worker", ("doc_type", "task_type", "retry_number", "error_type")),
    "pipeline_completed": ("ocr_pipeline", "pipeline", (
        "doc_type", "country", "channel", "feature_count", "features", "segment_count", "field_count",
        "confidence_enabled", "primary_elapsed_s", "secondary_extraction_elapsed_s", "dual_lane_extraction_wall_s",
        "validator_elapsed_s", "secondary_validator_elapsed_s", "parallel_extract_wall_s", "confidence_compare_s",
        "secondary_confidence_compare_s", "review_images_total_s", "primary_retry_count", "secondary_retry_count",
        "validator_retry_count", "secondary_validator_retry_count", "failed_step_count")),
    "feature_completed": ("ocr_pipeline", "feature", ("feature_id",)),
    "feature_prefetch_completed": ("ocr_pipeline", "feature_prefetch", ("feature_id",)),
    "pdf_render_completed": ("ocr_pipeline", "pdf_render", ("dpi", "input_bytes", "page_count")),
    "pdf_segment_completed": ("ocr_pipeline", "segmentation", (
        "dpi", "layout", "page_count", "segment_count", "segment_bytes", "input_bytes", "streaming", "split_a4_fallback")),
    "llm_call_completed": ("llm_proxy", "llm_call", (
        "model", "feature_role", "model_family", "reasoning_effort", "response_format", "structured_output",
        "message_count", "image_payload", "rate_limiter_wait_s", "semaphore_wait_s", "retry_count")),
    "llm_retry": ("llm_proxy", "llm_retry", (
        "model", "feature_role", "model_family", "attempt", "max_retries", "retry_delay_s", "error_type")),
    "lane_extraction_completed": ("ocr_pipeline", "lane_extraction", (
        "lane", "profile_id", "pipeline_group", "field_count", "segment_count", "retry_count")),
    "lane_validator_completed": ("ocr_pipeline", "lane_validator", (
        "lane", "profile_id", "pipeline_group", "field_count", "retry_count")),
    "lane_merge_completed": ("ocr_pipeline", "lane_merge", (
        "lane", "profile_id", "pipeline_group", "field_count", "override_field_count", "overlay_non_null_count")),
    "lane_confidence_compare_completed": ("ocr_pipeline", "lane_confidence_compare", (
        "lane", "profile_id", "pipeline_group", "field_count", "high_count", "low_count", "retry_count")),
    "bbox_detection_completed": ("ocr_pipeline", "bbox_detection", (
        "model", "segment_count", "detected_count", "missed_count")),
    "review_images_completed": ("s3", "confidence_review_storage", ("image_count", "low_confidence_field_count")),
}
# an event emitted from a LatencyTimer or an error path may also carry this dimension
ERROR_DIMENSION = "error_type"

# The code's own EVENT_CATALOG (scripts/generate_latency_baseline.py) lacks these six emitted events.
EVENTS_MISSING_FROM_CODE_CATALOG = (
    "input_document_upload", "background_task_scheduled", "dynamodb_job_acquire",
    "dynamodb_config_read", "dynamodb_feature_config_read", "bbox_detection_completed",
)

# ---------------------------------------------------------------- model families (copied from LLMService)
REASONING_PREFIXES = (
    "gpt-5-mini", "gpt-5-nano", "gpt-5.", "gpt-5-chat", "gpt-6",
    "o1", "o1-mini", "o1-preview", "o3", "o3-mini", "o4-mini",
)
REASONING_MAX_COMPLETION_TOKENS = {"low": 8_000, "medium": 20_000, "high": 40_000}
REASONING_MAX_COMPLETION_TOKENS_DEFAULT = 8_000


def model_family(model: str) -> str:
    """'gpt4' | 'reasoning' | 'gemini', by model-name prefix, as in the service."""
    name = model.lower().split("/")[-1]
    if name.startswith("gemini"):
        return "gemini"
    if any(name.startswith(prefix) for prefix in REASONING_PREFIXES):
        return "reasoning"
    return "gpt4"


# ---------------------------------------------------------------- limits (the code's documented defaults)
LLM_MAX_CONCURRENT = 5      # in-flight model requests per process
LLM_RATE_LIMIT_RPM = 60     # request budget per process per minute
LLM_MAX_RETRIES = 3         # ATTEMPTS per call
LLM_BASE_DELAY_S = 2.0
LLM_MAX_DELAY_S = 60.0
LLM_RETRY_JITTER_S = 1.0
MAX_CONCURRENT_SEGMENTS = 4  # per lane, per job
STALE_STARTED_THRESHOLD_S = 280.0   # worker re-claims a "started" job after this
STALE_JOB_THRESHOLD_S = 900         # API calls a pending job "stuck" after this
MAX_RECOVERY_ATTEMPTS = 2
RETRYABLE_ERRORS = ("RateLimitError", "APITimeoutError", "APIConnectionError", "InternalServerError")

# ---------------------------------------------------------------- stream names (two releases, one log group)
STREAM_API = "sim-api-release"
STREAM_WORKER = "sim-worker-release"

# ---------------------------------------------------------------- text lines (as in the code; EM DASH where the code has it)
DASH = "\u2014"
ARROW = "\u2192"

FEATURE_EXTRACTION = "general_genai_extraction"
FEATURE_CONFIDENCE = "general_genai_confidence_validation"

# ---------------------------------------------------------------- tools of the bug-fix workflow (verbatim)
TRACE_MARKERS = {
    "segmenter_page": r"\[Segmenter\][^\n]*page:",
    "lane_merge_completed": r"lane_merge_completed",
    "validation_complete": r"Validation complete: HIGH=\d+ LOW=\d+ total=\d+",
    "pipeline_completed": r"Pipeline completed: job=\S+ elapsed=[\d.]+s",
    "extraction_secondary": r"\[extraction_secondary\]/\w+: \d+ fields in [\d.]+s",
    "error": r"\b(ERROR|Traceback|Exception)\b",
}
NOT_FOUND_TEXT = "[NOT FOUND] no events for {job} in {env} (try another environment: dev, uat or prod; DEV logs expire)"
RESULT_NOT_FOUND_TEXT = "job record not found (records expire in DEV)"

# case tool: root_cause and track lists (ocr_eval_projects/src/ocr_eval_projects/cases.py, case_workflow.py)
ROOT_CAUSES = ("unknown", "config", "prompt", "postprocess", "crop_region", "model", "code", "data_gt", "infra",
               "not_reproducible")
TRACKS = ("accuracy", "contract", "defect")

# the evidence each bucket needs before the label is written (page 6 of the series)
EVIDENCE_NEEDED = {
    "config": "reproduces on the deployed config; crop and page size seen in the trace; a controlled A/B improves the field",
    "prompt": "same as config, with the lever being hint wording",
    "crop_region": "same as config, with the lever being a crop band or DPI",
    "postprocess": "raw lane output right, only the format wrong; a deterministic rule fixes every document checked",
    "code": "the step ran and the result is wrong; a failing unit test on the base branch",
    "data_gt": "original differs from the reporter's copy (hash), or does not show the field, or ground truth wrong",
    "model": "same document fails with identical inputs on the deployed build and in a pinned local run, or a probe is negative",
    "infra": "a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix",
    "not_reproducible": "N of N repeats on the deployed build return the expected value; our own job id recorded",
    "unknown": "a written list of what was checked and what was proven",
}

# ---------------------------------------------------------------- comparability (ocr_eval_workbench catalog/comparability.py)
COMPARABILITY_ITEMS = ("form", "dataset_release", "evaluation_hash", "document_set_hash", "field_policy_hash",
                       "execution_contract_hash")
# matrix runs record these four contract values (ocr_eval_mlflow experiments/matrix.py)
CONTRACT_KEYS = ("parallel", "document_concurrency", "request_timeout_s", "max_retries")
GATE_P95_MAX_INCREASE = 0.25   # workspace gate text: p95 at most +25 percent against the worst baseline run
GATE_RETRY_RATE_MAX = 0.05     # workspace gate text: retry rate at most 5 percent
MIN_DOCS_FOR_PERCENTILE = 20   # below this, ceil(0.95 * n) - 1 is the last index: p95 equals the maximum


def nearest_rank_index(n: int, percentile: float) -> int:
    return max(0, ceil(percentile / 100 * n) - 1)
