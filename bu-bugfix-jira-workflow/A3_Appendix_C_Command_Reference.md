# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Reference Example, the 30-Step Workflow]]

> AI reader note: this page lists (1) the production commands that matter for one BU bug-fix ticket (the case tool, the worktree script, the trace, the config backup, the pull-request scripts, the UAT promotion check, the dataset version tool and the field diagnostic probe) and (2) every command of the bugfix workflow demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings (and, for the case tool and the UAT check, the modules behind them); none was run for this page, because they need cloud credentials, a git remote or the private case folders. The demo commands were all run on 2026-11-27 with Python 3.12.4 (SIMULATION data). Placeholders such as `<TICKET>`, `<job-id>`, `<sso-profile>` are deliberate: real values live in the project's `bugfix_profile.json` and in local case files, and are not repeated in this series. Never paste document values, job ids, ticket ids, bucket, table or log-group names or host names from a command's output into chat, tickets or documents.

---

## Conventions

- Paths of production scripts are relative to the workspace root. The ticket scripts live in `ocr_eval_projects/scripts/bugfix/` and run with the project Python, `ocr_eval_mlflow/.venv/bin/python` (`PY` below). Each reads `ocr_eval_projects/projects/<project>/bugfix_profile.json` (environments, single sign-on profile, region, log group, tables, git paths). The default `--project` of the scripts is the main OCR project folder, `vision_document_ocr`.
- Exit codes: `0` success. An uncaught exception ends with a traceback and exit `1`. `argparse` errors (a wrong option or an invalid choice) exit `2`. `SystemExit("text")` exits `1`. Where a script uses another convention, its entry says so.
- Marks that decide whether to run a command:
  - **Read-only**: reads files, git or the cloud and prints. Nothing is written except where the entry says so.
  - **Writes local files**: writes the case folder (`cases/<TICKET>/...`, local only, git-ignored) or a scratch folder under `/tmp`. Scratch files can hold document values; treat them as private.
  - **Writes local git state**: creates or removes a worktree or a branch on this machine. Nothing is pushed.
  - **Writes shared state**: creates or changes something other people see (a pull request). These need the user's approval first and have a dry-run or an explicit confirm.
  - **Calls a model**: spends model budget. The plan comes first.
- Ask before: push, PR create or update, DynamoDB write, deploy, delete, Jira comment or status change, email (Appendix E). No command on this page pushes by itself.
- Commands that read AWS need a valid single sign-on session: `aws sso login --profile <sso-profile> --no-browser`; the user opens the URL. If the session has expired, ask the user to log in and wait; never skip the step silently and never disable certificate verification.
- Do not run the production commands from this series folder or from the demo folder. The demo has its own tools (second half of this page) and never calls a production script.

### Which command, when

| You want to | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Create the case folder and record | `case.py new <TICKET> ...` | Writes local files | Assistant |
| Know the next mandatory step and the tracker status the case allows | `case.py next <TICKET>` | Read-only | Assistant, at the start of every session |
| Mark a step, write the plan, record a decision | `case.py step`, `plan`, `decide` | Writes the local case record | Assistant |
| Check every case | `case.py validate` | Read-only | Assistant, before ending a session; the hooks repeat it |
| Give the ticket its own branch and checkout | `service_worktree.py add --ticket <TICKET>` | Writes local git state | Assistant, step 1 |
| Read one job's trace | `trace_job.py --env E --job ID --ticket T` | Writes local files; reads logs | Assistant, after the user logs in |
| Back up and compare the deployed config | `config_snapshot.py backup`, `diff` | Writes local files; reads the config tables | Assistant |
| Diagnose which reading of a field is wrong | `field_diagnostic_probe.py ...` | Calls a model; writes local files | Assistant, with an approved plan |
| Freeze or version the ground truth | `case.py promote`, `snapshot`, `materialize`; `dataset_version.py ...` | Writes local files | Assistant; `new`, `add-change`, `apply` and `freeze` ask the user |
| Draft or open a pull request | `open_pr.py`, `update_pr.py` | Dry-run by default; `--confirm` writes shared state | Assistant drafts; the user approves |
| Check a develop-to-UAT promotion | `uat_promote_check.py --repo ... --tickets ...` | Read-only (fetches origin) | Assistant |
| Practise all of the above on invented data | `tools/case.py`, `tools/run_demo.py` (demo) | Nothing outside the demo work folder | Anyone |

## Production commands

### A. `ocr_eval_projects/scripts/bugfix/case.py`: the case record and its checklist

Purpose: create, update and validate `cases/<TICKET>/case.json`, drive the 30-step checklist, record the plan and decisions, and promote a confirmed BU case into the regression set. Method: [[2. Core Idea: One Ticket, One Folder]], [[3. The Ticket Lifecycle]], [[6. Stopping Repeat Bugs and BU Blame]]. The step ids are in [[Appendix D: Reference Example, the 30-Step Workflow]].

```
PY ocr_eval_projects/scripts/bugfix/case.py [--project <project_id>] <command> [arguments]
```

Every save validates the whole record first. If validation fails, the script raises `CaseError` with the problems joined by `; `, ends with a traceback and exit `1`, and writes nothing. (The demo prints a clean `REFUSED` instead.) Commands that need a case and find none print how to create it and exit `2`.

| Command | What it does | Key options | Changes anything? |
|---|---|---|---|
| `new <TICKET>` | Create the case; prints the path of `case.json`. Refuses an existing case | `--environment` (default `unknown`), `--job-uuid`, `--form`, `--field` | Writes local files |
| `update <TICKET>` | Change fields; `--pr`, `--run`, `--note` append, the rest replace | `--status`, `--root-cause`, `--track`, `--expected-value-status`, `--regression-pack yes\|no`, `--feeding-status`, `--tuned-on yes\|no`, `--environment`, `--job-uuid`, `--form`, `--field`, `--pr`, `--run`, `--note`, `--config-before`, `--config-after`, `--retest-status` | Writes local files |
| `show <TICKET>` | Print the whole `case.json` | none | Read-only |
| `list` | One line per case: ticket, status, environment, root cause, form, field, PR count, regression pack | none | Read-only |
| `validate` | Check every case and the links between cases and ground-truth ledgers; prints `[<TICKET>] <problem>` lines, then `PASS` or `FAIL` | none | Read-only |
| `next <TICKET>` | Print the checklist, recorded decisions, the Jira line and `NEXT: <step>` with a `how:` line | none | Read-only |
| `checklist <TICKET>` | Same output; `--init` adds a checklist to a legacy case | `--init` | `--init` writes local files |
| `step <TICKET> <step_id> <pending\|done\|skipped\|n_a>` | Mark a step; the date is recorded | `--reason` (needed for `skipped` and `n_a`), `--evidence` (run id, job id, commit or path; never a document value) | Writes local files |
| `plan <TICKET>` | Write or approve the plan; fields are merged | `--variants`, `--documents`, `--repeats N`, `--gates`, `--approver`, `--approved-by`, `--dataset-version <dataset>:<version>` | Writes local files |
| `decide <TICKET> <key>` | Record a decision; the same key replaces the earlier one | `--question`, `--choice`, `--decided-by user\|default\|bu\|owner` (all required) | Writes local files |
| `gt-update <TICKET>` | Link a case to a change in a dataset ledger (checked against the ledger) | `--dataset`, `--version`, `--change-id` (all required) | Writes local files |
| `promote <TICKET>` | Copy a BU-confirmed or owner-confirmed case (document and one-row ground truth) into the BU regression folder next to the frozen dataset and record it on the case | `--input`, `--ground-truth` (both required), `--tuned-on`, `--fields a,b`, `--additional-document` | Writes local files (private data) |
| `snapshot <form>` | Freeze the promoted cases of a form into a manifest `snapshots/<YYYYMMDD>.json` (references and hashes, no data); an unchanged case set reuses the newest snapshot and writes nothing | none | Writes local files |
| `materialize <snapshot>` | Build a runner input root from a snapshot, hash-verified; prints a JSON summary | `--out` (required), `--exclude-tuned-on` | Writes local files |
| `cls-promote`, `cls-adopt`, `cls-verify` | The same idea for the classification dataset: add a confirmed document, tag one already there, or check every label has its file and hash | `cls-promote`: `--input`, `--class-code`, `--internal-code`, `--tuned-on`, `--additional-document`; `cls-adopt`: `--file`, `--internal-code`, `--tuned-on` | `cls-verify` is read-only; the others write local files |

Allowed values (read from the code at the time of writing): statuses `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`; root causes `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`; tracks `accuracy`, `contract`, `defect`; confirmation levels `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed`; feeding statuses `not_candidate`, `candidate`, `added`, `rejected`; step statuses `pending`, `done`, `skipped`, `n_a`; deciders `user`, `default`, `bu`, `owner`.

Behaviour worth knowing:
- `next` and every command that prints the checklist end with `JIRA: status gate ...` and the allowed order `REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done`. The tool proposes only two statuses itself: `Dev Test` (after `p4_dev`, `p4_dev_test` and `p5_jira`) and `Dev Done` (after `p7_uat_test` and `p8_dev_done`). `In Progress` is proposed by the agent's text after `p0_jira`. Changing Jira needs the user's approval.
- `plan --dataset-version`: pinning an older frozen version with no recorded `dataset_version` decision is refused by the save. Once a decision exists the plan is saved and a `WARNING` names the newer version.
- `plan --approved-by` prints `plan approved; also run: case.py step <T> p1_approval done`. The approval step is marked separately.
- `promote`, `cls-promote` and `cls-adopt` refuse a case whose confirmation level is not `bu_confirmed` or `owner_confirmed`. `promote` also refuses a case with no form, a duplicate document and an already confirmed field.
- Exit codes: `0` ok or `PASS`; `1` `validate` found problems, `gt-update` rejected the link (prints `[ERROR] ...`), or an uncaught `CaseError` or `ValueError`; `2` the case does not exist, or an argparse error.

### B. `ocr_eval_projects/scripts/bugfix/service_worktree.py`: one worktree per ticket

Purpose: give each ticket its own checkout of the service repository so that the main checkout stays on the base branch and parallel sessions never switch each other's branch. This is step `p0_git`. Method: [[3. The Ticket Lifecycle]], [[7. Architecture in Four Boxes]].

```
PY ocr_eval_projects/scripts/bugfix/service_worktree.py <add|remove|show> --ticket <TICKET> [--topic <word>] [--base origin/develop] [--project <project_id>]
```

| Command | What it does |
|---|---|
| `add` | Fetch origin (`--prune`), then create the worktree `OCR_AWS/_worktrees/<ticket-lowercase>` on branch `fix/<ticket-lowercase>[-<topic>]` from the freshly fetched base (never from a local branch); reuse an existing branch of that ticket if one exists; link the main checkout's `.venv` and `.env` into the worktree; print a JSON summary (`worktree`, `branch`, `base`, `base_sha`) |
| `remove` | Unlink those two links, then `git worktree remove` (no force) |
| `show` | `git worktree list` |

Changes anything? Writes local git state (a worktree and a branch, never pushed). Never uses `--force`. If the worktree folder already exists it stops with a message to reuse it or ask before removing. A git failure stops with `SystemExit` and exit `1`. A branch can be checked out in one worktree only, which also blocks two sessions on one ticket. The service repository itself must be clean first (the agent checks it, then `fetch`, `switch develop`, `pull --ff-only`).

### C. `ocr_eval_projects/scripts/bugfix/trace_job.py`: one job's trace

Purpose: read the log events that contain one job id, save them into the case evidence folder and print counts of six markers; with `--result` also read the stored result from the job table. Detail and reading guide: package "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" (plain text, a separate presentation).

```
PY ocr_eval_projects/scripts/bugfix/trace_job.py --env <dev|uat|prod> --job <job-id> --ticket <TICKET> [--result] [--label <name>] [--days N] [--project <project_id>]
```

- Options: `--env`, `--job`, `--ticket` are required; `--days` is a search window, default `30`; `--label` suffixes the events file; `--result` also saves the full stored result to a scratch folder under `/tmp` (outside git; holds document values; only counts are printed).
- Changes anything? Writes local files; reads logs (and one job-table item with `--result`). Never writes to the cloud.
- Exit codes: `0` events found; `2` none found (it prints a `[NOT FOUND]` line and suggests another environment); an expired session or an unknown profile ends with a traceback and exit `1`.

### D. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff of the deployed config

Purpose: take a read-only backup of the deployed profile and feature-config items that match a filter, and compare two backups by item key (added, removed and changed keys, never values). Used before and after a config push (steps `p0_config`, `p4_dev`, `p7_uat`). Detail: package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" (plain text).

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env <dev|uat|prod> --ticket <TICKET> --filter <text> [--label before]
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left-folder> <right-folder>
```

- `backup` scans both config tables, keeps items whose JSON contains `--filter`, writes `config_<label>_<env>_<timestamp>/` into the case evidence folder and prints one line per table. Default `--label` is `before`. Changes anything? Writes local files; reads the config tables.
- `diff` reads two local folders and prints a JSON summary. Read-only. Exit `0` when nothing differs, `1` when something does.

### E. `open_pr.py` and `update_pr.py`: pull requests (dry-run by default)

Purpose: create or update an Azure DevOps pull request. Both print a `[DRY-RUN]` line (the target, the description length against the 4000-character limit) and stop unless `--confirm` is given. Creating or updating needs the user's explicit approval first (Appendix E). The credential comes from the stored git credential and is never printed.

```
PY ocr_eval_projects/scripts/bugfix/open_pr.py --repo <local clone> --source <branch> [--target <branch>] --title "<text>" --description-file <file> [--confirm] [--project <project_id>]
PY ocr_eval_projects/scripts/bugfix/update_pr.py --repo <local clone> --pr-id <n> [--title "<text>"] [--description-file <file>] [--comment-file <file>] [--close-thread <n> ... --close-note "<text>"] [--confirm]
```

| Option | Meaning |
|---|---|
| `--repo` | Local clone whose `origin` is the pull-request host (required) |
| `--source`, `--target` | Branches; `--target` defaults to the project's configured target branch (`open_pr.py` only) |
| `--description-file` | The description, kept to 4000 characters; `update_pr.py` also refuses a description that fails its checks |
| `--comment-file`, `--close-thread`, `--close-note` | `update_pr.py` only: post a comment thread, or reply to and close a thread (`--close-thread` repeats and needs `--close-note`) |
| `--confirm` | Really create or update. Without it nothing is sent |

Changes anything? Dry-run: nothing. With `--confirm`: writes shared state (a pull request). `open_pr.py` prints `created PR <id>` after a confirmed create. `update_pr.py` needs at least one of `--title`, `--description-file`, `--comment-file`, `--close-thread` (otherwise exit `2`).

### F. `ocr_eval_projects/scripts/bugfix/uat_promote_check.py`: can develop be promoted to UAT?

Purpose: before the develop-to-UAT pull request (step `p7_uat`, "step 7a"), report whether UAT can be fast-forwarded to develop without rewriting any commit, which tickets the promotion would carry, and a verdict. It fetches origin and never pushes or calls the pull-request host. Method: [[3. The Ticket Lifecycle]]; release side: package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" (plain text).

```
PY ocr_eval_projects/scripts/bugfix/uat_promote_check.py --repo OCR_AWS/vision-document-ocr-service --tickets <TICKET[,TICKET...]> [--source origin/develop] [--target origin/uat] [--no-fetch] [--write-description <file>]
```

Prints the two commits, the number of commits only on the target (must be 0), the commits promoted (commits of tickets you did not list are flagged `[other ticket]`), the content difference and a verdict line.

| Verdict | Meaning | What to do | Exit |
|---|---|---|---|
| `SAFE` | The target is an ancestor of the source and every promoted commit belongs to the listed tickets | The pull request can be completed with Rebase and fast-forward: no commit is rewritten, no merge commit is added | 0 |
| `REVIEW` | Still fast-forwardable, but commits of other tickets would go to UAT too | List them and ask the user to accept or wait; do not create the pull request before the answer | 0 |
| `BLOCKED` | The target has commits the source lacks | Do not offer Rebase and fast-forward; the owner of those commits and the user review the diff, or a merge without fast-forward is chosen knowingly | 1 |
| `NOTHING` | The target already contains the source | Go on to the config push step | 1 |

`--write-description` writes a pull-request description (kept under 4000 characters) with the check result, to be passed to `open_pr.py`. Freeze rule (from the agent text): while a develop-to-UAT pull request or a back-merge pull request waits for approval, no other pull request may complete into `develop` or `uat`; afterwards `origin/develop` and `origin/uat` must show the same hash. Changes anything? Read-only (it fetches origin; it writes a file only with `--write-description`).

### G. `ocr_eval_mlflow/scripts/datasets/dataset_version.py`: versioned ground truth

Purpose: change a frozen ground-truth dataset only through a new draft version with a ledger (`lineage.json`), then verify and freeze it. Method: [[6. Stopping Repeat Bugs and BU Blame]]; ground-truth governance in depth: package "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" (plain text).

```
PY ocr_eval_mlflow/scripts/datasets/dataset_version.py <command> --dataset-dir <datasets>/<family>/<country>/<dataset> [options]
```

| Command | What it does | Options |
|---|---|---|
| `new` | Create a draft child version | `--from <parent>`, `--to <new>` |
| `add-change` | Record one change; the decision is read from the ticket's case (it must be decided by the user) | `--version`, `--ticket`, `--trigger bu_rule\|gt_error\|schema_change\|policy_change`, `--decision-key`, `--field`, `--op set_if_blank\|replace_exact\|drop_column\|add_column\|fill_from_file\|replace_from_file\|keep_documents`, `--expect-changed N`, `--confirmation-kind bu\|owner_rule\|pipeline_probe`, `--confirmation-ref`, `--reason`; and, depending on the op, `--value`, `--from-value`, `--to-value`, `--label`, `--source` |
| `apply` | Rebuild ground truth and manifest from the parent plus the changes | `--version` |
| `verify` | Check one version or all | `--version` or `--all` |
| `freeze` | Make a version final | `--version`, `--approved-by <name>` |
| `list`, `log` | Versions with status, parent and tickets; or the changelog rendered from the ledgers | none |

All commands also take `--cases-root` (default: the projects folder of the case tool). Changes anything? `new`, `add-change`, `apply` and `freeze` write local files and each asks the user first; `freeze` only when every record is confirmed by BU or by an owner rule, otherwise the version stays a draft. `verify`, `list` and `log` are read-only. Exit codes: `0` ok; `1` a ledger error (printed as `[ERROR] ...`) or `verify` found a `[FAIL]`; `2` `verify` without `--version` or `--all`.

### H. `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`: which reading of a field is wrong?

Purpose: the diagnostic of the escalation loop (chapter 5). It adds a diagnostic text field to an in-memory copy of the bundled profile (the profile file is never edited), calls the segmented extraction service many times per image in two interleaved arms (control and diagnostic), and reports masked results. Method and audit notes: `ocr_eval_mlflow/docs/field-diagnostic-probe.md`.

```
cd OCR_AWS/_worktrees/<ticket-lowercase>
./.venv/bin/python ../../../ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py --tag <tag> --profile-id <profile_id> --target <field> --image <doc> [--image <doc> ...] [--gt-csv <csv> ...] [--repeats 8] [--arms both|control|diagnostic] [--hint-file <file>] [--segment-id <id> ...] [--out-dir <dir>] [--country jp] [--channel batch] [--allow-small-n]
```

- Run it with the service's own virtual environment and the working folder set to the service checkout under test (the ticket worktree).
- `--tag`, `--profile-id`, `--target` and at least one `--image` are required. `--repeats` defaults to the minimum of 8 per arm; fewer needs `--allow-small-n`, which is for a wiring check only (do not quote the result).
- Raw values and the model's explanations go to `raw.txt` in `--out-dir` (default under the runtime folder in the home directory, outside the workspace repository). The terminal and `summary.json` hold no document values.
- Changes anything? Calls a model (cost) and writes local files. Plan the run (documents, repeats, budget) and get the plan approved first. The escalation loop runs at most three rounds per field, with the user told at the start of each round (agent text).

### I. Other scripts of the bug-fix folder (verified by reading their parsers)

| Script | Purpose | Options | Changes anything? |
|---|---|---|---|
| `ekyc_model_check.py` | Which model did the PH service use in a time window | `--env dev\|uat`, `--expected-model` (required), `--since-minutes`, `--start-ms`, `--end-ms`, `--ticket`, `--label` | Read-only (evidence files only with `--ticket`) |
| `appconfig_snapshot.py` | Snapshot of the deployed PH app configuration | `--env dev`, `--ticket` and `--label` (required), `--version` | Writes local files |
| `ticket_runs_summary.py` | Aggregates of the experiment-tracking runs tagged with one ticket, through the tracking client (never open the tracking database file directly) | `--ticket` (has a default: always pass yours), `--tracking-uri`, `--out` (required) | Writes the file named by `--out` |
| `list_contract_compare.py` | Compare a list-valued API field between a baseline and a candidate checkout; aggregates only | `--runs-dir`, `--gt`, `--out-dir` (required), `--field` | Writes local files |

### J. The checks that run before a commit or the end of a session

The pre-commit hook (installed by `ocr_eval_projects/scripts/install_git_hooks.sh`) and the Stop hook of the agent run `case.py validate`; the Stop hook also runs the documentation check, and the commands of the other health checks (`check_docs.py`, `check_workspace_map.py`, `sync_project_config.py`) are listed in `docs/maintenance.md`. Never bypass the hook without the user's approval. The hook categories are in [[Appendix E: Decision and Approval Rules]].

## Demo commands (SIMULATION)

The demo folder `bugfix_workflow_demo/` (Appendix H) has its own tools. Everything below was run on 2026-11-27 with Python 3.12.4. All data is invented. Run from the demo folder.

```
python3 -B tools/case.py [--project <project_id>] [--workflow <file>] <command> [arguments]
python3 -B tools/run_demo.py [--workflow <file>] <tour>
python3 -B tools/capture_expected.py [--check]
python3 -B tools/check_parity.py [--real-root <workspace root>]
python3 -B -m unittest discover -s tests
```

Environment variables (all optional): `DEMO_WORK` (a folder; cases go to `<DEMO_WORK>/<project>/cases/` instead of `projects/<project>/cases/`; the tests and the capture tool use it so they leave no case behind), `CASE_WORKFLOW` (a workflow file; `--workflow` sets it), `DEMO_TODAY` (a date instead of the fixed toy date 2000-01-01), `DEMO_LEDGER_ROOT` (where the dataset ledgers are read from). Put `--workflow` before the command.

### Where it reads and writes

| Item | Location |
|---|---|
| Workflow definition | `workflow.json` (30 steps, 9 phases) or the file chosen with `--workflow` (for example `workflows/generic_10_steps.json`, 10 steps) |
| Project settings | `projects/<project>/project.json` (must hold the tracker key, here `TKT`) |
| A case | `projects/<project>/cases/<TICKET>/case.json` (git-ignored), or under `DEMO_WORK` |
| Dataset ledgers | `datasets/<dataset>/versions/<version>/lineage.json` (five synthetic files) |

### Exit codes (all demo tools)

| Code | Meaning |
|---|---|
| 0 | Success; `validate` printed `PASS`; `scenarios` all as expected |
| 1 | A rule refused the change and nothing was written (`REFUSED`), or `validate` found problems (`FAIL`), or `scenarios` had a row that differs, or `check_parity.py` found a difference, or `capture_expected.py --check` found the file out of date |
| 2 | Bad usage (an invalid choice, no command), an unknown case or project, or a broken workflow file (`workflow error: ...`) |
| 3 | `check_parity.py` only: the real files were not found, so the check was skipped |

### `case.py` commands

| Command | Arguments and options | What it prints | Writes |
|---|---|---|---|
| `new <TICKET>` | `--environment` (default `unknown`), `--reference-id`, `--component`, `--item` | `<TICKET>/case.json created`; refuses an existing case and a ticket that does not start with the tracker key | the case |
| `update <TICKET>` | `--status`, `--root-cause`, `--track`, `--expected-value-status`, `--regression-pack yes\|no`, `--feeding-status`, `--environment`, `--reference-id`, `--component`, `--item`, `--pr`, `--run`, `--note` (the last three append) | `<TICKET>/case.json updated` | the case |
| `show <TICKET>` | none | The whole `case.json` | nothing |
| `list` | none | One line per case: ticket, status, environment, root cause, labels, PR count, regression flag. It does not validate | nothing |
| `validate` | none | `[<TICKET>] <problem>` lines, then `PASS` or `FAIL` | nothing |
| `next <TICKET>` | none | The header, one line per step, recorded decisions, the tracker gate line, the allowed tracker sequence and `NEXT: <step> - <title>` with a `how:` line (and `STOP: ask the user for approval first` when the step needs approval) | nothing |
| `checklist <TICKET>` | `--init` | The same output; for a legacy case without a checklist it says so, and `--init` adds one | with `--init` |
| `step <TICKET> <step_id> <pending\|done\|skipped\|n_a>` | `--reason` (needed for `skipped`, `n_a`), `--evidence` | The checklist again, or `REFUSED` | the case |
| `plan <TICKET>` | `--variants`, `--documents`, `--repeats N`, `--gates`, `--approver`, `--approved-by`, `--dataset-version <dataset>:<version>` | The checklist again; with `--approved-by` first a line `plan approved; also run: case.py step <T> <approval step> done`; with a pin that has a newer frozen version and a recorded decision, a `WARNING` line | the case |
| `decide <TICKET> <key>` | `--question`, `--choice`, `--decided-by user\|default\|bu\|owner` (all required) | The checklist again, with `decision <key>: <choice> (by <who>)` | the case |

Allowed values (from the active workflow): statuses `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`; tracks `accuracy`, `contract`, `defect` (the generic workflow has `bug`, `change`); the 10 root causes; confirmation levels `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed`; feeding statuses `not_candidate`, `candidate`, `added`, `rejected`. The 30 step ids are in Appendix D; `case.py step --help` lists them.

### `run_demo.py` tours

| Tour | What it shows | Exit |
|---|---|---|
| `workflow` | The loaded workflow: phases, steps, approval flags, the steps marked "later", tracks, statuses, root causes, the tracker sequence and gates | 0 |
| `rules` | The 26 classes of message a save can refuse (the last stands for one class per pair in `done_requires`), and the advisory gaps | 0 |
| `scenarios` | 46 one-change scenarios and the classes that fire; ends with `46 scenarios, 0 not as expected` | 0, or 1 when a row differs |
| `datasets` | The five synthetic dataset ledgers and what pinning each version does with no decision recorded | 0 |
| `legacy [<TICKET>] [--project <id>]` | Writes a legacy case (no checklist) into the work folder, to try `case.py checklist --init` | 0 |
| `walkthrough` | One contract ticket from intake to a refused close, in a temporary folder (nothing is left behind) | 0 |

### Other demo commands

| Command | What it does | Exit |
|---|---|---|
| `capture_expected.py` | Runs every documented command against a fresh temporary work folder and rewrites `EXPECTED_OUTPUT.md` (prints `wrote EXPECTED_OUTPUT.md (N commands)`) | 0 |
| `capture_expected.py --check` | Writes nothing; prints `EXPECTED_OUTPUT.md is up to date` or `... is out of date; run: ...` | 0, or 1 when out of date |
| `check_parity.py [--real-root <root>]` | Loads the real checklist modules read-only and in process, compares them with the demo on synthetic records (Appendix H), prints `PARITY: all agree` or the differences | 0, 1 or 3 |
| `python3 -B -m unittest discover -s tests` | The suite of 115 tests (deterministic; it uses a temporary work folder) | 0 |

### What the demo checks on every save

Each class has a name that the scenarios use. Messages are the demo's own words.

| Level | Class | Message idea |
|---|---|---|
| plan | `pin_malformed`, `pin_newer_exists` | `dataset_version must look like <dataset>:<version>`; `plan pins ... but newer frozen version(s) exist: ...` |
| record | `schema`, `missing_field`, `ticket_prefix` | wrong schema; a required field missing; `ticket does not start with jira_project key` |
| record | `expected_status`, `feeding_status`, `root_cause`, `case_status` | a value outside the allowed list |
| record | `feeding_unconfirmed`, `regression_unconfirmed` | `only BU-confirmed or owner-confirmed ground truth can become a dataset candidate`; the same for the regression pack |
| record | `artifact_in_git`, `artifact_hash` | evidence files must stay out of git; every artifact carries a SHA-256 |
| checklist | `track`, `decision`, `unknown_step`, `step_status`, `needs_reason` | invalid value; `decision <key> needs a choice ...`; `<step>: skipped needs a reason` |
| checklist | `runs_no_plan`, `plan_empty`, `approval_no_approver` | runs before any plan; `p1_plan done but plan is empty`; `p1_approval done but plan.approved_by is missing` |
| checklist | `contract_no_decisions` | `contract track: p1_decisions done but no decisions recorded` |
| checklist | `late_early_pending`, `pr_no_draft`, `closed_pending` | `status <s> but intake/plan steps still pending: ...`; `PR recorded but p3_pr_draft is pending`; `closed case with pending steps: ...` |
| checklist | `requires:<a>><b>` | `p4_dev_test done but p4_dev is not done`; the same for `p7_uat_test` after `p7_uat`, `p8_dev_done` after `p7_uat_test`, `p8_notify` after `p8_dev_done` |

The last block of rules is configured by the `rules` section of the workflow file (Appendix H, "Change the workflow").

### Small oddities of the demo

- `update --help` says `owner_confirmed` "needs a recorded decision", but the tool does not enforce it: `rules` lists it among the advisory gaps and the scenario "dataset candidate, level owner_confirmed (passes)" shows it passing. Treat the help text as advice.
- The docstring of `run_demo.py` says exit `1` when a scripted step does not behave as the story says; the `walkthrough` tour returns `0` whatever the steps do (read in the code, not tested with a failing step).
- `new` prints a short `<TICKET>/case.json created`; the real script prints the full path.
- A refused save prints `REFUSED: nothing was written` and exits `1`; the real script ends with a `CaseError` traceback and exit `1`.
- `list` and `show` do not validate. A hand-edited record is found only by `validate` or by the next save of that case.
- The demo has no `promote`, `snapshot`, `materialize`, `gt-update` or `cls-*` command (Appendix H lists what is mirrored).
- The dates written into a case are the fixed toy date, so two runs write the same bytes.

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Appendix E: Decision and Approval Rules]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Reference Example, the 30-Step Workflow]]
