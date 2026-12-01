# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to plan a form or country onboarding, record what a ground-truth file contains, derive a schema, audit a new form for hardcodings, write one iteration record, write down a stop or continue decision, or lay out a project for a new country. Fill every `<placeholder>`. Never invent a value: a count or hash that a script printed is marked `[MEASURED]`, a rule that comes from the code, a test or a repository document is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a statement we could not verify is `[HYPOTHESIS]`, and an invented example is `[SIMULATION]`. All seven templates are guidance of this series, except where a line carries the repository tag. The repository has its own templates beside the data (the dataset templates folder, the project's release templates, the PH prompt-iteration templates, the knowledge templates under `docs/templates/knowledge/`); these templates are built to sit beside them, not to replace them. Never put document values, customer data, job ids, ticket ids, account ids, table, bucket or log-group names, or host names into a filled template that leaves your machine. Counts, hashes, field names and aliases such as `doc-A` are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count, a size or a hash that a script printed, copied with the command that printed it | The person who ran the command |
| `[REPOSITORY RULE]` | A rule written in code, a test or a repository document; copy it, do not edit it | Copy from [[Appendix D: Onboarding Checklist]] |
| `[GUIDANCE]` | Advice of this series; a team may change it | The owner of the onboarding |
| `[HYPOTHESIS]` | A statement not verified, with the check that would settle it | Leave the marker until the check is done |
| `[SIMULATION]` | An invented value that shows how a field is filled | Anyone, never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one onboarding: the onboarding plan (1) is written first, the ground-truth intake record (2) when the file arrives, the schema derivation sheet (3) before any schema is written, the hardcoding audit sheet (4) before the first run, the iteration journal entry (5) after every iteration, the stop-rule decision record (6) when the loop ends, and the new-country project skeleton (7) only when the work is a second country, not a second form.

Keep filled templates next to the form's local knowledge file (local and git-ignored). They are not a repository format: the machine-readable records are the journal file (template 5 maps onto it) and the dataset manifests.

## 1. Onboarding plan

One page, written before the first run, kept up to date. It is the page that a director, a PM and an auditor can read. `[GUIDANCE]`

```markdown
# Onboarding plan: <form or document family>, <country>

Owner: <name>     Opened: <date>     Last updated: <date>
Scope: <one form | several forms | a new country | classification only>
Consumer: <team that uses the fields>   Fields the consumer really uses: <list asked at intake | not asked yet>
Decisions that are the user's (empty values, types, behaviour for stored jobs): <list> -> asked on <date>, answer <text>

## Inputs
| Item | State | Evidence |
|---|---|---|
| Source documents | <n> documents, channel <approved channel> | intake record (template 2) |
| Ground truth | <file>, independent? yes | no (authored by <role>) | intake record |
| Field-definition sheet | present | absent; remarks column read? yes | no | schema sheet (template 3) |

## Explicit choices (written, not defaulted)  [REPOSITORY RULE: defaults answer the first project's question]
country=<x>  dataset family=<x>  dataset=<x>  version=<x>  project id=<x>  service repository=<x>  lanes=<list>

## Steps (see Appendix D for the evidence that closes each)
| # | Step | Owner | Planned | Done | Evidence |
|---|---|---|---|---|---|
| 0 | Intake | <name> | <date> | | |
| 1 | Read the ground truth | <name> | | | |
| 2 | Scaffold | <name> | | | |
| 3 | Draft bundle and policy | <name> | | | |
| 4 | Sync the project copy | <name> | | | |
| 5 | Baseline run | <name> | | | |
| 6-7 | Iterate, stop or continue | <name> | | | |
| 8 | Graduate if needed | <name> | | | |
| 9-10 | Freeze, register, pin | <name> | | | |
| 11 | Service side (pull request, approved pushes) | <service owner> | | | |
| 12 | Knowledge, map, catalog | <name> | | | |

## Stop rule, written before the first run
Above 95 percent exact, or 4 or more records whose last three each gain under 2 points with three different approach categories. [REPOSITORY RULE: iteration.py]
Set size: <n> documents, <n> scored fields; denominator = <fields | documents>. One document moves the result by about <100 / n> points [MEASURED by arithmetic].

## Known tool gaps that apply  [REPOSITORY RULE as stated on page 3]
- [ ] The scaffold does not write the bundle; plan: draft locally, deploy by pull request, then mirror [GUIDANCE]
- [ ] No tool creates the root version of a new dataset; plan: <how the first version and its lineage start; owner asked on <date>>
- [ ] The sync check covers one project; for this project drift is checked by: <hand check | not checked>
- [ ] Release tooling covers four JP forms; for this form: <what replaces it>

## What this plan does not cover
<for example: no approval claim; a smoke is not approval; the service deploy is a separate release>
```

Notes:
- The set-size line exists because the stop rule reads percentages, and a percentage on a small set is coarse (Case DH, page 6).
- "Decisions that are the user's" is a repository rule of the shared instructions; the answers are recorded, not assumed.
- The two-row ground-truth file and the manifest loader are the contract; the plan only says where the file is.

## 2. Ground-truth intake record

Written when a ground-truth file or a document batch arrives. It holds counts, hashes and names only. `[GUIDANCE]` built on the dataset intake checklist `[REPOSITORY RULE]`.

```markdown
# Ground-truth intake record: <form>, <country>, <date>

Received from: <role or team>     Channel: <approved channel>     Received: <date>
Stored at: <path under the git-ignored input and ground_truth folders>  (never in git)

## Documents
| Check | Result | Evidence |
|---|---|---|
| Count of documents | <n> [MEASURED] | file listing |
| SHA-256 and size recorded for every file | yes | no | <source mapping or manifest file> |
| Duplicate check by hash against existing versions | <n> duplicates | <command or file> |
| Extension and real format agree (extensionless objects renamed by real format, never converted) | yes | no | <note> |
| Category or form assigned | <how> | wrong category = a classification case, not a ground-truth edit |
| Layout variants present (old / new, scan / photo) | <list> | <how found> |

## Ground-truth file
| Check | Result | Evidence |
|---|---|---|
| Two header rows (labels, then field keys) | yes | no | strict loader result |
| Keys unique, `FileName` present, equal row lengths | yes | no | loader error text if no |
| Encoding | UTF-8 with or without BOM | <note> |
| Rows (data) | <n> [MEASURED] | metadata-only audit output |
| Unkeyed (label-only) columns | <n> | decision: drop with the loader option | keep |
| Confirmed by | <BU | owner | self-authored> | if self-authored: pseudo-ground-truth, every mismatch re-checked against the image (Case DN) |
| Unknown cells left empty; an expected blank is a valid value | yes | no | |
| Scope file needed (partial confirmation per document) | yes | no | `ground_truth_scope.json` |

## Metadata-only audit
Command: `ocr_eval_workbench/scripts/audit_gt.py --gt-csv <file> [--required-field <key> ...]`  (prints shape and coverage, no cell values)
Output saved as: <file name>

## Findings that change the next step
| Finding | Count | Consequence |
|---|---|---|
| Constant column (same text on every row) | <n> | pin in postprocessing, not prompt (Case DB) |
| Sparse column (empty on most rows) | <n> | optional field, or layout-exclusive; read the remarks column |
| Shadow or raw column | <n> | scored or not is a policy choice |
| Column name differs from the schema name | <n> | key map in the policy (Case DF: a split field kept the old combined column name) |
| Spacing or width convention | <describe, no values> | evaluator policy, not postprocessing (Case DG, Case X) |

## Open questions to the data owner
| Question (no values) | Asked on | Answer |
|---|---|---|
| <question> | <date> | <answer> |
```

Notes:
- A frozen ground truth is never edited. A correction found later goes to a new child version with a recorded reason `[REPOSITORY RULE]` (page 4).
- Counts go in chat, tickets and knowledge notes; values never do `[REPOSITORY RULE]`.

## 3. Schema derivation sheet

Filled from the real key row, never from a field list. It becomes the schema, the key map and the scoring decisions. `[GUIDANCE]`

```markdown
# Schema derivation sheet: <form>

Ground-truth file: <path>   read on <date>   keys in row 1: <n> [MEASURED]
Field-definition sheet used: yes | no     Remarks column read for layout-exclusive fields: yes | no
Consumer's list of fields in use: <list | not asked>

| Column (row 0 label) | Key (row 1) | Kind | Seen in rows | Schema name | Scored? | Where the rule lives | Case |
|---|---|---|---|---|---|---|---|
| <label> | `FileName` | file key | <n> | not a field | no | loader: the file key is never a field | |
| <label> | <key> | constant tag | same text on <n> of <n> | <name> | <yes | no> | postprocessing pin | DB |
| <label> | <key> | scored field | <n> distinct | <name> | yes | | |
| <label> | <key> | sparse optional | empty on <n> of <n> | <name> | yes | | |
| <label> | <key> | layout-exclusive (<old | new> only) | <n> | <name> | yes | routing signal from another field | AI |
| <label> | <key> | shadow raw field | <n> | <name>Raw | <policy choice> | policy | |
| <label> | <key> | metadata | <n> | n/a | no | `gt_skip_columns` | |
| <label> | (blank) | label-only | <n> | n/a | no | loader option `drop_unkeyed_columns` | |

## Policy block (sidecar file in the evaluation repository)
| Key | Value | Reason |
|---|---|---|
| `gt_key_map` | <GT name -> schema name, or empty> | <why the names differ> |
| `gt_skip_columns` | <list> | <why; read fields evaluated after the change> |
| `canonical_name_fields` | <list> | <spacing convention of the GT> |
| `fuzzy_threshold`, `fuzzy_medium_threshold` | <90.0 and 85.0 are the scaffold defaults> | <kept or changed, why> |

## Counts to check  [MEASURED]
Schema fields: <n>   Scored fields: <n>   Shadow fields: <n>   Constants pinned: <n>   Fields evaluated after the policy: <n>
Rule: if "fields evaluated" is lower than "scored fields", find out which column the skip list hides. [REPOSITORY RULE: a skipped column is never scored (Case C)]

## Decisions that need the owner
| Decision | Options | Asked on | Answer |
|---|---|---|---|
| <for example: empty value for a missing optional field> | <option A | option B> | <date> | <answer> |
```

Notes:
- Schema size is a derived fact, not a design choice: one form carried 28 scored fields plus 11 shadow raw date fields `[MEASURED in a local note at the time of writing]`.
- The scaffold writes an empty `schema_fields` list on purpose: the schema comes after the file has been read (page 2).
- Name this sheet "derived from" a real file and a date; a sheet without a file name is a guess.

## 4. Hardcoding audit sheet

Filled before the first run on a new form or country. `[GUIDANCE]` for the audit; the defaults listed are `[REPOSITORY RULE]` as read at the time of writing (page 5). Re-run the search in step 1: files change.

```markdown
# Hardcoding audit: <form or country>, <date>

Repositories and commit state: workspace repo clean? <yes | no>   service repo on `develop`, pulled? <yes | no>
Search done (literal country code, project id, release id, form names): <command> -> <n> hits [MEASURED]

| # | Class | Question | What I found | Explicit value I pass | Evidence | Status |
|---|---|---|---|---|---|---|
| 1 | Country default | Does every command pass the country? | <commands without it> | country=<x> | command line in the plan | open | closed |
| 2 | Dataset family and folder | Is the folder under the right family and country? | <path> | family=<x> | folder listing | |
| 3 | Project constant | Does the sync check take a project argument? | it takes only `--write`; project id and release id are module constants | state in the plan what is not checked | plan line | |
| 4 | Release tooling | Does release validation cover this form? | default manifest is the JP four-form release | <manifest option or own loader> | | |
| 5 | Form assumptions | Does any code assume another form's model, file type or prompt file? | <list> | | first run result | |
| 6 | Dead parameter | Does each changed profile value appear in the run log? | <per change> | | log line | |
| 7 | Identity and keys | Is the form name equal to the deployed document type, in every store? | <stores> | | search for the old name | |
| 8 | Harness parity | Does the harness feed the model what production feeds it? | <image size, resolution, file handling> | | comparison note | |
| 9 | Generated narratives | Does the first report carry another form's wording? | <yes | no> | fix the generator, not the output | | |
| 10 | Classification defaults | Does the run use the JP dataset or the default service checkout? | <yes | no> | `--dataset-dir`, `--service-repo` | | |
| 11 | Scaffold limits | Which of these did the scaffold NOT do? bundle file, policy, knowledge file, project copy, dataset family choice | <list> | | | |

## What each green check covers  [GUIDANCE]
| Check | Passed on | It covers | It does not cover |
|---|---|---|---|
| Sync check for config copies | <date> | the JP project's copies and registry hashes | any other project (page 5) |
| Release validation | <date> | the manifest it was given | forms outside the manifest |
| Mirror test (config mirror byte-for-byte) | <date> | service config files copied into the evaluation repository | a form that is not yet in the service repository |

## Result
Open items that block the first run: <list>   Accepted risks, with owner and date: <list>
```

Notes:
- Row 6 is the cheapest row and the one most often skipped (Case DC): a 0.0 delta with no new value in the log means "dead parameter", not "converged".
- Row 3 is the row that turns "PASS" into an honest sentence: which project the check names.

## 5. Iteration journal entry

One entry per iteration. The machine-readable record is the append-only journal file written by `record_iteration.py`; this template is the thinking you write before you run the command. `[REPOSITORY RULE]` for the fields and the eight categories; `[GUIDANCE]` for the order.

```markdown
# Iteration <v#>: <label>

Date: <date>   Form: <form>   Set: <n> documents, <n> fields; denominator = <fields | documents>
Previous record: <v#>, exact <number> percent     Baseline run key: <key>     This run key: <key>

## Hypothesis (one lever)
Cause class: prompt | schema | image preparation | provider or model | postprocess | ground truth | orchestration
Hypothesis: <one sentence: if I change X, field group Y improves because Z>
Approach category (exactly one of the eight): baseline | postprocess_normalization | routing_logic |
  rendering_resolution | evaluation_scoring_rule | date_extraction_redesign | model_swap | segmentation
Trigger facts (counts and field names, no values): <list>
Change made (one lever): <list of files or settings>

## Evidence that the change took effect
Run log shows the new value? yes | no | not applicable     Line or key: <text, no values>
Mismatch counts before and after for the targeted fields: <n> -> <n>

## Result
exact_pct: <number> (0 to 100)     Delta against the previous record: <computed by the code, do not type it>
Worst fields now (names only): <list>     Regressions on other fields: <list | none>
Guardrails checked: <failed documents, retry rate, latency vs baseline | not applicable>
Convergence decision written by the code: continue | stop_accuracy_target | stop_low_gain_streak

## Revert note (only if this change was reverted)
Reverted? yes | no     Basis I use for the next step: previous record | best kept run     Reason written in the journal: <text>

## Command to append the record
python ocr_eval_mlflow/scripts/run/record_iteration.py --journal <file> --form-name <form> --label "<label>" \
  --hypothesis "<text>" --exact-pct <number> --approach-category <category> \
  --condition-run-key <key> --baseline-run-key <key> \
  --trigger-fact "<text>" --change "<text>" --worst-field <name> --guardrail "<text>"
```

Notes:
- The code assigns the id (`v1`, `v2`, ...), computes the delta against the previous record and fills the decision. You supply the percentage and an allowed category `[REPOSITORY RULE]`.
- Tracking options (`--tracking-uri`, `--bundle`, `--dataset-manifest`, `--output-dir`) are supplied together or not at all; with them the command also records an MLflow parent run `[REPOSITORY RULE]` (Appendix C).
- Choose the category honestly: the stop rule depends on it, and there is no value for "refinement" or "hint wording" (page 6).
- The record does not know what the percentage measures. The denominator line above is how a reader finds out.

## 6. Stop-rule decision record

Written when the journal says stop, or when someone wants to stop or continue against what the code says. The code computes advice; this record is the human decision. `[GUIDANCE]`

```markdown
# Stop-rule decision record: <form>, <date>

Journal file: <path>     Records: <n> [MEASURED]     Set: <n> documents, <n> fields

## What the code says
| Record | Category | exact % | Delta against previous | Decision stored |
|---|---|---|---|---|
| v<N-3> | <category> | <number> | <number> | <decision> |
| v<N-2> | <category> | <number> | <number> | <decision> |
| v<N-1> | <category> | <number> | <number> | <decision> |
| v<N> | <category> | <number> | <number> | <decision> |

Rule check by hand  [REPOSITORY RULE: convergence_decision]
- [ ] Newest exact percent strictly above 95?  <yes | no>
- [ ] At least 4 records?  <yes | no>
- [ ] Each of the last 3 deltas present and strictly under 2 (negative counts)?  <yes | no>
- [ ] Last 3 categories all different?  <yes | no>
- [ ] Every changed parameter visible in the run log (a 0.0 may be a dead parameter)?  <yes | no>

## Reading by a human (only if it differs from the code)
Basis used: previous record | best kept run     Reason: <text>     Revert in the history? <yes | no>
Remaining gap to the target: <points>; where it sits: model misreads <n> | ground truth <n> | schema <n> | scoring <n> (verdict per mismatch after reopening the image)

## Decision
Decision: stop | continue | stop and graduate (second lane or segmented profile)
Decided by: <name, role>     Date: <date>     Written reason: <text>
If continue: next lever must come from a category not in the last three: <category>
If stop below target: handed to <owner> with the open items: <list>

## What this decision does not say
It is not an approval for DEV, UAT or production. A smoke or a local run is not approval. [REPOSITORY RULE]
```

Notes:
- If the PH guide's older wording ("three consecutive non-improving candidates") is quoted in a discussion, the record says so and says that the code governs (page 6).
- A stop that depends on how the delta is read is a human decision with a written reason; do not edit a stored delta (Case DO).

## 7. New-country project skeleton

Only for a second country, not a second form. The tree mirrors the structure of the existing PH project (verified at the time of writing); every item is guidance for a new country, and the gaps are named. `[GUIDANCE]` with `[REPOSITORY RULE]` for the tracked versus local split.

```text
ocr_eval_projects/projects/<project_id>/          tracked: project.json, README.md, bugfix_profile.example.json
  project.json                                    locale, service block, mlflow namespace, allowed forms,
                                                  allowed lanes, data classification, artifact policy
  README.md
  bugfix_profile.example.json                     sanitised copy, tracked
  bugfix_profile.json                             LOCAL (company ids), git-ignored
  config/
    bundles/README.md                             says whether a local bundle exists (PH: no, deployed service only)
    forms/registry.json
    policies/README.md
    workbench/
  cases/        knowledge/        prompt_iteration/        data/        migrations/     LOCAL, git-ignored,
                                                                                         tracked templates only
ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/
  input/<CATEGORY>/<file>                         customer data, git-ignored
  ground_truth/<ground truth file>                customer data, git-ignored (two-row header)
  source_mapping.csv   release_manifest.json      hashes; the manifest is tracked
ocr_eval_mlflow/config/policies/<policy file>     metadata skip columns, per-category applicability
~/ocr_runtime/<project_id>/                       runtime data outside the repository
```

Checklist for the skeleton:

| # | Item | Done | Note |
|---|---|---|---|
| 1 | `project.json` states country, data classification, allowed lanes, experiment namespace | | PH: only the deployed development lane is allowed |
| 2 | Dataset family and country folder exist and hold one frozen version with hashes | | No tool creates the root version `[REPOSITORY RULE: gap]`; ask the owner how lineage starts |
| 3 | A converter from the business unit's spreadsheet to the two-row file | | Unmatched rows and unavailable values recorded; missing ground truth never scored as zero |
| 4 | A policy with metadata skip columns and per-category applicability | | Read fields evaluated |
| 5 | A lane adapter or the HTTP lane, and a runner with a hard project-id check | | Pass the country everywhere (page 5) |
| 6 | How you know which model served a run | | Cached config: cold start, then verify (Case Q) |
| 7 | Drift decision | | The sync check does not cover the new project; write what replaces it |
| 8 | Gates and stop rule written before the first iteration | | Small categories make per-category gates advisory (Case DQ) |
| 9 | Workspace map entry and scripts catalog updated | | `.github/workspace-map.json`, `docs/guide/scripts-catalog.md` |
| 10 | Nothing changed inside the service repository except by pull request | | `[REPOSITORY RULE]` |

Notes:
- The skeleton is a plan, not a generator: no script creates the whole tree, and this appendix does not claim one does.
- Local folders have no git history: do not delete them, and keep the knowledge file current.

---

Related: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix B: Glossary and FAQ]] | [[Appendix D: Onboarding Checklist]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
