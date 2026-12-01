# 3. What We Can See: Telemetry and Job Records

Navigation: Previous: [[2. Core Idea: Evidence Before Theory]] | [[Home]] | Next: [[4. The Triage Procedure from Job ID to Track]]

---

**Time:** 5 minutes.
**Say this:** "There are two sources of truth about one job: the log lines, which tell you what the service did and how long it took, and the job record, which tells you what the service stored. Neither holds the document. The logs never hold the final field list; the record does. And both expire. Know which question each source can answer, and which questions neither can."

## The log source

The API pods and the Celery worker pods write Python logging to CloudWatch as JSON records. There is one log group per environment and, according to the deployment values at the time of writing, two streams: one for the API release and one for the worker release. This series names no group or stream; the project's environment profile holds them.

Each JSON record has `timestamp` (second resolution), `level`, `logger`, `message` and `job_id`. A latency record also carries an `event` object, with the same keys flattened to the top level.

The key design fact: `job_id` is bound to a context variable at submit time in the API and at the start of each worker task, and a logging filter injects it into every record. One text filter on a job id therefore returns the API, worker, pipeline and model-call lines of that job, from both streams. A record emitted before the id is bound carries `job_id` of "-", so a missing id is visible as a dash, not as an error.

Two content rules protect the data. The latency event module states that events carry only bounded operational dimensions and never document contents, extracted values, keys, tokens or credential-bearing URLs. The free-text lines (`[Confidence]`, `[V3]`) also log counts, sizes and seconds. This is checked by reading call sites, not by a test that scans all logs; do not assume it is machine-enforced.

## Latency events by family

Every event has these common fields: `latency_event_version` (1), `event_name`, `component`, `stage`, `status` (default "success"; also "error" and "retry"), `job_id` and an optional `duration_s`. Most events are emitted when the work completes, with `duration_s` measured from a start time inside the code. Three are emitted at the start or at scheduling and carry no duration: `api_submit_received`, `background_task_scheduled` (used instead of `celery_dispatch` when no broker is set) and `worker_started` (which carries `queue_wait_s` instead). `llm_retry` also has no `duration_s`; it carries `retry_delay_s`. Page 5 shows how start times are reconstructed.

| Family | Events (as emitted in the code) | What they tell you |
|---|---|---|
| API | `api_submit_received`, `input_document_upload`, `celery_dispatch`, `background_task_scheduled`, `api_submit_completed`, `api_result_lookup`, `api_result_completed` | Submit cost, upload and dispatch, polling and result state |
| Job store | `dynamodb_job_create`, `dynamodb_job_read`, `dynamodb_job_started`, `dynamodb_job_done`, `dynamodb_job_error`, `dynamodb_job_acquire` | State changes of the job record and their cost |
| Worker | `worker_started`, `worker_completed`, `worker_failed` | Queue wait, worker wall time, overhead, Celery retry number |
| Pipeline | `pipeline_completed`, `feature_completed`, `feature_prefetch_completed` | Total, per-feature and validator look-ahead times, failed step count |
| Segmentation | `pdf_segment_completed` (extraction path, `streaming=True`); `pdf_render_completed` (only where the whole PDF is rendered at once) | Page count, segments, split-page fallback. In extraction the pages are rendered lazily inside each lane, so the streaming event fires after that lane's model calls and its duration is about the lane's wall time, not a render cost. It repeats per lane, validator and review pass, as do the `[Segmenter]` lines |
| Model calls | `llm_call_completed`, `llm_retry` | Per-call time, waits, model and family, retries |
| Lanes and confidence | `lane_extraction_completed`, `lane_validator_completed`, `lane_merge_completed`, `lane_confidence_compare_completed`, `bbox_detection_completed`, `review_images_completed` | Lane A and B work, merge counts, HIGH and LOW counts, review images |
| Storage and config | `object_upload`, `object_download`, `dynamodb_config_read`, `dynamodb_feature_config_read`, `redis_connection_check` | Object store, config reads, broker check |

The code's own `EVENT_CATALOG` in the baseline-generating script is incomplete. Six events are emitted but absent from it: `input_document_upload`, `background_task_scheduled`, `dynamodb_job_acquire`, `dynamodb_config_read`, `dynamodb_feature_config_read` and `bbox_detection_completed`. If you build a dashboard from the catalog, you miss them. Appendix D lists every emitted event with its fields.

Besides events, plain log lines carry facts that events do not: the page size after rendering, the segment layout, per-segment times and failures, token usage of reasoning calls, memory snapshots. They are described on page 5.

## The job record

The job record lives in a job table keyed by the job id. It holds `status` (pending, started, done, error), `doc_type`, file size and type, country, channel, features, `created_at`, `started_at`, `completed_at`, a `result` stored as a JSON string, an `error` text only on error, and a recovery counter.

The stored `result` holds the fields, `confidenceResults` (per field: value, HIGH or LOW, match type, fuzzy score, validator value), `pipelineTimings`, review-image references, and a `pipelineErrors` list only if a pipeline step failed. The API result endpoint returns the fields, confidence and `pipelineTimings`; on the develop code read for this series it does not return `pipelineErrors`. A step failure is therefore visible in the stored record and in the logs, not in the API response. Treat any older note that says otherwise as stale until checked.

Result shaping for list-valued fields happens only when the API builds the response. The stored record is in pipeline format. A table built from the stored record can show text where the API returns a list.

## What is not there

| Missing | Consequence | Where to look instead |
|---|---|---|
| The final field list in the logs | The success line is truncated, so values must come from the stored result | `trace_job.py --result` |
| Per-field timing and per-field model attribution | The smallest timed unit is a segment or a model call | Segment lines and `llm_call_completed` |
| A segment failure as a job error | A failed segment is caught, logged, and returns an empty field set; the job can end `done` with null fields | `[V3] ... FAILED` line, `llm_call_completed` with `status=error`, stored result |
| Provider-side facts (proxy queueing, the real route, HTTP status detail) | Only the exception class name and durations are logged | The execution contract, page 7 |
| Document values | By design | The stored result, outside git |
| Platform metrics (broker, cluster, autoscaling) | Not application events | The platform team's telemetry |
| A log shipping failure | A pod can start with no log shipping; the code logs "continuing without it" | Check that any events exist at all |

## Retention and access

No numeric retention period for DEV or UAT logs or job records is documented. The environment profile says only that DEV logs and job records expire and that the trace must be captured the day the ticket arrives. The agent says the same for UAT. The trace tool's `--days` option (default 30) is a search window, not a retention period. The task result in the Celery result backend lasts 6 hours, but the job table is the durable copy. For production, the repository documents no retention statement.

Access: DEV and UAT use single sign-on profiles; the user logs in, the assistant never bypasses certificate checks. Production access is a read-only role by procedure: logs, object reads and table reads only, never a write. This series does not claim that the role is read-only at the cloud level; the profile text states the rule, not the policy.

## Question to where to look

| Question | Where to look |
|---|---|
| Did the job run, and where? | Trace in each environment, by job id |
| How long was it queued? | `worker_started.queue_wait_s` |
| Which model and effort answered? | `llm_call_completed.model`, `model_family`, `reasoning_effort` |
| Was anything retried? | `llm_retry` events, `retry_count` on model-call events |
| Did a segment fail silently? | `[V3] ... FAILED` line; empty fields in the stored result |
| Which crop and page size? | `[Segmenter]` line |
| Did Lane B contribute? | `lane_merge_completed.overlay_non_null_count` |
| What did the service return? | Stored result |
| What config was live? | Config snapshot, read-only |
| Is this the document the reporter means? | Original file and its hash |

A cautionary case, Case AV: a timer added to the job store for a latency event referenced a settings object that the module had not imported. Every submit raised a name error and returned HTTP 500 before any job was queued. Observability code is production code and needs its own regression test.

## Key takeaways

1. One job id returns the whole job across API and worker, because the id is injected into every log record.
2. Events are emitted at completion (except `api_submit_received`, `background_task_scheduled` and `worker_started`, which fire at the start or at scheduling, and `llm_retry`, which has no duration); the code's event catalog is incomplete (six emitted events are missing from it).
3. The logs never hold the final result; the stored result does, and its values stay out of notes and tickets.
4. A failed segment can leave a job `done` with null fields; only the log line and the model-call event show it.
5. No retention period is documented; the production role is read-only by procedure.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[4. The Triage Procedure from Job ID to Track]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Appendix D: Event and Field Catalogue]]

Navigation: Previous: [[2. Core Idea: Evidence Before Theory]] | [[Home]] | Next: [[4. The Triage Procedure from Job ID to Track]]
