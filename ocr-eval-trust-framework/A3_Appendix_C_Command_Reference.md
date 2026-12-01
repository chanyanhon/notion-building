# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Metric Dictionary]]

> AI reader note: this page lists the real production commands that govern ground truth, pin versions, run experiments and measure noise, and then the demo commands. Use only the commands and options listed here. If a developer asks for an option that is not listed, say it is not documented here and point to the tool's `--help` output. Commands marked "writes" change files, ledgers or case records; ask the user before running them (the rule is in the workspace instructions). Never put document values, job ids or ticket ids of real tickets into a command you paste elsewhere.

---

## Conventions

Run from the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. Set `OCR_EVAL_PROJECT_ID` before runs. `<datasets>/<family>/<country>/<dataset>` is the layout of `--dataset-dir`.

"Read-only" means the command does not change tracked or local data (it may print or write to a folder you name). "Writes" means it changes a ledger, a case record, a snapshot or a ground-truth file.

## Production: ground-truth versions (`dataset_version.py`)

Script: `ocr_eval_mlflow/scripts/datasets/dataset_version.py`. Every command takes `--dataset-dir`; the commands on one version also take `--version`; every command takes `--cases-root` (default: the project cases folder) to find the decisions.

| Command | Purpose | Key options | Effect |
|---|---|---|---|
| `list` | Versions, status, parent, tickets | `--dataset-dir` | Read-only |
| `log` | Changelog rendered from the ledgers | `--dataset-dir` | Read-only |
| `verify` | Rebuild and compare hashes, check the chain | `--dataset-dir`, `--version` or `--all` | Read-only; exit 1 when a version fails |
| `new` | Create a draft child version | `--from <parent>`, `--to <version>` (form `v4.1`) | Writes |
| `add-change` | Record one change (the decision is read from the ticket's case file) | `--ticket`, `--trigger {bu_rule,gt_error,schema_change,policy_change}`, `--decision-key`, `--field`, `--op`, `--expect-changed`, `--confirmation-kind {bu,owner_rule,pipeline_probe}`, `--confirmation-ref`, `--reason`; and `--value`, `--from-value`, `--to-value`, `--label`, `--source` as the operation needs | Writes (a source file is copied under the version's git-ignored `ground_truth/sources/`) |
| `apply` | Rebuild ground truth and manifest from parent plus changes | `--version` | Writes |
| `freeze` | Make a version final | `--version`, `--approved-by` | Writes; refuses a `pipeline_probe` confirmation |

Operations (`--op`): `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`. What each needs is in [[Appendix A: Templates]] (template 3).

Typical flow:

```
dataset_version.py list       --dataset-dir D
dataset_version.py new        --dataset-dir D --from <parent> --to <version>
dataset_version.py add-change --dataset-dir D --version <version> --ticket <ID> --trigger <t> --decision-key <k> --field <f> --op <op> --expect-changed <n> --confirmation-kind <kind> --confirmation-ref <ref> --reason <text>
dataset_version.py apply      --dataset-dir D --version <version>
dataset_version.py verify     --dataset-dir D --version <version>
dataset_version.py freeze     --dataset-dir D --version <version> --approved-by <name>
```

`new`, `add-change`, `apply` and `freeze` each need the user's approval. Never edit ground truth, `lineage.json` or manifests by hand. `verify` and `list` are safe to run at any time.

## Production: the pin tools (`case.py plan`, `case.py validate`)

The pin logic is in `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py` (a library, no command of its own). It is reached through `case.py`:

| Command | What it does with the pin | Effect |
|---|---|---|
| `case.py plan <ticket> --dataset-version <dataset>:<version>` | Stores the pin in the plan. Prints a warning when a newer frozen version of that dataset exists in the lineage chain | Writes the case |
| `case.py decide <ticket> dataset_version --question <text> --choice <text> --decided-by user` | Records the owner's choice of version. The key must be exactly `dataset_version` | Writes the case |
| `case.py validate` | Fails when a plan pins a version, a newer frozen descendant exists and no `dataset_version` decision is recorded; also fails a malformed pin | Read-only; exit 1 on a problem |

The rule in the library: a version is "newer" when it is a frozen descendant of the pinned one through parent links. Drafts and unrelated branches are ignored. The check proves a decision exists, not what it chose.

## Production: ticket cases and the BU pack (`case.py`)

Script: `ocr_eval_projects/scripts/bugfix/case.py [--project <id>] <command>`. The default project is the main one.

| Command | Purpose | Key options | Effect |
|---|---|---|---|
| `new <ticket>` | Create a case | `--environment`, `--job-uuid`, `--form`, `--field` | Writes |
| `update <ticket>` | Update a case (PRs, runs, notes are appended) | `--status`, `--root-cause`, `--expected-value-status`, `--run`, `--note`, `--regression-pack`, `--tuned-on`, `--track` and others | Writes |
| `show <ticket>`, `list` | Print one case, or the board | none | Read-only |
| `next <ticket>`, `checklist <ticket>` | Show the phase checklist and the next mandatory step | `checklist --init` adds a checklist to a legacy case | Read-only (except `--init`) |
| `step <ticket> <step> <status>` | Mark a checklist step | `--reason`, `--evidence` (a run id or file path, no document values) | Writes |
| `decide <ticket> <key>` | Record a decision | `--question`, `--choice`, `--decided-by {user,default,bu,owner}` | Writes |
| `plan <ticket>` | Record or approve the experiment plan | `--variants`, `--documents`, `--repeats`, `--gates`, `--approver`, `--approved-by`, `--dataset-version` | Writes |
| `promote <ticket>` | Add a BU case to the regression pack | `--input <document>`, `--ground-truth <csv>`, `--fields a,b`, `--tuned-on`, `--additional-document` | Writes |
| `snapshot <form>` | Freeze the current BU case list | none | Writes; nothing is written when the case set is unchanged |
| `materialize <snapshot>` | Build a runner input root from a snapshot, hashes verified | `--out <dir>`, `--exclude-tuned-on` | Writes to the folder you name |
| `gt-update <ticket>` | Link a ground-truth change to the ticket (checked against the ledger) | `--dataset`, `--version`, `--change-id` | Writes |
| `validate` | Validate every case and every ground-truth link | none | Read-only; exit 1 on a problem |

Notes:
- `promote` refuses duplicates by hash, unconfirmed cases, malformed ground truth, and, when `--fields` is given, a confirmed field that the form's evaluation policy skips.
- Without `--fields`, the whole row counts as confirmed. Use that only for a fully verified row.
- `snapshot` records a `set_hash`; the matrix freezes a new snapshot itself when newer promoted cases exist.
- `materialize` writes `ground_truth_scope.json` (schema `ocr-gt-scope/v1`) next to the merged ground truth when any case has a scope.
- Classification has its own commands (`cls-promote`, `cls-adopt`, `cls-verify`); they are outside this presentation.

## Production: running experiments and repeats

### The matrix (`ocr_eval_mlflow.experiments.matrix`)

Run from `ocr_eval_mlflow` with `PYTHONPATH=src`: `python -m ocr_eval_mlflow.experiments.matrix`. The wrapper `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` calls the same entry point.

| Option | Purpose |
|---|---|
| `--input-root` | The input root (required) |
| `--forms` | Forms to run |
| `--lane {all,ocr_eval_local,ocr_aws_local,ocr_aws_dev,ocr_aws_uat}` | Which lane; repeatable |
| `--environment {all,local,dev,uat}` | Filter lanes by environment |
| `--all-documents` / `--documents-per-form` | How many documents (default 5 per form) |
| `--document-concurrency` | Concurrent documents (default 1; above 1 is load evidence) |
| `--ground-truth-map` | JSON map of form to two-row ground-truth CSV |
| `--dataset-version` | The dataset version label for the run |
| `--bu-cases {auto,off}` | Rerun the newest BU snapshot after the frozen set (default `auto`); never with `--official-snapshot` |
| `--official-snapshot` | Write a governed weekly or monthly snapshot (also `--cadence`, `--snapshot-id`, `--snapshot-date`, `--snapshot-sequence`, `--official-root`) |
| `--dry-run` | Plan without running |
| `--out-dir` | Output folder |
| `--request-timeout-s`, `--max-retries`, `--parallel` / `--no-parallel` | Parts of the execution contract that the plan records |
| `--confirm-uat` | Required to run against UAT |

Tags before a ticket experiment: `OCR_EVAL_TICKET`, `OCR_EVAL_CASE_ROLE=baseline|candidate`, `OCR_EVAL_PROJECT_ID`. Never open the tracking database file directly; use the tracking client or the viewer.

### Repeats and variance

| Tool | Purpose | Key options | Effect |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/run/repeat_condition.py` | Plan or run repeats of one condition and aggregate them | `--input` (required), `--primary-config` or `--project-config`, `--repeat-count` (default 3), `--skip-repeats`, `--dry-run`, `--mlflow` (required unless `--dry-run`), `--dataset-name`, `--dataset-version`, `--gt-csv`, `--evaluate`, `--max-docs`, `--aggregate`, `--output-base-dir` | Runs the pipeline unless `--dry-run`; exit 1 on a failed repeat |
| `ocr_eval_mlflow/scripts/run/run_variance.py` | Cell consistency across repeats from run JSON files | `--run-json` (repeatable, required; each file has `run_id` and a `documents` object), `--field` (repeatable), `--output-dir`, `--project-config` | Writes `variance_report.json`, `variance_summary.json` and three CSVs to the output folder |
| `ocr_eval_mlflow/scripts/run/run_factor_matrix.py` | Controlled same-environment factor conditions (`old_old`, `new_primary`, `new_validator`, `new_pair`) | `--spec` (required), `--condition` (repeatable), `--out-dir`, exactly one of `--dry-run` or `--execute`, `--run-baseline` | Runs the matrix with `--execute` |
| `ocr_eval_workbench/scripts/compare_runs.py` | Compare downloaded run directories under one condition | `--run-dir` (repeatable, required), `--output` (required) | Writes the comparison file |
| `ocr_eval_projects/scripts/bugfix/ticket_runs_summary.py` | Aggregates of the runs tagged for one ticket, through the tracking client | `--ticket`, `--tracking-uri`, `--out` (required) | Writes the summary file; the first stop for reuse before rerun |
| `ocr_eval_workbench/scripts/run_manager_snapshot.py` | Manager snapshot over selected forms and lanes | `--forms`, `--lanes`, `--input-root`, `--ground-truth-map`, `--dataset-version`, `--document-concurrency`, `--documents-per-form`, `--confirm-uat`, `--dry-run`, `--redact-values`, `--accept-release-ground-truth` | Runs and writes a package; stops when a newer frozen dataset version exists unless `--accept-release-ground-truth` is passed and the reason is written in the review note |

The comparability verdict (`PASS`, `NOT_COMPARABLE`, `UNAVAILABLE`) is computed by the workbench module `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py`; it has no command of its own.

### Other tools

| Tool | Purpose | Effect |
|---|---|---|
| `ocr_eval_mlflow/scripts/datasets/validate_release.py` (`--manifest`) | Validate a release manifest (stops on missing, extra, changed or hash-mismatched evidence) | Read-only; exit 1 on failure |
| `ocr_eval_workbench/scripts/audit_gt.py` (`--gt-csv`, `--document-key`, `--expected-document`, `--required-field`) | Metadata-only audit of the two-row ground-truth contract (no values printed) | Read-only |
| `ocr_eval_projects/scripts/sync_project_config.py` (`--write`) | Check that configuration copies and release manifests agree; `--write` overwrites drifted copies from their owners | Read-only without `--write` |
| `ocr_eval_projects/scripts/check_docs.py`, `check_workspace_map.py` | Health checks of the documentation and the workspace map | Read-only |
| `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` | Diagnostic probe for one field on one document (see `ocr_eval_mlflow/docs/field-diagnostic-probe.md`) | Runs model calls |

Run identity tags on tracked runs: `ocr_eval.gt_sha256`, `ocr_eval.gt_scope_sha256`, `ocr_eval.dataset_kind`, `ocr_eval.bu_snapshot_id`, `ocr_eval.bu_snapshot_hash`, `ocr_eval.ticket`, `ocr_eval.role`.

## Demo commands

Folder: `notion/ocr-eval-trust-framework/eval_trust_demo/`. **SIMULATION: every value is invented; the demo is standard-library Python (3.12 or later), has no network access and writes only inside the folder you run it in.** Run from the demo folder, preferably a scratch copy (`W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W`), and use `python3 -B` so no bytecode folders appear. `D` below is `datasets/invoice_demo`. Every option below was read from the tools' `--help` output on 2026-11-27 and every example was run. The demo is not the production tool: where it differs, [[Appendix H: Demo Repo Location and Mapping to Production]] says how.

### Exit codes

| Tool | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| `ledger.py` | ok | a rule was violated (message on stderr) | bad usage | |
| `pin.py check` | pin accepted | a pin problem | bad usage | |
| `abgate.py score` | scored | | bad usage or missing file | |
| `abgate.py gate` | PASS | FAIL (a gate failed) | `NOT_COMPARABLE`, or bad usage | `UNAVAILABLE` |
| `variance.py` | ok | fewer than 2 repeats, or no common documents | bad usage | |
| `synth.py` | ok | | bad usage (missing data, unknown scenario) | |
| `check_parity.py` | all checks agree | a mismatch | | skipped (real code or `pydantic` missing) |
| `capture_expected.py --check` | current | out of date | bad usage | |

### Tests and capture

| Command | Purpose | Effect |
|---|---|---|
| `python3 -B -m unittest discover -s tests` | The 128 tests (about 9 seconds): ledger rules and operations, pin, comparability, variance, scoring, gate, hygiene, capture check and parity (the parity test is skipped when the real code is absent) | Read-only |
| `python3 -B tools/capture_expected.py --check` | PASS when `EXPECTED_OUTPUT.md` is current; exit 1 when out of date | Read-only |
| `python3 -B tools/capture_expected.py` | Regenerate `EXPECTED_OUTPUT.md` by running the demo commands in a temporary folder | Writes `EXPECTED_OUTPUT.md` |
| `python3 -B tools/check_parity.py [--real-root <folder that holds ocr_eval_mlflow>]` | Compare the demo with the real modules, read-only (187 checks at the time of writing) and print the known differences | Read-only |

### Synthetic data and runs (`tools/synth.py`)

| Command | Purpose | Options |
|---|---|---|
| `synth.py data --root .` | 60 documents, ground truth `v1.0` with a typo in `docTitle` on every row, 3 scoped BU cases | `--root` |
| `synth.py source --root .` | Two local source files for `fill_from_file` and `replace_from_file` (50 filled, 10 blank; 5 corrected) | `--root` |
| `synth.py runs --root . --scenario <name>` | Write `runs/<scenario>/{baseline,candidate}_rN/{run.json,predictions.csv}`, each run with an invented execution contract | `--scenario {aa_noise,bu_only_trap,contract_drift,good_fix,latency_regress}` (required), `--repeats` (default 3), `--seed` (default 1), `--concurrency` (workers; above 1 is load evidence), `--no-contract` (legacy runs without a contract) |
| `synth.py scenarios` | List the five scenarios | none |

`runs` does not delete older repeat folders: `rm -rf runs/<scenario>` before regenerating with fewer repeats or other settings.

### Ground-truth ledger (`tools/ledger.py`)

Global options before the command: `--cases-dir` (where `decide` stores decisions, default `./cases`) and `--gates` (policy file with `skip_columns`, default `gates.json`).

| Command | Purpose | Options | Effect |
|---|---|---|---|
| `decide` | Record a decision per ticket and key | `--ticket`, `--key`, `--choice` (required); `--decided-by` (only `user` counts) | Writes `cases/<ticket>.json` |
| `new` | Create a draft child version | `--dataset-dir`, `--from`, `--to` | Writes; refuses a second child of a parent and an existing version |
| `add-change` | Record one change | `--dataset-dir`, `--version`, `--ticket`, `--trigger {bu_rule,gt_error,policy_change,schema_change}`, `--decision-key`, `--field`, `--op`, `--expect-changed`, `--confirmation-kind {bu,owner_rule,pipeline_probe}`, `--confirmation-ref`, `--reason` (all required); `--value`, `--from-value`, `--to-value`, `--label`, `--source` as the operation needs | Writes; refuses a frozen version, a missing user decision and a value for a non-public field |
| `apply` | Rebuild ground truth and manifest from parent plus changes | `--dataset-dir`, `--version` | Writes; refuses when a count differs from `--expect-changed` |
| `verify` | Rebuild and compare hashes, check the chain | `--dataset-dir`; `--version` or `--all` | Read-only; exit 1 when a version fails |
| `freeze` | Make a version final | `--dataset-dir`, `--version`, `--approved-by` | Writes; refuses a change that rests on `pipeline_probe` only |
| `list`, `log` | Versions and status; changelog | `--dataset-dir` | Read-only |

Operations (`--op`): `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`. What the demo's example commands use: `replace_exact` with `--from-value INVOCE --to-value INVOICE` on `docTitle`; `add_column` with `--label` and `--field`; `fill_from_file` and `replace_from_file` with `--source local_sources/<file>.csv` (the file name and its SHA-256 are recorded, never the values); `drop_column` with `--field memo`; `keep_documents` with `--field FileName --value DOC_00` (keeps documents whose file name contains the pattern); `set_if_blank` with `--value`. In the demo only `currency` and `docTitle` may carry values.

### Pin check (`tools/pin.py`)

| Command | Purpose | Options |
|---|---|---|
| `pin.py check` | Find frozen versions that descend from the pinned one; an older pin needs a recorded decision with the key `dataset_version` | `--dataset-dir`, `--pin <dataset>:<version>` (required), `--ticket` (whose decisions are consulted), global `--cases-dir` |

### Scoring and gating (`tools/abgate.py`) and stability (`tools/variance.py`)

| Command | Purpose | Options | Effect |
|---|---|---|---|
| `abgate.py score` | Score runs against a ground-truth version; stores the metrics and the comparability context next to each run | `--runs`, `--gt` (required); `--bu-gt` (a BU snapshot with a scope file), `--run` (repeatable), `--target` (default `vendorName`), `--gates` | Writes the scores into the run folders |
| `abgate.py gate` | Check comparability of all runs first (`NOT_COMPARABLE` exit 2, `UNAVAILABLE` exit 3), then apply the gates: worst baseline repeat, the baseline spread as the noise allowance, named worse documents, the BU pack, p95 latency | `--runs`, `--target` (required); `--gates`, `--strict` (no allowance), `--json <file>` | Read-only except `--json` |
| `variance.py` | Share of repeats that agree with the most common value per field: HIGH when all agree, MEDIUM from 80 percent, LOW below; needs at least 2 repeats | `--runs` (required), `--arm {baseline,candidate}` | Read-only |

Settings in `gates.json` (a demo choice): `skip_columns`, `noise_tolerant`, `max_high_coverage_drop`, `min_overall_delta`, `max_p95_increase`. The gates are the eleven rows printed by `gate`, from `target_recall_not_lost` to `no_failed_documents`. Latency measured with more than one worker is shown as `LOAD (not applied)`. The comparability contract (six items: form, dataset release, evaluation hash, document set, field policy, execution contract) lives in `tools/comparability.py`, a module with no command of its own.

Typical flow of the demo, in order: `synth.py data`, `synth.py runs`, `ledger.py decide`, `new`, `add-change`, `apply`, `verify`, `freeze`, `abgate.py score`, `abgate.py gate`. The page with real output is [[9. Live Demo: The Eval Trust Demo Repo]]; the exercises are in [[Appendix F: Demo Repo Exercise]].

---

Related: [[4. Ground Truth Governance]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix A: Templates]] | [[Appendix F: Demo Repo Exercise]]

Back to [[Home]]
