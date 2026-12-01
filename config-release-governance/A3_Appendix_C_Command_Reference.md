# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Release Gate Catalogue]]

> AI reader note: this page lists the real commands that matter for moving config from DEV to UAT to PROD (the two push scripts, the profile check, the deployed-config comparison, the backup and diff script, the promotion check, the pull-request script, the job trace, the deployment test suite), the release kit scripts as the release agent names them, and every command of the release gate demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings; none was run for this page, because several write to a cloud resource, send real documents or create a pull request. Demo commands were all run. Every command that writes to a cloud resource is marked "user runs this": the assistant prepares it and asks first. Never paste document values, job ids, table names or host names from a command's output into chat, tickets or documents.

---

## Conventions

- Paths of production scripts are relative to the workspace root. The two push scripts, the profile check and the comparison live in the service repository (`OCR_AWS/vision-document-ocr-service/scripts/`) and are run from that repository's root with its own virtual environment (the default `--config-root` values are relative to that root). The backup, promotion, pull-request and trace scripts live in `ocr_eval_projects/scripts/bugfix/` and run with the project Python, `ocr_eval_mlflow/.venv/bin/python` (`PY` below).
- Exit codes: `0` success. A script that ends with an uncaught exception (for example a missing file) exits `1` with a traceback. `argparse` errors exit `2`. Where a script uses another convention, the entry says so.
- Two columns decide whether to run a command: **Changes anything?** (does it write a file, a cloud item, a pull request or send a document?) and **Who runs it**. The marks:
  - **Read-only**: reads files or the cloud and prints. Nothing is written except where the entry says so.
  - **Writes local files**: reads the cloud, writes a local folder (git-ignored case evidence or `/tmp`).
  - **WRITES to the cloud**: changes shared state. **User runs this** (or the assistant after an explicit approval for DEV and UAT, per the bug-fix procedure; production only by the user).
  - **Creates real jobs**: sends documents to a deployed service. Ask first.
- Commands that read AWS need a valid SSO session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). Profile names, regions, table names, hosts and keys come from the project's `bugfix_profile.json`, from the script's defaults or from the service `.env`; they are deliberately not repeated here.
- The environment is chosen by the login, not by the script (except where an `--env` option exists): see [[4. The Three Environments and the Promotion Path]]. Check which login is active in the shell before any command that writes.
- Verdict words differ between documents: see [[Appendix D: Release Gate Catalogue]].

### Which command, when

| You want to know | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Is the promotion `develop` to `uat` safe? | `uat_promote_check.py` | Read-only (fetches `origin` unless `--no-fetch`; optionally writes the description file) | Assistant |
| What is in the environment now, before a push? | `config_snapshot.py backup` | Writes local files; reads both config tables | Assistant after approval |
| What would a push upload? | `init_dynamodb.py --dry-run`, `init_feature_config.py --dry-run` | Read-only (prints, writes nothing) | Assistant after approval |
| Push a profile or feature configs | `init_dynamodb.py`, `init_feature_config.py` without `--dry-run` | **WRITES to the cloud** | **User runs this** (assistant only after the approvals of the procedure) |
| What did a push change? | `config_snapshot.py backup` again, then `config_snapshot.py diff` | Writes local files; the diff reads only local files | Assistant |
| Does a profile item equal the repository file? | `check_dynamodb.py --compare-local` | Read-only (reads one table) | Assistant |
| Do the feature configs and their profiles equal git? | `compare_deployed_config.py` | Read-only (reads both tables) | Assistant |
| Why did one job do what it did? | `trace_job.py` | Writes local files; reads logs (and one job record with `--result`) | Assistant |
| Does the deployed endpoint work? | `test_deployment.py` | **Creates real jobs** | **User runs this**, never production without approval |
| Open the pull request | `open_pr.py` (dry run), then `--confirm` | `--confirm` creates a pull request | **User approves**; assistant creates only after approval |
| Production backup, push, verify, restore | The release kit scripts `02` to `06` | `04` and `06` WRITE to the cloud | **User runs this** |
| What does the push procedure look like, runnable? | `run_demo.py safe-push` (demo) | Read-only to anything real | Anyone |

## Production commands

### A. `OCR_AWS/vision-document-ocr-service/scripts/init_dynamodb.py`: push one bundled profile

Purpose: put one bundled profile file into the profile table. It writes a whole item (`config_type` = `bundled_profile`, `config_key` = the profile id, `profile_id`, `enabled` true, `version` the text `1.0`, `payload`); floats are stored as decimals. Method and limits: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]].

```
cd OCR_AWS/vision-document-ocr-service
python scripts/init_dynamodb.py --profile-id <profile_id> --dry-run
```

| Option | Meaning | Default |
|---|---|---|
| `--profile-id` | Profile to upload (the file `bundled_profiles/<id>.json` under the config root) | A default profile id exists in the script: leave the option out only on purpose |
| `--config-root` | Folder that contains `bundled_profiles/` | `app/pipeline/resources` (relative to the current folder) |
| `--table-name` | Target table | The script's default table name |
| `--region` | Target region | The script's default region |
| `--dry-run` | Print each put with a 120-character payload preview; write nothing | off |
| `--create-table` | Create the table first (idempotent: "already exists" is a warning) | off |

Changes anything? **WRITES to the cloud** unless `--dry-run`. User runs this. It has no environment argument: the exported credentials (the default credential chain) and the table name decide the target. It does not back up, read back, check the git branch or the clean tree, or delete anything. It stamps every item with the same version text. After the run it prints a reminder that feature configs are a separate table and script. Exit `0` when done; a missing profile file raises an uncaught `FileNotFoundError` (exit `1`, traceback).

### B. `OCR_AWS/vision-document-ocr-service/scripts/init_feature_config.py`: push feature configs

Purpose: put the feature-config files of one `<country>#<doc_type>` folder (or of all folders) into the feature-config table. Each file `<channel>#<feature_id>.json` becomes one item (`pk` = `<country>#<doc_type>`, `sk` = `<channel>#<feature_id>`, plus `country`, `channel`, `doc_type`, `feature_id`, `config`, `enabled` true, `version` the text `1.0`).

```
cd OCR_AWS/vision-document-ocr-service
python scripts/init_feature_config.py --filter <country>#<doc_type> --dry-run
```

| Option | Meaning | Default |
|---|---|---|
| `--filter COUNTRY#DOCTYPE` | Upload only this folder: an **exact folder name**. Without it **every** country and form in the folder is uploaded | none (all) |
| `--config-root` | Folder that contains the `<country>#<doc_type>/` folders | `app/pipeline/resources/feature_configs` |
| `--table-name`, `--region` | Target table and region | The script's defaults |
| `--dry-run` | Print each put with a 100-character config preview; write nothing | off |
| `--create-table` | Create the table first (idempotent) | off |

Changes anything? **WRITES to the cloud** unless `--dry-run`. User runs this. Same absences as the profile script (no environment argument, backup, read-back, branch check, delete). Directories or files whose names lack the `#` are skipped with a warning on stderr. Exit codes: `1` if the config root does not exist; **`0` when no file matched** ("nothing to upload"), so a typo in `--filter` exits 0; otherwise `0` when done.

### C. `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py`: check one profile item

Purpose: read one profile item and check that it exists, that its `profile_id` equals its key, that `enabled` is true, that the version is not empty and the payload is not empty and is a dictionary or valid JSON; with `--compare-local` also compare the payload with the repository file and name the first differing top-level keys.

```
cd OCR_AWS/vision-document-ocr-service
python scripts/check_dynamodb.py --profile-id <profile_id> --compare-local
```

| Option | Meaning | Default |
|---|---|---|
| `--profile-id` | Profile to check | A default profile id exists in the script |
| `--config-root` | Folder that contains `bundled_profiles/` | `app/pipeline/resources` |
| `--table-name`, `--region` | Table and region | The script's defaults |
| `--compare-local` | Compare the payload with the local file | off |

Changes anything? Read-only (one `get_item`). It has no option for a login or an environment: the exported credentials decide. It covers profiles only, not feature configs. Exit `1` if any error was found, `0` otherwise (a missing local file under `--compare-local` is a warning and still exits `0`); a missing profile file in the config root raises an uncaught exception (exit `1`).

### D. `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py`: feature configs and their profiles against git

Purpose: compare the feature configs of one country and form, and every profile they reference (`profile_id`, `secondary_profile_id`), between a local source and the deployed tables. Before trusting any metric as "production behaviour", run it.

```
cd OCR_AWS/vision-document-ocr-service
python scripts/compare_deployed_config.py --profile <sso-profile> --country <c> --doc-type <d> --git-ref HEAD
```

| Option | Meaning | Default |
|---|---|---|
| `--profile` | AWS profile to use (required); the script sets it for itself | none |
| `--country`, `--doc-type` | The form to compare (required) | none |
| `--git-ref` | Read the local side from this git ref; without it the **working tree is read, uncommitted edits included** | working tree |
| `--region`, `--feature-table`, `--profile-table` | Overrides | The service settings |

Changes anything? Read-only. It imports the service code, so run it with the service's own Python. Long values are printed as length and a short hash. Exit `0` identical, `1` differences, `2` cannot read (no local feature configs, credentials, network, permissions). The output line `local=... deployed=...` names the tables: do not paste it outside the case evidence.

### E. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff

Purpose: before and after a push. `backup` scans both config tables of the named environment, keeps the items whose canonical JSON contains the filter text, and writes one file per table into the case evidence folder. `diff` compares two such folders by item key. The environment's tables and SSO profile come from the project's `bugfix_profile.json`.

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env uat --ticket <TICKET> --filter <profile id or country#form> --label before
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env uat --ticket <TICKET> --filter <same> --label after
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <before folder> <after folder>
```

| Option | Meaning | Default |
|---|---|---|
| `--project` (global) | Project registered in `ocr_eval_projects` | `vision_document_ocr` |
| `backup --env` | `dev`, `uat` or `prod` (required) | none |
| `backup --ticket` | The case folder that receives the backup (required) | none |
| `backup --filter` | Substring that must appear in the item JSON (required): a profile id or `<country>#<form>` | none |
| `backup --label` | Word in the folder name | `before` |
| `diff LEFT RIGHT` | Two backup folders | none |

Changes anything? `backup` reads the whole of both tables (a paged scan; its duration was not measured) and writes `config_<label>_<env>_<timestamp>/` with one JSON file per table under the case's git-ignored `evidence/` folder; it prints only item counts and paths. `diff` reads only local files and prints one JSON object with three lists (`only_left`, `only_right`, `changed`) and never prints values; both tables' files are merged into one set of three lists. Exit: `backup` `0`; `diff` `0` when all three lists are empty, `1` otherwise. The release agent says this script supports only DEV and UAT; the parser accepts `prod`, which was not tested here.

### F. `ocr_eval_projects/scripts/bugfix/uat_promote_check.py`: the promotion check

Purpose: can `develop` be promoted to `uat` with Rebase and fast-forward? Algorithm, verdict order and the reason `uat` can be ahead: [[4. The Three Environments and the Promotion Path]]. The logic lives in `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py`.

```
PY ocr_eval_projects/scripts/bugfix/uat_promote_check.py --repo OCR_AWS/vision-document-ocr-service --tickets <T1,T2> [--write-description /tmp/uat_pr.md]
```

| Option | Meaning | Default |
|---|---|---|
| `--repo` | Service repository clone whose `origin` is the remote (required) | none |
| `--source`, `--target` | Refs to compare | `origin/develop`, `origin/uat` |
| `--tickets` | Comma-separated ticket keys expected in this promotion; commits whose subject keys do not intersect the list are printed as `[other ticket]` and give REVIEW | none (then no REVIEW) |
| `--no-fetch` | Do not fetch `origin` first | off (it fetches) |
| `--write-description PATH` | Write the pull request description (cut to 4000 characters, at most 40 promoted commits listed) | none |

Changes anything? Read-only for the repository content: it runs `git fetch origin` (updates remote-tracking refs, contacts the remote) unless `--no-fetch`, and `git log`, `rev-parse` and `diff --stat`. It writes a file only with `--write-description`. Exit `0` SAFE or REVIEW, `1` BLOCKED or NOTHING; a git failure raises an exception (exit `1`). The verdict order is BLOCKED, NOTHING, REVIEW, SAFE. Ticket keys are found by a pattern of 2 to 6 capital letters, a hyphen and digits.

### G. `ocr_eval_projects/scripts/bugfix/open_pr.py`: create a pull request (dry run by default)

Purpose: create the Azure DevOps pull request after the user approves. By default nothing is created.

```
PY ocr_eval_projects/scripts/bugfix/open_pr.py --repo OCR_AWS/vision-document-ocr-service --source <branch> --target <branch> --title "<title>" --description-file /tmp/pr.md
PY ocr_eval_projects/scripts/bugfix/open_pr.py ... --confirm
```

| Option | Meaning | Default |
|---|---|---|
| `--repo` | Local clone whose `origin` is the pull request repository (required) | none |
| `--source` | Source branch (required) | none |
| `--target` | Target branch | `pull_request_target` of the project's `bugfix_profile.json` |
| `--title`, `--description-file` | Title and description text file (required) | none |
| `--project` | Project registered in `ocr_eval_projects` | `vision_document_ocr` |
| `--confirm` | Really create the pull request | off |

Changes anything? Without `--confirm`: **dry run**: it builds the request, prints `[DRY-RUN] <repository>: <source> -> <target>, description N/4000 characters` and exits `0`; it makes no network call. With `--confirm`: **creates a pull request** with the stored git credential (never printed) and prints its id. **User approves first.** For a release the merge type is chosen by the user (page 5); this script sets none.

### H. `ocr_eval_projects/scripts/bugfix/trace_job.py`: one job's trace

Purpose: read the log events of one job into the case evidence folder and print marker counts. Needed for the parity proof of page 5 (compare a failing job with the real UAT job).

```
PY ocr_eval_projects/scripts/bugfix/trace_job.py --env uat --job <job id> --ticket <TICKET> [--label <word>] [--days 30] [--result]
```

| Option | Meaning | Default |
|---|---|---|
| `--env` | `dev`, `uat` or `prod` (required) | none |
| `--job` | Job or trace id (required) | none |
| `--ticket` | Case that receives the evidence (required) | none |
| `--days` | How far back to search | 30 |
| `--label` | Suffix of the events file | none |
| `--result` | Also read the full stored result of the job (a `get_item`) and save it to `/tmp/<ticket lowercase without hyphen>_scratch/` | off |

Changes anything? Writes local files only; it reads the log group and, with `--result`, one job record. The events file and the result file hold document values: keep them out of chat and out of git. Exit `0`; `2` if no events were found (try another environment; DEV logs expire). The release agent says this script supports only DEV and UAT; the parser accepts `prod`.

### I. `OCR_AWS/vision-document-ocr-service/scripts/test_deployment.py`: the deployment test suite

Purpose: submit test documents to a deployed endpoint, poll for results and validate them; also a classification test. It acquires a token with an API key that comes from environment variables (`DEPLOYMENT_TEST_<ENV>_API_KEY`) or the service `.env`.

```
cd OCR_AWS/vision-document-ocr-service
python scripts/test_deployment.py --env uat --verbose
```

| Option | Meaning | Default |
|---|---|---|
| `--env` | `dev`, `sit`, `uat`, `prod` or `local` | `dev` |
| `--config` | The environment config file | `tests/deployment_tests/config.json` |
| `--test-data` | Folder of test images (git-ignored) | `tests/deployment_tests/test_data` |
| `--output-file` | Where to save the JSON report | auto-named in `tests/deployment_tests/results/` |
| `--verbose` | DEBUG logging | off |
| `--skip-extraction`, `--skip-classification` | Skip one part | off |

Changes anything? **Creates real jobs** on the environment (and a local report). User runs this; against production only for an exact, approved run. Exit `1` if configuration or authentication fails or the overall status is FAIL; `0` otherwise, including PARTIAL and review statuses (timeouts do not fail the run). In the code we read, only three form types are looked up for test images (the folder README lists more). It passes only if the deployed code and config are what you think: it is a check of the whole path, not of one table.

### J. The release kit scripts (as the release agent names them)

The release kit is a folder of scripts that is local to each release. This series did not read it: the entries below restate the release agent's text (`.github/agents/uat-to-prod-deploy.agent.md`, phases G5 and G6) and nothing more.

| Script | What the agent says it does | Who runs it |
|---|---|---|
| `02_backup_prd.sh` | Read-only scan; the pre-push backup is **pinned once** (`PINNED_BACKUP`); replacing it needs `--new` and the user's decision | Assistant may prepare; production access is the user's |
| `03_dryrun_push.sh` | Checks out the git ref in `env.sh` and **pins its commit** (`CONFIG_SHA`); the push and verify scripts refuse any other commit | Assistant prepares, the user reviews the dry run |
| `04_push_config.sh` | The push; **typed confirmation `PUSH-PRD`** | **User runs this** |
| `05_verify.sh` | Must print `VERIFY PASSED` (profiles and feature configs) | The user (a hook denies the agent the push and restore scripts) |
| `06_rollback.sh` | Restores the pinned pre-push backup after a dry run; **typed confirmation `RESTORE-PRD`** | **User runs this** |
| `run_all.sh` | Chains the read-only steps; its single approval covers the sequence only when the user runs it | User |

What happens to items that the backup does not hold is not documented in the agent text: see [[7. Rollback and Its Honest Limits]].

### What this page could not verify

- The production commands were not run: the two push scripts, the pull-request script with `--confirm`, the deployment tests and the trace write or create something; the read-only ones need credentials. Their behaviour comes from reading the code.
- The release kit scripts were not read; their names, typed words and behaviour are the release agent's description.
- Whether `config_snapshot.py` and `trace_job.py` work against the production profile was not tested (they accept `prod`; the agent says otherwise).
- The length of a table scan, the length of a rollback and how long a worker keeps a profile were not measured.
- Other scripts exist (`push_classification_profiles.py`, `init_appconfig.py`, `verify_dev_uat_parity.py`); they are described in [[3. The Config Layers and What Each One Needs]] and [[4. The Three Environments and the Promotion Path]] and are not covered here.

## Demo commands

All demo commands run from the `release_gate_demo/` folder with the standard library only, and change nothing outside the demo's `work/` folder. Use `python3 -B` so that no `__pycache__` folders are written. The entry point is `python3 -B tools/run_demo.py <subcommand>`. A leading `--work <folder>` (or the environment variable `DEMO_WORK`) moves the state folder (default `./work`). Output is deterministic. **SIMULATION: every store, commit, ticket letter and number is invented.**

Exit codes of the demo: `0` ok, PASS, SAFE, verified, identical; `1` refused, FAIL, BLOCKED, NOTHING, differences, leftovers; `2` bad usage (unknown name, missing option, missing evidence folder; `run_demo.py` with no subcommand); `3` undecided (the gate with too few repeats, `check_parity.py` skipped). The tools of the demo write only into `work/`; `capture_expected.py` is the only one that writes outside it (`EXPECTED_OUTPUT.md`).

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The world after a fresh start | `run_demo.py reset`, `run_demo.py state` | 0 |
| The seven promotion histories | `run_demo.py scenarios` | 0 |
| A promotion check | `run_demo.py promote [--scenario NAME] [--tickets A,B]` | 0, 1, 2 |
| Branch operations (checkout, fast-forward, merge, edit) | `run_demo.py git ...` | 0, 1, 2 |
| An unguarded push | `run_demo.py push profile|features --login ENV ...` | 0, 1, 2 |
| The safe wrapper | `run_demo.py safe-push --env ENV --login ENV --ticket T ...` | 0, 1, 2 |
| A backup and a diff | `run_demo.py snapshot backup|diff` | 0, 1, 2 |
| Drift and a profile check | `run_demo.py parity envs|git|check` | 0, 1, 2 |
| A simulated job or code deploy | `run_demo.py job run|deploy-code` | 0, 1, 2 |
| A restore and its leftovers | `run_demo.py rollback --login ENV --backup FOLDER` | 0, 1, 2 |
| The regression gate | `run_demo.py gate run|list|worked-example` | 0, 1, 2, 3 |
| The seven faults | `run_demo.py faults [name|list|all]` | 0, 1, 2 |
| The whole story | `run_demo.py walkthrough` | 0, 1 |
| Demo against the real promotion library | `check_parity.py` | 0, 1, 3 |

### `run_demo.py reset` and `state`

`reset` rebuilds the synthetic world in `work/` (repository `repo.json`, three stores, removes `evidence/`) and prints three lines. `state` prints the branch tips with commit counts, the checkout and the number of uncommitted edits, and per environment the item counts and the code features it supports. Neither takes options and both ignore `--help` (`reset --help` rebuilds the world). Exit `0`.

### `run_demo.py scenarios`

No options. Lists the seven promotion histories: `safe`, `review`, `nothing`, `blocked_rebased_copy`, `blocked_uat_only`, `merged_no_ff`, `after_back_merge`. Exit `0`.

### `run_demo.py promote`

The demo of `uat_promote_check.py`. Verdict order BLOCKED, NOTHING, REVIEW, SAFE; commits only on the target are `source..target`; promoted commits are `target..source`.

| Option | Meaning | Default |
|---|---|---|
| `--scenario NAME` | Run on a named history instead of the world (not shown by `promote --help`); sets `--tickets` for that scenario unless you pass it | none |
| `--source`, `--target` | Branches | `develop`, `uat` |
| `--tickets` | Comma-separated tickets expected; others are `[other ticket]` | none |
| `--repo` | JSON repository file | `<work>/repo.json` |
| `--no-fetch` | Accepted for parity; the demo never fetches | off |
| `--write-description` | Write the pull request description | none |

Exit `0` SAFE or REVIEW, `1` BLOCKED or NOTHING, `2` unknown scenario or bad usage.

### `run_demo.py git`

A tiny git simulation on `work/repo.json`. Subcommands: `log [BRANCH]` (default: all three), `state`, `checkout BRANCH`, `ff TARGET SOURCE` (a pull request completed with Rebase and fast-forward; refused with exit `1` when the target has commits the source lacks), `merge TARGET SOURCE [--no-ff]` (`--no-ff` always adds a merge commit), `edit PROFILE_ID KEY VALUE` (an uncommitted edit in the checkout). Exit `0`; `1` for a refused fast-forward; `2` for an unknown branch or profile.

### `run_demo.py push profile` and `push features`

Demo of the two init scripts: whole-item put, constant version `1.0`, no backup, no read-back, no branch check, no delete.

| Option | Meaning | Default |
|---|---|---|
| `--login dev\|uat\|prod` | **Demo device:** stands for the exported login that decides the target (the real scripts have no such option); required | none |
| `--dry-run` | Print the puts and write nothing | off |
| `profile --profile-id ID` | The profile to push | `form_a.profile_v1` |
| `features --filter COUNTRY#DOCTYPE` | Exact folder name; all folders if omitted | none (all) |

Exit `0` done or dry run; `1` profile file missing, or no feature config found (the real feature script exits `0` in that case); `2` bad usage.

### `run_demo.py safe-push`

The safe wrapper: a **DEMO CHOICE**, not a repository script. Nine steps: 1 login equals the environment, 2 clean checkout of the target branch (`develop` for dev, `uat` for uat, `main` for prod), 3 scope declared (profile id and feature folder, both in the checkout), 4 the code the profile needs is live (the profile's `needs_code`), 5 dry-run diff (new, changed, unchanged), 6 backup, 7 push, 8 read-back diff equals the dry-run diff and each stored item equals its file, 9 one strict simulated job.

| Option | Meaning | Default |
|---|---|---|
| `--env dev\|uat\|prod` | The environment (required) | none |
| `--login dev\|uat\|prod` | The exported login (demo device; required) | none |
| `--ticket T` | Ticket label, names the evidence folder (required) | none |
| `--profile-id ID` | The profile | none (step 3 refuses without it) |
| `--filter COUNTRY#DOCTYPE` | The feature folder | none (step 3 refuses without it) |
| `--confirm` | Perform steps 6 to 9 | off: dry run, stops after step 5 |

Exit `0` verified, or dry run; `1` refused before the write (nothing written) or verification failed after it (the write happened; the report names the backup); `2` bad usage.

### `run_demo.py snapshot`

| Command | Options | What it does |
|---|---|---|
| `snapshot backup` | `--env` (required), `--ticket` (required), `--filter` (required, repeatable: a substring of the item JSON), `--label` (default `before`) | Writes `evidence/<ticket>/config_<label>_<env>/` with one file per table and a manifest; prints the counts. No timestamp in the name |
| `snapshot diff LEFT RIGHT` | two evidence folders (paths relative to `work/` or absolute) | Prints `only_left`, `only_right`, `changed` for profiles and for features; never values |

Exit: `backup` `0`; `diff` `0` identical, `1` differences; `2` bad usage.

### `run_demo.py parity`

Read-only audits; never writes to a store.

| Command | Options | What it does |
|---|---|---|
| `parity envs LEFT RIGHT` | two of `dev`, `uat`, `prod` | Items only on one side, items that differ (key names and a short hash), and different code support |
| `parity git --env ENV [--ref BRANCH]` | `--ref`: a branch; without it the working tree of the checkout, uncommitted edits included | Environment against git |
| `parity check --env ENV --profile-id ID [--compare-local]` | | Item exists, key, `enabled`, version, payload; with `--compare-local` equal to the file. Covers the profile only |

Exit `0` identical or passed, `1` differences or failed, `2` cannot read.

### `run_demo.py job`

| Command | Options | What it does |
|---|---|---|
| `job run` | `--env` (required), `--profile-id` (required), `--filter COUNTRY#DOCTYPE` (required), `--mode service\|local` (default `service`) | The simulated job. `service` is strict: profile item present and enabled, integer keys really integers, needed code live, both feature configs present. `local` is lenient: reads the files of the checkout, coerces numbers, ignores code support |
| `job deploy-code` | `--env`, `--feature` (both required) | Marks a code feature as supported by that environment |

Exit `0` pass, `1` fail, `2` bad usage.

### `run_demo.py rollback`

The restore tool: a **DEMO CHOICE** that follows the hypothesis of page 7. Default is a dry run.

| Option | Meaning | Default |
|---|---|---|
| `--login ENV` | The exported login (demo device); must equal the environment of the backup | required |
| `--backup FOLDER` | The "before" evidence folder of the push | required |
| `--post FOLDER` | The read-back ("after") folder of the same push; lets the tool refuse a stale backup | none (then "stale check: NOT POSSIBLE") |
| `--confirm` | Perform the writes | off |
| `--delete-leftovers` | The manual step that stands for a raw cloud delete: remove items the push created | off |
| `--allow-stale` | Restore although items changed after the push | off |

Exit `0` restored clean (or a dry run with nothing to report), `1` refused, or leftovers remain, or a dry run that found leftovers or stale items; `2` bad usage or an evidence folder without a manifest.

### `run_demo.py gate`

| Command | Options | What it does |
|---|---|---|
| `gate list` | none | The six scenarios: `pass`, `confirmed_flip`, `drift`, `lenient_noise`, `no_repeats_signal`, `two_repeats` |
| `gate run` | `--scenario NAME` (default `pass`) | Evaluates the three clauses: `d_PU <= d_AA + max(1 pp, 2 cells)`; no confirmed field correct to wrong; flips `<= ceil(d_AA x stable cells)` |
| `gate worked-example` | `--cells N` (400), `--daa-cells N` (6), `--dpu-cells N` (9), `--stable N` (390) | The arithmetic of the page 5 example from counts (ILLUSTRATIVE). Prints clause 1 and the flip limit |

Exit of `gate run`: `0` PASS, `1` FAIL, `2` unknown scenario, `3` UNDECIDED (fewer than 3 UAT repeats). `gate worked-example` always exits `0`, even when it prints "FAILS" for clause 1.

### `run_demo.py faults`

`faults [name|list|all]` (default `all`): `missing_feature_config`, `wrong_value_type`, `wrong_branch`, `stale_backup`, `filter_omitted`, `pushed_before_code`, `leftovers_after_restore`. Each fault rebuilds the `work/` folder and runs a naive and a guarded variant. Exit `0` when the fault reproduced and was caught as designed, `1` otherwise, `2` for an unknown name.

### `run_demo.py walkthrough`

No options. Runs the 20 steps of the story (reset, promotion check, fast-forward, code before config, three pushes to uat and three to prod, parity, gate, three rollback steps) in `work/` and prints the exit code of each. Exit `0`; `1` if any step returns an unexpected code.

### Helpers

| Command | What it does | Exit |
|---|---|---|
| `python3 -B tools/capture_expected.py` | Re-runs every command of `EXPECTED_OUTPUT.md` in a fresh temporary folder and rewrites the file (the only demo command that writes outside `work/`) | 0 |
| `python3 -B tools/capture_expected.py --check` | Prints PASS or FAIL without writing | 0 PASS, 1 out of date |
| `python3 -B tools/check_parity.py [--real-src FOLDER]` | Builds each promotion history as a real git repository in a temporary folder, runs the real `uat_promote.assess(..., fetch=False)` and compares verdict, commits only on the target, promoted and other-ticket commits. `--real-src`: per its help text, a folder that contains `ocr_eval_projects/uat_promote.py` (not tested; the default finds the real file under `ocr_eval_projects/src/` by walking up) | 0 all agree, 1 mismatch, 3 skipped (real file or git not found) |

### The tests

```
python3 -B -m unittest discover -s tests
```

106 tests, about 7 seconds, exit `0` when all pass.

### Small oddities of the demo

- `reset` and `state` ignore `--help` and run (so `reset --help` rebuilds the world).
- `promote --help` does not mention `--scenario`; `run_demo.py` strips it before the tool sees the options.
- `gate worked-example` always exits `0`; read its text for "holds" or "FAILS".
- `parity envs uat uat` prints the line "only in uat" twice (the left and the right side have the same name).
- `push features` with no matching folder exits `1`; the real script exits `0` ("nothing to upload"). The demo's `--help` says "nothing to upload" exits `1`.
- A step-2 refusal of `safe-push` happens before the scope is checked: with an uncommitted edit in the checkout, every scope error is masked until the checkout is clean.

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[9. Live Demo: The Release Gate Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Release Gate Catalogue]]
