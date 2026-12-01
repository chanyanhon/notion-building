# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, an SRE, a PM or BU liaison, a QA engineer, an auditor or a director asks about triaging a BU report from a job id to a root cause. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "as read from the code", "hypothesis" or "not verified", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27: the service code was read, not run, and no live log was read for this page, so statements about what a deployed environment emits are statements about the code. Never add document values, job ids, ticket ids, table, bucket or log-group names, or host names to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Evidence and records

| Term | Meaning |
|---|---|
| Case record | The ticket's local record: environment, job id, bucket, track, status, step checklist, notes. Local and git-ignored. The place where a triage is written down |
| Config snapshot | A read-only copy of the profile and feature-config items that the service used for one country and form at the time of the report. Taken before anything changes; a later diff shows key names only |
| Evidence folder | The case's folder for the trace, config backups and drafts. Git-ignored |
| Four first artifacts | The trace of one job id, the original file with its hash, the deployed config snapshot and the stored result. Collected, in this order, before any theory |
| Golden source | The stored original document of the job. The reporter's copy is a lead, because it may be cropped, resized or re-encoded |
| Hash | A SHA-256 of the original file's bytes, recorded in the case. A rename does not change it |
| ILLUSTRATIVE, SIMULATION | Marks of this series: ILLUSTRATIVE for an invented example number, SIMULATION for any value inside the demo |
| Job id | The unique id of one submitted document, created by the API at submit and returned in the response. The key of the job record and the thing every log line of the job carries |
| Job record | The item in the job table, keyed by the job id: status (pending, started, done, error), document type, sizes, country, channel, features, times, the stored result, an error text only on error, and a recovery counter |
| Scratch folder | A folder under `/tmp` for scripts, logs and any file that holds document values. Never in git and never in the case's data folder |
| Stored result | The result as the service saved it in the job record: fields, per-field confidence, timings, review-image references, and step errors only if a step failed. The only complete answer to "what did the service return". It holds values |
| Time-box | A time limit for a step. None is documented for triage in the repository; the targets in this series are ILLUSTRATIVE |
| Trace | All log records of one job id, from the API and the worker, sorted by time |

### Telemetry

| Term | Meaning |
|---|---|
| Completion event | A latency event written when the work finishes, with its duration. Almost all events are completion events; there are no start events, only three events written at the start with no duration |
| Event catalogue (the code's) | A list of 28 events in the latency-baseline script of the service. Six emitted events are missing from it (Appendix D) |
| Latency event | A structured log record with an event name, a component, a stage, a status, a job id and optional dimensions, written by the service's emitter. By design it never holds document values |
| Log family | A group of free-text lines with a common prefix, such as the segmenter, segment, model-call and confidence lines |
| Marker | One of the six patterns the trace tool counts: the segmenter page line, the lane-merge event, the validation total line, the pipeline-completed line, the secondary-lane segment lines and the error words. Retries, waits and truncation are not markers |
| Queue wait | Seconds between the job record's creation and a worker taking the task, from the worker-started event. Computed from two processes' clocks |
| Segmenter page size | The rendered page width and height printed by the segmenter line. The quickest check that two runs saw the same pixels |
| Streaming segmentation event | The segmentation event of the extraction path. It is written when the page generator is exhausted, after the lane's model calls, so its duration is about the lane's wall time and not a render cost |
| Worker overhead | Worker wall time minus pipeline time: result serialisation and the table write |

### Lanes, calls and failures

| Term | Meaning |
|---|---|
| Done with null fields | A job that ended `done` while a segment failed and returned no fields. The failure is caught per segment, logged at ERROR level, and the step goes on. The job-level error count stays 0 |
| Lane A, Lane B | The first and the second extraction pass of a dual-lane configuration. Lane B reads a scoped set of fields; its values replace the first lane's for those fields after the merge |
| Model family | `gpt4`, `reasoning` or `gemini`, chosen from the model name prefix. A model outside the prefix list takes the non-reasoning path |
| `pipelineErrors` | A list inside the stored result, present only if a pipeline step failed. On the develop code read for this series the result endpoint does not return it |
| `pipelineTimings` | A dictionary of stage times inside the stored result; the result endpoint returns it |
| Rate-limiter wait, semaphore wait | Seconds a model call waited for the per-process request budget and for a free in-flight slot. They are part of the call's duration and mean queueing, not a slow model |
| Reasoning budget, truncation | The completion-token budget of a reasoning-family call (8,000, 20,000 and 40,000 for low, medium and high effort). Hidden reasoning shares it with the output; when it runs out the call ends with `finish=length` and no output, and the call raises |
| Retry count (cumulative) | The model-call retries counted on one service object (one lane in one job). Not the retries of one call |
| Segment | One crop of a page sent in one model call. The smallest timed unit; a segment covers several fields |
| Validator (look-ahead) | The second, independent reading of the document that the confidence step compares with the first. It starts during extraction, so it costs wall time only if it is the slower one |

### Triage and decisions

| Term | Meaning |
|---|---|
| Bucket | The `root_cause` value: where the cause lives. Ten values: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` |
| Build skew | The API release and the worker release running different builds. Nothing enforces the same tag on both |
| Hypothesis (SUPPORTED, PARTIAL) | The demo's vocabulary: SUPPORTED when the evidence lines carry the claim, PARTIAL when only some do. Not a repository term |
| Not reproducible | The reporter's value could not be produced again: N of N repeats on the deployed build return the expected value. A finding only with the counts |
| Parity proof (T0, T1) | The comparison of ten dimensions between an earlier UAT pass and a later failure: build, profile, feature configs, app config, input, request shape, models called, execution health, determinism, provider or platform |
| Stale job | A result status for a job still pending or started after 900 seconds. A separate worker mechanism re-claims a started job after 280 seconds without progress, up to 2 recovery attempts, at the time of writing |
| Track | The workflow that fixes a report: `accuracy`, `contract` or `defect`. A different list from the buckets; `contract` is not a bucket |
| Warm container, cold start | A service container that already loaded its app config, against one that starts and loads it. The PH service reads its app config once per warm container, so a deployed version does not prove which model served a request (Case Q) |
| Wrong environment | A job searched for in DEV that ran in UAT or production; absence in one environment proves nothing about the others |

### Latency

| Term | Meaning |
|---|---|
| Execution contract | The settings that shape wall time without changing code: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort |
| Harness | The evaluation runner. Its input path, concurrency and network can differ from production (Case AU) |
| Load evidence | A latency measured with more than one document in flight. It shows how the system behaves under load; it is not a baseline |
| Nearest-rank p95 | The value at index `max(0, ceil(0.95 * n) - 1)` of the sorted per-document values. With five documents it is the maximum |
| PASS, NOT_COMPARABLE, UNAVAILABLE | The three verdicts of the comparability check: all six identity items present and equal, at least one different, at least one missing. Unavailable wins over not comparable |

## FAQ

### Concepts

**1. What is the first thing to do with a BU report?**
Record the job id and the environment in the case, then save the trace the same day. The order is on page 4. Everything before the bucket is read-only.

**2. Is there a time limit for a triage?**
None is documented in the repository. The title of this series says "in minutes" as an aspiration; the targets on page 4 are ILLUSTRATIVE and unmeasured. If a stage misses its target, record why and ask; do not skip it.

**3. What is the difference between a bucket and a track?**
A bucket says where the cause lives; a track says which workflow fixes it. They are two lists, validated separately. A contract problem is bucket `code` with track `contract`. Page 6 has the table.

**4. Is "unknown" an acceptable result?**
Yes, with the written list of what was checked and what was proven. It is more useful than a guess (Case AO).

**5. Who decides the bucket?**
The engineer proposes it, with its evidence, in the case. Consumer- or BU-facing choices, and the decision to ship nothing, are the user's, asked and recorded.

### Evidence and access

**6. Where do I find the job id?**
In the response of the submit call: the id is the `uuid` inside `data`. Ask the reporter to copy it, not retype it. A screenshot of the result usually does not show it.

**7. What if the reporter only has a screenshot?**
Ask for the id, the environment and the time. If they do not exist, ask for the original file and run it again on UAT; the new job is then the one you trace.

**8. Why fetch the original if the reporter attached the image?**
The reporter may have cropped, resized or re-encoded it. The stored original is the golden source; compare it with the copy by hash and dimensions and write any difference (Case AW).

**9. How long do the logs and job records last?**
Expire; no documented period for DEV or UAT, and no retention statement for production in the repository. The trace tool's `--days` value is a search window, not a retention period. Save the trace the day the report arrives.

**10. The trace tool says "not found". Do the logs have to be gone?**
No. Try the other environments first: a job id not in DEV is often in UAT. If none has it, rerun the document on UAT and use the new job id (Case AX).

**11. Can I use the trace to read the returned values?**
No. The logs never hold the field list: the worker's success line is truncated and values are kept out of events by design. The stored result, read with the `--result` option, holds them, and its values stay out of notes and tickets.

**12. Is the stored result the same as the API response?**
No. The API shapes list-valued fields only when it builds the response, returns review images inline, and on the code read does not return `pipelineErrors`. A table built from the stored record can show text where the API shows a list.

**13. May an assistant read production?**
By procedure, read-only: logs, object reads and table reads, never a write. This series did not verify that the production login is read-only at the cloud level. The trace and snapshot scripts accept the production environment; they were not run for this series.

**14. May I paste log lines into a ticket?**
Counts, event names, field names and hashes: yes. Real lines, values, job ids in tracked documents, and anything that names a bucket, table, log group or address: no. Some lines do carry bucket, key or address text (Appendix D, section 6).

### Reading a trace

**15. What does the "start = end minus duration" rule mean?**
Events are written when the work finishes. To place a stage on a timeline, subtract `duration_s` from the event time. The three events written at the start have no duration.

**16. Is `retry_count` the number of retries of this call?**
No. It is the cumulative retry total of one lane's service object. The retries of one call are the `llm_retry` events and `attempt` on them, at most two per call with the default of three attempts.

**17. Does an error model-call event mean the job failed?**
No. Every failed attempt writes its own error event, including attempts that are retried and then succeed. The job record ends in `error` only when the worker's last attempt fails, the recovery cap is reached or the input upload fails. A failed pipeline step does not do that either: the job ends `done` and the stored result carries `pipelineErrors` (page 3).

**18. Can a job be `done` with null fields and no error?**
Yes. A failed segment is caught, logged at ERROR level and returns no fields; the job ends `done`. Look for the `FAILED` line, error model-call events and, only in some profiles, a short lane field count.

**19. Why is an event I expect not in the trace?**
Many events are conditional: dual-lane events need a second lane, review events need LOW fields, storage events depend on settings, and two events (the render and the whole-PDF segment event) are not called by any application path as read. Appendix D lists the conditions.

**20. How do I tell build skew from a config problem?**
Compare the shape of events across jobs in one window: two shapes with one change point suggest two builds. The logs show the shape, not the image tag, and the live image tag could not be read from the sandbox (Case AS), so the claim stays a hypothesis.

**21. What does a large queue wait mean?**
The job waited for a worker: a backlog or too few workers, not a slow model. Capacity itself is platform telemetry, not an application event. The value uses two processes' clocks; clock skew was not checked.

### Latency

**22. Why is the p95 of five documents the maximum?**
The nearest-rank index is `ceil(0.95 * 5) - 1 = 4`, the last of five sorted values. One slow document is both the p95 and the maximum. Treat it as a screen, not a tail estimate.

**23. Can I compare a local latency with production?**
No. A local number is evidence about relative cost under the recorded setup; the network, concurrency and route differ.

**24. What does NOT_COMPARABLE mean?**
At least one of six identity items differs between two runs (form, dataset release, evaluation hash, document-set hash, field-policy hash, execution-contract hash). Write "not comparable" and name the item; print no delta. A missing item gives UNAVAILABLE, never "equal".

### Limits and governance

**25. Does a trace prove a fix is good?**
No. A trace, a smoke or one repeat is not a DEV, UAT or production approval.

**26. When may I write "it is not our change"?**
Only when the proof matrix of Appendix E is complete and every controlled input is identical between the pass and the failure. Even then the sentence is "not caused by a change in our code or configuration". Never write that the model or the provider is at fault without confirmation.

**27. How does PH differ from the JP service?**
The PH eKYC stack is a different service: no job id in its DEV lines, so the trace tool does not apply. Two scripts (the model check and the app-config snapshot) replace it. A deployed config version does not prove which model served a run.

**28. What does the demo prove?**
Nothing about any real job. It is SIMULATION built on the real event and field names, to practise reading a trace and keeping a latency number honest. Its thresholds are the demo's choices.

**29. Where do triage notes go?**
In the case record and the hand-off note beside it, and lessons in the project's knowledge files: all local and git-ignored. Never in the shared documents folder, and never as progress notes in the repository-level state.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[3. What We Can See: Telemetry and Job Records]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Appendix D: Event and Field Catalogue]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
