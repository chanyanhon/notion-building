# Appendix F: Workshop Exercise Answer Key

Navigation: Previous: [[Appendix E: Wording and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: this appendix answers the six exercises on [[9. Workshop: Paper Exercises]]. All data (form, field, counts, days, messages) is invented and labelled SIMULATION or ILLUSTRATIVE; none of it comes from a real ticket, document or message. Model answers are one defensible answer, not the only one; where two answers are defensible the key says so. Repository rules are marked "rule"; series advice is marked "guidance". Keep this appendix away from participants until they have written their own answer. Do not copy the model texts into a real ticket: write yours from your own evidence.

---

## How to use the key

| Step | Action |
|---|---|
| 1 | Participants write first. Compare with the model answer and the marking points |
| 2 | Ask for a reason before showing the answer; the reasoning is the exercise |
| 3 | Where the key lists two answers, accept either with a reason that names the blast radius or the owner |
| 4 | Mark an answer wrong if it breaks a rule: a value in a message, an approval claim, a decision recorded under the wrong decider |

## Exercise 1: choose among design options

### Blast-radius table (model)

| Option | Shared code touched | Forms affected | Confidence step | Revert | Stored jobs |
|---|---|---|---|---|---|
| A. Key on the form, shape at the result endpoint | None new: the shaping code exists and is off without the key | Only this form | Unchanged: the pipeline keeps text | Remove the key: new jobs return text; jobs stored while the key was on keep a list | The 12 stored jobs keep text (no marker) |
| B. List type inside the pipeline | Shared schema, split step, confidence | All 3 other forms are exposed | Must learn lists; `str` of a list is not the text a validator returns | Code revert and redeploy | Stored jobs would hold lists |
| C. Normalise text in the profile | None | This form | Unchanged | Profile rollback | Text |
| D. Second field next to the old one | Schema, profile and router: new code | This form | A new field needs its own confidence | Remove the new field | Old field remains |
| E. Do nothing | None | None | None | Not applicable | Not applicable |

### Model answer

1. **Chosen: A**, with the PROD date set by the owner after the consumer conflict is resolved (see below). Reasons: it gives team 1 the array; it touches no shared code (the owner's constraint); confidence keeps comparing text, so exact-match and the confidence labels are not changed by design; the other three forms are not affected unless they add the key; the revert is one key for new jobs.
2. **Rejected: B** (shared code and confidence change; breaks the owner's constraint). **C** does not deliver an array. **D** is the only option that serves both consumers at once, but it needs new code and a second confidence column; hold it unless team 2 cannot move at all. **E** is legitimate and the cheapest, but the cost moves to team 1.
3. **The conflict.** Team 1 wants the list in 3 weeks; team 2 can move in 6 weeks. Option A changes the type in place, so a PROD date before team 2 moves breaks team 2 for the gap. This is a `type_change` decision for the owner, not an engineering default. Two defensible answers (series guidance):
   - A with the PROD date after team 2's move date, and team 1 splitting on its side meanwhile (E as a bridge);
   - D if the owner cannot delay team 1 and team 2 cannot move.
4. **The comma.** In 4 of the 30 populated documents a name contains a comma; the splitter would cut those names into more elements (class of failure, page 5). On this sample that is up to 4 of 30 documents (ILLUSTRATIVE; the sample is small). The splitter's separator set is shared code, so changing it would need approval (the agent stops and asks when a fix needs shared pipeline code, per the agent's stop-and-ask list). State the limit in the comment and in the notice. If the owner finds 4 of 30 unacceptable, E or a code change to the splitter are the choices; do not claim the split is exact.

### Decisions to record (model)

| Key | Choice | Decider | Reasoning |
|---|---|---|---|
| `empty_value` | `[]` | `user` | Team 1 iterates over the field; the helper already maps none, blank and an empty list to `[]` (rule: read in the service code) |
| `type_change` | In place, with a dated notice, PROD date not before team 2's move | `user` | Consumer-facing; team 2 is strict-typed |
| `stored_jobs` | Keep the stored shape; no migration | `user` | The router follows the marker stored with each job |
| `transition_field` | No, unless the owner picks D | `user` | Not an existing feature; costs code and a confidence column |

Recording form (rule: the options come from the argument parser): `case.py decide <TICKET> stored_jobs --question "..." --choice "keep stored shape, no migration" --decided-by user`. Deciders are `user` only when the user answered; if the owner is unavailable the rows become `default` and open items (Exercise 6).

### Evidence before the pull request (guidance)

| Evidence | Why |
|---|---|
| Shape probe on the base checkout and on the candidate with the same stored outputs | Proves the router's shape; a local pipeline run cannot (Case EV) |
| Compare tool on the run folders | Counts and exact match; note that the tool is tied to one form's folder and defaults to one field, so for this invented form it would have to be adapted first (Appendix C) |
| Staged A/B on the release set: 1 baseline and 1 candidate first, 3 and 3 only if the first pass improves | Rule in the agent text for the contract track; shows exact match unchanged |
| Confidence labels per document, side by side | The confidence step is not touched, but a flip would have to be reported (Case ES) |
| Existing unit tests for the helper and the executor marker, plus a real DEV job read through the result endpoint | A shape claim is proven on the real route |
| A list of readers: both consumer teams, the scorer, the audit table | Case AQ and Case EO are the two cases where a reader was missed |

### What to tell team 2 (model)

"The field `riderNames` becomes a list of strings on `<date>` in PROD; before that, DEV and UAT show it from `<date>` and `<date>`. Jobs stored before the change keep text, so handle both types; a name that contains a comma is split into two elements." (guidance; the notice sender is the owner; page 7.)

### Marking points

| Point | Check |
|---|---|
| Names option A and gives a reason about blast radius, not preference | Yes or no |
| Spots the team 1 and team 2 date conflict and sends it to the owner | Yes or no |
| Names the comma limit | Yes or no |
| Four decisions with a decider each; none by a guess | Yes or no |
| Evidence list includes the shape probe, not only a local run | Yes or no |

## Exercise 2: write a Jira comment from evidence

### Model answer (SIMULATION; no values, placeholder job id)

> ## Implementation update
> The `riderNames` list shape is verified on DEV with a real job. UAT: pending batched deploy. PROD: no change.
>
> ### Root cause
> Contract: the stored value equals the document; the API returned text where consumers need a list. Not an accuracy defect.
>
> ### Fix
> `riderNames` is added to the form's list key; the code is off by default. PR: draft.
>
> ### Evidence
> Local A/B, 3 repeats each (staged: 1 and 1 first, 3 and 3 only after an audited improvement), through the shape probe: list marker on 30 of 30 populated documents (baseline 0 of 30). Exact match 17 of 20 scored documents in both arms, within repeat noise. Two confidence cells moved from HIGH to LOW in every candidate repeat; the cause is not established and is an open item. In 4 of 30 documents a name with a comma was split into two elements (known limit of the splitter). Local, not production approval.
>
> ### DEV status
> Verified: a real job read through the result endpoint returned a list (`<dev job id>`). UAT: not deployed. PROD: no change.
>
> ### Validation
> Shape probe on the base and the candidate checkout, 3 repeats each (staged: 1 and 1 first, then 3 and 3 only after an audited improvement); one real DEV job through the result endpoint. Removing the key returns text for new jobs only; jobs stored while it was on keep a list; jobs stored before the change keep text.
>
> ### Next steps
> Needs approval: merge; DynamoDB config push after the merge; field-names page row; UAT promotion; the consumer notice (sent by the owner). Needs an owner answer: the confidence flip and the comma limit.
>
> No status transition was made.

### Marking points

| Point | Why |
|---|---|
| Seven headings in the stated order and the final line | Rule: the template and the agent text |
| Separate state for DEV, UAT and PROD | "In UAT" is true only after the push and our own retest |
| "Local, not production approval" on the local evidence | Rule: a smoke or a local run is not approval |
| The flip and the comma split stated, not buried | "No accuracy regression" and "no confidence change" are two claims (Case ES) |
| No document values; a placeholder for the job id | Rule: never publish values; this comment has no need for the exception |
| The revert sentence covers new and stored jobs | Case EQ |
| Next steps lists approvals, not actions already done | The agent asks before merge, push and writes |

### Common errors

| Error | Fix |
|---|---|
| "No regression" with two flipped cells | Say what moved and that the cause is not established |
| "Deployed to UAT" | Say UAT is pending the batched deploy |
| Pasting the list that the probe returned | Counts only |
| Writing "Dev Done" or proposing it | Status moves are proposed separately; the comment ends "No status transition was made" |

## Exercise 3: spot unsafe wording

| Line | Class | Why it is unsafe | Safe replacement (SIMULATION) |
|---|---|---|---|
| 1 | Approval claim | A smoke on one document is not approval; no environment is named | "Local evidence, not production approval: list marker on 30 of 30 documents of the simulation set; DEV verification pending." |
| 2 | Blame | The expectation may be legitimate and unagreed; the comparison with the stored original is not stated | "The returned list equals what the stored original shows. Please confirm the expected format; until then this works as designed." (only after comparing with the original) |
| 3 | False revert | Jobs stored while the key was on keep a list | "Removing the key returns text for new jobs; jobs stored while it was on keep a list." |
| 4 | Unproven cause | "Not our change" needs a complete proof matrix with identical controlled inputs; no model-side evidence is given | "Between the two dates we compared build, profile, configs and input: `<result>`. Not proven: `<what remains>`." |
| 5 | Early status | `Dev Done` only after our own UAT retest and only from `Dev Test`; each step needs the user's confirmation | "UAT retest pending; Jira status unchanged." |
| 6 | Value leak | A PM comment never carries values; values are allowed only in the one audit comment under its own rules | "The BU document returns the items BU gave on UAT; our retest job is recorded in the case." |
| 7 | Overclaim | Two claims; the second is false for 2 cells | "Exact match is unchanged (17 of 20 in both arms); 2 confidence cells moved from HIGH to LOW in every repeat; cause not established." |
| 8 | Fine | States the label, the count and the set | Keep; check that the count is traceable |

Which line could carry a value? None of the eight. Values are allowed only in the UAT audit-evidence comment (rule: one documented, user-approved exception): our own retest job, only the fields BU reported, never in git, docs, chat summaries or the PM comment.

### Marking points

| Point | Check |
|---|---|
| Lines 1, 2, 3, 4, 5, 6, 7 marked unsafe, line 8 marked fine | Yes or no |
| Each class named (approval claim, blame, false revert, unproven cause, early status, value leak, overclaim) | Yes or no |
| Rewrites contain a number or an environment, not an adjective | Yes or no |
| States the single value exception correctly | Yes or no |

Wording lines 1, 5 and 6 are about the order of work as much as words: the safe sentence is only available after the evidence step.

## Exercise 4: plan a consumer notice

### Order and owners (model)

| Order | Step | Who | Why here |
|---|---|---|---|
| 1 | F Draft the notice with placeholders | Agent drafts; the owner edits | Costs nothing; the draft can start once the decisions are recorded |
| 2 | C Verify DEV with a real job (day 1) | Engineer | Evidence before any claim |
| 3 | B Update the field-names page row | Engineer drafts the row, user approves, page tools write | The checklist step follows the DEV verification; see the note below |
| 4 | D Our own UAT retest (day 8) | Engineer | A promise about UAT needs our job |
| 5 | A Send the notice | The owner | After the change is live and verified in an environment, and before the PROD date (Case ET) |
| 6 | E PROD push (day 22) | Engineer, after approval | Not before the notice |

Note on B (guidance): the agent's checklist places the field-names page after the DEV verification, which is before UAT and PROD. The row convention only carries a date-and-ticket tag. If the row is written at once, state the environment dates in it, or consumers will read it as live everywhere. Writing it on the PROD date is the other option; the owner decides.

Note on A: sending after the UAT retest on day 8 leaves 14 days before PROD day 22 (ILLUSTRATIVE). If a consumer cannot move by day 22 the answer is not to send a notice earlier: it is to go back to the owner for the `type_change` date.

### Notice (model, SIMULATION)

| Item | Entry |
|---|---|
| Field | `riderNames` on the form "Policy Rider Notice" |
| Old and new type | Text (one name per line), then list of strings |
| Empty value | `[]` |
| Separator rule and limit | Items are split on line breaks, commas, semicolons and similar marks; a name that contains one is split into two elements |
| Effective date | DEV `<date>`, UAT `<date>`, PROD `<date>` |
| Stored jobs | Jobs stored before the change keep text; jobs stored after it return a list |
| How to cope | Check the type of the value and handle text and list during the transition |
| Contact | `<name>` |

Sentence on stored jobs: "Jobs stored before `<date>` keep returning text; read the type of each value." Sentence on the limit: "A name that contains a comma, semicolon or similar mark is split into more than one element; the split is a heuristic and not exact."

### What the notice must not contain

| Never | Reason |
|---|---|
| Document values or sample names from real documents | Rule |
| Job ids, ticket ids, comment or page ids, hostnames, account ids | Rule; privacy |
| "Approved", "production ready" | Approval claims |
| A date that is not confirmed | Use `<date>` until the deploy is approved |
| Blame of a consumer team | Calm and factual |

The agent only drafts; the owner sends. No tool in the repository sends a consumer notice or lists consumers (none found at the time of writing).

### Marking points

| Point | Check |
|---|---|
| Notice is sent by the owner, after evidence, before PROD | Yes or no |
| Stored jobs and the comma limit both appear | Yes or no |
| Page row and notice are separate steps | Yes or no |
| No values and no ids | Yes or no |

## Exercise 5: handle a BU rejection

### Step 1: what to check first

| Check | What each answer changes |
|---|---|
| When did BU's job complete compared with the UAT config push? | Day -2 against push on day 0: the marker is stored with the job, so a job completed before the key existed keeps text. This explains "still text" without any regression |
| The S3 original of BU's job: hash against ours | `h2` against `h1`: not the same file, so our day 0 job and BU's job are not like for like. The golden source is the stored original, not a screenshot |
| The build and configs at the time of BU's job | Unknown: record that it is unknown; do not fill it by assumption |

### Step 2: verdicts (reduced matrix)

| Dimension | Verdict |
|---|---|
| Code build | Same today; at completion time unknown, so not proven identical |
| Bundled profile and feature configs | Same today; at completion time unknown |
| Input hash | Differs: not like for like |
| Job completed before the key was pushed | Differs: the reason BU sees text |
| Repeats of our document today | 5 of 5 list: the current UAT shape works for our document |

Conclusion you can draw: the current UAT build and config return a list for new jobs on our document; BU's job predates the change and keeps its stored shape (rule: read from the router and the stored marker). Conclusion you cannot draw: anything about BU's document on today's build until we run the stored original now with a new job; and "it is not our change", which needs a complete matrix with identical controlled inputs (Case AO). This is not a pass-then-fail with identical inputs, so the full parity procedure is not the first tool.

### Step 3: the third name

Compare the S3 original first. If the form shows three names and the service returns two, the value is wrong: that is an accuracy case, not this contract change. If the form shows two, the third name is a new expectation: ask one specific question in Jira (names expected, which document, no values) and keep the later steps open. Who owns the value: BU states it in the ticket, which would make the status `bu_confirmed`; the owner (the user) may state it, which would be `owner_confirmed` and reported as owner-confirmed; until then `pending_bu`. The agent never fills the expected value from system output.

### Step 4: reply outline (SIMULATION)

1. "Your job from day -2 was stored before the list shape went live in UAT on day 0, so it still returns text. New jobs return a list; our own UAT retest job on day 0 did."
2. "Please send the file name again, or tell us which job to rerun; we will rerun the stored original on today's build and report what we see."
3. "For the third name: which names do you expect for this document? Please write them in the ticket; we do not write them here."

| Message | Who sends it |
|---|---|
| Jira comment (variant: waiting for BU, one question) | Agent posts after the user approves |
| BU message (seven lines, placeholders) | Draft only; the user sends it for an official escalation |
| Manager email (six lines) | Draft only; the user sends it |
| `responsibility_conclusion` decision | Only for a parity case; not recorded here |

### If the hashes were equal

If BU's document hash equalled ours and BU's job had completed after the push yet still returned text, the stored-job explanation would not apply. Then compare the build and the config of that job (UAT release state, API and worker builds, feature configs), repeat on UAT and on a pinned local run, and use the parity matrix. A verdict follows the matrix; the wording stays factual and says what is not proven (Case F is the shape-change case; Case AO the unresolved parity case).

### Marking points

| Point | Check |
|---|---|
| Checks the job's completion time against the push | Yes or no |
| Treats the hash difference as "not like for like" | Yes or no |
| Refuses "not our change" without a complete matrix | Yes or no |
| Separates the third-name question: original first, then owner of the expected value | Yes or no |
| Reply has no blame, no value, no promise beyond evidence | Yes or no |

## Exercise 6: decide defaults for the four keys

| Key | Choice | `--decided-by` | Open item? | Reasoning |
|---|---|---|---|---|
| `empty_value` | `[]` | `default` | Yes | Owner not reachable; team 1 iterates; the helper returns `[]` for none and blank |
| `type_change` | In place, with a notice | `user` | No | The owner answered; a default would misrecord who decided |
| `stored_jobs` | Keep the stored shape; no migration | `default` | Yes | No migration tool exists; the router follows the stored marker |
| `transition_field` | No | `default` | Yes (weak) | Nobody decided; BU's text states the expected output, not a decision about a second field |

Recording form for one row (SIMULATION):

```text
python ocr_eval_projects/scripts/bugfix/case.py decide <TICKET> empty_value --question "Empty value for riderNames: null or []?" --choice "[]" --decided-by default
```

Reasoning on the traps:
- `type_change` must be `user`: the user answered. Recording an answer as `default` hides who decided.
- `transition_field` must not be `bu`: BU did not decide about a second field. Note BU's text in the handoff and keep the key `default`.
- An unreachable owner is not a reason to guess: rule: take the safer default, record it as a default and list it as an open item. The first reply of the session is where the questions go; the plan review is where the open items are counted.
- Do not use `owner` unless your team has agreed what it means: the code accepts it and does not say how it differs from `user`.

What the validator would catch if you skipped all four: only if `p1_decisions` is marked `done` with an empty list on the contract track (`FAIL`). If you marked nothing, or recorded one of the four, `validate` prints `PASS`. The count of four keys is a human check (rule: read in `case_workflow.py`).

### Marking points

| Point | Check |
|---|---|
| Three defaults, one `user`; open items listed | Yes or no |
| No row recorded as `bu` | Yes or no |
| Knows the validator's single check | Yes or no |

## Debrief questions

| Question | Where it leads |
|---|---|
| Which choice in Exercise 1 would you want written in the ticket before the code? | Pages 4 and 6 |
| Which sentence in Exercise 3 would you most likely have written yourself? | Appendix E |
| What would change in Exercise 5 if the ticket were three weeks old? | Stored jobs, parity T0 record |
| What is the cheapest control that would have prevented most of these? | Page 10 |

---

Related: [[9. Workshop: Paper Exercises]] | [[Appendix C: Command Reference]] | [[Appendix D: Decision Catalogue]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[Appendix E: Wording and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
