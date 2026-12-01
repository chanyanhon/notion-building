# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Metric Dictionary]]

> AI reader note: this page lists the real production commands that touch confidence and the demo commands of this package. Use only the commands and options listed here. If a user asks for an option that is not listed, say it is not documented here and point to the `--help` output or the source of the tool. Every production entry was checked against the script's `argparse` definition, and the `--help` output of each script was read (on 2026-11-27); the entries that write or read AWS were not executed. The demo commands were all run, and every option was checked with `--help`. Never run a command that writes to MLflow, DynamoDB, a case folder or a shared location "to see what happens": read the "Changes anything?" row first. Never put document values, job ids, ticket ids, account ids, host names or bucket names into this page or into a command you share; placeholders are in angle brackets.

---

## Conventions

- Production paths are relative to the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. Scripts in `ocr_eval_mlflow` need its package on the path: run them from `ocr_eval_mlflow/` with `PYTHONPATH=src` (the experiments guide does the same). `capture_snapshot.py` printed `ModuleNotFoundError: No module named 'ocr_eval_mlflow'` when `--help` was run without it (see the gap listed at the end of "Production commands"). Scripts of `ocr_eval_projects` add their own `src` and were run with `PYTHONPATH=src:../ocr_eval_mlflow/src` from `ocr_eval_projects/`.
- Exit codes: `0` success. A script that ends with an exception or an uncaught assertion exits `1`. `argparse` and `parser.error` exit `2`. Where a tool uses another convention, the entry says so.
- "Changes anything?" answers one question: does the command write a file, an MLflow run or tag, or an AWS resource? "Read-only" means it only reads.
- Commands that read AWS need a valid SSO session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). Profile, region, table names and log groups come from the project's `bugfix_profile.json` or from options. Do not copy their values into notes.
- The word "snapshot" has two meanings here: a UAT confidence snapshot (counts of HIGH and LOW per form-field pair, section A) and a config snapshot (a backup of deployed configuration items, section D).

### Which command, when

| You want to know | Run | Changes anything? |
|---|---|---|
| How many LOW rows does UAT have per form-field pair, in a period? | `capture_snapshot.py`, then `validate_snapshot.py` | Writes a snapshot folder; reads DynamoDB |
| Which form-field pairs should reviewers look at first? | `build_review_queue.py` | Writes `review_queue.csv`; updates the snapshot manifest |
| Is a validator change real? Run the baseline and candidate three times each | `repeat_condition.py` (or `run_json_confidence.py` per repeat) | Writes run folders; writes MLflow runs |
| Does a finished condition pass the absolute gates? | `aggregate_condition.py` | Writes a summary file and an MLflow summary run; exit `1` unless eligible |
| How much did repeated runs disagree with each other? | `run_variance.py` | Writes five files |
| Which validator model will this bundle use? | `run_json_confidence.py --dry-run` (reads `dry_run.json`) | Writes `dry_run.json` only |
| Was the deployed configuration changed by a push? | `config_snapshot.py backup` before and after, then `diff` | Backup writes local files; reads DynamoDB |
| What did a deployed job log (HIGH and LOW counts)? | `trace_job.py` | Writes the raw log into the case evidence folder |
| Which model served PH eKYC calls in a window? | `ekyc_model_check.py` | Read-only; optional evidence file |
| Which of the seven demo scenarios changes what? | `run_demo.py scenarios` | Read-only |

---

## Production commands

### A. Capturing and triaging UAT confidence

The workflow is `docs/guide/uat-confidence.md`: capture, validate, triage, review queue, one controlled improvement. Captured data stays outside tracked source.

#### `capture_snapshot.py`

Script: `ocr_eval_mlflow/scripts/uat/capture_snapshot.py`.

| Item | Detail |
|---|---|
| Purpose | Capture a PII-safe snapshot of the confidence rows persisted in the UAT job table, by calling the trusted analyzer `analyze_uat_confidence.py`, then write a manifest with hashes |
| Command | `cd ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python scripts/uat/capture_snapshot.py --profile <sso-profile> --table-name <table> --start <YYYY-MM-DD> --end <YYYY-MM-DD> --label <label>` |
| Options | `--profile` (default: environment variable `AWS_PROFILE`); `--region`; `--table-name` (default: `OCR_DYNAMODB_TABLE`); `--start` (inclusive UTC date or timestamp with time zone); `--end` (inclusive UTC date, so the interval ends the next UTC day); `--end-exclusive` (explicit exclusive UTC timestamp, takes precedence over `--end`); `--label` (default: today's date); `--output-dir`; `--page-size` (0 = service default); `--expected-raw-rows` (fail if the raw row count differs) |
| Output | Under `~/ocr_runtime/<project>/cache/uat_snapshots/<label>/` unless `--output-dir`: `raw_field_confidence.csv`, `field_statistics.csv`, `form_statistics.csv`, `monthly_statistics.csv`, `data_quality.csv`, `analysis.json`, `manifest.json`. Prints a JSON of counts (raw field rows, form-field pairs, quality issues, matched jobs) |
| Exit codes | `0` success. A missing profile or table, an end not after the start, a negative option value, or a missing analyzer exit `1` with a message. A failing analyzer raises and exits `1` |
| Changes anything? | Reads DynamoDB (a scan; the analyzer is described as read-only). Writes the snapshot folder |
| Gotchas | The defaults of `--start` and `--end` are a fixed historical window written in the script: always pass both. Values of primary and validator readings are not included (`include_values` is false in the manifest) |

#### `analyze_uat_confidence.py`

Script: `ocr_eval_mlflow/scripts/uat/analyze_uat_confidence.py`. Called by `capture_snapshot.py`; you rarely run it alone.

| Item | Detail |
|---|---|
| Purpose | Read-only field-level confidence analysis for a UAT job table |
| Options | `--profile`, `--region`, `--table-name`, `--start` (inclusive ISO-8601 UTC timestamp), `--end` (exclusive ISO-8601 UTC timestamp), `--output-dir`, `--page-size`, `--include-values` |
| Warning | `--include-values` puts primary and validator values into the raw rows. The help text says they may contain personal data. Never use it for a normal snapshot; the capture script never passes it |
| Changes anything? | Reads DynamoDB; writes the output folder |

#### `validate_snapshot.py`

Script: `ocr_eval_mlflow/scripts/uat/validate_snapshot.py`.

| Item | Detail |
|---|---|
| Purpose | Check a snapshot: all files and the manifest exist, no value columns, rows inside the interval, no duplicate field rows, denominators reconcile (`evaluated = HIGH + LOW`), rates recomputed, totals agree across files, file hashes equal the manifest, and the review queue (if present) covers every form-field pair |
| Command | `PYTHONPATH=src .venv/bin/python scripts/uat/validate_snapshot.py <snapshot-dir> [--expected-raw-rows N]` |
| Output | A JSON with `status: valid` and the counts of rows, pairs, HIGH, LOW and quality issues |
| Exit codes | `0` valid. Any failed check raises an assertion error with the reason (a traceback, exit `1`) |
| Changes anything? | Read-only |

#### `build_review_queue.py`

Script: `ocr_eval_mlflow/scripts/uat/build_review_queue.py`.

| Item | Detail |
|---|---|
| Purpose | Rank every form-field pair (zero-LOW pairs included) for human or BU review, from `field_statistics.csv` |
| Command | `PYTHONPATH=src .venv/bin/python scripts/uat/build_review_queue.py <snapshot-dir> [--output <file>] [--field-catalog <csv>]` |
| Options | `--output` (default: `<snapshot-dir>/review_queue.csv`); `--field-catalog` (a CSV keyed by `doc_type` and `field_name` with `criticality`, `usefulness_category`, `candidate_reason`, `review_status`, `exclusion_decision`) |
| Ranking | Priority score = criticality weight (business critical 3; business useful and conditional 2; everything else 1) times one billion, plus LOW count times one million, plus LOW percentage times one thousand, plus evaluated count. Fields named like a title or document type are only "candidates" for the metadata class |
| Output | `review_queue.csv` with the added columns `provisional_category`, `candidate_reason`, `criticality`, `review_status`, `exclusion_decision`, `priority_score`, `recommended_next_step`. Prints a JSON with the output path and the number of pairs |
| Exit codes | `0` success |
| Changes anything? | Writes the queue; if `manifest.json` sits next to it, rewrites the manifest with the queue's hash and row count |
| Note | The queue only ranks. It does not say which LOW rows are errors: a reviewer classifies each LOW cluster (the classes are in `uat-confidence.md`) |

### B. Running confidence runs

Cheapest to most governed: one run, three repeats of a condition, the four-form matrix, a controlled factor matrix. Each run writes to the experiment tracker, so check for an existing run before you start another one.

#### `run_workflow.py confidence` (workbench entry point)

Script: `ocr_eval_workbench/scripts/run_workflow.py`. Sub-commands: `extraction-batch`, `confidence`, `smoke`, `extraction-and-confidence`.

| Item | Detail |
|---|---|
| Purpose | Run the canonical confidence workflow (primary plus validator) through the workbench runtime boundary; the MLflow runner executes |
| Command | `cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python scripts/run_workflow.py confidence --project-config <project.json> --primary-config <bundle> --input <inputs> [--evaluate --gt-csv <two-row-header GT>] [--max-docs N]` |
| Options | `--runtime-root`, `--python-executable`, `--project-config`, `--tracking-uri`, `--input` (required), `--out-dir`, `--gt-csv`, `--evaluate`, `--dataset-name`, `--dataset-version`, `--max-docs`, `--primary-config` or `--selection-artifact` (mutually exclusive), `--secondary-validator-config`, `--no-parallel`, `--repeat-index`, `--profile-registry` |
| Exit codes | `0` if the run succeeded, `1` otherwise; `--tracking-uri` or `--project-config` is required (`SystemExit`, exit `1`) |
| Changes anything? | Yes: calls the model provider, writes the run folder and MLflow runs |
| Note | Add `--evaluate --gt-csv` only with official ground truth. Set `OCR_EVAL_TICKET`, `OCR_EVAL_CASE_ROLE` and `OCR_EVAL_PROJECT_ID` before a ticket experiment (experiments guide) |

#### `run_json_confidence.py`

Script: `ocr_eval_mlflow/scripts/run/run_json_confidence.py`.

| Item | Detail |
|---|---|
| Purpose | Run primary and validator canonical bundles over documents and write confidence results (labels, match types) with optional ground-truth evaluation |
| Options | `--primary-config`, `--project-config`, `--secondary-validator-config`, `--input` (required), `--max-docs`, `--out-dir`, `--dataset-name`, `--dataset-version`, `--evaluate`, `--gt-csv`, `--repeat-index` (default 1), `--parent-run-id`, `--parallel`, `--request-timeout-s` (default 120), `--max-retries` (default 3), `--dry-run`, `--mlflow`, `--mlflow-tracking-uri` |
| Rules | A real run requires `--mlflow` (`parser.error`, exit `2`: "required for systematic execution"). `--evaluate` requires `--gt-csv` |
| Dry run | `--dry-run` writes `dry_run.json` in the output folder and exits `0`. It lists the primary config, form name, profile id, **the validator model**, the lane B profile, the document names, the evaluate flag and the tracking URI. It calls no model. Use it to check which validator model a candidate bundle will use, before you pay for a run |
| Exit codes | `0` success; an exception ends the run with a failed tracked run and exit `1` |
| Changes anything? | Dry run: writes one file. Real run: calls the model provider; writes the output folder and MLflow artifacts |

#### `repeat_condition.py`

Script: `ocr_eval_mlflow/scripts/run/repeat_condition.py`.

| Item | Detail |
|---|---|
| Purpose | Run the same condition several times (repeat 1, 2, 3 ...) with one `run_key`, write a repeat manifest, and optionally aggregate into a condition summary |
| Options | `--project-config`, `--primary-config` (one of the two is required), `--input` (required), `--output-base-dir`, `--dataset-name`, `--dataset-version`, `--gt-csv`, `--evaluate`, `--repeat-count` (default 3), `--skip-repeats` (comma-separated indexes of repeats that already exist and are reused), `--max-docs`, `--parallel`, `--dry-run`, `--mlflow`, `--mlflow-tracking-uri`, `--aggregate` |
| Rules | A real run requires `--mlflow`. `--aggregate` requires `--mlflow` (and is ignored with `--dry-run`). `--dry-run` plans the repeats (status `planned`) and writes the manifest only |
| Output | Prints the repeat manifest as JSON; each repeat has a status (`finished`, `skipped_existing`, `failed`, `planned`). Writes `repeat_manifest.json` (and `condition_summary.json` with `--aggregate`) |
| Exit codes | `0` when no repeat failed and, with `--aggregate`, the summary is `eligible`. `1` when a repeat failed or the aggregate status is not `eligible` (this includes `provisional`). A usage error is `2` |
| Changes anything? | Dry run: writes the manifest. Otherwise provider calls, run folders, MLflow runs, and with `--aggregate` the summary run of section C |

#### `run_smoke_matrix.py` (options relevant to confidence)

Script: `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py`, a wrapper of `ocr_eval_mlflow.experiments.matrix`. It is the four-form, multi-lane smoke matrix (the experiments guide documents five documents per form; the default of `--documents-per-form` was not checked), not only a confidence tool, but its lanes produce confidence rows.

| Option | Meaning |
|---|---|
| `--lane {all,ocr_eval_local,ocr_aws_local,ocr_aws_dev,ocr_aws_uat}` | Which lanes run; `all` cannot be combined with another lane |
| `--environment {all,local,dev,uat}` | Keep only the lanes of an environment |
| `--forms`, `--documents-per-form`, `--all-documents`, `--input-root` (required) | Which forms and documents |
| `--document-concurrency` (default 1) | Concurrency above one is load evidence, not a baseline (experiments guide) |
| `--parallel` or `--no-parallel`, `--request-timeout-s`, `--max-retries` | The execution contract; it is stored in the plan metadata, so latency stays comparable only with an identical contract |
| `--confirm-uat` | Required to execute the `ocr_aws_uat` lane. Without it (and without `--dry-run`) the command stops with "UAT execution requires --confirm-uat" |
| `--dry-run` | Writes `matrix_plan.json` and exits `0` |
| `--official-snapshot`, `--cadence`, `--snapshot-id`, `--snapshot-date`, `--snapshot-sequence`, `--official-root` | Write a governed weekly or monthly snapshot |
| `--bu-cases {auto,off}` | `auto`: after the run, also run the newest snapshot of the BU-reported cases of each form and score only the fields BU confirmed (never with `--official-snapshot`) |
| `--ground-truth-map`, `--dataset-version`, `--mlflow-tracking-uri`, `--project-config` | Ground truth, dataset and tracking |

Exit codes: `0` when no lane outcome failed; `1` when at least one outcome is `FAILED`, or when a plan is invalid (message from `SystemExit`). Changes anything: a dry run writes the plan; a real run calls the endpoints and writes the output folder and MLflow runs. UAT is only ever run after explicit confirmation.

#### `run_factor_matrix.py`

Script: `ocr_eval_mlflow/scripts/run/run_factor_matrix.py`.

| Item | Detail |
|---|---|
| Purpose | Run controlled same-environment factor conditions, for example a changed primary, a changed validator, or both |
| Options | `--spec <spec.json>` (required); `--condition {old_old,new_primary,new_validator,new_pair}`; `--out-dir`; `--dry-run`; `--execute`; `--run-baseline` (execute the `old_old` baseline instead of reusing a published snapshot) |
| Rules | Choose exactly one of `--dry-run` and `--execute`, otherwise the command stops with "choose exactly one of --dry-run or --execute" |
| Changes anything? | Dry run: plans only. Execute: provider calls, run folders, MLflow runs. Run conditions sequentially, with the execution mode of the baseline (experiments guide) |

### C. Metrics and aggregation

#### `aggregate_condition.py`

Script: `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`. Implements the condition-summary gates of [[Appendix E: Threshold and Gate Rules]].

| Item | Detail |
|---|---|
| Purpose | Collect the active confidence runs of one `run_key` (one per repeat index), pool the counts, evaluate the absolute gates, and write one condition summary |
| Command | `PYTHONPATH=src .venv/bin/python scripts/mlflow/aggregate_condition.py --experiment-name <experiment> --run-key <run_key> [--output <file>]` |
| Options | `--tracking-uri`; `--experiment-name` (required); `--run-key` (required); `--output` (default: `condition_summary.json` under the cache folder `conditions/`); `--required-repeats` 3; `--min-mean-canonical-accuracy` 0.90; `--min-canonical-accuracy` 0.87; `--max-canonical-range` 0.03; `--min-high-precision` 0.96; `--max-escaped-high-wrong` 0.04; `--min-low-error-recall` 0.20; `--max-latency-mean-s` 8.68; `--max-retry-total-mean` 0.0; `--max-missing-validator-output` 0; `--min-confidence-coverage` 1.0 (every default is overridable) |
| Output | A JSON with the summary run id, the summary path, the run key, `promotion_status` and every gate with its value and limit. The summary lists `block_reasons` |
| Status | `blocked` if any repeat failed or a gate failed; `provisional` if fewer repeats than required finished and nothing failed; `eligible` if every gate passed |
| Exit codes | `0` only for `eligible`. `1` for `blocked` and for `provisional`. An unknown experiment or no matching runs raises (exit `1`). The demo uses `3` for provisional; production does not |
| Changes anything? | Yes. It writes the summary file and creates (or reuses, by summary fingerprint) an MLflow run of type `condition_summary`, sets its tags and logs the summary as an artifact. It never changes the repeat runs |
| Gotcha | Counts are pooled across repeats, then divided; the mean of three rates is not what the gate uses. The defaults are tool defaults: the repository does not record why those numbers were chosen |

#### `summarize_current_confidence.py`

Script: `ocr_eval_mlflow/scripts/report/summarize_current_confidence.py`.

| Item | Detail |
|---|---|
| Purpose | Summarize confidence runs (one per supported form) from MLflow artifacts, without raw values |
| Options | `--run-id FORM=RUN_ID` (repeat once per form, at least one, unique forms); `--tracking-uri`; `--output-json` (required); `--output-csv` (required) |
| Output | A JSON and a CSV with totals and one record per condition (rows, coverage, validator measured and missing, document errors, queued BU rows, canonical accuracy). A stated limitation: one repeat per condition, so variance and the three-repeat gates do not apply |
| Exit codes | `0`; a bad `--run-id` raises (exit `1`) |
| Changes anything? | Reads MLflow; writes the two output files |

#### `run_variance.py`

Script: `ocr_eval_mlflow/scripts/run/run_variance.py`.

| Item | Detail |
|---|---|
| Purpose | Compare repeated run outputs cell by cell: which fields and documents change between repeats |
| Options | `--run-json <file>` (repeat, required); `--field <name>` (repeat, optional filter); `--output-dir`; `--project-config` |
| Output | `variance_report.json`, `variance_summary.json`, `variance_detail.csv`, `variance_field_summary.csv`, `variance_document_summary.csv` |
| Exit codes | `0` |
| Changes anything? | Writes the five files |

#### `generate_bu_review_csv.py`

Script: `ocr_eval_mlflow/scripts/report/generate_bu_review_csv.py`.

| Item | Detail |
|---|---|
| Purpose | Generate a privacy-preserving BU confidence review queue from a confidence run's results |
| Options | `--confidence-results <file>` (required); `--gt-csv`; `--evaluation-manifest`; `--evaluation-policy`; `--exclude-field <name>` (repeat); `--out-dir` (required) |
| Output | `review_queue.csv` and `review_manifest.json` in `--out-dir` |
| Exit codes | `0` |
| Changes anything? | Writes the two files |

### D. Configuration and validator model checks

A validator is configuration, not code (page 3). Three questions need three tools: which model will the bundle use, which configuration is deployed, and what did a real job do.

#### `config_snapshot.py`

Script: `ocr_eval_projects/scripts/bugfix/config_snapshot.py`.

| Item | Detail |
|---|---|
| Purpose | Back up the deployed pipeline configuration (the profile table and the feature-configuration table of an environment) and compare two backups by item key |
| Commands | `config_snapshot.py [--project <id>] backup --env {dev,uat,prod} --ticket <TICKET> --filter <substring> [--label before]` and `config_snapshot.py diff <left-dir> <right-dir>` |
| `backup` | Scans both tables with the SSO profile of the project's `bugfix_profile.json`, keeps the items whose JSON contains `--filter` (for example a profile id), and writes one JSON file per table into the case evidence folder `config_<label>_<env>_<timestamp>`. Prints the number of matching items per table |
| `diff` | Compares two backup folders by item key and prints the added, removed and changed keys as JSON, never the values |
| Exit codes | `backup`: `0`. `diff`: `0` if nothing differs, `1` if anything differs |
| Changes anything? | Read-only on AWS (scan). Writes local evidence files in the case folder (git-ignored). Use it for before and after a push: backup, push, backup again, diff |
| Use for validators | The confidence feature configuration holds the validator model and its reasoning effort. A backup filtered on the profile id shows what is deployed. A deployed item overrides the bundled profile (page 7, rule 6) |

#### `trace_job.py`

Script: `ocr_eval_projects/scripts/bugfix/trace_job.py`.

| Item | Detail |
|---|---|
| Purpose | Read the log trace of one job and summarise the key markers, among them the validation-complete line with the HIGH, LOW and total counts of the job |
| Command | `trace_job.py [--project <id>] --env {dev,uat,prod} --job <job-id> --ticket <TICKET> [--days 30] [--label <name>] [--result]` |
| Output | A JSON with the number of events, the time of the first event and, per marker, a count and the first match. The raw events are written into the case evidence folder (git-ignored); only marker counts are printed |
| `--result` | Also saves the full stored result of the job (fields and confidence results) into `/tmp/<TICKET>_scratch/`, outside git. This file holds document values: delete it when done |
| Exit codes | `0` events found; `2` no events found (the message suggests another environment; DEV logs expire) |
| Changes anything? | Read-only on AWS; writes evidence files locally |

#### `ekyc_model_check.py`

Script: `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`.

| Item | Detail |
|---|---|
| Purpose | Find out which model the PH eKYC service really used in a time window, from `primary_model` log events and configuration loads. A deployed configuration version proves nothing, because the service caches the configuration per warm container |
| Options | `--env {dev,uat}`; `--expected-model <name>` (required); `--since-minutes N` or `--start-ms` and `--end-ms` (one of the two forms is required); `--ticket <TICKET>` and `--label` (write an evidence JSON into the case folder) |
| Verdicts | `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL`, `NO_EVENTS` |
| Exit codes | `0` only for `MODEL_CONFIRMED`, otherwise `2`; an unreadable log (for example an expired SSO session) stops with `[BLOCKED]` |
| Changes anything? | Read-only; with `--ticket` it writes an evidence file |
| Scope | It reads the **primary** model events of one project. No equivalent check for the validator model was found in the workspace scripts (unverified beyond a search of `ocr_eval_projects`); for the validator use the dry-run file, the config snapshot and the real job's log |

#### `appconfig_snapshot.py` and `materialize_current_confidence.py`

| Script | Detail |
|---|---|
| `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | Read-only for DEV: backs up the hosted configuration version the PH eKYC service reads, with its sha256 and the model and reasoning-effort fields, into the case folder. Options: `--env {dev}`, `--ticket`, `--label` (both required), `--version` (default: the deployed one) |
| `ocr_eval_mlflow/scripts/util/materialize_current_confidence.py` | Turns one current service confidence setup into complete v2 bundles. Options (all paths): `--aws-profile <service profile JSON>` (this is a file, not an SSO profile), `--extraction-feature`, `--confidence-feature`, `--evaluation-template` (all required), `--output-dir`, `--secondary-profile`. Prints a JSON; exit `0`; writes the bundles |

### What this page could not verify

- No production command that writes or reads AWS was executed. Their flows were read in the source and their `--help` output was read; the outputs described are what the code writes.
- `docs/guide/uat-confidence.md` shows `capture_snapshot.py` without the `PYTHONPATH` setting; running its `--help` without it failed on the import of `ocr_eval_mlflow`. Whether a shell setting hides this in daily use was not checked.
- The default gate values of `aggregate_condition.py` are verified as defaults. Their rationale is not recorded in the repository.

---

## Demo commands

Run from the `confidence_economics_demo/` folder, with `python3` (tested on 3.12). The demo is synthetic and deterministic: fixed seeds, no dates, no network, nothing written except by `generate_data.py` and `capture_expected.py` (below). Every command and option listed here was run, and the `--help` output was read.

**Exit codes of the demo.**

| Code | Meaning | Printed by |
|---|---|---|
| `0` | OK, PASS, eligible | all subcommands; `ab` PASS; `gate` eligible |
| `1` | FAIL or blocked | `ab` FAIL; `gate` blocked |
| `2` | Bad usage: an unknown scenario or choice (argparse usage message), a missing file (`error: [Errno 2] ...`), `--repeats` below 1 (`error: --repeats must be at least 1`), or a missing subcommand | all |
| `3` | INCONCLUSIVE or provisional | `ab` INCONCLUSIVE; `gate` with fewer than 3 repeats |

Production differs for `provisional`: `aggregate_condition.py` exits `1` (section C). Common options (not on every subcommand): `--scenario <name>` (default `baseline`), `--comparator {service,experiment}` (override the scenario's default), `--docs N` (documents per repeat, default 60), `--csv` (print CSV instead of tables). Scenario names: `baseline`, `stronger_validator`, `stricter_comparator`, `normalisation_fix`, `shared_bias`, `truncated_validator`, `region_miss`.

### `tools/run_demo.py scenarios`

Lists the seven scenarios with their default comparator and a one-line description. No options. Exit `0`.

### `tools/run_demo.py compare`

| Item | Detail |
|---|---|
| Purpose | Show how the comparator tiers decide on 15 synthetic reading pairs, in both modes |
| Options | `--pairs <csv>` (default `data/compare_pairs.csv`; columns `label`, `field`, `primary`, `validator`); `--csv` |
| Output | A table with the service label and match type, the fuzzy score, and the experiment label; then the count of fuzzy rows and a rule line (the rule lines are omitted with `--csv`) |
| Exit codes | `0`; `2` for a missing pairs file |

### `tools/run_demo.py metrics`

| Item | Detail |
|---|---|
| Purpose | The confidence metrics of one scenario and seed, overall and per field, with every numerator and denominator |
| Options | `--scenario`; `--comparator`; `--docs`; `--csv`; `--seed N` (noise seed of the repeat, default 1); `--cells-csv <file>` (score a cells CSV instead of generating cells; the comparator defaults to `service`, `--scenario` is ignored); `--counts HIGH_OK HIGH_WRONG LOW_OK LOW_WRONG` (compute the metrics from four outcome counts); `--worked-example` (the same as `--counts 82 3 10 5`) |
| Output | Overall table (HIGH coverage, LOW rate, HIGH precision, escaped HIGH-wrong over all rows and over HIGH rows, LOW error recall, LOW false positive rate, review rows per caught error); the four outcomes; accuracy; match types; blank-cell coverage; data quality (documents with no validator output); a per-field table with a star on denominators below 30. Undefined rates print `n/a` |
| Exit codes | `0`; `2` for a missing cells file or a bad option |
| Note | `--counts` prints the header "Worked example from the counts" for any counts. The demo rejects negative counts, all-zero counts and `--docs` below 1 with exit code 2 |

### `tools/run_demo.py economics`

| Item | Detail |
|---|---|
| Purpose | Review workload and risk with ILLUSTRATIVE parameters from `economics_params.json`; break-even cost of a wrong value (`c*`) and break-even minutes per cell (`m*`); sensitivity tables |
| Options | `--source {scenario,worked-example}` (default `scenario`: rates measured on synthetic data, A = service comparator, B = experiment comparator, on the same cells; `worked-example`: the invented rates of page 5, with options A, B and C); `--scenario`; `--repeats N` (default 3, counts pooled); `--docs`; `--csv`. `--comparator` is accepted but not used here: both comparators always run |
| Output | The notice and the parameter table; the rates; the quantity table with feasibility against the reviewers available; `c*` and `m*`; a note on capacity; two sensitivity tables |
| Exit codes | `0`; `2` for `--repeats` below 1 |
| Change the parameters | Copy the demo folder and edit `economics_params.json` in the copy (Exercise 2 in [[Appendix F: Demo Repo Exercise]]); the command has no option for the parameters |

### `tools/run_demo.py gate`

| Item | Detail |
|---|---|
| Purpose | Apply `gates.json` to a scenario: the condition gates (verified defaults of the condition-summary tool) and the ILLUSTRATIVE business thresholds |
| Options | `--scenario`; `--comparator`; `--docs`; `--csv`; `--repeats N` (default 3; fewer is provisional) |
| Output | The condition gate table (value, limit, status `PASS`, `FAIL` or `SKIP`, rule) and the condition status (`eligible`, `provisional`, `blocked`); the business thresholds table (form-wide LOW rate, form-wide escaped HIGH-wrong, worst field LOW rate) and the business view |
| Exit codes | `0` eligible; `1` blocked; `3` provisional. The business view does not change the exit code |

### `tools/run_demo.py ab`

| Item | Detail |
|---|---|
| Purpose | Seeded repeats of a baseline and a candidate scenario on the same documents; noise band; candidate gates; verdict |
| Options | `--candidate <scenario>` (required; use `baseline` for an A/A check); `--baseline <scenario>` (default `baseline`); `--target {low_rate,escaped_high_wrong,high_precision,low_false_positive_rate,accuracy}` (the metric the change should improve, default `low_rate`); `--repeats N` (default 3; 1 is a first pass); `--comparator` (forces one comparator on both sides); `--docs`; `--csv` |
| Seeds | Baseline repeats use seeds 101, 102, ...; candidate repeats use 201, 202, ... |
| Rules | The noise band is the minimum to maximum over baseline repeats. The target is `improved` only if the whole candidate band lies beyond the whole baseline band. Gates compare the pooled candidate with the worst baseline run; a violation within the baseline spread is `WITHIN_NOISE`. Fewer than 3 repeats can never be PASS or FAIL |
| Verdicts and exit codes | `PASS` `0`; `FAIL` `1`; `INCONCLUSIVE` `3` |
| Warning line | A different comparator on the two sides (for example `stricter_comparator`) prints a warning that it is a trade-off experiment, not a like-for-like run |
| Note | More repeats widen the min-to-max band: `ab --candidate normalisation_fix --repeats 6` stays INCONCLUSIVE (see Exercise 5) |

### `tools/run_demo.py traps`

| Item | Detail |
|---|---|
| Purpose | The two denominator traps: form-wide dilution (arithmetic plus the `region_miss` scenario) and tiny n (per-layout counts with a Wilson interval) |
| Options | `--seed N` (default 1); `--docs N` (default 60). No `--scenario` and no `--csv` |
| Exit codes | `0` |

### Helpers

| Command | Purpose | Options | Exit codes | Changes anything? |
|---|---|---|---|---|
| `python3 tools/generate_data.py` | Write `data/baseline_cells.csv` (480 rows: `doc`, `layout`, `field`, `primary`, `validator`, `truth`) and `data/compare_pairs.csv` | `--check` (write nothing; exit `1` if a file differs; prints `PASS: data/ is up to date`) | `0` ok; `1` out of date | Without `--check` it rewrites the two files in `data/`. Run it only after an intentional change of the generator |
| `python3 tools/capture_expected.py` | Run the 24 documented commands and rewrite `EXPECTED_OUTPUT.md` | `--check` (prints `PASS` or `FAIL: EXPECTED_OUTPUT.md is out of date; run capture_expected.py`) | `0` current or written; `1` out of date | Without `--check` it rewrites `EXPECTED_OUTPUT.md`. This is the only tool that writes the expected output |

### The tests

```
python3 -m unittest discover -s tests -v
```

112 tests, about 6 seconds, exit `0` when all pass (run on Python 3.12.4). The tests include a check that `EXPECTED_OUTPUT.md` and `data/` are current, so the output shown in [[9. Live Demo: The Confidence Economics Demo Repo]] is checked mechanically. Set `PYTHONDONTWRITEBYTECODE=1` to avoid leaving `__pycache__` folders in the demo.

---

Related: [[7. Changing Confidence Safely]] | [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Appendix E: Threshold and Gate Rules]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
