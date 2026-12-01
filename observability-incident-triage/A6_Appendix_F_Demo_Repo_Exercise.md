# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Triage Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the trace triage demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number and every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every job id, value and timing in the demo is invented (SIMULATION); the lesson is the shape of each answer and the exit code, not the numbers. Do not give the answer before the user has tried. If a user's output differs, check the seed (default 11), the Python version and whether a tool was edited, then run `python3 -B tools/capture_expected.py --check`.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `trace_triage_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 75 minutes for all five exercises, 10 to 20 minutes each.

Work in the `trace_triage_demo/` folder. The tools read invented logs generated in memory; they write nothing unless you ask (`gen`, `--events-out`). Do not edit the tools. If you want to change a number, copy the folder to `/tmp` first.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). To see an exit code, run `echo $?` right after a command; it is half of every answer here. All numbers are SIMULATION. Page references: the method is pages 4 to 7, the demo is page 9, the options are in [[Appendix C: Command Reference]].

## Exercise 1: rebuild a timeline from completion events

**Goal.** Practice page 5: events are written at completion with `duration_s`, there are no start events, and a timeline is a reconstruction.

**Steps.**

1. Read the trace of a healthy job, including the stored result:

```
python3 -B tools/run_demo.py trace --scenario healthy --result
```

2. Answer, from the output only:
   - a. Which job id was read, how many records belong to it, and how many records with `job_id` `-` were excluded?
   - b. How long did the job wait for a worker?
   - c. Which extraction lane ended last, at what time (seconds from the first record) and after how long?
   - d. Did the validator look-ahead cost wall time? How do you know?
   - e. What is the difference between "worker wall time" and "pipeline", and what does the table call it?
   - f. Why is there no `pdf_render_completed` row?
   - g. How many fields does the stored result hold, how many are non-null?

3. Write the events file the way the real tool does and count its lines:

```
python3 -B tools/run_demo.py trace --scenario healthy --events-out /tmp/ex1_events.txt
python3 -c "print(len(open('/tmp/ex1_events.txt').read().splitlines()))"
```

   - h. What does the number equal, and why does `wc -l` print one less?

4. Read the same situation with another seed and compare:

```
python3 -B tools/run_demo.py trace --scenario healthy --seed 12
```

   - i. Which lines differ, and what does that say about the numbers on this page?

## Exercise 2: "done" with empty fields, two ways

**Goal.** Practice the trap of page 5: a failed segment is caught per segment, logged, and returns no fields; the job can end `done` and the lane event can say `success`.

**Steps.**

1. See what the real trace tool would print for a job with a failed segment:

```
python3 -B tools/run_demo.py trace --scenario silent_segment_failure --markers
```

   - a. How many matches does the `error` marker have, and what does it show as its first match? Which segment failed and why? Can you tell from this output?

2. Read the full trace and the hypotheses:

```
python3 -B tools/run_demo.py trace --scenario silent_segment_failure --result
python3 -B tools/run_demo.py detect --scenario silent_segment_failure
```

   - b. Which segment failed, in which role, and in which failure category?
   - c. What are the lane's `status` and `fields` for `extraction:primary`, and why does the detect output call `field_count` "a hint only"?
   - d. How many stored fields are null? What is the `pipeline_completed` status and `failed_step_count`?
   - e. Which `root_cause` candidates does the tool offer, and what does each still need?

3. Now the other failure of this kind:

```
python3 -B tools/run_demo.py trace --scenario truncated_validator --result
python3 -B tools/run_demo.py detect --scenario truncated_validator
```

   - f. How many segments failed, which role, and what category? Which line in the output shows that the model spent its whole budget on hidden reasoning?
   - g. How many validator values are null in the stored result, and how many fields are null in the primary result? Which confidence counts follow?
   - h. Why does the tool write "not the comparator" under "still needed"?

## Exercise 3: a window explains a job only if the job shows it

**Goal.** Practice page 6: a fleet pattern (retries, build skew) is evidence about a job only when the job itself carries it.

**Steps.**

1. Run the retry-storm detection for the default job, then for every one of the ten jobs and note the exit code and the rules:

```
python3 -B tools/run_demo.py detect --scenario retry_storm
for n in 01 02 03 04 05 06 07 08 09 10; do python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-00$n > /dev/null; echo "sim-job-00$n exit $?"; done
```

   - a. Which jobs exit `3`, and what does the conclusion say for them?
   - b. For the default job, which two rules are supported, and what is the difference between R04 and R05 as evidence?
   - c. The default job shows `retry_count max 4`. Does that mean one call was retried four times? Which two jobs show a higher maximum?
   - d. The tool lists "the provider side is not logged". What would you ask for, and what wording does the tool suggest instead of "the provider is at fault"?

2. Build skew, in the same way:

```
python3 -B tools/run_demo.py detect --scenario build_skew
python3 -B tools/run_demo.py detect --scenario build_skew --job sim-job-0008
python3 -B tools/run_demo.py trace --scenario build_skew
```

   - e. How many shapes of events are in the file and which jobs are in each? What is different in the trace of a shape-1 job (look at the lanes and the segment rows)?
   - f. What does the logged shape prove about the images that ran, and what is the next check?

3. Capacity against model speed:

```
python3 -B tools/run_demo.py detect --scenario queue_backlog
python3 -B tools/run_demo.py detect --scenario queue_backlog --job sim-job-0001
python3 -B tools/run_demo.py detect --scenario high_semaphore_wait
```

   - g. For the default `queue_backlog` job, what is `queue_wait_s` against `pipeline_s`? What does the first job (`sim-job-0001`) get?
   - h. What does the waiting share of 56 percent in `high_semaphore_wait` mean for a latency comparison with another run?

## Exercise 4: three lookup problems and a safe report

**Goal.** Practice pages 1 and 4: a missing trace, a wrong environment and a wrong job id are lookup problems, not causes; the report that leaves the folder carries no value and no real id.

**Steps.**

1. Expired logs:

```
python3 -B tools/run_demo.py trace --scenario expired_logs --result
python3 -B tools/run_demo.py detect --scenario expired_logs
python3 -B tools/run_demo.py trace --scenario expired_logs --job sim-job-0011
```

   - a. What are the exit codes of the three commands? What does the detect output say about the other jobs in `dev` and about the retention period?
   - b. What is the tool's next step, and why must the new job id become the evidence?

2. A wrong environment:

```
python3 -B tools/run_demo.py trace --scenario wrong_environment
python3 -B tools/run_demo.py detect --scenario wrong_environment
python3 -B tools/run_demo.py detect --scenario wrong_environment --env uat
```

   - c. In which environment is the job, and what are the exit codes? Once found, is there a red flag? What does that say about "found" against "explained"?

3. A wrong job id, and the claim:

```
python3 -B tools/run_demo.py detect --scenario wrong_job_id
python3 -B tools/run_demo.py detect --scenario wrong_job_id --claim-doc-type sim_form_b
```

   - d. Which rule fires for the first command and which candidate does it name? Why does the second command report no red flag, and what does that show about what the tool can know?

4. Print the masked report for the retry storm and one with no trace:

```
python3 -B tools/run_demo.py report --scenario retry_storm
python3 -B tools/run_demo.py report --scenario expired_logs
```

   - e. How is the job named? Which two artifacts are "NOT DONE", and why can the tool never do them? What is the exit code of the report with no trace?

## Exercise 5: latency the honest way

**Goal.** Practice page 7: nearest-rank p95, the n=5 trap, and a verdict before any delta.

**Steps.**

1. By hand: the nearest-rank p95 of the five ILLUSTRATIVE values 18.2, 19.5, 21.0, 22.4, 41.0, and then with 41.0 replaced by 22.9. Write down `ceil(0.95 * n) - 1`. Then check:

```
python3 -B tools/run_demo.py latency p95 --values 18.2 19.5 21.0 22.4 41.0 --swap 41.0 22.9
```

   - a. What are the two p95 values and the index used? What does the warning say?

2. Twenty ILLUSTRATIVE values, one outlier:

```
python3 -B tools/run_demo.py latency p95 --values 17.1 17.4 17.6 17.8 18.0 18.1 18.3 18.5 18.6 18.8 19.0 19.1 19.3 19.5 19.8 20.0 20.4 20.9 21.5 38.0
```

   - b. Which value is p95, what is the maximum, and why is there no warning now?

3. Predict the verdict and exit code, then run each pair:

```
python3 -B tools/run_demo.py latency runs
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_same
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
python3 -B tools/run_demo.py latency compare --base base5 --cand base5_nocontract
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_otherset
python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_slow
python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_retries
```

   - c. For each pair: verdict, the identity item that decided it (if any), the exit code, and whether a delta is printed.
   - d. In the last two pairs the verdict line says `PASS` and the exit code is `1`. Explain.

4. Where does the time go when the contract differs?

```
python3 -B tools/run_demo.py latency stages --run base5
python3 -B tools/run_demo.py latency stages --run cand5_conc4
```

   - e. Compare the mean pipeline time and the summed semaphore wait per job. What does the extra time look like, and which sentence of page 7 does this support?

## Answer key (SIMULATION)

All values were produced by running the commands on 2026-11-27 with Python 3.12.4 and the default seed 11. They are invented.

### Exercise 1 (SIMULATION)

- a. Job `sim-job-0002` in `dev`; 141 records (18 from `sim-api-release`, 123 from `sim-worker-release`); 2 records with `job_id` `-`, written before the id is bound, not attributable and excluded.
- b. 0.73 s ("queue wait (worker_started)", from 0.00 to 0.73).
- c. `extraction lane: primary`, ending at 14.10 s after 13.25 s ("longest extraction lane").
- d. No: "validator look-ahead ended 1.4 s before extraction: it ran in parallel and cost no extra wall time". The look-ahead ends at 12.66 s, extraction at 14.10 s.
- e. Worker wall time is 16.53 s and the pipeline is 16.32 s; the table calls the difference "overhead 0.21 s" (16.53 minus 16.32).
- f. The extraction path renders pages inside the segmentation generator; that event comes from the whole-list path only (the tool says it read this from the code, not observed live). The streaming segmentation pass durations include the segment model calls.
- g. 48 fields, 48 non-null, 0 null; confidence HIGH=44, LOW=4; `pipelineErrors=0`.
- h. 141: one line per record of the job. The file has no trailing newline, so `wc -l` prints 140.
- i. With `--seed 12` the records are 144 (21 and 123) and the span is 23.0 s instead of 141 records and 18.0 s; the structure is identical. Ids, durations and counts depend on the seed; the shape of the answer does not. Quote the shape, not the numbers.

### Exercise 2 (SIMULATION)

- a. The `error` marker counts 1 and shows only `ERROR`. The failed segment, its category and the fact that the job nevertheless ended `done` are not visible; retries, waits and truncation are not counted by any of the six patterns. The other markers count: `segmenter_page` 5, `lane_merge_completed` 2, `validation_complete` 1, `pipeline_completed` 1, `extraction_secondary` 1.
- b. Role `extraction`, segment `r1c1`, category `bad_request` (one failure; the event class `BadRequestError`). The text of the exception is never printed.
- c. `status success`, `fields 48` for `extraction:primary`, with the failed segment `r1c1` in the last column. The detect output says the count depends on the profile: with contract-model normalisation it stays full when a segment fails, without it it drops. Use it as a hint, not as proof either way.
- d. 8 of 48 fields are null (non-null 40); `pipeline_completed status=success failed_step_count=0`; the API result statuses end with `completed`. The job does not report the failure.
- e. `code` and `infra`, track "defect or none". Still needed: for `code`, the step ran and the result is wrong, with a failing unit test on the base branch; for `infra`, a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix.
- f. 6 of 6 segments of the `validator` role (`r0c0` to `r2c1`), category `truncated_output:6`. The reasoning usage line `effort=low budget=8000 reasoning=8000 output=0 finish=length` shows that hidden reasoning used the whole completion budget.
- g. `validator_value null=45` in the stored result and `null=0` among the 48 primary fields (non-null 48); confidence HIGH=3, LOW=45. The job is `done` with `pipelineErrors=0`.
- h. A null validator value is the symptom, not the cause: the comparator received nothing to compare. The candidates are `config`, `code` and `model`, each with its own proof.

### Exercise 3 (SIMULATION)

- a. `sim-job-0001`, `sim-job-0002`, `sim-job-0009` and `sim-job-0010` exit `3`: "NOT ENOUGH EVIDENCE: only PARTIAL hypotheses; no bucket", because R05 is PARTIAL ("this job: no retries"). Jobs 0003 to 0008 exit `0`.
- b. R04 (a segment failed, was swallowed, the job ended done with empty fields: segment `r2c1`, `rate_limit`) and R05 (retries across several jobs: 6 of 10 jobs, 55 retry events). R04 is evidence about this job; R05 is evidence about the file, supported for this job only because the job itself has 9 retry events.
- c. No: `retry_count` on a call event is cumulative for that lane's service object. Job 0003 shows `retry_count max 6` and job 0007 shows `retry_count max 8`.
- d. Ask for the provider side: route, proxy queueing and status detail, which the logs do not hold (only the class name). The tool suggests the wording "not caused by a change in our code or configuration" and warns against "the provider is at fault" unless confirmed; the proof is N of N repeats of the reporter's document later.
- e. Two shapes, 4 jobs each: jobs 0001 to 0004 are shape 1 (no `lane_*` events; `pipeline_completed` has 16 fields), jobs 0005 to 0008 are shape 2 (with `lane_*` events; 22 fields). The change point is one. In the trace of job 0003 the lanes section says "no lane_* events in this job (an older build, or a profile without lanes)" and the segmentation rows are labelled "unmatched".
- f. The logs show the shape of the output, not which image ran. The next check is the image tags of the API and the worker release and the time each was deployed; a redeploy needs access and approval: "ask, do not do".
- g. `queue_wait_s=41.6` against `pipeline_s=18.9` for `sim-job-0008` (7 of 10 jobs waited longer than they ran, queue wait rises in 9 of 9 steps). `sim-job-0001` gets no red flag (exit `0`, "NO RED FLAGS ... does not clear the report"): its own wait is short.
- h. Waiting on the semaphore and the rate limiter is 56 percent of the summed call time, so latency is queueing, not model speed. Never compare this run with a run at another concurrency (page 7); read the deployed limits first.

### Exercise 4 (SIMULATION)

- a. `trace --result` exits `2` (`[NOT FOUND] ...`, then "job record not found (records expire in DEV)"); `detect` exits `3` ("NO TRACE: nothing to classify"); `trace --job sim-job-0011` exits `0` (the job exists: 144 records). `dev` holds 2 other job ids (so log shipping worked); the explanations listed are "logs expired (no documented period), job record expired, wrong id, another account or region". No retention number is given because none is documented.
- b. Ask the reporter to copy the id from the response of the call and to name the environment and the time; if the document is still available, run it again on UAT and record the NEW job id as the evidence, because the old id can never be read again.
- c. The job `sim-job-0022` is in `uat` (144 records), not `dev`. `trace` exits `2`, `detect` exits `3` with "a wrong environment is a lookup problem, not a cause". With `--env uat` the detect exits `0` and reports no red flag: found is not explained, and a clean trace is not cleared.
- d. R02 (`data_gt`): the logged `doc_type` is `sim_form_b` while the report describes `sim_form_a`; only the stored original and its hash can confirm it. With `--claim-doc-type sim_form_b` the claim equals the log, so no rule fires: the tool knows metadata, not the document.
- e. The job is `job-A`. "original fetched and hashed" and "deployed config snapshot" are NOT DONE (outside this tool): the demo reads no document and no deployed config. The report with no trace still exits `0`; it lists "(the trace is missing) whether the document can be run again now; a new job id is then the evidence".

### Exercise 5 (SIMULATION)

- a. With five values `ceil(0.95 * 5) - 1 = 4`, the last index: p95 41, then 22.9. "n=5 < 20 ... p95 equals the maximum; directional only". Moving one slow document moved p95 from 41 to 22.9 with no change in code: a gate on this number is noise.
- b. n = 20, `ceil(0.95 * 20) = 19`, index 18: p95 = 21.5 (the second largest); the maximum is 38 and the mean 19.9. At n = 20 the warning disappears, but one outlier at the top is simply ignored: p95 is not the worst case.
- c. `base5` against `cand5_same`: `PASS`, no differing item, exit `0`, a delta (p95 19.12 to 20.05 s, +5%). `cand5_conc4`: `NOT_COMPARABLE`, `execution_contract_hash` (document concurrency 4), exit `3`, no delta. `base5_nocontract`: `UNAVAILABLE`, `execution_contract_hash`, exit `3`, no delta (a missing value is never read as equal). `cand5_otherset`: `NOT_COMPARABLE`, `document_set_hash`, exit `3`. `base30` against `cand30_slow`: `PASS`, p95 19.69 to 32.22 s (+64%), p95 gate FAIL, retry gate PASS (0%), exit `1`. `cand30_retries`: `PASS`, p95 19.69 to 27.48 s (+40%), p95 gate FAIL, retry gate FAIL (80%), exit `1`.
- d. `VERDICT: PASS` is the comparability verdict: the six identity items are equal, so a delta is allowed. The gates come after it; one or both say FAIL, and the exit code `1` is the gate.
- e. Mean pipeline time 17.72 s for `base5` against 23.49 s for `cand5_conc4`; summed semaphore wait per job 4.12 s against 39.31 s (rate-limiter wait 1.37 s against 3.10 s). The extra time sits in waiting, not in model calls: the candidate's contract (document concurrency 4) differs, so the run is load evidence, not a speed comparison. This supports the rule that a latency number is comparable only under an identical execution contract.

---

Related: [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[9. Live Demo: The Trace Triage Demo Repo]] | [[7. Latency and the Execution Contract]]

Navigation: Previous: [[Appendix E: Triage Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
