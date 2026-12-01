# 5. One Source of Truth and Drift Checks

Navigation: Previous: [[4. The Artifact Catalogue]] | [[Home]] | Next: [[6. Git Strategy for Two Kinds of Repositories]]

---

**Time:** 7 minutes.
**Say this:** "We do not try to prevent copies. We make drift loud. Every copy has a script that compares it to its original, and one hook runs the cheap checks on every commit. Checked, not trusted."

## The problem in one line

Copies are useful (offline runs, reproducible projects). Copies that nobody compares become a second truth. Drift is not a mistake someone makes once; it is what happens by default when two files can differ.

## The mirror chain

```mermaid
flowchart LR
  A[Service repo originals] -->|sync_ocr_aws_config_mirror write| B[Mirror in experiment package]
  B -. mirror test and check mode .-> A
  C[Editable owners: forms, policies, bundles] -->|sync_project_config write| D[Project copies]
  D -. config_drift .-> C
  D --> E[profile_registry.json hashes]
  E -. registry_drift .-> D
  F[Release manifest, experiment side] -. release_drift .-> G[Release manifest, project side]
```

Two chains, two checkers, one pattern: **original, copy, command that overwrites the copy, command that compares**.

## What each checker verifies

| Checker | Scope | What it compares | Output and exit |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` (options `--source-root`, `--mirror-root`, `--check` or `--write`, optional `--manifest`) | Service `bundled_profiles` and `feature_configs` against the mirror | SHA-256 of every JSON file; lists missing, extra and changed files | Status PASS or BLOCKED. With `--write` it copies from the source and fails if parity is still not reached |
| `ocr_eval_mlflow/tests/test_ocr_aws_config_mirror.py` | The same two folders | File lists equal and every hash equal | A test failure. It reads `OCR_AWS/` inside the workspace, so the service repository must be checked out there |
| `ocr_eval_projects/scripts/sync_project_config.py` (option `--write`) | Project `forms`, `policies`, `bundles` against `ocr_eval_mlflow/config`; the profile registry; release manifests | Byte equality of copies; a copy file with no owner file counts as drift; registry bundle path exists, hash matches, profile id and form name match; release documents and ground-truth hashes agree | Lines `[DRIFT] ...`, then PASS or FAIL; exit 0 or 1. Default is check; `--write` overwrites drifted copies and never deletes |
| `ocr_eval_projects/scripts/check_workspace_map.py` | `.github/workspace-map.json` against the real folder tree | See next section | Lines `[MAP] ...`, PASS or FAIL |
| `ocr_eval_projects/scripts/check_docs.py` | Agents, docs, knowledge, handoffs, skills | See next section | Lines `[DOCS] ...`, PASS or FAIL |
| `ocr_eval_projects/scripts/bugfix/case.py validate` | Every ticket case | Checklist and rules of the bug-fix workflow | Validation result per case |
| `ocr_eval_mlflow/scripts/datasets/dataset_version.py verify --all --dataset-dir <dir>` | One dataset family | Ledger, parent chain and hashes of dataset versions | Verification result |

Note the scope limit again: the project copy pairs are defined for one project in the code. A PASS from `sync_project_config.py` does not speak about the other project.

## The workspace map checker

The map (`.github/workspace-map.json`, schema `ocr-workspace-map/v1`) is the single source of truth for folders and owners. `check_workspace_map.py` fails when:

- the map's `last_verified` date is older than `max_age_days` (30);
- an entry has a missing field, a status outside `active, legacy, runtime, external, archive`, or a git value outside `tracked, ignored, mixed`;
- a registered folder does not exist, or a listed key file is missing;
- an entry says `ignored` but the path is not actually ignored;
- an entry marked restricted data is fully tracked;
- a folder exists but is not in the map;
- a folder name looks accidental (it contains `$` or `(pwd)`), or a markdown file sits at the workspace root.

The maintenance rule in the map itself says: whoever adds, moves or deletes a folder or script updates the map and runs the checker in the same session. The checker refuses an old date, but a person sets the date; nothing updates it automatically.

## The docs linter

`check_docs.py` runs five groups of checks:

| Group | What fails |
|---|---|
| Skills | More than one `SKILL.md`, bad front matter, files over the size cap |
| Agents | `.github/agents/*.agent.md` without a description or a pinned `model:`, over 250 lines, a hook script that does not exist, a backticked path that does not exist; any file left in `.github/prompts/` |
| Docs | `docs/*.md` or `docs/guide/*.md` without `last_reviewed`, or reviewed more than 30 days ago; a file with a ticket-like name; dead backticked repository paths |
| Knowledge | A local knowledge file without `last_reviewed`, reviewed more than 90 days ago, without the section "1. Facts and gotchas", or with dead paths |
| Handoffs | A case `handoff.md` without `last_reviewed` or with dead paths |

The 30-day rule is deliberate: a page that nobody re-read in a month is treated as unverified. The maintenance document says to fix the page, never the checker, and to set `last_reviewed` only after actually reading the page against the code.

## The pre-commit hook

The workspace has one hook, `ocr_eval_projects/scripts/hooks/pre-commit`, installed per clone by `bash ocr_eval_projects/scripts/install_git_hooks.sh`. It copies the hook into the repository's hook folder, which matters because the git directory is separate from the working folder.

| What the hook runs | What it does not run |
|---|---|
| `check_docs.py` | The three test suites |
| `check_workspace_map.py` | `sync_project_config.py` (project copy drift) |
| `case.py validate` for each of the two projects | `dataset_version.py verify` |

If any of the three fails, the commit is blocked and a message points to `docs/maintenance.md`. Bypassing the hook (`--no-verify`) needs the user's approval, and the agent hooks ask before running such a command. Because tests and copy-drift checks are not in the hook, they are in the **health checks** instead.

## Health checks

Run at the start of a session and before the final commit (`docs/maintenance.md` lists the exact commands):

1. The three test suites (experiment, analysis, project packages).
2. `sync_project_config.py` (default check mode).
3. `check_workspace_map.py`.
4. `check_docs.py`.
5. `case.py validate` for both projects.
6. `dataset_version.py verify --all --dataset-dir <dir>` for each dataset that has a ledger.

All must pass. The known baseline in `docs/README.md` says whether any failure is accepted; at the time of writing there are no known failing tests.

## Checked, not trusted: what to do on a failure

| Failure | First move | Do not |
|---|---|---|
| Mirror test fails | Diff the original and the mirror; the mirror is usually older than the service develop branch. Run the mirror script with `--write`, then `sync_project_config.py --write`, then rerun the whole experiment test suite | Edit the mirror by hand, or delete the test |
| `[DRIFT] differs from owner` | Decide which side is right; if the owner is right run `sync_project_config.py --write` | Edit the copy and leave the owner stale |
| `registry hash stale` | Re-record the hash after you changed a bundle on purpose | Ignore it: the registry is the proof of which bundle a project uses |
| `[DOCS] last reviewed N days ago` | Read the page against the code, fix what is wrong, then set the date | Bump the date without reading |
| `[MAP] folder exists but is not in the map` | Register the folder with an owner, status and git value | Add it to `ignored_names` to silence it |

## A boundary: the original is not checked from here

The workspace checks that copies match originals. It does not change originals. If the original is wrong, the fix goes through a pull request in the service repository, and then the mirror is re-synced. That is the "owner" part of the triple at work.

## Key takeaways

1. Every copy has a command that overwrites it and a command that compares it. Add both when you add a copy.
2. Know each checker's scope: which folders, which project, which fields.
3. The pre-commit hook runs the docs linter, the map checker and the case validator; tests and copy-drift checks are in the health checks.
4. A stale page or map is a failure by design (30 days), so documents are re-read, not just kept.
5. On a failure, fix the original or re-sync the copy; never edit a copy by hand to make a check pass.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[6. Git Strategy for Two Kinds of Repositories]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[4. The Artifact Catalogue]] | [[Home]] | Next: [[6. Git Strategy for Two Kinds of Repositories]]
