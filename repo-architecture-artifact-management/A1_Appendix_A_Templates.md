# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a developer asks to register a folder, describe an artifact, write a handoff, set up an ignore rule, start a ticket case, install a hook or decide where a file belongs. Fill every field. Use placeholders and synthetic values only; never put document values, ticket labels, account ids, host names or keys into a template. Templates 1, 6, 7 and 8 are modelled on real files of this workspace; templates 2, 3 and 4 are working formats for your own repository and are not file formats that a checker in this workspace reads. Where a template differs from the production file, the text says so.

---

## 1. Workspace-map entry (JSON)

The map is one JSON file, `.github/workspace-map.json`, schema `ocr-workspace-map/v1`. It has a header (limits and lists) and one entry per folder. A checker (`check_workspace_map.py`) compares it with the real folder tree.

Header, with the keys the checker reads:

```json
{
  "schema": "ocr-workspace-map/v1",
  "last_verified": "<YYYY-MM-DD>",
  "max_age_days": 30,
  "status_values": ["active", "legacy", "runtime", "external", "archive"],
  "git_values": ["tracked", "ignored", "mixed"],
  "ignored_names": [".git", ".DS_Store", "__pycache__", ".pytest_cache", ".venv", ".env", ".gitignore", ".vscode"],
  "no_markdown_at_workspace_root": true,
  "forbidden_name_fragments": ["$", "(pwd)"],
  "registered_repo_roots": ["<top-level folder that is part of the repository>"],
  "extra_listed_roots": ["<folder whose children must also be registered>"],
  "entries": []
}
```

One entry:

```json
{
  "path": "<folder path from the workspace root>",
  "role": "<repo | config | data | code | tests | docs | service | archive | ...>",
  "status": "active",
  "scope": "<shared | jp | ph | none>",
  "data": "<code | config | restricted | none>",
  "git": "<tracked | ignored | mixed>",
  "purpose": "<one or two sentences: what it owns and what it never does>",
  "key_files": ["<path of a file that must exist>"],
  "validation": "<the command that proves this folder is healthy>"
}
```

| Field | Rule |
|---|---|
| `path` | Unique. The folder must exist, or the checker reports "registered but missing" |
| `role`, `status`, `scope`, `data`, `git`, `purpose` | Required. An empty value is reported as missing |
| `status` | One of the values listed in the header |
| `git` | `tracked` (all in the repository), `ignored` (checked with `git check-ignore`; a mismatch fails), `mixed` (some tracked, some ignored) |
| `data` | `restricted` plus `git: tracked` fails: restricted data must never be fully tracked |
| `key_files` | Optional. Each file must exist |
| `validation` | Optional text for humans; the checker does not run it |

Three notes:

- The production entry has **no `owner` field**. Ownership lives in the shared rules (the "Ownership" section of `.github/copilot-instructions.md`) and in `purpose`. The demo map in [[9. Live Demo: The Artifact Map Demo Repo]] adds an `owner` key and a per-entry `last_verified`, which is a simpler shape that is worth copying for your own repository.
- A folder that exists but is not listed fails the check, unless its name is in `ignored_names`. Do not add a name to `ignored_names` to silence a failure; register the folder.
- Update the header's `last_verified` in the same session in which you add, move or delete a folder or script. The checker refuses a date older than `max_age_days`, but a person sets the date.

## 2. Artifact record

Use this for any file or folder that matters and that does not yet have an owner, a home and a checker. It is the page-2 triple written down. Keep one record per artifact in a catalogue (a table or a folder of small files). This is a working format, not a checked file format.

```
Artifact:          <name in plain words>
Kind:              <code | config | dataset | run | case | knowledge | doc | agent | secret>
Home (original):   <one path pattern, placeholders in angle brackets>
Copies:            <each copy: path, how it is made (command), or "none">
Git:               <tracked | local (git-ignored) | external (another repository or outside the repository)>
Owner (approver):  <a role, not a person: the one whose approval a change needs>
Frozen or living:  <frozen (never edited, a successor is created) | living (edited and re-dated)>
Checker:           <the command that proves every copy equals the original, or "none: known gap">
Backup:            <where a separate copy lives if the artifact is local only, or "none: known gap">
Contains:          <what may appear inside: counts, hashes, field names, ids | values (restricted)>
Last reviewed:     <YYYY-MM-DD>
```

Worked example with the deployed profile of page 2:

```
Artifact:          Deployed pipeline profile (one per form)
Kind:              config
Home (original):   <service repo>/app/pipeline/resources/bundled_profiles/<profile>.json
Copies:            <experiment package>/config/bundled_profiles/<profile>.json, made by
                   sync_ocr_aws_config_mirror.py --write
Git:               external (service repository); the copy is tracked
Owner (approver):  Service owner, by pull request
Frozen or living:  Living
Checker:           sync_ocr_aws_config_mirror.py --check, and the mirror test in the experiment suite
Backup:            The service repository's own remote
Contains:          Field names and rules; no document values
Last reviewed:     <YYYY-MM-DD>
```

An artifact with "none" in Checker or Backup is not wrong. It is a known gap, and the record is where it is written down.

## 3. Ownership table

One row per top-level folder. This is the 10-minute step of the one-hour setup on page 10.

| Folder | Purpose in one line | Owner role | Git | Never does | Checker or validation |
|---|---|---|---|---|---|
| `<folder A>` | `<what it owns>` | `<role who approves a change>` | tracked, ignored or mixed | `<what must never happen here>` | `<command>` |
| `<folder B>` | | | | | |
| `<folder C>` | | | | | |

Filled with the shape of this workspace (roles generalized):

| Folder | Purpose in one line | Owner role | Git | Never does | Checker or validation |
|---|---|---|---|---|---|
| `OCR_AWS/` | Deployed service code and production config | Service owner | ignored by the workspace repository (own repositories) | Hold experiments; be edited from a workspace commit | The service's own tests and review |
| `ocr_eval_mlflow/` | Run experiments; own editable evaluation config and dataset versions | Experiment package owner | mixed | Edit the service originals; keep runtime data inside the repository | Package tests; mirror test |
| `ocr_eval_projects/` | Project registry, cases, knowledge, checkers | Workspace maintainer | mixed | Run experiments | Package tests; `sync_project_config.py`; `case.py validate` |
| `ocr_eval_workbench/` | Snapshots, comparisons, reports | Workspace maintainer | mixed | Keep a config copy of its own | Package tests |
| `docs/`, `.github/` | Rules, guides, map, agents | Workspace maintainer | tracked | Hold ticket progress or customer values | `check_docs.py`; `check_workspace_map.py` |

## 4. Session-end checklist

Close every session with this list. It is the shared rule "Finish every session" plus the health checks of `docs/maintenance.md`.

```
[ ] 1. State is written down where the next session will look.
       [ ] Case record updated (case.py step / update / decide) and cases/<TICKET>/handoff.md current
       [ ] Knowledge file updated (what was tried, what failed, what is now true)
       [ ] docs/README.md current-state block updated ONLY for a repository-level fact
[ ] 2. Structure is registered.
       [ ] A folder or script was added, moved or deleted: map entry updated, map last_verified set
       [ ] A script changed: docs/guide/scripts-catalog.md regenerated (build_scripts_catalog.py)
[ ] 3. Health checks pass (commands in docs/maintenance.md).
       [ ] The three test suites
       [ ] sync_project_config.py
       [ ] check_workspace_map.py
       [ ] check_docs.py
       [ ] case.py validate, for each project
       [ ] dataset_version.py verify --all, for each dataset that has a ledger
[ ] 4. Git is tidy.
       [ ] git status is understood (nothing of someone else's work was touched)
       [ ] Commit message says what and why (written to a file, used with git commit -F)
       [ ] Tag created before anything destructive
       [ ] Service repository checkout is back on develop; no push or pull request without approval
[ ] 5. Open items are listed, not assumed.
       [ ] Every pending approval (push, deploy, Jira or Confluence write, DynamoDB write, e-mail) is written as an open item
```

Rule of the maintenance guide: if a check fails, fix the page or the file, never the checker.

## 5. Handoff note

A handoff is the one file a cold-start session needs for one ticket. It lives next to the case record and is local only. Front matter is required: the docs linter fails a handoff without `last_reviewed` or with backticked paths that do not exist.

```markdown
---
last_reviewed: <YYYY-MM-DD>
owner: <role or name>
---
# <TICKET> handoff: <one-line title, no document values>

Scenario: <S01 to S25>. Track: <accuracy | contract | defect>. Environment: <dev | uat | prod>.

## 1. Outcome
One paragraph: what was wrong (field names, counts, hashes only), what was decided, and the end state.

## 2. Goal and decisions
- <key>: <question> -> <choice> (<user | default>, <date>)

## 3. Evidence (local, not approval)
- Job: <env> <job id>, trace file in evidence/
- Document: file name, size, SHA-256 (never the content)
- Runs: run ids and dataset version label (<dataset>:<version>), baseline and candidate
- Numbers: counts and rates for the target field, regressions named per document
- Config: backup files before and after

## 4. Git
- Worktree and branch: <service repo>/_worktrees/<ticket-lower>, fix/<ticket-lower>...
- Pull requests: state only (draft, open, merged, abandoned)
- Workspace commits: <TICKET>: <what and why>

## 5. State
Checklist state from case.py next <TICKET>; tracker status now; what is deployed where.

## 6. Open items (each needs an approval or an answer)
- [ ] <item, owner, what is needed>

Privacy: no customer or patient values, no tokens. Field names, counts, hashes, run ids and job ids are fine in this local file.
```

A minimal handoff for a repository without ticket tooling needs only three parts: what was done, what is open, what to check first (page 10).

## 6. Ignore pattern: keep the structure, hide the contents

The goal: the folder, its guide and its templates are tracked; everything a person puts into it stays local.

```text
# Local-only: real ticket folders. The guide and the templates stay tracked.
projects/*/cases/*
!projects/*/cases/README.md
!projects/*/cases/_templates/

# Local-only: one subfolder per release. Only the templates folder stays tracked.
projects/*/deployments/*/
!projects/*/deployments/_templates/

# Local-only: contents of a folder that has no guide of its own
projects/*/knowledge/*

# Real company identifiers (the sanitized *.example.json next to it is tracked)
projects/*/bugfix_profile.json

# Secrets: ignore every env file, keep the template
.env
.env.*
!.env.example

# Data by kind, anywhere under the datasets folder
datasets/**/input/
datasets/**/ground_truth/
datasets/**/*.csv
!datasets/_templates/
!datasets/_templates/**
```

What each line does:

| Line | Meaning | Why it is written this way |
|---|---|---|
| `projects/*/cases/*` | Ignore everything directly inside each `cases` folder | `cases/*` (the contents), not `cases/` (the folder). If git ignores a parent folder, it never looks inside, so a later `!` rule cannot bring a file back |
| `!projects/*/cases/README.md` | Track the guide | A leading `!` re-includes a path that an earlier line ignored. Order matters: the exception must come after the rule it overrides |
| `!projects/*/cases/_templates/` | Track the templates folder | The trailing `/` makes it match a folder; everything inside it is tracked |
| `projects/*/deployments/*/` | Ignore every release subfolder | The trailing `/` limits the rule to folders, so a loose file at the top of `deployments/` would still be tracked |
| `!projects/*/deployments/_templates/` | Track the release templates | Works because only the subfolders were ignored, not `deployments/` itself |
| `projects/*/knowledge/*` | Ignore all knowledge files | No re-include here: in this workspace the knowledge templates are kept outside, in `docs/templates/knowledge/` (see below) |
| `projects/*/bugfix_profile.json` | Ignore the real identifier file | A single file, so a plain path is enough. The tracked `bugfix_profile.example.json` has a different name and is not matched |
| `.env`, `.env.*`, `!.env.example` | Ignore every env file, then re-include the example | The `*` in `.env.*` would also match `.env.example`, so the re-include line must come after it |
| `datasets/**/input/` | Ignore any `input` folder at any depth | `**` means "any number of folders". Ignoring by kind keeps manifests, lineage files and READMEs next to the data tracked |
| `datasets/**/*.csv` | Ignore every CSV under datasets | Wide rules like this also hide your templates, so they are followed by an explicit re-include |
| `!datasets/_templates/` and `!datasets/_templates/**` | Track the template folder and everything in it | Two lines: one for the folder, one for its contents |

Lessons about the pattern:

- Put the knowledge templates **outside** the ignored folder. In this workspace the docs linter date-checks every file inside `knowledge/`, so tracked templates live in `docs/templates/knowledge/`.
- Verify every rule, never trust it: `git check-ignore -v <path>` prints the rule that matches (no output means "not ignored"), and `git add -n .` lists what would be added without adding it.
- A rule only hides files that are **not yet tracked**. A file that was committed once stays tracked after you add an ignore rule. Check `git ls-files <folder>` too.
- A pattern without a leading path (for example `archive/`) matches a folder with that name at any depth. In this workspace the plain rule `archive/` also matches `docs/archive/`; files there that were tracked before stay tracked, but a new file would be ignored (Appendix D, group 5).
- Put a tracked `README.md` or `_templates/` in every ignored folder, so a newcomer can see that the folder exists and what belongs in it.
- Register the folder in the map with `git: ignored` or `mixed`. The checker then proves the rule really ignores it.

## 7. Ticket-case folder skeleton

One folder per ticket, local only (the ignore pattern above keeps it out of git). A real folder is created by `case.py new`, not by copying files by hand.

```text
cases/<TICKET>/
  case.json        machine-readable state: status, root cause, track, decisions, plan, phase checklist, PRs, runs
  handoff.md       the human summary for the next session (template 5; front matter last_reviewed and owner)
  data/            the original document with its real extension, and ground_truth_partial.csv. NOTHING else
  evidence/        traces, config backups, PR and tracker drafts, message drafts, experiment summaries
```

Rules:

| Rule | Reason |
|---|---|
| `data/` holds only the original file and `ground_truth_partial.csv` | Notes with document values, scratch scripts, logs and JSON dumps do not belong in the case |
| Scratch goes to `/tmp/<ticket>_scratch/` | It is disposable; copy only structured results (counts, field names, ids) into `evidence/` |
| Copy only the evidence templates you need, from `cases/_templates/evidence/` | A template is copied, then the copy is filled in; the template stays placeholders only |
| Never copy the `_template_notes` key of the case template | It documents the allowed values and is not part of a real case |
| Start with `case.py next <TICKET>`; create with `case.py new <TICKET> --environment <env> --job-uuid <id> --form <form> --field <field>` | The command prints the next mandatory step; the checklist is the plan |
| Check sibling cases before inventing a new file or folder | A session once filled a case's `data/` folder with scratch files because it did not look at how sibling cases are laid out |

Shape of the start of `case.json` (excerpt of the template; the real template also lists every phase step as `{"status": "pending"}`):

```json
{
  "schema": "ocr-case/v1",
  "ticket": "<TICKET>",
  "project_id": "<project id>",
  "status": "intake",
  "environment": "<dev | uat | prod | unknown>",
  "root_cause": "unknown",
  "track": "accuracy",
  "artifacts": [],
  "decisions": [],
  "plan": {},
  "phases": {
    "p0_git": {"status": "pending"},
    "p1_decisions": {"status": "pending"},
    "p1_approval": {"status": "pending"}
  }
}
```

Allowed values: `status` is one of intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix. `track` is accuracy, contract or defect. A step status is pending, done, skipped or n_a.

## 8. Pre-commit hook skeleton

A hook that runs the cheap checks, plus an installer that copies it into place. The git directory may sit outside the working folder, and hooks are not versioned there, so the hook lives in the repository as a normal file and the installer copies it. This is the structure of the workspace's own hook with the project names replaced by placeholders.

`scripts/hooks/pre-commit`:

```bash
#!/usr/bin/env bash
# Blocks a commit when docs are stale, the map is out of date or a record breaks its rules.
# Bypass only with the owner's explicit approval.
set -u
set -o pipefail
root="$(git rev-parse --show-toplevel)"
py="$root/<path to the project python>"
cd "$root/<folder that holds the checkers>" || exit 1
status=0
"$py" scripts/check_docs.py | tail -20 || status=1
"$py" scripts/check_workspace_map.py | tail -5 || status=1
for project in <project one> <project two>; do
  "$py" scripts/<record tool> --project "$project" validate | tail -10 || status=1
done
if [ "$status" -ne 0 ]; then
  echo "pre-commit: FAILED. Fix the problems above (see docs/maintenance.md)." >&2
fi
exit $status
```

`scripts/install_git_hooks.sh`:

```bash
#!/usr/bin/env bash
# Usage, from the repository root: bash scripts/install_git_hooks.sh
set -eu
root="$(git rev-parse --show-toplevel)"
hooks="$(git rev-parse --git-path hooks)"
case "$hooks" in /*) ;; *) hooks="$root/$hooks" ;; esac
mkdir -p "$hooks"
cp "$root/scripts/hooks/pre-commit" "$hooks/pre-commit"
chmod +x "$hooks/pre-commit"
echo "installed $hooks/pre-commit"
```

| Line | Why it is there |
|---|---|
| `set -o pipefail` | Without it, `check | tail` returns the exit code of `tail`, and a failing check would not block the commit |
| `\| tail -N` | Keeps the output short; only the end of each report is shown |
| `\|\| status=1` | Run every check, remember a failure, report all of them at once |
| `git rev-parse --git-path hooks` | Asks git where the hook folder is, which works when the git directory is separate from the working folder |
| `chmod +x` | An unexecutable hook is silently ignored by git |

What this hook does not run: tests, copy-drift checks and dataset verification. They belong in the health checks (page 5). Install once per clone; install again after the hook file changes. Skipping it with `--no-verify` needs the owner's approval.

## 9. Where does X go? A decision tree

```mermaid
flowchart TD
  S["A new file or note"] --> Q1{"Real customer or patient values?"}
  Q1 -->|yes| A1["Ignored data folder or runtime folder. Track only a hash and a count"]
  Q1 -->|no| Q2{"A secret or a company identifier?"}
  Q2 -->|yes| A2["Real file ignored. Track a .example file with placeholders"]
  Q2 -->|no| Q3{"Output of a run: store, report, snapshot, cache?"}
  Q3 -->|yes| A3["Runtime folder outside the repository"]
  Q3 -->|no| Q4{"Disposable scratch: script, log, dump?"}
  Q4 -->|yes| A4["Scratch folder in tmp. Copy structured results to case evidence"]
  Q4 -->|no| Q5{"About one ticket?"}
  Q5 -->|yes| A5["cases/TICKET: case.json, handoff.md, data, evidence"]
  Q5 -->|no| Q6{"What we know about a project or form?"}
  Q6 -->|yes| A6["projects/PROJECT/knowledge"]
  Q6 -->|no| Q7{"Config or dataset?"}
  Q7 -->|yes| A7["Find its owner box (page 3). Change the original, then re-sync copies"]
  Q7 -->|no| A8["Code and tests in the package that owns the job; docs in docs"]
```

The same routing as a table. Every "Home" is a path pattern; "Git" says whether it reaches the repository.

| What you have | Home | Git | Then do |
|---|---|---|---|
| A prompt hint or a rule for a form's evaluation | `ocr_eval_mlflow/config/bundles/` (the editable owner) | tracked | `sync_project_config.py`, then `--write` if the copy drifted |
| A change to the deployed profile | A branch in the service repository | external | Pull request; after merge, re-sync the mirror with `sync_ocr_aws_config_mirror.py --write` |
| A hand edit to the byte mirror | Nowhere: do not edit it | tracked | Change the original instead |
| A correction to dataset ground truth | A new version made with `dataset_version.py` (new, add-change, apply, verify) | manifest and ledger tracked; values local | Ask first; never edit a frozen version |
| One document confirmed by the business unit | `bu_reported_cases` of the dataset, promoted with `case.py promote` | reference file tracked; inputs local | Check how many fields the scored run counts |
| Notes, trace, config backups, drafts for one ticket | `cases/<TICKET>/evidence/` and `handoff.md` | local | Never in `docs/` |
| The original document of a ticket | `cases/<TICKET>/data/` | local | With `ground_truth_partial.csv` only |
| Scratch scripts, logs, value dumps | `/tmp/<ticket>_scratch/` | external, disposable | Copy results into `evidence/` before it is cleaned |
| MLflow store, run outputs, reports, snapshots | `~/ocr_runtime/<project_id>/` | external | Set `OCR_EVAL_PROJECT_ID` before runs; never open the SQLite file directly |
| A bug, a failed attempt or a gotcha for one form | `projects/<project>/knowledge/forms/<form>.md` | local | Record failed attempts too |
| A tooling or infrastructure lesson | `docs/lessons.md` | tracked | Move a lesson there when it appears twice |
| Method or reference for a workflow | `docs/guide/` | tracked | Re-read and re-date within 30 days |
| A secret | `.env` (ignored) | local | Add the variable name to `.env.example` |
| A company identifier (account, host, page id) | `bugfix_profile.json` or `endpoints.local.json` | local | Fill the copy of the tracked `*.example.json` |
| Release evidence and tools | `projects/<project>/deployments/<release-id>/` | local | Templates are tracked |
| A new top-level folder | Where its box says | per its ignore rule | Register it in the map in the same session |
| A new or changed script | The `scripts/` folder of its package | tracked | Regenerate `docs/guide/scripts-catalog.md`; update the map date |
| A retired document | Delete the text | tracked | A git tag keeps the old version |
| A presentation or page builder | `notion/` | ignored (not part of the repository) | Keep it out of the workspace commits |

## Key points

1. Write the owner, the home and the checker for every artifact, and write "none" where one is missing.
2. A map entry has six required fields; the checker compares the map with the real folders and the git ignore state.
3. Ignore the contents of a folder (`folder/*`), re-include the guide and the templates, and test with `git check-ignore -v` and `git add -n .`.
4. A handoff, a session-end checklist and a hook are short files; their power comes from being used every time.
5. When unsure where a file goes, answer the questions of the decision tree in order: private, run output, scratch, ticket, knowledge, config or dataset.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[7. Privacy by Layout]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix D: Artifact Catalogue Table]]

Back to [[Home]]
