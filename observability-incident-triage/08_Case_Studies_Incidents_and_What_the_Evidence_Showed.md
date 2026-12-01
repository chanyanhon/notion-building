# 8. Case Studies: Incidents and What the Evidence Showed

Navigation: Previous: [[7. Latency and the Execution Contract]] | [[Home]] | Next: [[9. Live Demo: The Trace Triage Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Eight incidents, each told the same way: what was reported, what we looked at first, what the evidence showed, and which bucket and track it ended in. Watch for the moment where evidence replaced a theory. In several of them the first theory was 'the model'; the evidence pointed elsewhere or stayed open. Letters, not ticket ids; no document values."

Every case below is told from the repository's notes and records, in generic words. Counts and dates are given only when the note holds them. Traces are SYNTHETIC. Where a case is a pattern recorded in the workflow rules rather than a single dated incident, it says so.

## How to read a case

| Line | Meaning |
|---|---|
| Report | What arrived |
| First look | The first artifact opened |
| Evidence | What it showed, in event and field names |
| Bucket and track | The outcome in the case tool's terms (page 6) |
| Rule | What the team now does |

## Case H: the wrong job id

- **Report:** A sender said a field on a request form was wrong and quoted a job id.
- **First look:** The trace for that id and the stored original (page 4, steps 3 and 5).
- **Evidence:** The trace existed, but the document stored for that id did not show the field the report described. The sender's own image, run repeatedly on the deployed build, was read correctly in all ten runs.
- **Bucket and track:** `not_reproducible`, with a retest requested; no change shipped.
- **Rule:** Check that the original shows the reported field before any analysis; ask for the file or a correct id.

## Case E: not reproducible on the current build

- **Report:** A field on a form was wrong in a reported job.
- **First look:** The deployed config and a rerun of the original on the current develop build.
- **Evidence:** The repeats returned the expected value; nothing on the current build matched the report. The field stayed LOW as before because the validator reads one character differently; the value itself was correct.
- **Bucket and track:** `not_reproducible`; no change shipped, a documented negative result.
- **Rule:** The proof is the repeat count on the deployed build, not an opinion. Close with our own job id.

## Case Q: the model switch that never ran

- **Report:** A model change for an ID-card flow (the PH eKYC Lambda stack) looked no better than the old one.
- **First look:** The deployed config version, read back correctly; two comparison arms run.
- **Evidence:** The arm-to-arm differences were as large as the differences between repeats of one arm (the repeat noise was about 80.1 to 80.2 percent overall accuracy on the same model). Provider events with `primary_model` in the logs never showed the new model. The configuration is read once per warm container: about six configuration loads in four hours, and the containers that served the whole candidate window had started before the new version existed.
- **Bucket and track:** `infra` (series reading: a process fault): the arm never ran the intended model.
- **Rule:** A deployed version proves nothing. Force cold starts, then run the model check (`ekyc_model_check.py`, verdict `MODEL_CONFIRMED`) before an arm counts. This stack has no job id in its DEV lines, so the trace tool does not apply.

## Case Y: the validator that returned nothing

- **Report:** A claims form came back with every validator value null, though the primary result looked normal.
- **First look:** `lane_validator_completed.field_count`, the `[LLM] reasoning usage` line and the stored `confidenceResults`.
- **Evidence (SYNTHETIC):**

```text
[LLM] reasoning usage - effort=low total_budget=8000 completion=8000 reasoning=8000 output=0 finish=length
[V3] job-0002[validator]/full: FAILED - RuntimeError (6.4s)
lane_validator_completed lane=primary field_count=0 retry_count=0
```

  The hidden reasoning of a reasoning-family model used the whole output budget, so no output remained. In the older code path the truncation was swallowed into an empty result. The fix attempts were revised, and the project note records the final fix status as unverified. On current develop the reasoning call raises on truncation and the per-segment catch turns it into a FAILED line, so the symptom is still reachable (page 5).
- **Bucket and track:** `config` (effort and budget) or `code` (swallowed failure); the note does not settle which, so the case is recorded with that caveat.
- **Rule:** Never read null validator values as a comparator problem before the TRUNCATED text in the FAILED line and the field counts are checked.

## Case AS: the schema showed the field, the data was null

- **Report:** The response schema showed a field, but its data was null.
- **First look:** In order: the job's log lines (did the step run), the stored result (which keys exist), the image build history (which branch was built).
- **Evidence:** The API release and the worker release are separate deployments, and nothing enforces the same image tag on both; feature branches can be built and deployed by hand. The working explanation was a skew between the two. The live pod image tag cannot be read from the sandbox, so the cause was inferred from the three artifacts, and the case says so.
- **Bucket and track:** `infra` (series reading); no change to the field.
- **Rule:** Check build skew before blaming code or config; state what could not be read.

## Case AU: a harness that fed a different image

- **Report:** A small mark on a form was read as null in an evaluation harness and correctly by production.
- **First look:** The `[Segmenter]` line in both traces.
- **Evidence (SYNTHETIC):**

```text
harness      [Segmenter] page=0 grid=2x3 -> 6 segments (page: 2480x3508, seg avg: 900x1300)
production   [Segmenter] page=0 grid=2x3 -> 6 segments (page: 1860x2631, seg avg: 700x1000)
```

  The ratio of the two page sizes is about 1.33. The harness wrapped images as 72-dpi PDF; production passes the raw uploaded bytes, which open at 96 dpi, so the harness rendered about 1.33 times larger. With raw bytes the mark was read correctly in repeated runs (the note records 3 of 3 against null 3 of 3).
- **Bucket and track:** Neither model nor config: a harness fault, fixed in the harness (original bytes, production page size).
- **Rule:** Compare the page size line before concluding anything about a model.

## Case AV: the timer that broke submit

- **Report:** Submits failed with HTTP 500 and no job was queued.
- **First look:** The submit path in the job store, where a latency timer had just been added.
- **Evidence:** The timer referenced a settings object the module had not imported; every submit raised a name error before a job existed. Instrumentation had been added without a test that exercised the real job store.
- **Bucket and track:** `code`, defect track; the note records a regression test that exercises the real job store.
- **Rule:** Observability code is production code and needs its own regression test.

## Case AO: the closed ticket that failed again

- **Report:** A ticket that had passed UAT failed again in repeated runs.
- **First look:** The parity proof matrix (page 6): code build, profile, feature configs, input hash, request shape and models called, T0 against T1.
- **Evidence:** Image, config and input all matched the earlier pass. The determinism row failed. Nothing in the matrix differed.
- **Bucket and track:** `unknown`, with the list of what was proven identical and what was not explained.
- **Rule:** An evidence-based "unknown" is a valid outcome; "not our change" needs a complete matrix and a provider or platform answer.

## Short cases

| Case | Told as | Story | What decided it |
|---|---|---|---|
| AW | A pattern recorded in the workflow rules | A sender crops a form and attaches the crop; the crop shows a clear value, the service received the full page | The stored original, compared with the copy by hash and dimensions |
| AX | A pattern recorded in the workflow rules | A report arrives after the job record expired; no documented retention period | A rerun of the sender's document through the UAT API and the new job id recorded |
| AY | A project note on a model change | A model whose name was not on the reasoning-prefix list took the non-reasoning path and ran at default effort, until the prefix was added with a unit test | `llm_call_completed.model_family` and a missing `reasoning_effort` |
| AN | A project note | A full test suite run with an exported cloud profile reached the real service and showed 69 failures only in that shell | The same suite with the profile unset; contamination, not a regression |

## What the eight have in common

| Pattern | Cases |
|---|---|
| The first theory was "the model" and the evidence pointed elsewhere or stayed open | Q, AU, AO |
| The input was not the one the service received | H, AU (and AW) |
| A silent path hid the cause | Y, AS, AV |
| The honest result was a no-ship record | H, E, AO |

## Case index

Every case letter used on pages 1 to 10. A letter always names the same story in every presentation of this series.

| Case | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label copied into a pin rule produced the very LOW it was measuring | 6 |
| D | A model limit on handwriting; the fix was abandoned by decision | 6 |
| E | Not reproducible on the current build; nothing shipped; a documented negative result | 4, 6, 8 |
| F | Contract track: the value was right, the consumer needed a list type; shaped at the API boundary | 6 |
| G | A crop band missed the table on one layout variant; a config-only fix | 6 |
| H | The reporter quoted a wrong job id; not reproduced; a retest was requested | 1, 6, 8, 10 |
| Q | A model switch never ran: config read once per warm container | 1, 6, 8 |
| X | Full-width against half-width characters fixed by a postprocess rule, not by wording | 6 |
| Y | The validator returned null for every field after reasoning output was truncated | 5, 6, 8 |
| AE | A crop ran and Lane B was null; the merge kept the wrong Lane A value, fixed in code | 6 |
| AN | A full test run with an exported cloud profile hit the real service | 8, 10 |
| AO | A closed ticket failed again with identical image, config and input; cause unknown | 2, 6, 8 |
| AS | API and worker builds differed; a field the schema showed was null | 2, 8 |
| AU | The evaluation harness rendered images 1.33 times larger than production | 5, 6, 7, 8 |
| AV | A latency timer without its import caused HTTP 500 at submit | 3, 8, 10 |
| AW | An edited screenshot misled analysis; the stored original decided | 8, 10 |
| AX | An expired job record; rerun on UAT with a new job id | 8, 10 |
| AY | A model outside the reasoning-prefix list ran at default effort | 7, 8 |

## Key takeaways

1. In every case the decisive artifact was one of the four first artifacts or a single trace field: the stored original, the config, the `[Segmenter]` line, the model name in the events.
2. "The model" was a tempting first theory in several cases (Q, AU, AO); the evidence moved the cause to the arm, the input or an open question.
3. Silent paths (swallowed failures, skewed builds, untested timers) need a named signal to look for; page 5 lists them.
4. A no-ship result with repeat counts and a job id is a finished triage, not a failed one.
5. Case letters are shared across the series: the same letter is the same story everywhere.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[9. Live Demo: The Trace Triage Demo Repo]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Latency and the Execution Contract]] | [[Home]] | Next: [[9. Live Demo: The Trace Triage Demo Repo]]
