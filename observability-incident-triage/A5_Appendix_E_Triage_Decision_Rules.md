# Appendix E: Triage Decision Rules

Navigation: Previous: [[Appendix D: Event and Field Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "what do I do next with this report", "may I write this bucket", "when must I stop and ask", "what must I record", "how do I prove that a failure is not reproducible" and "which bucket goes with which track". It separates three kinds of statement: rules written in the repository (the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md`, the shared instructions file `.github/copilot-instructions.md`, the project's bug-fix profile and the scenario templates of the project's case templates folder), guidance of this series, and choices made only for the demo. All were read on 2026-11-27. The decision flow below is a reading order built by this series from those sources; it is not an algorithm in the repository and several of its questions are answered by the same trace. The repository documents no triage time-box; any time in this series is ILLUSTRATIVE. Never add document values, job ids, ticket ids, account ids, log group, table or bucket names, or host names when you use these rules in a note.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in an agent file, the shared instructions, a script or a scenario template, and checkable there | `[RULE]`, "the agent says" |
| Series guidance | Our advice; a team may change it | `[GUIDANCE]` |
| Demo choice | Made only for the synthetic demo; the repository documents none of them | `[DEMO]`, SIMULATION |

## 2. The decision flow

```mermaid
flowchart TD
  R["Report arrives"] --> I{"Job id and environment known?"}
  I -->|no| Q1["Ask the reporter and record what is missing"]
  I -->|yes| T["Save the trace and the stored result"]
  T --> F{"Events found?"}
  F -->|no| E{"All three environments tried?"}
  E -->|no| T
  E -->|yes| X["Rerun the document on UAT and use the new job id"]
  X --> T
  F -->|yes| O["Fetch the original and hash it"]
  O --> M{"Original shows the reported field and matches the reporter's copy?"}
  M -->|no| Q2["data_gt: ask for the file or a correct id"]
  M -->|yes| C["Snapshot the deployed config"]
  C --> P{"Reproduced on the deployed build with the original bytes?"}
  P -->|"no, N of N pass"| N["not_reproducible: close with the proof and our own job id"]
  P -->|yes| B["Name a bucket with its evidence, or unknown with the list of what was checked"]
  B --> K{"Which workflow?"}
  K -->|"model or infra"| H["Record and hand off to the owner"]
  K -->|"value wrong"| A["accuracy track"]
  K -->|"shape or type wrong"| CT["contract track"]
  K -->|"deterministic fault"| D["defect track"]
```

How to read it:
- Every box before "Name a bucket" is read-only. Nothing in the flow writes outside the case folder.
- A loop is allowed only on the "events found" question: another environment, then a rerun. A rerun creates a new job; the old one is not recovered.
- The flow ends in a record, not in a fix. "Unknown with the list of what was checked", "not reproducible with the counts" and "hand off" are finished triages.

## 3. The rules

### 3.1 Repository rules `[RULE]`

| # | Rule | Source |
|---|---|---|
| 1 | Put the job id in the case at once, because DEV and UAT logs and job records expire | BU Bugfix agent, Phase 0 |
| 2 | Find the environment; ask if unknown; a UUID not found in DEV is often a UAT job | The same |
| 3 | Save the trace with the stored result, the day the ticket arrives; use `--label` per job when a ticket has several, or the second run overwrites the first | The same |
| 4 | If the single sign-on session has expired, ask the user to log in and wait; skip the trace only if the user says so, with a recorded reason; never disable certificate verification | The same; shared instructions |
| 5 | Fetch the original document from the object store, always, even when the ticket or the user already supplied an image; keep the bytes unchanged; rename an extension-less object by its real format (rename only, never convert); record file name, size and SHA-256; keep the reporter's copy as a separate file and compare hash and dimensions | The same (step `p0_document`) |
| 6 | Never quote document contents or values in chat, tickets or knowledge notes | The same; shared instructions |
| 7 | Case folder layout: the record, the hand-off note, a data folder (the original and a one-row ground-truth file only) and an evidence folder; scratch scripts, logs and value dumps go to a scratch folder under `/tmp` | The same |
| 8 | Snapshot the deployed config read-only before any change | The same (step `p0_config`) |
| 9 | Classify with `case.py update --root-cause <bucket> --track accuracy\|contract\|defect`; the tool checks each value against its own list and does not check that a bucket fits a track | The same; `case.py`, `cases.py`, `case_workflow.py` |
| 10 | Reproduce on the deployed config with the original uploaded bytes and the production page size before changing anything; a defect needs a failing unit test on the base branch first | The same (parity, defect track) |
| 11 | A report that cannot be reproduced and has no changed input is closed with our own job id on the UAT API, after N of N repeats | Scenario template for a not-reproducible case |
| 12 | If the stored record has expired, rerun the reporter's document through the UAT API, use the new job and record its id; never skip | The agent, UAT retest step |
| 13 | Consumer- or BU-facing choices (empty value, type change, behaviour for stored jobs) are asked and recorded; if the user is unavailable, take the safer default, mark it `default` and list it as an open item | Shared instructions; agent, start procedure |
| 14 | Ask before push, pull request, database write, deploy, delete, Jira comment or status change, email, scheduler load | Shared instructions |
| 15 | Never publish document values, customer data, tokens or credentials; job ids stay out of tracked documents and agent files | Shared instructions |
| 16 | No approval claim from a smoke, one document or a local run | Shared instructions |
| 17 | Production access is read-only: logs, object reads and table reads; never a write from this workflow | The project's bug-fix profile (text of the production entry) |
| 18 | The field-diagnostic loop on the accuracy track stops after 3 rounds, with a negative result recorded and the user asked | The agent, plan phase |
| 19 | "Not our change" is allowed only when the proof matrix of section 6 is complete; never write "the model is wrong" or "the provider is at fault" without confirmation | Scenario template for a repeated UAT failure |
| 20 | Do not push or restore config to "fix" a failure during a proof; it destroys the evidence | The same |

### 3.2 Series guidance `[GUIDANCE]`

| # | Guidance | Where it is explained |
|---|---|---|
| 1 | Ask the reporter for the id copied from the response, the environment and time, the field name, the original file, the repeat behaviour and what changed | Page 4; Appendix A |
| 2 | First-hour targets (5, 10, 10, 5 and 10 minutes for id, trace, original, config snapshot and first bucket or question) are ILLUSTRATIVE and unmeasured; if a stage misses its target, record why and ask, do not skip | Page 4 |
| 3 | A bucket is a claim; write it only with its evidence, or write `unknown` with the checked list | Page 6 |
| 4 | Wording: "not caused by a change in our code or configuration" is the strongest allowed sentence when the matrix is complete | Page 6 |
| 5 | Read the page-size line of the segmenter before concluding anything about a model | Pages 5 and 8 |
| 6 | Print counts, hashes, field names and event names; never values | Page 3 |
| 7 | Compare latency only with an identical execution contract; otherwise write "not comparable" | Page 7 |

### 3.3 Demo choices `[DEMO]` (SIMULATION)

| Choice | Value | Where it lives |
|---|---|---|
| Queueing share that makes the "model calls queued" hypothesis SUPPORTED | at least 25 percent of summed call time and a largest single wait of at least 1.0 second | Demo detection rule |
| What counts as a retry storm | at least 3 jobs and 30 percent of the file with retries | Demo detection rule |
| What counts as two build shapes | at least 2 jobs per shape | Demo detection rule |
| Same pixels or not | page-size ratio of 4/3 with a tolerance of 0.02 | Demo detection rule |
| Verdict names SUPPORTED and PARTIAL | A hypothesis needs evidence lines; PARTIAL gives exit code 3 | Demo; not a repository term |

The repository documents none of these numbers. Do not carry them into a real triage.

## 4. Stop and ask

| Situation | Stop, and ask whom | Basis |
|---|---|---|
| No job id and no way to find one | The reporter, with the intake form | Agent: ask if missing |
| Environment unknown | The reporter | Agent |
| Single sign-on expired | The user: log in and wait | Agent; shared instructions |
| Original-store prefix empty for the job | Try the other prefix, then the user | Agent |
| The original does not show the reported field, or its hash differs from the reporter's copy | The reporter, for the file or a correct id | Scenario template for a waiting case; for a not-reproducible case |
| The expected value is missing or contradictory | The reporter (the case waits; no bucket yet) | Scenario template for a waiting case |
| A consumer- or BU-facing choice | The user, with options and your recommendation | Shared instructions |
| Any write, deploy, push, ticket or mail action | The user, one action at a time | Shared instructions |
| Another session owns the branch or worktree | The user; never force, reset or clean it | Agent, git step |
| Three diagnostic rounds without a result | The user: keep as known failure, change lever, or ask the model owner | Agent, plan phase |
| The evidence points to the model or the platform | The owner of that area; this workflow ends in a record | Agent bucket table |
| The proof matrix has an empty row | Nobody yet: write `unknown` or a recheck, not "not our change" | Scenario template |
| The user is unavailable for a decision | Nobody: take the safer default, mark it `default`, list it as an open item | Agent, start procedure |

## 5. What to record at each step

| Step | Record | Where | Never record |
|---|---|---|---|
| Job id and environment | The id and the environment name | The case record, private | The id in tracked documents |
| Trace | Events file name, event count, the six marker counts, field and non-null counts, features and channel, profile ids, page size, per-segment times, merge counts, HIGH and LOW totals, retries, waits, failed segments | The case's evidence folder | Any real log line copied into a ticket or chat |
| Stored result | The scratch file name and the counts | Scratch folder under `/tmp` | Values; the file itself in git |
| Original | File name, size, SHA-256, extension, match with the reporter's copy | The case record | The image content |
| Config snapshot | The backup folder name and the item counts | The case's evidence folder | Values of config in a ticket |
| Classification | Bucket, track, the evidence for it, what was ruled out, what was not checked | The case record | A bucket without its evidence |
| Reproduction | N of N repeats, the build, the date, our own job id | The case record | One passing run as proof |
| Decision | Who, when, what, with the counts; a no-ship result is a decision | The case record | An approval claimed from a smoke |
| Open items | Defaults taken, missing artifacts, blocked steps | The hand-off note | |

## 6. Proof matrix for "not reproducible" and "not our change"

Source: the scenario templates for a case that passed UAT and fails again (S25) and for a not-reproducible case (S04), read on 2026-11-27. The matrix has two layers: ten dimensions compared between the pass (T0) and the failure (T1), and a determinism test.

| # | Dimension | How it is captured | Identical? |
|---|---|---|---|
| 1 | Code build | The deployed commit, build id or image tag | |
| 2 | Bundled profile: prompts, hints, crops, postprocess rules | Profile item and its hash; `config_snapshot.py` backup then diff | |
| 3 | Feature configs: models, validator, reasoning effort, thresholds, override scope | The feature-config items of the country and form | |
| 4 | App config and environment switches | App-config snapshot (PH), or the tables above (JP) | |
| 5 | Input document | The original object's size and SHA-256 against the hash recorded at T0 | |
| 6 | Request shape | Channel, document type, features, page size and crops in the two traces | |
| 7 | Models actually called | Model names and per-call timings in the trace events | |
| 8 | Execution health | Retries, timeouts, 429 or 5xx, latency, failed documents, side by side | |
| 9 | Determinism | The same document and config, N repeats on UAT now and on a pinned local run | |
| 10 | Provider or platform | Provider status, proxy, quota, identity, network: the answer of the platform or provider side, with a link or ticket; never a guess | |

Verdict (rows 1 to 7 first, then the repeat results):

| Rows 1 to 7 | UAT repeats now | Local pinned run | Verdict | Bucket | Next action |
|---|---|---|---|---|---|
| All identical | fail | pass | The path differs from local | `infra` | Ask the platform and proxy teams |
| All identical | fail | fail | Model-side behaviour is unstable for this document | `model` | Record the rate; a new ticket for a model or prompt lever |
| All identical | pass | pass | Intermittent; the failure was not reproduced | `not_reproducible` | Report the rate; close with a UAT job id; keep watching |
| All identical | pass | not run | Recovered; a transient outage | `infra` | Record the incident window |
| Any row differs | any | any | Something changed on our side: drift | `config` or `code` | Treat the difference as the finding |
| Input hash differs | any | any | A different file was sent | `data_gt` | Ask which file; keep the original as golden source |

Rules around the matrix `[RULE]`:
- Minimum counts for the determinism row: at least 10 UAT repeats on the reporter's document and at least 5 pinned local runs; report counts (exact, wrong, blank, HIGH, LOW), not values.
- Normalise volatile keys (update times, version counters) before comparing item hashes, and say which keys were ignored.
- Without a T0 record, say "no T0 snapshot; compared with the recorded expectation" and lower the claim.
- Another ticket's push to the shared UAT items is the most common hidden change: read every config backup between T0 and T1 before claiming "no change".
- One passing run proves little because model output is not deterministic; use rates for both T0 and T1.
- Write all times with their zone; the object timestamp and the job time are different clocks.

For a plain not-reproducible report (no earlier pass), the proof is the N of N repeat counts on the deployed build (for example 5 of 5 or 10 of 10), the build compared, and our own UAT job id, recorded in the case.

The allowed and the forbidden sentences:

| Allowed | Not allowed |
|---|---|
| "The build, profile, feature configs and input are identical between T0 and T1; the repeat counts are ...; the remaining differences are outside our controlled inputs" | "It is not our change" with an empty row |
| "Not caused by a change in our code or configuration" | "The model is wrong" or "the provider is at fault" without confirmation |
| "Cannot reproduce on this build: N of N repeats return the expected value" | "Cannot reproduce" with one run |

## 7. Buckets and tracks mapped

The case tool validates two lists separately. Ten bucket values and three tracks:

| Tool value (`root_cause`) | Agent table row | Track it normally goes with | Evidence that must exist first | Fix lives in |
|---|---|---|---|---|
| `config` | config | `accuracy` | Reproduced on the deployed config; crop and page size seen in the trace; a controlled A/B improves the field | Bundled profile or feature config |
| `prompt` | config (hint wording) | `accuracy` | The same, with wording as the lever | The profile's hints or prompt |
| `crop_region` | config (crop bands) | `accuracy` | The same, with a crop or DPI as the lever | The profile's regions |
| `postprocess` | postprocess | `accuracy` | Raw lane output right, only the format differs; a deterministic rule fixes every document checked | `postprocess_rules` |
| `code` | code | `defect` or `accuracy` | The step ran and the result is wrong; a failing unit test on the base branch | Python plus a unit test |
| `code` with contract track | code (contract) | `contract` | Value right, shape or type wrong for the consumer; stored record and API response compared | API boundary behind a per-form feature-config key |
| `data_gt` | data_gt | none (a ground-truth or BU decision) | The original differs from the reporter's copy, does not show the field, or the ground truth is wrong | Ground truth, or a BU decision |
| `model` | model, infra | none (not this workflow) | Fails on identical inputs on the deployed build and on a pinned local run, or a probe shows the model cannot read it | An owner ticket |
| `infra` | model, infra | none (not this workflow) | A change in timeouts, provider, cached config or build skew, shown by events or the proof matrix | The platform owner |
| `not_reproducible` | not in the table | decided case by case | N of N repeats on the deployed build return the expected value | Nothing; close with our own job id |
| `unknown` | not in the table | decided case by case | A written list of what was checked and what was proven | A human decision |

Tracks:

| Track | What the report is | First proof | After the proof |
|---|---|---|---|
| `accuracy` | A value is wrong and config or rules might fix it | Reproduce on the deployed config with the original bytes at the production page size | Levers cheapest first: hint, postprocess, crop or DPI, second lane, model or effort, code |
| `contract` | The value is right; the consumer needs another shape or type | Compare the stored record with the API response | Two or three design options with blast radius; shape at the API boundary; consumer-facing choices asked and recorded |
| `defect` | A deterministic code fault | A failing unit test on the base branch | Fix, one end-to-end run, a small regression sample |

Notes:
- There is no `contract` bucket: a contract problem is root cause `code` with track `contract`.
- A missing track is read as `accuracy`.
- The only track-specific check of the case tool is that a contract case with the decisions step marked done must hold at least one recorded decision.
- Model and infra findings leave the workflow: the output is a record and a hand-off.
- `prompt` and `crop_region` are more exact labels than `config`; use `config` when the lever is a general profile or feature-config item.

## 8. Quick decision table

| Question | Answer |
|---|---|
| The report has no job id. What now? | Ask with the intake form; do not start analysing a guess |
| The trace tool prints "not found" in DEV | Try UAT and production; if none, rerun the document on UAT and use the new id |
| The reporter's screenshot looks clear but the service's value is wrong | Compare the original with the screenshot by hash and size first |
| May I write a bucket after reading the trace only? | Only as a hypothesis; the label needs its evidence |
| One repeat passes. Can I close as not reproducible? | No; N of N repeats, the build, and our own job id |
| The job is `done` with null fields and no error | Look for the `[V3] ... FAILED` line and error model-call events; then the stored result |
| Two latency numbers differ by 40 percent | Compare the execution contract first; write "not comparable" if it differs |
| The cause is the model or the provider | Record it and hand it off; do not write that they are at fault without confirmation |
| May I paste a log excerpt into a ticket? | Counts, event names, field names; no real lines, no values |
| May I move the Jira status after a good trace? | No; a trace is not an approval, and a status change needs the user's confirmation |
| The user is away and a consumer-facing choice is open | Take the safer default, mark it `default`, list it |

## 9. What this page could not verify

- The decision flow is series guidance. The repository has the Phase 0 steps and the scenario templates, not this diagram.
- Whether the production login is read-only at the cloud level was not verified; the profile text states the rule.
- No triage time-box exists in the repository; none is given here except the ILLUSTRATIVE targets of page 4.
- The scenario templates are local and git-ignored in the project; a team that does not have them cannot check section 6 against its own copy.

---

Related: [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Event and Field Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
