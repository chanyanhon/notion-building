# Appendix E: Change and Approval Rules

Navigation: Previous: [[Appendix D: Artifact Catalogue Table]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to decide whether you may do something alone, must ask the user first, or must not do it at all, and to explain who approves a change to which artifact. The ask-before list is taken word for word from the shared rules (`.github/copilot-instructions.md`); the agent hook list is read from `ocr_eval_projects/scripts/hooks/agent_hooks.py`. Do not change a rule, add an approval step or invent a threshold. If the user is unavailable, take the safer default, record it as a default and list it as an open item. If this page and the shared rules disagree, the shared rules win and the disagreement is a documentation bug.

---

## The four rules behind every row

1. **Decisions are the user's.** A choice that a consumer or the business unit will see (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) is asked with a question to the user and recorded.
2. **Ask before anything that cannot be undone or that others will see.** Draft first, act after confirmation.
3. **Originals are changed by their owner's process; copies are overwritten by a command.** Nobody edits a copy to make a check pass.
4. **No approval claims.** A smoke test, one document or a local run is not DEV, UAT or production approval. Say what was verified and where.

## Who may change what

"Approver" is the role whose approval a change needs (page 2). "Who edits" is who makes the change after approval.

| Artifact | Approver | Who edits | How |
|---|---|---|---|
| Service code, original profiles and feature configs | Service owner | Engineer or agent, on a branch | A `fix/` or `feat/` branch in a ticket worktree, cut from a freshly fetched `develop`; pull request after approval |
| Identity-card service repository | Its own owner, before the branch is created | Engineer | Same as above. The repository serves two markets, so a change reaches both |
| Byte mirror of the originals | Nobody: it is not edited | The sync script | `sync_ocr_aws_config_mirror.py --write`, after the pull request is merged, from `develop` |
| Editable evaluation config (`forms`, `policies`, `bundles`) | Experiment package owner | Engineer or agent | Commit to the workspace repository; then re-sync the project copies |
| Project config copies and the profile registry | Nobody: derived | The sync script | `sync_project_config.py` (check), then `--write` when the owner side is right |
| Dataset versions and ground truth | The user (and the business unit's confirmation or an owner rule for the value) | The dataset tool | `dataset_version.py` new, add-change, apply, verify, freeze. A frozen version is never edited |
| BU case promotion | The user | Engineer or agent | `case.py promote` with the confirmed fields only |
| Case record and handoff | Engineer on the ticket | Same | `case.py` commands and the handoff file; local only |
| Knowledge files | Project | Engineer or agent | Written the same day; failed attempts included |
| Workspace map, docs, shared rules, agents | Workspace maintainer | Engineer or agent | Reviewed commit; the map and docs update in the same session as the change |
| Hook scripts and agent files | Workspace maintainer | Engineer | Edits ask for approval inside an agent session |
| Cloud configuration tables | The user, per release or ticket | The user for production; an agent for DEV only with approval | Dry-run first; save the current item; read-back diff after the push |
| Tracker comments, status changes, wiki pages | The user | The agent drafts; writes only after approval | Draft in `evidence/`; the hook asks before a write |
| Pull requests and pushes | The user | Engineer or agent after approval | `open_pr.py` dry run, show, then `--confirm` |
| Tags and workspace commits | Workspace maintainer | Engineer or agent | Tag before destructive steps; milestone commits on `main` |

## The ask-before list (shared rules)

Ask the user before each of these, then act only after a confirmation:

- push
- pull request create or abandon
- DynamoDB write
- deploy
- delete
- Jira comment or status change
- e-mail
- loading or unloading schedulers

Draft first, act after confirmation.

### What the agent hook asks and denies

The hook of the two workflow agents is a second layer. It **asks** the user before the commands below and **denies** a few. It only applies in sessions that use those agents, and it is a prompt, not a lock.

| Hook decision | Trigger | Why |
|---|---|---|
| Ask | `git push` | Others see it |
| Ask | `--no-verify` | The pre-commit hook is the automatic guard on docs, map and cases |
| Ask | `git reset --hard`, `git clean -f`, `git stash`, `git checkout --`, `git restore` (not `--staged`) | They discard or hide uncommitted work, and ignored folders have no history |
| Ask | Force-deleting a branch (`git branch -D`), amending a commit | Rewrites or removes history |
| Ask | Removing a worktree (`git worktree remove`, `prune`, `service_worktree.py remove`) | Another session may own it |
| Ask | `rm -rf` | Destructive |
| Ask | Creating a pull request (`open_pr.py ... --confirm`) | Others see it |
| Ask | A DynamoDB write (put, delete, update, batch write), a deployment command, or a configuration push script without `--dry-run` | Shared cloud state |
| Ask | `dataset_version.py` new, add-change, apply or freeze | Changes ground truth |
| Ask | Sending documents to production (the regression send script, unless read-only options are used) | Needs an approved label and document set in the approval log |
| Ask | A tracker or wiki write (comment, transition, edit, create) | Others see it |
| Ask | A commit on a protected service branch (`develop`, `main`, `master`, or a `sandbox/` branch) | Those branches go to release |
| Ask | Editing the hook scripts or the agent files | They are the safety layer |
| Deny | Writing a dataset version file (ground truth, `lineage.json`, manifest, input) by anything other than `dataset_version.py` | Hand edits break the ledger |
| Deny | Running the production push, rollback or run-all scripts from an agent | The user runs them in their own terminal |

Everything else is allowed. There is no log of the questions and answers: a recorded approval is a case or release record (see the last section).

## Originals versus copies

| Artifact | Original | Copy | What you may do to the copy | How a copy changes |
|---|---|---|---|---|
| Deployed profile | Service repository `bundled_profiles/` | Mirror in the experiment package | Read, compare | The script overwrites it after the original is merged |
| Feature config | Service repository `feature_configs/` | Mirror in the experiment package | Read, compare | Same |
| Editable evaluation config | `ocr_eval_mlflow/config/{forms,policies,bundles}/` | Project copies | Read, compare | `sync_project_config.py --write` overwrites drifted copies and never deletes |
| Bundle hash | The project's bundle file | Registry entry | Read | Re-recorded on purpose after a deliberate change |
| Release manifest | Experiment package `dataset_registry/` | Project release folder | Read, compare | Content comparison; fix the side that is wrong |
| Cloud configuration | The file in git | The runtime table | Read | Approved push script, then a read-back diff |
| The checker's verdict | The scripts | A bumped date or a silenced name | Nothing | Never change a checker, a date or `ignored_names` to make a check pass |

Two edge cases:

- A copy that has a **hand edit** and an owner that has not moved: decide which side is right. If the copy is right, change the original through its process, then re-sync.
- A copy that has **no owner file** counts as drift, not as a free file.

## Order of operations when you change a configuration

The same ordering idea applies to every config: **original first, then copies, then checks, then record.**

```mermaid
flowchart TD
  A["1. Clean start: git status understood, case and plan, user approval"] --> B["2. Prove the change with experiments in the experiment layer"]
  B --> C["3. Change the ORIGINAL on a branch in a ticket worktree"]
  C --> D["4. Lint and full tests with no cloud profile exported"]
  D --> E["5. Draft the pull request. ASK. Then push and open"]
  E --> F["6. After merge: re-sync the mirror from develop, then project copies"]
  F --> G["7. Re-run the whole experiment test suite"]
  G --> H["8. Cloud push only after merge: dry-run, save current item, user runs production script"]
  H --> I["9. Read-back diff, record in case and handoff, session-end routine"]
```

### Changing a deployed profile (service original)

1. **Start clean.** `git status` of the workspace repository is understood. `case.py next <TICKET>` shows the checklist. The decisions that the business unit or consumers will see are asked and recorded with `case.py decide`.
2. **Worktree.** `service_worktree.py add --ticket <TICKET>` fetches, then branches `fix/<ticket-lower>` from the fetched base, never from a local branch. For the identity-card repository, ask its owner first.
3. **Plan and approval.** Show the plan and the decisions, wait, then record `case.py plan <TICKET> --approved-by <name>` and mark the approval step done.
4. **Prove it.** Run baseline and candidate in the experiment layer on the pinned dataset version. Name every document that got worse.
5. **Change the original.** Edit the file in the worktree, never the mirror. Commit on the branch with a message that says what and why (written to a file, used with `git commit -F`).
6. **Checks.** Lint clean; targeted tests; then the full service suite with no cloud profile exported (`env -u AWS_PROFILE`).
7. **Pull request.** Description saved in the case's `evidence/`; run the helper in dry-run mode, show it, **ask**, then `--confirm`.
8. **After merge only: copies.** From `develop` of the service repository: `sync_ocr_aws_config_mirror.py ... --check`, then `--write` if it reports a difference, then `sync_project_config.py --write`. Commit both in the workspace repository.
9. **Re-run the whole experiment suite.** A config edit that reached the mirror once added failures silently; the full suite is the proof.
10. **Cloud tables.** Only after the merge, from a clean checkout of the merged branch, never from a ticket worktree (the cloud items are shared by every ticket). Dry-run first, save the current item, then the **user** runs the production script. Check with a read-back diff.
11. **Record and close.** Case, handoff and knowledge updated; pending approvals written as open items; the service checkout back on `develop`; the worktree removed only after approval.

### Changing editable evaluation config

1. Edit the file under `ocr_eval_mlflow/config/{forms,policies,bundles}/`.
2. Run `sync_project_config.py` (check). Read the drift list. If the owner side is right, run it with `--write`.
3. If the checker reports a stale registry hash after a deliberate bundle change, re-record the hash on purpose; do not ignore it.
4. Run the three test suites and the other health checks. Commit with a message that says what and why.

### Changing ground truth or a dataset version

1. `dataset_version.py list --dataset-dir <dir>` to read the chain. The newest is the last frozen descendant.
2. Decide with the user: one document of one ticket goes to the BU-reported cases; a wrong or stale value on many documents becomes a new version.
3. Record the decision (`case.py decide`), then `new`, `add-change` (with the exact cell count), `apply`, `verify`, and `freeze` only with a BU confirmation or an owner rule. Each writing command asks first.
4. After a new frozen version, update the one active-version field in the project profile, search for the old name, and run `case.py validate`.

### Adding a folder or a script

1. Create it where its box says (page 3).
2. If it holds real data, add an ignore rule of the form `folder/*` and a tracked README or `_templates/`; check with `git check-ignore -v` and `git add -n .`.
3. Add or update the map entry and set the map's `last_verified`.
4. Script: regenerate `docs/guide/scripts-catalog.md`.
5. Run `check_workspace_map.py` and `check_docs.py`; commit.

## Action table: allowed alone, ask first, never

"Never" rows are things an agent or an engineer does not do without an explicit, recorded decision from the owner. Some are enforced by a hook or a script; the others are conventions. The last column says which.

| Action | Allowed alone | Ask first | Never | Enforced by |
|---|:---:|:---:|:---:|---|
| Read files, search, run read-only checks | x | | | n/a |
| Run the health checks and tests (no cloud profile exported) | x | | | Convention |
| Edit tracked files in the workspace working tree for the task | x | | | n/a |
| Commit tracked changes on workspace `main` after a clean `git status` | x | | | Pre-commit hook for docs, map, cases |
| Create a tag before a destructive step | x | | | Convention |
| Create a case with `case.py new`, update steps, write handoff and knowledge | x | | | Case validator |
| Record a decision the user made (`--decided-by user`) | x | | | Case validator |
| Record a safe default when the user is unavailable (`--decided-by default`) | x | | | Must also be listed as an open item |
| Run experiments and write to the runtime folder or the scratch folder | x | | | Convention |
| Create a worktree and a `fix/` branch (JP service) | x | | | Script |
| Create a branch in the identity-card repository | | x | | Owner approval, by rule |
| Commit on a `fix/` branch in its ticket worktree | x | | | Hook asks only on protected branches |
| Re-sync copies after a merge (`--check`, then `--write`) | x | | | Checkers |
| Push | | x | | Hook |
| Create or abandon a pull request | | x | | Hook |
| DynamoDB write, deploy, or a configuration push (dry-run is allowed alone) | | x | | Hook; production scripts are denied to agents |
| Run the production push, rollback or run-all scripts | | | x | Hook denies; the user runs them |
| Delete files or folders | | x | | Hook for `rm -rf` |
| Delete a git-ignored folder | | | x | Convention: ignored folders have no history |
| Tracker comment or status change; wiki page write | | x | | Hook |
| Send an e-mail or a message to other people | | x | | Convention (drafts only) |
| Load or unload a scheduler | | x | | Convention |
| `dataset_version.py` new, add-change, apply, freeze | | x | | Hook |
| Write a dataset version file by hand | | | x | Hook denies |
| Edit a frozen version, manifest or snapshot that a run used | | | x | Convention and verification |
| Widen the document set; remove a field from the skip list; accept a regression | | x | | Convention |
| Choose a consumer-facing behaviour (empty value, type change, stored jobs) | | x | | Convention |
| Skip the pre-commit hook with `--no-verify` | | x | | Hook |
| `git stash`, `git clean -f`, `git reset --hard`, `git restore`, `git checkout --` | | x | | Hook. Never where private ignored folders exist |
| Amend or rewrite history in the workspace repository | | | x | Hook asks; rule says never |
| Remove a worktree | | x | | Hook; `remove` refuses a dirty one |
| Commit on `develop` or `main` of a service repository | | | x | Hook asks; convention and review |
| Switch or reset the main service checkout for ticket work | | | x | Worktree design |
| Edit the byte mirror or a project copy by hand | | | x | Checkers fail |
| Change a checker, bump a date without reading, or add a name to `ignored_names` to pass | | | x | Convention |
| Edit the hook scripts or the agent files in an agent session | | x | | Hook |
| Publish document values, patient or customer data, tokens or credentials | | | x | Layout and convention; no content scanner |
| Disable TLS verification | | | x | Convention |
| Open the experiment-tracking SQLite file directly | | | x | Convention |
| Put ticket or session files in `docs/`, or ticket progress in `docs/README.md` | | | x | Docs linter rejects ticket-like file names in `docs/` |
| Call a smoke test, one document or a local run an approval | | | x | Convention |
| Type multi-line text into the terminal | | | x | Convention: write a file first |

## How approvals are recorded

There is no central approval register. An approval is recorded where the work is recorded, and it is local.

| What was approved | Where it is recorded | How |
|---|---|---|
| A ticket plan | The case record | `case.py plan <TICKET> --approved-by <name>`, and the approval step marked done |
| A consumer- or business-unit-facing choice | The case record | `case.py decide <TICKET> <key> --question ... --choice ... --decided-by user` |
| A default taken because the user was unavailable | The case record and the handoff | `--decided-by default`, plus a line in "Open items" of the handoff |
| A push, a pull request, a deploy, a tracker write | The user's answer to the question in the session; the result in the handoff | Handoff section "Git" holds pull request state; section "Open items" holds approvals still pending |
| A release step | The release folder | The approval log in the reports phase; a label must be approved there before documents are sent to production |
| An accepted regression or trade-off | The case record and the pull request description | A recorded decision, written in calm, factual wording |
| A ground-truth change | The version ledger and the case record | A change record with the decision and the exact count |
| Not approved yet | The handoff | Written as an open item, never assumed |

Limits, stated honestly:

- Case and release folders are local only and have no backup (page 8). The pull request and the tracker hold the shared part of the record.
- The hook prompts but does not write a log, so a question answered in chat is not an audit trail by itself. Write the decision into the case.
- Approval claims need a scope: say what was verified (for example "local evidence on frozen version X") and where, never "approved" without the environment.

## Key points

1. Four rules: decisions are the user's, ask before the irreversible, originals through process and copies by command, no approval claims.
2. The ask-before list is eight items; the agent hook adds more questions and two denials, but only inside agent sessions.
3. Order of operations: original, then copies, then checks, then record; the cloud push comes last and is run by the user.
4. Never change a checker, a date or an ignore list to make a check pass.
5. Record every approval in the case or release folder, and list anything pending as an open item.

---

Related: [[6. Git Strategy for Two Kinds of Repositories]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix D: Artifact Catalogue Table]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
