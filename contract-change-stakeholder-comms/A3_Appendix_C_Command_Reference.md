# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Decision Catalogue]]

> AI reader note: this appendix lists only commands and options that were read in the scripts' argument parsers at the time of writing. Run every command from the workspace root with the workspace interpreter (`ocr_eval_mlflow/.venv/bin/python`) unless a row says otherwise. Placeholders in angle brackets are yours to fill; `<TICKET>` is the case folder name, which this document never spells out. Never paste a document value, a job id or a ticket id into a page that quotes these commands. If a command here disagrees with the script, the script wins: re-read its argument parser and fix this page.

---

## How to read this page

| Column or mark | Meaning |
|---|---|
| Reads | Reads files or code only; changes nothing |
| Writes local | Changes a local, git-ignored case file (`cases/<TICKET>/case.json`) |
| Writes output | Writes a file you name with an output option |
| External write | Changes a shared system (Jira, a page, DynamoDB, git remote). None of the commands on this page does that |

All commands here are local. Jira, page and deploy actions go through the agent with the user's approval, not through these scripts.

## 1. `case.py`: the case record and the checklist

Path: `ocr_eval_projects/scripts/bugfix/case.py`. Form: `python ocr_eval_projects/scripts/bugfix/case.py [--project <id>] <command> ...`. The `--project` option comes before the command and defaults to `vision_document_ocr`.

| Command | Purpose | Effect | Notes |
|---|---|---|---|
| `next <TICKET>` | Print the checklist, the recorded decisions, the Jira status gate and the next mandatory step | Reads | Prints `STOP: ask the user for approval first` when the next step needs approval |
| `decide <TICKET> <key> --question "..." --choice "..." --decided-by user\|default\|bu\|owner` | Record one consumer- or BU-facing decision | Writes local | All three options are required; the same key replaces the earlier record; then prints the checklist |
| `plan <TICKET> [--variants ...] [--documents ...] [--repeats N] [--gates ...] [--approver ...] [--approved-by ...] [--dataset-version <dataset>:<version>]` | Write or approve the plan | Writes local | `--approved-by` prints a reminder to also run the `step` command for `p1_approval`; `--dataset-version` also reads the frozen dataset versions and warns about a newer one |
| `update <TICKET> [--track accuracy\|contract\|defect] [--root-cause <bucket>] [--expected-value-status <level>] [--status <status>] [--note ...] [--run <id>] [--pr <id>]` | Update fields of the case | Writes local | Notes, runs and pull-request references are appended; other fields are replaced |
| `step <TICKET> <step> <status> [--reason ...] [--evidence ...]` | Mark a checklist step | Writes local | Status is one of `pending`, `done`, `skipped`, `n_a`; a `skipped` or `n_a` step needs a reason (`validate` complains otherwise); evidence is a run id, job id, commit or path, never a value |
| `checklist <TICKET> [--init]` | Print the checklist; `--init` adds one to a legacy case | Reads (Writes local with `--init`) | |
| `show <TICKET>` | Print the whole record | Reads | Keep the output out of tracked pages |
| `list` | One line per case | Reads | |
| `validate` | Check every case | Reads | Prints `PASS` or `FAIL`; exit code 1 on `FAIL` |

Allowed values read from the code at the time of writing:

| Option | Values |
|---|---|
| `--decided-by` | `user`, `default`, `bu`, `owner` |
| `--track` | `accuracy`, `contract`, `defect` |
| `--expected-value-status` | `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed` |
| `--root-cause` | `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` |
| `--status` (case) | `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix` |
| Step ids used on the contract track on these pages | `p0_classify`, `p1_decisions`, `p1_plan`, `p1_approval`, `p2_baseline`, `p2_candidate`, `p5_confluence`, `p5_jira`, `p5_comms`, `p4_dev_test`, `p7_uat_test`, `p8_dev_done`, `p8_notify` (the full list is `case_workflow.PHASE_STEPS`) |

Exit codes: `0` on success; `2` when the case does not exist for a command that needs one (the message shows how to create it) and when the parser rejects an option value; `1` from `validate` when it prints `FAIL`.

SIMULATION examples (invented key values; no real case):

```text
python ocr_eval_projects/scripts/bugfix/case.py update <TICKET> --root-cause code --track contract
python ocr_eval_projects/scripts/bugfix/case.py decide <TICKET> empty_value --question "Empty value for riderNames: null or []?" --choice "[]" --decided-by user
python ocr_eval_projects/scripts/bugfix/case.py decide <TICKET> stored_jobs --question "What do stored jobs return?" --choice "keep stored shape, no migration" --decided-by default
python ocr_eval_projects/scripts/bugfix/case.py step <TICKET> p5_confluence done --evidence "page version before: <n>"
python ocr_eval_projects/scripts/bugfix/case.py next <TICKET>
python ocr_eval_projects/scripts/bugfix/case.py validate
```

### What `validate` checks for decisions, and what it does not

| Checked | Not checked |
|---|---|
| A decision has a non-empty choice and a decider from the four values | That the four named keys exist |
| On the contract track, `p1_decisions` marked `done` with an empty decision list fails | That `stored_jobs` or `empty_value` was asked |
| The track is one of three values | That you compared the stored value with the original before choosing the track |

A `default` decision is accepted by the validator. Nothing forces you to list it as an open item; that is a manual duty (see [[6. Decisions to Record and Who Makes Them]]).

## 2. `api_result_shape_probe.py`: what the consumer would receive

Path: `ocr_eval_mlflow/scripts/run/api_result_shape_probe.py`. Use it to prove the response shape through the real result route of one checkout.

| Item | Detail |
|---|---|
| Run with | The service's own Python environment, with the current directory set to the service checkout under test: the base checkout for the baseline, the fix branch for the candidate. The script adds the current directory to the import path and imports the service application |
| Options | `--pipeline-dir <dir>` (required), `--doc-type <type>` (default: one medical form's type), `--fields <name> [<name> ...]` (default: one field), `--out <file>` (required) |
| Input | Every `*.json` file in `--pipeline-dir` that holds a `fields` key; each becomes a fake completed job in an in-memory store |
| Output | One JSON file: for each input file, `http_status`, `pipeline_has_marker` and, for status 200, the requested fields as the response gives them |
| Effect | Reads the input folder; writes the `--out` file; prints `ok <count>`; does not touch a real job store, DynamoDB or a deployed service |

SIMULATION call (placeholders):

```text
cd <service checkout>
<service python> <workspace>/ocr_eval_mlflow/scripts/run/api_result_shape_probe.py --pipeline-dir <dir of pipeline outputs> --doc-type <type> --fields riderNames --out <runtime dir>/api_riderNames.json
```

Limits, read from the script:

| Limit | Consequence |
|---|---|
| The marker comes from the stored pipeline output (`pipeline_has_marker` is true when the file holds `responseListFields`) | The probe tests the router, not the config: the input outputs must have been produced by a checkout whose config has the key |
| Defaults are one form type and one field | Pass `--doc-type` and `--fields` for anything else |
| The token it builds carries fixed claims (country, channel, scope) | It does not test authorisation rules |
| Files without a `fields` key or that are not valid JSON are skipped silently | A short `ok <count>` can hide skipped files; compare the count with the folder |
| The output holds document values | Keep it in the runtime folder outside git; never paste it into Jira, chat or a page |
| Fake store, no worker, no confidence step | It cannot show how a real job is stored; use a real DEV job for that |

## 3. `list_contract_compare.py`: baseline against candidate

Path: `ocr_eval_projects/scripts/bugfix/list_contract_compare.py`. Use it after the probe to count what changed.

| Item | Detail |
|---|---|
| Options | `--runs-dir <dir>` (required), `--gt <csv>` (required), `--field <name>` (default: one field), `--out-dir <dir>` (required) |
| Input | Folders in `--runs-dir` whose names match `*_r<digits>` (for example a baseline and a candidate with a repeat number), each holding `api_<field>.json` from the probe; a ground-truth CSV with two header rows (labels, then keys) that has a `FileName` column and the field column |
| Output | `contract_comparison.json` and `contract_comparison.md` in `--out-dir`, and the Markdown table on screen; aggregates only |
| Counted per run | Documents, HTTP 200, documents with the list marker, value kinds, validator kinds, confidence histogram, list-size histogram, invalid list items, the "list equals raw split" ratio, scored and unscored documents, exact match, populated exact, blank correctly empty |
| Effect | Reads inputs; writes only the two files in `--out-dir` |

Limits, read from the script:

| Limit | Consequence |
|---|---|
| The pipeline subfolder is hard-coded (`ocr_aws_local/medical_certificate_simplified` under each run folder) and is read for every document whose value is a list | For another form the script fails or reads the wrong folder until it is edited |
| The default field is one field | Always pass `--field` |
| The "list equals raw split" check splits the raw text on line breaks only; the service splits on many separators | A correct split can count as a mismatch when the raw text has commas or full stops; use the column as a smoke check for newline-delimited fields |
| Scoring joins list items with line breaks and compares with the ground-truth text | A field whose ground truth uses another separator scores wrong |
| Documents without a ground-truth row are counted as unscored | A good "exact" ratio can rest on few documents; read the scored count |
| It counts shapes and text equality, not meaning | It does not replace the A/B gate on the release set |

## 4. Order of use and what each step proves

| Step | Command | Proves | Does not prove |
|---|---|---|---|
| 1 | Probe on the base checkout, then on the candidate checkout | The shape that the route returns for the same stored outputs | That the pipeline wrote the marker in a real run |
| 2 | Compare tool on the run folders | Counts of kinds, sizes, confidence labels and exact match | Anything outside the folder names it reads |
| 3 | `case.py step ... done --evidence "<run id or path>"` | That you recorded the step | That the step passed; the evidence file shows that |
| 4 | `case.py validate` | The record is internally consistent | That the decisions are right or complete |

## 5. Other scripts named in the agent text (not documented here)

`trace_job.py`, `uat_promote_check.py`, `config_snapshot.py`, `open_pr.py`, `service_worktree.py` and `ticket_runs_summary.py` sit next to `case.py`. They are covered in the bug-fix workflow package; their options were not re-read for this appendix, so do not copy options from this page for them.

## What is not here

- No command sends a Jira comment, a message or an email. Those are actions of the agent after approval, and the drafts are saved as files.
- No command updates a field-names page; that is done through the page tools with the user's approval.
- There is no command that checks the four decision keys, the separator expression in both places, or a consumer's reading of the field.

---

Related: [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]] | [[Appendix H: Source Map and Where to Look in the Repository]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Decision Catalogue]]
