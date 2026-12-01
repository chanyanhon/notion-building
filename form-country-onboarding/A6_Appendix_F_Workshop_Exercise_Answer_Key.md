# Appendix F: Workshop Exercise Answer Key

Navigation: Previous: [[Appendix E: Ownership and File Map]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: this page holds the answers and the worked reasoning for the six exercises on page 9. All data in the exercises is invented (SIMULATION). The stop-rule results and the loader results below were produced on 2026-11-27 by calling the real code (`append_iteration` and `load_two_row_csv`) on these exact values in a scratch folder, so they are not hand arithmetic. If the code changes, rerun the recipe at the end; the repository wins over this page. Do not use the invented values as real expected values. Where an exercise has more than one defensible answer, the page says so and gives the reasoning that decides it.

---

## How to use the key

- Mark by reasoning, not by matching words. A pair that names the right lever and the right evidence has the answer, even if the label differs.
- Alternatives are accepted only when the reasoning names the check that would settle it.
- Sources: loader `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`; stop rule `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py`; matching `evaluation/policies.py`; defaults on page 5 and the tool limits in [[Appendix C: Command Reference]].

## Exercise 1: derive a schema from a two-row ground-truth header

**Column labels.**

| Column | Key | Role | Why |
|---|---|---|---|
| File | `FileName` | File key | The loader uses it to name documents and removes it from the field mapping |
| Form title | `formTitle` | Constant | The same text on all four rows: pin it in postprocessing, do not prompt it (Case DB) |
| Holder name | `holderName` | Scored candidate | Four distinct values |
| Holder name (reading) | `holderNameReading` | Scored candidate | Four distinct values |
| Issue date | `issueDate` | Scored candidate | One blank is a valid expected value: the document has no date |
| Issue date (as printed) | `issueDateRaw` | Shadow field | The printed text of the date; blank where the date is blank. Scored or not is a policy choice |
| Remark | `remark` | Sparse optional | Filled on one row of four |
| Status | none | Label-only | A label and no key; the value is `ok` everywhere |

**Loader predictions (checked on the real loader).**

| Case | Result |
|---|---|
| Last column, default settings | Loaded as a field with the empty key: 7 fields per document (six named plus the empty key) |
| Last column, `drop_unkeyed_columns` on | Ignored: 6 fields per document |
| A ninth column also without a key, default | Error: field keys must be unique (two empty keys are equal) |
| The same ninth column, option on | Both ignored: 6 fields |
| (a) third data row has one cell fewer | Error naming row 5 (the two header rows count): 7 values, expected 8 |
| (b) `a.jpg` twice | Error: duplicate ground-truth document |
| (c) label row shorter than key row | Error: label and key rows must have equal length |
| (d) one header row only (the 4-row file loses its label row) | Error: missing file key FileName, because the key row is read as labels and the first data row as keys. The message about two header rows appears only for a file with fewer than 2 rows |
| Extra: no `FileName` key | Error: missing file key |

**Reasoning.** The default keeps every column, so the label-only column survives as a field named with an empty string. One such column works by accident; a second one breaks the uniqueness check. The option exists for exports with label-only status columns. The error for a short row names a row number counted from the top of the file, including both header rows.

**Schema to hand over.** `formTitle` (pinned by a rule), `holderName`, `holderNameReading`, `issueDate`, `issueDateRaw`, `remark`: six keys after the file key. How many are scored is a policy decision in `gt_skip_columns`. Workshop choice: if the pair skips `formTitle` and `issueDateRaw`, four are scored.

**Think about.** Ask the consuming team whether anyone uses the printed string. If it only supports the conversion to a date, keep it in the schema and leave it unscored. A constant column removes one field from prompt tuning: a rule always gives the right value.

Common wrong answers: "the loader ignores the blank key" (not by default); "the file key is a scored field" (the loader removes it); "a blank date is an error" (it is a valid expected value).

## Exercise 2: spot the hardcodings

| # | Hidden assumption | Evidence to read | Plausible number or error? |
|---|---|---|---|
| R1 | The country defaults to `jp`, so the registry entry and the dataset folder go under the JP path; the family is also fixed to the default. The script has --country (default jp); the sheet omits it, so the entry and folder go under JP | The registry entry and the created folder path | Silent: folders look fine |
| R2 | The scaffold returns the bundle path but writes no bundle | Whether the file exists | Error later, at the first run |
| R3 | Without a project config the country becomes `jp`; the feature-config key then reads as `jp#<form>` | The country in the run's recorded manifest | Plausible: the run completes on the wrong config |
| R4 | The sync check covers one project and one release (constants); PASS says nothing about X | The project id constant in the parity module | Plausible: a green PASS |
| R5 | The default manifest is the JP four-form release and the path check expects JP folders | Which manifest was validated | Plausible: a green PASS |
| R6 | A dead parameter: the active path did not read the value, the log still shows 150 | The run log line for the changed value | Plausible: a clean 0.0 |
| R7 | The default dataset is the JP classification folder and the default service repository is the checkout in this workspace | The plan printed by the dry run | Plausible: 40 documents planned from the wrong set |
| R8 | None. This is the guard pattern: the project id is checked, the version is explicit, the model verification is stated | n/a | n/a |
| R9 | A generated narrative carries wording from the first form (series guidance; the case came from an older note) | The headline of the first report | Plausible: fluent text about the wrong form |

**Where the fix is a sentence.** R4 (and R5): write in the plan "drift and release validation for country X are not checked by these tools". There is no option that makes the JP-bound check cover X.

**Nuance.** R3 is exact in code: with `--project-config` the country comes from the project file; without it the country becomes `jp`. One of the two must be given.

R8 has a condition: if the model verification is `asserted`, the arm is unverified and must be labelled so (Case Q). The line is clean as a pattern, not as proof of the served model.

## Exercise 3: choose the next lever

| # | Cheapest lever | Category | Check before spending an iteration |
|---|---|---|---|
| S1 | No deterministic lever. A focus crop as a second lane, or a model decision | `segmentation` or `model_swap` (only after a same-condition A/B) | Confirm on the images that the handwriting is legible; ask whether the consuming team uses the field. An honest limit may be the answer |
| S2 | Evaluator policy: add the field to `canonical_name_fields` | `evaluation_scoring_rule` | Look at the images: no gap printed. The convention belongs to the scorer, not to a guess in postprocessing |
| S3 | A deterministic conversion from the raw printed value in postprocessing | `postprocess_normalization` (`date_extraction_redesign` if you restructure the extraction) | Compare the raw value with the image for the 5 cases; check the era table. The fifth case is a misread: reopen the image |
| S4 | A rule keyed on another field's own output (a layout signal) | `routing_logic` | Mismatch counts before and after the instruction are equal: it was ignored (Case AI). Find a reliable signal in another field |
| S5 | Widen the band overlap or recalibrate the region | `segmentation` | Cross the empty predictions with the document suffix: empty, not wrong, on one layout (Case Z) |
| S6 | Not a lever | none | Find the value in the log. It is absent: the change did not take effect. Fix the wiring or pick another lever (Case DC) |

**What the journal number shows for S2.** The default plugin compares exact matches by strict equality; the canonical name rule changes only the canonical match (`canonicalize` strips whitespace in name fields, and `exact` is `predicted == ground_truth`). So a whitespace rule moves canonical accuracy and leaves exact accuracy where it was. If the journal holds `exact_pct`, the delta is 0.0, and the code counts a 0.0 as a low gain although the lever worked. Decide the measure before the first record (page 6) or record the change as a baseline definition, not as an iteration.

**S6 is not an iteration.** Do not count a change that never reached the path. Note it in the plan and return to the symptom.

**Think about.** The data owner gets S2 (a convention the images do not show) and, if the handwriting is unreadable, S1. S1 ends in an honest limit.

## Exercise 4: stop or continue

All values below come from running the real append function on the exact records of page 9. The delta is `exact_pct` minus the previous record, rounded to two decimals.

| Journal | Record | Category | Exact | Delta | Decision |
|---|---|---|---|---|---|
| 4A | v1 | baseline | 70.0 | none | continue |
| 4A | v2 | postprocess_normalization | 88.0 | +18.0 | continue |
| 4A | v3 | routing_logic | 95.0 | +7.0 | continue |
| 4A | v4 | segmentation | 95.4 | +0.4 | stop_accuracy_target |
| 4B | v1 to v3 | baseline, postprocess_normalization, routing_logic | 70.0, 71.0, 72.5 | none, +1.0, +1.5 | continue |
| 4B | v4 | segmentation | 74.5 | +2.0 | continue |
| 4C | v1 to v4 | baseline, postprocess_normalization, postprocess_normalization, routing_logic | 70.0, 71.0, 72.0, 72.5 | none, +1.0, +1.0, +0.5 | continue |
| 4C | v5 | segmentation | 73.0 | +0.5 | stop_low_gain_streak |
| 4D | v1 | baseline | 60.0 | none | continue |
| 4D | v2 | postprocess_normalization | 75.0 | +15.0 | continue |
| 4D | v3 | routing_logic | 76.5 | +1.5 | continue |
| 4D | v4 | model_swap (reverted) | 71.0 | -5.5 | continue |
| 4D | v5 | segmentation | 77.5 | +6.5 | continue |
| 4D | v6 | rendering_resolution | 78.0 | +0.5 | continue |
| 4D | v7 | evaluation_scoring_rule | 78.6 | +0.6 | continue |
| 4D | v8 | date_extraction_redesign | 79.0 | +0.4 | stop_low_gain_streak |

**Reasoning per journal.** The last-three window never includes v1, because the baseline has no delta.
- 4A: the accuracy check comes first and is strict. 95.0 is not above 95, and there are only three records at v3. At v4, 95.4 is above 95, so the code stops on the target whatever the deltas or categories are.
- 4B: at v4 there are four records, the last three have three distinct categories, but the newest delta is exactly 2.0. The rule asks for strictly under 2, so it continues.
- 4C: at v4 the last three records are v2, v3, v4 with categories postprocess_normalization, postprocess_normalization, routing_logic: two distinct values. Every delta is small, and it still continues. At v5 the last three (v3, v4, v5) have three distinct categories and deltas +1.0, +0.5, +0.5: stop.
- 4D by the code: the window of the last three records must be all under 2. v4 is -5.5 (negative counts as low), but v5 is +6.5, because the delta is against the reverted record. v5 stays in the window at v6 and v7. At v8 the window is v6, v7, v8: +0.5, +0.6, +0.4 with three distinct categories, so the code stops at v8.

**The human reading at v5 (4D).** Compare each step with the best kept run: after v3 the best is 76.5. The reverted swap gives no gain, and v5 gives 77.5 minus 76.5, which is +1.0. A person sees v3 (+1.5), the reverted swap, and v5 (+1.0): three small steps from three categories, and would stop at v5. The code does not: its v5 delta is +6.5. Neither reading is wrong as arithmetic. They answer different questions.

**What goes in the journal.** The code fills `convergence_decision` and the stored delta; do not edit them. After the revert write it down (in the hypothesis or the guardrails of v5): "v4 reverted; compared with v3". If you stop at v5 on the human reading, that is a human decision with a written reason, not the code's result (page 6, Case DO).

**Think about.** Who writes the stop decision? The user, on the basis of the computed decision and the written reading. Also state the set size: on a small set 0.4 points can be less than one field.

Common wrong answers: counting `baseline` as a category in the window at four records (it is outside the last three); treating 95.0 as a stop; counting a negative delta as "not low".

## Exercise 5: plan a new-country project skeleton

| Class | Cards | Reason |
|---|---|---|
| Do now, in this order | N, J, A, B, D, F, L, H | See below |
| Do at the end | K | Folders and scripts exist by then: update the workspace map and the scripts catalog |
| Do, but not as written | I | Run the three repeats, but a baseline is not an approval; approval is a separate decision with its own evidence |
| Do not | C, E, G, M | See below |

**Order and owners.**

| # | Card | Owner | Note |
|---|---|---|---|
| 1 | N, ask which fields the consumer uses | The user and the business-unit liaison | Optimisation then targets those fields |
| 2 | J, stop rule and gates | The user decides, the plan records | Gates are a proposal until a human tunes them; small categories make per-category gates advisory (Case DQ) |
| 3 | A, project folder and project file | Project folder (tracked project file and example; local bug-fix profile) | Data classification, lanes and mounts |
| 4 | B, converter | Evaluation repository | Record unmatched rows and unavailable fields; read the output with the strict loader and the metadata-only audit |
| 5 | D, dataset folder and one frozen version | Evaluation repository | No tool creates the root version: place inputs and ground truth by hand and ask the owner how the ledger starts; inputs and ground truth stay out of git |
| 6 | F, policy | Evaluation repository | Metadata columns skipped, field applicability per category; read the evaluated-field count |
| 7 | L, how to know which model served | Evaluation repository runner and the evidence scripts | A configuration cache means a deployed version is not proof (Case Q) |
| 8 | H, runner with hard project-id check | Evaluation repository | Explicit dataset version, never "latest" |

**Do not, with reasons.**
- C: the second country's service keeps its model and prompt in its own configuration; a copied first-country bundle answers the wrong question (page 7).
- E: the service repository changes by pull request from a `fix/` or `feat/` branch off a freshly pulled `develop`, by its owner; never directly on `develop`.
- G: the sync check covers one project and one release; its PASS says nothing about country X. Write that sentence in the plan instead.
- M: documents and expected values are customer data; only manifests, hashes and code are tracked.

**Think about.** The decision card is J (and N is a question to a person). The checks that stay silent about X are the sync check (G) and the release validation, both bound to the first country.

## Exercise 6: who owns which file

| # | Owner folder | In git? | How it changes | Copy checked by |
|---|---|---|---|---|
| F1 bundled profile | Service repository (bundled profiles resources) | Yes, in the service repository's own history | Pull request | The mirror check `sync_ocr_aws_config_mirror.py` and its test |
| F2 feature config | Service repository (feature configs, one folder per country and form) | Yes, same | Pull request; the database item is pushed separately and asked first (Case AJ) | The same mirror check |
| F3 policy sidecar | Evaluation repository, `config/policies/` | Yes, workspace repository | By hand | `sync_project_config.py` (the copy in the project folder) |
| F4 registry entry | Evaluation repository, `config/forms/registry.json` | Yes, workspace repository | `init_form.py` writes it; hand edits are possible | `sync_project_config.py` (forms copy) |
| F5 ground-truth CSV | Evaluation repository, dataset folder, `ground_truth/` | No: git-ignored customer data, no history | A new child version through `dataset_version.py`; never edited in place | Hashes: `validate_release.py`, `dataset_version.py verify` |
| F6 official release manifest | Evaluation repository, `dataset_registry/<dataset>/<release>/` | Yes, workspace repository | A release script or by hand | `sync_project_config.py` (release drift) and `validate_release.py` |
| F7 knowledge note | Project folder, `knowledge/forms/` | No: local only, no history | By hand | None |
| F8 bug-fix profile | Project folder | No: local only (real identifiers) | By hand | The tracked sanitised example sits beside it, not checked against it |

**No git history in the workspace repository:** F5, F7, F8 (and the project copy of a release, which is local). F1 and F2 have history, but in the service repository.

**Never paste into a chat or a ticket:** F5 (customer values) and F8 (real identifiers). Names, counts and hashes are fine in local records.

Caveats: the sync check covers the JP project only (page 5); the mirror-to-service step for a new form's bundle is described in one place only as series guidance (draft, pull request, mirror).

## Rerun recipe (stop rule)

Run from the evaluation repository with the source path set, in the project's own interpreter. It writes only a temporary file.

```
import pathlib, tempfile
from ocr_eval_mlflow.onboarding.iteration import append_iteration

rows = [(60.0, "baseline"), (75.0, "postprocess_normalization"), (76.5, "routing_logic"),
        (71.0, "model_swap"), (77.5, "segmentation"), (78.0, "rendering_resolution"),
        (78.6, "evaluation_scoring_rule"), (79.0, "date_extraction_redesign")]
journal = pathlib.Path(tempfile.mkdtemp()) / "sim.json"
for pct, category in rows:
    r = append_iteration(journal, form_name="sim_form", label="l", hypothesis="h", exact_pct=pct,
                         approach_category=category, condition_run_key="c", baseline_run_key="b")
    print(r.iteration_id, r.delta_pp, r.convergence_decision)
```

Expected: `stop_low_gain_streak` only on the last line. Change the rows to try the other journals.

Related: [[9. Workshop: Paper Exercises]] | [[6. Iteration, Journals and the Stop Rule]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix E: Ownership and File Map]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
