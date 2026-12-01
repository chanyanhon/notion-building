# Appendix D: Event and Field Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Triage Decision Rules]]

> AI reader note: this is the list of every structured latency event that the service code emits, with its component, stage, fields, the moment it fires, and the places where it is conditional or missing; plus the families of free-text log lines that a triage reads next to the events. Use it to answer "does this event exist", "which fields does it carry", "does it fire at the start or at the end", "why is it absent from this trace". It was built on 2026-11-27 by scanning every call of the event emitter and of the timer helper in the service code under `app/` (develop branch; 52 call sites, 34 distinct event names) and by reading each emit site and the code around it. Live logs were not read for this page, a deployed build can differ from develop, and a field that is absent from an event may simply have a value of `None` (dimensions with no value are dropped). The code's own event catalog has 28 entries and does not list six of the emitted events; section 4 names them. Do not invent an event, a field or a value that is not on this page. Never write real job ids, table names, bucket names, endpoints or log lines taken from a live trace into a document: every example here is a pattern with placeholders.

---

## 1. What is one event

A latency event is one log record from the logger named `ocr.latency` at level INFO, whose message text is always `latency_event`. The structured content is in the record's `event` object. The JSON record written to the log store has these top-level keys:

| Key | Meaning |
|---|---|
| `timestamp` | Second resolution (the log store adds its own millisecond time) |
| `level`, `logger`, `message` | INFO, `ocr.latency`, `latency_event` |
| `job_id` | Injected by a logging filter from the job context, or `-` when none is bound |
| `event` | The object with all event keys |
| the event keys again, flattened | Copied to the top level unless a key with that name is already there (so `job_id` of the envelope wins) |
| `exception` | A formatted traceback list, only for records that carry exception info; never on a latency event |

The keys of every event, as built by the emitter:

| Field | Meaning | Notes |
|---|---|---|
| `latency_event_version` | The schema version, 1 | A constant in the code |
| `event_name` | The event | Section 3 |
| `component` | Which part emitted it | For three events it is not what the code's catalog says (section 4) |
| `stage` | The phase | |
| `status` | `success` by default; `error` for a failed timed block or a failed attempt; `retry` for `llm_retry` | Only these three values appear in the emit sites |
| `job_id` | The job, or `-` | Section 6 lists events that may carry no job id |
| `duration_s` | Seconds, rounded to milliseconds, never below 0 | Optional: absent on the events that fire at the start, and on `llm_retry` (which carries `retry_delay_s`) |
| other keys | The event's own dimensions (section 3) | A dimension whose value is `None` is not written |

Two ways an event is emitted. A direct call writes the event where the code decides to. A timer wraps a block of code and writes one event when the block exits, with `duration_s` from the block's start and `status=error` plus `error_type` (the exception class name, never its text) if the block raised. For timer events the start is therefore the event time minus `duration_s`; for direct calls the same rule holds where the code measured a duration from its own start. No event states its own start time.

## 2. The reading rules in one table

| Rule | Consequence |
|---|---|
| An event is written at completion | There are no start events; the exceptions are `api_submit_received`, `background_task_scheduled` and `worker_started`, which are written when the thing begins or is scheduled and carry no duration (`worker_started` carries `queue_wait_s`; `llm_retry` also has no `duration_s` and carries `retry_delay_s`) |
| A failed attempt writes its own event | A model-call error event is one attempt, not the job |
| `retry_count` is the retry total of one service object (one lane in one job), not of one call | Never read it as "this call retried n times" |
| Several events repeat per job | `dynamodb_job_read`, `llm_call_completed`, `pdf_segment_completed`, `object_upload` and the config reads occur many times |
| Not every job emits every event | Dual-lane events need a second lane; review events need LOW fields; storage events depend on the storage settings |

## 3. The catalogue

Column "In code catalog" says whether the event is in the code's own event catalog (a tuple in the latency-baseline script). Fields listed are the ones beyond the common ones of section 1.

### 3.1 API events (`fastapi` and friends)

| Event | Component / stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `api_submit_received` | `fastapi` / `request` | `doc_type`, `file_size_bytes`, `feature_count` | At the start: after the form and token fields were checked and the body was read, before the job record is created | yes | No duration. A request rejected before this point (missing form field, missing token fields, empty file) emits nothing |
| `input_document_upload` | `s3` / `input_storage` | `operation` (`put_object`), `file_size_bytes` | At completion of the original-document upload | **NO** | Only when an object-store bucket is configured. On failure `status=error`, the job is marked error and the API answers HTTP 500. It wraps an `object_upload` event, so one upload writes two events |
| `celery_dispatch` | `redis_celery` / `queue` | `operation` (`apply_async`), `doc_type`, `feature_count`, `payload_bytes` | At completion of the hand-over to the broker | yes | Only when a broker is configured; the task id equals the job id |
| `background_task_scheduled` | `fastapi_background_tasks` / `queue` | `doc_type` | After the work was scheduled in-process | **NO** | Used instead of `celery_dispatch` when no broker is configured; no duration |
| `api_submit_completed` | `fastapi` / `request` | `doc_type`, `file_size_bytes`, `feature_count`, `execution_mode` (`celery` or `background_tasks`) | At the end of the submit handler, before the response is returned | yes | `duration_s` is the whole submit call |
| `api_result_lookup` | `fastapi` / `result` | `operation` (`get_job`), `found` (true or false), `result_status` (the stored status, or `missing`) | After the job record read of a result poll | yes | One per poll. A missing job gives `found=false` and a 404; no completion event follows |
| `api_result_completed` | `fastapi` / `result` | `result_status`, `doc_type`, `low_confidence_image_count` | At the end of a result poll | yes | `result_status` values in the OCR path: `pending`, `stale`, `error`, `completed`. `stale` means pending or started for more than 900 seconds since the later of start and creation. For classification jobs the mapped status in lower case |

### 3.2 Job-store events (`dynamodb` / `job_store`)

All are timer events. All carry `operation` and `table` (the name of the job table; this series never prints it).

| Event | `operation` | Extra fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `dynamodb_job_create` | `put_item` | `doc_type`, `file_size_bytes` | After the record is written at submit | yes | Status `pending` is written here |
| `dynamodb_job_read` | `get_item` | none | After each read of the record | yes | Written by result polls and by the worker (a duplicate check and a read for the creation time), so one job has many |
| `dynamodb_job_started` | `update_item` | none | After the status is set to started | yes | |
| `dynamodb_job_acquire` | `update_item` | none | After a conditional claim of a job that looks abandoned | **NO** | Only when a started job is older than the stale threshold (280 seconds in the code). As read, a failed condition is caught inside the timed block, so the event does not show whether the claim was granted |
| `dynamodb_job_done` | `update_item` | `result_bytes`, `pipeline_elapsed_s` | After the result is stored | yes | Fires before `worker_completed` |
| `dynamodb_job_error` | `update_item` | `error_present` | After the error text is stored | yes | On the final attempt only, or after the recovery cap, or after an upload failure |

### 3.3 Worker events (`celery_worker` / `worker`)

| Event | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|
| `worker_started` | `task_type` (`ocr` or `classification`), `doc_type` (OCR) or `profile_id` (classification), `retry_number`, `queue_wait_s`, `worker_pid` (OCR only) | At the start, before the job is marked started | yes | No duration. `queue_wait_s` is the current time minus the stored creation time, floored at 0; it uses the clocks of two processes, and this series did not check clock skew. A duplicate delivery that exits at the duplicate check writes no `worker_started` |
| `worker_completed` | `task_type`, `doc_type`, `pipeline_elapsed_s`, `worker_overhead_s`, `field_count`, `segment_count`, `retry_number` (OCR); `profile_id` and `pipeline_elapsed_s` (classification) | After the result is stored | yes | `duration_s` is the worker's wall time from task start. `worker_overhead_s` is that minus the pipeline time, floored at 0 |
| `worker_failed` | `task_type`, `doc_type` or `profile_id`, `retry_number`, `error_type`; `status=error` | In the handler of an exception | yes | The task is retried (up to 3 retries with back-off); the job is marked error only on the last attempt, so a failed event does not mean the job ended in error |

### 3.4 Pipeline events (`ocr_pipeline`)

| Event | Stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `feature_completed` | `feature` | `feature_id`; `status`; `error_type` on error | At the end of a step | yes | Not written when a step cannot be resolved (config or feature class not found): that step is a failed step with no event |
| `feature_prefetch_completed` | `feature_prefetch` | `feature_id`; `error_type` on error | At the end of the look-ahead run of the next step | yes | The validator look-ahead. A failed look-ahead is logged and the step runs inline |
| `pipeline_completed` | `pipeline` | `doc_type`, `country`, `channel`, `feature_count`, `features`, `segment_count`, `field_count`, `confidence_enabled`, `primary_elapsed_s`, `secondary_extraction_elapsed_s`, `dual_lane_extraction_wall_s`, `validator_elapsed_s`, `secondary_validator_elapsed_s`, `parallel_extract_wall_s`, `confidence_compare_s`, `secondary_confidence_compare_s`, `review_images_total_s`, `primary_retry_count`, `secondary_retry_count`, `validator_retry_count`, `secondary_validator_retry_count`, `failed_step_count` | At the end of the run, also after an aborted step | yes | `status=error` when any step failed. The loop stops at the first failed step. The timing fields are copied from the timings dictionary; those not set for a profile are absent |
| `lane_extraction_completed` | `lane_extraction` | `lane` (`primary` or `secondary`), `profile_id`, `pipeline_group`, `field_count`, `segment_count`, `retry_count`; error variant: no counts, `error_type` | At the end of one extraction lane | yes | `duration_s` is the lane's wall time; the secondary lane exists only in dual-lane configurations |
| `lane_validator_completed` | `lane_validator` | `lane`, `profile_id`, `pipeline_group`, `field_count`, `retry_count`; error variant: no `field_count`, `error_type` | At the end of one validator run | yes | A failed look-ahead is re-run inline, so a job can hold an error event and a success event for the same lane |
| `lane_merge_completed` | `lane_merge` | `lane` (`secondary`), `profile_id`, `pipeline_group`, `field_count`, `override_field_count`, `overlay_non_null_count` | After the second lane was merged into the first | yes | Dual-lane only. `field_count` and `override_field_count` carry the same number (the size of the override scope). No error variant |
| `lane_confidence_compare_completed` | `lane_confidence_compare` | `lane` (`secondary`), `profile_id`, `pipeline_group`, `field_count`, `high_count`, `low_count`, `retry_count` | After the second lane's fields were compared with its validator | yes | Dual-lane only; counts are over the override scope |
| `bbox_detection_completed` | `bbox_detection` | `model`, `segment_count`, `detected_count`, `missed_count` | After the review-box detection | **NO** | Only when box detection is enabled, LOW fields exist and the box model is not a reasoning family. `missed_count` is requested minus detected, and the code requests every eligible field in every segment, so a non-zero value alone does not mean a field was never found. A failure is logged, not evented |
| `review_images_completed` | `confidence_review_storage` | `image_count`, `low_confidence_field_count`; error variant: no `image_count`, `error_type` (always `review_storage_error`) | After the review images were stored | yes | `component` is the storage backend (`local`, `s3` or `azure`), not a fixed text. Not written when no image was annotated (early return) |

### 3.5 Segmentation events (`ocr_pipeline` / `segmentation` or `pdf_render`)

The generic text "segment" hides six emit sites. Which one fires depends on the method that was called.

| Variant | Event and fields | `status` | What it is |
|---|---|---|---|
| Streaming | `pdf_segment_completed`: `dpi`, `layout`, `page_count`, `segment_count`, `segment_bytes`, `input_bytes`, `streaming` (true) | success | The generator that renders pages lazily was exhausted. Used by extraction, by the validator and by the review pass. Its duration covers the consumer's work between pages (the model calls), so it is about the lane's wall time and not a render cost |
| Streaming, split A4 | the same, plus `split_a4_fallback` (true) | success | A two-page A4 pair was stitched into one wide page |
| Streaming, error | the same without `streaming` and without `error_type` | error | An exception inside the generator |
| Multi-page streaming | `pdf_segment_completed` with `streaming` (true) | success or error | The per-form-page mode with custom regions; the error variant has no `error_type` |
| Whole PDF | `pdf_segment_completed`: `split_a4_fallback` (true or false), no `streaming` | success | The whole document at once. As read, no application path calls this method |
| Render | `pdf_render_completed`: `dpi`, `input_bytes`, `page_count`; error variant has `error_type` | success or error | Whole-PDF page rendering. As read, no application path calls it; the event exists in the code but is not expected in a normal job trace |

In the code's catalog both events are listed. An empty search for `pdf_render_completed` on a normal extraction job is therefore not an anomaly.

### 3.6 Model-call events (`llm_proxy`)

| Event | Stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `llm_call_completed` (success) | `llm_call` | `model`, `feature_role`, `model_family` (`gpt4`, `reasoning` or `gemini`), `reasoning_effort` (reasoning family only), `response_format`, `structured_output`, `message_count`, `image_payload`, `rate_limiter_wait_s`, `semaphore_wait_s`, `retry_count` | After one successful attempt | yes | `duration_s` covers the waits and the provider call of this attempt only |
| `llm_call_completed` (error) | `llm_call` | `model`, `feature_role`, `model_family`, `reasoning_effort`, `response_format`, `structured_output`, `error_type`, `retry_count`; `status=error` | After one failed attempt | yes | No wait fields, no `message_count`, no `image_payload`. The event is written for every failed attempt, retried or not |
| `llm_retry` | `llm_retry` | `model`, `feature_role`, `model_family`, `attempt`, `max_retries`, `retry_delay_s`, `error_type`; `status=retry` | After a failed attempt that will be retried, before the wait | yes | No duration. `max_retries` is the number of attempts (3 by default), so at most 2 of these per call. Only rate-limit, timeout, connection and server errors are retried. The delay honours a retry-after header when the provider sends one, and includes random jitter |

Values of `feature_role` found in the code: `primary`, `secondary`, `primary_validator`, `secondary_validator`, `classification`, `bbox_detection`, and `unknown` as the default. The order inside one retried attempt is: the error `llm_call_completed`, then `llm_retry`, then the wait, then the next attempt.

### 3.7 Storage, config and startup events

| Event | Component / stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `object_upload` | `s3` or `azure_blob` / `storage` | `operation` (`put_object` or `upload_blob`), `object_bytes`, `bucket` (S3 only) | After an upload | yes | Written for review images and for the input document |
| `object_download` | `s3` or `azure_blob` / `storage` | `operation` (`get_object` or `download_blob`), `bucket` (S3 only) | After a download | yes | Written when a result poll fetches review images; section 6 on its job id |
| `dynamodb_config_read` | `dynamodb` / `config_store` | `operation` (`get_item`), `table`, `config_type`, `config_key` | After a profile or policy read | **NO** | The key is a configuration identifier |
| `dynamodb_feature_config_read` | `dynamodb` / `feature_config` | `operation`, `table`, `partition_key`, `sort_key` | After a feature-config read | **NO** | The keys name country, form, channel and feature; an exact-channel miss followed by a wildcard read gives two events |
| `redis_connection_check` | `redis` / `startup` | `operation` (`ping`), `endpoint` (the masked address, without credentials), `ssl_verify` | At service start | yes | Carries no job id; it is not part of a job trace |

## 4. What the code's own catalog gets wrong

The catalog is a tuple in the latency-baseline script of the service repository. It lists 28 events. Compared with the emit sites:

| Gap | Detail |
|---|---|
| Emitted but not listed (6) | `input_document_upload`, `background_task_scheduled`, `dynamodb_job_acquire`, `dynamodb_config_read`, `dynamodb_feature_config_read`, `bbox_detection_completed` |
| Listed but never emitted | none |
| Component differs | The catalog says `object_storage` for `object_upload` and `object_download`; the code writes `s3` or `azure_blob`. The catalog says `confidence_review_storage` as the component of `review_images_completed`; that text is the stage, and the component is the storage backend |

Consequence: a dashboard or an alert built from the catalog misses six events and can filter on components that no record has. The demo's parity checker compares its own event table with the code and prints the emitted events it does not generate.

## 5. One normal job, event by event (pattern)

ILLUSTRATIVE order for one extraction job through the queue, one dual-lane configuration, polling twice. Times are not shown; this is the order of writing.

| # | Event | Side |
|---|---|---|
| 1 | `api_submit_received` | API |
| 2 | `dynamodb_job_create` | API |
| 3 | `object_upload`, then `input_document_upload` | API |
| 4 | `celery_dispatch` | API |
| 5 | `api_submit_completed` | API |
| 6 | `dynamodb_job_read` (once or twice), `worker_started`, `dynamodb_job_started` | Worker |
| 7 | `dynamodb_feature_config_read`, `dynamodb_config_read` (resolution of the first step) | Worker |
| 8 | `llm_call_completed` per segment, `llm_retry` where needed | Worker |
| 9 | `pdf_segment_completed` (streaming) per lane, per validator and per review pass; `lane_validator_completed`; `feature_prefetch_completed` | Worker |
| 10 | `lane_extraction_completed` (two), `lane_merge_completed`, `feature_completed` | Worker |
| 11 | `lane_confidence_compare_completed`, `bbox_detection_completed`, `object_upload` per review image, `review_images_completed`, `feature_completed` | Worker |
| 12 | `pipeline_completed`, `dynamodb_job_done`, `worker_completed` | Worker |
| 13 | per poll: `api_result_lookup`, `dynamodb_job_read`, `api_result_completed` (and `object_download` per review image on the last poll) | API |

## 6. Free-text log families that a triage reads

Events never replace these lines: the page size, the segment layout, the failure of a segment and the token budget exist only here. Patterns below use placeholders; they are not real lines. The worker logs at level INFO by default, so lines the code writes at debug level (for example the rate-limit wait text and the retry-after note) are not in the logs.

| Family | Level | What it carries | Use in a triage |
|---|---|---|---|
| `[Segmenter] page=<n> grid=<cols>x<rows> overlap=<p>% -> <k> segments (page: <w>x<h>, seg avg: <w>x<h>)` | INFO | Page index, grid, overlap, segment count, rendered page size, average segment size | Input parity: the page size says whether two runs saw the same pixels. It repeats per lane, validator and review pass |
| `[Segmenter] page=<n> custom=<k> regions dpi=<d> (page: <w>x<h>)` | INFO | The same for custom-region layouts | Same use |
| `[Segmenter] Page <n> (...) would render to <px> px (> <limit> limit); retry <r> at dpi/2=<d>` | WARNING | A page too large for the render budget; the DPI is halved and the render retried | The DPI differs from the configured one |
| `[Segmenter] FALLBACK: 2-page A4-portrait PDF detected (pages: ...)` | WARNING | The stitching path for a two-page A4 pair | Explains a changed page size; three emit sites |
| `[Segmenter/multipage] ...` | INFO and WARNING | Per-form-page mode summary; a region whose page index is out of range is skipped | Fewer segments than expected |
| `[V3] <job>[<doc>]/<segment>: <n> fields, <w>x<h> px, image_bytes=<b>, memory=<m>` and the following `building prompt` and `prompt_ready` lines | INFO | One segment's start, prompt size and process memory | Which segment, how big, how much memory |
| `[V3] <job>[<doc>]/<segment>: <n> fields in <s>s` | INFO | A segment finished | Per-segment wall time |
| `[V3] <job>[<doc>]/<segment>: FAILED - <exception text> (<s>s)` | **ERROR** | A segment failed and was swallowed: its fields are empty and the step goes on | The silent-failure signal; the exception text can contain model messages, so never paste it. Whole-document variants carry `whole-doc` in the text |
| `[V3] Pydantic validation failed (...), returning raw` and `normalise_with_contract_model=True but no schema class` | WARNING | The contract-model normalisation could not run | Values returned as raw strings |
| `[LLM] Client initialised - base_url=... model=... family=... timeout(...)` | INFO | The address and model of a client | Names an address: never paste |
| `[LLM_TRACE] about to call model=... family=... payload_bytes=... image_blocks=... memory=...`, then `entering request call after wait: rate_limit_wait_s=... semaphore_wait_s=...`, then `completed in <s>s result_type=...` | INFO | One model call's size, waits and result type | Waits in text form; process memory for out-of-memory suspects |
| `[LLM] reasoning usage - effort=<e> total_budget=<n> completion=<n> reasoning=<n> output=<n> finish=<r>` | INFO | The token use of a reasoning-family call | `output=0` or `finish=length` means the budget was consumed by hidden reasoning |
| `[LLM] Reasoning model output was TRUNCATED (finish_reason='length') ...` | exception text | Raised, then caught by the segment catch | Appears inside the `[V3] ... FAILED` line, not as its own line |
| `[LLM] Attempt <a>/<n> failed (<ErrorClass>: ...) - retrying in <s>s` | WARNING | The text twin of `llm_retry` | Same facts; the error text may be long |
| `[Extraction] Starting`, `[Extraction] Completed: <n> fields`, `[Extraction] Lane B crop error: null Lane B results will not clear Lane A for <field names>` | INFO, WARNING | Step boundaries; the protected-field rule after a failed second-lane crop | The warning shows a Lane B crop failed; it names fields, not values |
| `[Confidence] Starting`, `Prefetch: ...`, `Validation complete: HIGH=<h> LOW=<l> total=<t>`, `LLM bbox detection complete: ... segments=<s> requested=<r> detected=<d> missed=<m>` | INFO | Confidence step progress and totals | The HIGH and LOW totals; the box counts |
| `[Confidence] bbox_model=<m> is a reasoning model; skipping review images` and `[Confidence] Parallel bbox detection failed ...; skipping review images` | WARNING, ERROR with traceback | Review images were skipped | Missing review images with good values |
| `[Confidence] Uploaded review image to S3: ...` and `S3 upload: ...` | INFO | A storage address with bucket and key | Names resources: never paste |
| `Pipeline started: job=... features=...`, `Executing feature ...`, `Feature ... completed in <s>s`, `Pipeline aborted at step ...`, `Look-ahead prefetch for ... failed - will run inline`, `Pipeline completed: job=<id> elapsed=<s>s steps=<n> fields=<n>` | INFO, WARNING, ERROR | Executor boundaries | `Pipeline completed` is one of the six trace-tool markers |
| `Task received: job=... pdf_size=... retry=<n>/<max> memory=...` and `Job <id> completed in <s>s - <n> fields (celery task)` | INFO | Worker boundaries | Size and memory; the retry number |
| Duplicate and recovery lines: `treating as duplicate`, `previous worker presumed dead, re-executing (recovery <n>/<max>)`, `exhausted <max> recovery attempts - marked error` | INFO, WARNING, ERROR | Redelivery handling | A worker died mid-job, or a duplicate delivery was blocked |
| `Dispatching job to Celery worker: ...` and `Input document uploaded to S3: job=... bucket=... key=...` | INFO | Submit boundaries; the second names bucket and key | Never paste |
| The task-queue library's own success line, which would hold the result | INFO | The return value, truncated | The reason the stored result needs a separate read (page 3) |

## 7. Fields by meaning

| Meaning | Fields | Caution |
|---|---|---|
| Time spent | `duration_s`; `queue_wait_s`; `pipeline_elapsed_s`; `worker_overhead_s`; `primary_elapsed_s`, `validator_elapsed_s`, `parallel_extract_wall_s`, `dual_lane_extraction_wall_s`; `retry_delay_s` | Mixed clocks: `queue_wait_s` compares two processes' wall clocks, the others are measured inside one process |
| Waiting inside a call | `rate_limiter_wait_s`, `semaphore_wait_s` | Success events only; they are part of `duration_s` |
| Retries | `retry_count`, `primary_retry_count`, `secondary_retry_count`, `validator_retry_count`, `secondary_validator_retry_count`, `attempt`, `max_retries`, `retry_number` | `retry_number` is the task-queue retry of the whole task; `retry_count` is the cumulative model-call retries of one lane object; `attempt` and `max_retries` belong to one call |
| Size | `file_size_bytes`, `payload_bytes`, `object_bytes`, `result_bytes`, `input_bytes`, `segment_bytes`, `message_count` | Bytes, not pixels |
| Count of work | `feature_count`, `segment_count`, `page_count`, `field_count`, `image_count`, `detected_count`, `missed_count`, `low_confidence_field_count`, `low_confidence_image_count`, `failed_step_count` | `field_count` means different things per event (a lane, a validator, the pipeline) |
| Confidence | `high_count`, `low_count`, `confidence_enabled` | Counts over the override scope on the lane compare event; the whole-job totals are in the `[Confidence]` text line |
| Merge | `override_field_count`, `overlay_non_null_count` | 0 of n means the second lane returned nothing for its scope |
| Model | `model`, `model_family`, `reasoning_effort`, `feature_role`, `response_format`, `structured_output`, `image_payload` | The family is chosen by the model name prefix; a model outside the prefix list takes the non-reasoning path (Case AY) |
| Layout | `dpi`, `layout`, `split_a4_fallback`, `streaming` | `layout` is the segment configuration name |
| Identity of config | `profile_id`, `pipeline_group`, `config_type`, `config_key`, `partition_key`, `sort_key` | Identifiers, not values; they can name a country or a form |
| Outcome | `status`, `error_type`, `error_present`, `result_status`, `found`, `execution_mode` | `error_type` is a class name only |
| Resource names | `table`, `bucket`, `endpoint` | Real resource names; they stay in the private evidence folder |

## 8. Gaps to remember

- A result poll writes its events with the job id inside the event object, but the job context is bound only at submit and at worker start, so the envelope `job_id` of a poll record is `-` as read from the code. A text search on the id still matches them; a search on the top-level key may not. An `object_download` written during a poll carries no id at all, as read, so it cannot be found by id. This was read from the code, not observed on a live job.
- The retention check, the broker and platform metrics, the provider's own queueing and the real route of a call are not application events (page 3).
- The classification worker writes `worker_started`, `worker_completed` and `worker_failed`, but no pipeline events.
- The PH eKYC service is a different stack with no job id in its lines; its provider events and configuration-load line are described on page 3 and in Appendix C.
- The demo generates most of these events and none of the object-store events, the config reads, the broker check or the classification events (page 9).

## 9. What this page could not verify

- No live log was read. Whether a deployed environment emits every event, and whether the deployed build equals develop, is not known from the repository.
- The behaviour of the task-queue library's truncation of its success line was not read.
- Clock skew between the API and the worker was not checked, so the exactness of `queue_wait_s` is unknown.
- Which paths call the whole-PDF render and segment methods was checked in the application code only; tests and evaluation code can call them.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | [[9. Live Demo: The Trace Triage Demo Repo]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Triage Decision Rules]]
