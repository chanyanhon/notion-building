# Appendix D: Artifact Catalogue Table

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Change and Approval Rules]]

> AI reader note: this is the full reference table for "where does this artifact live, is it in git, who owns it and what checks it". Prefer it over memory when you answer a placement or ownership question. Path patterns use angle brackets for placeholders. The Git column says `tracked` (in the workspace repository), `local` (git-ignored, on this machine only), `external` (another repository, or outside the repository) or `mixed` (part tracked, part local). Where the tracked state could not be confirmed, the row says "Uncertain". The authority is the `.gitignore` files plus `docs/local-data-map.md`; if this table disagrees with them, they win and the table is out of date. The summary version with explanations is [[4. The Artifact Catalogue]].

---

## How this table was checked

On 2026-11-26 the rows were compared with the root `.gitignore` and the nested `.gitignore` files of the three packages, with `docs/local-data-map.md` and with `.github/workspace-map.json`. For representative paths, `git check-ignore -v <path>` and `git ls-files <folder>` were run. Not every path of every folder was tested, so a row is "verified" for the pattern, not for every file below it. Rows that depend on a rule that could not be confirmed carry the word "Uncertain".

Reading the columns:

| Column | Meaning |
|---|---|
| Artifact | What it is, in plain words |
| Home | The path pattern of the original |
| Git | tracked, local, external or mixed (see above) |
| Owner | The role whose approval a change needs |
| Versioning or freezing | How it changes over time: living (edited, re-dated), frozen (successor instead of edit), append-only, disposable |
| Checker | The command or test that detects a wrong, stale or leaked copy. "None" means a known gap |
| Notes | Gotchas, scope limits, uncertainty |

Owner roles used: Service owner (the team that owns a service repository), Experiment package owner (owner of `ocr_eval_mlflow`), Workspace maintainer (owner of docs, rules, map, checkers), Project (the project's engineers), Engineer on the ticket, Release owner, Each engineer.

## Group 1: Code and tests

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Service code and tests | `OCR_AWS/vision-document-ocr-service/`, `OCR_AWS/ekyc_id_card_ocr/` | external (own repositories) | Service owner | Living, by pull request from `fix/` or `feat/` branches | The service's own tests and review | The identity-card repository serves two markets and is never edited without its own owner. `OCR_AWS/` is git-ignored by the workspace repository |
| Ticket worktrees of the service repository | `OCR_AWS/_worktrees/<ticket-lower>/` | external | Engineer on the ticket | Disposable after the pull request is merged | `service_worktree.py show`; `remove` refuses a dirty worktree | Created with `service_worktree.py add`. Cleanup is manual |
| Experiment package code and tests | `ocr_eval_mlflow/{src,scripts,tests}/` | tracked | Experiment package owner | Living | Its test suite | Run tests with no cloud profile exported |
| Project package code and checkers | `ocr_eval_projects/{src,scripts,tests}/` | tracked | Workspace maintainer | Living | Its test suite | Holds `check_docs.py`, `check_workspace_map.py`, `sync_project_config.py`, `case.py` |
| Analysis package code and tests | `ocr_eval_workbench/{src,scripts,tests,dashboard}/` | tracked | Workspace maintainer | Living | Its test suite | No config of its own; generated output goes to the runtime folder |
| Script catalogue | `docs/guide/scripts-catalog.md` | tracked | Workspace maintainer | Regenerated | `build_scripts_catalog.py` regenerates it | Regenerate after a script is added, moved or removed |
| Git hook source | `ocr_eval_projects/scripts/hooks/pre-commit` | tracked | Workspace maintainer | Living | `install_git_hooks.sh` copies it | The installed copy sits in the git directory and is not versioned there |
| Agent hook script | `ocr_eval_projects/scripts/hooks/agent_hooks.py` | tracked | Workspace maintainer | Living | `check_agents` (inside `check_docs.py`) confirms that hook scripts named by agents exist | Edits to this folder ask for approval inside an agent session |
| Old standalone CI workflows | `ocr_eval_mlflow/.github/`, `ocr_eval_workbench/.github/` | tracked | Workspace maintainer | Legacy, inactive | None | The map marks them legacy. The workspace has no active CI gate |

## Group 2: Configuration

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Original profiles | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/bundled_profiles/` | external | Service owner | Living, by pull request | Service tests and review | The original. About two dozen files at the time of writing |
| Original feature configs | `.../app/pipeline/resources/feature_configs/` | external | Service owner | Living, by pull request | Service tests and review | File names contain `#` and `*` characters, which once broke a rebase |
| Byte mirror of the originals | `ocr_eval_mlflow/config/{bundled_profiles,feature_configs}/` | tracked | Copy of the service owner's files | Living (re-synced) | `sync_ocr_aws_config_mirror.py --check`; `tests/test_ocr_aws_config_mirror.py` | Never edited by hand. The test needs `OCR_AWS/` checked out inside the workspace |
| Editable evaluation config | `ocr_eval_mlflow/config/{forms,policies,bundles}/` | tracked | Experiment package owner | Living | The test suite; project copy check | The only editable owner of evaluation config |
| Handoff policy | `ocr_eval_mlflow/config/handoff/` | tracked | Experiment package owner | Living | The test suite | Not the same thing as a ticket handoff note |
| Project config copies | `ocr_eval_projects/projects/<project>/config/{forms,policies,bundles}/` | tracked | Copy of the experiment owner's files | Living (re-synced) | `sync_project_config.py` | Copy pairs are defined for one project in code. Uncertain: a PASS does not speak for the other project |
| Profile registry | `ocr_eval_projects/projects/<project>/config/workbench/profile_registry.json` | tracked | Project | Living | `registry_drift` inside `sync_project_config.py` | Records bundle path, hash, profile id and form name |
| Project definition | `ocr_eval_projects/projects/<project>/project.json` | tracked | Project | Living | The package tests | One folder per project |
| Runtime table (cloud copy of config) | The service's configuration tables in the cloud | external | Service owner | Updated by an approved push script | A read-back diff after the push | Pushes are run by the user, from a clean checkout after merge. The production push and rollback scripts are never run by an agent |

## Group 3: Datasets and ground truth

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Version ledger | `ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/lineage.json` | tracked | Experiment package owner | Frozen when its status is frozen | `dataset_version.py verify --all --dataset-dir <dir>` | Only new versions made with `dataset_version.py`. Older versions without a ledger are legacy and read-only |
| Version manifest | `.../versions/<version>/mlflow_dataset_manifest.json` (also `release_manifest.json` in the PH versions) | tracked | Experiment package owner | Frozen with the version | Hashes verified by the dataset tool | Uncertain: older versions use other manifest file names (for example `dataset_manifest.json`, `source_manifest.json`) |
| Inputs of a version | `.../versions/<version>/input/` | local | Experiment package owner | Frozen with the version | Hashes in the manifest | Ignored by the `input/` rule |
| Ground-truth values | `.../versions/<version>/ground_truth/` (sources in `ground_truth/sources/`) | local | Experiment package owner | Frozen with the version; changes only via recorded operations | The ledger holds operation, source description, row count and hash | Values never leave the ignored folder |
| Predictions, raw pages, selected inputs, archives | `.../predictions/`, `raw_pages/`, `selected_inputs/`, `archive/` | local | Experiment package owner | Disposable or frozen with its release | None | Ignored by name |
| Spreadsheets and CSV files under datasets | `ocr_eval_mlflow/datasets/**/*.csv`, `*.xlsx`, `*.zip` | local | Experiment package owner | Per file | None | Ignored by kind. Templates under `datasets/_templates/` are re-included |
| BU-reported cases (inputs, partial ground truth) | `.../<dataset>/bu_reported_cases/<case>/` | mixed: `case_ref.json` tracked, other files local | Experiment package owner | Frozen once promoted | Snapshot hashes when materialized | Uncertain: other file types in the folder are hidden only by kind rules (images, PDF, CSV) |
| BU case snapshots | `.../bu_reported_cases/snapshots/<date>.json` | tracked | Experiment package owner | Frozen | Hash verification when materialized | A changed expectation is a new snapshot |
| Synthetic test cases | `.../<dataset>/synthetic_cases/<name>/` | tracked | Experiment package owner | Living | None | A README and a manifest. Contains no customer data by design |
| Discovered cases | `ocr_eval_mlflow/datasets/**/discovered_cases/` | local | Experiment package owner | Disposable | None | Job ids of discovered cases |
| Superseded raw release manifest | `.../versions/full_raw_*/release_manifest.json` | local | Experiment package owner | History only | None | Lists customer file names with hashes, so it is ignored by an explicit rule |
| Official release manifests | `ocr_eval_mlflow/dataset_registry/<family>/<release>/` | tracked | Experiment package owner | Frozen | Content comparison in `sync_project_config.py` | Manifest, changelog and selection capacity files |
| Dataset templates and intake guide | `ocr_eval_mlflow/datasets/_templates/` | tracked | Experiment package owner | Living | None | Explains the ignored dataset folders |
| Field catalogue and review register | `ocr_eval_workbench/reviews/` | tracked | Workspace maintainer | Living | None | CSV files with no document values |

## Group 4: Runs, reports and evidence outside the repository

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Experiment-tracking store and artifacts | `~/ocr_runtime/<project_id>/mlflow/` | external | Whoever ran the experiment | Append-only records | The tracking client or viewer | Never open the SQLite file directly. Database files are also ignored by pattern |
| Run outputs, caches, catalogs, exports, reports, snapshots | `~/ocr_runtime/<project_id>/{runs,cache,catalog,exports,reports,snapshots}/` | external | Analysis layer | Snapshots frozen; the rest regenerated | Snapshot hashes | Set `OCR_EVAL_PROJECT_ID` before runs |
| Per-ticket run scratch and probe outputs | `~/ocr_runtime/<project_id>/<ticket-lower>*`, `~/ocr_runtime/diagnostic_probe/` | external | Engineer on the ticket | Disposable after the ticket is closed and numbers are in `evidence/` | None | May hold document values; never publish |
| Release raw results and backups | `~/ocr_runtime/<project_id>/deployments/<release-id>/` | external | Release owner | Kept until the release is closed | None | Holds raw run results |
| Audit-comment build scripts and outputs | `~/ocr_runtime/bu_audit/` | external | Release owner | Disposable | None | The one approved place where values may appear is the audit comment in the tracker, not git |
| Old runtime trees | `~/ocr_runtime/_legacy/` | external | Workspace maintainer | Read-only history | None | The map says to delete after the user confirms |
| Ticket scratch | `/tmp/<ticket>_scratch/` | external, disposable | Engineer on the ticket | Cleaned by the operating system | None | Copy results to `evidence/` first |
| Source documents for project releases | The approved secure mount named by `VISION_DATA_ROOT` | external | Project | Per release | Hashes in release manifests | Location named in `releases/_templates/README.md` |

## Group 5: Cases, knowledge, releases and project data

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Case record | `ocr_eval_projects/projects/<project>/cases/<TICKET>/case.json` | local | Engineer on the ticket | Living during the ticket | `case.py validate` | Contents ignored by `cases/*`. Created by `case.py new` |
| Case handoff | `.../cases/<TICKET>/handoff.md` | local | Engineer on the ticket | Living | `check_handoffs` in `check_docs.py` | Needs `last_reviewed` and live paths |
| Case original document and partial ground truth | `.../cases/<TICKET>/data/` | local | Engineer on the ticket | Frozen once confirmed | The document's name, size and hash are recorded in the case at step `p0_document`; `case.py validate` checks the checklist | Only the original file and `ground_truth_partial.csv` |
| Case evidence | `.../cases/<TICKET>/evidence/` | local | Engineer on the ticket | Living | `case.py validate` | Traces, config backups, drafts |
| Case guide and templates | `.../cases/README.md`, `.../cases/_templates/` | tracked | Workspace maintainer | Living | None | Case skeleton, handoff template, 25 scenario files, evidence templates |
| Knowledge per project and form | `.../knowledge/{project.md,forms/<form>.md}` | local | Project | Living; failed attempts kept | `check_knowledge` (reviewed within 90 days, section 1 present, live paths) | Contents ignored by `knowledge/*`; no README is tracked in this folder |
| Knowledge templates | `docs/templates/knowledge/` | tracked | Workspace maintainer | Living | None | Kept outside `knowledge/` so the knowledge linter does not date-check them |
| Dataset release records | `.../releases/<dataset>/<release>/` | local (templates tracked) | Project | Frozen once released | `sync_project_config.py` compares document ids and hashes with the experiment package's manifest | Ignored by `releases/*`; `releases/_templates/` tracked |
| Deployment (release to production) folders | `.../deployments/<release-id>/` | local (templates tracked) | Release owner | Living until closed | The release agent's hooks and phase checklist | Ignored by `deployments/*/`; `deployments/_templates/` tracked. Holds the pre-deployment report, decision log and approval log |
| Migrations | `ocr_eval_projects/projects/ekyc_id_card_ph/migrations/` | local (README and templates tracked) | Project | Living | Templates; manual | Layout and archive migrations |
| Prompt iteration journals | `.../ekyc_id_card_ph/prompt_iteration/` | local (templates tracked) | Project | Living | Templates; manual | The README is tracked inside `_templates/`, not in the folder itself |
| Project image data | `.../ekyc_id_card_ph/data/` | local (README tracked) | Project | Per category | None | Customer images. Ignored by `data/*`. Uncertain: a stale rule for an older folder name also exists in the package `.gitignore` |

## Group 6: Documentation, rules and agents

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Workspace map | `.github/workspace-map.json` | tracked | Workspace maintainer | Living | `check_workspace_map.py` | Refused when older than 30 days. A person sets the date |
| Shared rules | `.github/copilot-instructions.md` | tracked | Workspace maintainer | Living | Reviewed with the agents | Loaded in every chat. Verify it is not empty after copying (`wc -c`) |
| Custom agents | `.github/agents/*.agent.md` | tracked | Workspace maintainer | Living | `check_agents` (description, pinned model, 250-line cap, live hook scripts and paths) | Three agents at the time of writing. No prompt files and no skill |
| Docs and guides | `docs/*.md`, `docs/guide/*.md` | tracked | Workspace maintainer | Living | `check_docs`: `last_reviewed` within 30 days, live backticked paths | Fix the page, never the checker |
| Local-data map | `docs/local-data-map.md` | tracked | Workspace maintainer | Living | `check_docs` | The index of git-ignored folders |
| Tooling lessons | `docs/lessons.md` | tracked | Workspace maintainer | Living | `check_docs` | A lesson that appears twice moves here |
| Archived notes | `docs/archive/` | mixed. Uncertain | Workspace maintainer | Historical, not maintained | None | At the time of writing 15 files there are tracked, but the unanchored rule `archive/` ignores the folder, so a new file would be ignored. The map says tracked; the local-data map lists it as not part of the repository |
| Package READMEs and legacy docs | `*/README.md`, `ocr_eval_mlflow/docs/` | tracked | Package owner | Legacy docs are unverified | None | The map says to prefer the guide and the map over legacy docs |
| Presentation builders and page sets | `notion/` | local (ignored entirely) | Workspace maintainer | Per package | `build_prompt.py` inside a package | Not part of the workspace repository |

## Group 7: Git state

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| The workspace git directory | `~/git-dirs/ocr-workspace.git`, with a pointer file named `.git` in the workspace root | external | Workspace maintainer | History is never rewritten | `git status` clean at session start | Outside the working folder and outside any synced folder |
| Tags (frozen history) | in the workspace git directory | tracked (in history) | Workspace maintainer | Frozen: never edited | None | About twenty at the time of writing. Created before destructive steps |
| Old history bundles | next to the git directory | external | Workspace maintainer | Frozen | None | Four bundle files at the time of writing. Kept outside the repository after a clean restart of history |
| Installed pre-commit hook | the hooks folder reported by `git rev-parse --git-path hooks` | external | Workspace maintainer | Copied from the source file | `install_git_hooks.sh` | Not versioned there. Install once per clone |
| Remote of the workspace repository | `git remote -v` | external | Workspace maintainer | n/a | None | By rule none unless the user adds one. At the time of writing the local clone shows one named `origin`; pushing needs approval |

## Group 8: Secrets and company identifiers

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Environment files | `.env`, `**/.env`, `.env.*`, `env.dev` | local | Each engineer | Living | `.gitignore` rules | Real files only |
| Environment examples | `ocr_eval_mlflow/.env.example`, `ocr_eval_mlflow/config/env/*.env.example` | tracked | Experiment package owner | Living | None | Variable names and placeholders only |
| Project company identifiers | `ocr_eval_projects/projects/<project>/bugfix_profile.json` | local | Project | Living | Tools and tests read the real file | The tracked `bugfix_profile.example.json` holds `<placeholders>` |
| Internal endpoints | `ocr_eval_mlflow/config/env/endpoints.local.json` | local | Each engineer | Living | Tests use fake values from `tests/conftest.py` | The tracked `endpoints.example.json` shows the shape |
| Audit files with company identifiers | `ocr_eval_mlflow/migration/dev_uat_parity_audit_*.json` | local | Experiment package owner | Frozen evidence | None | Other files in the same folder (baseline and clean-checkout audits) are tracked |
| Editor settings | `.vscode/` | local | Each engineer | Living | None | Ignored by the root `.gitignore` |

## Group 9: Legacy, archive and other

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Frozen backup of the historical evaluation repository | `archive_backup_OCR_eval/` | local | Workspace maintainer | Frozen, read-only evidence | `check_workspace_map.py` (registered as archive, restricted data, ignored) | Never part of a workflow |
| Unrelated personal archive | `archive/` | local | Owner of the archive | n/a | `check_workspace_map.py` | Registered as archive in the map |
| Legacy rules for an older folder name | the `OCR_eval/` lines in the root `.gitignore` | tracked | Workspace maintainer | Legacy | None | Uncertain: the folder no longer exists; the lines are harmless |
| Tracker issues, wiki pages and pull requests | In the tracker, wiki and the service repository's remote | external | The team that owns the project or service | Per system | None | Written only after approval. Values appear only in the approved audit comment |
| Cloud-sync copy of the workspace | Not present: the workspace and its git directory sit outside the synced folder | external | n/a | n/a | n/a | Moved after a sync service wrote old versions over new ones (page 8, Case study 1) |

## Global ignore rules that surprise people

| Rule (root `.gitignore`) | Effect |
|---|---|
| `*.png`, `*.jpg`, `*.jpeg`, `*.pdf` | Any image or PDF anywhere is ignored. A file of this kind that must be tracked needs `git add -f` and an explicit decision |
| `**/exports/`, `**/outputs/`, `**/.runtime/`, `**/.snapshot/`, `*.db`, `*.log` | Generated output and databases are ignored wherever they appear |
| `archive/` (no leading path) | Matches a folder named `archive` at any depth, including `docs/archive/` and dataset `archive/` folders |
| `$PROJECT/`, `ocr_eval_mlflow/$(pwd)/` | Accidental folder names (an unexpanded shell variable and command). The map checker also fails on such names at the workspace root |
| Nested `.gitignore` of `ocr_eval_mlflow` | Repeats several root rules and adds some (for example `inputs/`, `ocr_outputs/`, `pipeline_results/`). The effective rule set is the union of all files |

## Findings that need a decision (not changed by this page)

1. **`docs/archive/`**: tracked and ignored at the same time (see Group 6). Decide whether to keep it tracked and add an exception, or to untrack it, and align the map and the local-data map.
2. **Dataset version file names**: the table above lists the names found in the repository (`lineage.json`, `mlflow_dataset_manifest.json`, `release_manifest.json`). The summary catalogue on page 4 names `manifest.json` for dataset versions; treat the repository as the authority.
3. **Copy checker scope**: the project-copy checker covers the copy pairs of one project; the second project's copies are not compared by it.
4. **No tracked guide in `knowledge/`**: the folder is ignored completely; its templates are in `docs/templates/knowledge/`.

## Key points

1. Look up the artifact by group, then read its Git, Owner and Checker columns before you edit or delete anything.
2. `external` and `local` both mean "not in the workspace repository", but only `external` rows usually have their own history or backup.
3. Frozen rows are never edited; they get successors.
4. A row with "None" in the Checker column is a known gap, not an oversight to fix by adding a script today.
5. When this table and the ignore files disagree, the ignore files win; fix the table and tell the maintainer.

---

Related: [[3. The Four Boxes]] | [[4. The Artifact Catalogue]] | [[7. Privacy by Layout]] | [[Appendix E: Change and Approval Rules]]

Back to [[Home]]
