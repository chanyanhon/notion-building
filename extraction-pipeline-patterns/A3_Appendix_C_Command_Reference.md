# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Post-Processing Rule Catalogue]]

> AI reader note: this page lists the real production commands that matter for lever experiments (the field diagnostic probe, the smoke matrix, configuration comparison and profile checks) and every command of the lever simulator demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified by reading their argument parsers and docstrings on 2026-11-27; none was run against a cloud service for this page. Demo commands were all run. Several production commands call a model provider or read cloud resources: read the "Changes anything?" column before you run one, and ask the user before any command that writes to a cloud resource.

---

## Conventions

- Production paths are relative to the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. Scripts in the service repository (`OCR_AWS/vision-document-ocr-service`) are run with that repository's own virtual environment.
- Exit codes: `0` success. A script that ends with an exception or `SystemExit("message")` exits `1`. `argparse` errors exit `2`. Where a tool uses another convention, the entry says so.
- "Changes anything?" answers one question: does the command write a file, a run record or a cloud resource? "Read-only" means it only reads.
- Commands that read AWS need a valid SSO session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). Profile names, regions and table names come from the project profile or the script's defaults; they are not repeated here.
- Never paste raw probe output (`raw.txt`) or document values into chat, tickets or documents.
- Do not confuse two meanings of "lane". In the service, Lane A and Lane B are the two extraction passes (whole page and crops, see [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]]). In the smoke matrix, "lane" is an execution target: `ocr_eval_local`, `ocr_aws_local`, `ocr_aws_dev` or `ocr_aws_uat`.

### Which command, when

| You want to know | Run | Changes anything? |
|---|---|---|
| How a handwritten field is misread (dropped character, joined groups) without trusting one run | `field_diagnostic_probe.py` | Writes a local folder; calls the model provider |
| Whether a hint or profile change helps on the frozen set | the smoke matrix (`run_smoke_matrix.py`), dry run first | Dry run writes a plan file; a real run calls the endpoint or model |
| Whether the configuration an experiment uses is the deployed one | `compare_deployed_config.py` | Read-only (reads the deployed tables) |
| What a config push changed | `config_snapshot.py backup` before and after, then `diff` | Writes local backup folders; reads the deployed tables |
| Whether the deployed profile payload equals the repository file | `check_dynamodb.py --compare-local` | Read-only (reads one table) |
| Whether every bundled profile is structurally valid | `validate_all_profiles.py` | Read-only |
| Whether the evaluation mirror equals the service config | `sync_ocr_aws_config_mirror.py --check` | Read-only without `--manifest` |
| Whether a rule or merge change behaves as the demo says | `check_parity.py` (demo) | Read-only |
| What a lever does to every document, with no cloud and no cost | `run_demo.py ab ...` (demo) | Read-only |

## Production commands

### A. The field diagnostic probe

#### `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`

Purpose: find out how a field is read wrongly, with an in-memory copy of a bundled profile that has one extra "diagnostic" text field placed before the target. Two arms run interleaved: `control` (profile as is) and `diagnostic` (with the field). The arms are compared with Fisher's exact test. The profile files are never edited. Method and limits: [[7. The Escalation Loop: Seeing What the Model Sees]].

Run it from the service checkout under test, with that checkout's Python (the script imports the service code). Method text in the repository's probe document:

```
cd OCR_AWS/_worktrees/<ticket>
env -u AWS_PROFILE ./.venv/bin/python ../../../ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py \
  --tag <tag> --profile-id <profile_id> --target <fieldName> \
  --image <doc> --gt-csv <two-header-row ground truth csv> [--repeats 8] [--hint-file hint.txt]
```

| Option | Meaning | Default |
|---|---|---|
| `--tag` | Label of the run; names the output folder (required) | none |
| `--profile-id` | Bundled profile to load (required) | none |
| `--target` | Field whose reading is diagnosed (required) | none |
| `--image` | Image to read; repeatable (required) | none |
| `--gt-csv` | Two-header-row ground truth CSV (row 0 labels, row 1 keys); repeatable. Needs a column keyed with the target name | none |
| `--repeats` | Runs per image per arm; fewer than 8 is refused unless `--allow-small-n` | 8 |
| `--allow-small-n` | Wiring check only; the result must not be quoted | off |
| `--arms` | `both`, `control` or `diagnostic` (use `control` for a single-arm "predict without the field" pass) | `both` |
| `--hint-file` | Text file replacing the default diagnostic hint; report its hash and never edit it between arms | built-in text |
| `--segment-id` | Limit injection to these segments; repeatable | all segments with a hint for the target |
| `--out-dir` | Output folder; must be under `/tmp` or `~/ocr_runtime` and outside the workspace git repository (the tool refuses anything else) | `~/ocr_runtime/diagnostic_probe/<tag>` |
| `--country`, `--channel` | Used to resolve the model provider key | `jp`, `batch` |

Changes anything? Writes `summary.json` (masked: lengths, difference classes, short fingerprints, image hash prefix, checkout head and dirty flag, model, hint hash, observer-effect result) and `raw.txt` (mode 0600; contains expected values, read values and the model's text) to the output folder. Calls the model provider once per run: sequential, no concurrency, so latency is not comparable with matrix runs. Exit: `0` when done; a missing ground-truth column or too few repeats stops with a message (exit `1`); argument errors exit `2`.

A probe finds candidates. It never replaces the A/B on the frozen set ([[Appendix E: Lever Decision Rules]]).

### B. The smoke matrix

#### `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py`

A thin entry point to `ocr_eval_mlflow.experiments.matrix.main`: it plans and runs a matrix of forms by execution lane. Use it for profile or hint experiments on the frozen set and for comparing the local evaluation lane with a deployed one. The options below are the ones relevant to lever experiments; the parser has more (timeouts, polling, retries), see `--help`.

| Option | Meaning | Default |
|---|---|---|
| `--input-root` | Folder holding the input documents per form (required) | none |
| `--project-config` | Project configuration file | none |
| `--config-root` | Local configuration root (forms, policies, bundles) | none |
| `--ocr-aws-config-root` | Mirrored service config containing `feature_configs/` and `bundled_profiles/` | none |
| `--ocr-aws-config-backend` | `file` or `dynamodb` | `file` |
| `--ocr-aws-config-bootstrap` | `none` or `appconfig` | `appconfig` |
| `--ocr-aws-root` | Path of the service checkout | none |
| `--forms` | One or more forms | all registered forms |
| `--lane` | Execution lane, repeatable: `all`, `ocr_eval_local`, `ocr_aws_local`, `ocr_aws_dev`, `ocr_aws_uat` (`all` cannot be combined with another) | all |
| `--environment` | `all`, `local`, `dev` or `uat`; keeps only lanes of that environment | `all` |
| `--documents-per-form` | Documents per form | 5 |
| `--all-documents` | Use every document | off |
| `--document-concurrency` | Documents in flight | 1 |
| `--ground-truth-map` | JSON mapping form names to two-row ground truth CSVs | none |
| `--dataset-version` | Dataset version label | `smoke-v1` |
| `--bu-cases` | `auto` runs the newest BU-reported cases after the run and scores only confirmed fields; `off` skips; never with `--official-snapshot` | `auto` |
| `--dry-run` | Write the plan and stop | off |
| `--confirm-uat` | Required to run the `ocr_aws_uat` lane for real | off |
| `--out-dir` | Output folder | derived |

Changes anything? `--dry-run` writes only `matrix_plan.json` and prints its path. A real run calls the model or the selected endpoint, writes `matrix_summary.json` and per-run artefacts, and accepts a tracking URI (`--mlflow-tracking-uri`). The UAT lane needs `--confirm-uat`; ask the user first. Exit: `0` when no outcome failed, `1` when at least one outcome is `FAILED` or a validation error stops the run (the message is printed); `2` for argument errors. Always dry-run first and read the plan.

### C. Configuration comparison and snapshots

#### `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py`

Purpose: read-only check that the configs an experiment will use are the deployed ones. Compares the feature configs of one `country#doc_type` and every bundled profile they reference (`profile_id`, `secondary_profile_id`) between the local repository and the deployed tables. Run it before trusting any metric as "production behaviour".

```
python scripts/compare_deployed_config.py --profile <sso-profile> --country <cc> --doc-type <doc_type> [--git-ref HEAD]
```

| Option | Meaning |
|---|---|
| `--profile` | AWS SSO profile (required) |
| `--country`, `--doc-type` | The feature config to compare (required) |
| `--git-ref` | Read the local side from this git ref instead of the working tree (`HEAD` ignores uncommitted edits) |
| `--region`, `--feature-table`, `--profile-table` | Overrides of the defaults |

Changes anything? Read-only; nothing is written to the deployed tables. Long text is shown as length and hash. Exit: `0` identical, `1` differences, `2` cannot read.

#### `ocr_eval_projects/scripts/bugfix/config_snapshot.py`

Purpose: back up and compare deployed pipeline config (the profile and feature-config tables). Use it for before and after of a push: `backup`, push, `backup` again, `diff`.

```
python ocr_eval_projects/scripts/bugfix/config_snapshot.py [--project <project>] backup --env {dev,uat,prod} --ticket <ticket> --filter <substring> [--label before]
python ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left folder> <right folder>
```

| Option | Meaning |
|---|---|
| `--project` (before the subcommand) | Project to read the environment profile from |
| `backup --env` | `dev`, `uat` or `prod` (required) |
| `backup --ticket` | Case that receives the evidence folder (required) |
| `backup --filter` | Substring that must appear in the item JSON, for example a profile id (required) |
| `backup --label` | Folder label (default `before`) |
| `diff left right` | Two backup folders |

Changes anything? `backup` reads DynamoDB and writes JSON files to the case's evidence folder (local, git-ignored). `diff` is read-only: it reports added, removed and changed keys, never values. Exit: `diff` returns `0` when nothing differs and `1` when something does.

#### `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py`

Purpose: validate that the bundled profile item in DynamoDB exists, is valid JSON and, with `--compare-local`, matches the local files. Options: `--table-name`, `--region`, `--profile-id`, `--config-root` (default `app/pipeline/resources`), `--compare-local`. Read-only. Exit: `1` with the list of errors when a check fails; otherwise it prints PASSED.

### D. Rule and profile checks

| Command | What it checks | Changes anything? | Exit |
|---|---|---|---|
| `OCR_AWS/vision-document-ocr-service/scripts/validate_all_profiles.py` (no options) | Every bundled profile: JSON structure, schema presence and completeness, postprocess rules presence, extraction-mode compatibility, completeness score | Read-only | `0` ok, `1` when a profile needs action |
| `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --source-root <service resources> --mirror-root <mirror> --check` | The evaluation mirror equals the service's `bundled_profiles` and `feature_configs` byte for byte | Read-only; `--manifest <file>` writes a report. `--write` (instead of `--check`) copies files into the mirror | `0` PASS, `1` differences |
| `ocr_eval_mlflow/scripts/audit/validate_bundles.py [--root config/bundles]` | Inventories and validates the unified JSON bundles | Read-only (prints JSON) | `0` |
| `ocr_eval_mlflow/scripts/audit/validate_feature_config_profiles.py --matrix-root <dir> --form <f> --lane <l> --output <file>` | Profile identity configured for each selected form and lane (`--form` and `--lane` repeatable; `--config-root`, `--country` optional) | Writes the output file | `0` PASS, `1` otherwise |
| Service tests `tests/test_postprocess_engine.py`, `tests/test_service_merge_strategy.py`, `tests/test_validator_postprocess_parity.py` | The rule engine, the lane merge and the validator-runs-rules behaviour | Run with the service's own Python and pytest | pytest codes |

The three service test files are where the behaviour described on pages 3 and 6 is pinned. Run them, with the service's Python, after any change to the rule engine or the merge.

### What this page could not verify

- The probe and the matrix were not run for this page (they call a model or endpoint). Their options come from the argument parsers and the repository's probe document.
- Whether the matrix's real run records MLflow runs in every mode was not traced end to end; it has a tracking-URI option.
- Default table names, region and profile ids are intentionally not listed; read them from `--help` or the project profile.

## Demo commands

All demo commands run from the `lever_simulator_demo/` folder with the standard library only. Use `python3 -B` so that no `__pycache__` folders are written. Every output block prints the sentence "SIMULATION: effect sizes are invented" where it shows an effect size. Seeds are fixed; nothing depends on the date.

Exit codes of `run_demo.py`: `0` ok or PASS, `1` FAIL, `2` bad usage (unknown scenario, symptom, document or target; `--repeats` below 1), `3` INCONCLUSIVE. Only `ab` returns `1` or `3`.

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The documents, layouts and error profiles | `run_demo.py world` | 0 |
| The six levers and the 16 scenarios | `run_demo.py levers` | 0 |
| The rule engine, order and traps | `run_demo.py rules` | 0 |
| The two merges, or one document through both lanes | `run_demo.py merge [--doc D004 --scenario second_lane_failures]` | 0, 2 |
| One scenario measured | `run_demo.py evaluate --scenario <name>` | 0, 2 |
| A candidate against a baseline with a verdict | `run_demo.py ab --candidate <name> [--baseline <name>] [--target <field>]` | 0, 1, 2, 3 |
| The lever order for a symptom, or the escalation loop | `run_demo.py ladder --symptom <key>` or `--field <name>` or `--escalate` | 0, 2 |
| The four traps | `run_demo.py traps` | 0 |

### `tools/run_demo.py world`

`--show N`: how many documents to list (default 6). Prints the 40 documents (data seed 7: layout A 22, B 12, C 6), the 8 scored fields with their invented reader profiles (`fmt`, `wrong`, `empty` rates for Lane A and Lane B), the row position of each crop-able field per layout, the default Lane B crops and the reported document. Read-only. Exit `0`.

### `tools/run_demo.py levers`

`--scenario <name>`: describe one scenario in detail. Without it: the six levers (hint, rule, crop or margin or DPI, second lane, model, code), their blast radius, undo and cost, then the 16 scenario names: `baseline`, `shipping_rules`, `hint_shared_a`, `hint_shared_b`, `hint_overfit`, `rules_wrong_order`, `rules_default_remarks`, `dpi_lane_a`, `second_lane`, `second_lane_rules`, `second_lane_failures`, `second_lane_legacy`, `crop_margin`, `crop_edge`, `strong_model`, `pin_gt_typo`. Exit `0`, or `2` for an unknown scenario.

### `tools/run_demo.py rules`

No options. Prints the 17 implemented rule types with parameters, worked examples on invented data, the order-is-semantics example, the "a rule sees the current value of another field" example, the loud failure on an unknown type, and the two rule sets of the demo. Exit `0`. See [[Appendix D: Post-Processing Rule Catalogue]].

### `tools/run_demo.py merge`

| Option | Meaning | Default |
|---|---|---|
| `--doc` | Trace one document through both lanes (for example `D004`) | none (print the merge semantics) |
| `--scenario` | Scenario for the trace | `second_lane_rules` |
| `--seed` | Noise seed for the trace | 101 |

Exit `0`; `2` for an unknown document or scenario.

### `tools/run_demo.py evaluate`

| Option | Meaning | Default |
|---|---|---|
| `--scenario` | Scenario to measure | `baseline` |
| `--repeats` | Repeats with seeds 101 and up | 3 |
| `--seed` | One single run with this seed | none |
| `--against` | List per-document regressions and improvements against this scenario | none |

Prints exact rate per field, per layout, blank false positives, confidence counts, cell classes, the five lowest documents and the simulated wall time. Exit `0`; `2` for an unknown scenario.

### `tools/run_demo.py ab`

| Option | Meaning | Default |
|---|---|---|
| `--candidate` | Candidate scenario (required) | none |
| `--baseline` | Baseline scenario | `shipping_rules` |
| `--target` | `form` or a field name | `form` |
| `--repeats` | 1 = first-pass screen; 3 = full run; below 1 is a usage error | 3 |
| `--accept DOC:FIELD` | A regression the owner accepted in writing; repeatable | none |

Baseline repeats use seeds 101, 102, 103; candidate repeats use 201, 202, 203. Verdict rules (the docstring of `tools/ab.py` has the full list): the noise band is the minimum to the maximum over baseline repeats; the target is "improved" only if the whole candidate band lies above the whole baseline band; gates compare the pooled candidate with the worst baseline run; a cell that was right in every baseline repeat and wrong in every candidate repeat is a regression (none = PASS, one = WITHIN_NOISE, two or more = FAIL); fewer than 3 repeats can never be PASS or FAIL. Exit: `0` PASS, `1` FAIL, `2` bad usage, `3` INCONCLUSIVE.

### `tools/run_demo.py ladder`

At most one of `--symptom <key>`, `--field <name>` or `--escalate` (mutually exclusive); with none of them it prints the table of symptoms with their owning layer and first lever. `--scenario` (default `baseline`) is the scenario measured with `--field`. Symptom keys: `contract_shape`, `empty_one_layout`, `era`, `format`, `handwriting_limit`, `layout_contradiction`, `mark_empty`, `report_mismatch`, `wrong_after_lane`, `wrong_place`. Exit `0`; `2` for an unknown symptom. An unknown `--field` name does not fail: it prints "Nothing to pull." and exits `0`.

### `tools/run_demo.py traps`

No options. Prints the four traps with the verdict and the rule each one teaches. Exit `0`.

### Helpers

| Command | What it does | Exit |
|---|---|---|
| `python3 -B tools/capture_expected.py` | Re-runs every command in `EXPECTED_OUTPUT.md` and rewrites the file (this is the only demo command that writes a file) | 0 |
| `python3 -B tools/capture_expected.py --check` | Prints PASS or FAIL without writing | 0 PASS, 1 out of date |
| `python3 -B tools/check_parity.py --service-root <checkout>` | Compares the demo's rule engine and merges with the real service code; needs the service's own Python | 0 identical, 1 differences, 2 usage or import error |

The parity check, run for this page with the service's own Python, compared 185 rule cases and 374 merge cases and printed "0 difference(s)" (exit `0`). The same command with a Python that lacked the service's dependencies stopped with an import error and exit `2`.

### The tests

```
python3 -B -m unittest discover -s tests
```

98 tests, about 7 seconds, exit `0` when all pass.

### Small oddities of the demo

- `ab --accept` ignores an entry that is not in the form `DOC:FIELD` instead of reporting a usage error: the verdict is simply computed without it.
- `ladder --field` accepts any name; only the output ("Nothing to pull.") shows that it matched nothing.

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[9. Live Demo: The Lever Simulator Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Post-Processing Rule Catalogue]]
