# Expected output

Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below and writes this file). All commands run from the `trace_triage_demo/` folder. Seeds are fixed and nothing depends on the date, so the output is the same on any day. All data is synthetic. **SIMULATION: ids, values and timings are invented; event and field names mirror the service.** A non-zero exit code is part of the lesson (1 gate fails, 2 not found, 3 inconclusive or not comparable) and is shown under each block.

## 1. The scenarios

Twelve injected situations; the generator, not the tools, knows which one you are looking at.

```
$ python3 -B tools/run_demo.py scenarios
SCENARIOS
SIMULATION: ids, values and timings are invented; event and field names mirror the service
scenario                title                               what the generator injects                                                             a job id is reported
----------------------  ----------------------------------  -------------------------------------------------------------------------------------  --------------------
healthy                 A healthy job                       nothing; a reporter's complaint with no red flag in the logs                           yes
truncated_validator     Truncated validator output          reasoning validator runs out of output budget on every segment of the primary lane     yes
retry_storm             Retry storm                         rate-limit errors across several jobs in one window; two calls use all three attempts  yes
queue_backlog           Queue backlog                       jobs created faster than a single worker finishes them; pipeline time is normal        yes
build_skew              Build skew                          jobs before a deployment run an older build that lacks the lane events                 yes
silent_segment_failure  Silent segment failure              one segment of the primary lane fails with a non-retryable error; the job ends done    yes
cold_start_model_cache  Cold start and cached model config  containers keep the old model after a config switch (PH shape, no job id)              no
expired_logs            Expired logs                        the reported job id exists in no environment's logs                                    no
wrong_environment       Wrong environment                   the job exists in UAT only; the reporter named DEV                                     yes
wrong_job_id            Wrong job id                        the job exists but belongs to another form than the one described                      yes
high_semaphore_wait     High semaphore wait                 model calls queue on the per-process limits                                            yes
harness_pdf_wrap        Harness PDF wrap                    an evaluation harness renders the page 4/3 larger than production                      yes

simulated latency runs (python3 -B tools/run_demo.py latency runs): base5, cand5_same, cand5_conc4, base5_nocontract, cand5_otherset, base30, cand30_same, cand30_slow, cand30_retries
```

Exit code: 0

## 2. A healthy trace

Events are written at completion; the table subtracts duration_s to rebuild the timeline. The validator look-ahead runs in parallel. Note the dash records that carry no job id.

```
$ python3 -B tools/run_demo.py trace --scenario healthy --result
TRACE of one job, rebuilt from completion events
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   source: healthy
records for this job: 141 (sim-api-release 18, sim-worker-release 123); records with job_id '-': 2 (written before the id is bound; not attributable, excluded)
doc_type: sim_form_a   first record: 2000-01-01T00:01:30Z   span: 18.0 s
Events are written at COMPLETION with duration_s: start = end - duration_s. There are no start events. Times are seconds from the first record.

STAGES (reconstructed, sorted by start)
stage                                    start    end    dur  reading
---------------------------------------  -----  -----  -----  -------------------------------------------
queue wait (worker_started)               0.00   0.73   0.73  job created to worker pick-up
worker wall time (worker_completed)       0.73  17.26  16.53  overhead 0.21 s
validator look-ahead (feature_prefetch)   0.83  12.66  11.84  runs during extraction
pipeline (pipeline_completed)             0.83  17.15  16.32
feature: extraction                       0.84  14.10  13.26
segmentation pass: extraction:secondary   0.85  11.69  10.84  streaming: includes the segment model calls
segmentation pass: extraction:primary     0.85  14.09  13.24  streaming: includes the segment model calls
extraction lane: primary                  0.85  14.10  13.25  longest extraction lane
extraction lane: secondary                0.85  11.70  10.85
validator lane: primary                   0.85  12.66  11.81
validator lane: secondary                 0.85  11.34  10.49
segmentation pass: validator:primary      0.86  12.66  11.80  streaming: includes the segment model calls
segmentation pass: validator:secondary    0.86  11.34  10.48  streaming: includes the segment model calls
feature: confidence_validation           14.11  17.15   3.04
segmentation pass: review pass           16.59  17.14   0.55  streaming: includes the segment model calls
validator look-ahead ended 1.4 s before extraction: it ran in parallel and cost no extra wall time
no pdf_render_completed event: the extraction path renders pages inside the segmentation generator (by reading the code; that event comes from the whole-list path only)

LANES (the lane event carries retry_count, cumulative per lane)
lane                    dur  fields  segments  retry_count  status   failed segments (V3 lines)
--------------------  -----  ------  --------  -----------  -------  --------------------------
extraction:primary    13.25      48         6            0  success  -
extraction:secondary  10.85       3         1            0  success  -
validator:primary     11.81      48         -            0  success  -
validator:secondary   10.49       3         -            0  success  -
lane merge: Lane B delivered 3 non-null of 3 fields in its scope

MODEL CALLS by feature_role (llm_call_completed; duration_s covers the FINAL attempt only)
role                 family     ok  err  retry  delay  dur sum  sem max  rate max  rc max
-------------------  ---------  --  ---  -----  -----  -------  -------  --------  ------
primary              gemini      6    0      0    0.0     38.0     1.58      0.34       0
secondary            gemini      1    0      0    0.0     10.0     0.01      0.00       0
secondary_validator  reasoning   1    0      0    0.0      9.3     2.43      0.00       0
validator            reasoning   6    0      0    0.0     32.4     0.68      0.00       0
waiting share of summed call time (semaphore + rate limiter): 6%
err = failed attempts (status=error events); retry = llm_retry events; delay = sum of retry_delay_s; rc max = highest retry_count seen
note: retry_count on a call event is cumulative for that lane's service object, not 'this call retried n times'

SEGMENTS (the [V3] lines; a failed segment is caught, logged, and returns no fields)
role                  segments ok  failed  failed ids  failure category (text withheld)
--------------------  -----------  ------  ----------  --------------------------------
extraction                      6       0  -           -
extraction_secondary            1       0  -           -
validator                       6       0  -           -
validator_secondary             1       0  -           -
reasoning usage lines: effort=low budget=8000 reasoning=1255 output=1645 finish=stop
segmenter lines (page size is the quick check for the input path):
t     kind    page       segments  detail
----  ------  ---------  --------  ----------------------
1.7   custom  2481x3508         1  custom regions dpi=300
1.7   grid    1654x2339         6  grid=2x3 overlap=10%
1.9   grid    1654x2339         6  grid=2x3 overlap=10%
2.0   custom  2481x3508         1  custom regions dpi=300
16.7  grid    1654x2339         6  grid=2x3 overlap=10%
confidence: HIGH=44 LOW=4 total=48
bbox detection: detected 4 missed 0; review images: success

FINAL STATUS (from events)
pipeline_completed: status=success failed_step_count=0   worker_failed events: 0   dynamodb_job_error events: 0   dynamodb_job_done events: 1
client polls (api_result_completed result_status): pending x3, completed
The final worker success line is truncated in the log, so the stored result is NOT in the trace.

STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)
status=done  fields=48  non_null=48  null=0  confidence HIGH=44 LOW=4  validator_value null=0  pipelineErrors=0
```

Exit code: 0

## 3. Healthy does not mean cleared

No rule fires. The tool says so and refuses to call it an answer: a wrong value with a clean trace needs the original, the config snapshot and a reproduction.

```
$ python3 -B tools/run_demo.py detect --scenario healthy
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

rules with no evidence for this job: 13 of 13

CONCLUSION: NO RED FLAGS in the logs. This does not clear the report: a wrong value with a clean trace needs the original, the config snapshot and a reproduction
```

Exit code: 0

## 4. What the real trace tool counts

Six regular expressions over the events file, nothing else. The generic error marker also matches the ERROR-level [V3] FAILED line, without naming it; retries, waits and truncation are not counted.

```
$ python3 -B tools/run_demo.py trace --scenario silent_segment_failure --markers
{
  "environment": "dev",
  "events": 141,
  "first_event_utc8": "2000-01-01T08:01:30+08:00",
  "markers": {
    "segmenter_page": {
      "count": 5,
      "first": "[Segmenter] page=0  grid=2x3  overlap=10%  \u2192 6 segments  (page:"
    },
    "lane_merge_completed": {
      "count": 2,
      "first": "lane_merge_completed"
    },
    "validation_complete": {
      "count": 1,
      "first": "Validation complete: HIGH=37 LOW=11 total=48"
    },
    "pipeline_completed": {
      "count": 1,
      "first": "Pipeline completed: job=sim-job-0002 elapsed=15.8s"
    },
    "extraction_secondary": {
      "count": 1,
      "first": "[extraction_secondary]/crop_b1: 3 fields in 11.1s"
    },
    "error": {
      "count": 1,
      "first": "ERROR"
    }
  }
}
```

Exit code: 0

## 5. Truncated validator: the trace

Every primary validator segment failed, yet the lane event says success and the job is done. Exception texts are reduced to a category.

```
$ python3 -B tools/run_demo.py trace --scenario truncated_validator --result
TRACE of one job, rebuilt from completion events
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   source: truncated_validator
records for this job: 144 (sim-api-release 21, sim-worker-release 123); records with job_id '-': 2 (written before the id is bound; not attributable, excluded)
doc_type: sim_form_a   first record: 2000-01-01T00:01:30Z   span: 23.0 s
Events are written at COMPLETION with duration_s: start = end - duration_s. There are no start events. Times are seconds from the first record.

STAGES (reconstructed, sorted by start)
stage                                    start    end    dur  reading
---------------------------------------  -----  -----  -----  -------------------------------------------
queue wait (worker_started)               0.00   0.73   0.73  job created to worker pick-up
worker wall time (worker_completed)       0.73  20.02  19.29  overhead 0.20 s
validator look-ahead (feature_prefetch)   0.83  17.12  16.29  runs during extraction
pipeline (pipeline_completed)             0.83  19.92  19.09
feature: extraction                       0.84  14.10  13.26
segmentation pass: extraction:secondary   0.85  11.69  10.84  streaming: includes the segment model calls
segmentation pass: extraction:primary     0.85  14.09  13.24  streaming: includes the segment model calls
extraction lane: primary                  0.85  14.10  13.25  longest extraction lane
extraction lane: secondary                0.85  11.70  10.85
validator lane: primary                   0.85  17.12  16.27
validator lane: secondary                 0.85   9.21   8.36
segmentation pass: validator:secondary    0.86   9.21   8.35  streaming: includes the segment model calls
segmentation pass: validator:primary      0.86  17.12  16.26  streaming: includes the segment model calls
feature: confidence_validation           17.13  19.91   2.78
segmentation pass: review pass           19.35  19.90   0.55  streaming: includes the segment model calls
validator look-ahead ended 3.0 s after extraction: it cost wall time
no pdf_render_completed event: the extraction path renders pages inside the segmentation generator (by reading the code; that event comes from the whole-list path only)

LANES (the lane event carries retry_count, cumulative per lane)
lane                    dur  fields  segments  retry_count  status   failed segments (V3 lines)
--------------------  -----  ------  --------  -----------  -------  -----------------------------
extraction:primary    13.25      48         6            0  success  -
extraction:secondary  10.85       3         1            0  success  -
validator:primary     16.27       0         -            0  success  r0c0,r0c1,r1c0,r1c1,r2c0,r2c1
validator:secondary    8.36       3         -            0  success  -
lane merge: Lane B delivered 3 non-null of 3 fields in its scope

MODEL CALLS by feature_role (llm_call_completed; duration_s covers the FINAL attempt only)
role                 family     ok  err  retry  delay  dur sum  sem max  rate max  rc max
-------------------  ---------  --  ---  -----  -----  -------  -------  --------  ------
primary              gemini      6    0      0    0.0     38.0     1.58      0.34       0
secondary            gemini      1    0      0    0.0     10.0     0.01      0.00       0
secondary_validator  reasoning   1    0      0    0.0      7.2     0.03      0.23       0
validator            reasoning   0    6      0    0.0      0.0     0.00      0.00       0
waiting share of summed call time (semaphore + rate limiter): 4%
err = failed attempts (status=error events); retry = llm_retry events; delay = sum of retry_delay_s; rc max = highest retry_count seen
note: retry_count on a call event is cumulative for that lane's service object, not 'this call retried n times'

SEGMENTS (the [V3] lines; a failed segment is caught, logged, and returns no fields)
role                  segments ok  failed  failed ids                     failure category (text withheld)
--------------------  -----------  ------  -----------------------------  --------------------------------
extraction                      6       0  -                              -
extraction_secondary            1       0  -                              -
validator                       0       6  r0c0,r0c1,r1c0,r1c1,r2c0,r2c1  truncated_output:6
validator_secondary             1       0  -                              -
reasoning usage lines: effort=low budget=8000 reasoning=1353 output=2082 finish=stop; effort=low budget=8000 reasoning=8000 output=0 finish=length
segmenter lines (page size is the quick check for the input path):
t     kind    page       segments  detail
----  ------  ---------  --------  ----------------------
1.7   custom  2481x3508         1  custom regions dpi=300
1.7   grid    1654x2339         6  grid=2x3 overlap=10%
1.9   custom  2481x3508         1  custom regions dpi=300
1.9   grid    1654x2339         6  grid=2x3 overlap=10%
19.4  grid    1654x2339         6  grid=2x3 overlap=10%
confidence: HIGH=3 LOW=45 total=48
bbox detection: detected 12 missed 0; review images: success

FINAL STATUS (from events)
pipeline_completed: status=success failed_step_count=0   worker_failed events: 0   dynamodb_job_error events: 0   dynamodb_job_done events: 1
client polls (api_result_completed result_status): pending x4, completed
The final worker success line is truncated in the log, so the stored result is NOT in the trace.

STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)
status=done  fields=48  non_null=48  null=0  confidence HIGH=3 LOW=45  validator_value null=45  pipelineErrors=0
```

Exit code: 0

## 6. Truncated validator: hypotheses

Candidates, evidence, what is still needed. Not the comparator.

```
$ python3 -B tools/run_demo.py detect --scenario truncated_validator
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R03  SUPPORTED  the reasoning validator ran out of output budget, so its values are empty and confidence is LOW
    candidates (root_cause): config, code, model   track: accuracy or defect
    evidence:
      - 6 of 6 segments of 'validator' failed with a truncated-output error (the [V3] FAILED line)
      - [LLM] reasoning usage line: effort=low total_budget=8000 reasoning=8000 output=0 finish=length: hidden reasoning used the whole completion budget
      - lane_validator_completed (primary) field_count=0; the lane event ended with status=success although its segments failed
      - confidence: HIGH=3 LOW=45 of 48
      - stored result: validator_value is null for 45 of 48 fields; primary fields non-null: 48
      - pipeline_completed status=success failed_step_count=0: the job did not fail
    still needed before a bucket is written:
      - config: reproduces on the deployed config; crop and page size seen in the trace; a controlled A/B improves the field
      - code: the step ran and the result is wrong; a failing unit test on the base branch
      - not the comparator: a null validator value is the symptom, not the cause
    next checks:
      - read the deployed feature config (read-only snapshot): validator model and reasoning effort for this form
      - compare effort and budget with the number of fields in the validator call (low 8000, medium 20000, high 40000 completion tokens)
      - reproduce on the deployed config with the original bytes; an effort or model change is accuracy, a budget constant is code with a failing test

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 7. Silent segment failure

One segment failed and was swallowed; the job ended done with null fields. The lane field_count is only a hint.

```
$ python3 -B tools/run_demo.py detect --scenario silent_segment_failure
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R04  SUPPORTED  a segment failed, was swallowed, and the job ended done with empty fields
    candidates (root_cause): code, infra   track: defect or none
    evidence:
      - 'extraction': segment(s) r1c1 failed (bad_request x1); a failed segment returns no fields
      - llm_call_completed status=error for 'primary': BadRequestError x1
      - pipeline_completed status=success failed_step_count=0; api result statuses end with 'completed': the job does not report the failure
      - stored result: 8 of 48 fields are null (counts only)
      - lane field_count=48: this count depends on the profile (with contract-model normalisation it stays full, without it it drops); use it as a hint only, not as proof either way
    still needed before a bucket is written:
      - code: the step ran and the result is wrong; a failing unit test on the base branch
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
    next checks:
      - look at the failure category per segment; check whether the same segment fails on a repeat of the original
      - check whether other jobs in the same window show the same category (a provider window) or only this job (input or code)
      - read the stored result: which fields are null and are they all inside the failed segment's region

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 8. Retry storm

Retries across six of ten jobs. Two hypotheses are supported and they are not exclusive.

```
$ python3 -B tools/run_demo.py detect --scenario retry_storm
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0005   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R04  SUPPORTED  a segment failed, was swallowed, and the job ended done with empty fields
    candidates (root_cause): infra   track: none
    evidence:
      - 'extraction': segment(s) r2c1 failed (rate_limit x1); a failed segment returns no fields
      - llm_call_completed status=error for 'primary': RateLimitError x5
      - llm_call_completed status=error for 'secondary_validator': APITimeoutError x1, RateLimitError x1
      - llm_call_completed status=error for 'validator': APITimeoutError x1, RateLimitError x2
      - pipeline_completed status=success failed_step_count=0; api result statuses end with 'completed': the job does not report the failure
      - stored result: 8 of 48 fields are null (counts only)
      - lane field_count=40: this count depends on the profile (with contract-model normalisation it stays full, without it it drops); use it as a hint only, not as proof either way
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
    next checks:
      - look at the failure category per segment; check whether the same segment fails on a repeat of the original
      - check whether other jobs in the same window show the same category (a provider window) or only this job (input or code)
      - read the stored result: which fields are null and are they all inside the failed segment's region

[2] R05  SUPPORTED  retries across several jobs at once: a rate-limit or provider window, not the document
    candidates (root_cause): infra   track: none
    evidence:
      - 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      - retries fall between 153 s and 543 s from the first record of the file
      - 2 segment(s) used all 3 attempts and failed
      - this job: 9 retry events, retry_count max 4 (cumulative per lane)
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
      - the provider side is not logged (route, proxy queueing, status detail): the logs show the class name only
    next checks:
      - rerun the reporter's document later and record the window; N of N repeats is the proof
      - count the share of documents with a retry in the window (the workspace gate allows at most 5 percent)
      - wording: not caused by a change in our code or configuration; do not write 'the provider is at fault' unless confirmed

rules with no evidence for this job: 11 of 13

CONCLUSION: 2 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 9. Retry storm: a job outside the window

The window exists in the file, but this job has no retry: only PARTIAL evidence, so the answer is 'not enough evidence'. Exit code 3.

```
$ python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-0001
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0001   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R05  PARTIAL  retries across several jobs at once: a rate-limit or provider window, not the document
    candidates (root_cause): infra   track: none
    evidence:
      - 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      - retries fall between 153 s and 543 s from the first record of the file
      - 2 segment(s) used all 3 attempts and failed
      - this job: no retries
      - the window exists in this file, but this job has no retry: the window does not explain this job
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
      - the provider side is not logged (route, proxy queueing, status detail): the logs show the class name only
    next checks:
      - rerun the reporter's document later and record the window; N of N repeats is the proof
      - count the share of documents with a retry in the window (the workspace gate allows at most 5 percent)
      - wording: not caused by a change in our code or configuration; do not write 'the provider is at fault' unless confirmed

rules with no evidence for this job: 12 of 13

CONCLUSION: NOT ENOUGH EVIDENCE: only PARTIAL hypotheses; no bucket
```

Exit code: 3

## 10. Queue backlog

The job waited longer than it ran. Capacity, not the model.

```
$ python3 -B tools/run_demo.py detect --scenario queue_backlog
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0008   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R06  SUPPORTED  the job waited for a worker: capacity, not the model
    candidates (root_cause): infra   track: none
    evidence:
      - queue_wait_s=41.6 against pipeline_s=18.9 for this job
      - fleet in this file: 10 jobs, median queue wait 29.6 s, max 54.7 s
      - 7 of 10 jobs waited longer than they ran
      - queue wait rises from job to job in 9 of 9 steps (by creation order)
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
      - worker count, autoscaling and broker depth are platform telemetry, not application events
    next checks:
      - ask the platform owner for worker count and queue depth in the window
      - confirm the pipeline time itself is normal (compare with other jobs)
      - do not tune prompts or models for a queueing symptom

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 11. High semaphore wait

Latency that is queueing on the per-process limits.

```
$ python3 -B tools/run_demo.py detect --scenario high_semaphore_wait
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R07  SUPPORTED  model calls queued on the per-process limits: the latency is queueing, not model speed
    candidates (root_cause): infra, config   track: none
    evidence:
      - waiting (semaphore + rate limiter) is 56% of the summed duration of 14 calls [demo threshold 25%]
      - semaphore wait total 105.7 s, largest 21.1 s; rate-limiter wait total 1.4 s
      - the code's documented defaults: 5 in-flight requests and 60 per minute per process, 4 segments at once per lane; deployed values can differ
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
    next checks:
      - read the deployed limits (environment variables of the worker release) before comparing latency
      - compare with a quiet period of the same form; provider time is about duration_s minus both waits (derived, not logged)
      - never compare this run with a run at another concurrency (page 7)

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 12. Build skew

Two shapes of events in one file with one change point. The logs show the shape, not the image.

```
$ python3 -B tools/run_demo.py detect --scenario build_skew
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0003   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R08  SUPPORTED  jobs in one file were run by different builds (build skew or a deployment in the window)
    candidates (root_cause): infra   track: none
    evidence:
      - 8 jobs in this file fall into 2 shapes of events
      - shape 1: 4 jobs (no lane_* events; pipeline_completed has 16 fields)
      - shape 2: 4 jobs (with lane_* events; pipeline_completed has 22 fields)
      - pipeline_completed fields only in the newer shape: dual_lane_extraction_wall_s, secondary_confidence_compare_s, secondary_extraction_elapsed_s, secondary_retry_count, secondary_validator_elapsed_s, secondary_validator_retry_count
      - the shape changes 1 time(s) over the jobs in creation order: one change point
      - this job is in shape 1
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
      - the logs show the shape of the output, not which image ran: image history of the API and worker releases is needed
    next checks:
      - list the image tags of the API and the worker release and the time each was deployed (no live pod access in the sandbox)
      - compare the change point with the deployment times; the stored result keys decide what the API can return
      - redeploying both releases from one image needs access and approval: ask, do not do

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 13. Cold start and cached model config (PH shape)

No job id exists here. A port of the model check: containers that loaded the old config kept serving it.

```
$ python3 -B tools/run_demo.py detect --scenario cold_start_model_cache
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
PH-shaped logs (no job id), environment dev, 41 events, expected model 'sim-model-new'
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R09  SUPPORTED  the expected model did not serve every request: config is read once per warm container
    candidates (root_cause): infra   track: none
    evidence:
      - verdict MIXED: primary_model events {'sim-model-new': 13, 'sim-model-old': 22} (expected 'sim-model-new')
      - 6 config-load lines for 6 containers that served events
      - 3 container(s) loaded a config without the expected model and still served 22 event(s): a1b2c3d4, b2c3d4e5, c3d4e5f6
      - 3 container(s) loaded a config that names the expected model
    still needed before a bucket is written:
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
      - a deployed config version proves nothing about the model a container used
    next checks:
      - force cold starts or wait for them, then run the model check again until the verdict is MODEL_CONFIRMED
      - do not count an arm whose events never name the intended model: the outputs differ by noise only
      - record the container ids (8-character stream suffix) and first/last event times

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 14. Expired logs: the trace

The real tool prints the same text and exits 2.

```
$ python3 -B tools/run_demo.py trace --scenario expired_logs --result
[NOT FOUND] no events for sim-job-0003 in dev (try another environment: dev, uat or prod; DEV logs expire)
job record not found (records expire in DEV)
```

Exit code: 2

## 15. Expired logs: hypotheses

Nothing can be classified. The tool lists what could explain it and what to ask.

```
$ python3 -B tools/run_demo.py detect --scenario expired_logs
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0003   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[NOT FOUND] no events for sim-job-0003 in dev (try another environment: dev, uat or prod; DEV logs expire)
searched dev, prod, uat: no record of this id in any of them
'dev' holds 2 other job id(s), so log shipping worked; the id is old, mistyped or from elsewhere
stored job record: job record not found (records expire in DEV)
possible explanations (none can be shown from here): logs expired (no documented period), job record expired, wrong id, another account or region
next: ask the reporter to copy the id from the response of the call and to name the environment and the time;
      if the document is still available, run it again on UAT and record the NEW job id as the evidence

CONCLUSION: NO TRACE: nothing to classify
```

Exit code: 3

## 16. Wrong environment

Not found in DEV, found in UAT: a lookup problem, not a cause.

```
$ python3 -B tools/run_demo.py detect --scenario wrong_environment
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0022   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[NOT FOUND] no events for sim-job-0022 in dev (try another environment: dev, uat or prod; DEV logs expire)
FOUND in 'uat' (144 records): the report named 'dev'; this is a lookup problem, not a cause
next: rerun the trace with --env uat; record the real environment in the case

CONCLUSION: NO TRACE in 'dev' but found in 'uat': a wrong environment is a lookup problem, not a cause; trace again there
```

Exit code: 3

## 17. Wrong job id

The job exists but is another form than the one described. Only metadata can show it; the original must confirm.

```
$ python3 -B tools/run_demo.py detect --scenario wrong_job_id
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R02  SUPPORTED  the job id may belong to another document than the one reported
    candidates (root_cause): data_gt   track: none
    evidence:
      - logged doc_type is 'sim_form_b', the report describes 'sim_form_a'
      - the log cannot show the document itself, so this is a mismatch of metadata only
    still needed before a bucket is written:
      - data_gt: original differs from the reporter's copy (hash), or does not show the field, or ground truth wrong
    next checks:
      - fetch the original from the original-document store by job id; hash it; check that it shows the reported field
      - ask the reporter for the file and for the id copied from the response of the call (not retyped)

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 18. Harness PDF wrap

The page-size line differs by 4/3 between the harness job and the production-like job. Not a model difference yet.

```
$ python3 -B tools/run_demo.py detect --scenario harness_pdf_wrap
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0031   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R10  SUPPORTED  the two runs did not see the same pixels: an input-path difference, not (yet) a model difference
    candidates (root_cause): unknown   track: none
    evidence:
      - [Segmenter] page size: this job 1654x2339, the other job 2206x3119 (width ratio 1.334)
      - the ratio matches 96/72 = 1.333: consistent with a 72 dpi wrap of an image that production opens at 96 dpi
      - stored results: null fields 0 here, 1 in the other job (counts only)
    still needed before a bucket is written:
      - not a product bucket: until a production-faithful rerun exists the honest label is unknown, and 'model' is not supported
    next checks:
      - rerun the harness with the original bytes at the production page size (page size in the [Segmenter] line is the check)
      - compare small-mark reads only after the page sizes match

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
```

Exit code: 0

## 19. The masked report

Aliases for ids, counts only, a checklist of what was not done, and what to ask the reporter.

```
$ python3 -B tools/run_demo.py report --scenario retry_storm
TRIAGE REPORT (masked)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
Privacy: no field value, no real id, no stream or table name. Counts, step names, failure categories and aliases only.

reported id: job-A   environment named: dev   symptom as reported: it failed again; slow; one region is empty

1. EVIDENCE CHECKLIST (the four first artifacts)
artifact                     state
---------------------------  ----------------------------------------------------------
job id recorded              yes
trace found                  yes
stored result (counts)       48 fields, 40 non-null, 8 null; confidence HIGH 40 / LOW 8
original fetched and hashed  NOT DONE (outside this tool)
deployed config snapshot     NOT DONE (outside this tool)

2. TRACE SUMMARY
  doc_type sim_form_a; queue wait 0.4 s; pipeline 28.8 s; worker 29.0 s
  lanes: extraction:primary 22.7 s, validator:primary 25.8 s, extraction:secondary 14.4 s, validator:secondary 21.5 s
  model calls: 13 ok, 10 failed attempts, 9 retries; waiting share of call time 3%
  segments failed (caught per segment): 1; pipeline status success, failed_step_count 0
  page size lines: 1654x2339, 2481x3508

3. HYPOTHESES (candidates, not verdicts)
  R04 SUPPORTED: a segment failed, was swallowed, and the job ended done with empty fields
      root_cause candidates: infra; track: none
      evidence: 'extraction': segment(s) r2c1 failed (rate_limit x1); a failed segment returns no fields
      evidence: llm_call_completed status=error for 'primary': RateLimitError x5
      evidence: llm_call_completed status=error for 'secondary_validator': APITimeoutError x1, RateLimitError x1
      evidence: llm_call_completed status=error for 'validator': APITimeoutError x1, RateLimitError x2
      ... 3 more evidence line(s)
      next: look at the failure category per segment; check whether the same segment fails on a repeat of the original
      next: check whether other jobs in the same window show the same category (a provider window) or only this job (input or code)
  R05 SUPPORTED: retries across several jobs at once: a rate-limit or provider window, not the document
      root_cause candidates: infra; track: none
      evidence: 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      evidence: retries fall between 153 s and 543 s from the first record of the file
      evidence: 2 segment(s) used all 3 attempts and failed
      evidence: this job: 9 retry events, retry_count max 4 (cumulative per lane)
      next: rerun the reporter's document later and record the window; N of N repeats is the proof
      next: count the share of documents with a retry in the window (the workspace gate allows at most 5 percent)

4. CONCLUSION: 2 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
   case record: root_cause stays 'unknown' until the proof listed under 'still needed' exists

5. WHAT TO ASK THE REPORTER
  - the id copied from the response of the call, not retyped
  - the environment and the time of the call
  - the original file, not a screenshot, if they hold it
  - whether the same file fails again, and how often
```

Exit code: 0

## 20. The funnel at a glance

Detect on every scenario: which rules fired and which candidate root_cause values they name.

```
$ python3 -B tools/run_demo.py matrix
MATRIX: detect on every scenario
SIMULATION: ids, values and timings are invented; event and field names mirror the service
scenario                rules that fired    candidate root_cause values  exit
----------------------  ------------------  ---------------------------  ----
healthy                 none                -                            0
truncated_validator     R03:SUPP            code,config,model            0
retry_storm             R04:SUPP, R05:SUPP  infra                        0
queue_backlog           R06:SUPP            infra                        0
build_skew              R08:SUPP            infra                        0
silent_segment_failure  R04:SUPP            code,infra                   0
cold_start_model_cache  R09:SUPP            infra                        0
expired_logs            no trace            -                            3
wrong_environment       no trace            -                            3
wrong_job_id            R02:SUPP            data_gt                      0
high_semaphore_wait     R07:SUPP            config,infra                 0
harness_pdf_wrap        R10:SUPP            unknown                      0

SUPP = SUPPORTED, PART = PARTIAL. Candidates are not buckets: every bucket still needs its proof (page 6).
```

Exit code: 0

## 21. Stage latency from production-like logs

The execution contract is UNAVAILABLE: production logs do not carry it. n=10 jobs, so p95 is the maximum.

```
$ python3 -B tools/run_demo.py latency stages --scenario queue_backlog
STAGE LATENCY, scenario queue_backlog
SIMULATION: ids, values and timings are invented; event and field names mirror the service
execution contract: UNAVAILABLE (production logs carry no execution contract per job)
stage                                              n   mean  median    p90    p95    p99    max
-----------------------------------------------  ---  -----  ------  -----  -----  -----  -----
queue wait (worker_started.queue_wait_s)          10  28.14   27.69  48.69  54.74  54.74  54.74
API submit call                                   10   0.25    0.25   0.25   0.25   0.25   0.25
pipeline (pipeline_completed.duration_s)          10  17.89   18.08  18.86  19.29  19.29  19.29
worker wall time                                  10  18.09   18.29  19.07  19.50  19.50  19.50
worker overhead                                   10   0.21    0.21   0.21   0.21   0.21   0.21
extraction feature                                10  14.94   14.84  15.87  16.39  16.39  16.39
validator look-ahead                              10  11.72   11.72  12.62  12.64  12.64  12.64
confidence feature                                10   2.92    3.17   3.33   3.40   3.40   3.40
semaphore wait, sum per job                       10   3.04    3.17   3.74   6.10   6.10   6.10
rate-limiter wait, sum per job                    10   0.78    0.69   1.66   1.85   1.85   1.85
retry delay, sum per job                          10   0.00    0.00   0.00   0.00   0.00   0.00
model call duration_s (final attempt), per call  140   6.52    5.94   8.34  11.03  13.74  14.15
WARNING n=10 < 20: ceil(0.95 * 10) - 1 = 9 is the last index, so p95 equals the maximum; directional only
note: model-call duration_s includes both waits and covers the final attempt only; the caller's own wait is not logged.
```

Exit code: 0

## 22. The n=5 trap

p95 of five documents is the maximum; swap one slow document and the p95 halves with no change in code.

```
$ python3 -B tools/run_demo.py latency p95 --values 18.2 19.5 21.0 22.4 41.0 --swap 41.0 22.9
NEAREST-RANK p95 (the repository's formula)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
values as given (ILLUSTRATIVE seconds):
  sorted: 18.2, 19.5, 21, 22.4, 41
  n=5  ceil(0.95 * n)=5  index=4  p95=41  max=41  mean=24.4
  WARNING n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only

same documents, 41 replaced by 22.9 (no change in code):
  sorted: 18.2, 19.5, 21, 22.4, 22.9
  n=5  ceil(0.95 * n)=5  index=4  p95=22.9  max=22.9  mean=20.8
  WARNING n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
p95 moved from 41 to 22.9: a gate on this number is noise

which value is p95, by n:
  n  ceil(0.95 * n)  index  which value
---  --------------  -----  -------------------
  5               5      4  the largest
 10              10      9  the largest
 19              19     18  the largest
 20              19     18  1 below the largest
100              95     94  5 below the largest
```

Exit code: 0

## 23. The simulated runs

Each run carries its contract and identity beside its numbers.

```
$ python3 -B tools/run_demo.py latency runs
SIMULATED RUNS
SIMULATION: ids, values and timings are invented; event and field names mirror the service
run               n   contract                                                                       note
----------------  --  -----------------------------------------------------------------------------  ------------------------------------
base5             5   parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  5 documents, concurrency 1
cand5_same        5   parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  slightly slower model, same contract
cand5_conc4       5   parallel=True, document_concurrency=4, request_timeout_s=300.0, max_retries=3  4 documents at once: more queueing
base5_nocontract  5   not recorded                                                                   contract not recorded
cand5_otherset    5   parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  another set of documents
base30            30  parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  30 documents, concurrency 1
cand30_same       30  parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  30 documents, a little slower
cand30_slow       30  parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  30 documents, much slower model
cand30_retries    30  parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3  30 documents, many retries
```

Exit code: 0

## 24. Comparable runs

Identical contract and identity: a delta is allowed, with gates.

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_same
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_same (30 documents, a little slower); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f

comparability (six identity items, then the scope check):
item                     result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run           n   mean  median    p95    max  docs with retry
-----------  --  -----  ------  -----  -----  ---------------
base30       30  17.94   17.70  19.69  21.67             0/30
cand30_same  30  18.91   18.91  20.62  21.52             0/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 20.62 s (+5%); mean: 17.94 -> 18.91 s
gate p95 at most +25% against the baseline: PASS
gate retry rate (documents with a retry) at most 5%: PASS (0%)
```

Exit code: 0

## 25. Different concurrency: NOT_COMPARABLE

Same documents, four at once. The verdict comes first and no delta is printed.

```
$ python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base5 (5 documents, concurrency 1); n=5; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand5_conc4 (4 documents at once: more queueing); n=5; contract: parallel=True, document_concurrency=4, request_timeout_s=300.0, max_retries=3; contract hash ab60626ca8d7

comparability (six identity items, then the scope check):
item                     result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  FAIL
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run          n   mean  median    p95    max  docs with retry
-----------  -  -----  ------  -----  -----  ---------------
base5        5  17.72   17.55  19.12  19.12              0/5
cand5_conc4  5  23.49   23.42  24.47  24.47              0/5

VERDICT: NOT_COMPARABLE (execution_contract_hash mismatch). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.
The honest next step is to rerun the candidate under the baseline's setup in the same session; read this run as load evidence.
WARNING base5: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
WARNING cand5_conc4: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
```

Exit code: 3

## 26. Contract not recorded: UNAVAILABLE

A missing value is never read as equal.

```
$ python3 -B tools/run_demo.py latency compare --base base5 --cand base5_nocontract
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base5 (5 documents, concurrency 1); n=5; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: base5_nocontract (contract not recorded); n=5; contract: not recorded; contract hash none

comparability (six identity items, then the scope check):
item                     result
-----------------------  -----------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  UNAVAILABLE
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run               n   mean  median    p95    max  docs with retry
----------------  -  -----  ------  -----  -----  ---------------
base5             5  17.72   17.55  19.12  19.12              0/5
base5_nocontract  5  18.67   18.72  19.14  19.14              0/5

VERDICT: UNAVAILABLE (execution_contract_hash unavailable). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.
WARNING base5: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
WARNING base5_nocontract: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
```

Exit code: 3

## 27. Another document set: NOT_COMPARABLE

The identity items count as much as the contract.

```
$ python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_otherset
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base5 (5 documents, concurrency 1); n=5; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand5_otherset (another set of documents); n=5; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f

comparability (six identity items, then the scope check):
item                     result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        FAIL
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run             n   mean  median    p95    max  docs with retry
--------------  -  -----  ------  -----  -----  ---------------
base5           5  17.72   17.55  19.12  19.12              0/5
cand5_otherset  5  18.64   17.98  20.30  20.30              0/5

VERDICT: NOT_COMPARABLE (document_set_hash mismatch). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.
The honest next step is to rerun the candidate under the baseline's setup in the same session; read this run as load evidence.
WARNING base5: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
WARNING cand5_otherset: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
```

Exit code: 3

## 28. Comparable, and a gate fails

Same contract, a much slower model: p95 beyond +25 percent. Exit code 1.

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_slow
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_slow (30 documents, much slower model); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f

comparability (six identity items, then the scope check):
item                     result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run           n   mean  median    p95    max  docs with retry
-----------  --  -----  ------  -----  -----  ---------------
base30       30  17.94   17.70  19.69  21.67             0/30
cand30_slow  30  30.20   30.44  32.22  32.57             0/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 32.22 s (+64%); mean: 17.94 -> 30.20 s
gate p95 at most +25% against the baseline: FAIL
gate retry rate (documents with a retry) at most 5%: PASS (0%)
```

Exit code: 1

## 29. Comparable, and the retry gate fails

Same contract; many documents needed a retry. Exit code 1.

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_retries
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_retries (30 documents, many retries); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f

comparability (six identity items, then the scope check):
item                     result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run              n   mean  median    p95    max  docs with retry
--------------  --  -----  ------  -----  -----  ---------------
base30          30  17.94   17.70  19.69  21.67             0/30
cand30_retries  30  21.21   20.62  27.48  30.54            24/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 27.48 s (+40%); mean: 17.94 -> 21.21 s
gate p95 at most +25% against the baseline: FAIL
gate retry rate (documents with a retry) at most 5%: FAIL (80%)
```

Exit code: 1
