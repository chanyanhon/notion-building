# 9. Workshop: Paper Exercises

Navigation: Previous: [[8. Case Studies: Onboarding Surprises]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 20 minutes (estimate).
**Say this:** "Six exercises, all on paper, all with invented data. No laptop, no repository. Each one trains one habit from the earlier pages: read the ground truth, audit the defaults, pick the cheapest lever, apply the stop rule as the code does, plan a new country, and know who owns a file. Work alone for two minutes, compare in pairs, and only then look at the answer key. The answers are not on this page."

## How to run it

| Item | Choice |
|---|---|
| Format | Pairs, one handout per pair. A group of up to 12 works in one room |
| Rhythm per exercise | 1 minute alone, 1 to 2 minutes in pairs, then one pair reports; the facilitator does not reveal the answer yet |
| Answers | [[Appendix F: Workshop Exercise Answer Key]], handed out after exercise 6, or kept for self-study |
| Data | Every table, file, name and number below is invented: SIMULATION. None of it is a repository value |
| Core path | Do only exercise 4, journals 4A and 4D (about 5 minutes, estimate). The full workshop is the extended path |
| Rules used | The loader contract (page 4), the audit classes (page 5), the stop rule as the code computes it (page 6) |

| Exercise | Topic | Time (estimates) |
|---|---|---|
| 1 | Derive a schema from a two-row ground-truth header | 3 min |
| 2 | Spot the hardcodings in a run sheet | 3 min |
| 3 | Choose the next lever from a symptom table | 3 min |
| 4 | Stop or continue, with a revert-and-rebound trap | 6 min |
| 5 | Plan a new-country project skeleton | 3 min |
| 6 | Who owns which file | 2 min |

Exercise 4 often needs 8 to 10 minutes with a room new to the rule; the core path (4A and 4D, 5 minutes) is realistic only if the delta column is pre-printed or the facilitator walks the first journal.

## Exercise 1: derive a schema from a two-row ground-truth header (3 minutes)

**Goal.** Read a ground-truth file before writing any schema, and predict what the strict loader does with it.

**Materials (SIMULATION).** Four documents. Row 1 holds the labels, row 2 the field keys. The last column has a label and no key.

```
File,Form title,Holder name,Holder name (reading),Issue date,Issue date (as printed),Remark,Status
FileName,formTitle,holderName,holderNameReading,issueDate,issueDateRaw,remark,
a.jpg,Sample form,Name A,Reading A,2020-03-01,R2.3.1,,ok
b.jpg,Sample form,Name B,Reading B,2021-07-15,R3.7.15,,ok
c.jpg,Sample form,Name C,Reading C,,,,ok
d.jpg,Sample form,Name D,Reading D,2019-12-31,H31.12.31,see note,ok
```

**Steps.**
1. Label every column: file key, constant, scored candidate, shadow field, sparse optional field, or label-only.
2. Predict the result for the last column with the loader's default settings, and with `drop_unkeyed_columns` switched on.
3. Predict the outcome if a ninth column also had a label and no key.
4. Predict the error for each of four damaged files: (a) the third data row has one cell fewer; (b) `a.jpg` appears twice; (c) the label row has fewer cells than the key row; (d) the label row is deleted, so one header row remains above the data.
5. Write the list of schema fields you would hand to the next lifecycle step.

**Think about.** What would you ask the consuming team about the printed-date column? What does a constant column change about the prompt?

## Exercise 2: spot the hardcodings (3 minutes)

**Goal.** Find the default that answers the first project's question. Page 5 has the classes.

**Materials (SIMULATION).** A run sheet for an invented country X. The commands are shapes, not copies of real command lines.

| # | Line in the run sheet |
|---|---|
| R1 | Scaffold command with the form, short name, dataset name, version and profile options; no country option |
| R2 | "The scaffold printed the bundle path, so the bundle file exists" |
| R3 | Matrix run with `--input-root` and `--forms`; no project config, no `--country` |
| R4 | The project sync check prints PASS, noted as "country X config is in sync" |
| R5 | Release validation run with no manifest option: PASS |
| R6 | Profile resolution changed from 150 to 200; delta 0.0 points; the log line still shows 150 |
| R7 | Classification dry run with no dataset option and no service-repository option: 40 documents planned |
| R8 | PH-style matrix run: project-id variable set to the project's own id, explicit dataset version, model-verification option set |
| R9 | First generated report shows another form's field names in the headline |

**Steps.**
1. For each line write either the hidden assumption or "no assumption".
2. For each assumption name the evidence you would read before trusting the line.
3. Note one line where the right fix is not a command option but a sentence in the plan.

**Think about.** Which of these produce a plausible number instead of an error? Which look green because of what they do not cover?

## Exercise 3: choose the next lever from a symptom table (3 minutes)

**Goal.** Use the cheapest-lever table on page 2 and the eight approach categories on page 6.

**Materials (SIMULATION).** A 20-document baseline of an invented form. All fields are scored with the default policy.

| # | Field | Observation |
|---|---|---|
| S1 | `memoText` (handwritten) | Three repeats of the same document give three different readings; no prompt change altered the mismatch count |
| S2 | `holderName` | 9 of 20 differ from the expected value only by one space; the images show no gap |
| S3 | `issueDate` | 5 wrong, all with the era-year read as another year; the schema already has `issueDateRaw`, and the raw value is correct in 4 of the 5 |
| S4 | `fieldOld` | Filled on 8 documents of the new layout although the prompt says to leave it empty; mismatch count before and after the instruction is identical |
| S5 | `optionalCode` | 6 empty predictions, all on documents whose names end in `_old`; no wrong value anywhere else |
| S6 | `postalLine` | Resolution raised in the profile; result delta 0.0; the run log shows the old value |

Default policy: exact match is strict equality (relevant to S2).

**Steps.**
1. For each symptom choose the lever to try first and one of the eight approach categories.
2. Write the check you would run before spending an iteration.
3. Mark any symptom that is not a lever at all, and say what you would do instead.
4. For the symptom you would fix in the evaluator policy, say what the journal number will show.

**Think about.** Which symptom would you hand to the data owner? Which one ends in an honest limit?

## Exercise 4: stop or continue (6 minutes)

**Goal.** Apply the stop rule exactly as the code computes it. Page 6 states it.

**Materials (SIMULATION).** Four journals. Each record shows the exact accuracy and the approach category. The delta is always against the previous record.

| Journal | Records |
|---|---|
| 4A | v1 70.0 baseline; v2 88.0 postprocess_normalization; v3 95.0 routing_logic; v4 95.4 segmentation |
| 4B | v1 70.0 baseline; v2 71.0 postprocess_normalization; v3 72.5 routing_logic; v4 74.5 segmentation |
| 4C | v1 70.0 baseline; v2 71.0 postprocess_normalization; v3 72.0 postprocess_normalization; v4 72.5 routing_logic; v5 73.0 segmentation |
| 4D | v1 60.0 baseline; v2 75.0 postprocess_normalization; v3 76.5 routing_logic; v4 71.0 model_swap (reverted afterwards); v5 77.5 segmentation; v6 78.0 rendering_resolution; v7 78.6 evaluation_scoring_rule; v8 79.0 date_extraction_redesign |

**Steps.**
1. For each journal write the delta of every record and the decision the code gives after each record: continue, stop on the accuracy target, or stop on the low-gain streak.
2. For 4D, write what a person would conclude at v5 who compares every step with the best kept run instead of the previous record.
3. For 4D, name the first record at which the code stops, and the three records that cause it.
4. For 4C, say why v4 does not stop although every delta is small.

**Think about.** Who writes the stop decision in the journal, and on what basis? What would you put in the journal after the revert at v4?

## Exercise 5: plan a new-country project skeleton (3 minutes)

**Goal.** Order the work for a second country and say what you must not do. Page 7 lists what a new country needs.

**Materials (SIMULATION).** Country X, two ID document types, 6 documents per type. The business unit gives a spreadsheet of expected values. The service is reached only over HTTP. Its model and prompt live in the service's own configuration. Fourteen candidate actions:

| Card | Action |
|---|---|
| A | Create the project folder with its project file: country, lanes, data classification, mounts |
| B | Write a converter from the spreadsheet to the two-row ground-truth file |
| C | Copy a first-country bundle into the project config as the default bundle |
| D | Create the dataset folder under the right family and country; freeze one version with hashes |
| E | Add the new document types directly on the service repository's `develop` branch |
| F | Write the evaluation policy: metadata skip columns, per-category field applicability |
| G | Run the sync check and report its PASS as proof that country X is in sync |
| H | Write the runner with a hard project-id check and an explicit dataset version |
| I | Run three repeats, then call the baseline approved |
| J | Write the stop rule and the gates before the first iteration |
| K | Add the folders and scripts to the workspace map and the scripts catalog |
| L | Decide how you will know which model served a run |
| M | Put the spreadsheet and the documents into git next to the dataset folder |
| N | Ask the consuming team which fields they really use |

**Steps.**
1. Sort the cards into "do", "do later" and "do not".
2. Put the "do" cards in order and name the owner of each (evaluation repository, project folder, service repository, or the user).
3. For every "do not" card write the reason in one sentence.

**Think about.** Which card is a decision, not a task? Which check would stay silent about country X?

## Exercise 6: who owns which file (2 minutes)

**Goal.** Know where a file lives, who changes it and whether it has history.

**Materials (SIMULATION).** Eight files of an invented form `form_f`.

| # | File |
|---|---|
| F1 | The deployed bundled profile of `form_f` |
| F2 | The feature config of `form_f` for country X |
| F3 | The evaluation policy sidecar `form_f.v2.json` |
| F4 | The `form_f` entry in the form registry |
| F5 | The ground-truth CSV of the first dataset version |
| F6 | The official release manifest of the first frozen release |
| F7 | The per-form knowledge note |
| F8 | The bug-fix profile that holds real environment identifiers |

**Steps.**
1. For each file write the owner folder, whether the repository tracks it, and how it changes (by hand, by script, by pull request).
2. Mark the files with no git history.
3. Mark every file that has a copy or mirror elsewhere, and name the script that checks each copy.

**Think about.** Which of these would you never paste into a chat or a ticket?

## Facilitation notes

- Pre-print the tables, not the answers. Give each pair a pencil, not a laptop; the point is to reason from the rule.
- In exercise 1 listen for "the loader will ignore it" about the blank key. The default is not to ignore. For the constant column, remind them that a constant is pinned in postprocessing, not prompted (Case DB).
- In exercise 2 ask "plausible number or error?" for each line; the dangerous ones return a number.
- In exercise 3 let the pairs argue about S3 and S6 before you say anything. Remind them that a lever needs evidence first (Case DC). S4 repeats the instruction that had no effect (Case AI) and S5 is the empty-on-one-layout pattern (Case Z).
- In exercise 4 make people write the delta column. Most mistakes come from comparing with the best run (Case DO) or from counting categories wrongly.
- In exercise 5 insist on the "do not" reasons. A smoke or a green sync check is not approval, and nothing here replaces the service owner's pull request. Card L is Case Q (the served model is not the deployed one), and with 6 documents per type the percentages are coarse, as in Case DQ.
- In exercise 6, F2 is the file whose absence made the first job of a new form fail after a profile-only push (Case AJ).
- Keep time. If the room runs late, drop exercise 6 and hand it out as homework. Ask a PM to report exercise 5, a QA colleague exercise 4, an engineer exercise 1, a director exercise 6; everyone should be able to say why in one sentence.
- Never replace the invented values with real ones, and never bring real documents or expected values to the workshop.

## Key takeaways

1. The loader contract is concrete: unique keys, a file key, equal row lengths, and a default that keeps label-only columns until you switch them off.
2. A hardcoding returns a plausible result for the wrong world; ask what each green line does not cover.
3. A lever needs a symptom and evidence first; some symptoms are not levers (a dead parameter, a perception limit).
4. The stop rule compares each record with the previous record, so a revert and a rebound can break a streak a human would count (Case DO).
5. A second country keeps the discipline and re-plans the machinery; know the owner of every file before you edit it.

---

Related: [[8. Case Studies: Onboarding Surprises]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix F: Workshop Exercise Answer Key]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[8. Case Studies: Onboarding Surprises]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
