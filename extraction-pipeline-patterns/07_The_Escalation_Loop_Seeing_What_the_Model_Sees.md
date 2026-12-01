# 7. The Escalation Loop: Seeing What the Model Sees

Navigation: Previous: [[6. Post-Processing Rules: The Deterministic Lever]] | [[Home]] | Next: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]]

---

**Time:** 8 minutes (3 minutes in the core path).
**Say this:** "When a hint, a crop and a higher resolution have all been tried and the field is still wrong, stop guessing wording. Look at what the model does: run the field many times, read its own listing of the characters, form one hypothesis, change one thing, and test it without the viewing aid. At most three rounds. Then either you have a candidate for the normal A/B, or you have a negative result and a question for the owner. Both are outcomes."

## When to enter the loop

The trigger in the repository's bug-fix procedure is exact: the field still fails after the second lane (Lane B), a higher DPI and two hint attempts. Before that, use the cheaper levers on page 2. Enter the loop earlier only if the cause is clearly not wording.

The loop applies to the accuracy track and to segmented profiles. It does not work on whole-page profiles, because their per-field text lives inside one prebuilt prompt and the probe asks only segments that already hint the target.

## The tool in one paragraph

The diagnostic probe (`ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`, logic in `ocr_eval_mlflow/src/ocr_eval_mlflow/diagnostics/field_probe.py`, method in `ocr_eval_mlflow/docs/field-diagnostic-probe.md`) loads a bundled profile from a service checkout and makes an in-memory copy with one extra text field, `<target>Diagnostic`, placed before the target. The model writes its analysis first and the answer second. The profile files are never edited, and the extra field never reaches the output or the confidence step. It runs two arms interleaved: `control` (the profile as it is) and `diagnostic` (with the extra field), at least 8 repeats per arm. Pass rates always come from the control arm; the diagnostic arm explains, it does not score. Options in the script: `--tag`, `--profile-id`, `--target`, `--image` (repeatable), `--gt-csv`, `--repeats` (default 8), `--allow-small-n` (wiring checks only, never quote it), `--arms`, `--hint-file`, `--segment-id`, `--out-dir`, `--country`, `--channel`. Appendix C has the command form.

## The loop

```mermaid
flowchart TD
  T["Trigger: Lane B, higher DPI and two hints all failed"] --> V
  V["1. View: control and diagnostic, 8+ runs each, read the summary then the raw file"] --> H
  H["2. Adjust: one general hint change, kept in a file with its hash"] --> P
  P["3. Predict without the field: control arm only, one batch of 8 on the reported document"] --> Q{"Clearly better than the same-session baseline?"}
  Q -->|no| D["Drop it, write the round down"]
  Q -->|yes| AU["4. Audit, then 16 runs on the reported document and 5 release documents x 8 runs"]
  AU --> R{"Any release document worse?"}
  R -->|yes| D
  R -->|no| C["Candidate: normal plan, staged A/B, gates, BU pack"]
  D --> N{"Round 3 done, or cause outside wording?"}
  N -->|no| V
  N -->|yes| S["Stop: negative result, ask the owner"]
```

| Round step | What you do | What you get |
|---|---|---|
| 1. View | Run both arms, at least 8 runs each. Read the summary, then read the raw file yourself (local only). Write one cause hypothesis in the case notes, without document values. | A direction to look: for example "the characters are seen correctly when listed, and the loss happens when the name is assembled" |
| 2. Adjust | One hint or prompt change that acts on the hypothesis. General wording only. Keep the text in a file and record its hash. | One variable changed |
| 3. Predict without the field | Control arm only, on a scratch copy of the profile that holds the new hint. One batch of 8 runs on the reported document, compared with the current-hint baseline from the same session. | Keep or drop; a result that is not clearly better is dropped |
| 4. Audit, then extras | Only for a candidate that improved. Read the raw outputs for the improved runs (is the gain real, not an empty or shifted output). Check the hint for document-specific wording and for conflicts. Write what you expect to regress. Then replicate to 16 runs and run 5 release documents of the same form, 8 runs each, per document against the baseline. | A per-document verdict |
| 5. Repeat or stop | Go back to step 1 with the new hint in place, or stop. | Another round, or a negative result |

A run that has no new result after about three times the normal time is stuck: kill it. The procedure gives about 12 seconds per call as the normal figure, so a batch of 8 takes about 2 minutes.

## What the summary shows

The summary holds lengths, classes and fingerprints, never the values. The failure class tells you which family of problem you have.

| Class | Meaning | Where it points |
|---|---|---|
| `exact` | Output equals the expected value | Reference |
| `empty` | Nothing returned | Crop, merge or null branch of a hint |
| `whitespace_only` | Equal after removing whitespace | A rule or the evaluator policy, not the model |
| `dropped_chars` | Only deletions against the expected value | Perception or a dropped last character |
| `extra_chars` | Only insertions | The model completes or invents |
| `substituted` | Same length, characters replaced | Look-alike characters; usually a perception limit |
| `mixed` | Several of these | Read the raw file |
| `unknown` | No expected value was given | Add a ground truth row |

The summary also records the hint hash, the model, an image hash prefix, the checkout state and, for each run, a short fingerprint so equal outputs can be counted without reading them. The raw file with the expected value, the got value and the model's listing is local only, is written with restricted permissions and is never pasted or committed.

## The observer effect

The extra field is a viewing aid and it changes behaviour. The probe tests this with Fisher's exact test on control versus diagnostic (two-sided, no extra library). It sets `diagnostic_changes_behaviour` when each arm has at least 8 runs and p is below 0.10.

**Case B, probe rounds (one case).** A handwritten institution name was one character short. In a self-test the control arm read it right 0 of 8 times and the diagnostic arm 6 of 8 (p about 0.007). A tempting idea: ship the extra field. A rerun with more runs gave control 0 of 16 and diagnostic 14 of 16 on the reported document, and on release documents control 40 of 40 and diagnostic 16 of 40, with three of five documents going from 8 of 8 to 0 of 8. The extra field fixed the reported document and broke the release documents. It was a viewing aid, not a lever.

## Overfitting and drift, seen in the loop

In the same case, five hint variants were tried across rounds. None passed both the reported document and the release documents. One variant scored 6 of 8, then 15 of 16, then 6 of 16 in another session. Another scored on the reported document and left one release document at 0 of 8 because the model inserted a full-width space between two groups of handwriting (class `whitespace_only`). A pass on the reported document with a regressing release document is not effective. Consequences:
- A candidate and its baseline are comparable only in the same session, back to back.
- Appending one sentence to a winning hint can remove the win: change one thing per round, keep every hint file.
- Record the hash of every hint, and do not edit a profile while a run uses it (a harness that reads a modified worktree profile can mislabel arms).

## After a probe pass: it is a hypothesis

A probe has one document, one profile and an owner-confirmed expected value. It finds candidates. A shipped change still needs the plan, the frozen-dataset A/B, the gates and the BU pack. The A/B is staged: run baseline once and candidate once; read the first pass; stop if it shows no improvement or an obvious gate failure; only if it improves, audit it and run the two extra repeats each, for 3 plus 3. Never launch 3 plus 3 automatically. Compare against the worst baseline run and against the spread of the baseline repeats. "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" defines the gates.

A local run also cannot prove everything. **Case I (one case):** an intermittent validator-only honorific suffix appeared in 3 of 40 real jobs (2 of 30 in the development environment, 1 of 10 in the next one; about 7.5 percent, the primary reading never) and did not show up in local runs. The proof was real jobs after the deploy: 0 of 60 in the development environment and 0 of 10 in the next one. At an unchanged rate of 7.5 percent, 0 of 60 would happen about 0.9 percent of the time. A local A/B has little power against a rare, validator-only effect.

## When to stop and ask

After 3 rounds, or earlier when the cause is outside wording (the merge, the validator, a different model), record a negative result and ask the user to choose: keep it as a known failure with LOW confidence, change the lever, or ask the owner about a model change. In one documented case the loop ran 5 rounds against the agent's cap of 3, and the user was asked to decide what to do with the result. **Case D** was stopped this way: single-field changes could not beat the human baseline on a handwritten surname, the owner deferred it to a later verifier design, and the LOW flag routes the field to manual review.

The procedure's wider stop-and-ask list, in plain words:

| Stop and ask when | Why |
|---|---|
| A variant changes more than one thing | You will not know which change worked |
| A result rests on one or two documents | One document is a hypothesis |
| A gate is unverified | You cannot call it a pass |
| The fix needs shared pipeline code | Wide blast radius: owner decision |
| A consumer-facing decision is unrecorded | The choice is the owner's |
| A newer dataset version exists than the one the plan names | Arms must use one version |
| Two arms would use different dataset versions | They are not comparable |
| Anything would write to the database, a shared branch, an issue tracker or email | Needs confirmation |
| A colleague's branch would be touched | Not yours to change |

## What to record each round

Hint hash, number of runs, exact rates for both arms, failure classes, hypothesis (no values), expected regressions, and the name and class of every regressing document. Put it in the case notes and in the form's knowledge file. A round that is not written down will be tried again.

## Key takeaways

1. Enter the loop only after the second lane, higher DPI and two hints have failed; at most 3 rounds, with the user told at the start of each.
2. View the model's own listing, write one hypothesis, change one thing, then test without the viewing aid.
3. The viewing aid changes behaviour (observer effect): never ship it, and test for it with both arms.
4. A pass on the reported document is a hypothesis; the release documents decide, and drift means you compare only within one session.
5. After 3 rounds or when the cause is outside wording, write the negative result and ask the owner. Stopping is an outcome.

---

Related: [[5. Prompts and Hints: What Works and What Does Not]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[6. Post-Processing Rules: The Deterministic Lever]] | [[Home]] | Next: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]]
