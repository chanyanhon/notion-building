# 8. Case Studies: Surprises We Met on the Way to Production

Navigation: Previous: [[7. Rollback and Its Honest Limits]] | [[Home]] | Next: [[9. Live Demo: The Release Gate Demo Repo]]

---

**Time:** 10 minutes. Tell three or four cases in full (AJ, AK, AL and AN make a good set) and point to the index for the rest.
**Say this:** "Every case here has the same shape: something we believed about an environment was not true, and nothing in the process made the difference visible. For each one I give the symptom, the cause, the fix and the rule, and then the control that would have caught it. None of them needed a clever tool; they needed one recorded check."

Cases are told by letter, without tickets, hosts or values. Facts come from the repository and its notes at the time of writing; where a case ends with an unknown, it says so.

## Case AJ: one form, two tables

- **Symptom.** A new form was pushed to DEV. The first real job failed with "feature config not found" although the profile loaded.
- **Cause.** Only the profile script was run. Feature configs live in a separate table with a separate script. The form had been reported as ready before a job ran.
- **Fix.** The two missing feature-config items were pushed and read back. The profile script now prints a reminder, and the deployment checklist has a line for it.
- **Rule.** A form is pushed only after both scripts; check that the form's folder under the feature configs exists before calling it ready.
- **What would have caught it.** Step 9 of page 6 (a real job) or a backup count for the second table.

## Case AK: the branch pushed before its code

- **Symptom (risk).** The question "do we need to roll back the database?" after a feature branch was pushed to the shared DEV table.
- **Cause.** The branch held new keys and a changed flag; the deployed code was older.
- **Finding.** The new keys were inert on the older code. One changed post-processing flag for a default profile was not: it would have changed live behaviour. Two items were patched back by a one-off script.
- **Rule.** Compare the full payload against develop, not only the new keys; never push from a feature branch or a ticket worktree; push after the code is live, from a clean checkout of the merged branch.
- **What would have caught it.** A backup immediately before the push and a diff after it; the clean-checkout rule.

## Case AL: the number that failed only on the real database

- **Symptom.** A post-processing rule crashed with an invalid-format error, only when the profile came from the database.
- **Cause.** The database returns numbers as decimals. Local JSON files and hand-built test data hold plain numbers, so every test passed.
- **Fix at the time.** A narrow cast in the one rule. The owner declined a conversion in the shared store because of its reach across all forms.
- **Today.** On current develop the read code of both stores converts decimals to plain numbers, and the check script has a conversion and a test (verified in the code at the time of writing). The lessons file still tells the older story: see Case AT.
- **Rule.** Run the local smoke against the database copy at least once before calling a new form tested, and test with a decimal-bearing fake.
- **What would have caught it.** A test on the real path.

## Case AM: copied values in deployment files

- **Symptom.** A static audit of the DEV and UAT deployment files returned "blocked".
- **Cause.** Values copied between environments: a UAT service pointed at the DEV message broker, and another lacked an explicit secret id.
- **Fix.** The files were corrected, according to the notes; we did not re-audit them for this series.
- **Open.** The audit's runtime evidence (image digest, pod environment, connectivity) was marked pending, so we cannot say the cluster matches the files.
- **Rule.** Audit the deployment files with a structured script, then collect runtime evidence before UAT is called ready. No automatic pipeline step runs the script; a person does.
- **What would have caught it.** A parity audit before the first UAT deploy.

## Case AN: the test run that hit the real service

- **Symptom.** A full test suite of the service failed with 69 failures in confidence and profile-router tests.
- **Cause.** The shell that ran it had a cloud login exported. The application's start-up code then called the real settings service, secrets and database instead of the test doubles.
- **Fix.** Unset the login before the tests: 0 failures. An older mirror image existed: tests failing when no credentials were present.
- **Rule.** Set the login inline for the one command that needs it, never export it for a session, and unset it before the suite.
- **Why it belongs in a release chapter.** The same exported login steers the init scripts (page 6): it decides which environment a push lands in.
- **What would have caught it.** A habit, or a test fixture that refuses to run with a login present.

## Case AO: passed UAT, failed again, cause unknown

- **Symptom.** A ticket closed after passing UAT failed again in later repeated runs.
- **Checked.** The image hash was the same, the deployed config matched git and the input matched.
- **Cause.** Not identified at the time of writing.
- **What changed in the process.** A rule to repeat BU cases three times as separate runs, a parity proof before any blame, and release scenario R09. The report wording is "not identified", not "flaky".
- **Rule.** Prove parity (hash, config, trace) before assigning responsibility; an unexplained failure stays unexplained in the record.

## Case AP: the release copy of the ground truth was older

- **Symptom.** Correct output was scored wrong for a field.
- **Cause.** The release's copy of the ground truth lacked fields added to the frozen dataset later, so the cell was blank on the answer side.
- **Fix.** Pin the newest frozen version by its lineage, with its hash and counts. The snapshot runner stops when a newer frozen version exists unless the user accepts the older one with an explicit option.
- **Rule.** Never choose a dataset by name or date; stale pins are searched for after each new frozen version.

## Case AQ: lists scored as text

- **Symptom.** Several tickets looked wrong in UAT.
- **Cause.** The endpoint returns list fields as lists of strings; the comparison treated them as one text.
- **Fix.** The policy scorer splits both sides. The release kit's own cell comparison is not mixed into the same table.
- **Rule.** First question for a wrong cell: is it a scoring artifact? Never mix counts from two scorers.

## Case AR: the false rebase error

- **Symptom.** A rebase failed with "would be overwritten" on a clean tree, repeatedly.
- **Cause.** Tracked files with a literal `*` in the name (the wildcard feature configs) trip the rebase.
- **Fix.** A merge when the diffs do not overlap.
- **Rule.** Do not retry a deterministic failure; remember it when choosing how a promotion is completed (page 4).

## Case AS: schema ahead of data

- **Symptom.** The result schema showed a field; the stored data held null for it.
- **Cause.** The API and the worker are separate deploy releases of one repository and were rolled independently; one was behind. A branch could also have been deployed by hand.
- **Diagnosis order.** The job trace, then the stored result, then the image history.
- **Fix needed:** redeploy both releases from one image.
- **Rule.** Record "code deployed (API and worker)" as a gate and compare both builds before blaming code or config.

## Case AT: the notes that were older than the code

- **Symptom.** While preparing this series, three sentences in the notes did not match the code. The lessons file says the check script crashes on decimals and that the owner declined the shared-store fix; the code today has both a conversion in the check script and one in the stores. The release agent says two tools support only DEV and UAT; both scripts accept `prod` as an environment choice.
- **Cause.** Notes are written at one date; code moves. The agent's planned-improvement list also still lists a production section of the profile file, which now exists.
- **Fix.** Report the discrepancies to the owners; here, say "at the time of writing".
- **Rule.** When a note and a script disagree, the script wins, and the note gets a ticket. Do not repeat a stale sentence on a slide. Whether the production login really works with those scripts was not tested.

## Cases told elsewhere

Case B (a fix that passed its own document and failed the full release set) is told on page 1 and Case C (a policy that skipped every field) on page 5. Case Q (a setting read once per warm container) is on page 3.

## A pattern without a letter

Several merged config changes have waited for a production push window. We cannot quote the current number: the state changes daily and is not recorded in this series. The pattern matters because "merged" and "deployed" are different words (page 1), because a waiting change can be pushed with a stale checkout, and because a wait lengthens the gap between UAT evidence and production. Guidance: keep a dated list of merged and not pushed changes per environment, and re-check the date of the evidence before the push.

## Case index

| Case | One-line story | Lesson | Pages |
|---|---|---|---|
| AJ | New form pushed with the profile script only; first job failed on a missing feature config | A form needs both tables; test with a real job | 1, 3, 6, 7, 8, 9, 10 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | Push only from a clean checkout of the merged branch; back up and diff | 1, 2, 3, 6, 7, 8, 9, 10 |
| AL | Decimal numbers crashed a rule only on the real database path | Test the real path; read the code, not an old note | 1, 8, 9, 10 |
| AM | A UAT service pointed at the DEV broker and lacked a secret id (copied values) | Audit deployment files, then gather runtime evidence | 4, 8 |
| AN | Test suite with an exported cloud login hit the real service (69 failures) | Set the login inline per command; unset before tests | 6, 8, 10 |
| AO | A ticket that passed UAT failed again in repeats; image, config and input matched; cause unknown | Prove parity first; write "not identified" | 5, 7, 8 |
| AP | The release copy of the ground truth lacked later fields; correct output scored wrong | Pin the newest frozen version with its hash | 5, 8, 10 |
| AQ | List fields returned as lists but scored as text | Rule out a scoring artifact first | 5, 8, 10 |
| AR | Rebase failed falsely on tracked files with a literal `*` in the name | Merge, do not retry | 4, 8 |
| AS | API and worker on different builds; schema showed a field, data held null | Record both builds before blaming code or config | 1, 8 |
| AT | Notes (lessons, agent file) disagreed with the current code | The script wins; file a documentation bug | 8, 10 |
| B | A fix passed its document 3 of 3, but 7 of 13 release documents got worse | The gate is the full set against a baseline | 1, 8, 10 |
| C | A BU regression case scored zero fields because the policy skipped them | A pass on zero fields proves nothing | 5, 8 |
| Q | A settings change on another service was read once per warm container | Verify the effective value in the runtime log | 3, 8 |

## What the cases share

| Control | Cases it would have caught |
|---|---|
| Both tables pushed and read back | AJ |
| Clean checkout of the merged branch; backup and diff | AK |
| A test on the real path | AL, AN |
| Parity audit with runtime evidence | AM, AO, AS |
| Pinned frozen dataset and policy scorer | AP, AQ, B, C |
| Check the notes against the code | AT |

## Key takeaways

1. Most surprises are an unrecorded difference between what git says and what an environment holds or runs.
2. A form needs both pushes, a real job, and a clean checkout of the merged branch.
3. Test the real path: the database, the real login and the real deploy order behave differently from local files.
4. Rule out scoring and dataset artifacts before blaming the product (Cases AP, AQ).
5. When the cause is unknown, write "not identified" and keep the parity proof; do not call it flaky.

---

Related: [[1. Why Config Changes Hurt More Than Code Changes]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Rollback and Its Honest Limits]] | [[Home]] | Next: [[9. Live Demo: The Release Gate Demo Repo]]
