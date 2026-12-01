# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to plan a model change, record a validator screening, fill the four-axis scorecard, write the decision of a model change, write the rollback note before a deploy, or record the execution contract that makes two latency numbers comparable. Fill every `<placeholder>`. Never invent a value: a count that a script or a log printed is marked `[MEASURED]`, a rule that comes from the repository (agent files, guides, code) is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a figure copied from a project note is `[RECORDED]`, an invented example is `[ILLUSTRATIVE]` and a statement we could not verify is `[HYPOTHESIS]`. The repository has its own case record, hand-off note and release templates in the project's case and deployment template folders; these templates sit beside them and do not replace them. Models are written as class labels (Model class A, B, D, J ...); the real names are only in [[Appendix D: Model Role and Setting Catalogue]]. Never put document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs into a filled template that leaves your machine. Counts, hashes, field names, event names and run labels are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count, time or hash that a script, a log or a run printed, copied with the command or run label that produced it | The person who ran it |
| `[REPOSITORY RULE]` | A rule written in the repository; copy it, do not edit it | Copy from [[Appendix E: Model Decision and Gate Rules]] |
| `[GUIDANCE]` | Our advice in this series; a team may change it | The owner of the change |
| `[RECORDED]` | A figure from a project note, with its date; not recomputed | Copy with the date |
| `[HYPOTHESIS]` | A statement we did not verify, with the check that would settle it | Leave the marker until the check is done |
| `[ILLUSTRATIVE]` | An invented value that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one change: the model change plan (1) is written first, before any run; the screening record (2) is filled for each candidate on the cheap rung; the scorecard (3) is filled for the full arms; the decision record (4) is written after the gates are read; the rollback note (5) is written before the deploy and not after; the execution-contract record (6) is filled whenever two latency numbers are put side by side.

Keep filled templates next to the case record, which is local and git-ignored. Do not paste them into a shared prompt or a public page. A missing value is written `not recorded`, never `0` and never blank.

## 1. Model change plan

One per change, written before any run. It is the model counterpart of the bug-fix plan; if the change is a bug fix, the case plan holds the same facts and this template is its model section. `[GUIDANCE]` with the gate list `[REPOSITORY RULE]`.

```markdown
# Model change plan: <short label, no ids>

Owner: <name>     Written: <date>     Status: DRAFT | APPROVED by <name> on <date>
Role: primary | secondary (Lane B) | validator | secondary validator | bbox detection | classification
Form(s) or profile(s): <names>     Environments in scope: <dev | uat | prod>

## Why this lever
- Problem in one sentence, no values: <what the consumer or the reviewer sees>
- Evidence that the cause is reader quality and not format, comparison or scoring: <artifact, count>
- Cheaper levers already tried (hint, postprocess, crop, second lane): <list with results>   [GUIDANCE: a model change moves everything at once]

## What changes
| Item | Before | After | Where it is set (key chain, Appendix D) |
|---|---|---|---|
| Model class | <class> | <class> | <key> |
| Effort | <low | medium | high | not sent> | <...> | <key> |
| Temperature | <value> | <value> | <key> |
| Other (image detail, budget, prompt) | <...> | <...> | <key> |
Copies to change: git profile <yes/no>, git feature-config items <yes/no>, deployed profile item <yes/no>, deployed feature-config items <yes/no>, classification profile item <yes/no>.
Code change needed (new family prefix, budget, retry rule)? yes | no   If yes: <what, owner, test>

## Path check before the first run   [GUIDANCE]
- Family the new name routes to: reasoning | gemini | default (gpt4)   How checked: <rule run on the name | unit test | call event>
- Effort: sent | ignored | not settable for this family or service     Proof: <probe of reasoning tokens | call event | not proven>
- Budget for the effort: <tokens>     Truncation seen in a small run: yes | no
- Roles affected by the same routing change (box drawing, classification): <list, checked yes/no>
- Image input: reaches the model through the production path: yes | no | not proven   How: <direct call>

## Evidence plan
- Dataset version(s): <ids and hashes, newest frozen, not "latest">     BU-case pass: auto | off (reason)
- Rungs: validator-only screening <yes/no>, offline pairing <yes/no>, full arms <yes/no>, DEV jobs <yes/no>, UAT repeats <yes/no>
- Staged repeats [REPOSITORY RULE]: 1 baseline + 1 candidate first (same session, interleaved); extra 2 + 2 only after an audited improvement.
- Served-model proof: <call events in the arm window | model check verdict | asserted with reason>
- Minimum primary fields per document (block the arm below it): <n>

## Gates (against the WORST baseline run)  [REPOSITORY RULE]
target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents.
Definitions this plan adds (the repository leaves them open):
- Retry rate = <retries / calls | retries / documents>
- p95 method = <nearest rank | other>, reported with n
- Failed document = <definition>
- Cost gate = <none | owner limit and unit>     Stability report = <flipping cells per repeat pair>
- Noise band = <spread of the baseline repeats, how computed>

## Execution contract (fill section 6)  record id: <label>

## Cost
- Calls per document, derived: extraction <n> + Lane B <n> + validators <n> + secondary validators <n> + bbox <n> = <n>   [ILLUSTRATIVE until counted from events]
- Price used: <input / output per 1M, as recorded on <date>> | not recorded for <class>

## Rollback (fill section 5 before approval)  rollback note id: <label>

## Decisions needed from the owner
- <consumer- or BU-facing choice>: <options>     Default if unavailable: <safer option>

## Approver and date: <name>, <date>
```

Notes:
- The path check exists because an unknown family takes the default path without a warning (Case AY) and some services cannot set the effort at all (Case CP).
- The minimum primary-field count exists because a failed primary can be hidden by the other lane (Case CQ).
- The retry-rate line exists because the gate text does not say whether it is per call or per document.
- A plan without the rollback section is not approved `[GUIDANCE]`.

## 2. Screening record (validator-only or role-only)

One per screening campaign: the cheap rung, one role, frozen documents, no full pipeline. `[GUIDANCE]`; the method is the recorded practice of the validator study, whose scripts were scratch files, so the record carries what the scripts did.

```markdown
# Screening record: <label>

Run by: <name>     Date(s): <dates>     Role screened: <validator | primary | other>
Documents: <n> from <dataset versions and hashes>     Fields scored: <list or class>     Cells per repeat: <n> [MEASURED]
Reference: primary accuracy on the same cells <value> [MEASURED]; baseline validator <value> [MEASURED]
Comparator: canonical     Ground truth: frozen, not edited
Call path: the production call (same bundle, same service class), no primary, no confidence step: yes | no
Setup: document concurrency <n>; proxy shared: yes | no; same time window for all candidates: yes | no

| Candidate (class) | Family path | Effort sent (proof) | Repeats | Accuracy | Blank-field accuracy | Cells that flip between repeats | Retries | Time per document (setup) | Truncations | Price as recorded |
|---|---|---|---|---|---|---|---|---|---|---|
| <class> | <reasoning | gemini | gpt4> | <low | n/a | not proven> | <n> | <%> | <%> | <n of cells> | <n> | <s, rough> | <n> | <in / out, date | not recorded> |

Pairwise (candidate right and baseline wrong, against the reverse), cells: <class>: <n> against <n>
Effort screening (if a reasoning model): accuracy at low <value>, at medium <value>, rule applied: <recorded rule or owner decision>

## Reading
- Best candidate on accuracy: <class>     On stability: <class>     On blank fields: <class>
- Candidates removed for retries or time, not accuracy: <list and why>
- Self-check: all candidates went down the intended call path: yes | no (list the exceptions)   [GUIDANCE]
- Not compared: <what and why>

## Next rung
- Candidates for offline pairing: <list>     Candidates dropped: <list with reason>
```

Notes:
- The table has no "winner" column: a screening ranks noise as well as accuracy (Case CN), so read stability and retries with accuracy.
- "Effort sent (proof)" is a column, because screening runs labelled low once ran at the default (Case AY).
- Time per document under shared load is rough; label it as such and do not move it into the scorecard `[GUIDANCE]`.
- The offline pairing (next rung) is computed by pairing saved outputs; the committed analysis counts four cells and derives rescue rates, shared-error Jaccard and phi `[REPOSITORY RULE]`.

## 3. Four-axis scorecard

One per candidate per arm set. It is the table of page 2 with the evidence beside each number. `[GUIDANCE]` with the gate list `[REPOSITORY RULE]`.

```markdown
# Scorecard: <change label>

Prepared by: <name>     Date: <date>     Arms: baseline <n> runs, candidate <n> runs, same window: yes | no
Served-model proof: baseline <how>, candidate <how>     Effort proof: yes | no | not applicable
Minimum primary fields per document met in every run: yes | no     Failed documents: baseline <n>, candidate <n>

| Axis | Metric (repository key where one exists) | Baseline, worst run | Candidate, worst run | Candidate, all runs | Gate | Verdict |
|---|---|---|---|---|---|---|
| Accuracy | canonical accuracy (`quality.primary_canonical_micro` / `quality.validator_canonical_micro`) | <v> | <v> | <v, v, v> | not lower | pass | fail | not recorded |
| Accuracy | HIGH coverage | <v> | <v> | <...> | drop at most 2 points | |
| Accuracy | HIGH precision | <v> | <v> | <...> | not lower | |
| Accuracy | escaped HIGH-wrong (cells) | <n> | <n> | <...> | not higher | |
| Accuracy | LOW rate (with the LOW count) | <v> (<n>) | <v> (<n>) | <...> | report | |
| Accuracy | LOW: primary right and validator wrong / both wrong / validator right and primary wrong | <n / n / n> | <n / n / n> | <...> | report | |
| Accuracy | blank false positives | <n> | <n> | <...> | not higher | |
| Accuracy | target recall | <v> | <v> | <...> | not lost | |
| Stability | cells that flip between repeats (same arm) | <n of cells> | <n of cells> | <...> | report; collateral within baseline noise | |
| Stability | per-document list of target fields that got worse | <list or none> | | | listed before PASS | |
| Latency | mean per document (`latency.total.mean_s`) | <s> | <s> | <...> | report | |
| Latency | p95 (`latency.total.p95_s`), n = <n>, method <nearest rank> | <s> | <s> | <...> | at most +25 percent | |
| Latency | validator time mean / p95 | <s / s> | <s / s> | <...> | report | |
| Latency | retries (`reliability.retry_total`) and retry rate (definition in the plan) | <n, v> | <n, v> | <...> | rate at most 5 percent | |
| Cost | calls per document (counted from events) | <n> | <n> | <...> | none in the repository | owner decision |
| Cost | price used, with date and source | <in / out, date> | <in / out, date> | | none | not recorded | |
| Cost | cost per document | ILLUSTRATIVE <v> | ILLUSTRATIVE <v> | | none | owner decision |
| BU cases | confirmed fields of promoted cases (`--bu-cases auto`) | <n worse> | <n worse> | | none worse | |

Execution contract identical for the latency rows: yes | NOT_COMPARABLE | UNAVAILABLE   (record id from section 6)
Latency window: baseline and candidate interleaved in <window>: yes | no   Latency is harness only: yes

## Named regressions (every document or field that got worse, even when the aggregate improved)
| Document label | Field | Before | After | Cause hypothesis | Decision |
|---|---|---|---|---|---|
| <label> | <field name only> | <state> | <state> | <HYPOTHESIS> | <accepted by <name> | fix | open> |

## Gates summary
Passed: <list>     Failed: <list>     Not measured: <list, for example cost, production latency>
```

Notes:
- The "worst run" columns come from the rule that gates are judged against the worst baseline run `[REPOSITORY RULE]`. For the candidate, the worst run is also the honest one.
- A missing value is `not recorded`; the cost rows stay empty of dollar figures unless you wrote down the price and its date.
- Every figure here is on these forms, this data, at that time; the scorecard is not a ranking of models.
- The per-document list is mandatory before a PASS (Case AG), and the blank-field row exists because of Case CO.

## 4. Decision record

One per model change, written after the gates are read. It records who decided what on which evidence. `[GUIDANCE]`; consumer- or BU-facing choices are asked of the user and recorded `[REPOSITORY RULE]`.

```markdown
# Decision record: <change label>

Date: <date>     Written by: <name>     Decided by: user | owner <name> | default (safer option, open item)
Outcome: ADOPT | REJECT | STOP (no further lever) | ADOPT WITH TRADE-OFF | DEFER

## Evidence (counts, run ids, dates; no adjectives without proof)
1. Scorecard: <label>, runs <ids>, window <date, time zone>
2. Served-model proof: <verdict or log evidence>
3. Staged repeats: first pass <result>; extra repeats run: yes | no (reason)
4. Gates: passed <list>; failed <list>; not measured <list>
5. BU-case pass: <n cases, n confirmed fields worse>

## Trade-offs accepted (each with a name and a date)
| Trade-off | Size (counts) | Accepted by | Date | Written into the change description: yes | no |
|---|---|---|---|---|
| <for example p95 above the gate> | <value> | <name> | <date> | |

## Consumer- or BU-facing effects
- <field, what changes for the consumer, who was asked, answer>

## What this decision is not
- Not approval for DEV, UAT or production: <release procedure still applies>
- Not a ranking of models; it holds on <forms>, <dataset versions>, as of <date>
- Not measured: <cost per document, production latency, ...>

## Next steps
- <deploy order, owner, date>     Rollback note: <label>
- Open items: <list>
```

Notes:
- "Decided by" has a `default` value because the shared instructions say to take the safer default when the user is unavailable and to list it as an open item.
- Banned without proof in reports: "model drift", "flaky", "proven", "verified", "no regression" `[REPOSITORY RULE]`.
- A rejected candidate is a finished decision. Record it, with the first-pass numbers; it saves the next person the arm (Case CP, Case CV).

## 5. Rollback note

Written before the deploy. A model change is a configuration change, so the rollback is a configuration restore through the release procedure; see the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises". `[GUIDANCE]` built on the release agent's rules `[REPOSITORY RULE]`.

```markdown
# Rollback note: <change label>

Written by: <name>     Date: <date>     Approved by: <name>
Environment(s): <dev | uat | prod>     Role(s) and key(s) changed: <list>

## What goes back
| Item | Old value | Where it lives | New value |
|---|---|---|---|
| <model class, effort, temperature> | <old> | <git profile | git feature-config item | deployed profile item | deployed feature-config item | classification profile item> | <new> |

## Backup
- Pre-push backup taken before the first push, pinned once: yes | no   Hash: <sha256 of the backup>
- Read-back diff after the push compares item keys, not values: yes | no

## Order
- Change order: code, then profile, then feature configs   [REPOSITORY RULE]
- Rollback order: <config restore first; code redeploy only if the code change is the cause>
- Who runs the push and the restore: the user, in their own terminal   Dry run of the restore reviewed: yes | no

## Triggers  [REPOSITORY RULE]
- Verification failed; a regression against the baseline on a confirmed field; a new error pattern; failed jobs.
- Series guidance: p95 above the plan's gate for <n> consecutive checks; the served model differs from the planned one.

## How we will know the old model is back   [GUIDANCE]
- JP: the call event shows the old model, role and effort in the log window: <how checked>
- eKYC: the config is read once per warm container, so force fresh containers, then run the model check; MODEL_CONFIRMED for the old model
- Classification: the profile is read per job; re-run the watch documents <n> times

## Post-check on the same documents  [REPOSITORY RULE, release agent]
- Label `post`; stable-correct cells that moved: <n>; confirmed-field flips re-sent twice before any rollback talk: yes | no

## What rollback does not undo
- Output already stored for jobs run under the new model: <how handled, owner decision>
- Anything the consumer already accepted: <who is told>

## Decision to roll back belongs to: <name>     Time-box: none documented; <ILLUSTRATIVE> <n> minutes
```

Notes:
- The backup is pinned once; a second backup after a half-push would capture the half-pushed state `[REPOSITORY RULE]`.
- A profile copied wholesale once dropped a production-only effort key; diff the item keys before you push `[RECORDED]`.
- The eKYC row exists because a deployed version is not the served model (Case Q).

## 6. Execution-contract record

Use it before any sentence that compares two durations, and before any "faster" or "slower". `[GUIDANCE]`; the runner keys and the verdict words are `[REPOSITORY RULE]`.

```markdown
# Execution-contract record: <label>

Prepared by: <name>     Date: <date>     Question: <what is claimed, e.g. "candidate p95 is within +25 percent">

## The eight documented items, per run
| Item | Baseline | Candidate | In the runner's four keys? | Equal? |
|---|---|---|---|---|
| Parallelism (`parallel`) | <true | false> | <...> | yes | yes, no or missing |
| Document concurrency (`document_concurrency`) | <n> | <n> | yes | |
| Request timeout (`request_timeout_s`) | <s> | <s> | yes | |
| Retries (`max_retries`; attempts in the service: total) | <n> | <n> | yes | |
| Provider route (proxy, family path) | <text> | <text> | no, record by hand | |
| Image detail | <value> | <value> | no, record by hand | |
| Temperature | <value or omitted for reasoning> | <...> | no, record by hand | |
| Reasoning effort (proof) | <value, proof> | <...> | no, record by hand | |

## The six identity items of a pair comparison
| Item | Baseline | Candidate | Check |
|---|---|---|---|
| Form | <name> | <name> | PASS | FAIL | UNAVAILABLE |
| Dataset release | <id> | <id> | |
| Evaluation hash | <hash> | <hash> | |
| Document-set hash | <hash> | <hash> | |
| Field-policy hash | <hash> | <hash> | |
| Execution-contract hash | <hash> | <hash> | |

Final status: PASS | NOT_COMPARABLE | UNAVAILABLE   (any missing item gives UNAVAILABLE; else any different item gives NOT_COMPARABLE)
Window: baseline and candidate interleaved in <window>: yes | no     Time of day and proxy load noted: <text>
Harness only, not production: yes

## Environment of the measurement
- Service defaults in force or overridden: attempts <n>, read timeout <s>, limiter <n per minute>, in-flight calls <n>   [defaults are 3, 300 s, 60, 5; deployed values not recorded in the repository]
- Harness timeout <s> differs from the service timeout: yes | no     Image bytes sent: original | re-encoded

## What may be said
- Latency comparison allowed: yes | no (reason)
- Accuracy comparison allowed: yes | no (identity items must match)
- Load evidence (concurrency above 1): <label as load evidence, not a baseline>
```

Notes:
- The code says UNAVAILABLE for a missing item and NOT_COMPARABLE for a different one, and missing wins; the guides say "not comparable" for a missing value in words. Use the code's words `[REPOSITORY RULE]`.
- The runner records four of the eight items; fill the other four by hand, because whether the pipeline identity covers them was not confirmed.
- Concurrency above the owner's cap of 3 for validator-only and matrix runs is not allowed `[RECORDED]` (Case CS).
- Do not quote a harness latency as a production number; the repository records none.

## Key points

1. Write the plan, with the gates and the rollback, before any run.
2. Record the family path and the effort proof for every candidate; screening runs once labelled low ran at the default.
3. Fill the scorecard from the worst run of each arm and list every document that got worse.
4. Write who decided what, on which evidence, with a name and a date.
5. Put the execution contract beside every latency number, and say `UNAVAILABLE` or `NOT_COMPARABLE` when it does not hold.

---

Back to [[Home]] | Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix E: Model Decision and Gate Rules]]
