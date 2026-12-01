# 5. Reading a Trace: Timelines, Latency and Red Flags

Navigation: Previous: [[4. The Triage Procedure from Job ID to Track]] | [[Home]] | Next: [[6. Root-Cause Buckets and the Evidence Each Needs]]

---

**Time:** 6 minutes.
**Say this:** "A trace is a list of landings, not departures. Every event is written when the work finishes, with how long it took. To see the timeline you subtract. Once you can subtract, three questions answer themselves: where did the time go, what was waiting, and what failed without telling the job. The trace below is synthetic: real event and field names, invented values."

## Anatomy of a trace (SYNTHETIC)

This trace is SYNTHETIC. The event names and field names are the real ones from the service code; every value is invented. `t` is seconds since the submit call began, taken as the event time. Some events are omitted. The job alias is `job-0001`.

Two things about segmentation in this trace. First, there is no `pdf_render_completed`: on the extraction path pages are rendered one at a time inside each lane's iterator, and that event belongs to the path that renders a whole PDF at once. Second, `pdf_segment_completed` (with `streaming=True`) is emitted only when the iterator is exhausted, that is after the lane's segment model calls finished, so its `duration_s` is about the lane's wall time, not a render time. It repeats for each lane, for the validator and for the review pass, and so do the `[Segmenter]` lines (the review-pass lines here are a simplified reading of the code). This is read from the code, not observed on a live job.

```text
t=0.02   dynamodb_job_create         duration_s=0.02
t=0.22   input_document_upload       duration_s=0.20
t=0.24   celery_dispatch             duration_s=0.02
t=0.25   api_submit_completed        duration_s=0.25 execution_mode=celery
t=4.80   worker_started              queue_wait_s=4.80 retry_number=0 task_type=ocr
t=5.02   [Segmenter] page=0  grid=2x3  overlap=10%  -> 6 segments  (page: 1654x2339, seg avg: 600x1000)   [primary lane]
t=5.04   [Segmenter] page=0  grid=2x3  overlap=10%  -> 6 segments  (page: 1654x2339, seg avg: 600x1000)   [secondary lane]
t=5.06   [Segmenter] page=0  grid=2x3  overlap=10%  -> 6 segments  (page: 1654x2339, seg avg: 600x1000)   [validator]
t=17.10  llm_call_completed           status=error feature_role=primary model_family=gpt4 error_type=RateLimitError duration_s=3.10 retry_count=0
t=17.10  llm_retry                   attempt=1 max_retries=3 retry_delay_s=2.40 error_type=RateLimitError
t=21.00  llm_call_completed           feature_role=primary_validator model_family=reasoning reasoning_effort=low duration_s=11.50 semaphore_wait_s=0.40 retry_count=0
t=21.95  pdf_segment_completed       duration_s=16.95 segment_count=1 dpi=200 streaming=True   [secondary lane]
t=22.00  lane_extraction_completed   lane=secondary duration_s=17.00 field_count=3 segment_count=1 retry_count=0
t=25.95  pdf_segment_completed       duration_s=21.05 segment_count=6 dpi=200 streaming=True   [validator]
t=26.00  lane_validator_completed    lane=primary duration_s=21.10 field_count=48 retry_count=0
t=26.01  feature_prefetch_completed  feature_id=general_genai_confidence_validation duration_s=21.15
t=28.60  llm_call_completed           feature_role=primary duration_s=9.10 rate_limiter_wait_s=0.00 semaphore_wait_s=3.80 retry_count=1
t=28.95  pdf_segment_completed       duration_s=24.05 segment_count=6 dpi=200 streaming=True   [primary lane]
t=29.00  lane_extraction_completed   lane=primary duration_s=24.10 field_count=48 segment_count=6 retry_count=1
t=29.01  lane_merge_completed        lane=secondary override_field_count=3 overlay_non_null_count=3
t=29.02  feature_completed           feature_id=general_genai_extraction duration_s=24.17
t=29.17  lane_confidence_compare_completed lane=secondary field_count=3 high_count=3 low_count=0
t=29.40  [Confidence] Validation complete: HIGH=44 LOW=4 total=48
t=29.45  [Segmenter] page=0  grid=2x1  overlap=10%  -> 2 segments  (page: 1654x2339, seg avg: 900x2339)   [review pass]
t=31.55  pdf_segment_completed       duration_s=2.10 dpi=200 streaming=True   [review pass]
t=31.60  bbox_detection_completed    duration_s=2.20 segment_count=2 detected_count=4 missed_count=4
t=32.30  review_images_completed      duration_s=0.70 image_count=4 low_confidence_field_count=4
t=32.35  feature_completed           feature_id=general_genai_confidence_validation duration_s=3.33
t=32.36  pipeline_completed          duration_s=27.51 primary_elapsed_s=24.17 validator_elapsed_s=21.15 failed_step_count=0
t=32.45  dynamodb_job_done           duration_s=0.09
t=32.46  worker_completed            duration_s=27.66 pipeline_elapsed_s=27.51 worker_overhead_s=0.15
```

## Reconstructing the timeline

Start = event time minus `duration_s`. Most events are emitted after the work, with `duration_s` measured from a start time taken inside the code. Three events fire at the start or at scheduling and carry no duration: `api_submit_received`, `background_task_scheduled` (used instead of `celery_dispatch` when no broker is set) and `worker_started` (which carries `queue_wait_s`). `llm_retry` also has no `duration_s`; it carries `retry_delay_s`. The `[Segmenter]` page size for the review pass depends on the review config (by default 2 columns by 1 row, so 2 segments), so it differs from the extraction lanes.

| Stage | Event | Start | End | Reading |
|---|---|---|---|---|
| Queue | `worker_started.queue_wait_s` | about 0.00 | 4.80 | The job waited before any worker took it |
| Segmentation, primary lane | `pdf_segment_completed` (streaming) | 4.90 | 28.95 | Not a render cost: it spans the lane's model calls and ends just before the lane event. Do not add it to the lane time |
| Segmentation, secondary lane and validator | `pdf_segment_completed` (streaming) | 5.00 and 4.90 | 21.95 and 25.95 | Same reading, one per lane |
| Lane A (primary) | `lane_extraction_completed` primary | 4.90 | 29.00 | The long pole |
| Lane B (secondary) | `lane_extraction_completed` secondary | 5.00 | 22.00 | Shorter than Lane A, so it adds little wall time |
| Validator look-ahead | `feature_prefetch_completed` | 4.86 | 26.01 | Runs during extraction |
| Confidence step | `feature_completed` (confidence) | 29.02 | 32.35 | Compare, boxes and review images |
| Whole pipeline | `pipeline_completed` | 4.85 | 32.36 | 27.51 s |

The critical path here is the extraction feature (24.17 s) plus the confidence feature (3.33 s), which is the pipeline total within rounding. The validator ran in parallel and finished before extraction did, so it cost no extra wall time. If the validator had been the slower one, `pipeline_completed.validator_elapsed_s` would have exceeded `primary_elapsed_s`.

```mermaid
flowchart LR
  Q["Queue wait"] --> A["Lane A extraction (renders and segments its own pages)"]
  Q --> B["Lane B extraction"]
  Q --> V["Validator look-ahead"]
  A --> M["Merge Lane B into Lane A"]
  B --> M
  M --> C["Compare with validator"]
  V --> C
  C --> X["Boxes and review images"]
  X --> D["Job stored as done"]
```

## What each number means

| Number | Meaning | A large value points to |
|---|---|---|
| `queue_wait_s` | Job creation to worker pick-up | A backlog or too few workers, not the model |
| `api_submit_completed.duration_s` | Upload, record creation, dispatch | Storage, table or broker |
| `llm_call_completed.duration_s` | One attempt, including rate-limiter wait, semaphore wait and the provider call | See the two wait fields |
| `rate_limiter_wait_s`, `semaphore_wait_s` | Time spent waiting for the per-process request limits | A saturated process; latency is queueing, not model speed |
| `retry_count` on a model-call event | Cumulative for that lane's service object, not per call | Do not read it as "this call retried n times" |
| `worker_overhead_s` | Worker wall time minus pipeline time | Result serialisation and the table write |
| `overlay_non_null_count` against `override_field_count` | How many scoped fields Lane B delivered | 0 of n: Lane B returned nothing for the scope |
| `missed_count` | Requested boxes (every eligible field in every segment) not detected | A non-zero value alone does not mean a field was lost; compare with `image_count` (here 4 fields x 2 segments - 4 detected = 4, yet `image_count=4`) |

A model call's `duration_s` covers only its final attempt, because the timer starts inside the function that the retry wrapper calls again. In the example, the primary call took 9.10 s on its final attempt; add the failed attempt (3.10 s) and the retry delay (2.40 s) to get the wall time that call cost the lane. Each failed attempt also writes its own `llm_call_completed` with `status=error`, so an error event is not by itself a job failure.

## Red flags

| Red flag | Where it shows | What it points to |
|---|---|---|
| `llm_retry` events, many jobs at once | Events, same time window | Provider or proxy rate limiting, not the document |
| `semaphore_wait_s` large against `duration_s` (3.80 of 9.10 in the example) | Model-call events | Process saturation; latency is queueing |
| `[V3] ... FAILED` line (ERROR level) | Free-text log | A segment failed; its fields are empty |
| `Reasoning model output was TRUNCATED` inside the `[V3] ... FAILED` line | Exception text in that line, not a separate log line | Hidden reasoning used the output budget (budgets: low 8,000, medium 20,000, high 40,000 completion tokens) |
| `reasoning usage` line with `output=0` or `finish=length` | Free-text log | Same, from the usage side |
| `lane_validator_completed.field_count` = 0 or far below the lane's field count | Event | Validator returned nothing usable (only in profiles without contract-model normalisation; otherwise the count stays full with null values) |
| `model_family` not the expected one, or no `reasoning_effort` on a reasoning model | Model-call event | A routing mismatch: the family is chosen by model-name prefix |
| `overlay_non_null_count=0` with `override_field_count` above 0 | Merge event | Lane B returned nothing; the merge kept Lane A |
| `worker_started` with `retry_number` above 0, "recovery" warnings, `api_result_completed.result_status` of `stale` | Events and log | A worker died mid-job |
| Page size in the `[Segmenter]` line different from the expected size | Free-text log | An input-path or DPI difference; a "would render ... retry at dpi/2" warning means the DPI was halved |
| A "FALLBACK: 2-page A4-portrait" line | Free-text log | The split-page stitching path |
| `review_images_completed` with `status=error` | Event | Review images missing; values fine |
| `pipeline_completed` with `status=error`, `failed_step_count` above 0 | Event | A step failed; the stored result carries `pipelineErrors` |

## The "done with null fields" trap

A segment's model call can fail and be caught per segment. The code logs `[V3] ... FAILED`, returns an empty field set for that segment, and the step carries on. Nothing in the extraction or confidence feature files reads the per-segment error, as far as a search at the time of writing shows, so the job can end `done` with null fields and `failed_step_count` of 0. The signals are the FAILED line, a `llm_call_completed` with `status=error`, and, in some profiles, fewer fields in the lane event. That last signal depends on the profile: without `normalise_with_contract_model` the lane's `field_count` drops when a segment fails; with it (the default) the count stays full and the missing values are null, so the count alone says nothing. Null fields concentrated in one crop region are the typical pattern.

Case Y is the validator version. A validator on a whole form returned null for every field. The cause was a reasoning-family model whose hidden reasoning consumed the output budget. In the older code path the truncation was swallowed into an empty result; the fix attempts were revised, and the note itself records that the final fix status is unverified. On current develop the reasoning call raises on truncation and the per-segment catch turns it into a FAILED line, so the symptom, null validator values with a normal primary result, is still reachable. Case AU is the input-path version: a small mark was read as null by an evaluation harness and correctly by production, because the harness wrapped images as a 72-dpi PDF and production passes the raw bytes (96 dpi), a render about 1.33 times larger. The `[Segmenter]` page size showed it in one glance.

## Key takeaways

1. Events are written at completion: start = event time minus `duration_s`; only `api_submit_received`, `background_task_scheduled` and `worker_started` fire at the start or at scheduling, without a duration (`llm_retry` has none either; it carries `retry_delay_s`).
2. Pipeline time is roughly the extraction feature plus the confidence feature; the validator runs in parallel and only costs time if it is the slower one.
3. A model call's duration is its final attempt only; each failed attempt writes its own error event; `retry_count` is cumulative.
4. A job can be `done` with null fields: look for the FAILED line, and for short field counts only in profiles without contract-model normalisation.
5. Waits (`semaphore_wait_s`, `rate_limiter_wait_s`, `queue_wait_s`) say saturation, not model speed; the page size line says whether the input path matches production.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix D: Event and Field Catalogue]]

Navigation: Previous: [[4. The Triage Procedure from Job ID to Track]] | [[Home]] | Next: [[6. Root-Cause Buckets and the Evidence Each Needs]]
