# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket ids, job ids or values), from the BU Bugfix agent, the shared instructions and the scenario templates, from reading the service code that emits the events (Appendix D) and the trace, snapshot and case scripts (Appendix C), and from the demo's scenarios (page 9). A row that rests on a statement we did not verify says so. Marks: Case letters refer to [[8. Case Studies: Incidents and What the Evidence Showed]]; "demo" means the synthetic demo, where every value is SIMULATION. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, or host names when you use these rows in a ticket or a message.

---

## Report intake

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Starting an analysis from a screenshot and no job id | The trace of the wrong job, or no trace at all; hours lost waiting | Send the intake form; if no id exists, rerun the original on UAT and use the new id (Appendix A) |
| Accepting an id the reporter retyped | One wrong character gives "not found", or another document's trace (Case H) | Ask for the id copied from the response of the call |
| Not writing the id and environment into the case at once | The record expires and nobody remembers which job it was | Put both into the case before any other step; the rule is in the agent's Phase 0 |
| Assuming the job ran in DEV | A false "not found" and a wrong theory about expiry | Ask the environment; a job id not in DEV is often UAT; search the others before any claim |
| Reading "it failed again" as a rate | One failure and ten look the same in a sentence | Ask "how often, n of m" and whether anything changed on their side |
| Letting expected values go into the ticket thread | Document values spread into chat and tickets | Ask for the field name in the thread and the value through the private channel |
| Asking for a screenshot of the result | The screenshot carries values and shows neither the id nor the input | Ask for the id, the time and the original file |

## Evidence collection

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Analysing the reporter's copy instead of the stored original | The sender may have cropped or resized it, so the analysis is of another input (Case AW) | Fetch the stored original, hash it and compare size and dimensions with the copy |
| Skipping the original because the ticket already has an image | The step `p0_document` is mandatory in the agent | Do it every time; keep the copy as `<name>_bu_copy` |
| Converting or re-encoding the downloaded object to give it an extension | The bytes change, the hash changes, parity is lost | Rename only, after checking the real format |
| Not recording the hash | "Same file?" cannot be answered later | Record name, size and SHA-256 in the case |
| Saving the trace days later | The record or logs may have expired; no retention period is documented | Save the trace the day the report arrives, in every environment where it might live |
| Concluding "the logs expired" from one environment | The job ran in another (Case AX shows the right remedy: rerun) | Try the other environments; if none has it, rerun on UAT and record the new id |
| Treating the trace tool's `--days` as the retention period | It is only a search window | Say "expire; no documented period" |
| Running the trace tool twice for two jobs without a label | The second events file overwrites the first | Use `--label` per job |
| Reading the final values from the trace | The success line is truncated; the logs never hold the field list | Read the stored result with the `--result` option; keep its values out of notes |
| Putting the stored-result file or scratch scripts into the case's data folder | The data folder holds the original and the one-row ground truth only | Use a scratch folder under `/tmp` |
| Taking a config snapshot after the config was changed | There is nothing to compare with what ran at the time | Snapshot first, read-only, with a label such as `before` |
| Searching only by the job id when the stack has none | The PH eKYC lines carry no job id, so the search finds nothing | Use the model check and the app-config snapshot scripts for PH |

## Reading a trace

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Reading event time as the start time | Events are written at completion; the timeline is wrong | Start = event time minus `duration_s`; only three events are written at the start (Appendix D) |
| Adding the segmentation event's duration to the lane time | In extraction it spans the lane's model calls, so it counts the same time twice | Read it as about the lane's wall time; a render cost is not what it measures |
| Expecting a render event on a normal extraction job | The render and whole-PDF events are not called by any application path, as read | Do not treat their absence as an anomaly |
| Reading `retry_count` as "this call retried n times" | It is cumulative for one lane's service object | Count `llm_retry` events and read `attempt` for one call |
| Reading an error model-call event as the job's failure | Each failed attempt writes its own event, retried or not | Look at the final attempt, the worker events and the job status |
| Reading `done` as "all fields were extracted" | A failed segment is caught, logged and returns no fields; the job ends `done` (Case Y) | Look for the `[V3] ... FAILED` line, error model-call events and the stored result |
| Using the lane field count to find a failed segment | With contract-model normalisation the count stays full and the missing values are null | Treat the count as a hint; the FAILED line and the stored result decide |
| Reading the trace tool's error count as the name of the failure | The summary counts error words; a count of 1 does not say which segment or why | Open the events file and read the line |
| Blaming the model for a large call duration | The duration includes the rate-limit and semaphore waits (queueing) | Subtract the two waits; compare with the other calls of the window |
| Adding the duration of a retried call as its whole cost | The duration covers the final attempt only | Add the failed attempts and the `retry_delay_s` values |
| Ignoring the segmenter page size | An input-path or DPI difference changes what the model sees (Case AU) | Compare the page-size line of the two traces before any model theory |
| Expecting dual-lane events in a single-lane job | The merge and second-lane compare events exist only with a second lane | Check the feature config for a secondary profile before reading absence as a failure |
| Trusting the code's own event catalogue as complete | Six emitted events are missing from it; two components differ | Use Appendix D, and re-scan the code before building a dashboard |
| Reading `missed_count` as fields never found | The code requests every eligible field in every segment, so the count can be above 0 when every field was found somewhere | Read it as "requested minus detected", with the segment count beside it |
| Expecting a step failure in the API response | On the code read the result endpoint does not return `pipelineErrors` | Read the stored result; the logs show the failed step count |
| Searching a poll's events by the top-level job id | The context is bound at submit and worker start, not at the result route, as read | Use a text search on the id; expect some download events to carry no id |
| Trusting a number in a code comment | A comment in the worker code quotes a broker timeout that differs from the setting in the worker's configuration | Read the setting; the comment is a lead |

## Classification and proof

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calling a code problem a config bug | A crop ran, the second lane returned null and the merge kept the wrong value; no profile change can fix it (Case AE) | Read the merge counts first; a failing unit test makes it `code` |
| Calling a harness difference a model failure | The harness rendered a larger image than production (Case AU) | The page-size line; send the original bytes at the production page size |
| Counting an arm as a test of a new model | The config is read once per warm container; the arm never ran the new model (Case Q) | Run the model check before an arm counts; a deployed version proves nothing |
| Reading null validator values as a comparator problem | Reasoning output was truncated and the validator segments failed (Case Y) | The TRUNCATED text inside the FAILED line, `finish=length`, the lane field count |
| Calling an extraction error what is a wrong ground-truth label | The fix chases the model and keeps the wrong label (Case A) | Check the label against the original before changing anything |
| Writing "contract" as a bucket | The case tool has no such value; the track is `contract` and the bucket is `code` | Record `code` and track `contract`, with the decisions |
| Writing a bucket with no evidence | A label without proof sends the fix to the wrong place | Write `unknown` and the list of what was checked |
| Assuming a model outside the reasoning-prefix list behaves as a reasoning model | It takes the non-reasoning path at default effort (Case AY) | Check `model_family` and `reasoning_effort` in the events |
| Closing as not reproducible after one passing run | Model output is not deterministic | N of N repeats on the deployed build and our own job id (Case E) |
| Writing "it is not our change" with an empty row in the matrix | The claim has no proof and may blame the wrong side (Case AO) | Complete the ten rows and the repeat counts; otherwise `unknown` |
| Writing "the model is wrong" or "the provider is at fault" | The provider side was not examined | "Not caused by a change in our code or configuration", nothing stronger |
| Changing config before reproducing | A fix that never saw the failure is a guess | Reproduce on the deployed config, or write a failing test first |
| Pushing or restoring config during the proof | It destroys the evidence | Read-only until the proof is written |
| Looping wording changes on a handwriting limit | The cause is not wording; the loop wastes rounds (Case D) | Stop after three rounds, record a negative result and ask |
| Forgetting that a closed ticket can fail again with identical inputs | Responsibility is assigned without proof (Case AO) | Take the fingerprint at every UAT pass so that the proof exists later |

## Latency

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Comparing two latencies from different setups | The difference may be concurrency, route or effort, not the code or the model | Fill the latency comparison record; if the contract differs, write "not comparable" |
| Reading a p95 of five documents as a tail | With n = 5 it is the maximum; swapping one value changes it by half | Treat it as a screen; use n of 20 or more for a percentile |
| Reading a missing contract value as equal | A missing value hides a difference | "Cannot compare: the contract was not recorded" |
| Using a run with more than one document in flight as a baseline | It measures load, not the system | Label it load evidence |
| Comparing a laptop number with production | Network, concurrency and route differ | A local latency is a local number |
| Adding the stage times that overlap | The validator runs in parallel with extraction | Use the pipeline time and the critical path |
| Taking the caller's wait from the service events | The service does not log it | Use the client's own polling record |
| Printing a delta for a run that is not comparable | It invites a wrong decision | Print the verdict and the differing item only |
| Running the baseline and the candidate on different days | Results drift between sessions | The same session, interleaved |

## Privacy and records

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Pasting real log lines or exception texts into a ticket | Some lines name buckets, keys or addresses, and an exception text can echo input | Counts, event names and field names only |
| Writing document values, job ids or resource names into a tracked document | Privacy and security | Aliases such as `job-A`; the real ids stay in the private case record |
| Keeping triage notes in the shared documents folder | They go stale and leak | The case record, the hand-off note and the knowledge files, all local |
| Claiming approval from a trace, a smoke or one document | The claim has no evidence | The approval is the user's, on the gates of the release workflow |
| Shipping instrumentation without a test | A latency timer without its import caused HTTP 500 at submit (Case AV) | A regression test that exercises the real path |
| Running the test suite with a cloud login exported in the shell | The suite reached the real service and failed (Case AN) | Unset the login first; set it inline per command |
| Skipping the sign-on step silently, or disabling certificate checks | The evidence is missing or the connection is unsafe | Ask the user to log in and wait; skip only if the user says so, with a reason |

## Process and governance

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Deciding a consumer-facing choice for the user | The value for null, a type change or the behaviour for stored jobs is theirs | Ask with options; if absent, take the safer default and mark it `default` |
| Moving the Jira status after a good trace | A trace is not an approval and the statuses move one step at a time | Ask; confirm each step |
| Treating the demo's thresholds as repository rules | The repository documents none of them | Mark them `[DEMO]`; carry none into a real triage |
| Treating the ILLUSTRATIVE targets as commitments, or inventing a time-box | No triage time-box is documented | Record why a stage was late and ask; do not skip it |
| Claiming the production login is read-only at the cloud level | It was not verified; the rule is procedural | Say "read-only by procedure"; ask the platform team |
| Using the job-id trace tool for the PH service | The service has no job id in its lines; the tool finds nothing | The model check and the app-config snapshot |
| Blaming a person or a team in the report | The report becomes a dispute | State what was compared and the result; calm and factual |

---

Related: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix A: Templates]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
