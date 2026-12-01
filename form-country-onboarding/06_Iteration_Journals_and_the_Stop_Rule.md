# 6. Iteration, Journals and the Stop Rule

Navigation: Previous: [[5. Auditing for Hardcodings]] | [[Home]] | Next: [[7. A Second Country and Classification: What Changes]]

---

**Time:** 7 minutes.
**Say this:** "Every change is one record in a journal: a hypothesis, a category, a number. The code computes the stop decision from the records. It stops above 95 percent, or when the last three records each gain under 2 points and come from three different categories. Read the rule from the code, because the notes and one guide word it differently, and because the code compares each record with the previous record, not with the best one."

## The journal

An iteration journal is a JSON file with the schema `form-iteration-journal/v1`. It is append-only: a record is added, never edited, and a duplicate id is rejected. The file is written atomically (a temporary file, then a rename). Source: `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py`.

| Part | What it holds |
|---|---|
| Root | `schema`, `form_name`, `iterations` (the records), `lessons` (a list of short texts) |
| Record id | `v1`, `v2`, ... assigned by the code in order; the loader rejects any other format and duplicate ids |
| Hypothesis and facts | `label`, `hypothesis`, `trigger_facts`, `changes_made`, `worst_fields`, `bu_evidence`, `guardrails` |
| Result | `exact_pct` (0 to 100, stored with 2 decimals) and `delta_pp` (computed by the code) |
| Category | `approach_category`, one of eight values (below) |
| Run links | `condition_run_key`, `baseline_run_key`, and optional hashes and MLflow run ids |
| Decision | `convergence_decision`, filled in by the code when the record is appended |

You do not type the delta or the decision. The append function takes the percentage and the category, computes `delta_pp` and `convergence_decision`, and writes the record. The code does not know what the percentage measures: it takes whatever number you pass as `exact_pct`. Say in the hypothesis or the guardrails what the denominator is (fields or documents) and keep it the same across records.

## The tools

| Tool | What it does | Writes? |
|---|---|---|
| `ocr_eval_mlflow/scripts/run/record_iteration.py` | Appends one record. Required: `--journal`, `--form-name`, `--label`, `--hypothesis`, `--exact-pct`, `--approach-category`, `--condition-run-key`, `--baseline-run-key`. Repeatable: `--trigger-fact`, `--change`, `--worst-field`, `--bu-evidence`, `--guardrail`. With `--tracking-uri`, `--bundle`, `--dataset-manifest` and `--output-dir` (all four together) it also records an MLflow parent run | Yes: the journal |
| `ocr_eval_workbench/scripts/record_iteration.py` | The workbench wrapper with the same options plus `--runtime-root`; it calls the MLflow runtime | Yes: the journal |
| `ocr_eval_workbench/scripts/read_iteration_journal.py` | Prints a summary of a journal as JSON (`--journal`, `--form-name`) | No |

## The eight approach categories

The set is fixed in code. An unknown value raises an error; there is no value for "refinement" or "hint wording".

| Category | Typical lever (series guidance) |
|---|---|
| `baseline` | The first honest run |
| `postprocess_normalization` | Pin a constant, restore characters, deterministic cleanup (Case DB, Case X) |
| `routing_logic` | A rule keyed on another field (Case AI) |
| `rendering_resolution` | Image size or resolution that the path really reads (Case DC) |
| `evaluation_scoring_rule` | A scoring convention in the evaluator policy (Case DG) |
| `date_extraction_redesign` | Raw plus converted date fields, era handling |
| `model_swap` | A different model for the same schema (Case DO) |
| `segmentation` | Crop bands or a second lane (Case DT, Case Z) |

Choose the category honestly. The stop rule depends on it, and a category that flatters the streak defeats the rule.

## The stop rule, from the code

The function is `convergence_decision`. It is applied to the records including the new one.

```mermaid
flowchart TD
  A[Records including the new one] --> B{Empty?}
  B -->|yes| C[continue]
  B -->|no| D{Newest exact_pct greater than 95?}
  D -->|yes| E[stop_accuracy_target]
  D -->|no| F{At least 4 records?}
  F -->|no| C
  F -->|yes| G{Last 3 each have delta under 2?}
  G -->|no| C
  G -->|yes| H{Last 3 have 3 distinct categories?}
  H -->|no| C
  H -->|yes| I[stop_low_gain_streak]
```

| Condition | Exactly what the code does |
|---|---|
| Accuracy target | The newest `exact_pct` is strictly greater than 95. A value of exactly 95.0 does not stop |
| Minimum length | At least 4 records. The first record has no delta, so the earliest possible streak is records 2, 3 and 4 |
| Low gain | Each of the last 3 records has a delta and it is strictly under 2. A delta of exactly 2.0 is not low. A negative delta is low |
| Distinct approaches | The last 3 records carry 3 different `approach_category` values. Two records of one category mean no streak |
| Metric | `exact_pct` only; the code does not look at canonical or fuzzy accuracy |
| Otherwise | `continue` |

What the tests cover (`ocr_eval_mlflow/tests/test_onboarding.py`, the two tests on iteration): a record of 96 percent stops on the target; a rise of 0.5 points per step over three different categories stops on the fourth record; the same three records relabelled as one category give `continue`; a drop is stored as a negative delta (-0.62 in the example). The tests do not cover a revert followed by a rebound, and they do not cover a delta of exactly 2.0. That assertion passes only three records, so it also fails the 4-record minimum; the category effect is shown by journal 4C on page 9, run through the real function.

Three small consequences:
- A 0.0 delta counts as low gain even when the cause is a dead parameter. The code cannot know. Find the new value in the run log first (Case DC), or the record is void.
- A drop counts as low gain. A bad model swap helps a streak along, which is one more reason to label categories honestly.
- The stop is advice computed per record. Writing the stop decision, and who accepted it, is still a human step (series guidance).

## The caveat: the delta is against the previous record

`delta_pp` is this record's `exact_pct` minus the previous record's `exact_pct`. The code has no notion of "the best kept run". After a revert, the next record is compared with the reverted run.

SIMULATION (invented numbers, categories from the allowed set):

| Record | Category | exact % | Delta in the journal | Delta against the best kept run | Decision by the code |
|---|---|---|---|---|---|
| v1 | `baseline` | 70.0 | none | none | continue |
| v2 | `postprocess_normalization` | 78.0 | +8.0 | +8.0 | continue |
| v3 | `date_extraction_redesign` | 78.2 | +0.2 | +0.2 | continue |
| v4 | `model_swap` (reverted afterwards) | 72.8 | -5.4 | not kept | continue |
| v5 | `segmentation` | 79.7 | +6.9 | +1.5 | continue |

Read by hand against the best kept run, the last three steps (+0.2, the reverted swap, +1.5) look like three different small gains. The code sees +0.2, -5.4 and +6.9; the last one is not under 2, so there is no streak. A revert followed by a rebound can therefore break a "three small gains" streak that a human would count.

Case DO is the real pattern: a model swap lowered one form by about five points and was reverted, and the next iteration (a segmented layout) rose by about seven points against the reverted record and about one and a half against the best kept one. Case DH is the same form: its local knowledge note says the 3-streak rule was met at the tenth iteration, with the accuracy still below 95 percent. The note and the code reading differ:
- The delta basis. At the tenth record the last three deltas, taken against the previous record, include the rebound after the revert, so the code would say `continue`.
- The categories. The note's rows name levers, not categories. The two steps before the last one (the segmented layout, then wider overlap) read as the same kind of work; two records of one category prevent the streak.
- The record. The journal file that the note refers to is not in the workspace, so the tests do not cover what was recorded. Treat the note as a human reading, not as a code result.

Guidance, not a rule: when you revert, write it in the journal (a record or a `lessons` entry) and say which basis you use for the next step. If you want the "best kept" reading, do the arithmetic in the hypothesis text and keep the code's decision as it is; do not edit the stored delta. A stop that depends on the reading is a human decision with a written reason.

## The disagreement between documents

| Source | What it says | Status |
|---|---|---|
| The code and its tests | Above 95 percent, or 4 or more records with the last three each under 2 points and three distinct categories | Governs |
| `docs/guide/metrics-and-privacy.md` | The same rule, in words: three different approaches in a row each gain under 2 points; repeating one approach does not advance the streak | Agrees |
| The PH bug-fix profile example (`gates.stop_rule`) | The same wording | Agrees |
| `docs/guide/ekyc-ph.md`, Mode 1 | "Plateau rule: three consecutive non-improving candidates" | Older wording; "non-improving" is not "under 2 points", and different approaches are not required |
| The PH prompt-iteration template | A target and a strike counter, with placeholders instead of numbers | A template; fill it with the code's rule |

If a document and the code disagree, the code wins and the document is a bug to report. Do not apply the PH guide's wording to a form: on a journal that improves by 1 point per step it would not stop, while the code would.

## One lever per record

Series guidance, consistent with the experiment guide: observe, audit, change one lever, run, evaluate, compare, record, gate, decide. Name the cause class before you edit (prompt, schema, image preparation, provider or model, postprocess, ground truth, orchestration). Look at the field and document failures before you edit prompt text. Ground-truth corrections do not belong in an iteration: they go to a new dataset version (page 4).

| Do | Do not |
|---|---|
| Check the run log for the changed value (Case DC) | Read a 0.0 as "converged" |
| Compare mismatch counts before and after a prompt instruction (Case AI) | Keep a prompt instruction you cannot measure |
| Reopen the image for the worst fields (Case DA) | Chase points the model cannot fix |
| Say which basis you used after a revert (Case DO) | Re-label a category to build a streak |
| Run candidates under the same conditions and the same document set | Compare a candidate with a baseline from another set |

## Small sets make small gains noise

With a small set one document moves the percentage a lot: with 12 marked documents one document is about 8 points (the metrics guide says so). A "gain under 2 points" on such a set may mean no change at all, and a "95 percent" may be a handful of documents. Use the stop rule as a signal, report the set size next to every percentage, and use repeats before you call a gain real (page 7 shows the PH set, where one category of five documents swings by about 18 points).

## Key takeaways

1. The journal is append-only; the code assigns the id, computes the delta and fills the decision.
2. The code stops above 95 percent exact, or with at least 4 records when the last three each gain under 2 points (negative counts) and come from three different categories.
3. The delta is against the previous record, so a revert followed by a rebound can break a streak that a human would count (Case DO); the note for Case DH and the code reading differ.
4. The PH guide's "three consecutive non-improving candidates" is older wording; the code and the metrics guide agree with each other.
5. A 0.0 delta needs the run log before it means anything (Case DC), and a small set makes every percentage coarse.

---

Related: [[5. Auditing for Hardcodings]] | [[7. A Second Country and Classification: What Changes]] | [[8. Case Studies: Onboarding Surprises]] | [[Appendix A: Templates]]

Navigation: Previous: [[5. Auditing for Hardcodings]] | [[Home]] | Next: [[7. A Second Country and Classification: What Changes]]
