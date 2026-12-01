# 9. Live Demo: The Trace Triage Demo Repo

Navigation: Previous: [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and some invented logs. I will take one job id, rebuild its timeline from the events, ask the tool what the evidence supports, and watch it refuse to name a cause when it has only half the evidence. Then I will compare two latency runs and watch it refuse to print a difference when the setups differ. Nothing here is real data and every number is invented. The lesson is in the shape of each answer and in the exit code, not in the numbers."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every job id, value, timing and container name is invented; the event and field names mirror the service.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, and `python3 -B tools/capture_expected.py --check` printed PASS, so the shipped `EXPECTED_OUTPUT.md` equals what the commands print. The 110 tests passed (`Ran 110 tests ... OK`). Where this page trims an output, it says so with a "[... trimmed: N line(s) ...]" line; no number is changed. Nothing in the demo is a real log line, a real job id, a real stream or table name or a real document value. The case letters in this page are the ones of page 8; the stories behind them are not reproduced here. Layout and the mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from code that we read: the event names and their fields, the six trace markers, the text of the `[NOT FOUND]` line, the nearest-rank formula, the comparability rule, the documented limit defaults (5 requests in flight, 60 per minute, 3 attempts), the model-family prefix rule and the reasoning budgets, the list of `root_cause` values and tracks.
- **Series guidance**: the order of the triage of page 4 and the evidence each bucket needs on page 6.
- **Demo choice**: the log generator, every id, value and timing, the 14 detection rules and every threshold marked `[demo]` in `tools/detect.py` (for example a waiting share of 25 percent). They are labelled "SIMULATION" or "demo" in the tool output or in the code.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no cloud login, no packages). A seeded generator writes CloudWatch-style log events around the real JSON record shape for 12 injected situations. The tools then read those logs the way a triage does: filter by job id, rebuild the timeline, ask what the evidence supports, compare latency runs, write a masked report.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/gen_logs.py` | Seeded generator: one job simulated end to end (API submit, queue, worker, segmentation, four lanes, retries, validator look-ahead, confidence, review images, job-store write, client polls); 12 scenarios; 9 simulated latency runs | this page |
| `tools/logio.py` | Parse, sort by the millisecond timestamp, filter by job id as a text match (as the real tool does), count the dash records | [[3. What We Can See: Telemetry and Job Records]] |
| `tools/trace.py` | Timeline from completion events, stage, lane and model-call tables, failed segments, final status, stored-result counts, `--markers` (the six patterns of the real tool) | [[5. Reading a Trace: Timelines, Latency and Red Flags]] |
| `tools/detect.py` | 14 rules turn evidence into hypotheses with candidate `root_cause` values, "still needed" and "next checks"; never a verdict | [[6. Root-Cause Buckets and the Evidence Each Needs]] |
| `tools/latency.py` | Nearest-rank p95, stage tables, execution-contract tag, comparability verdict, two gates, the n < 20 warning | [[7. Latency and the Execution Contract]] |
| `tools/report.py` | Masked triage report: aliases for ids, counts only, a checklist of what was not done | [[4. The Triage Procedure from Job ID to Track]] |
| `tools/run_demo.py` | The single entry point: `scenarios`, `gen`, `trace`, `detect`, `report`, `latency`, `matrix`, `triage` | this page |
| `tools/check_parity.py` | Optional: compares the demo's tables with a real checkout by parsing its source, read-only | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| `tools/schema.py`, `tools/common.py`, `tools/sources.py`, `tools/capture_expected.py` | The event table, shared helpers, source choice, regeneration of `EXPECTED_OUTPUT.md` | [[Appendix D: Event and Field Catalogue]] |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
trace_triage_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 29 commands (1051 lines), with exit codes
  .gitignore                work/ and __pycache__/
  tools/
    run_demo.py             entry: scenarios | gen | trace | detect | report | latency | matrix | triage
    common.py  schema.py  logio.py  sources.py
    gen_logs.py             the seeded generator (12 scenarios, 9 simulated latency runs)
    trace.py  detect.py  latency.py  report.py
    check_parity.py         optional: demo tables against the REAL code, read-only
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        110 unittest tests
  work/                     created by `gen` when you do not pass --out (git-ignored)
```

```mermaid
flowchart LR
  G[gen_logs: 12 scenarios, seed 11] --> L[(events and job records)]
  L --> T[trace: timeline and tables]
  T --> D{detect: 14 rules}
  D -->|SUPPORTED| H[hypothesis + evidence + still needed]
  D -->|PARTIAL or none| N[not enough evidence: exit 3]
  T --> R[report: masked]
  H --> R
  L --> LT[latency: p95, contract, verdict]
```

The idea behind the design: the generator knows which situation it injected, the tools do not. A scenario is only "solved" when the tool reaches the right candidate from the logs alone, and a clean trace stays "not cleared".

## Setup (1 minute)

Open a wide terminal (200 columns or more; many lines in this page are long and wrap otherwise). From the `trace_triage_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Do not edit the demo folder. Every tool takes `--scenario NAME` (generated in memory with seed 11) or `--logs FOLDER` (a folder written by `gen`), so the same command works on both.

```
$ python3 -B tools/capture_expected.py --check
PASS
[exit 0]
```

Start the talk with the list of situations. The generator, not the tools, knows which one you are looking at.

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
[exit 0]
```

## Moment 1: a healthy trace is rebuilt, and it is still not cleared (1 minute)

Events are written at completion with `duration_s`; there are no start events. The table subtracts the duration from the event time to rebuild each start. Look for four things: the dash records that carry no job id and are excluded; the validator look-ahead that ended before extraction and so cost no wall time; the lane table; and the stored result, which is a separate read because the final worker line is truncated in the log (page 3).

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
[... trimmed: 20 line(s) ...]
FINAL STATUS (from events)
pipeline_completed: status=success failed_step_count=0   worker_failed events: 0   dynamodb_job_error events: 0   dynamodb_job_done events: 1
client polls (api_result_completed result_status): pending x3, completed
The final worker success line is truncated in the log, so the stored result is NOT in the trace.

STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)
status=done  fields=48  non_null=48  null=0  confidence HIGH=44 LOW=4  validator_value null=0  pipelineErrors=0
[exit 0]
```

Note on the model-calls table above: the demo labels the validator roles `validator` and `secondary_validator`; the service writes `primary_validator` and `secondary_validator`.

The detection step for the same job: no rule fires. The tool says so and refuses to turn it into an answer.

```
$ python3 -B tools/run_demo.py detect --scenario healthy
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

rules with no evidence for this job: 13 of 13

CONCLUSION: NO RED FLAGS in the logs. This does not clear the report: a wrong value with a clean trace needs the original, the config snapshot and a reproduction
[exit 0]
```

Point at the last line. A wrong value with a clean trace needs the original document, the config snapshot and a reproduction (pages 2 and 4). The demo cannot see those, so it says "NOT DONE" in the report and never "no problem".

## Moment 2: the truncated validator, where every segment failed and the lane says success (1 minute 30 seconds)

Pattern of Case Y on page 8, rebuilt with invented values. The trace, trimmed to the lines that matter:

```
$ python3 -B tools/run_demo.py trace --scenario truncated_validator --result
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   source: truncated_validator
records for this job: 144 (sim-api-release 21, sim-worker-release 123); records with job_id '-': 2 (written before the id is bound; not attributable, excluded)
doc_type: sim_form_a   first record: 2000-01-01T00:01:30Z   span: 23.0 s
[... trimmed: 20 line(s) ...]
validator look-ahead ended 3.0 s after extraction: it cost wall time
[... trimmed: 2 line(s) ...]
LANES (the lane event carries retry_count, cumulative per lane)
lane                    dur  fields  segments  retry_count  status   failed segments (V3 lines)
--------------------  -----  ------  --------  -----------  -------  -----------------------------
extraction:primary    13.25      48         6            0  success  -
extraction:secondary  10.85       3         1            0  success  -
validator:primary     16.27       0         -            0  success  r0c0,r0c1,r1c0,r1c1,r2c0,r2c1
validator:secondary    8.36       3         -            0  success  -
lane merge: Lane B delivered 3 non-null of 3 fields in its scope
[... trimmed: 12 line(s) ...]
SEGMENTS (the [V3] lines; a failed segment is caught, logged, and returns no fields)
role                  segments ok  failed  failed ids                     failure category (text withheld)
--------------------  -----------  ------  -----------------------------  --------------------------------
extraction                      6       0  -                              -
extraction_secondary            1       0  -                              -
validator                       0       6  r0c0,r0c1,r1c0,r1c1,r2c0,r2c1  truncated_output:6
validator_secondary             1       0  -                              -
reasoning usage lines: effort=low budget=8000 reasoning=1353 output=2082 finish=stop; effort=low budget=8000 reasoning=8000 output=0 finish=length
[... trimmed: 8 line(s) ...]
confidence: HIGH=3 LOW=45 total=48
[... trimmed: 7 line(s) ...]
STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)
status=done  fields=48  non_null=48  null=0  confidence HIGH=3 LOW=45  validator_value null=45  pipelineErrors=0
[exit 0]
```

Read it in this order. The `validator:primary` lane has `fields 0` and `status success`; the six segment ids sit in the last column; the segment table names the category `truncated_output:6` and withholds the exception text; the reasoning usage line shows `reasoning=8000 output=0 finish=length`; confidence is HIGH=3, LOW=45; the stored result has `validator_value null=45`; and the job is `done` with `pipelineErrors=0`. Nothing in the job status reports any of it.

Now the hypotheses:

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
[exit 0]
```

Three candidates, not one: `config`, `code`, `model`. Each still needs its proof (reproduce on the deployed config, a failing unit test, a controlled A/B), and the tool lists "not the comparator" because a null validator value is the symptom of this failure, not its cause. The conclusion line says what to write in the case: the candidates as a hypothesis and "bucket not yet written".

## Moment 3: the silent segment failure and what the real tool counts (45 seconds)

One segment of the primary lane fails with a non-retryable error. The job ends `done` and eight fields are null. First, what the production trace tool would print for this job: six patterns and nothing else.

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
[exit 0]
```

The generic `error` marker counts one match, the ERROR-level `[V3] ... FAILED` line, and prints only the word `ERROR`. It does not say which segment, what category, or that the job nevertheless ended `done`. Retries, waits and truncation are not counted by any of the six patterns. Now the same job through the detection rules:

```
$ python3 -B tools/run_demo.py detect --scenario silent_segment_failure
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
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
[... trimmed: 7 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
[exit 0]
```

The lane `field_count=48` line is marked "a hint only": with contract-model normalisation the lane count stays full when a segment fails; without it the count drops. This is the "done with null fields" trap of page 5.

## Moment 4: a retry storm, and the case where the answer is "not enough evidence" (1 minute)

Ten jobs in one window, six with retries. Two hypotheses are supported and they are not exclusive.

```
$ python3 -B tools/run_demo.py detect --scenario retry_storm
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0005   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R04  SUPPORTED  a segment failed, was swallowed, and the job ended done with empty fields
    candidates (root_cause): infra   track: none
[... trimmed: 15 line(s) ...]
[2] R05  SUPPORTED  retries across several jobs at once: a rate-limit or provider window, not the document
    candidates (root_cause): infra   track: none
    evidence:
      - 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      - retries fall between 153 s and 543 s from the first record of the file
      - 2 segment(s) used all 3 attempts and failed
      - this job: 9 retry events, retry_count max 4 (cumulative per lane)
[... trimmed: 8 line(s) ...]
rules with no evidence for this job: 11 of 13

CONCLUSION: 2 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
[exit 0]
```

Note `retry_count max 4 (cumulative per lane)`: the counter on the call event is cumulative for that lane's service object, not "this call retried four times". The window is a fact about ten documents; it says nothing about one document yet. Now ask about a job outside the window:

```
$ python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-0001
[... trimmed: 2 line(s) ...]
job: sim-job-0001   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R05  PARTIAL  retries across several jobs at once: a rate-limit or provider window, not the document
    candidates (root_cause): infra   track: none
    evidence:
      - 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      - retries fall between 153 s and 543 s from the first record of the file
      - 2 segment(s) used all 3 attempts and failed
      - this job: no retries
      - the window exists in this file, but this job has no retry: the window does not explain this job
[... trimmed: 8 line(s) ...]
rules with no evidence for this job: 12 of 13

CONCLUSION: NOT ENOUGH EVIDENCE: only PARTIAL hypotheses; no bucket
[exit 3]
```

Exit code 3 and the words NOT ENOUGH EVIDENCE. This is the moment to say: the same file, two different jobs, two different answers. A fleet pattern explains a job only if the job shows it.

## Moment 5: queueing is not model speed, twice (45 seconds)

Two latency complaints that look the same from outside. First the job that waited for a worker:

```
$ python3 -B tools/run_demo.py detect --scenario queue_backlog
[... trimmed: 2 line(s) ...]
job: sim-job-0008   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R06  SUPPORTED  the job waited for a worker: capacity, not the model
    candidates (root_cause): infra   track: none
    evidence:
      - queue_wait_s=41.6 against pipeline_s=18.9 for this job
      - fleet in this file: 10 jobs, median queue wait 29.6 s, max 54.7 s
      - 7 of 10 jobs waited longer than they ran
      - queue wait rises from job to job in 9 of 9 steps (by creation order)
[... trimmed: 3 line(s) ...]
    next checks:
      - ask the platform owner for worker count and queue depth in the window
      - confirm the pipeline time itself is normal (compare with other jobs)
      - do not tune prompts or models for a queueing symptom

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

`queue_wait_s=41.6` against `pipeline_s=18.9`: the job waited longer than it ran, and the pipeline time is normal. Capacity (worker count, broker depth) is platform telemetry, not an application event, so the tool asks the platform owner. The stage table over the ten jobs of the file confirms it, and carries the warning that p95 of ten documents is the maximum:

```
$ python3 -B tools/run_demo.py latency stages --scenario queue_backlog
[... trimmed: 2 line(s) ...]
execution contract: UNAVAILABLE (production logs carry no execution contract per job)
stage                                              n   mean  median    p90    p95    p99    max
-----------------------------------------------  ---  -----  ------  -----  -----  -----  -----
queue wait (worker_started.queue_wait_s)          10  28.14   27.69  48.69  54.74  54.74  54.74
API submit call                                   10   0.25    0.25   0.25   0.25   0.25   0.25
pipeline (pipeline_completed.duration_s)          10  17.89   18.08  18.86  19.29  19.29  19.29
[... trimmed: 9 line(s) ...]
WARNING n=10 < 20: ceil(0.95 * 10) - 1 = 9 is the last index, so p95 equals the maximum; directional only
[... trimmed: 1 line(s) ...]
[exit 0]
```

Then the job that is slow inside the process:

```
$ python3 -B tools/run_demo.py detect --scenario high_semaphore_wait
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R07  SUPPORTED  model calls queued on the per-process limits: the latency is queueing, not model speed
    candidates (root_cause): infra, config   track: none
    evidence:
      - waiting (semaphore + rate limiter) is 56% of the summed duration of 14 calls [demo threshold 25%]
      - semaphore wait total 105.7 s, largest 21.1 s; rate-limiter wait total 1.4 s
      - the code's documented defaults: 5 in-flight requests and 60 per minute per process, 4 segments at once per lane; deployed values can differ
[... trimmed: 2 line(s) ...]
    next checks:
      - read the deployed limits (environment variables of the worker release) before comparing latency
      - compare with a quiet period of the same form; provider time is about duration_s minus both waits (derived, not logged)
      - never compare this run with a run at another concurrency (page 7)

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

Waiting on the per-process semaphore and the rate limiter is 56 percent of the summed call time. The deployed limits can differ from the documented defaults, so the first next check is to read them. The threshold of 25 percent is a demo choice.

## Moment 6: build skew and a cached model config (45 seconds)

Build skew: eight jobs in one file fall into two shapes of events with one change point. The logs show the shape of the output, not the image that ran.

```
$ python3 -B tools/run_demo.py detect --scenario build_skew
[... trimmed: 2 line(s) ...]
job: sim-job-0003   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R08  SUPPORTED  jobs in one file were run by different builds (build skew or a deployment in the window)
    candidates (root_cause): infra   track: none
    evidence:
      - 8 jobs in this file fall into 2 shapes of events
      - shape 1: 4 jobs (no lane_* events; pipeline_completed has 16 fields)
      - shape 2: 4 jobs (with lane_* events; pipeline_completed has 22 fields)
      - pipeline_completed fields only in the newer shape: dual_lane_extraction_wall_s, secondary_confidence_compare_s, secondary_extraction_elapsed_s, secondary_retry_count, secondary_validator_elapsed_s, secondary_validator_retry_count
      - the shape changes 1 time(s) over the jobs in creation order: one change point
      - this job is in shape 1
[... trimmed: 3 line(s) ...]
    next checks:
      - list the image tags of the API and the worker release and the time each was deployed (no live pod access in the sandbox)
      - compare the change point with the deployment times; the stored result keys decide what the API can return
      - redeploying both releases from one image needs access and approval: ask, do not do

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The tool asks for image tags and deployment times and says "ask, do not do" for the redeploy. This is the shape of Case AS. Next the PH shape, where no job id exists in the lines (Case Q):

```
$ python3 -B tools/run_demo.py detect --scenario cold_start_model_cache
[... trimmed: 2 line(s) ...]
PH-shaped logs (no job id), environment dev, 41 events, expected model 'sim-model-new'
[... trimmed: 2 line(s) ...]
[1] R09  SUPPORTED  the expected model did not serve every request: config is read once per warm container
    candidates (root_cause): infra   track: none
    evidence:
      - verdict MIXED: primary_model events {'sim-model-new': 13, 'sim-model-old': 22} (expected 'sim-model-new')
      - 6 config-load lines for 6 containers that served events
      - 3 container(s) loaded a config without the expected model and still served 22 event(s): a1b2c3d4, b2c3d4e5, c3d4e5f6
      - 3 container(s) loaded a config that names the expected model
[... trimmed: 3 line(s) ...]
    next checks:
      - force cold starts or wait for them, then run the model check again until the verdict is MODEL_CONFIRMED
      - do not count an arm whose events never name the intended model: the outputs differ by noise only
      - record the container ids (8-character stream suffix) and first/last event times

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The verdict `MIXED` is a port of the real model check: some containers loaded the old config and kept serving it. A deployed config version proves nothing about the model a container used.

## Moment 7: three lookup problems, none of them a cause (45 seconds)

Expired logs. The trace prints the real tool's `[NOT FOUND]` text and exits 2; the detection step searches every environment file and lists what could explain it:

```
$ python3 -B tools/run_demo.py trace --scenario expired_logs --result
[NOT FOUND] no events for sim-job-0003 in dev (try another environment: dev, uat or prod; DEV logs expire)
job record not found (records expire in DEV)
[exit 2]
```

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
[exit 3]
```

No retention period is documented for DEV or UAT logs or job records, so the list says "no documented period" and the next step is a rerun with a new job id (Case AX). A wrong environment is a different lookup problem:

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
[exit 3]
```

And a wrong job id can only be suspected from metadata (Case H):

```
$ python3 -B tools/run_demo.py detect --scenario wrong_job_id
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R02  SUPPORTED  the job id may belong to another document than the one reported
    candidates (root_cause): data_gt   track: none
    evidence:
      - logged doc_type is 'sim_form_b', the report describes 'sim_form_a'
      - the log cannot show the document itself, so this is a mismatch of metadata only
[... trimmed: 2 line(s) ...]
    next checks:
      - fetch the original from the original-document store by job id; hash it; check that it shows the reported field
      - ask the reporter for the file and for the id copied from the response of the call (not retyped)

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The log says the job was `sim_form_b`; the reporter described `sim_form_a`. The tool names `data_gt` as a candidate and states that only the stored original and its hash can confirm it.

## Moment 8: the harness wrap and the masked report (45 seconds)

A harness job and a production job on the same document. The `[Segmenter]` page size differs by 4/3, so the two runs did not see the same pixels (Case AU):

```
$ python3 -B tools/run_demo.py detect --scenario harness_pdf_wrap
[... trimmed: 2 line(s) ...]
job: sim-job-0031   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R10  SUPPORTED  the two runs did not see the same pixels: an input-path difference, not (yet) a model difference
    candidates (root_cause): unknown   track: none
    evidence:
      - [Segmenter] page size: this job 1654x2339, the other job 2206x3119 (width ratio 1.334)
      - the ratio matches 96/72 = 1.333: consistent with a 72 dpi wrap of an image that production opens at 96 dpi
      - stored results: null fields 0 here, 1 in the other job (counts only)
[... trimmed: 2 line(s) ...]
    next checks:
      - rerun the harness with the original bytes at the production page size (page size in the [Segmenter] line is the check)
      - compare small-mark reads only after the page sizes match

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The candidate is `unknown`, not `model`: until a production-faithful rerun exists, "model" is not supported. The ratio 1.334 matches 96/72 = 1.333. Finally the report that is safe to paste into a ticket:

```
$ python3 -B tools/run_demo.py report --scenario retry_storm
[... trimmed: 2 line(s) ...]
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
[... trimmed: 20 line(s) ...]
4. CONCLUSION: 2 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
   case record: root_cause stays 'unknown' until the proof listed under 'still needed' exists

5. WHAT TO ASK THE REPORTER
  - the id copied from the response of the call, not retyped
  - the environment and the time of the call
  - the original file, not a screenshot, if they hold it
  - whether the same file fails again, and how often
[exit 0]
```

The report gives the job an alias (`job-A`), prints counts, step names and failure categories, and lists the two artifacts it could not touch. The "what to ask the reporter" block is the core of the reporter intake form (Appendix A). The trimmed lines are the hypotheses block of Moment 4 in report form.

## Moment 9: the p95 trap and the latency verdicts (1 minute 45 seconds)

With five documents the nearest-rank p95 is the maximum, so one swapped value halves it with no change in code:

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
[exit 0]
```

The values are ILLUSTRATIVE seconds. Now two runs of the same documents, different concurrency. The verdict comes first and no delta is printed:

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
[exit 3]
```

Exit code 3. If the execution contract was not recorded the answer is different: a missing value is never read as equal.

```
$ python3 -B tools/run_demo.py latency compare --base base5 --cand base5_nocontract
[... trimmed: 2 line(s) ...]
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
[... trimmed: 7 line(s) ...]
VERDICT: UNAVAILABLE (execution_contract_hash unavailable). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.
[... trimmed: 2 line(s) ...]
[exit 3]
```

Same setup, 30 documents: a delta may be printed, with the contract beside it, and two gates are evaluated.

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_same
[... trimmed: 2 line(s) ...]
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_same (30 documents, a little slower); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
[... trimmed: 12 line(s) ...]
per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run           n   mean  median    p95    max  docs with retry
-----------  --  -----  ------  -----  -----  ---------------
base30       30  17.94   17.70  19.69  21.67             0/30
cand30_same  30  18.91   18.91  20.62  21.52             0/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 20.62 s (+5%); mean: 17.94 -> 18.91 s
gate p95 at most +25% against the baseline: PASS
gate retry rate (documents with a retry) at most 5%: PASS (0%)
[exit 0]
```

And when the setups are identical but the candidate is much slower, the gate fails and the exit code is 1:

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_slow
[... trimmed: 2 line(s) ...]
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_slow (30 documents, much slower model); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
[... trimmed: 12 line(s) ...]
per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run           n   mean  median    p95    max  docs with retry
-----------  --  -----  ------  -----  -----  ---------------
base30       30  17.94   17.70  19.69  21.67             0/30
cand30_slow  30  30.20   30.44  32.22  32.57             0/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 32.22 s (+64%); mean: 17.94 -> 30.20 s
gate p95 at most +25% against the baseline: FAIL
gate retry rate (documents with a retry) at most 5%: PASS (0%)
[exit 1]
```

Read the word `VERDICT: PASS` correctly: it is the comparability verdict (the setups are identical), not the gate. The gate lines come after it, and one of them says FAIL. The exit code (1) is the gate.

## Moment 10: is the demo's schema the real one? (optional, 15 seconds)

The demo can compare its own tables with a real checkout by parsing the service source with the standard `ast` module. It imports nothing and runs nothing.

```
$ python3 -B tools/check_parity.py
PARITY with the checkout
SIMULATION: ids, values and timings are invented; event and field names mirror the service
info: events emitted by the service that the demo does not generate (5): dynamodb_config_read, dynamodb_feature_config_read, object_download, object_upload, redis_connection_check
PASS
[exit 0]
```

PASS means the event names, components, stages and dimensions the demo generates exist in the service code, the reasoning prefixes and budgets match, and the six trace markers, the `root_cause` values and the tracks match the workspace code. The `info:` line lists five emitted events that the demo does not generate. With no checkout the tool says so and exits 2 (see Appendix C).

## The three-command version (core path, 3 minutes)

If you have only three minutes, run these three and say one sentence each.

```
python3 -B tools/run_demo.py detect --scenario truncated_validator
python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-0001
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
```

| Command | One sentence | Exit |
|---|---|---|
| `detect ... truncated_validator` | "The job is done, the lane says success, and the tool still finds six failed segments and three candidates, with the proof each one needs." | 0 |
| `detect ... retry_storm --job sim-job-0001` | "A fleet pattern does not explain a job that shows none of it: not enough evidence." | 3 |
| `latency compare ... cand5_conc4` | "A different setup gets a verdict, not a number." | 3 |

## How to run it live in 10 minutes

The times are guidance for the presenter, not a measurement.

| Minutes | What | Command (from the demo folder) |
|---|---|---|
| 0:00 | Setup done before the talk; show the list of situations | `run_demo.py scenarios` |
| 0:30 | Moment 1: healthy, still not cleared | `trace --scenario healthy --result`, `detect --scenario healthy` |
| 1:30 | Moment 2: truncated validator | `trace ... truncated_validator --result`, `detect ...` |
| 3:00 | Moment 3: silent segment failure | `trace ... --markers`, `detect ...` |
| 3:45 | Moment 4: retry storm, not enough evidence | `detect --scenario retry_storm`, `--job sim-job-0001` |
| 4:45 | Moment 5: queue and semaphore | `detect --scenario queue_backlog`, `high_semaphore_wait` |
| 5:30 | Moment 6: build skew, cached model | `detect ... build_skew`, `cold_start_model_cache` |
| 6:15 | Moment 7: three lookup problems | `trace ... expired_logs --result`, `detect ... wrong_environment` |
| 7:00 | Moment 8: harness wrap, masked report | `detect ... harness_pdf_wrap`, `report --scenario retry_storm` |
| 7:45 | Moment 9: p95 trap, verdicts | `latency p95 ...`, `latency compare ...` (three pairs) |
| 9:30 | Wrap-up: what the demo does not model | none |

If you run late, drop Moments 5 to 7 and keep the three-command version.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers or ids differ from this page | Someone edited a tool, or the Python minor version differs (tested on 3.12 only) | Run `python3 -B tools/capture_expected.py --check`; use `EXPECTED_OUTPUT.md` as the reference |
| `capture_expected.py --check` prints FAIL and exits 1 | The shipped `EXPECTED_OUTPUT.md` differs from what the commands print now | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` |
| `error: unknown scenario ...` and exit code 2 | A mistyped scenario or run name; the message lists the valid choices | Read the message; exit code 2 means usage or "not found", never a verdict |
| `detect` exits 3 and looks like a failure | It is the lesson: 3 means inconclusive (no trace, or only PARTIAL evidence) | Run `echo $?` and say what the code means |
| `latency compare` exits 1 although the line says `VERDICT: PASS` | `PASS` is the comparability verdict; a gate line below it says FAIL | Read the two gate lines; exit 1 is the gate |
| `run_demo.py matrix --help` or `scenarios --help` prints the table instead of help | These two subcommands take no options and ignore `--help` | Ignore it; the table is what the command is for |
| `check_parity.py` prints "no service checkout" and exits 2 | The real service folder is not where the demo expects it (the workspace root is found three levels above the demo folder) | Skip it on stage; it is optional; pass `--workspace <root>` if you have the checkout |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show how the tools read a trace, not how our services behave. Page 8 has the cases." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| Real CloudWatch, S3, the job table or any cloud call | The demo reads local files. Access, SSO expiry, search windows and retention are not exercised | [[3. What We Can See: Telemetry and Job Records]] |
| The original document, its hash and the config snapshot | Two of the four first artifacts are always "NOT DONE" in the report; no hypothesis can reach a bucket without them | [[2. Core Idea: Evidence Before Theory]] |
| The provider side (route, proxy queueing, status detail) | The logs show only the error class name; the demo cannot tell a provider window from a local problem | [[6. Root-Cause Buckets and the Evidence Each Needs]] |
| The real PH log layout | The code that emits provider events was not located; the PH shape in the demo is a guess built from the two markers the real check reads | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| Exception text | A real error text can echo input; the demo reduces each failure to a category and never prints a text | [[Appendix G: Common Mistakes]] |
| Real thresholds | Every threshold marked `[demo]` (waiting share, jobs per storm, jobs per build shape) is the demo's choice; the repository documents none of them | [[Appendix E: Triage Decision Rules]] |
| Events not generated | Object-store events, config-read events and the broker check are emitted by the service but not generated; the classification task and the Celery retry of a whole task are not simulated | [[Appendix D: Event and Field Catalogue]] |
| Real production latency | `latency.total` in a run is `pipeline_completed.duration_s` per document, a simplification; the caller's own wait is not logged | [[7. Latency and the Execution Contract]] |
| Approval | A SUPPORTED hypothesis is a reading order for the evidence. A PASS verdict is not a release decision | [[Appendix E: Triage Decision Rules]] |
| Real documents and real forms | Every value is a placeholder: **SIMULATION** | [[8. Case Studies: Incidents and What the Evidence Showed]] |

## Where "SIMULATION" appears

The tools print the label themselves, so a screenshot is never mistaken for a measurement.

| Where | The label |
|---|---|
| Every tool, second line | "SIMULATION: ids, values and timings are invented; event and field names mirror the service" |
| `latency p95` | "values as given (ILLUSTRATIVE seconds)" |
| `latency stages --scenario` | "execution contract: UNAVAILABLE (production logs carry no execution contract per job)" |
| `check_parity.py` | The same notice, then PASS or the differences |
| `EXPECTED_OUTPUT.md` | Intro line: all data is synthetic |
| Job ids | Always `sim-job-NNNN`; report aliases are `job-A` |

## Key takeaways

1. One folder, one entry point, invented data: every claim of pages 3 to 7 is a command you can run, and the exit code is part of the answer (0 supported or clean, 1 a gate failed, 2 usage or not found, 3 inconclusive or not comparable).
2. A trace is rebuilt from completion events; a failed segment, a swallowed error and a lane that says success are visible only when the tables are read, and the job status never shows them.
3. The detection step returns candidates with the proof each still needs; "not enough evidence" and "no red flags, not cleared" are valid answers.
4. A fleet pattern (retries, queueing, build skew) explains a job only if the job itself shows it; lookup problems (expired logs, wrong environment, wrong id) are not causes.
5. A latency delta needs an identical contract and identity; a different or missing contract gets a verdict, not a number, and with five documents p95 is the maximum.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
