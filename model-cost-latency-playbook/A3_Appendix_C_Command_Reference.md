# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Model Role and Setting Catalogue]]

> AI reader note: this page lists the real commands that matter for running, checking and comparing a model change (the controlled model-arm runner, the matrix runner options that define an arm, the canonical confidence workflow, the PH model-arm runner, the config snapshot, the PH model check and AppConfig snapshot, the 2x2 pairing catalogue and the comparability check) and every command of the model selection demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers, docstrings and entry functions; none was run for this page, because they call models, need cloud credentials or write local evidence. Demo commands were all run on Python 3.12.4. Placeholders such as `<spec.json>`, `<ticket>` and `<model-name>` are deliberate: real values live in the project files and are not repeated in this series. Never paste document values, job ids, bucket, table or log-group names, host names or model names from a command's output into chat, tickets or documents. Real model names appear only in Appendix D.

---

## Conventions

- Paths are relative to the workspace root. `PY` means the project Python of the evaluation repository (`ocr_eval_mlflow/.venv/bin/python`); scripts of `ocr_eval_mlflow` run from that folder with `PYTHONPATH=src`, as the experiments guide shows.
- Exit codes: `0` success. `argparse` errors exit `2`. `SystemExit("text")` exits `1`. An uncaught exception (an expired sign-on session, a missing file) exits `1` with a traceback. Where a script uses another convention, the entry says so.
- Three marks decide whether to run a command:
  - **Read-only**: reads files or the cloud and prints.
  - **Writes local files**: writes a run folder, an evidence folder (git-ignored) or MLflow tracking data under the runtime folder.
  - **Calls models or the service**: sends requests that cost money and time. Not on any list of forbidden actions, but series guidance is to ask the user first, and to run `--dry-run` where the script offers one.
- No command on this page writes to the cloud configuration. Config pushes, restores and the production steps belong to the release procedure of the config series, not to this appendix. Commands that read AWS need a valid single sign-on session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). If it has expired, ask the user to log in and wait; never skip the step silently and never disable certificate verification.
- Where a gate or limit is mentioned, the source is `docs/guide/experiments.md` or `docs/guide/metrics-and-privacy.md`; see [[Appendix E: Model Decision and Gate Rules]].

### Which command, when

| You want to | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Plan the four 2x2 conditions (old/new primary and validator) without running them | `run_factor_matrix.py --spec <spec.json> --dry-run` | Writes local files (condition configs and manifests) | Assistant |
| Run the four conditions on the local lane | `run_factor_matrix.py --spec <spec.json> --execute` | Calls models; writes local files and MLflow data | User approves, assistant runs |
| Run one arm through the matrix runner with an explicit contract | `run_smoke_matrix.py ... --config-root <bundles>` | Calls models (local or DEV lanes); writes local files and MLflow data | User approves |
| Run primary plus validator bundles over a folder | `run_json_confidence.py` or `run_workflow.py confidence` | Calls models; writes local files and MLflow data | User approves |
| Plan or run a PH model arm | `python -m ocr_eval_mlflow.experiments.ekyc_matrix ... --dry-run` | `--dry-run`: prints the plan, nothing is sent | Assistant (dry run); user approves a real run |
| Keep a dated copy of the deployed config | `config_snapshot.py backup --env E --ticket T --filter F` | Writes local files; scans the config tables (read) | Assistant after login |
| Compare two config copies | `config_snapshot.py diff LEFT RIGHT` | Reads local files only | Assistant |
| Prove which model served a PH window | `ekyc_model_check.py --expected-model M --since-minutes N` | Read-only (writes evidence only with `--ticket`) | Assistant after login |
| Save the PH app config as deployed | `appconfig_snapshot.py --ticket T --label L` | Writes local files; reads AppConfig | Assistant after login |
| Rebuild the pair-complementarity catalogue | `build_pair_complementarity.py` | Writes one local JSON file | Assistant |
| Practise all of it on invented models | `run_demo.py ...` (demo) | Nothing outside the demo folder | Anyone |

## Production commands

### A. `ocr_eval_mlflow/scripts/run/run_factor_matrix.py`: the 2x2 model arms

Purpose: run a controlled same-environment experiment of four conditions (`old_old`, `new_primary`, `new_validator`, `new_pair`) through the matrix runner, so that the primary model and the validator model can be changed one at a time and together. Method: [[5. Evaluating a Model Change]].

```
PY scripts/run/run_factor_matrix.py --spec <spec.json> (--dry-run | --execute) [--condition <id> ...] [--out-dir <folder>] [--run-baseline]
```

| Option | Meaning | Default |
|---|---|---|
| `--spec` | The experiment spec (required). It must carry the schema `ocr-eval-workbench-controlled-experiment/v1`, `forms` (from the four supported JP forms), `lane` equal to `ocr_eval_local`, a release manifest, an input root, a ground-truth map, a runtime root, an LLM env file, `documents_per_form` (a positive integer or `all`), `document_concurrency` equal to 1, `fixed_parameters.parallel` equal to true, exactly the four conditions each with a `primary_model` and a `validator_model`, and a baseline snapshot reference | none |
| `--dry-run` / `--execute` | Exactly one is required; otherwise the script stops with "choose exactly one of --dry-run or --execute" | none |
| `--condition` | Repeatable; one of `old_old`, `new_primary`, `new_validator`, `new_pair` | all four |
| `--out-dir` | Output root | `output_root` of the spec |
| `--run-baseline` | Run the `old_old` condition instead of reusing a published baseline snapshot | off |

What it does: validates the spec (any violation is a `SystemExit` with a message), writes one folder per condition under the output root with a mutated copy of each form's bundle and policy, and writes a manifest per condition. In each copy it sets the primary model in the runtime block and in the extraction feature, sets the validator model in the confidence feature, **and fixes the validator effort to `low`**: this tool cannot test another validator effort. It updates the policy sidecar's bundle hash. `--dry-run` stops there and prints the planned manifests as JSON. `--execute` then runs the matrix runner (section B) for each condition in turn, with the request timeout and retries of the spec's `fixed_parameters` (defaults 120.0 and 3), and stops at the first condition that fails. A condition whose process returns non-zero or writes no matrix summary is marked `BLOCKED`; the experiment ends `PASS` or `BLOCKED`.

Changes anything? Both modes write local files (even `--dry-run` creates the condition folders). `--execute` calls models. Exit codes: `0` all run conditions finished; `1` a condition failed, or a spec or flag error; `2` an option error. The tool has no cost estimate and no comparability check: run the checks of this page after it.

### B. `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py`: the matrix runner (options that define a model arm)

Purpose: run the four-form, multi-lane matrix. The script only calls `main` of `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py`. A model arm is the same command run against a **config root** whose bundles name the arm's models (section A builds such roots).

```
PY scripts/run/run_smoke_matrix.py --input-root <inputs> --config-root <bundles> --out-dir <folder> --forms <form> ... --lane ocr_eval_local [contract options] [--dry-run]
```

| Option | Meaning | Default |
|---|---|---|
| `--input-root` | Folder with one subfolder per form (required) | none |
| `--config-root` | Folder with the canonical bundles; this is where the arm's model lives | project or repository `config/bundles` |
| `--forms`, `--lane`, `--environment` | Forms; lanes (repeatable; `all` or named lanes); `all`, `local`, `dev` or `uat` | project forms, all lanes, `all` |
| `--confirm-uat` | Required to execute a UAT lane (not needed with `--dry-run`) | off |
| `--documents-per-form`, `--all-documents` | Exactly N supported documents per form, or every document | 5 |
| `--ground-truth-map`, `--dataset-version` | Two-row GT CSV per form; the dataset version tag | none, `smoke-v1` |
| `--out-dir`, `--project-config`, `--mlflow-tracking-uri` | Output folder, project manifest, tracking store | project cache |
| `--bu-cases` | `auto` also runs the newest snapshot of the BU-reported cases and scores only confirmed fields; `off` skips; never with `--official-snapshot` | `auto` |
| `--llm-env-file` | Ignored env file with provider settings | none |
| `--dry-run` | Validate everything and write the plan; run nothing | off |

The **execution contract** the runner records has exactly four keys: `--parallel` / `--no-parallel` (default on), `--document-concurrency` (default 1), `--request-timeout-s` (default 120.0) and `--max-retries` (default 3, meaning attempts per request). The documented wider contract (provider route, image detail, temperature, reasoning effort) is not recorded. Other options (`--timeout-s`, `--poll-interval-s`, `--max-poll-attempts`, `--ocr-aws-root`, `--ocr-aws-config-root`, `--ocr-aws-config-backend`, `--ocr-aws-config-bootstrap`, `--official-snapshot` and its cadence and snapshot options, `--country`, `--channel`, `--store-result-artifacts`, `--form-registry`) belong to the service lanes and to governed snapshots; see the script's `--help`.

Changes anything? Writes local files and MLflow data (the plan file even with `--dry-run`; with `--bu-cases auto` a dry run may also materialise BU-case inputs). A real run calls models or the deployed service. Exit codes: `0`; `1` when any lane outcome is `FAILED`, or a validation error (`SystemExit` with a message); `2` option errors.

### C. Canonical confidence workflows: `run_workflow.py` and `run_json_confidence.py`

Purpose: run a primary bundle and its validator (and optional secondary validator) over a folder of documents and track the run. Two entry points exist.

```
cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python scripts/run_workflow.py <smoke|confidence|extraction-batch|extraction-and-confidence> --input <folder> [options]
PY scripts/run/run_json_confidence.py --input <folder> --primary-config <bundle> [--secondary-validator-config <bundle>] (--mlflow | --dry-run) [options]
```

| Option (both) | Meaning |
|---|---|
| `--input` | Folder of documents (required) |
| `--primary-config`, `--project-config` | The primary bundle; the project manifest (the workbench workflow needs a tracking store from `--tracking-uri` or the project manifest) |
| `--secondary-validator-config` | Bundle of the second lane's validator |
| `--max-docs`, `--out-dir`, `--dataset-name`, `--dataset-version` | Limits and tagging |
| `--evaluate`, `--gt-csv` | Score against a two-row ground-truth CSV; use only official ground truth |
| `--repeat-index` | Repeat number (`run_json_confidence.py` default 1) |

`run_workflow.py` options: `--runtime-root`, `--python-executable`, `--tracking-uri`, `--no-parallel`, `--selection-artifact` (confidence), `--profile` or `--profile-id` with `--profile-registry`, `--select`, `--min-canonical-accuracy`, `--max-failed-documents`, `--max-retry-total` (batch); `smoke` defaults `--max-docs` to 1. `run_json_confidence.py` options: `--parent-run-id`, `--parallel` (off unless given), `--request-timeout-s` (default 120.0), `--max-retries` (default 3 attempts per request), `--mlflow`, `--mlflow-tracking-uri`, `--dry-run`. Without `--dry-run` the script refuses to run unless `--mlflow` is given ("--mlflow is required for systematic execution"). `--dry-run` writes a `dry_run.json` into the output folder.

Changes anything? Writes local files and MLflow data; calls models unless `--dry-run`. Exit codes: `run_workflow.py` returns `0` when the executed workflow was successful and `1` otherwise (a missing tracking store or output folder is a `SystemExit`); `run_json_confidence.py` returns the result of its run function (`0` after "[OK] Output") and `2` for option errors. I did not trace every failure path of the run function.

### D. `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py`: PH model arms

Purpose: run one arm of the PH eKYC service on a frozen release, one MLflow parent run per arm and one child per repeat. It never decides which model served; you state it and prove it. Method: case Q on [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]].

```
OCR_EVAL_PROJECT_ID=<ph-project-id> PYTHONPATH=src PY -m ocr_eval_mlflow.experiments.ekyc_matrix --dataset-version <folder> --arm <label> --appconfig-evidence <file> --appconfig-version <N> --expected-model <model-name> --model-verification <cloudwatch|asserted> --env-file <file> [--dry-run]
```

| Option | Meaning | Default |
|---|---|---|
| `--dataset-version` | Folder name of the frozen release; never `latest` (required) | none |
| `--arm` | Arm label (required) | none |
| `--repeats`, `--repeat-start` | Number of repeats; first repeat number | 3, 1 |
| `--complete-from` | Earlier repeat folder: reuse its successful documents and re-run only the failed ones (needs `--repeats 1` and the same `--repeat-start`) | none |
| `--max-attempts` | Attempts per document for transient failures | 3 |
| `--appconfig-evidence`, `--appconfig-version` | The saved hosted config and its version (required) | none |
| `--expected-model`, `--expected-effort` | Must equal the evidence, or the arm is refused; empty effort means unset | none, empty |
| `--model-verification`, `--model-verification-ref` | `cloudwatch` or `asserted` (required); the evidence reference | none |
| `--prompt-revision`, `--prompt-sha256`, `--ocr-aws-commit`, `--code-sha256` | Identity tags | empty |
| `--env-file` | Env file with the service access (required) | none |
| `--poll-interval-s`, `--poll-timeout-s`, `--category`, `--policy`, `--out-dir`, `--project-config`, `--releases-root` | Polling, category filter (repeatable), policy file, folders | see `--help` |
| `--allow-older-version REASON` | Run on an older frozen version although a newer one exists; the reason is tagged | none |
| `--dry-run` | Verify everything locally; no network and no MLflow run | off |

The environment variable `OCR_EVAL_PROJECT_ID` must equal the PH project id or the script stops. `asserted` verification prints a warning and tags the run. Changes anything? `--dry-run` prints the plan JSON and sends nothing. A real run sends requests to the DEV service and writes MLflow data and local run folders. Exit codes: `0`; `1` when any repeat failed, or `[BLOCKED] <reason>` (identity mismatch, missing evidence, older version without a reason); `2` option errors.

### E. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff of the deployed config

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py [--project <project>] backup --env <dev|uat|prod> --ticket <TICKET> --filter <substring> [--label before]
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left-folder> <right-folder>
```

`backup` scans the config tables named in the project profile (a read), keeps the items whose JSON contains the filter and writes them to the case evidence folder; `diff` prints three key lists (`only_left`, `only_right`, `changed`): key names only, never values. For a model change, back up before the change and after it, and diff the two. Changes anything? `backup` writes local files and reads the cloud; `diff` reads local files. Exit codes: `backup` `0`; `diff` `0` when nothing differs, `1` when any list is non-empty. A scan can take a while; its length was not measured. The restore side of a rollback belongs to the release procedure and is not described here.

### F. `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`: which model served the PH service

```
PY ocr_eval_projects/scripts/bugfix/ekyc_model_check.py --expected-model <model-name> (--since-minutes N | --start-ms MS [--end-ms MS]) [--env dev|uat] [--ticket <TICKET> --label <name>]
```

| Option | Meaning | Default |
|---|---|---|
| `--expected-model` | The model the arm should have used (required) | none |
| `--since-minutes` | Window ending now | 0 |
| `--start-ms`, `--end-ms` | Epoch milliseconds; one of `--since-minutes` or `--start-ms` is required | 0, 0 |
| `--env` | `dev` or `uat` | `dev` |
| `--ticket`, `--label` | With a ticket, also write `evidence/model_check_<label>.json` | none, `check` |

It calls the AWS command line for the PH log group with the filters `primary_model` and `"getAppConfig resp content"` (paged, up to 200 pages) and prints a JSON summary with `verdict`, `expected_model`, per-model event counts, config loads, per-container counts and the window. Verdicts: `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL`, `NO_EVENTS`. Run it before trusting an arm and again after. Changes anything? Read-only; with `--ticket` it writes one local file. Exit codes: `0` only for `MODEL_CONFIRMED`; `2` for every other verdict (note: the demo's `failures stale_cache` shows the verdicts, not this exit code); `1` for "[BLOCKED] CloudWatch read failed" or missing window options.

### G. `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py`: the PH app config as deployed

```
PY ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py --ticket <TICKET> --label <name> [--version N] [--env dev]
```

Downloads the hosted config version the DEV PH service reads (default: the newest deployment) and writes the hosted JSON plus a small record (version, hash, the configured model and effort, the recent deployments) to the case evidence folder. Only `dev` is accepted. It never writes to AWS. A deployed version proves nothing about the model that served: use script F. Changes anything? Writes local files; reads AppConfig. Exit `0`; `1` after "[BLOCKED] AWS read failed".

### H. The 2x2 pairing analysis and the comparability check (workbench)

```
cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python scripts/build_pair_complementarity.py [--official-root <folder>] [--output <file>] [--snapshot-root <folder>]
```

The committed pairing analysis is the module `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` (four cells: both correct, primary only, validator only, both wrong, with rescue rates, shared-error Jaccard and phi). The script above builds a catalogue of it from approved confidence publications: for each condition and form it records the model pair, the pipeline identity, six comparability items and the analysis, and writes `pair_complementarity.json` under the runtime catalog folder (or `--output`). `--snapshot-root` uses repaired snapshot folders instead of the official packages. It prints `status`, `output` and `analyses` and returns `0`.

The comparability check is a library, not a command: `compare_pair_context` (two runs) and `compare_single_pair_context` (one run, all six items present) in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py`. The six items are form, dataset release, evaluation hash, document-set hash, field-policy hash and execution-contract hash; a missing item gives `UNAVAILABLE`, a differing item `NOT_COMPARABLE`, all equal `PASS`. In the workbench sources searched, `compare_pair_context` has no caller outside tests, and the catalogue script uses the single-run form. The demo command `contract` shows the semantics. Changes anything? The script writes one local JSON file; the library nothing.

### I. Never run (series rules)

- Any command in this appendix with `--env prod` or a UAT lane without the user's explicit approval; UAT execution of the matrix also needs `--confirm-uat`.
- Config pushes, restores and DynamoDB writes: they belong to the release procedure and need the user's confirmation and a dry run.
- A real `ekyc_matrix` arm without a model check before and after.
- Any command that prints document values into a chat, ticket or this series.

## Demo commands

All demo commands run from the `model_selection_demo/` folder with the standard library only and change nothing outside it. Use `python3 -B` so that no `__pycache__` folders are written. The entry point is `python3 -B tools/run_demo.py <subcommand>`. Output is deterministic. **SIMULATION: every model, number and price is invented; prices and costs are ILLUSTRATIVE.**

Exit codes of the demo: `0` ok, PASS or comparable; `1` FAIL, NOT_COMPARABLE, BLOCKED, routing audit failed, no candidate passes (or `check_parity.py` found a difference or `capture_expected.py --check` found the file out of date); `2` bad usage (unknown model, effort, form or scenario, no subcommand, no checkout for the parity check); `3` INCONCLUSIVE or UNAVAILABLE.

A model spec is `M1` to `M6`, optionally with an effort, for example `M3:low`; `M1` and `M6` have no effort (they take none). Forms: `form_w`, `form_x`, `form_y`, `form_z`, `form_s`.

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The invented models and field classes | `run_demo.py catalogue` | 0 |
| What one model name sends | `run_demo.py route --model ID [--effort E] [--temperature T] [--stale]` | 0, 2 |
| The routing config test | `run_demo.py audit [--stale]` | 0, 1 |
| Calls, cost and latency of a profile | `run_demo.py calc --form F --primary S --validator S --bbox S [options]` | 0, 2 |
| Validator-only screening, effort screening | `run_demo.py screen [--specs ...] [--effort M] [options]` | 0, 2 |
| Offline pairing against full arms | `run_demo.py pair [--primary S] [--validators ...] [--check]` | 0 |
| Gates, four axes and Pareto | `run_demo.py select [options]` | 0, 1, 2 |
| A decision record | `run_demo.py decision [options]` | 0, 1 |
| A/B verdict, A/A noise | `run_demo.py ab [--candidate S] [--noise] [options]` | 0, 1, 2, 3 |
| Contract tagging and comparability | `run_demo.py contract [--scenario NAME]` | 0, 1, 2, 3 |
| p95, concurrency and limits | `run_demo.py p95 [--ranks] [--sweep] [--limits] [options]` | 0 |
| A silent failure and its check | `run_demo.py failures SCENARIO [options]` | 0, 1, 2 |
| Parity with the checkout | `check_parity.py [--workspace ROOT]` | 0, 1, 2 |
| The expected output is current | `capture_expected.py [--check]` | 0, 1 |
| The tests | `python3 -B -m unittest discover -s tests` | 0 |

### Options of `run_demo.py`

| Subcommand | Options (default) | Notes |
|---|---|---|
| `catalogue` | none | Prints the models, the per-class accuracy and the token counts |
| `route` | `--model ID` (required), `--effort` (none, effective `low`), `--temperature` (0.0), `--stale` | Exit 2 for an effort other than `low`, `medium`, `high` ("reasoning_effort must be one of ..."). The id is lower-cased and the part after the last `/` is used |
| `audit` | `--stale` | Exit 1 when a reasoning-capable model routes to the wrong family |
| `calc` | `--form` (`form_x`), `--primary` (`M3:low`), `--validator` (`M1`), `--secondary`, `--secondary-validator`, `--bbox`, `--rpm` (60), `--docs` (600 Monte-Carlo documents), `--stale` | Exit 2 for an unknown model or form. Prints the calls formula, cost (ILLUSTRATIVE), overlapped and serial latency and the one-process limiter ceiling |
| `screen` | `--specs ...` (six defaults), `--effort M` (screen one model at low, medium, high and none), `--repeats-for M4=2 ...`, `--docs` (40), `--repeats` (3), `--stale` | Exit 2 for an unknown spec |
| `pair` | `--primary` (`M3:low`), `--validators ...` (five defaults), `--docs` (40), `--check` | `--check` adds the comparison with full arms (tolerance: the band widened by 0.5 point) |
| `select` | `--form` (`form_w`), `--primary` (`M3:low`), `--baseline` (`M6`, a validator spec), `--candidates ...` (five defaults), `--docs` (40), `--repeats` (3) | Exit 0 when at least one candidate passes all gates, 1 otherwise, 2 for bad specs |
| `decision` | same as `select` | Exit 0 with a chosen candidate (lowest LOW rate on the Pareto front among those passing), 1 when none passes |
| `ab` | `--form`, `--primary`, `--baseline` as `select`, `--candidate` (default: the baseline, an A/A check), `--target` (`low_rate`; `latency_p95` is also used), `--noise`, `--docs`, `--repeats` (3) | Exit 0 PASS, 1 FAIL, 3 INCONCLUSIVE, 2 bad spec. `--noise` repeats the baseline arm and exits 0. Fewer than 3 repeats never gives PASS or FAIL |
| `contract` | `--scenario NAME` | Names: `identical`, `concurrency`, `timeout`, `missing_baseline_contract`, `dataset_release`, `missing_and_mismatch`, `blind_spot`. Without a scenario all seven print and the exit is 0; with one, the exit code follows the verdict (0 PASS, 1 NOT_COMPARABLE, 3 UNAVAILABLE); 2 for an unknown name |
| `p95` | `--ranks`, `--sweep`, `--limits` (none given: all three), `--calls` (13), `--call-mean` (6.0), `--call-sd` (2.0), `--rpm` (60), `--slots` (5) | Always exit 0 |
| `failures` | `SCENARIO` (required): `unknown_family`, `primary_outage`, `truncation`, `retry`, `stale_cache`, `bbox_skip`; `--docs` (40), `--repeats` (3) | `primary_outage` exits 1 (BLOCKED by the field-count check); the others exit 0. An unknown scenario exits 2 |

`--stale` is available on `route`, `audit`, `calc` and `screen`; `--docs` and `--repeats` exist where the table lists them. Other tools: `check_parity.py` reads the real service and evaluation code read-only (`--workspace` defaults to the workspace root three levels above the demo; exit 2 when no checkout is found); `capture_expected.py` regenerates `EXPECTED_OUTPUT.md` by running the 29 commands, and with `--check` writes nothing and exits 1 when the file is out of date.

### What this page could not verify

- None of the production commands was run: they call models or need credentials, and some write local evidence. Their behaviour comes from reading the code and the guides.
- What `run_json_confidence.py` does on each failure path, and what the matrix runner writes on a failed lane beyond the summary, were not traced.
- Whether the scripts work against the production environment was not tested: `config_snapshot.py` accepts `--env prod`; the model-arm runners are for local and DEV lanes.
- How long a table scan, a log search or a full arm takes was not measured.
- The exact `aws` options inside scripts F and G are those of the scripts; the sign-on command is the standard AWS command line, not a repository fact.

---

Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[9. Live Demo: The Model Selection Demo Repo]] | [[Appendix E: Model Decision and Gate Rules]] | [[Appendix F: Demo Repo Exercise]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Model Role and Setting Catalogue]]
