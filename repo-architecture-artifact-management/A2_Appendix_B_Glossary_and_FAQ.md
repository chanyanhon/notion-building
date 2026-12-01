# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer common questions from newcomers, engineers and directors. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing" or "not verified", keep that wording: the answer depends on the state of the repository on 2026-11-26. For commands, use [[Appendix C: Command Reference]]; for the full list of artifacts, use [[Appendix D: Artifact Catalogue Table]]; for approval rules, use [[Appendix E: Change and Approval Rules]]. If a term here disagrees with `.github/workspace-map.json`, `.github/copilot-instructions.md`, `docs/local-data-map.md` or `docs/maintenance.md`, those files win and the disagreement is a documentation bug.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The model: owner, home, checker

| Term | Meaning |
|---|---|
| Artifact | Anything we produce or depend on: a profile, a dataset version, a case record, a document, a script, a rule |
| Artifact triple | The three facts every artifact needs: owner, home, checker (page 2). A missing part is a known gap, written down |
| Blast radius | How much a mistake in one place can damage. The four boxes exist to keep it small |
| Checker | The command or test that proves a copy equals its original, or that a record follows its rules. A checker has a scope: it speaks only about what it compares |
| Checked, not trusted | The rule for copies: a copy is allowed only if a script compares it with the original and fails loudly |
| Copy (derived copy) | A file made from an original for a reason (offline runs, reproducibility). Never edited by hand |
| Drift | A copy that has silently become different from its original. It is what happens by default when two files can differ |
| Home | The one place where the original of an artifact lives |
| Original | The file that decides what is true. Everything else is a copy of it |
| Owner | The role whose approval a change needs. Not the person who last touched the file |
| Single source of truth | The rule that every fact has one home; other places link to it or hold a checked copy |

### Boxes, folders and layers

| Term | Meaning |
|---|---|
| Analysis layer (box 4) | `ocr_eval_workbench`: selects runs, builds snapshots, compares, reports. Has no config of its own and never writes back |
| Archive | `archive/` and `archive_backup_OCR_eval/`: history only, never part of a workflow, git-ignored |
| Box | One of the four layers of page 3, each with one job and one owner |
| Experiment layer (box 2) | `ocr_eval_mlflow`: runs experiments, owns editable evaluation config, dataset versions and the mirror of service profiles |
| Project and case layer (box 3) | `ocr_eval_projects`: project registry, cases, knowledge, releases, checkers and bug-fix tooling |
| Runtime folder | `~/ocr_runtime/<project_id>/`, outside the repository and outside any synced folder. Holds the experiment-tracking store, run outputs, caches, reports and snapshots. The environment variable `OCR_EVAL_PROJECT_ID` selects the project |
| Service layer (box 1) | `OCR_AWS/`: two independent repositories with the deployed code and production configuration |
| Support folders | `docs/` and `.github/`: rules, guides, workspace map, custom agents |

### Config and copies

| Term | Meaning |
|---|---|
| Bundle (evaluation bundle) | An evaluation overlay kept in `ocr_eval_mlflow/config/bundles/`. Not the same as the mirror and not the same as a git bundle |
| Byte mirror | `ocr_eval_mlflow/config/{bundled_profiles,feature_configs}/`: files that must equal the service originals, byte for byte. Overwritten by a script, compared by a script and a test |
| Editable owner | The one place where evaluation config is edited: `ocr_eval_mlflow/config/{forms,policies,bundles}/` |
| Feature config | A per-form configuration item that the service reads at runtime, next to the bundled profile |
| Profile (bundled profile) | The pipeline configuration for one form, deployed with the service |
| Profile registry | `config/workbench/profile_registry.json` in a project: records which bundle a project uses and its hash |
| Project copy | A copy of the editable owner's files inside a project folder, kept for reproducibility and offline runs. Overwritten by `sync_project_config.py --write` |

### Git

| Term | Meaning |
|---|---|
| External | An artifact that is outside the workspace repository: another repository, or a folder outside the repository (such as the runtime folder) |
| Git bundle | A single file that holds a repository's history. Used to keep old history outside the repository after a clean restart. Not the same as an evaluation bundle |
| Git-ignored (ignored) | Matched by a `.gitignore` rule and not added to the repository. Has no history and no backup in git |
| Local-only | Exists on this machine and in no repository. In this series: git-ignored folders such as cases, knowledge, releases, deployments |
| Pointer file | A small `.git` file in the working folder that says where the real git directory is. The git directory lives outside the working folder |
| Service repository | An independent repository under `OCR_AWS/` with its own remote, branches (`develop`, `main`, `fix/`, `feat/`) and release process |
| Tag | A name for a commit. Tags are "frozen history": created before anything destructive and never edited |
| Tracked | Committed in the workspace repository |
| Workspace repository | The one repository that holds `ocr_eval_mlflow`, `ocr_eval_projects`, `ocr_eval_workbench`, `docs` and `.github`. One branch, `main` |
| Worktree | An extra working folder of a repository, with its own branch, sharing one git history. One per ticket in the service repository: `OCR_AWS/_worktrees/<ticket-lower>` |

### Data and records

| Term | Meaning |
|---|---|
| Case | The traceability record of one ticket: `case.json`, `handoff.md`, `data/`, `evidence/`. Local only |
| Cold start | A new person or a new AI session that begins with only the rules, the repository state and the handoff |
| Dataset version | A folder `versions/<version>/` of a dataset, with a manifest and a ledger. Frozen when its status says so |
| Frozen | Never edited once final. A change creates a successor (a new version, a new snapshot, a new tag) |
| Ground truth | The reference values a score is computed against. Values stay local; the ledger records hashes, counts and operations |
| Handoff | `cases/<TICKET>/handoff.md`: the human summary a cold start reads. Needs `last_reviewed` in its front matter |
| Knowledge file | `projects/<project>/knowledge/...`: what is known about a project or form, including failed attempts. Local only; reviewed within 90 days |
| Ledger (lineage ledger) | `lineage.json` of a dataset version: parent, status and the recorded changes. The newest version is the last frozen descendant in this chain, never a folder name |
| Living | Edited in place, re-dated and re-checked. Docs, the map, case records and knowledge are living |
| Manifest | A list of documents by hash and count, never the documents themselves |
| Release record | A local folder `deployments/<release-id>/` with the phases, reports and approval log of one release to production |
| Snapshot | A frozen manifest of selected BU cases or selected runs, verified by hashes |

### Checks and rules

| Term | Meaning |
|---|---|
| Agent hook | A script that a custom agent runs before a tool call. It asks the user before risky commands and denies a few. It only applies in sessions that use the agents |
| Ask-before list | The actions that need the user's confirmation: push, pull request create or abandon, cloud config write, deploy, delete, tracker comment or status change, e-mail, loading or unloading schedulers (Appendix E) |
| Docs linter | `check_docs.py`: front matter, freshness (30 days for docs, 90 days for knowledge), pinned agent model, live backticked paths |
| Health checks | The set of commands run at the start of a session and before the final commit: three test suites, copy-drift check, map check, docs check, case validation, dataset verification |
| Pre-commit hook | The one git hook of the workspace. Runs the docs linter, the map checker and the case validator. Does not run tests |
| Session-end routine | The four steps that close every session: write state down, register structure, run health checks, commit |
| Template file | A tracked file with `<placeholders>` that is copied, then the copy is filled. The template itself never holds real values |
| Example file | A tracked, sanitized twin of a local file (`*.example.json`, `.env.example`) that shows the shape of the real file |
| Workspace map | `.github/workspace-map.json`: the single source of truth for folders, status and git state. Checked against the real folders |

## FAQ

### For newcomers

**1. Why does this workspace have four boxes and two kinds of git repository?**
Each box has a different owner, approval path and blast radius. The service layer ships to production and has a team around it, so it keeps its own repositories. The other boxes share one workspace repository. Mixing the rules would let an experiment end up inside a production branch (page 3 and page 6).

**2. I want to change a profile. Which file do I edit?**
Never the mirror. If the change is a deployed behaviour, edit the original in the service repository on a `fix/` or `feat/` branch and open a pull request after approval. If it is an evaluation hint, edit the editable owner under `ocr_eval_mlflow/config/` and run the copy sync. The decision tree is in [[Appendix A: Templates]].

**3. Why is my case folder not in git? Where is it backed up?**
Case folders are git-ignored on purpose, because they can hold customer-shaped data. They are **not backed up** by git. `docs/local-data-map.md` says to keep a separate copy of `cases/`, `knowledge/`, `deployments/` and `migrations/` if they must survive a disk loss. No automatic backup is documented.

**4. Where do I put my notes about a ticket?**
In `cases/<TICKET>/handoff.md` and `case.json`, and the lessons in the knowledge file. Never in `docs/`, and never as ticket progress in `docs/README.md`.

**5. Can I run an experiment in `OCR_AWS/`?**
No. The service layer holds deployed code and production config only. Experiments run from `ocr_eval_mlflow`, and the runtime data goes to `~/ocr_runtime/<project_id>/`.

**6. What is a worktree and why do I need one?**
A second working folder with its own branch, sharing the repository history. One worktree per ticket means two sessions never switch each other's branch, and nobody needs `git stash`. `service_worktree.py add --ticket <TICKET>` creates it (page 6, Appendix C).

**7. How do I know which dataset version is the newest?**
Ask the ledger, not the folder. `dataset_version.py list --dataset-dir <dir>` shows the chain; the newest is the last frozen descendant. A plan pins `<dataset folder>:<version>`.

**8. A checker says my doc is stale and I only changed a comment. What do I do?**
Read the page against the code, fix what is wrong, then set `last_reviewed`. Do not bump the date without reading, and do not change the checker. The maintenance guide says: fix the page, never the checker.

**9. I added a folder. What else must I do?**
Register it in `.github/workspace-map.json` with role, status, scope, data, git and purpose, set the map's `last_verified`, and run `check_workspace_map.py` in the same session. If the folder holds real data, add an ignore rule that keeps a README or `_templates/` tracked.

### For engineers

**10. Does a PASS from a checker mean everything is in sync?**
No. A PASS speaks only about what that script compares. At the time of writing, the project-copy checker defines its copy pairs in code for one project, so a PASS says nothing about the other project. Know each checker's scope (page 5).

**11. What does the pre-commit hook actually stop?**
It runs the docs linter, the map checker and the case validator for both projects, and blocks the commit if one fails. It does not run the tests, the copy-drift check or the dataset verification. Those are in the health checks. The hook is installed per clone; if you forgot to install it, it does not run.

**12. Can the hook be bypassed?**
Yes. `git commit --no-verify` skips it, and a plain terminal is outside the agent hooks. Bypassing needs the user's approval by rule; the agent hook asks before such a command. It is a prompt, not a lock.

**13. Why must tests run without a cloud profile exported?**
With a profile exported in the shell, the full test suite once reached the real cloud and 69 tests failed. After unsetting it, none failed. Run tests in a fresh terminal or with the variable unset (page 8, Case study 7).

**14. Why does the terminal rule forbid multi-line strings?**
Multi-line text typed through the assistant's terminal came out duplicated and was once written into a commit. Write the text to a file, check it with `wc -c`, then use the file (`git commit -F <file>`). A newly created script may print nothing on its first run; run it again.

**15. How do I undo a configuration push?**
At the time of writing there is no automatic rollback. Before a push, save the current item; to roll back, restore the file from git and push again. A rollback feature was planned and not built. The production push and rollback scripts are run by the user in their own terminal, never by an agent.

**16. Can two people (or two AI sessions) work on one ticket?**
Not in the same worktree: the helper refuses to create a worktree folder that exists, and git refuses to check out one branch in two worktrees. Open items for the next session go into the handoff.

**17. Do the agents change things on their own?**
They follow the same rules as people. They ask before push, pull request, cloud writes, deploys, deletes, tracker writes and e-mail. A few commands are denied outright (writing dataset version files other than through the dataset tool, and running the production push scripts). Everything else is allowed. See Appendix E.

### For directors and auditors

**18. How do we know the layout is under control?**
Three things run: the pre-commit hook (docs, map, cases), the health checks (tests, copy drift, dataset verification) and the session-end routine. A stale document or an unregistered folder fails by design. Page 5 lists every checker with its scope.

**19. What stops customer data from reaching git?**
The layout: real data folders, case folders, knowledge and secrets are git-ignored, and tracked files hold only counts, hashes, field names and ids. There is **no automatic scan of tracked file content**. Before a first push, scanning all tracked files and the history is a manual step (page 7).

**20. What is the biggest remaining risk?**
The honest list is on page 8 under "Known gaps": no CI gate for copy drift, a hook that does not run tests, hooks that protect only sessions using the agents, local-only records with no backup and no retention rule for runtime data. The biggest single one is that local-only folders have no history.

**21. Is there continuous integration?**
Not for the workspace repository at the time of writing. Two package folders hold an old CI workflow from their standalone days; the map marks them as inactive legacy. Checks are run by command and by the hook.

**22. Does the workspace repository have a remote?**
By rule, none unless the user adds one, and pushing needs approval. At the time of writing, the local clone has a remote named `origin`; check `git remote -v` for the current state. This series does not record its address.

**23. How is a number or a decision made traceable?**
Through hashes, ids and records: dataset versions have a ledger, cases have a checklist and recorded decisions, releases have an approval log, and tags freeze states before destructive steps. Values themselves are not stored in tracked files.

**24. Is the demo repository the production code?**
No. It is a small synthetic workspace with stdlib-only tools that show the same ideas. See [[Appendix H: Demo Repo Location and Mapping to Production]].

**25. Can a small team without agents or ledgers use this?**
Yes. Page 10 lists seven rules that need no tooling and a one-hour setup. Add the agents, ledgers and helper scripts only when a rule has been broken twice.

**26. What does not transfer to another repository?**
The names, the two projects and the cloud-specific scripts. What transfers is the structure: owner, home and checker for every artifact; copies with an overwrite and a compare command; ignore the contents and track the templates; a map that is checked; a hook; a session-end routine. How well it works for a larger team is not verified here: this workspace has one maintainer role and a small number of parallel sessions.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[5. One Source of Truth and Drift Checks]] | [[8. Case Studies: Incidents That Shaped the Layout]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
