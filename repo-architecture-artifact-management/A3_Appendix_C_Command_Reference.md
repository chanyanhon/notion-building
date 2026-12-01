# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Artifact Catalogue Table]]

> AI reader note: this page lists the real production commands and the demo commands for this package. Use only the commands and options listed here. If a developer asks for an option that is not listed, say it is not documented here and point to the `--help` output or the source of the tool. Every production entry was checked against the script's `argparse` definition or source; most read-only commands were also run. Commands that change git or the environment (`install_git_hooks.sh`, `service_worktree.py add` and `remove`, the `--write` modes) were read, not executed. Never run a `--write` command against the real workspace to "see what happens": run the check first, read the list of drift, then write on purpose.

---

## Conventions

- All values in the demo output are SIMULATION: synthetic and invented. They are not repository values.

- Run from the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. The checkers locate the workspace from their own file path, so they give the same result from any folder. `docs/maintenance.md` runs them from `ocr_eval_projects/` with `../ocr_eval_mlflow/.venv/bin/python`; that works too.
- Exit codes: `0` success, `1` a rule failed, `2` bad usage. Where a tool differs, the entry says so.
- "Changes anything?" answers one question: does the command write a file, a git ref or a hook? "Read-only" means it only reads.
- Placeholders are in angle brackets: `<TICKET>`, `<dir>`. Replace them with your own values. This page contains no real ticket ids, job ids or document values, and examples must not either.

### Which command, when

| You want to know | Run | Changes anything? |
|---|---|---|
| Are the copies of project config equal to their owners? | `sync_project_config.py` | Read-only (default) |
| Is the byte mirror of the service config still equal to the service repo? | `sync_ocr_aws_config_mirror.py --check` | Read-only |
| Does the workspace map match the folders? | `check_workspace_map.py` | Read-only |
| Are the docs fresh and are their paths real? | `check_docs.py` | Read-only |
| Is every ticket case valid? | `case.py validate` | Read-only |
| What is the next mandatory step of a ticket? | `case.py next <TICKET>` | Read-only |
| Do the dataset versions still match their ledgers? | `dataset_version.py verify --all` | Read-only |
| Which worktrees does the service repo have? | `service_worktree.py show` | Read-only |
| Make the cheap checks run on every commit | `install_git_hooks.sh` | Writes the hook |
| Repair a drifted copy | `sync_project_config.py --write` or `sync_ocr_aws_config_mirror.py --write` | Writes |
| One worktree for one ticket | `service_worktree.py add` / `remove` | Writes git state |

## Production commands

### Health checks (the set from `docs/maintenance.md`)

The maintenance document lists the checks to run before you close a session. Together they are the "full" check of the production workspace. From the workspace root:

```
cd ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider tests
cd ../ocr_eval_workbench && .venv/bin/python -m pytest -q -p no:cacheprovider tests
cd ../ocr_eval_projects && PYTHONPATH=src:../ocr_eval_mlflow/src ../ocr_eval_mlflow/.venv/bin/python -m pytest -q -p no:cacheprovider tests
../ocr_eval_mlflow/.venv/bin/python scripts/sync_project_config.py
../ocr_eval_mlflow/.venv/bin/python scripts/check_workspace_map.py
../ocr_eval_mlflow/.venv/bin/python scripts/check_docs.py
../ocr_eval_mlflow/.venv/bin/python scripts/bugfix/case.py validate
../ocr_eval_mlflow/.venv/bin/python scripts/bugfix/case.py --project ekyc_id_card_ph validate
```

| Item | Detail |
|---|---|
| Purpose | Three test suites plus the four drift and rule checks described below |
| Exit codes | One per command; a session is clean when all are `0`. There is no single wrapper that runs them all and gives one exit code |
| Failure looks like | A failing test, or a `FAIL` line after problem lines from one of the checkers |
| Changes anything? | Read-only. The test suites were not run for this page; the five checker commands at the end were run and printed `PASS` |
| Related | The git hook runs only a subset (see `install_git_hooks.sh`) |

### `sync_project_config.py`

Script: `ocr_eval_projects/scripts/sync_project_config.py`.

| Item | Detail |
|---|---|
| Purpose | Check that the project config copies equal their editable owners in `ocr_eval_mlflow/config`, that the profile registry points at real bundles with the recorded hash, and that the release manifests agree |
| Command | `PY ocr_eval_projects/scripts/sync_project_config.py` |
| Options | `--write`: overwrite drifted copies from their owners. It never deletes a file. After writing it checks again |
| Output | One line per drift: `[DRIFT] <message>`; with `--write`, one `[WRITE] <path>` line per copy it wrote; the last line is `PASS` or `FAIL` |
| Exit codes | `0` PASS, `1` FAIL. Bad usage is `2` (argparse) |
| Failure looks like | `[DRIFT] ...` lines, then `FAIL` |
| Changes anything? | Default: read-only. `--write`: overwrites copy files in `ocr_eval_projects` |

Run the default first. Read the drift list. Use `--write` only when the owner is the correct side. This checker knows the copy pairs of one project; a `PASS` does not speak about other projects ([[5. One Source of Truth and Drift Checks]]).

### `sync_ocr_aws_config_mirror.py`

Script: `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py`.

| Item | Detail |
|---|---|
| Purpose | Compare the JSON resources of the service repository with the byte mirror in the experiment package, by SHA-256 (`--check`), or copy them over (`--write`) |
| Command | `PY ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --source-root <S> --mirror-root <M> --check` (or `--write`) |
| Options | `--source-root` (required): the service repository root, or its resources folder. The script looks for `app/pipeline/resources` first, then for the folder itself; either must contain `bundled_profiles` and `feature_configs`. `--mirror-root` (required): the mirror folder, which holds the same two subfolders. Exactly one of `--check` or `--write` (required). `--manifest <file>` (optional): also writes the full report, with an inventory of every file, as JSON |
| Output | One JSON line: `{"status": ..., "source_files": N, "mirror_files": N}`. With `--manifest` the file also lists `missing`, `extra` and `changed` files |
| Exit codes | `0` status `PASS`; `1` status `BLOCKED`; `2` argparse error (a required option is missing, or both modes were given) |
| Failure looks like | `"status": "BLOCKED"` and a non-zero exit. If the resource folders are not found, the script raises `ValueError` and Python exits with `1` and a traceback. If `--write` finishes but parity still fails (for example an extra file exists in the mirror), it raises `ValueError: mirror write completed but parity check failed` |
| Changes anything? | `--check`: read-only, except `--manifest`, which writes the report file. `--write`: copies every `*.json` from the source into the mirror; it never deletes extra mirror files |

Real run for this page, with the service repository checked out inside the workspace: source `OCR_AWS/vision-document-ocr-service/app/pipeline/resources`, mirror `ocr_eval_mlflow/config`, mode `--check`. Result: status `PASS`, 68 files on each side, exit `0`. The bug-fix agent runs `--write` only after a merge, from the `develop` branch of the service repository.

### `check_workspace_map.py`

Script: `ocr_eval_projects/scripts/check_workspace_map.py`.

| Item | Detail |
|---|---|
| Purpose | Compare `.github/workspace-map.json` with the real folder tree |
| Command | `PY ocr_eval_projects/scripts/check_workspace_map.py` |
| Options | None. There is no `--today` and no `--workspace` option |
| Fails when | The map's own `last_verified` is older than `max_age_days`; entries are duplicated, lack a field (`role`, `status`, `scope`, `data`, `git`, `purpose`) or have a bad status or git value; a registered folder or key file is missing; an entry flagged `ignored` is not ignored; restricted data is fully tracked; a folder name at the root is accidental; a Markdown file sits at the root; a folder exists that is not in the map |
| Output | `[MAP] <message>` per problem, then `PASS` or `FAIL` |
| Exit codes | `0` PASS, `1` FAIL |
| Failure looks like | `[MAP] <path>: folder exists but is not in the workspace map` |
| Changes anything? | Read-only. Whoever adds, moves or deletes a folder updates the map and the date in the same session |

### `check_docs.py`

Script: `ocr_eval_projects/scripts/check_docs.py`.

| Item | Detail |
|---|---|
| Purpose | Lint the skill, the agent files, `docs/`, the local knowledge files and the case handoffs |
| Command | `PY ocr_eval_projects/scripts/check_docs.py` |
| Options | None |
| Fails when | Skill, reference or agent files are too long or malformed; a page under `docs/` or `docs/guide/` has no `last_reviewed` or is older than 30 days; a local knowledge file has no `last_reviewed`, is older than 90 days, lacks the section `## 1. Facts and gotchas`, or names a path that does not exist; a handoff lacks `last_reviewed` or has dead paths |
| Output | `[DOCS] <message>` per problem, then `PASS` or `FAIL` |
| Exit codes | `0` PASS, `1` FAIL |
| Failure looks like | `[DOCS] <page>.md: last reviewed 41 days ago (max 30)` |
| Changes anything? | Read-only. The maintenance rule: fix the page, never the checker |

### `install_git_hooks.sh` and the pre-commit hook

Scripts: `ocr_eval_projects/scripts/install_git_hooks.sh` and `ocr_eval_projects/scripts/hooks/pre-commit`.

| Item | Detail |
|---|---|
| Purpose | Install the workspace pre-commit hook into the repository's hooks folder (the git directory may live outside the synced folder, so hooks are not versioned there) |
| Command | `bash ocr_eval_projects/scripts/install_git_hooks.sh`, from the workspace root, once per clone |
| Options | None |
| What it does | Resolves the hooks path with `git rev-parse --git-path hooks`, creates it, copies `hooks/pre-commit` into it, makes it executable, and prints `installed <path>/pre-commit` |
| Exit codes | `0` on success. The script uses `set -eu`, so it stops with a non-zero code on the first failing command, for example outside a git repository |
| Changes anything? | Yes. It writes the hook file, and overwrites an existing `pre-commit` hook of the same name |

What the installed hook runs on every commit, in order: `check_docs.py` (last 20 lines shown), `check_workspace_map.py` (last 5 lines), and `case.py validate` for each of the two projects (last 10 lines each). If any step fails, it prints `pre-commit: FAILED. Fix the problems above (see docs/maintenance.md).` to standard error and the commit is blocked (exit `1`). It does not run the test suites, `sync_project_config.py` or the mirror check. That is the blind spot shown in [[9. Live Demo: The Artifact Map Demo Repo]]. Bypassing the hook with `--no-verify` needs the user's approval.

### `service_worktree.py`

Script: `ocr_eval_projects/scripts/bugfix/service_worktree.py`. Creates or removes the per-ticket git worktree of the service repository, so that the main checkout stays on `develop` and parallel sessions never switch each other's branch.

| Item | Detail |
|---|---|
| Command | `PY ocr_eval_projects/scripts/bugfix/service_worktree.py <add\|remove\|show> --ticket <TICKET> [--project <id>] [--topic <word>] [--base <ref>]` |
| `--ticket` | Required for all three commands |
| `--project` | Default `vision_document_ocr`. The service repository path is read from the project's `bugfix_profile.json` |
| `--topic` | `add` only: becomes the branch suffix `fix/<ticket>-<topic>` (the ticket is lower-cased) |
| `--base` | `add` only: default `origin/develop`. The branch is cut from this ref after `git fetch origin --prune`, never from a local branch |
| Exit codes | `0` success. A failed git command, or a worktree folder that already exists, stops the script with a message and a non-zero exit. `2` for argparse errors |
| Failure looks like | `<path> already exists; reuse it (another session may own it) or ask before removing.` or `git <args> failed: <git message>` |

| Command | What it does | Changes anything? |
|---|---|---|
| `add` | Fetches `origin`. If a local branch `fix/<ticket>*` exists, it is reused; otherwise it creates `fix/<ticket>[-<topic>]` from `--base`. Creates the worktree at `<service repo parent>/_worktrees/<ticket>`, links the main checkout's `.venv` and `.env` into it, and prints JSON with `worktree`, `branch`, `base` and `base_sha` | Yes: a branch, a folder, two links |
| `remove` | Unlinks `.venv` and `.env`, then runs `git worktree remove` on the folder, without `--force`, so git refuses if the worktree has uncommitted changes. Prints `removed <path>` | Yes: removes the folder |
| `show` | Prints `git worktree list` for the service repository | Read-only. Run for this page; exit `0` |

A branch can be checked out in only one worktree, which also blocks two sessions on one ticket. The script never uses `--force`.

### `case.py`

Script: `ocr_eval_projects/scripts/bugfix/case.py [--project <id>] <command>`. The default project is `vision_document_ocr`; the hook also validates `ekyc_id_card_ph`.

| Command | Purpose | Output | Exit codes | Changes anything? |
|---|---|---|---|---|
| `list` | List all cases as a board: ticket, status, environment, root cause, form, field, number of PRs, regression pack flag | One line per case | `0` | Read-only |
| `validate` | Validate every case, and the links between cases and dataset changes | `[<TICKET>] <problem>` lines, then `PASS` or `FAIL` | `0` PASS, `1` FAIL | Read-only |
| `next <TICKET>` | Show the phase checklist, the recorded decisions, the Jira status gate, and the next mandatory step. It marks steps that need the user's approval with `STOP: ask the user for approval first` | A multi-line checklist | `0`; `2` when the case does not exist (the message names the command that creates it). For a legacy case without a checklist it prints a hint to run `checklist <TICKET> --init` and exits `0` | Read-only |

Failure of `validate` looks like `[<TICKET>] <problem>` followed by `FAIL`. Case folders are local only, so what `list` and `validate` show depends on the machine. Other `case.py` commands (`new`, `update`, `step`, `plan`, `decide`, `promote` and more) write case files; they are outside the scope of this page.

### `dataset_version.py`

Script: `ocr_eval_mlflow/scripts/datasets/dataset_version.py`. Only `list` and `verify` are covered here; the other commands change versions (`new`, `add-change`, `apply`, `freeze`) and need the user's approval.

| Item | `list` | `verify` |
|---|---|---|
| Command | `PY ocr_eval_mlflow/scripts/datasets/dataset_version.py list --dataset-dir <dir>` | `PY ... verify --dataset-dir <dir> (--version <v> \| --all)` |
| `--dataset-dir` | Required: `<datasets>/<family>/<country>/<dataset>` | Required |
| `--cases-root` | Optional, defaults to `ocr_eval_projects/projects` | Optional, same default |
| `--version` / `--all` | not used | One of the two is required |
| Output | One line per version: name, status, `parent=<v>` and `tickets=<ids>` | `[PASS] <dataset>/<version>` or `[FAIL] <dataset>/<version>` followed by indented `- <error>` lines |
| Exit codes | `0` | `0` all passed; `1` a version failed or a ledger error was raised (message on standard error); `2` with `[ERROR] verify needs --version or --all` when neither was given |
| Changes anything? | Read-only | Read-only (the verification code contains no file writes) |

Real run for this page on one dataset family: `list` printed one line per version and exited `0`; `verify --all` printed three `[PASS]` lines and exited `0`. Without `--version` or `--all`, the exit code was `2`.

## Demo commands

Run from the `artifact_map_demo/` folder, with `python3`. All tools read the workspace given by `--workspace` (default `demo_workspace` next to `tools/`). Use `--today 2026-11-26` where it is accepted so that the output matches [[9. Live Demo: The Artifact Map Demo Repo]]. All options below were verified with `--help` and by running them.

Output convention for every check: one line per problem, starting with a bracketed tag, then `rule=<name>` and a `Fix:` hint; the last line is the status word.

| Tool | Status word (exit 0 / exit 1) | Exit 2 |
|---|---|---|
| `check_mirror.py` | `PASS` / `BLOCKED` | bad usage |
| `check_project_copies.py`, `check_workspace_map.py`, `check_privacy.py`, `check_docs.py` | `PASS` / `FAIL` | bad usage |
| `run_health_checks.py` | all passed / a check failed | bad usage |
| `plant.py` | planted / not used | bad usage or unsafe `--out` |
| `capture_expected.py` | ok / out of date (`--check` only) | bad usage |

Exit 2 prints `error: <message>` to standard error, for example `error: workspace folder not found: <path>` or an argparse usage message.

### `tools/check_mirror.py`

| Item | Detail |
|---|---|
| Purpose | Compare each original JSON file in `service_layer/profiles` and `service_layer/feature_configs` with its mirror in `experiment_layer/config`, by SHA-256 |
| Options | `--workspace <dir>`; `--write` (overwrite the mirror from the originals; it also removes extra mirror files; it never edits an original) |
| Tags and rules | `[MISSING]` `mirror-complete`; `[EXTRA]` `mirror-no-extras`; `[CHANGED]` `mirror-equals-original` (both hashes shown, first 12 characters) |
| With `--write` | One `[WRITE] <file>` or `[REMOVE] <file>` line per change, then `PASS` |
| Changes anything? | Default: read-only. `--write`: changes the workspace you point it at. Never use `--write` on the shipped `demo_workspace`; use a planted copy |

### `tools/check_project_copies.py`

| Item | Detail |
|---|---|
| Purpose | Check each project copy against its owner file and the hash recorded in the project's `registry.json` |
| Options | `--workspace <dir>`; `--write` (refresh copies from their owners and update the registry hashes) |
| Tag and rules | `[DRIFT]` with `owner-exists`, `copy-exists`, `registry-current`, `copy-equals-owner`, `copy-registered` (an unregistered file in a project `config/` folder) |
| Messages | `copy-equals-owner` says whether the copy was edited by hand (registry hash equals the owner) or the owner moved on (the copy is stale) |
| With `--write` | `[WRITE] <copy>` and `[WRITE] <registry.json>: hash for <copy>` lines, then `PASS` |
| Changes anything? | Default: read-only. `--write`: writes copies and registries in the given workspace |

### `tools/check_workspace_map.py`

| Item | Detail |
|---|---|
| Purpose | Check the map `.workspace-map.json` against the folder tree and `.demo_gitignore` |
| Options | `--workspace <dir>`; `--today YYYY-MM-DD` |
| Tag and rules | `[MAP]` with `map-exists`, `schema`, `required-keys`, `unique-path`, `owner-set`, `status-valid`, `git-valid`, `path-exists`, `ignored-really-ignored`, `tracked-really-tracked`, `restricted-ignored`, `last-verified-valid`, `last-verified-not-future`, `last-verified-fresh`, `no-unregistered-folder`, `no-markdown-at-root` |
| Changes anything? | Read-only |

### `tools/check_privacy.py`

| Item | Detail |
|---|---|
| Purpose | Scan tracked files (by `.demo_gitignore`) for things that must never enter git |
| Options | `--workspace <dir>`; `--values-file <file>` (one local document value per line; default `<workspace>/.local/document_values.txt`) |
| Tag and rules | `[PRIVACY]` with `uuid`, `key-like`, `ticket-id`, `twelve-digit`, `document-value`. Standard names such as `SHA-256` and `UTF-8` are allowed. Output shows `value=[masked, N chars]`, never the match |
| Note line | `[NOTE] no local document values found; the document-value rule was skipped ...` when the values file is missing or empty. A note is not a failure |
| Changes anything? | Read-only. Binary files are skipped |

### `tools/check_docs.py`

| Item | Detail |
|---|---|
| Purpose | Check pages under `docs/`: front matter `last_reviewed`, freshness, and that every backticked path containing a `/` exists. Fenced code is ignored |
| Options | `--workspace <dir>`; `--today YYYY-MM-DD`; `--max-age-days N` (default 30) |
| Tag and rules | `[DOCS]` with `docs-exist`, `front-matter`, `freshness`, `path-exists` (with the line number) |
| Changes anything? | Read-only. Raising `--max-age-days` makes a stale page pass, which is the wrong fix; re-read the page instead |

### `tools/run_health_checks.py`

| Item | Detail |
|---|---|
| Purpose | Run the five checks as separate processes and print one summary table, then the detail of every failing check |
| Options | `--workspace <dir>`; `--today YYYY-MM-DD`; `--pre-commit` (run only `workspace-map`, `privacy`, `docs`, and print which checks were not run) |
| Order | `mirror`, `project-copies`, `workspace-map`, `privacy`, `docs` |
| Last line | `OVERALL: PASS` or `OVERALL: FAIL` |
| Changes anything? | Read-only |

### `tools/plant.py`

| Item | Detail |
|---|---|
| Purpose | Copy the workspace to `--out` and inject one named fault into the copy. `demo_workspace` is never modified |
| Usage | `plant.py <fault> --out <dir>`, or `plant.py --list` |
| Options | `--workspace <dir>` (the source to copy); `--out <dir>` (must not exist or be empty, and must lie outside the source); `--list` |
| Exit 2 | Unknown fault; `--out` not empty or inside the workspace; missing fault or `--out` (`fault and --out are required (or use --list)`) |
| Changes anything? | Writes only the `--out` copy |

| Fault | What it does | Caught by |
|---|---|---|
| `drift` | Edit a mirror file by hand | `check_mirror.py` |
| `copy-drift` | Edit a project config copy by hand | `check_project_copies.py` |
| `leak` | Put a UUID and a ticket-like id in a tracked doc | `check_privacy.py` |
| `leak-value` | Put a document value in a tracked doc | `check_privacy.py` |
| `stale-doc` | Set an old `last_reviewed` date | `check_docs.py` |
| `dead-ref` | Point a doc at a file that does not exist | `check_docs.py` |
| `unregistered-folder` | Add a top-level folder with no map entry | `check_workspace_map.py` |
| `missing-owner` | Blank the owner of a map entry | `check_workspace_map.py` |
| `stale-map-date` | Set an old `last_verified` date on a map entry | `check_workspace_map.py` |
| `ignored-but-tracked` | Stop ignoring the case folders | `check_workspace_map.py` and `check_privacy.py` |

### `tools/capture_expected.py`

| Item | Detail |
|---|---|
| Purpose | Regenerate `EXPECTED_OUTPUT.md` by running every demo command |
| Options | `--check`: do not write; exit `1` if `EXPECTED_OUTPUT.md` is out of date and print `PASS` when it is current |
| Changes anything? | Without `--check` it rewrites `EXPECTED_OUTPUT.md` inside the demo folder, the only tool that writes there. Run it only after you changed the behavior of a tool on purpose |

### The tests

```
python3 -m unittest discover -s tests -v
```

53 tests, about 15 seconds, exit `0` when all pass. Run on Python 3.12 and 3.14. One test fails when `EXPECTED_OUTPUT.md` is out of date.

---

Related: [[5. One Source of Truth and Drift Checks]] | [[9. Live Demo: The Artifact Map Demo Repo]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
