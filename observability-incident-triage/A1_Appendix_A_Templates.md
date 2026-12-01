# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write the first message to a reporter, keep a triage log, check that the four first artifacts exist, write down a root-cause claim, compare two latency numbers, close a report as not reproducible or write a triage report. Fill every `<placeholder>`. Never invent a value: a count that a script printed is marked `[MEASURED]`, a rule that comes from the BU Bugfix agent, the shared instructions or a scenario template is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a statement we could not verify is `[HYPOTHESIS]`, and an invented example is `[ILLUSTRATIVE]`. All seven templates are guidance of this series, except where a line carries the repository tag: the repository has its own case record, hand-off note and scenario templates in the project's case templates folder, and these templates are built to sit beside them, not to replace them. Never put document values, job ids, ticket ids, account ids, log group, table or bucket names, or host names into a filled template that leaves your machine. Counts, hashes, field names, event names and aliases such as `job-A` are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count, a size or a hash that a script or a tool printed, copied with the command that printed it | The person who ran the command |
| `[REPOSITORY RULE]` | A rule written in the agent file, the shared instructions or a scenario template; copy it, do not edit it | Copy from [[Appendix E: Triage Decision Rules]] |
| `[GUIDANCE]` | Our advice in this series; a team may change it | The owner of the report |
| `[HYPOTHESIS]` | A statement we did not verify, with the check that would settle it | Leave the marker until the check is done |
| `[ILLUSTRATIVE]` | An invented value that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one report: the reporter intake form (1) is sent first, the triage log (2) is opened when the first reply arrives, the evidence checklist (3) is worked through before any classification, the root-cause note (4) is written when a bucket is proposed, the latency comparison record (5) is used only if the report is about speed, the non-reproduction note (6) closes a report that does not reproduce, and the triage report skeleton (7) is the one document an auditor or a director reads.

Keep filled templates next to the case record, which is local and git-ignored. Do not paste them into a shared prompt or a public page.

## 1. Reporter intake form

What BU sends with a report. It is a message, not a ticket field: short enough to answer in one reply. `[GUIDANCE]` (page 4 lists the same six questions). Send it as the first reply whenever one of these items is missing.

```markdown
Subject: Report intake for <short description, no values>

Please answer each line. If you do not know, write "unknown"; do not guess.

1. Job id: <copied from the response of the call, not retyped>
   (In the response of the submit call the id is the "uuid" inside "data". If you have
   several jobs, list each with a short label: <label>: <id>)
2. Environment: dev | uat | prod | unknown
3. Time of the call, with the time zone: <date, time, zone>
4. Document type you sent (the documentType value): <text>
5. What the API answered when you asked for the result: pending | completed | error | "job not found" | not asked
6. Which field looks wrong: <field name only>
7. What you expected: <sent through the private channel agreed with the engineer, not in this thread>
8. The original file, as you sent it: <attached | cannot attach, only a screenshot>
   Please do not crop, resize or re-save it. If you only have a screenshot, say so.
9. Does the same file fail again? yes | no | not tried     How often: <n of m>
10. One document or many? <one | several | a whole batch>
11. Has anything changed on your side since the last good run (file source, scanner, channel, country, document type)? yes | no | unknown. If yes: <what>
12. Is something waiting for this answer? <what and by when, or "no">
```

Reply when the job id is missing `[GUIDANCE]`:

```markdown
Thank you. We cannot start without the job id of the call that gave the wrong result.
Please copy it from the response of that call, and tell us the environment and the time.
If you no longer have it, please send the original file and tell us when you sent it:
we will run it again and use the new job. A screenshot alone is not enough, because the
service may have received a different image.
```

Notes:
- Line 7 exists because values do not belong in the thread; the engineer opens a private record.
- Line 8 exists because the stored original, not the reporter's copy, is the input (Case AW).
- Lines 1 to 3 are the three that decide whether a trace can be found (Cases H, AX).
- The form asks for no screenshot of the result; a screenshot carries values.

## 2. Triage log

One per report, started when the first reply arrives, kept in the case's evidence or hand-off note. It answers "what did we do, in which order, and what came out" without any value. `[GUIDANCE]`

```markdown
# Triage log: <case label>, <form or area>

Opened by: <name>     Opened: <date, time, zone>     Environment: <dev | uat | prod | unknown>
Job id(s) in the case record: yes | no     Reporter's copy kept as <file name>_bu_copy: yes | no | none

| Time (zone) | Action | Command or source | Result (counts, names, hashes only) | Artifact (file name) | Next |
|---|---|---|---|---|---|
| <t> | Job id and environment recorded | case record | <environment> | | trace |
| <t> | Trace saved | `trace_job.py --env <e> --job <id> --ticket <T> --result [--label <l>]` | events <n> [MEASURED]; markers: segmenter page <n>, merge <n>, validation <n>, pipeline <n>, secondary <n>, errors <n>; fields <n>, non-null <n> | <events file> | original |
| <t> | Trace not found | the same | exit code 2, "[NOT FOUND]" | | other environment |
| <t> | Original fetched | read-only list and copy | file <name>, size <n> bytes, SHA-256 <hash>, extension <ext> | <file in the data folder> | compare |
| <t> | Compared with the reporter's copy | hash and dimensions | same, or different: <size, dimensions, re-encoded?> | | classify |
| <t> | Config snapshot | `config_snapshot.py backup --env <e> --ticket <T> --filter <country>#<form> --label before` | items <n> per table [MEASURED] | <backup folder> | classify |
| <t> | Trace read | the events file | page size <w>x<h>, crops <n>, retries <n>, waits <values in s>, failed segments <n> | | bucket |
| <t> | Reproduced | <how> | <n> of <n> repeats [MEASURED] | <file> | |
| <t> | Bucket and track | `case.py update <T> --root-cause <b> --track <t>` | <bucket>, <track> | | decision |

## Questions sent to the reporter
| Time | Question (no values) | Answer received |
|---|---|---|
| <t> | <question> | <yes/no, when> |

## Open items
- <what is missing, who owns it>
```

Notes:
- One row per action, in time order, with the zone written. The object time and the job time are different clocks `[REPOSITORY RULE]` (parity proof template).
- Use `--label` per job when a ticket has several jobs, or the second events file overwrites the first `[REPOSITORY RULE]`.
- "Trace not found" is a row, not a conclusion: try the other environments before writing anything about expiry.

## 3. Evidence checklist

Work through it before any bucket is written. Every line is a read-only step except the last block. `[GUIDANCE]` built on the four first artifacts (page 2) and the Phase 0 steps `[REPOSITORY RULE]`.

```markdown
# Evidence checklist: <case label>

## The four first artifacts
- [ ] 1 Trace of one job id saved: <events file>, events <n>, environment <e>, saved on <date> (the day the report arrived: yes | no)
- [ ] 2 Original saved and hashed: <file>, size <n>, SHA-256 <hash>, extension <ext>
      matches the reporter's copy by hash: yes | no | no copy;  by dimensions: yes | no | no copy
      shows the reported field: yes | no | not checked
- [ ] 3 Deployed config snapshot: <folder>, items <n> per table, build compared: <commit or image tag> | not known
- [ ] 4 Stored result read: counts only, fields <n>, non-null <n>, HIGH <n>, LOW <n>, step errors present: yes | no

## Read the trace (tick when read, write the count)
- [ ] Environment and features: <environment>, <features>, channel <c>, profile ids <ids>
- [ ] Queue wait: <seconds>     Worker wall time: <seconds>     Pipeline time: <seconds>
- [ ] Segmenter page size: <w>x<h> (expected <w>x<h>)     Fallback or dpi-halving line present: yes | no
- [ ] Segments failed (`[V3] ... FAILED` lines): <n>     Model-call events with status error: <n>
- [ ] Retry events: <n>     Largest semaphore wait: <seconds>     Largest rate-limit wait: <seconds>
- [ ] Merge: scoped fields <n>, delivered by Lane B <n>
- [ ] Validator: lane field count <n>, expected about <n>; truncation text seen: yes | no
- [ ] Review images: expected <n>, made <n>
- [ ] Pipeline completed with failed steps: <n>
- [ ] Worker retry number above 0, recovery lines, or a stale result status: yes | no

## Not done (write why)
- [ ] <artifact or step> not done because <reason>

## Writes (none are part of triage)
- [ ] No push, deploy, database write, ticket comment, status change or mail was made during this triage
```

Notes:
- An unticked line is an honest answer; a missing line is not.
- A segment can fail while the job ends `done` with null fields; the lane field count is only a hint, because it stays full when contract-model normalisation is on (page 5).
- The stored result holds values: the checklist records counts, never the file.

## 4. Root-cause note

One per claim. A bucket is a claim; this is where it meets its evidence. `[GUIDANCE]` with the lists `[REPOSITORY RULE]` (`root_cause`: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`; `track`: `accuracy`, `contract`, `defect`).

```markdown
# Root-cause note: <case label>

Written by: <name>     Date: <date>     Status: HYPOTHESIS | SUPPORTED | PROVEN | UNKNOWN

## Claim
- Bucket: <one of the ten values>     Track: <accuracy | contract | defect | none (model or infra: hand off)>
- One sentence, no values: <where the cause lives>

## Evidence for (artifact and what it shows, counts only)
1. <artifact: what it shows>
2. <artifact: what it shows>

## Evidence against, and what else it could be
| Alternative bucket | Why it is not ruled out or is ruled out | Evidence |
|---|---|---|
| <bucket> | <reason> | <artifact> |

## Proof still needed before the label is final
- <for config, prompt, crop_region: a controlled A/B on a frozen set>
- <for postprocess: raw lane output right, a deterministic rule fixes every document checked>
- <for code: a failing unit test on the base branch>
- <for data_gt: the original differs, does not show the field, or the ground truth is wrong>
- <for model or infra: identical inputs on the deployed build and on a pinned local run, or the proof matrix>
- <for not_reproducible: N of N repeats on the deployed build and our own job id>

## Reproduction
- Original bytes at the production page size on the deployed config: <n> of <n> repeats show the reported value [MEASURED]
- Failing unit test (defect only): <test name>

## Not checked
- <list>

## Decision (the user decides consumer- or BU-facing choices)
- <decision, who, when, decided_by user | default>
```

Notes:
- If no bucket survives, write `unknown` and the full "Not checked" list; that is a valid outcome (Case AO).
- A contract problem is root cause `code` with track `contract`; there is no contract bucket (page 6).
- Wording: never write "the model is wrong" or "the provider is at fault" unless confirmed `[REPOSITORY RULE]`.

## 5. Latency comparison record

Use it before any sentence that compares two durations. `[GUIDANCE]`; the identity items and the verdict words come from the workbench's comparability check `[REPOSITORY RULE]` (page 7).

```markdown
# Latency comparison: <label>

Prepared by: <name>     Date: <date>     Question: <what is claimed, e.g. "candidate is faster">

## Identity (six items, from both runs)
| Item | Baseline | Candidate | Equal? |
|---|---|---|---|
| Form | <name> | <name> | yes, no or missing |
| Dataset release | <id> | <id> | |
| Evaluation hash | <hash> | <hash> | |
| Document-set hash | <hash> | <hash> | |
| Field-policy hash | <hash> | <hash> | |
| Execution-contract hash | <hash> | <hash> | |

## Execution contract (write every value; a missing value is "missing", never "equal")
| Setting | Baseline | Candidate |
|---|---|---|
| Documents in flight (document concurrency) | <n> | <n> |
| Primary and validator parallelism | <value> | <value> |
| Request timeout, seconds | <n> | <n> |
| Maximum retries | <n> | <n> |
| Provider route | <value> | <value> |
| Reasoning effort | <value> | <value> |
| Image detail, temperature | <value> | <value> |
| Same session, interleaved | yes or no | yes or no |

## Numbers
| | Baseline | Candidate |
|---|---|---|
| Documents timed (n) | <n> | <n> |
| Mean seconds (`latency.total.mean_s`) | <s> | <s> |
| p95 seconds, nearest rank (`latency.total.p95_s`) | <s> | <s> |
| Retried documents and retry total | <n>, <n> | <n>, <n> |
| Failed documents | <n> | <n> |

Warning if n is below 20: the p95 is the maximum or close to it. With n = 5 it is the maximum.

## Verdict
- PASS | NOT_COMPARABLE (differing item: <item>) | UNAVAILABLE (missing: <item>)
- Delta (only for PASS): <percent> against the gate of +25 percent on p95 and 5 percent retry rate
- What may be written: <delta with the contract beside it | "not comparable" and the differing item | "cannot compare: the contract was not recorded">
- Load evidence only (concurrency above one): yes | no
- Local or production: <a local number is a local number>

## Next step
- <rerun at equal concurrency in the same session | record the contract | accept as load evidence>
```

Notes:
- The gates and the n = 5 trap are explained on page 7; the repository documents the p95 and retry gates in the workspace gate text.
- A production latency from events is per stage; the time the caller waited is not logged by the service.

## 6. Non-reproduction note

Closes a report that does not reproduce. The proof is the count, not the opinion. `[REPOSITORY RULE]` for the repeats, the build and our own job id (scenario template for a not-reproducible case); the layout is `[GUIDANCE]`.

```markdown
# Non-reproduction note: <case label>

Written by: <name>     Date: <date, zone>     Environment: <dev | uat | prod>

## What was reported
- Field: <name>     Expected: <kept in the private record>     Original job: found | not found | expired

## What was run
- Input: the stored original, bytes unchanged, SHA-256 <hash>, matches the reporter's copy: yes | no | no copy
- Build and config: <commit or image tag>, config snapshot <folder>, compared with the earlier pass: identical | different: <what>
- Page size in the trace: <w>x<h>
- Repeats: <n> of <n> return the expected value [MEASURED]. Counts: exact <n>, wrong <n>, blank <n>, HIGH <n>, LOW <n>
- Our own job id on the UAT API: <id> (private record only)

## The proof matrix (only if an earlier pass exists)
| # | Dimension | Earlier pass | Now | Identical? |
|---|---|---|---|---|
| 1 | Code build | | | |
| 2 | Bundled profile | | | |
| 3 | Feature configs | | | |
| 4 | App config | | | |
| 5 | Input document | | | |
| 6 | Request shape | | | |
| 7 | Models actually called | | | |
| 8 | Execution health | | | |
| 9 | Determinism: UAT repeats <n>, pinned local runs <n> | | | |
| 10 | Provider or platform | <answer, link or ticket, or "not answered"> | | |

Verdict row (Appendix E): <row> => bucket <not_reproducible | infra | model | config or code | data_gt>

## What this does and does not say
- Says: <what was compared and the result>
- Does not say: <what was not checked, what is outside our controlled inputs>
- Wording used: "not caused by a change in our code or configuration" | "cannot reproduce on <build>: n of n". Not used: "the model is wrong", "the provider is at fault".

## If it may come back
- <flaky behaviour: say so, keep the fingerprint of this pass: build, config backup names, input hash, our job id, repeat counts, date>

## Open items
- <asked of the platform or provider side, reporter retest requested, etc.>
```

Notes:
- The minimums for the determinism row are at least 10 UAT repeats and at least 5 pinned local runs `[REPOSITORY RULE]`; for a plain not-reproducible report the scenario template gives 5 of 5 or 10 of 10 as examples.
- Taking the fingerprint at every UAT pass is what makes the matrix possible later; without it the claim is weaker and the note says so.
- No push, restore or deploy during the proof: it destroys the evidence `[REPOSITORY RULE]`.

## 7. Triage report skeleton

The one document an auditor or a director reads. It holds no value, no real id and no real log line. Use aliases (`job-A`). The demo's masked report prints the same shape (page 9). `[GUIDANCE]`

```markdown
# Triage report: <alias of the case>

Date: <date>     Written by: <name>     Status: DRAFT | FINAL
One-line answer: <bucket and track, or "unknown", or "not reproducible", or "waiting for the reporter">

## 1. The report
- Reported: <date, who by role, field name, what was expected (named, not valued)>
- Environment: <e>     Aliases: job-A (<label>), job-B (<label>)

## 2. The four first artifacts
| Artifact | Done (yes or no) | Where (file name) | Counts or hash |
|---|---|---|---|
| Trace | <yes or no> | <events file> | events <n> |
| Original with hash | <yes or no> | <file> | SHA-256 <hash>, size <n> |
| Deployed config snapshot | <yes or no> | <folder> | items <n> |
| Stored result | <yes or no> | <scratch file name, not attached> | fields <n>, non-null <n> |

## 3. What the trace showed (counts and names)
| Question | Answer |
|---|---|
| Did the job run, and where? | <yes, environment> |
| Queue wait, worker time, pipeline time | <s>, <s>, <s> |
| Page size against expected | <w>x<h> against <w>x<h> |
| Failed segments, model-call errors, retries | <n>, <n>, <n> |
| Merge: scoped, delivered | <n>, <n> |
| HIGH and LOW totals | <n>, <n> |
| Anything that fired outside the normal pattern | <event names or "none"> |

## 4. Hypotheses and their evidence
| Hypothesis | Bucket if true | Evidence | Still needed |
|---|---|---|---|
| <statement> | <bucket> | <artifact: count> | <proof> |

## 5. Conclusion
- Bucket: <b>     Track: <t>     Confidence in the label: HYPOTHESIS | SUPPORTED | PROVEN
- Reproduction: <n> of <n> on the deployed build | failing test <name> | not done: <why>

## 6. What was not done, and what we ask
- Not done: <artifact, reason>
- Asked of the reporter: <questions, no values>
- Asked of the platform or provider side: <questions, reference>

## 7. Decision and next step
- Decision: <who, when, what; a no-ship result is a decision>
- Next step: <owner, action>
- Writes made during triage: none

## 8. Statement of limits
- No document value, real job id or real log line is in this report.
- This report is not an approval of any environment.
```

Notes:
- The report is complete when section 6 says what is missing; an empty section 6 is a claim that nothing is missing.
- Write the conclusion last. Everything above it can be written before anyone has a theory.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
