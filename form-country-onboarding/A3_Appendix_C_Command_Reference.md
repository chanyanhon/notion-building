# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Onboarding Checklist]]

> AI reader note: this page lists the commands that matter for onboarding a form, a country or a classification set. Every option below was read in the script's `argparse` definition or source on 2026-11-27. No command was run against the real workspace for this page; the stop-rule and loader behaviour that the workshop relies on was checked by calling the real code on invented data in a scratch folder. Use only the commands and options listed here. If a user asks for an option that is not listed, say it is not documented here and point to the script's `--help` output or its source. Never run a writing command "to see what happens". Ask before anything that calls a provider, a service, a cloud account or a database. Placeholders are in angle brackets. This page contains no real ticket, job or document values.

---

## Conventions

- `MLF` below means: `cd ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python`. `WB` means: `cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python`. `PRJ` means the interpreter `ocr_eval_mlflow/.venv/bin/python` run on a script in `ocr_eval_projects/scripts/`; those scripts add their own source path.
- "Changes anything?" answers one question: does the command write a file, a record in MLflow, a git ref or a remote store? "Read-only" means it only reads.
- Exit codes: `0` success; `1` a check failed or an error was reported; `2` bad usage (argparse) or a deliberate stop. Where a tool differs, the entry says so.
- Series guidance: run the read-only form first and read its output before you run the writing form.

### Which command, when

| Lifecycle step (page 3) | You want to | Command | Changes anything? |
|---|---|---|---|
| 1 | See the shape of the ground-truth file without values | `audit_gt.py` | Read-only |
| 2 | Register a form and make empty folders | `init_form.py` | Writes |
| 3 | Draft a bundle from a manifest | `onboard_json.py --dry-run`, then without it | Dry run read-only; otherwise writes the bundle |
| 3 | Convert an old-repository form | `import_legacy_form.py` | Writes |
| 4 | Check project copies against their owners | `sync_project_config.py` | Read-only |
| 5 | One-document smoke | `run_workflow.py smoke` | Calls a service or provider; writes run output |
| 6 | Append an iteration record | `record_iteration.py` | Writes the journal |
| 6 | Read the journal | `read_iteration_journal.py` | Read-only |
| 9 | List, verify, freeze dataset versions | `dataset_version.py` | `list`, `log`, `verify` read-only; the rest write |
| 9 | Validate an official release | `validate_release.py` | Read-only |
| 10 | Register a release in MLflow without files | `register_mlflow_dataset.py` | Writes an MLflow run |
| 11 | Check that the service mirror is equal | `sync_ocr_aws_config_mirror.py --check` | Read-only |
| PH | Find the newest frozen PH version | `ph_release list`, `newer`, `latest` | Read-only |
| PH | Run a model arm | `ekyc_matrix` | Calls the deployed service; writes runs |
| Classification | Run the harness; check an endpoint | `run_classification.py`, `classification_endpoint_check.py` | See entries |

## Read-only commands

### `audit_gt.py` (step 1)

| Item | Detail |
|---|---|
| Script | `ocr_eval_workbench/scripts/audit_gt.py` |
| Command | `WB scripts/audit_gt.py --gt-csv <csv>` |
| Options | `--gt-csv` (required); `--document-key` (default `FileName`); `--expected-document` and `--required-field` (both repeatable) |
| Output | A JSON audit of shape, coverage, duplicates and malformed rows; it does not print cell values |
| Changes anything? | Read-only |

Run it on the ground truth before you write a schema (page 4). What it checks beyond the strict loader was not compared line by line.

### `read_iteration_journal.py` and `form_registry.py`

| Script | Command | Output | Changes anything? |
|---|---|---|---|
| `ocr_eval_workbench/scripts/read_iteration_journal.py` | `WB scripts/read_iteration_journal.py --journal <file> --form-name <form>` | A JSON summary of one journal | Read-only |
| `ocr_eval_workbench/scripts/form_registry.py` | `WB scripts/form_registry.py [--bundle-root <dir>] list-forms` (also `show-form <form>`, `validate-form <bundle>`) | Discovered forms and bundle checks, without executing a run | Read-only |

### `sync_project_config.py` (step 4)

| Item | Detail |
|---|---|
| Script | `ocr_eval_projects/scripts/sync_project_config.py` |
| Command | `PRJ ocr_eval_projects/scripts/sync_project_config.py` |
| Options | `--write` overwrites drifted copies from their owners; it takes no project option |
| Output | `[DRIFT] <message>` lines, then `PASS` or `FAIL`; with `--write`, one `[WRITE] <path>` line per copy |
| Exit codes | `0` PASS, `1` FAIL |
| Changes anything? | Default read-only; `--write` overwrites copies |

Limit: the script passes no project, so the parity module's default project id and release id apply (module constants; some inner functions accept a project argument, the command line does not). The check therefore covers one project and one release (page 5). A PASS says nothing about a new country project.

### `sync_ocr_aws_config_mirror.py --check` (step 11 evidence)

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` |
| Command | `MLF scripts/util/sync_ocr_aws_config_mirror.py --source-root <service resources> --mirror-root <mirror> --check` |
| Options | `--source-root` and `--mirror-root` (required); exactly one of `--check` or `--write`; `--manifest <file>` writes the full report |
| Output | One JSON line with `status`, `source_files`, `mirror_files` |
| Exit codes | `0` PASS, `1` otherwise |
| Changes anything? | `--check` read-only (except `--manifest`); `--write` copies files into the mirror and then re-checks |

### `validate_release.py` (step 9)

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/datasets/validate_release.py` |
| Command | `MLF scripts/datasets/validate_release.py [--manifest <file>]` |
| Options | `--manifest` (default: the JP four-form manifest in the dataset registry) |
| Output | A JSON result with `status`, `selected_versions`, `coverage_by_form`, `failures` |
| Exit codes | `0` PASS, `1` FAIL |
| Checks | Manifest loads; document counts; ground-truth and sources are regular files (no symlinks) with matching SHA-256; `ground_truth_map.json` present; the materialised cache matches |
| Changes anything? | Read-only |

Limits: a manifest without the legacy per-form counts must have exactly 5 documents per form; the cache check requires the source folder to sit under the JP dataset path. It validates JP releases, not another country.

### `dataset_version.py list`, `log`, `verify`

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` |
| Commands | `MLF scripts/datasets/dataset_version.py list --dataset-dir <family>/<country>/<dataset>`; `log --dataset-dir <dir>`; `verify --dataset-dir <dir> (--version <v> or --all)` |
| Common options | `--dataset-dir` (required); `--cases-root` (default: the project folder's `projects`) |
| Output | `list`: version, status, parent, tickets; `verify`: `[PASS]` or `[FAIL]` per version with the reasons |
| Exit codes | `verify`: `0` all pass, `1` any fail, `2` neither `--version` nor `--all` |
| Changes anything? | Read-only |

Run `list` before you pin a version. Never use "latest" by default (page 3, step 10).

### `ph_release` (second country)

| Item | Detail |
|---|---|
| Module | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/ph_release.py` |
| Command | `MLF -m ocr_eval_mlflow.datasets.ph_release <list or newer or latest> [--versions-root <dir>] [--pinned <v>] [--from <v>]` |
| Output | `list`: version, kind, status, parent per line; `newer`: the frozen versions newer than the pin; `latest`: the newest frozen version from `--from` |
| Rule | The newest version comes from the parent chain, never from a name or a file time; two frozen children of one parent is an error |
| Changes anything? | Read-only |

### `case.py` items for onboarding

The case tool belongs to the bug-fix workflow; only these items matter here. Script: `ocr_eval_projects/scripts/bugfix/case.py`; global option `--project` (default `vision_document_ocr`).

| Item | Command | Changes anything? |
|---|---|---|
| Validate every case and the ledger links | `PRJ ocr_eval_projects/scripts/bugfix/case.py validate` | Read-only |
| Next mandatory step of a ticket | `... case.py next <ticket>` | Read-only |
| Add a confirmed classification document | `... case.py cls-promote <ticket> --input <doc> --class-code <code> --internal-code <code> [--tuned-on] [--additional-document]` | Writes into the classification dataset |
| Check labels, files and the BU ledger | `... case.py cls-verify` | Read-only |
| Tag a document already present as a BU case | `... case.py cls-adopt <ticket> --file <labels.csv file column> --internal-code <code> [--tuned-on]` | Writes (updates the dataset's BU records) |
| Link a case to a ledger change | `... case.py gt-update <ticket> --dataset <d> --version <v> --change-id <id>` | Writes the case |

## Commands that write

### `init_form.py` (step 2)

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/setup/init_form.py` |
| Command | `MLF scripts/setup/init_form.py --form-name <f> --short-name <s> --dataset-name <d> --dataset-version <v> --profile-id <p> [--country <c>]` |
| Options | The five named options are required. Optional: `--bundle-filename`, `--registry` (default the form registry), `--repository-root`, `--documents-per-form` (default 5), `--country` (default `jp`) |
| Writes | An entry in the form registry; empty `input/` and `ground_truth/` folders with `.gitkeep` under `datasets/vision_document_ocr/<country>/<dataset>/versions/<version>/`; an onboarding stub in `config/forms/onboarding/` |
| Prints | One line per path: registry, dataset, input, ground_truth, onboarding, bundle |
| Errors | A duplicate form name or short name stops with a message (exit `1`) |

Limits: it prints the bundle path but does not write the bundle; it writes no policy and no knowledge note; it has no option for the dataset family, so it cannot scaffold under the eKYC family (page 3).

### `onboard_json.py` and `import_legacy_form.py` (step 3)

| Script | Command | Options | Writes |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/run/onboard_json.py` | `MLF scripts/run/onboard_json.py --manifest <file> --output-bundle <file> [--dry-run]` | `--manifest`, `--output-bundle` (required); `--dry-run` prints validity and profile id only | A draft bundle at `--output-bundle` |
| `ocr_eval_mlflow/scripts/util/import_legacy_form.py` | `MLF scripts/util/import_legacy_form.py --form-name <f> --profile-id <p> --schema-file <f> --ground-truth-csv <f> --sample-document <f> --output-manifest <f>` | Also `--output-bundle`, `--hints-file`, `--methods-file`, `--gt-contract-file`, `--postprocess-file`, `--field-specs-file`, `--pipeline-group` (default `whole_document_llm`); `--sample-document` is repeatable | A manifest, and a draft bundle if `--output-bundle` is given |

The manifest loader requires the sample documents to exist and the ground truth to pass the strict loader with at least one data row. Run `--dry-run` first. Point `--output-bundle` at a draft location, never at the service repository: the bundle folder in the evaluation repository must stay equal to the service files (page 3, gaps).

### `dataset_version.py new`, `add-change`, `apply`, `freeze`

| Command | What it does | Notes |
|---|---|---|
| `new --dataset-dir <d> --from <parent> --to <child>` | Creates a draft CHILD version | The name must match `v<major>.<minor>`; there is no command for a root version |
| `add-change --dataset-dir <d> --version <v> --ticket <t> --trigger <x> --decision-key <k> --field <f> --op <o> --expect-changed <n> --confirmation-kind <k> --confirmation-ref <r> --reason <text>` | Records one change in the ledger | `--trigger` in `bu_rule`, `gt_error`, `schema_change`, `policy_change`; `--op` in `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`; `--confirmation-kind` in `bu`, `owner_rule`, `pipeline_probe`; also `--value`, `--from-value`, `--to-value`, `--label`, `--source`. The user's decision must already be in the ticket's case |
| `apply --dataset-dir <d> --version <v>` | Rebuilds the ground truth and manifest from the parent plus the changes | Writes UTF-8 with a byte-order mark |
| `freeze --dataset-dir <d> --version <v> --approved-by <name>` | Makes the version final | Needs the user's approval; the code refuses to freeze while a change rests on `pipeline_probe` only (it needs `bu` or `owner_rule` confirmation) |

All four write inside the dataset folder. Ask before `freeze`.

### `record_iteration.py` (step 6)

| Item | Detail |
|---|---|
| Scripts | `ocr_eval_mlflow/scripts/run/record_iteration.py`; the workbench wrapper `ocr_eval_workbench/scripts/record_iteration.py` (same options plus `--runtime-root`) |
| Command | `MLF scripts/run/record_iteration.py --journal <file> --form-name <f> --label <l> --hypothesis <h> --exact-pct <n> --approach-category <c> --condition-run-key <k> --baseline-run-key <k>` |
| Repeatable | `--trigger-fact`, `--change`, `--worst-field`, `--bu-evidence`, `--guardrail`, `--artifact` |
| Tracking | `--tracking-uri`, `--bundle`, `--dataset-manifest`, `--output-dir` must be given together; then an MLflow parent run is recorded; `--analysis-id` is optional |
| Writes | Appends one record and writes the journal atomically; prints the record as JSON |
| Rules in code | Category one of the eight allowed values; `exact_pct` in 0 to 100; the id (`v1`, `v2`, ...) is assigned; `delta_pp` and `convergence_decision` are computed, not typed |

The stop decision is computed per record (page 6). The command accepts any number as `--exact-pct`; keep the measure and the denominator constant across records.

### `register_mlflow_dataset.py` and `convert_ph_bu_ground_truth_xlsx.py`

| Script | Command | Writes |
|---|---|---|
| `ocr_eval_mlflow/scripts/datasets/register_mlflow_dataset.py` | `MLF scripts/datasets/register_mlflow_dataset.py --release-manifest <file> [--tracking-uri <u>] [--experiment <e>] [--run-name <n>] [--context <c>]` | A metadata-only MLflow run; it accepts only the official release schema |
| `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` | `MLF scripts/util/convert_ph_bu_ground_truth_xlsx.py --bc-xlsx <f> --ni-xlsx <f> --source-mapping <f> --output <csv> --manifest <json>` | The canonical two-row CSV and a manifest |

Limit: the converter is written for two named workbooks and uses fixed row limits in its code. It is a pattern for a new converter, not a general one.

## Run commands

### Smoke, matrix and controlled experiment (step 5)

| Script | Command shape | Options worth knowing | Changes anything? |
|---|---|---|---|
| `ocr_eval_workbench/scripts/run_workflow.py` | `WB scripts/run_workflow.py smoke --input <dir> [--project-config <f>] [--primary-config <f>] [--max-docs 1]` | Subcommands `smoke`, `extraction-batch`, `confidence`, `extraction-and-confidence`; `--evaluate --gt-csv <f>` only with official ground truth; `--dataset-name`, `--dataset-version`, `--out-dir`, `--tracking-uri` | Calls the service or provider; writes run output and MLflow artifacts |
| `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` (calls `experiments/matrix.py`) | `MLF scripts/run/run_smoke_matrix.py --input-root <dir> [--project-config <f>] [--forms ...] [--country <c>] [--dataset-version <v>] [--dry-run]` | `--documents-per-form` (default 5), `--ground-truth-map`, `--lane`, `--environment`, `--confirm-uat`, `--bu-cases auto or off` | `--dry-run` plans only; otherwise calls the selected lanes and writes runs |
| `ocr_eval_mlflow/scripts/run/run_factor_matrix.py` | `MLF scripts/run/run_factor_matrix.py --spec <file> (--dry-run or --execute)` | Exactly one of `--dry-run` or `--execute`; `--condition`, `--out-dir`, `--run-baseline` | Dry run plans; `--execute` runs |

Country default, read in `matrix.py`: with `--project-config` the country comes from the project file; without it, the country becomes `jp`. Pass `--country` or a project config explicitly (page 5).

### `ekyc_matrix` (second country)

| Item | Detail |
|---|---|
| Module | `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` |
| Command | `OCR_EVAL_PROJECT_ID=<the PH project id> MLF -m ocr_eval_mlflow.experiments.ekyc_matrix --dataset-version <v> --arm <label> --appconfig-evidence <file> --appconfig-version <n> --expected-model <m> --model-verification <cloudwatch or asserted> --env-file <file>` |
| Other options | `--repeats` (default 3), `--repeat-start`, `--complete-from`, `--max-attempts` (default 3), `--expected-effort`, `--model-verification-ref`, `--prompt-revision`, `--prompt-sha256`, `--ocr-aws-commit`, `--code-sha256`, `--poll-interval-s`, `--poll-timeout-s`, `--category` (repeatable), `--policy`, `--allow-older-version <reason>`, `--out-dir`, `--project-config`, `--releases-root` |
| Guards in code | Stops unless the project-id variable equals the PH project id; `--dataset-version` is required ("never latest"); an older version needs a reason |
| `--dry-run` | Verifies everything locally, with no network and no MLflow run |
| Changes anything? | Without `--dry-run`: calls the deployed DEV service and writes runs and MLflow records |

### Model evidence for the cached configuration (PH)

| Script | Command | Output | Changes anything? |
|---|---|---|---|
| `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | `PRJ ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py --ticket <t> --label <l> [--version <n>]` | The hosted configuration and a small record, printed and written to the case evidence folder; `--env` accepts only `dev` | Reads the cloud (needs a valid SSO session and the local bug-fix profile); writes local evidence; never writes to the cloud |
| `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` | `PRJ ocr_eval_projects/scripts/bugfix/ekyc_model_check.py --expected-model <m> (--since-minutes <n> or --start-ms <ms> [--end-ms <ms>]) [--env dev or uat] [--ticket <t>] [--label <l>]` | A value-free verdict: `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL` or `NO_EVENTS` | Reads the cloud logs; with `--ticket` writes evidence into the case folder. Exit `0` only for `MODEL_CONFIRMED`, else `2` |

Both scripts are tied to the PH project by a constant and need the local bug-fix profile, which is git-ignored. They are PH tools, not a general model check.

### Classification

| Script | Command shape | Options | Changes anything? |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/run/run_classification.py` | `MLF scripts/run/run_classification.py --mlflow --output-dir <dir>` | `--dataset-dir` (default the JP classification folder), `--service-repo` (default the service checkout), `--source` and `--exclude-source` (repeatable), `--profile`, `--project-config`, `--dataset-version` (free text), `--repeat-index`, `--max-files`, `--concurrency` (default 3), `--dry-run`, `--mlflow-tracking-uri` | `--dry-run` writes only `dry_run.json` in the output folder. A real run needs `--mlflow` (otherwise a usage error, exit `2`), runs the service's code in its own virtual environment and writes results and an MLflow run |
| `ocr_eval_mlflow/scripts/run/classification_endpoint_check.py` | `MLF scripts/run/classification_endpoint_check.py --env <dev or uat or prod> [--dry-run]` | `--result-endpoint auto, unified or legacy`, `--dataset-dir`, `--source` (default `bu_case`), `--all`, `--exclude-source`, `--max-files`, `--profile-id` (default `classification_default`), `--concurrency`, `--output-dir`, `--env-file`, `--allow-prod` | `--dry-run` prints the plan and sends nothing. Otherwise it submits documents to the deployed endpoint (real jobs; PROD needs `--allow-prod`) and optionally writes `endpoint_results.json` |
| `ocr_eval_workbench/scripts/analyze_classification_run.py` | `WB scripts/analyze_classification_run.py --run-dir <dir> [--output <file>]` | | Read-only unless `--output` is given |

Exit codes of the endpoint check: `0` all labelled documents correct and no errors; `1` any miss or error; `2` a deliberate stop (PROD without `--allow-prod`, or a client that cannot be built). The result-endpoint generation per environment is the table `ENVIRONMENTS` in `classification/endpoint.py`; a wrong generation reports `generation_mismatch`, not a wrong class (page 7).

## Known tool limits (gaps, not rules)

| Limit | Where it shows | Plan around it |
|---|---|---|
| No command creates the ROOT version of a new dataset | `dataset_version.py new` needs `--from` | Place input and ground truth by hand in the scaffold folder; ask the owner how its ledger starts |
| `init_form.py` returns a bundle path but writes no bundle; no policy, no knowledge note | After the run the bundle file does not exist | Draft the bundle (`onboard_json.py`), deploy by pull request, then refresh the mirror (series guidance) |
| `init_form.py` cannot choose the dataset family | No option | Create other families by hand or extend the script |
| `sync_project_config.py` and the release tools are bound to the JP project and four forms | Module constants and a fixed form table | State in the plan that drift for a new project is not checked |
| `validate_release.py` expects JP paths and, for legacy manifests, 5 documents per form | Fixed checks in the script | Use a manifest with per-form counts, or write a loader for the new layout |
| `convert_ph_bu_ground_truth_xlsx.py` is bound to two workbooks with fixed row limits | Constants in the script | Write a converter for the new source and re-read its output with the strict loader |
| The PH evidence scripts need the local bug-fix profile and a cloud session | `PROJECT` constant; `[BLOCKED]` message on a failed read | Ask for a session; never paste identifiers |
| Classification harness defaults are JP-bound | `DEFAULT_DATASET`, `DEFAULT_SERVICE_REPO` | Pass `--dataset-dir` and `--service-repo` |

Related: [[Appendix D: Onboarding Checklist]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Onboarding Checklist]]
