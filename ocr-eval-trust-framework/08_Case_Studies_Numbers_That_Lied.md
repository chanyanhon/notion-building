# 8. Case Studies: Numbers That Lied

Navigation: Previous: [[7. Comparators, Scorers and the Noise Rules]] | [[Home]] | Next: [[9. Live Demo: The Eval Trust Demo Repo]]

---

**Time:** 10 minutes. Tell three or four cases in full (A, B, C and AP make a good set) and point to the index for the rest.
**Say this:** "In every case here the number was wrong because the measurement was wrong, not because the model was. Each time one recorded check would have shown it: a ledger, a gate with named documents, a scope count, a pinned version. None of those checks was clever. They were bookkeeping."

Cases are told by letter, without tickets, hosts, document values or job ids. Facts come from the repository, the dataset ledgers and the project notes at the time of writing. Some counts are rounded ("about 40"). Where a figure is from one case only, the case says so.

## Case A: the label that became a rule

- **Symptom.** The form-title field was LOW on every local result of a medical form. The match type was fuzzy every time.
- **Cause.** The ground truth carried a one-character typo in the title on every row. A `pin_by_pattern` rule in the deployed profile had been written from that ground truth and rewrote the extracted title to the wrong label. The validator read the image correctly, so the two values differed by one character, fell to a fuzzy match, and fuzzy is LOW by design.
- **Chain.** wrong ground truth, wrong post-processing rule, forced wrong value, LOW confidence.
- **Fix.** First, a new frozen ground-truth version fixed the label: one `replace_exact` change record, an exact count (44 rows), confirmed by an owner rule while the BU reply was pending. The record names a pipeline probe as evidence; a probe alone cannot freeze a version. Then BU said the title was not needed: the pin was removed and a later version dropped the column (`drop_column`).
- **Result (one case).** The pin removal was tested as an A/B with 3 baseline and 3 candidate repeats over about 40 documents: title HIGH went from 0 to all of them, no document worse.
- **Rule.** A wrong label can propagate into configuration. Check the profile whenever ground truth changes. A fix to ground truth is a new version, not an edit.
- **What would have caught it.** Reading a LOW rate of 100 percent on one field as a question about the label, and checking every rule that carries a literal value against the image rather than against ground truth (series guidance, not a repository rule).

## Case B: the fix that fixed one document

- **Symptom.** A model switch for the second lane read the reported document 3 of 3 times with HIGH confidence.
- **Cause.** On the full release (13 documents, 3 baseline and 3 candidate repeats) the target field got worse on 7 of 13 documents. Four went from 3 of 3 to 0 of 3. Escaped HIGH-wrong rose from a range of 3 to 6 up to 8 to 12, and p95 latency from 27.5 s to 35.6 s.
- **Result.** The gate failed and nothing shipped (the project notes also record that the model change was not permitted).
- **Rule.** A pass on the reported document proves nothing about the rest. Check every document.
- **What would have caught it.** The protocol of page 6: stage 2 and the per-document list show the damage that a run on the reported document alone cannot.
- **Omitted figure.** An older version of this page quoted a canonical accuracy move of 0.91 to 0.90 for this case. We could not source it from the project notes, so it is omitted.

## Case C: the test that measured nothing

- **Symptom.** The BU regression case passed.
- **Cause.** The form's evaluation policy skipped the two fields BU had confirmed. The BU pass scored **zero** fields on the broken build and on the fix. The case could never fail, so it protected nobody.
- **Fix.** The confirmed fields were removed from the skip list, after asking the owner, because that also changes the scoring of the frozen release. The case was then proved to work: on the old build it must show a blank false positive or a miss, on the fix it must not.
- **Rule.** The promotion tool now refuses a confirmed field that the policy skips, with the message that the case would score 0 fields. The ledger refuses a change to such a field for the same reason. After every promotion, read how many fields the BU pass scored: it must equal the number of confirmed fields.
- **What would have caught it.** A regression test needs its own regression test: a run on the known-bad build.

## Case AP: the release copy that was older

- **Symptom.** Correct output was scored wrong for a field.
- **Cause.** The release's copy of the ground truth lacked fields added to the frozen dataset later, so the answer side of that cell was blank.
- **Fix.** Pin the newest frozen version from the lineage, with its hash and counts. The case tooling now warns when a plan pins an older version, and `case.py validate` fails until the owner's choice is recorded as a `dataset_version` decision. The manager snapshot runner stops when a newer frozen version exists, unless `--accept-release-ground-truth` is passed and the reason is written in the review note.
- **Rule.** Never choose a dataset by name, date or memory (Case BI: the same mistake, plus a swapped pin format that blinded the check). Search for stale pins after each new frozen version.

## Case AG: the average that hid one document

- **Symptom.** A second-lane crop with generic hints raised correct reads on the main test from 12 or 13 to 19 of 21. Blank false positives stayed at 0 and the other metrics were unchanged.
- **Cause.** The per-document list showed one document with a different printed layout that got worse: its table sat at a different height than the crop assumed.
- **Result.** The gates passed with an accepted trade-off. The owner accepted the regression in writing; no approval was claimed.
- **Rule.** Print the per-document list before any PASS. Name the document and its failure class.

## Case AQ: lists scored as text

- **Symptom.** Fields that the API returns as lists were scored as text, as the case notes record.
- **Cause.** Ground truth keeps the pipeline text; the API returns a list. Compared as raw values, a correct list is a mismatch.
- **Fix.** The scorer now splits both sides with the service separators before comparing, so shape alone never makes a cell wrong (the comment in the policy code says the same).
- **Rule.** Rule out a scoring artifact first, then touch the pipeline.

## Case O: a ledger that took the new columns

- **Symptom.** A field mixed a date with a "not scheduled" text; ground truth had to gain columns without customer values entering git.
- **Fix (ledger version, frozen on an owner rule).** `add_column` for a new checkbox field (header only); `fill_from_file` for the few documents where the box is marked, from a git-ignored source file whose name, hash and cell count are recorded; `drop_column` and `add_column` to rebuild the old field as date-only; `replace_from_file` for three birth-date cells written in era shorthand and converted to ISO.
- **Rule.** Values live in git-ignored source files. The ledger records names, hashes and counts. Every change needs a user decision in the case and a confirmation level.

## Case I: how much does "zero" prove?

- **Symptom.** An intermittent validator-only suffix appeared on 3 of 40 real jobs (2 of 30 on DEV, 1 of 10 on UAT) and could not be shown by a local run.
- **Fix.** A shared prompt change, checked on real jobs: 0 of 60 in the first environment and 0 of 10 in the next.
- **Reading.** 2 of 30 before against 0 of 60 after is a one-sided p of about 0.11 (computed from those counts). The owner accepted it as sufficient. State the counts and the p-value, and say what stays open.

## Case R: two truths for one document

- **Symptom.** On one release document the frozen ground truth and a human evaluation disagreed on one handwritten character.
- **Fix.** The frozen file was not edited. The owner's reading was recorded as a decision and the document counts as an accepted regression against ground truth, while a second-lane crop read the owner's version in 3 of 3 runs.
- **Rule.** Ground truth changes by a new version with a confirmation; disagreement is recorded as a decision, not fixed in place.

## Smaller stories (one line each)

| Case | Lesson |
|---|---|
| S | A width-only difference is already equal after normalisation, so the real cause of a LOW was recognition. No rule shipped. |
| AB | An A/A control showed escaped HIGH-wrong moving with any prompt edit (14, 14, 17 against 12, 13, 13). Page 7. |
| HN | The same hint scored 15 of 16, then 6 of 16 in a later session on one document. Compare only within one session. Page 6. |
| HO | A diagnostic probe took the reported document from 0 of 16 to 14 of 16 and 3 of 5 release documents from 8 of 8 to 0 of 8. A probe is a hypothesis. Page 6. |
| HP | An older arm was searched for in cleaned scratch folders and rerun although the tracking store held it. Look in the store first. Page 7. |
| HA | A note said exact, canonical and normalised all count as correct; true of the deployed comparator only. Page 7. |
| W | A validator model upgrade lowered the LOW rate with the gates passed. Told in the package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk". |
| X | Full-width against half-width characters were fixed by a deterministic rule, not by wording. See the package "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First". |
| Q | A settings change was read once per warm container: the arm never ran the new model. Check the effective value. Page 7. |
| AU | The harness rendered images larger than production did. Input parity belongs to the contract. Page 7. |
| CS | A validator-only run hung at concurrency 6; the rule is a cap of 3. Page 7. |

## Who should care about which case

| Reader | Cases | Question to ask |
|---|---|---|
| Director or manager | B, AG, AP | "Which documents paid for this gain, and which version is this?" |
| PM or BU liaison | C, A, O | "How many fields did the regression case score, and who confirmed the label?" |
| AI engineer | HN, HO, I | "Was the comparison in one session, and how much does zero prove?" |
| QA or auditor | C, AQ, R | "Can this test fail, is the scorer artefact ruled out, and where is the decision recorded?" |

## Case index

Every letter used on pages 1 to 10, with the one-line story and the pages. Pages are page numbers; Home is `Home`; `A7` is Appendix G. The master registry of letters lives in the series kit.

| Letter | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | 1, 2, 4, 8, 10 |
| AB | An A/A control: rewording an unrelated row moved escaped HIGH-wrong | 1, 6, 7, 8 |
| AG | The aggregate gain hid one printed-layout regression; accepted in writing | 1, 7, 8, 10 |
| AP | The release copy of ground truth lacked later fields; correct output scored wrong | 1, 2, 8, 10 |
| AQ | List fields returned as lists but scored as text | 5, 7, 8 |
| AU | The harness rendered images larger than production | 1, 2, 7, 8 |
| B | A fix passed the reported document and made 7 of 13 release documents worse | 1, 6, 8, 10 |
| BI | The "newest dataset" was chosen by name, date or memory | 1, 3, 4, 8 |
| C | A regression case scored zero fields because the policy skipped them | 1, 3, 6, 8, 10 |
| CS | Validator-only run hung at concurrency 6; cap of 3 | 7, 8 |
| DG | A name-spacing convention of the ground truth was handled by an evaluator rule, not by post-processing (a letter from the onboarding package) | 5 |
| HA | A note said all three match types count as correct; true of the service comparator only | 1, 2, 5, 7, 8 |
| HB | One document reported on two tickets, promoted per field so it is run and counted once | 3 |
| HN | The same hint scored 15 of 16, then 6 of 16 in a later session | 6, 7, 8 |
| HO | A probe fixed the reported document and broke 3 of 5 release documents | 6, 8 |
| HP | An older arm was rerun although the tracking store held it | 7, 8 |
| I | Intermittent suffix; 0 of 60 after against 2 of 30 before | 6, 8 |
| O | Ground-truth columns added through ledger operations | 4, 8 |
| Q | A settings change was read once per warm container; the arm never ran the new model | 7, 8 |
| R | Frozen and reviewed truth disagree on one document; decision recorded | 4, 8 |
| S | A width-only difference was already equal after normalisation | 5, 7, 8 |
| W | A validator model upgrade lowered the LOW rate with the gates passed | 8 |
| X | Width characters fixed by a deterministic rule, not by wording | 8 |

## Key takeaways

1. In every case the measurement was wrong before the model was: a label, a skip list, a stale copy, a scorer, a session.
2. Each failure was caught or would have been caught by a recorded check: a ledger record, a named-document list, a scored-field count, a pinned version.
3. The checks are bookkeeping, not cleverness. The cheapest is to say which version, which comparator and how many repeats next to every number.
4. A passed gate with an accepted trade-off is a decision with a name and a date, not a quiet override.
5. Where a case ends with an unknown, write the unknown.

---

Related: [[1. Why Our Numbers Cannot Be Trusted]] | [[4. Ground Truth Governance]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Comparators, Scorers and the Noise Rules]] | [[Home]] | Next: [[9. Live Demo: The Eval Trust Demo Repo]]
