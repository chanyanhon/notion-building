# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a tech lead, a PM or BU liaison, a QA engineer, an auditor, an SRE or a director asks about onboarding a new document form or a new country. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "as read from the code", "guidance", "hypothesis" or "not verified", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27: code, configuration and documents were read, scripts were not run for this page, and the local knowledge notes (git-ignored, on one machine) were used only for the stories, which are told by letter. Never add document values, job ids, ticket ids, account ids, table or bucket names, or host names to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Ground truth and datasets

| Term | Meaning |
|---|---|
| BU case | A document a business unit reported as wrong and confirmed. In datasets it lives in a `bu_reported_cases` ledger (extraction) or as a label row with source `bu_case` (classification). Frozen BU snapshots are never edited |
| Child version | A new dataset version that records its parent and its changes. The dataset tool creates only children; it has no command that creates the root version of a new dataset |
| Dataset family | The top folder of the dataset tree: `vision_document_ocr` or `ekyc_id_card`. The scaffold script cannot choose it (default `vision_document_ocr`) |
| File key | The ground-truth key that names the document, `FileName` by default. It must exist and be unique per row; it is never a scored field |
| Frozen version | A dataset version that is final: immutable once published. A correction is a new child version with a recorded reason, never an edit |
| Ground truth (GT) | The expected values for each document, in a two-row-header CSV. The first thing you read in an onboarding |
| Layout-exclusive field | A field that exists only in one layout of a form (for example "new format only"). The field-definition sheet's remarks column may say so |
| Lineage | The record of a version's parent and changes (`lineage.json`), from which the newest version is computed by the parent chain, never by name or file time |
| Pin | A plan's statement of which dataset version it uses, in the form `<dataset folder>:<version>` |
| Pseudo-ground-truth | A ground truth written by a reviewer from the documents themselves, not confirmed by the owner. Every mismatch must be checked against the image (Case DN) |
| Release manifest | The record of a release: documents, hashes, counts. The JP official release lives in the dataset registry; a PH version carries its own inside the version folder |
| Scope file | `ground_truth_scope.json` beside the ground-truth CSV: per document, the list of fields that are scored (partial confirmation) |
| Two-row header | Row 0 holds labels, row 1 holds field keys; the keys are the schema candidates. The strict loader refuses anything else |
| Unkeyed column | A column with a label and no key. By default the strict loader treats the blank key as a key; with `drop_unkeyed_columns` it ignores the column |

### Schema, policy and scoring

| Term | Meaning |
|---|---|
| Approach category | One of eight allowed labels on a journal record: `baseline`, `postprocess_normalization`, `routing_logic`, `rendering_resolution`, `evaluation_scoring_rule`, `date_extraction_redesign`, `model_swap`, `segmentation`. An unknown value is an error |
| Bundle | The profile file of a form, in the evaluation repository byte for byte equal to the service's source file. It has sections such as profile, runtime, postprocess, schema, hints, prompt and features |
| Canonical name fields | A policy list of name fields where spacing conventions are ignored in matching. The place for "the ground truth always puts a space here" (Case DG) |
| Constant tag | A field with the same value on every ground-truth row. Pin it in postprocessing; do not ask the model (Case DB) |
| Evaluation policy (sidecar) | The file `config/policies/<form>.v2.json` with the key map, skip list, name fields, thresholds and the source bundle hash. A different schema is used for PH |
| Fields evaluated | The count of fields that were actually scored in a run. Read it after every policy change; a skipped column is never scored |
| Key map (`gt_key_map`) | A policy map from ground-truth header names to schema names |
| Registry (forms) | `config/forms/registry.json`: form name, short name, dataset name, default bundle, documents per form, country |
| Schema field | A key of the form's schema, derived from the real key row |
| Shadow field | An extra field that mirrors a value as printed (for example a raw date) so a conversion can be checked. Scored or not is a policy choice |
| Skip list (`gt_skip_columns`) | Columns never scored. A confirmed value sitting there proves nothing (Case C) |

### Iteration and the stop rule

| Term | Meaning |
|---|---|
| Convergence decision | The value the code writes into each record: `continue`, `stop_accuracy_target` or `stop_low_gain_streak`. Advice computed from the records; the stop is a human decision |
| Dead parameter | A profile value that the active path does not read. A change shows 0.0 points and the log still shows the old value (Case DC) |
| Delta (`delta_pp`) | This record's exact percentage minus the previous record's, rounded to 2 decimals. The first record has none. It is not measured against the best kept run |
| Exact percentage (`exact_pct`) | The accuracy value the stop rule reads, 0 to 100. The code does not know what it measures; the denominator is stated by the author |
| Iteration journal | The append-only `form-iteration-journal/v1` file: records with hypothesis, facts, changes, worst fields, run keys, delta and decision, and a `lessons` list |
| Lever | One change you can make: a pin, a character rule, a routing signal, a scoring rule, a resolution, a model, a segmentation. One lever per record |
| Low-gain streak | Last three records each with a delta strictly under 2 (negative counts), three different categories, and at least 4 records in the journal |
| Revert | Undoing a change after a bad record. The next delta is measured against the reverted record, not the best kept one (Case DO) |
| Stop rule | Stop if the newest exact percentage is strictly above 95, or on a low-gain streak. The PH guide words it differently; the code governs |

### Lifecycle, owners and tools

| Term | Meaning |
|---|---|
| Graduate | Move from a whole-document profile to a segmented profile or add a second lane, after the cheap levers are used |
| Hardcoding | A value a tool uses without being told (a country, a family, a project id, a default release) that answers the first project's question |
| Mirror | A byte copy of a service file in the evaluation repository (bundled profiles, feature configs), refreshed by a sync script and guarded by a byte-for-byte test |
| Onboarding stub | The JSON the scaffold writes for a new form: empty sample documents and schema fields, a default evaluation block, a placeholder hypothesis |
| Project folder | `ocr_eval_projects/projects/<project>/`: tracked project file, readme, example profile and config copies; local cases, knowledge, releases, deployments |
| Scaffold | `init_form.py`: registers the form and creates empty version folders. It names a bundle but does not write it |
| Service repository | An independent repository under `OCR_AWS/` that holds the deployed code and JSON config; changes by pull request only |
| Smoke | A one-document run that checks the contract. Never approval, never accuracy |
| Sync check | `sync_project_config.py`: checks that the JP project's copies match their owners. It takes only `--write` and covers one project and one release |
| Two stores | The deployed profile and the per-country-and-form feature config. A form needs both before it is deployable (Case AJ) |

### Second country and classification

| Term | Meaning |
|---|---|
| App configuration cache | The service reads its configuration once per warm container, so a deployed version does not prove which model served a run (Case Q) |
| Category (PH) | The first path segment under `input/` of a PH dataset version. The count differs between sources; re-count and date it |
| Endpoint generation | One of two result-endpoint styles of the classification endpoint client, set per environment. A wrong one reports `generation_mismatch`, never a wrong class (Case DR) |
| Per-category applicability | A PH policy rule that removes fields that do not apply to a category before scoring |
| PH plugin | `ph_ekyc_normalized_v1`: NFKC, case-folded, whitespace and commas removed; canonical equals normalised |
| Source (classification) | The label row's origin, for example `bu_case`. Results are reported per source |

## FAQ

### Starting

**1. Where do I start on a new form?**
With the ground-truth file, before the scaffold and before any schema. Run the strict loader and the metadata-only audit, list constants, sparse columns, label-only columns and layout-exclusive fields, and ask the consuming team which fields they use. (Pages 2 and 4; [[Appendix D: Onboarding Checklist]] steps 0 and 1.)

**2. Why not write the schema from the field list I was given?**
A field list says what people expect; the file says what will be scored. They differ in names, in constants, in split or combined columns (Case DF). The manifest loader refuses a manifest whose ground truth does not load or has no data row, which is the code form of the same idea.

**3. Which tool creates a new form?**
`init_form.py` registers it and creates empty folders and a stub. It does not write the bundle, the policy, the knowledge file or the project copy, and it cannot pick the dataset family. [REPOSITORY RULE: gap, page 3.]

**4. Which tool creates the first version of a new dataset?**
None, as read at the time of writing. The dataset tool creates children of an existing version. The first version is placed by hand after the scaffold; ask the owner how its lineage starts.

**5. How long does an onboarding take?**
The repository has no time target and this series gives none. The pages say where the time goes: ground truth that does not match the field list, hardcoded defaults, undisciplined iteration and the service-side stores (page 1).

### Ground truth and schema

**6. What if the ground-truth file has two columns with the same key?**
The strict loader raises an error: field keys must be unique. Rename the keys in the file, not in the loader.

**7. What do I do with a column that has the same text on every row?**
Treat it as a constant tag and pin it in postprocessing. A prompt can be ignored; a rule cannot (Case DB).

**8. The ground truth always puts a space between name parts and the handwriting has none. Postprocess?**
No: it is a scoring convention. Put the field in the policy's canonical name fields (Case DG). Postprocessing cannot reliably guess where the split belongs.

**9. A field is split in two in the schema but the ground truth has the old combined column. What now?**
Map or normalise the legacy column before scoring (key map, or a rule), and expect the split to touch schema, hints, regions, postprocessing, tests and the deployed profile. Copy, then diff, so a production-only setting is not lost (Case DF).

**10. Can I edit a frozen ground truth when I find an error?**
No. A correction is a new child version with a trigger, a decision and a confirmation. A suspected error goes to the data owner first.

### Hardcodings and checks

**11. The sync check says PASS. Is the new project in sync?**
Only the project the check names: the JP project and its release are module constants. It takes no project argument. For another project nothing is checked automatically; write down what replaces it.

**12. Why must I pass the country on every command?**
Several tools default to `jp`: the form definition, the scaffold, the matrix runner and the feature-config reader. A run without the country can silently read the JP configuration key.

**13. A profile change showed 0.0 points. Converged?**
Not until the run log shows the new value. A parameter present in the profile may not be read by the active path (Case DC). The code counts a 0.0 as a low gain and cannot know.

**14. Does a passing release validation cover my new form?**
Not unless the manifest lists it. The default manifest is the JP four-form release, and the validator checks the cache path under the JP dataset path. The official release builder has a fixed four-form table.

**15. Why does the PH runner refuse to start?**
By design: it requires `OCR_EVAL_PROJECT_ID` to equal the PH project id and an explicit dataset version ("never latest"). That is a hardcoding used as a guard.

### Iteration and stop

**16. What exactly stops the loop?**
The newest exact percentage strictly above 95, or at least 4 records where the last three each have a delta strictly under 2 and carry three different categories. Otherwise continue. (Page 6.)

**17. The PH guide says "three consecutive non-improving candidates". Which rule applies?**
The code and the metrics guide agree with each other and differ from that older sentence. The code governs; report the difference as a documentation bug.

**18. Does a bad model swap help a streak?**
It can: a negative delta counts as under 2. That is why categories must be chosen honestly and why a revert is written in the journal with the basis you use for the next step (Case DO).

**19. Can I use the same category twice in a row and still stop?**
Not by the code: the last three must be three distinct categories. There is no category for "refinement" or "hint wording".

**20. How big must the set be before the percentage means something?**
The repository gives no minimum. With 12 marked documents one document is about 8 points (the metrics guide); a PH category of five documents swings by about 20 points. Report the set size next to every number and use repeats before you call a gain real.

**21. Who decides to stop?**
A human. The code writes the advice into each record; the stop decision, its reason and its owner are written separately ([[Appendix A: Templates]] 6).

### Second country, classification and the service

**22. What is the main difference between JP and PH?**
The machinery: PH runs only against the deployed service over HTTP, has no local bundle, uses its own scoring plugin and a version-chain loader, and has no automatic drift check. The ground-truth contract, the journal and the stop rule are shared (page 7).

**23. How many PH categories are there?**
The sources disagree (guides, the dataset README, the project's category file and registry). Re-count in the files and write the date. This series gives no firm number.

**24. How do I know which model served a PH arm?**
Not from the deployed configuration version: the service reads it once per warm container. Force cold starts and verify from provider events; label an unverified arm `asserted` in the runner (Case Q).

**25. Is classification onboarded like a form?**
No. It onboards labels per source, not a field schema: the folder is the label, a dry run comes first, then the run, then an endpoint check after a deploy. Its defaults are JP-bound, so a new country passes its own dataset directory and service repository.

**26. A classification check failed with `generation_mismatch`. Is the class wrong?**
No: the client used a result endpoint generation the environment does not have. Read the environment table in the endpoint client before trusting a pass or a fail (Case DR).

**27. Is the form deployed when the local run passes?**
No. A form needs both service stores (the profile and the feature config); the service side moves by pull request, the database push is asked separately, and one real job should run (Case AJ). A local run is never DEV, UAT or production approval.

### Process

**28. What goes in the knowledge file and where is it?**
Four sections (facts and gotchas, bugs faced, attempts, open questions), dated, newest first, no values. It lives under the project folder and is git-ignored: it exists on one machine, so keep your own copy.

**29. What is the minimum I can do if the work is a throw-away POC?**
The eight habits of page 10: read the ground truth first, pass every choice explicitly, one baseline, a journal, a stop rule before you start, reopen images for mismatches, check both service stores, write what each check does not cover. A flat folder and one baseline can be enough when nothing will be deployed or maintained.

**30. What does this approach not do?**
It does not decide what the consumer needs, does not make a five-document smoke statistical, does not create the service-side files, does not approve anything and is not enforced by the repository except where a page names a code rule.

---

Related: [[Appendix A: Templates]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | [[Home]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
