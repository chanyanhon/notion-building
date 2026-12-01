# 8. Case Studies: Contract and Communication Cases

Navigation: Previous: [[7. The Message Set: Jira, PM, BU, Manager]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]

---

**Time:** 10 minutes. Tell four cases in full (F, EN, EO and EQ make a good set) and point to the index for the rest.
**Say this:** "Every case here is either a shape that was wrong for the consumer or a message that was wrong for the reader. Each one has a symptom, a cause, what we did, a rule, and the check that would have caught it. None of them needed a clever tool."

Cases are told by letter, without tickets, hosts or values. Stories come from the repository, its templates and the project notes at the time of writing. Where a story rests only on a note and not on code, it says "according to the notes". Numbers are left out unless the code shows them.

## Case F: right value, wrong shape

- **Symptom.** A consumer said the field was wrong. The stored value matched the document.
- **Cause.** The value was one text with the items separated by line breaks; the consumer needed one list element per item.
- **What we did.** Contract track. The shape is changed at the API boundary, behind a per-form config key; the pipeline keeps text.
- **Rule.** Compare the stored value with the document first, then choose the track (page 3).
- **What would have caught it.** The first question of the track decision: is the value right?

## Case P: no OCR defect

- **Symptom.** A report looked like an extraction defect.
- **Cause.** The form has no such field. The request was a new requirement, not a bug.
- **What we did.** The report was treated as a contract change request, not an accuracy fix.
- **Rule.** A requirement change is decided by the owner and recorded (page 6); it is not "fixed" by tuning.
- **What would have caught it.** Reading the form before opening an experiment.

## Case AQ: lists scored as text

- **Symptom.** Several regression results looked wrong after list fields were introduced.
- **Cause.** Endpoint lanes return lists of strings while the ground truth keeps text. The comparison treated a list as one text.
- **Fix.** The policy scorer splits both sides with the same separators as the service (the code comments say so).
- **Open.** The same regular expression exists in two places; no test that keeps them equal was found at the time of writing.
- **Rule.** A contract change has consumers inside the workspace too: the scorer is one. Check them.
- **What would have caught it.** Asking "which readers of this field exist?" in the design options (page 4).

## Case EN: the design that put lists inside the pipeline

- **Symptom (avoided).** A first design added a list type to the schema, a split step in the bundle, a validator-side step in the confidence code and a hard-coded map in the router.
- **Cause.** It looked complete on a unit-test level. It touched shared code for every form and put lists where the confidence step compares `str(value)`.
- **What happened.** According to the notes, it was rejected before any controlled experiment and kept as a reference branch only. The work restarted at the boundary.
- **Rule.** Write two or three options with blast radius before coding, and write the rejected one down with its reason.
- **What would have caught it.** The options table of page 4.

## Case EO: the audit table built from the stored record

- **Symptom.** An audit comment showed text where the API returns a list.
- **Cause.** The table was built from the stored job record, which is in pipeline format. The shaping happens only when the result endpoint answers.
- **Fix.** A corrected comment was posted as a new comment, stating what was wrong; the old one was not deleted.
- **Rule.** For a shape change, read the result endpoint. A correction is a new comment.
- **What would have caught it.** The template note on the S02 scenario: read the retest through the API.

## Case EP: the item that contains a separator

- **Symptom.** According to the notes, one compound entry with a bracketed qualifier became two list elements; the qualifier stayed with the next item.
- **Cause.** The shaper splits on line breaks, commas, semicolons, several full-width and middle-dot marks and an ASCII full stop only when neither neighbouring character is a digit. It cannot know whether a mark belongs to an item.
- **What we did.** State the limit as a trade-off in the Jira comment and in the consumer notice; do not call the split exact.
- **Open.** How often this happens on real data is only known from a small sample.
- **Rule.** Name the failure class of a heuristic to the consumer.
- **What would have caught it.** A line in the notice template: "known limit".

## Case EQ: "remove the key to revert"

- **Symptom (risk).** A comment next to the config key says that removing the key reverts the field to text. It reads like a clean switch.
- **Cause.** The marker that says which fields are lists is stored with each job when the job completes. The result endpoint reads it from the stored job.
- **Finding.** Removing the key reverts new jobs only. A job completed while the key was on keeps returning a list. A job completed before the key existed keeps text.
- **Fix.** Say it in wording: "new jobs return text; stored jobs keep their stored shape". A full revert for stored jobs would need new code or reprocessing; it is not designed.
- **Rule.** Ask `stored_jobs` before the change (page 6); state the revert limit in the Jira comment.
- **What would have caught it.** Reading the router code, not the comment (see also Case AT in the config package).

## Case ER: two facts in one string

- **Symptom.** According to the notes, a field mixed a date with a "not scheduled" text, so one value carried two meanings.
- **Cause.** The consumer wanted them apart; a type change on the one field could not do that.
- **What we did.** A new field was added next to the corrected one; the ground truth and the documentation page changed with it.
- **Rule.** Sometimes the contract fix is a second field (option D of page 4), not a type change. It needs its own confidence and its own documentation row.
- **What would have caught it.** Asking in the options sheet: does one field carry two facts?

## Case ES: exact match unchanged, a few confidence cells moved

- **Symptom.** After the boundary change an A/B showed exact match unchanged within repeat noise, and a few confidence cells flipped the same way in every repeat.
- **Cause.** Not established in the notes; the point is the wording.
- **What we did.** Reported as an open item to the owner, not as an approval.
- **Rule.** Report a systematic flip honestly: "no accuracy regression" and "no confidence change" are two claims.
- **What would have caught it.** The wording rule: say what is not proven (Appendix E).

## Case ET: notice after evidence

- **Situation.** A breaking type change needed a notice. The question was when.
- **What we did.** According to the notes, the owner sent the notice after the change was live and verified. It said that the value changes from text to a list and that older stored jobs keep text. The case closed after BU confirmed.
- **Rule.** The notice follows the evidence and is sent by the owner; our part is the draft and the dates.
- **What would have caught a mistake.** A notice checklist (page 7) with the dates per environment.

## Case EV: the local lane cannot show it

- **Symptom (in principle).** A local run through the pipeline lane shows text, never a list, whatever the config key says.
- **Cause.** The shaping lives in the router (read in the code). According to the notes, the local lane does not go through it.
- **What we did.** Use the shape probe, which calls the real result endpoint of the checkout under test, then the compare tool.
- **Limits.** The compare tool is tied to one form's folder and one default field, and its "list matches raw text split" column splits only on line breaks while the service splits on many marks. Use it as a smoke check for newline-delimited fields.
- **Rule.** A green local run proves no accuracy regression, not a contract change.
- **What would have caught it.** Page 5: where the shaping happens.

## Case EW: the same key, more field sets

- **Situation.** After the first form went live, the same mechanism was needed for a second and a third set of fields.
- **What we did.** The field names were added to the same per-form config key. No new code was written.
- **Rule.** A boundary design with a config key is cheap to reuse; each reuse still needs its own shape probe and its own `stored_jobs` answer.
- **What would have caught a mistake.** The options table of page 4 (the price and the reuse of option A).

## Case AO: told elsewhere

A ticket that had passed UAT failed again with the same image, config and input; the cause was not identified. It is told in the config and observability packages. Here it matters for wording: the parity proof allows "it is not our change" only when the proof matrix is complete, and the manager email says what is not proven.

## Case index

| Case | One-line story | Lesson | Pages |
|---|---|---|---|
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key | Compare value with document first; then choose the track | Home, 1, 3, 6, 8, 9, 10, A6, A7 |
| M | Field never null: tick box with a consumer default; new generic rule | An empty value is the owner's decision | 1, A4 |
| P | No OCR defect; the form has no such field | A requirement change is a contract request | 8, 10, A7 |
| AQ | List fields returned as lists but scored as text | Rule out a scoring artifact; check in-workspace consumers | 1, 4, 5, 8, 9, 10, A6, A7 |
| EN | First design put lists inside the pipeline; rejected before experiments | Write options and blast radius first | 4, 6, 8, 10, A7 |
| EO | Audit table built from the stored record showed text where the API returns a list | Read the result endpoint; correct with a new comment | 7, 8, 9, 10, A1, A2, A5, A6, A7 |
| EP | A compound item split into two list elements | Name the failure class of a heuristic | 1, 4, 5, 8, 9, 10, A2, A7 |
| EQ | "Remove the key to revert" holds for new jobs only | Say how stored jobs behave | 5, 6, 8, 9, 10, A4, A6, A7 |
| ER | Two facts in one string; a second field was added | Option D: a new field, not a type change | 8, A4, A7 |
| ES | Exact match unchanged but a few confidence cells flipped | Report the flip; no approval claim | 8, 9, 10, A6, A7 |
| ET | The owner sent the notice after the change was live and verified | Notice follows evidence | 6, 7, 8, 9, 10, A1, A2, A6, A7 |
| EV | A local run could not show a router-level change | Use the shape probe against the real endpoint | 5, 8, 10, A2, A6, A7 |
| EW | The same config key was reused for more field sets with no new code | Reuse is cheap; each reuse still needs a probe and a stored-jobs answer | 4, 8 |
| AO | A closed ticket failed again with identical inputs; cause not identified | Parity proof first; write "not identified" | 6, 8, 9, A6, A7 |
| AT | Notes disagreed with the code, and the code was right | Read the code, not the comment | 8, A7 |
| BM | A comment built from a stored record showed the wrong response shape | Read through the API for shape-changing tickets | 5, A7 |

Pages come from a grep of `Case X` mentions on pages 1 to 10 and the appendices; A-numbers are appendix pages.

## What the cases share

| Control | Cases it would have caught |
|---|---|
| Compare the stored value with the document before choosing the track | F, P |
| Options with blast radius, including who else reads the field | EN, AQ, ER |
| Read through the real result endpoint | EO, EV |
| State what happens to stored jobs | EQ, ET |
| Name known limits and what is not proven | EP, ES, AO |

## Key takeaways

1. Most contract trouble is an unstated assumption about the consumer or about stored jobs.
2. The cheapest control is a written options page and a recorded decision.
3. Read the result endpoint, not the stored record, for a shape change.
4. State limits: the separator heuristic, the revert for new jobs only, the unproven confidence flip.
5. Notice and wording follow evidence; an unexplained cause stays "not identified".

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[4. Design Options and Blast Radius]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[9. Workshop: Paper Exercises]]

Navigation: Previous: [[7. The Message Set: Jira, PM, BU, Manager]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]
