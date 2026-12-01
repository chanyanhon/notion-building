# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write the Jira comment, the PM comment, the BU message or the manager email for a contract change, to record a consumer-facing decision, to write the consumer notice, to draft the row for the field-name documentation page, or to compare design options before coding. Fill every `<placeholder>`. Every filled example on this page is INVENTED and labelled SIMULATION: the form "Policy Rider Notice", the field `riderNames`, all counts and all dates are made up and are not evidence. Tags: `[REPOSITORY RULE]` marks structure that comes from the BU Bugfix agent file, the shared rules file or the case templates folder (copy it, do not edit it); `[GUIDANCE]` marks advice of this series (a team may change it); `[SIMULATION]` marks an invented example. The repository has its own templates for the Jira comment, the BU message and the manager email (in the project's case templates, evidence folder); the PM comment has only an outline in the agent text; the decision record, the consumer notice, the field-doc row wording and the options sheet are series guidance built to sit beside the repository templates, not to replace them. Never put document values, ticket ids, job ids, comment or page ids, account ids, bucket, table or log-group names, host names, URLs, person names or secrets into a filled template that leaves your machine. Field names, counts and placeholders are fine.

---

## How to use the templates

| Tag | Meaning | Who may change it |
|---|---|---|
| `[REPOSITORY RULE]` | Heading order, fixed ending lines, line counts of the drafts | Nobody; copy it and fill the content |
| `[GUIDANCE]` | Our advice: notice items, options sheet columns, decision record layout | The team that owns the change |
| `[SIMULATION]` | An invented example that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one contract change: the options sheet (8) before any code; the decision record (5) when each answer arrives; the Jira comment (1) when the fix is verified on DEV; the field-doc row (7) before the page is written; the PM comment (2) after `Dev Done`; the BU message (3) and the manager email (4) only if the owner needs them; the consumer notice (6) after the change is live and verified. Drafts of the BU message and the manager email are saved in the case's `evidence` folder and are never sent by the agent `[REPOSITORY RULE]`.

Shared limits for every template. Local evidence is labelled "local, not production approval". Each environment has its own state: DEV, UAT, PROD. A status is not written until the evidence step for it is done. No blame. No document values.

## 1. Jira technical comment

`[REPOSITORY RULE]` Headings in this order; English; no document values; no tokens; posted only after the user approves. The last line is "No status transition was made". Update Jira as soon as the fix is developed and verified on DEV; do not wait for the batched UAT deploy, and say so.

```markdown
## Implementation update
<Honest status in two sentences. "UAT: pending batched deploy" when UAT is later.>

### Root cause
<Bucket and one-line evidence: field names and counts, no values. For a contract change:
the stored value matched the original; the API returned <type> where the consumer needs <type>.>

### Fix
<What changed: code (off by default), config key, profile. Pull request state.>

### Evidence
<Local runs, counts, dataset version. "Local, not production approval.">
<What is NOT proven, in one line.>

### DEV status
DEV: <state, job reference>. UAT: <state>. PROD: <state>.

### Validation
<How it was checked: read through the real result endpoint, repeat counts.>
<What a revert does: new jobs return <shape>; stored jobs keep their stored shape.>

### Next steps
<Items that need an approval or an answer: merge, UAT promotion, field-name page, consumer notice.>

No status transition was made.
```

Filled example. `[SIMULATION]` (invented field and numbers):

```markdown
## Implementation update
The `riderNames` list shape is verified on DEV for the new config. UAT: pending batched deploy.

### Root cause
Contract: the extracted value matched the original; the API returned text where the consumer needs a list.

### Fix
One config key adds the field to the boundary shaping; the code is off by default. Pull request: draft.

### Evidence
Local A/B on a SIMULATION set: list marker 20 of 20 documents (baseline 0 of 20); exact match 17 of 20 in both.
Local, not production approval. Not proven: any effect on a consumer, and the confidence label on every document.

### DEV status
DEV: verified with a real job (reference in the case). UAT: pending. PROD: no change.

### Validation
Read through the real result endpoint, 3 repeats (staged: 1 baseline and 1 candidate first, then 3 and 3 only after an audited improvement). Revert: new jobs return text; stored jobs keep their stored shape.

### Next steps
Needs approval: merge, UAT promotion, field-name page update, consumer notice.

No status transition was made.
```

Variants `[REPOSITORY RULE]` (the template lists them): cannot reproduce, model limit, waiting for BU, output correct, UAT regression with parity proven, correction. A wrong comment is never deleted: a new comment states what was wrong and gives the corrected content (Case EO).

## 2. PM comment (after `Dev Done`)

`[REPOSITORY RULE]` The agent text gives an outline only: outcome, environments, what to expect; no document values. It is not the place for audit values. Posted after approval. The layout below is `[GUIDANCE]`.

```markdown
Outcome: <one sentence, field names only>.
Environments: DEV <state>. UAT <state>. PROD <state>.
What to expect: <what a consumer sees for new jobs; what stored jobs return>.
BU re-test: owned by the PM; our own UAT job is recorded in the case.
Open items: <approvals or decisions still open, including any recorded as default>.
```

`[SIMULATION]`:

```markdown
Outcome: the list shape for `riderNames` is live on DEV and UAT.
Environments: DEV verified. UAT verified with our own job. PROD not yet.
What to expect: consumers see a list instead of text for new jobs; stored jobs keep their old shape.
BU re-test: owned by the PM; our own UAT job is recorded in the case.
Open items: consumer notice date (owner); the empty-value choice was recorded as default.
```

## 3. BU message (draft only)

`[REPOSITORY RULE]` Seven lines. The agent never sends it and never asks the user to confirm it; the user sends it only for an official escalation. Use placeholders for dates and contacts.

```markdown
- Case ID: <case id>
- What was fixed (or the question we need answered): <one sentence, no values>
- Document to re-test: <file name> (job <job reference>)
- Expected result: <field name> returns the value BU gave; no values written here
- Environment: <UAT>
- Deadline: <date>
- Contact: <name>
```

`[SIMULATION]`:

```markdown
- Case ID: <case id>
- What was fixed: `riderNames` now returns a list in UAT; the items are unchanged.
- Document to re-test: <file name> (job <job reference>)
- Expected result: `riderNames` returns the items BU gave; no values written here
- Environment: UAT
- Deadline: <date>
- Contact: <name>
```

Wording rules for the BU message are in [[Appendix E: Wording and Approval Rules]].

## 4. Manager email (draft only)

`[REPOSITORY RULE]` Six short lines: what was wrong; what changed (or why nothing changed); two numbers plus the regression (or the parity proof); risk; decision needed; dates. Draft only; never sent by the agent.

```markdown
1. What was wrong: <one sentence>
2. What changed (or why nothing changed): <one sentence>
3. Two numbers plus the regression: <number 1>, <number 2>, <regression result>
4. Risk: <who is affected and how>
5. Decision needed: <the decision and who makes it>
6. Dates: DEV <date>, UAT <date>, PROD <date>
```

`[SIMULATION]` (numbers invented):

```markdown
1. What was wrong: consumers received text for a list field; there was no accuracy defect.
2. What changed: the API now shapes the field as a list for new jobs.
3. Numbers: exact match 17 of 20 before and after; list marker 20 of 20; no regression on the release set.
4. Risk: breaking type change for strictly typed consumers; stored jobs keep text.
5. Decision needed: approve the consumer notice and the PROD date.
6. Dates: DEV <date>, UAT <date>, PROD <date>.
```

For the parity case the repository template replaces line 3 with the timeline, the statement that controlled inputs are identical (hash prefixes), the repeat counts, who was asked and what is not proven.

## 5. Decision record

`[REPOSITORY RULE]` Recorded with `case.py decide <TICKET> <key> --question ... --choice ... --decided-by user|default|bu|owner`. All three options are required; the tool also stores the date. Recording the same key again replaces the earlier entry, so put the reason in the handoff note. The layout below is `[GUIDANCE]`.

| Field | What to write |
|---|---|
| key | A stable name: `empty_value`, `type_change`, `stored_jobs`, `transition_field` (series reading, page 6) |
| question | The question as the owner saw it, with the options |
| choice | The answer in words |
| decided_by | `user`, `default`, `bu` or `owner` |
| reason (handoff note, not stored by the tool) | One sentence; if `default`, say why nobody answered |
| open item | Yes when `default` |

`[SIMULATION]` four records for the invented form:

| key | question | choice | decided_by |
|---|---|---|---|
| `empty_value` | When no item is found for `riderNames`, `null` or `[]`? | `[]` | `user` |
| `type_change` | Accept a breaking type change in place, from which date? | In place, with a consumer notice; dates in the notice | `user` |
| `stored_jobs` | What do already stored jobs return? | They keep their stored shape; no migration | `default` |
| `transition_field` (series reading, page 6) | Keep the old text field next to the list for a period? | No | `default` |

Command form `[SIMULATION]` (placeholders only):

```bash
case.py decide <TICKET> stored_jobs --question "What do stored jobs return?" --choice "Keep stored shape" --decided-by default
```

Two `default` rows must appear in the Jira comment's next steps and in the handoff as open items.

## 6. Consumer notice

`[GUIDANCE]` The repository has no automatic notice, no consumer list and no deprecation header (none found at the time of writing). The owner sends the notice after the change is live and verified (Case ET); we write the draft and leave dates and contacts as placeholders.

```markdown
Subject: Change to the type of <field name(s)> on <form name>

What changes: the field(s) <field names> change from <old type> to <new type>.
Why: <one sentence, no blame>.
Empty value: <[] or null>.
Separator rule: <how the list is made>. Known limit: <the failure class, for example an item that contains a separator is split>.
Effective date: DEV <date>. UAT <date>. PROD <date>.
Stored jobs: jobs completed before the change keep <old type>; jobs completed while the switch was on keep <new type>.
How to cope: check the type of the field in the response and accept both during the transition.
Documentation: the field-name page for <form name> is updated on <date>.
Contact: <name>
```

`[SIMULATION]`:

```markdown
Subject: Change to the type of `riderNames` on the Policy Rider Notice form

What changes: `riderNames` changes from text to a list of strings.
Why: consumers asked for one element per item.
Empty value: [].
Separator rule: items are split on line breaks, commas, semicolons and similar marks. Known limit: an item that itself contains one of these marks is split into two elements.
Effective date: DEV <date>. UAT <date>. PROD <date>.
Stored jobs: jobs completed before the change keep text; jobs completed while the switch was on keep a list.
How to cope: check the type of the field in the response and accept both during the transition.
Documentation: the field-name page for the form is updated on <date>.
Contact: <name>
```

Checklist before sending `[GUIDANCE]`: dates are per environment; the stored-job sentence is present; the known limit is named; no value, id or link is in the text; the owner sends it, not the agent.

## 7. Field-doc row (the form's "OCR field names" page)

`[REPOSITORY RULE]` When a field is added, removed or renamed, or its output type changes, update the form's field-name page. One page per form. Read the page as HTML; draft only the affected rows as HTML and show them to the user; after approval write the page as HTML (Markdown is refused because the page holds macros); refetch and compare so that only those rows changed; keep the previous version number in the case evidence. Row convention: keep the old description paragraph, add a paragraph tagged `[YYYYMMDD-<TICKET>]`, then a paragraph with the new behaviour.

Evidence files named by the repository template: the draft rows, the version before, the diff.

Row skeleton `[GUIDANCE]` (HTML shown as text; adapt to the page's real markup):

```html
<tr>
  <td>riderNames</td>
  <td><p>Old description paragraph, unchanged.</p>
      <p>[YYYYMMDD-<TICKET>]</p>
      <p>New behaviour in one or two sentences.</p></td>
</tr>
```

`[SIMULATION]` new-behaviour paragraph: "Returned as a list of strings (list[str]); an empty list when nothing is found. Older stored jobs keep their stored shape (text)."

| Check before writing | Why |
|---|---|
| The user saw the new rows | An external write needs approval |
| The page has a mapping for this form | A form with no page yet is asked about first |
| The previous version number is saved | The page history is the rollback |
| After the write only the intended rows differ | Proven by refetch and compare, not by a test |

## 8. Design options sheet

`[GUIDANCE]` (the agent requires 2 or 3 options with blast radius before coding, recorded in `handoff.md`). One row per option; keep the rejected options with the reason.

| Question | Option A | Option B | Option C |
|---|---|---|---|
| Where does the change live? | | | |
| Does it give the consumer the shape asked for? | | | |
| Which shared code does it touch? | | | |
| Which other forms use that code? | | | |
| What does the confidence step see? | | | |
| What does a revert do, and to which jobs? | | | |
| What must the consumer do, and by when? | | | |
| Who else reads the field (scorer, local lane, audit comment)? | | | |
| Cost in code and test | | | |
| Chosen? Reason if not | | | |

`[SIMULATION]` filled for the invented field:

| Question | A: boundary shaping behind a per-form key | D: second list field next to the text field | E: do nothing, consumer splits |
|---|---|---|---|
| Where | Router and one config key | Schema, profile, router | Consumer code |
| Shape asked for | Yes | Yes, plus the old text | No change on our side |
| Shared code | Small, off unless the key exists | Medium | None |
| Other forms | No, unless they add the key | No | No |
| Confidence step | Unchanged; the pipeline keeps text | New field needs its own confidence | Unchanged |
| Revert | Removing the key reverts new jobs only | Remove the new field | Not applicable |
| Consumer action | Handle both types during the transition | None until it moves | Split on its side |
| Other readers | The scorer must split the same way | Needs a row in the field-name page | None |
| Chosen | Yes, if the owner accepts a breaking change | Only if a consumer cannot move | Only if the owner agrees |

---

Related: [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
