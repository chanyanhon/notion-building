# 7. The Message Set: Jira, PM, BU, Manager

Navigation: Previous: [[6. Decisions to Record and Who Makes Them]] | [[Home]] | Next: [[8. Case Studies: Contract and Communication Cases]]

---

**Time:** 8 minutes.
**Say this:** "One change, four readers, four messages. The Jira comment is for engineers and has a fixed shape. The PM comment says what to expect. The BU message says what to re-test. The manager email says what we need decided. All four say only what the evidence proves, and none of them carries document values."

All sample text on this page is INVENTED and labelled SIMULATION. There is no real message text here, no ticket id, no job id and no site id. Structures come from the case templates and the agent text at the time of writing.

## The four messages at a glance

| Message | Reader | Who sends | Template in the repository | Document values? | Approval |
|---|---|---|---|---|---|
| Jira technical comment | Engineers, PM | Posted by the agent after approval | Yes: fixed headings | No (one exception below) | User approves before posting |
| PM comment (after `Dev Done`) | PM | Posted by the agent after approval | Only the outline: outcome, environments, what to expect | No | User approves |
| BU message | BU | Draft only; the user sends it for an official escalation | Yes: seven lines | No | Never sent by the agent |
| Manager email | Manager, director | Draft only; the user sends it | Yes: six lines | No | Never sent by the agent |

Drafts are saved under the case's `evidence/` folder. The agent does not ask the user to confirm the drafts and does not chase dates or contacts; it uses placeholders.

## Rules that apply to every message

| Rule | Why |
|---|---|
| Field names, counts, hashes and run ids are fine in local records. Values, patient or customer data, tokens and credentials never go into chat, Jira, PRs, email, knowledge, docs or git | Shared workspace rule |
| Job ids and account ids stay out of tracked docs and agent files; in a Jira comment a job id is how the reader finds the run | Shared workspace rule; template |
| Local evidence is labelled "local, not production approval" | A smoke, one document or a local run is not approval |
| Each environment gets its own state: DEV, UAT, PROD | "In UAT" is true only after the push and our own retest |
| Calm and factual; no blame | "Works as designed" is allowed, "BU is wrong" is not |
| Say what is not proven | The parity manager email has a line for it |

## 1. The Jira technical comment

Headings in order: `## Implementation update`, `### Root cause`, `### Fix`, `### Evidence`, `### <Env> status`, `### Validation`, `### Next steps`; the last line is "No status transition was made". It is posted when the fix is developed and verified on DEV; the agent does not wait for the batched UAT deploy and says so in the comment.

SIMULATION (invented field and numbers):

> ## Implementation update
> The `riderNames` field now returns a list on DEV for the new config. UAT: pending batched deploy.
>
> ### Root cause
> Contract: the extracted value was correct; the API returned text where the consumer needs a list.
>
> ### Fix
> One config key adds the field to the boundary shaping; code is off by default. PR: draft.
>
> ### Evidence
> Local A/B on a SIMULATION set: list marker 20 of 20 (baseline 0 of 20); exact match 17 of 20 in both. Local, not production approval.
>
> ### DEV status
> Verified with a real job: `<job id>`. UAT: pending. PROD: no change.
>
> ### Validation
> Read through the real result endpoint, 3 repeats (staged: 1 baseline and 1 candidate first, then 3 and 3 only after an audited improvement).
>
> ### Next steps
> Needs approval: merge, UAT promotion, field-name page update, consumer notice.
>
> No status transition was made.

Variants exist for: cannot reproduce, model limit, waiting for BU, output correct, parity proven, and correction. A wrong comment is never deleted: a new comment states what was wrong and gives the corrected content (Case EO).

## 2. The PM comment

Posted after `Dev Done`. It has an outline, not a template: outcome, environments, what to expect. No values. It is also not the place for audit values.

SIMULATION:

> Outcome: the list shape for `riderNames` is live on DEV and UAT; PROD not yet.
> What to expect: consumers will see a list instead of text for new jobs; stored jobs keep their old shape.
> BU re-test: owned by you; our own UAT job is recorded in the case.

## 3. The BU message

Seven lines: case id, what was fixed (or the question), document to re-test (file name and job), expected result, environment, deadline, contact. The expected-result line says "`<field>` returns the value BU gave; no values written here".

SIMULATION:

> - Case: `<case id>`
> - What was fixed: `riderNames` now returns a list in UAT.
> - Document to re-test: `<file name>` (job `<job id>`)
> - Expected result: `riderNames` returns the items BU gave; no values written here.
> - Environment: UAT. Deadline: `<date>`. Contact: `<name>`

## 4. The manager email

Six short lines: what was wrong, what changed (or why nothing changed), two numbers plus the regression (or the parity proof), risk, decision needed, dates.

SIMULATION:

1. Was wrong: consumers received text for a list field (no accuracy defect).
2. Changed: the API now shapes the field as a list for new jobs.
3. Numbers: exact match 17 of 20 before and after (SIMULATION); no regression on the release set.
4. Risk: breaking type change for strictly typed consumers; stored jobs keep text.
5. Decision needed: approve the consumer notice and the PROD date.
6. Dates: DEV `<date>`, UAT `<date>`, PROD `<date>`.

## Status gates: when a message may say a status

| Statement | Only true when | Jira status |
|---|---|---|
| Work started | The user confirmed at the start | `In Progress` (ask first) |
| Verified on DEV | Code and config both deployed, read-back diff clean, a real job passed | no change |
| Comment posted | The Jira comment is posted | `Dev Test` (ask first) |
| In UAT and retested | We ran our own real job in UAT | `Dev Done` (ask first) |

Jira enforces `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`; one step at a time, each with its own confirmation; no jumping; never `To Do`, `Done` or `Cancel`. The BU retest is not part of this workflow: the PM handles BU and closes the ticket.

## One documented exception: UAT audit evidence

BU can only view Jira. After our own UAT retest, the agent posts a comment that shows the UAT response as proof. This is the single place where real values may appear, and it is documented in the agent text and templates, not in the shared rules. Rules in short: only in that Jira comment; never in git, knowledge, docs, chat summaries or the PM comment; our retest job, not BU's job; only the fields BU reported; no draft review is requested for this comment; the decision is recorded once per ticket. The shared rules otherwise say to ask before a Jira comment and never to publish values in Jira, so state the exception whenever you cite it. For a shape change, the table is built from the result endpoint, not from the stored record (Case EO).

## The field-name documentation page (generic procedure)

When a field is added, removed or renamed, or its type changes, the form's "OCR field names" page is updated. One page per form; a form with no page yet is asked about first.

1. Read the page as HTML.
2. Draft only the affected rows as HTML; show them to the user.
3. After approval, write the page as HTML. Markdown is refused because the page holds macros.
4. Refetch and compare: only those rows changed.
5. Keep the previous version number in the case evidence; the page history is the rollback.

Row convention: keep the old description, add a paragraph `[YYYYMMDD-<TICKET>]`, then the new behaviour, for example "Returned as a list of strings (list[str]); an empty list when nothing is found". Evidence files: draft rows, version before, diff.

## The consumer notice (series guidance)

The repository has no automatic consumer notification, no consumer list and no deprecation header (none found at the time of writing). The notice is a manual message that the owner sends after the change is live and verified (Case ET). Content:

| Item | Example (SIMULATION) |
|---|---|
| Field names | `riderNames` |
| Old and new type | text, then list of strings |
| Empty value rule | `[]` |
| Separator rule and known limit | items split on line breaks, commas and similar marks; an item that contains one is split |
| Effective date per environment | DEV `<date>`, UAT `<date>`, PROD `<date>` |
| Stored jobs | older jobs keep their stored shape |
| How to cope | check the type, handle both during the transition |
| Contact | `<name>` |

## Key takeaways

1. Four messages, four readers: Jira (structure), PM (expect), BU (re-test), manager (decide).
2. Never a value in a message; the one audit exception lives in one Jira comment and nowhere else.
3. A status is a promise: say DEV, UAT and PROD separately and move a Jira status only after the evidence step.
4. A wrong comment is corrected by a new comment, not by deleting.
5. The documentation page and the consumer notice are part of the change, not an afterthought.

---

Related: [[6. Decisions to Record and Who Makes Them]] | [[8. Case Studies: Contract and Communication Cases]] | [[Appendix A: Templates]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[6. Decisions to Record and Who Makes Them]] | [[Home]] | Next: [[8. Case Studies: Contract and Communication Cases]]
