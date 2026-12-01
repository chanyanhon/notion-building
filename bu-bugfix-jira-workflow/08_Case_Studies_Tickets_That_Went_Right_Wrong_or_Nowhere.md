# 8. Case Studies: Tickets That Went Right, Wrong or Nowhere

Navigation: Previous: [[7. Architecture in Four Boxes]] | [[Home]] | Next: [[9. Live Demo: The Bugfix Workflow Demo Repo]]

---

**Time:** 10 minutes. Tell four or five cases in full (F, H, J, GN and AO make a good set) and point to the index for the rest.
**Say this:** "Every ticket ends in one of three places: a fix that shipped, a fix that was rejected, or no change at all. All three are legitimate outcomes if the evidence is on file. The cases here show how the workflow turned each ticket into a recorded outcome instead of an argument."

Cases are told by letter, without tickets, job ids or values. Facts come from the repository, the project notes and the sister presentations at the time of writing; numbers are copied from those records, belong to that one case, and are not a promise for the next. Where a story rests on a note and not on code, it says so. The "closest scenario" column is our reading of the scenario table in the repository, not a label stored in a case.

## Overview

| Case | Outcome | Track or lever | Closest scenario |
|---|---|---|---|
| F | Shipped (contract) | Shape at the API boundary behind a config key | S02 |
| G | Shipped (config only) | Crop band edge | S01 |
| J | Shipped (second-lane crop) | Second reader beat prompt edits | S01 |
| W | Shipped (validator model) | Staged repeats, gates passed | S17 |
| V | Shipped (crop scope and hint) | Lane B scope | S01 |
| GN | Not shipped (probe rounds rejected) | Escalation loop, three rounds max | S06 |
| D | Stopped by decision | Handwriting limit | S06 |
| E | Nothing shipped | Not reproducible on current build | S04 |
| H | Not reproduced; retest requested | Wrong job id | S04 |
| P | Contract change request | No defect | S12 |
| AO | Cause not identified | Parity proof | S25 |
| N, O | Ticket split (N); ledger columns (O) | Owner decision, dataset ledger | S09 |

## Case F: right value, wrong shape

- **Report.** A consumer said a list-like field was wrong.
- **First look.** The stored value matched the document: the value was one text with items separated by line breaks; the consumer needed one list element per item.
- **Track.** Contract (page 3). Two or three design options were written down with their blast radius before any code. A first design put list types inside the pipeline (schema, bundle, confidence code) and was rejected; the chosen one shapes the value at the API boundary behind a per-form feature-config key and keeps the pipeline in text.
- **Evidence.** According to the extraction package, on 44 documents the field was a list in 44 of 44 outputs against 0 of 44 before, in 3 of 3 interleaved repeats, with exact match to ground truth unchanged within noise.
- **Decisions asked.** Empty value as `[]` or null; a type change; stored jobs; a transition field. Each was recorded with the decision command.
- **Rule.** Compare the stored value with the document first, then choose the track. Consumer-facing choices belong to the owner.
- **What would have caught it.** The first question of the track decision: is the value right?

## Case G: config was enough

- **Report.** Three table fields came back empty at HIGH confidence in one production job.
- **First look.** The empty fields carried HIGH confidence, and the second lane's crop showed only other sections of the page: the band missed a layout variant where the table sits higher, and the second lane's null replaced a correct whole-page value.
- **Lever.** Cheapest lever first (page 5): moving the band's top edge in the profile. No build was needed; the profile comes from the database.
- **Evidence.** In the experiment the table cells improved slightly and no other cell got worse; the reported document read correctly. A parity test now asserts that both known layouts fall inside the band.
- **Rule.** A crop calibrated on one layout is a latent bug. Empty with HIGH plus a crop that shows other sections: look at the crop first.

## Case J: edits were contagious, the second reader was the lever

- **Report.** A hand-drawn ring mark came back null although the ring was visible.
- **Ladder.** Every edit to the shared whole-page prompt was either ineffective or contagious: a schema-description change fixed the document and added blank false positives; a literal-mark row fixed it and worsened four other fields.
- **Lever.** A second-lane crop for the mark. The reported image read right in 3 of 3 with HIGH confidence, accuracy stayed within the baseline range and p95 rose by about 18 percent, which the owner accepted.
- **Rule.** When edits to a shared prompt move other fields, stop editing it and give the field its own reader.

## Case V: the second reader that invented a name

- **Report.** A name field was filled although the form showed an erased name.
- **Cause.** The second lane read leftover ink of the erased name; its crop also covered form art.
- **Lever.** Crop scope and a hint, checked on both layouts.
- **Rule.** A new reader needs its own blank and erased-ink checks, not only the reported document.

## Case W: the lever at the validator

- **Report.** Many LOW flags were false alarms: the validator was wrong where the primary read was right.
- **Lever.** A change of the validator model only, with staged repeats (1 plus 1, then 3 plus 3) and the gates of page 5.
- **Evidence.** In the confidence package the LOW rate fell from about 9.7 to about 3.5 percent with HIGH precision not lower and all gates passing.
- **Rule.** A lever at the validator changes the review queue without touching extraction. Say which metric moved.

## Case GN: three rounds of probing, nothing shipped

- **Report.** A field still failed after the second lane, a higher DPI and two hint attempts.
- **Method.** The escalation loop (page 5): view with a diagnostic arm, adjust one hint, predict without the diagnostic field in one pass, audit, extra runs on release documents, then repeat or stop. Three rounds at most.
- **Evidence (agent file examples).** One candidate hint scored 15 of 16 in one session and later 6 of 16: results drift between sessions, so a candidate and its baseline are comparable only in the same session. Another candidate passed 15 of 16 on the reported document while one release document fell from 8 of 8 to 0 of 8 on a whitespace-only difference.
- **Outcome.** Recorded as a negative result with the hint hashes, repeat counts and the named regression; the field stays LOW and goes to review unless the owner decides otherwise.
- **Rule.** A probe pass is a hypothesis, not a fix. A pass on the reported document with a regressing release document is not effective.

## Case D: stopped by decision

- **Report.** A handwritten field stayed wrong across attempts.
- **Evidence.** Single-field changes could not beat the human baseline.
- **Outcome.** The owner decided to stop; LOW routes the cell to review; a verifier idea was deferred. Scenario S06 in the repository covers this outcome.
- **Rule.** "The model cannot read it" is a recorded result with the attempts listed, not a failure to be reopened silently.

## Case E: not reproducible on the current build

- **Report.** A field was wrong in a reported job.
- **First look.** The deployed config and the stored original run repeatedly on the current build.
- **Evidence.** Every repeat returned the expected value; the field stayed LOW as before because the validator reads one character differently, but the value was correct.
- **Outcome.** No change shipped; a documented negative result, closed with our own job id on UAT.
- **Rule.** The proof is the repeat count on the deployed build, not an opinion.

## Case H: the wrong job id

- **Report.** A sender said a field was wrong and quoted a job id.
- **First look.** The trace existed, but the stored original for that id did not show the field the report described. The sender's own image, run repeatedly on the deployed build, read correctly in every run.
- **Outcome.** `not_reproducible`; a retest requested; nothing shipped.
- **Rule.** Check that the original shows the reported field before any analysis; ask for the file or a correct id.

## Case P: no OCR defect

- **Report.** A report looked like an extraction defect.
- **Cause.** The form has no such field; the request was a new requirement.
- **Outcome.** Handled as a contract change request; the owner was asked whether a new output is wanted.
- **Rule.** Read the form before opening an experiment.

## Case AO: passed UAT, failed again, cause not identified

- **Report.** A ticket that passed UAT failed again later with identical image, config and input.
- **Method.** The parity proof matrix (scenario S25): the pass fingerprint taken at every UAT pass, then a read-only capture of the same items now, repeats on UAT and on a pinned local run, a question to the platform side.
- **Evidence.** Everything controlled matched; the determinism row failed. The cause was not identified at the time of writing.
- **Outcome.** The record says "not identified", with the list of what was proven identical. Repeating BU cases three times as separate runs became a rule.
- **Rule.** An evidence-based "unknown" is a valid outcome; "not our change" needs a complete matrix.

## Short cases

| Case | Story | Told on |
|---|---|---|
| N | One ticket with two bugs; the owner split it | here |
| O | Ground-truth columns were added through a ledger and a new frozen version | here, page 6 |
| C | A regression case scored zero fields because the policy skipped them | 6, 10 |
| AG | The aggregate gain hid one printed-layout regression; accepted in writing | 6 |
| AP | The release copy of the ground truth lacked later fields | 6 |
| R | Frozen and reviewed truth disagree on one document; owner truth recorded | 6 |
| BC | A commit landed on the shared branch and was moved afterwards | 7 |
| BO | Feature-branch config entered the mirror before the merge | 7 |
| BJ | A cloud-sync client wrote older files over newer ones | 7 |
| BA | Two replays by two model classes skipped routine steps | 10 |
| BH | A text matcher misses other spellings and non-shell tools | 10 |

## What the cases share

| Pattern | Cases |
|---|---|
| Reproduce on the deployed build first | E, H |
| The layer, not the wording, decided it | F, G, J, V |
| Stopped by evidence, not by tiredness | D, GN, E |
| A decision recorded in writing | F, P, D, AO |
| Blame replaced by a proof matrix | H, E, AO |

## Case index

| Case | One-line story | Lesson | Pages |
|---|---|---|---|
| AB | A/A control: rewording an unrelated row moved a count by itself | Read collateral against the baseline spread | 5 |
| AE | A crop ran, Lane B was null, and the merge kept the wrong Lane A value | Config is not always enough: a merge code change | 4 |
| AG | Aggregate gain hid one printed-layout regression; accepted in writing | Per-document list before any PASS | 5, 6, 8 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | Push only from a clean checkout of the merged branch | 3 |
| AN | A test suite run with an exported cloud profile reached the real service | Leave the cloud profile unset for runs and suites | 5 |
| AO | Closed ticket failed again with identical image, config and input; cause not identified | Parity proof; write "not identified" | 1, 4, 6, 8 |
| AP | Release copy of the ground truth lacked later fields; correct output scored wrong | Pin the newest frozen version with its hash | 6, 8 |
| AU | The evaluation harness rendered images larger than production | Harness input parity | 4, 5 |
| AW | An edited screenshot misled analysis; the stored original decided | Evidence: the stored original | Home, 1, 4 |
| AX | An expired job record; rerun on UAT with a new job id | Evidence: rerun | 1, 4 |
| B | A fix passed the reported document but made other release documents worse | The gate is the full set, not the reported document | 1 |
| BA | Two replays of one ticket by two model classes both skipped routine steps | Checklist, validator, hooks, commit-time check | 1, 8, 10 |
| BC | A commit landed on the shared branch and was moved afterwards | Worktree per ticket; hook asks | 3, 7, 8 |
| BD | A login expired, the trace never ran, no reason recorded | A skipped step needs a reason | 4 |
| BF | Checklist text older than the agent file (retired file, repeat count) | Compare text with the agent file and the code | 5 |
| BH | A text matcher misses other spellings and non-shell tools | Hooks are a seat belt, not a lock | 8, 10 |
| BI | The "newest dataset" was chosen by name, date or memory; a changed pin format blinded the check | Pin the version in the plan; the validator checks it | 5 |
| BJ | A cloud-sync client wrote older files over newer ones | Keep the workspace outside synced folders | 7, 8 |
| BL | Scratch scripts and value notes left in the evidence folder | Layout rule; scratch in a temporary folder | 1, 2 |
| BN | A trace tool wrote one fixed file name per ticket; the second job replaced the first | Label each output; copy before rerunning | 4 |
| BO | Feature-branch config entered the mirror before the merge and added silent failures | Sync after merge; rerun all suites | 7, 8 |
| C | A regression case scored zero fields because the policy skipped them | A pass on zero fields proves nothing | 6, 8, 10 |
| D | Handwriting limit; single-field changes could not beat the human baseline; stopped by decision | Record a stop with the attempts | 8 |
| E | Not reproducible on the current build; nothing shipped | Repeat counts are the proof | 4, 6, 8, 10 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key | Contract track; owner decisions recorded | 8 |
| G | A crop band missed the table on one layout variant; config-only fix | Look at the crop first | 8 |
| GA | The same hint scored 15 of 16 in one session and 6 of 16 in a later one | Compare only same-session, back-to-back arms | 5 |
| GB | Appending one sentence to a winning hint removed the win | Change one thing at a time; keep every hint file | 5 |
| GC | A hint reached 15 of 16 on the BU document while a release document fell from 8 of 8 to 0 of 8 | A BU pass with a regressing release document is not effective | 5 |
| GN | Diagnostic-probe rounds drifted between sessions and a release document regressed; nothing shipped | A probe pass is a hypothesis, not a fix | 8 |
| H | Wrong job id from the reporter; the stored original did not show the field | Check the original before any analysis | 1, 4, 6, 8, 10 |
| J | Hand-drawn ring mark read as null; shared-prompt edits ineffective or contagious; second-lane crop fixed it | Give the field its own reader | 8 |
| N | One ticket with two bugs; split by owner | Split by owner | 8 |
| O | Ground-truth columns added through a ledger | Dataset governance | 6, 8 |
| P | No OCR defect; the form has no such field | Contract change request | 8 |
| R | Frozen ground truth and reviewed truth disagree on one document; owner truth recorded | Record a decision; do not edit the frozen set | 6, 8 |
| V | Lane B invented a name from leftover ink of an erased name; crop covered form art | Crop scope and hint | 8 |
| W | Validator model upgrade lowered the LOW rate with gates passed | Staged repeats at the validator | 8 |

## Key takeaways

1. A ticket can end in a fix, a rejected fix or no change; all three are outcomes when the evidence is on file (Cases F, GN, E).
2. Reproduce on the stored original before anything else (Cases H, E).
3. The layer decides the lever: crop, second reader, validator or API boundary beat wording edits (Cases G, J, W, F).
4. Probe results drift; compare only within one session and name every regressing document (Case GN).
5. When the cause is unknown, write "not identified" with the proof matrix, never "flaky" (Case AO).

---

Related: [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Architecture in Four Boxes]] | [[Home]] | Next: [[9. Live Demo: The Bugfix Workflow Demo Repo]]
