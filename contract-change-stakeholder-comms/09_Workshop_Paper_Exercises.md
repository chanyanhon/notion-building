# 9. Workshop: Paper Exercises

Navigation: Previous: [[8. Case Studies: Contract and Communication Cases]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** about 20 minutes (workshop; times per exercise are estimates); 5 minutes on the core path: run Exercise 1 only.
**Say this:** "Everything on this page is on paper. The forms, fields, numbers and messages are invented. You will make the same choices as on a real contract ticket: pick a design, write the comment, spot the overclaim, plan the notice, answer a rejection, record the defaults. Write your answer first. The key is in Appendix F, and nobody opens it before the attempt."

All data on this page is SIMULATION: an invented form "Policy Rider Notice" and an invented field `riderNames`. Day numbers and counts are ILLUSTRATIVE. Nothing here is a real message, a real value or a real identifier; job ids appear only as placeholders. The mechanics you need are on [[5. Mechanics: How a List Field Reaches the Consumer]]; the messages on [[7. The Message Set: Jira, PM, BU, Manager]]. No tool is run in this workshop.

## Schedule

| # | Exercise | Skill | Time (estimate) |
|---|---|---|---|
| 1 | Choose among design options | Blast radius, decisions, evidence | 5 min (the core-path exercise) |
| 2 | Write a Jira comment from evidence | Fixed structure, honest status | 4 min |
| 3 | Spot unsafe wording | Overclaim, blame, values, status | 3 min |
| 4 | Plan a consumer notice | Notice content, order, stored jobs | 3 min |
| 5 | Handle a BU rejection after a claimed fix | Parity, original, expected-value owner | 3 min |
| 6 | Decide defaults for the four contract keys | Decider, default, open item | 2 min |

## Exercise 1: choose among design options (5 min)

**Goal.** Pick the option with the smallest justified blast radius, name the four decisions and the evidence you need.
**Materials.** The two tables below and the options sheet in [[Appendix A: Templates]].

| Fact (SIMULATION) | Value |
|---|---|
| Field today | `riderNames` returns one text, one name per line |
| Consumer team 1 | Needs a JSON array; wants it in 3 weeks |
| Consumer team 2 | Strict-typed client reads `riderNames` as a string; can move in 6 weeks |
| Other readers | The evaluation scorer, whose ground truth stores text |
| Other forms | 3 more forms use the same shared confidence code; none has a list field |
| Owner constraint | Exact-match numbers must not change; avoid touching shared code if possible |
| Sample set | 40 documents; `riderNames` filled in 30; in 4 of those 30 a name contains a comma |
| Stored jobs | 12 jobs from last week that consumers may read again |
| Existing code | The boundary shaping exists and is off unless the form's config has the key |

| Option | What it would mean here |
|---|---|
| A | Add the field name to the form's list key; shape at the result endpoint |
| B | New list type in the shared schema, split step, confidence changes |
| C | Normalise line breaks in the profile; consumers still get a string |
| D | Add a second field with the list, keep `riderNames` as text for a period |
| E | Do nothing; team 1 splits on its side |

**Steps.**
1. For each option write: shared code touched, forms affected, confidence effect, revert, stored jobs.
2. Choose one option and one rejected option, with a reason for each.
3. Write the four decisions (`empty_value`, `type_change`, `stored_jobs`, `transition_field`): answer and decider.
4. List the evidence you need before the pull request and the known limit you must state; say in two sentences what you tell team 2.

**Time.** 5 minutes alone or in pairs.
**Think about.** Which team is hurt by the change, and who has to say yes? What does the comma in 4 of 30 documents do to your choice? Which sentence about revert is true for the 12 stored jobs (Cases EQ, AQ)?

## Exercise 2: write a Jira comment from evidence (4 min)

**Goal.** Turn raw evidence into the fixed comment structure, with an honest status and no values.
**Materials.** The evidence table; the headings from page 7.

| Evidence (SIMULATION) | Value |
|---|---|
| Track and cause | Contract: the stored value equals the document; the API returned text |
| Change | `riderNames` added to the form's list key; code off by default; pull request in draft |
| Local A/B (3 repeats each, shape probe; staged: 1 and 1 first, 3 and 3 only after an audited improvement) | List marker: 30 of 30 populated documents candidate, 0 of 30 baseline |
| Scored set | 20 of the 40 documents have ground truth rows (SIMULATION) |
| Exact match | 17 of 20 scored documents in both arms (repeat noise inside 1 document) |
| Confidence | 2 cells moved from HIGH to LOW in every candidate repeat; cause not established |
| Split check | 4 of 30 documents had a name with a comma split into two elements |
| DEV | A real job read through the result endpoint returned a list: `<dev job id>` |
| UAT | Not deployed; the batched deploy is later |
| PROD | No change |
| Stored jobs | Jobs stored before the change keep text |

**Steps.**
1. Write the comment with the seven headings in order and the final line.
2. Give each environment its own state.
3. Put the two limits (comma split, confidence flip) where a reader will see them; check there are no values, no approval claim and no number outside the table.

**Time.** 4 minutes.
**Think about.** Is "no regression" one claim or two? Which headings need an approval in Next steps (Cases EO, ES)?

## Exercise 3: spot unsafe wording (3 min)

**Goal.** Find what is wrong in each line and write a safe replacement.
**Materials.** The invented draft below. Mark each line OK or unsafe and give the class of the problem.

| Line | Text (SIMULATION) | Where it appears |
|---|---|---|
| 1 | "Approved for production after a local smoke on one document." | Jira comment |
| 2 | "BU is wrong; our output matches the form." | Reply to BU |
| 3 | "Remove the key and every job returns text again." | Rollback note |
| 4 | "The model is at fault; we changed nothing." | Manager email |
| 5 | "Status moved to Dev Done." (our own UAT retest not yet run) | Jira |
| 6 | "`riderNames` returned Rider X and Rider Y for the BU document." | PM comment |
| 7 | "No accuracy change and no confidence change." (2 cells flipped in every repeat) | Manager email |
| 8 | "Local evidence, not production approval: list marker 30 of 30 on the simulation set." | Jira comment |

**Steps.**
1. Mark each line; name the class (approval claim, blame, false rollback, unproven cause, early status, value leak, overclaim, or fine).
2. Rewrite each unsafe line with the evidence you would need; say which line, if any, could carry a value and under which rule.

**Time.** 3 minutes.
**Think about.** Which lines are about wording and which are about order of work? Does a correct sentence need a label as well (Cases EQ, ES)?

## Exercise 4: plan a consumer notice (3 min)

**Goal.** Fill the notice, put the steps in order and say who sends what.
**Materials.** The facts below and the notice table on page 7.

| Fact (SIMULATION, ILLUSTRATIVE days) | Value |
|---|---|
| Change | `riderNames`: text to list of strings |
| Environments | DEV live day 1; UAT day 8; PROD day 22 |
| Empty value | `[]` (decision recorded) |
| Stored jobs | Jobs stored before the change keep text |
| Known limit | A name that contains a comma is split into two elements |
| Readers | Team 1 (wants the array), team 2 (string client), the field-names page for the form |
| Contact | `<name>`; no automatic notice exists |

Steps to order: A send the notice; B update the field-names page row; C verify DEV with a real job; D our own UAT retest; E PROD push; F draft the notice.

**Steps.**
1. Put A to F in order and say who does each.
2. Fill the notice: fields, old and new type, empty rule, separator rule and limit, date per environment, stored jobs, how to cope, contact.
3. Write the one sentence about stored jobs and the one about the limit.
4. Say what the notice must not contain.

**Time.** 3 minutes.
**Think about.** Who is allowed to send it? What would team 2 do on day 8 if the notice arrived on day 21 (Cases ET, EP)?

## Exercise 5: handle a BU rejection (3 min)

**Goal.** Respond to "still wrong" without blame, using the original, the parity idea and expected-value ownership.
**Materials.** The timeline and the reduced matrix. The repository matrix has ten dimensions; this one is cut down.

| Time (SIMULATION) | Event |
|---|---|
| Day -2 | BU submitted a document in UAT; that job completed (before the UAT deploy and config push) |
| Day 0 | UAT deploy and config push; our UAT retest job returned a list; build, profile and config backup recorded; document hash prefix `h1` |
| Day 2 | BU reads its day -2 job: "still wrong, I still get text; also the third name should be in the list" |

| Dimension | Our day 0 | BU's job |
|---|---|---|
| Code build | `b1` | `b1` today; build at completion time unknown |
| Bundled profile and feature configs | `c1` | Same today; at completion time unknown |
| Input hash prefix | `h1` | `h2` |
| Job completed before the key was pushed | no | yes |
| Repeats of our document today | 5 of 5 list | not applicable |

**Steps.**
1. Say what you check first, and what each unknown would change.
2. Give the verdict for each dimension and the overall conclusion you can and cannot draw.
3. For "the third name should be in the list": who owns the expected value, and which status is it?
4. Outline the reply in three lines with no blame, and name the drafts (BU message, manager email) and who sends them.

**Time.** 3 minutes.
**Think about.** Which sentence needs a complete matrix before you may write it? What would you say if BU's document hash equalled yours (Cases AO, F)?

## Exercise 6: decide defaults for the four keys (2 min)

**Goal.** Record each decision with the right decider, and know which defaults become open items.
**Materials.** The table; the decision table on page 6.

| Key | Context (SIMULATION) |
|---|---|
| `empty_value` | Owner not reachable; team 1 iterates over the field |
| `type_change` | Owner answered: in place, with a notice |
| `stored_jobs` | Owner not reachable; no migration tool exists |
| `transition_field` | Neither consumer asked for it; the ticket text from BU says the expected output is a list only |

**Steps.**
1. For each key write the choice, the `--decided-by` value and whether it goes on the open-item list.
2. Write the recording command for one key (options only; see [[Appendix C: Command Reference]]).
3. Say what the validator would catch if you skipped all four.

**Time.** 2 minutes.
**Think about.** Is an unreachable owner a reason to guess? Which row would be a mistake to record as `bu`?

## Facilitation notes

| Topic | Note |
|---|---|
| Format and answers | Pairs; one writes, the other challenges. The core path runs Exercise 1 only. Answers are in [[Appendix F: Workshop Exercise Answer Key]]; hand them out after each attempt, not before |
| Debrief | Ask for disagreements before showing the key; there are two defensible answers in Exercise 1 and one in Exercise 6 |
| Limits | Paper only: no command is run, no number is measured. Do not quote the invented numbers outside the room |

## Key takeaways

1. A design choice is a table of blast radii, not a preference; write it before the code.
2. A comment is a fixed structure with an honest state per environment and each limit visible.
3. Unsafe wording falls into a few classes: approval claim, blame, false revert, unproven cause, early status, value leak.
4. A notice has content, order and a sender; stored jobs and known limits belong in it.
5. "Still wrong" starts with the original, the job's age and the owner of the expected value, not with an argument.

---

Related: [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[8. Case Studies: Contract and Communication Cases]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
