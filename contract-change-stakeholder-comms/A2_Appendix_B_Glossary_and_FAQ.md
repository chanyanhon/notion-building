# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a PM or BU liaison, a director, a QA engineer, an auditor or a new engineer asks about a contract change (a field whose value is right but whose type or structure is wrong for the consumer) and the messages around it. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "as read from the code", "series guidance" or "not verified", keep that wording: the limit is part of the answer. The code facts were read on 2026-11-27 in the service repository (`app/pipeline/response_shape.py`, `app/pipeline/executor.py`, `app/pipeline/context.py`, `app/routers/ocr.py`), in the case tool (`ocr_eval_projects/scripts/bugfix/case.py` and `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py`), in the BU Bugfix agent file and in the shared rules file; the code was read, not run, and no deployed environment was queried. Never add document values, ticket ids, job ids, comment or page ids, account ids, bucket, table or log-group names, host names, URLs, person names or secrets to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Tracks and triage

| Term | Meaning |
|---|---|
| Accuracy track | A case in which the value is wrong against the document and the fix is config, prompt or postprocess. One of three values of the case's `track` (`accuracy`, `contract`, `defect`) |
| Blast radius | Series term: how much code, how many forms, how many jobs and which readers a change touches, and what a revert does. Written next to each design option; not a number the repository measures |
| Contract track | A case in which the value is right and the shape or type is wrong for the consumer. Its checklist differs from the standard flow: options first, decisions recorded, shape probe, field-name page, UAT read through the API |
| Defect track | A case in which deterministic code is wrong |
| Golden source | The stored original document (the S3 original). The copy BU attaches to a ticket may be cropped or edited, so analysis uses the original |
| Root cause bucket | A value of the case's `root_cause` field: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`. A contract change is bucket `code` with track `contract` |
| Works as designed | Calm wording for a case where the output equals the document and the complaint is a different convention; never "BU is wrong" |

### Shape and mechanics

| Term | Meaning |
|---|---|
| API boundary | The place where the result endpoint builds the response from the stored job. The shaping of listed fields happens here, not inside the pipeline |
| Boundary shaping | The repository's preferred pattern for a list field: the pipeline keeps text; the router converts the marked fields to lists when the result is built, behind a per-form feature-config key |
| `check_result` | The router function in the service that answers the result request. It reads the stored job, builds the set of list fields from the stored marker and shapes those fields |
| Confidence step | The step that labels each field HIGH or LOW by comparing the text of the primary value with the validator value (`str(value)`). It is the reason lists are not kept inside the pipeline |
| Empty value | What a list field returns when nothing is found. For a shaped field the helper returns `[]` for none, blank text and an empty list |
| `response_list_fields` | The per-form feature-config key: a JSON array of field names to be returned as lists. The executor copies the names into the stored marker |
| Separator expression | The regular expression the helper uses to split text into items: line breaks, commas, semicolons, several full-width and middle-dot marks, full stops, and an ASCII full stop only when neither neighbour is a digit. A copy exists in the scorer |
| Shape marker | The `responseListFields` entry that the executor stores with the job's result when the key is on. The router reads it for each job, so the shape follows the job, not today's config |
| Shape probe | `api_result_shape_probe.py`: calls the real result endpoint of a checkout with fake job records built from stored pipeline outputs. Its output holds document values, so keep it local |
| Stored job | A job record that already holds its result. Its response shape follows the marker stored with it |
| `to_response_list` | The helper that turns text or a list into a de-duplicated list of trimmed, non-empty strings |
| Transition field | Series reading: an old text field kept next to the new list for a period. It is a design option only; no router code returns both. The meaning is not stated in the agent text |

### Decisions

| Term | Meaning |
|---|---|
| Decision key | A stable name for a consumer-facing question: `empty_value`, `type_change`, `stored_jobs`, `transition_field`. Names are free text in the template; keep them stable per form |
| `decided_by` | Who answered: `user`, `default`, `bu` or `owner`. The tool accepts only these four values |
| Default (decision) | The safer choice taken when the user cannot answer; recorded with `decided_by` `default` and listed as an open item |
| Expected-value level | How the expected value is confirmed: `bu_confirmed`, `owner_confirmed`, `pending_bu` (and `unknown`). Reports must say which |
| Owner | The workspace owner, who decides consumer- and BU-facing choices and sends the consumer notice. The code does not say how the decider value `owner` differs from `user` |
| Safer default | Series guidance: the choice with the smaller blast radius when nobody answers, for example `[]` for an empty list field. Not a repository rule |

### Communication

| Term | Meaning |
|---|---|
| Approval claim | A sentence that says a change is approved or production ready when the evidence is a smoke, one document or a local run. The shared rules forbid it |
| Audit evidence exception | The one documented, user-approved place where real values may appear: the UAT audit comment in the ticket. Not in git, knowledge, docs, chat summaries or the PM comment |
| BU message | A seven-line draft for BU; draft only, sent by the user for an official escalation |
| Consumer notice | A manual message from the owner that tells consumers about a type change, with dates per environment. There is no automatic notice in the repository |
| Field-name page | The form's "OCR field names" documentation page. It is the only place where consumers learn the type of these fields; updated as HTML after approval |
| Manager email | A six-line draft: what was wrong, what changed, two numbers plus the regression, risk, decision needed, dates; draft only |
| Status gate | The condition under which a Jira status may be proposed: `In Progress`, `Dev Test`, `Dev Done`, each one step at a time with its own confirmation |

### Evidence

| Term | Meaning |
|---|---|
| ILLUSTRATIVE, SIMULATION | Marks of this series: ILLUSTRATIVE for an invented number, SIMULATION for an invented value or message |
| Local, not production approval | The label for any local or smoke evidence |
| Parity proof | The matrix that shows controlled inputs are identical, used before saying "it is not our change"; see the observability package |
| Stored original | The unchanged downloaded original, recorded by file name, size and SHA-256 |

## FAQ

### Concepts

**1. What is a contract change?**
A change to what the consumer receives, while the extracted value stays right: a type (text to list), a structure, or an empty-value rule. The test is page 3: compare the stored value with the original first. If it matches and the consumer needs another shape, the track is `contract`.

**2. Is a contract change an accuracy fix?**
No. Accuracy means the value is wrong against the document. A contract change can leave exact match unchanged. The A/B on a contract change checks that accuracy did not regress, not that it improved.

**3. Why not keep lists inside the pipeline?**
The confidence step compares `str(value)`. For a list that is the text of the list as the language prints it, not the text a validator returns, so labels could shift. That is a consequence read from the code, not a measured rate. So the pipeline keeps text and the router converts.

**4. Where exactly does the shape change?**
In the result endpoint, when a completed job is read. The executor stores the field names as a marker with the job; the router shapes the marked fields. The local pipeline lane does not go through the router, so it cannot show the change (Case EV).

**5. Is boundary shaping always the best design?**
No. Page 4 lists five options. Doing nothing (the consumer splits) can be right, and a second field can be right when two consumers cannot move together. The repository prefers boundary shaping; the choice is the owner's.

### Decisions

**6. Who decides `null` versus `[]`?**
The owner (the user). The shared rules say consumer- or BU-facing choices are asked and recorded. For a shaped list field the helper already returns `[]` for none, blank and empty list, so a different answer would need a code change.

**7. What if the owner does not answer?**
Take the safer default, record it with `decided_by` `default`, and list it as an open item. Never record a default as `user`.

**8. What does `decided_by` `owner` mean?**
The tool accepts it, but the code does not say how it differs from `user`. Agree the meaning in your team before using it, or use `user`.

**9. Does the tool check that I asked all four decisions?**
No. On the contract track `case.py validate` fails only when the decisions step is done and the decisions list is empty (and for a decision without a choice or with a decider outside the four values). Counting the four keys in the plan review is a human step.

**10. Can I change a recorded decision?**
Recording the same key again replaces the earlier entry; the tool stores the new date. It keeps no history, so write the reason in the handoff.

### Mechanics and stored jobs

**11. If I remove the config key, does everything return to text?**
No. New jobs return text. A job completed while the key was on keeps a list, because the marker is stored with the job and the router reads it from the stored job. This was read from the code; the comment next to the key reads like a full revert and is misleading for stored jobs.

**12. Can I convert stored jobs?**
Not by design. It would need new code or reprocessing. That is why `stored_jobs` is a named decision.

**13. Can one endpoint return two shapes?**
Yes, during a transition: the response schema types the value fields as any value, so a job without the marker returns text and a job with it returns a list. Consumers must handle both until the old jobs age out; the repository states no retention period for stored jobs in the files read for this series.

**14. How is a list split?**
On line breaks, commas, semicolons, several full-width and middle-dot marks, full stops, and an ASCII full stop only when neither neighbour is a digit. Items are trimmed, empty items dropped and duplicates removed in order. An item that itself contains a separator is split (Case EP).

**15. Is the separator expression tested for equality with the scorer's copy?**
No such test was found in the files read, at the time of writing. A comment says they must match; treat a change to one as a change to both.

### Messages and approvals

**16. May I say "approved" after a local run?**
No. The shared rules say a smoke, one document or a local run is not DEV, UAT or production approval. Write "local, not production approval".

**17. May I post a Jira comment without asking?**
No. The shared rules list a Jira comment and a Jira status change as ask-before actions. The agent proposes, the user approves. The one documented exception to the no-values rule, the UAT audit comment, is described in [[Appendix E: Wording and Approval Rules]].

**18. May the agent send the BU message or the manager email?**
No. Both are drafts saved in the case's evidence folder. The user sends them, only for an official escalation. Use placeholders for dates and contacts.

**19. Which Jira statuses may I use?**
The sequence `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`, one step at a time, each with its own confirmation. Never `To Do`, `Done` or `Cancel` in this workflow, and never backwards without an explicit instruction.

**20. Who closes the ticket and retests for BU?**
The BU retest is not part of the workflow: the PM handles BU and closes the ticket. We retest in UAT ourselves with one real job and record it.

**21. A wrong comment is already posted. Can I edit or delete it?**
The repository template says to correct it with a new comment that states what was wrong and gives the corrected content, and to add a dated note in the case (Case EO).

**22. How do I tell BU their expectation is not a defect?**
State what the document shows and what the service returned, and ask BU to confirm the expectation. Say "works as designed", never "BU is wrong".

### Limits

**23. Does the series measure how many consumers a type change breaks?**
No. Nothing in the repository measures it, and no page gives such a number.

**24. Is there an automatic consumer notice or a deprecation header?**
None was found at the time of writing. The owner sends the notice after the change is live and verified (Case ET).

**25. When is this approach overkill?**
For a field that no consumer reads yet and no stored job holds, or for a pure accuracy fix. It is not overkill for a field a consumer already parses, and never for a breaking type change on a shared environment.

**26. What can this approach not do?**
It is not a versioned API, it does not pin the type in the schema, it does not make the split exact, and it does not revert stored jobs.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
