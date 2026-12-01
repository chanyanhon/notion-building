# 6. Git Strategy for Two Kinds of Repositories

Navigation: Previous: [[5. One Source of Truth and Drift Checks]] | [[Home]] | Next: [[7. Privacy by Layout]]

---

**Time:** 8 minutes.
**Say this:** "We have two kinds of git repository and one rule set for each. The workspace repository is ours: one branch, small commits, tags before anything destructive. The service repositories belong to someone else's release process: branches, pull requests, and one worktree per ticket so nobody ever switches anybody's branch."

## Two kinds, two sets of rules

| | Workspace repository | Service repositories |
|---|---|---|
| Where | The workspace root: `ocr_eval_mlflow`, `ocr_eval_projects`, `ocr_eval_workbench`, `docs`, `.github` | `OCR_AWS/vision-document-ocr-service`, `OCR_AWS/ekyc_id_card_ocr` (each its own repository) |
| Ignored by the other | Ignores `OCR_AWS/` entirely | Not aware of the workspace |
| Branches | `main` only. No ticket branches | `develop` (integration), `main` (production), short-lived `fix/` and `feat/` branches |
| How changes land | Milestone commits straight on `main` | Pull request from a `fix/` or `feat/` branch, reviewed by the service owner |
| Remote | None by default; adding one is the user's decision | Yes, with its own release rhythm |
| History | Never amended or rewritten; tags freeze states | Normal team history; force-push only after explicit approval |
| Hook | One pre-commit hook (docs, map, cases) | The service team's own checks |
| Who owns it | The workspace maintainer | The service owner (the eKYC repository also needs its owner's approval before a branch is created, because it serves two countries) |

The split follows page 3: the service layer ships to production and has a team around it; the workspace layer is where we experiment and keep records. Mixing their git rules would let one session's experiment end up inside a production branch.

## The workspace repository

- **One branch, `main`.** A second branch in a repository that holds private-adjacent tooling and records only creates merge work. Ticket work happens in the service repository, not here.
- **Start clean.** `git status` must be empty before work starts. If it is not, list the files and ask: another session may own them.
- **Milestone commits.** Commit when a step that matters is finished (a config copy re-synced, a dataset ledger changed, a tool plus its tests). The message says what and why. The bug-fix agent prefixes ticket-related commits with a ticket label (`<TICKET>: <what and why>`) and puts workspace tooling in separate commits (`tooling(<TICKET>): ...`). No other message format is enforced.
- **Cases, knowledge and evidence never dirty `git status`**, because they are git-ignored (page 7). Only tracked changes are committed.
- **Tags before anything destructive.** At the time of writing there are about twenty tags. They name the state just before an action, for example before a folder consolidation or before an experiment with the agent setup. The maintenance guide calls tags "frozen history": never edited. Deleting stale text in a doc is acceptable because a tag keeps the old version.
- **The git directory lives outside the working folder** (and outside any cloud-synced folder). The working folder holds a small `.git` pointer file. One consequence: hooks are not versioned with the code, so the hook is copied in by an installer.
- **History was restarted before publishing.** When sensitive files may have been tracked once, the documented approach is a clean first commit with the old history kept as a `git bundle` outside the repository. Several bundle files exist next to the git directory; this chapter does not give their names.

### The pre-commit hook

Installed once per clone with `bash ocr_eval_projects/scripts/install_git_hooks.sh`. The installer asks git where its hook folder is (`git rev-parse --git-path hooks`), copies `ocr_eval_projects/scripts/hooks/pre-commit` there and makes it executable. It works with a separate git directory.

The hook runs `check_docs.py`, `check_workspace_map.py` and `case.py validate` for both projects. If any fails, the commit is blocked. It does **not** run tests, `sync_project_config.py` or `dataset_version.py verify` (page 5). Bypassing it needs the user's approval.

## The service repositories

- **Never commit on `develop` or `main`.** Work happens on a `fix/` or `feat/` branch created from a freshly fetched base.
- **Push and pull requests only after approval.** Pull requests are created with a helper script that requires an explicit confirm option, and the agent hook asks before it runs.
- **Leave the main checkout on `develop`.** Ticket work does not happen there.
- **Deployment scripts do not run from a ticket worktree.** Configuration pushes to the cloud happen only after the pull request is merged, from a clean checkout of `origin/develop`, and the production scripts are run by the user in their own terminal.

## Worktree per ticket

Why a worktree and not `git checkout`:

| Problem with switching branches in one checkout | What a worktree gives |
|---|---|
| Two sessions share one working folder; the second one's `checkout` changes the first one's files | Each ticket has its own folder and its own branch |
| Uncommitted work blocks `checkout`, and the usual escape is `git stash` | Nothing is stashed; the other folder is simply left alone |
| Ignored private files sit in the same folder as tracked ones | Switching is replaced by changing folders, so nothing untracked is ever moved |
| Two sessions can pick the same ticket | Git itself refuses to check one branch out in two worktrees |

The helper is `ocr_eval_projects/scripts/bugfix/service_worktree.py`. Commands and options, read from its argparse:

| Part | Meaning |
|---|---|
| `add`, `remove`, `show` | The three commands |
| `--ticket` (required) | The ticket label; the folder name is its lower-case form |
| `--project` | Which project's service repository to use (default: the JP project). The repository comes from `git.service_repo` in that project's local `bugfix_profile.json` |
| `--topic` | Optional suffix of the branch name |
| `--base` | Base to branch from (default `origin/develop`) |

What `add` does, in order:

1. Refuses if the worktree folder already exists ("another session may own it").
2. Runs `git fetch origin --prune`.
3. If a branch `fix/<ticket-lower>*` already exists, checks it out in the new worktree. Otherwise creates `fix/<ticket-lower>[-<topic>]` from the fetched base, never from a local branch.
4. Links the main checkout's `.venv` and `.env` into the worktree (only if they exist there).
5. Prints a small JSON record: worktree path, branch, base, base SHA.

What `remove` does: deletes the two links and runs `git worktree remove` **without force**, so git refuses when the worktree has changes. It does not delete the branch. `show` prints the worktree list of the service repository (it still requires `--ticket`, which it does not use). The folder lives at `OCR_AWS/_worktrees/<ticket-lower>`.

```mermaid
flowchart TB
  subgraph WS[Workspace repository: one branch]
    M[main: milestone commits] --> T[tags before destructive steps]
  end
  subgraph SVC[Service repository]
    D[develop checkout: stays on develop]
    R[origin/develop and origin/main]
    D -. fetch .-> R
    R -->|add: branch from fetched base| W1[worktree: fix branch, ticket one]
    R -->|add: branch from fetched base| W2[worktree: fix branch, ticket two]
    W1 -->|approved push, pull request| R
    W2 -->|approved push, pull request| R
  end
  WS -. ignores .-> SVC
```

## The never-do list, with reasons

The agent hook (`ocr_eval_projects/scripts/hooks/agent_hooks.py`) turns the risky commands below into an **ask**: the user must confirm. It is a prompt, not a lock, and it only applies in sessions that use the agents.

| Never | Because | Backstop |
|---|---|---|
| `git stash` or `git clean -f` where private ignored folders exist | Ignored folders have no history. A branch switch once stashed private evaluation files and they had to be restored by hand | Hook asks |
| Reset, restore, checkout `--` or stash work you did not create | Another session may own it | Hook asks |
| Commit on `develop` or `main` of a service repository | Those branches go to release; review is the control | Convention, review |
| Switch or reset the main service checkout for ticket work | It is shared by every parallel session | Worktree design |
| Use `--force`, or remove a worktree another session owns | You would destroy someone's open work | Script refuses; hook asks on removal |
| Amend or rewrite history in the workspace repository | Tags and records point to it | Hook asks on amend |
| `--no-verify` | The hook is the only automatic guard on docs, map and cases | Hook asks |
| Push, create or abandon a pull request without approval | Others see it; hard to undo | Hook asks |
| A multi-line commit message typed into the terminal | Corrupted text was once written into a git object. Write a file and use `git commit -F` | Convention |
| Retry a failing `git rebase` again and again | A rebase can fail deterministically on paths with a literal `*`. Use `git merge --no-edit` if the diffs do not overlap | Convention |
| Run pytest in a shell with a cloud profile exported | Tests then talk to the real cloud (page 8) | Convention: `unset AWS_PROFILE` |

## Who may do what

| Action | Agent in a session | Workspace maintainer | Service owner |
|---|---|---|---|
| Commit on workspace `main` | Yes, tracked changes only, after a clean `git status` | Yes | No |
| Tag before a destructive step | Yes | Yes | No |
| Create a worktree and a `fix/` branch | Yes (PH: ask the owner first) | Yes | Yes |
| Commit on a `fix/` branch in its worktree | Yes | Yes | Yes |
| Push, open or abandon a pull request | Only after approval | Yes | Yes |
| Merge into `develop` or `main` | No | No | Yes |
| Remove a worktree | Only after approval | Yes | n/a |
| Force-push, rewrite published history | No | Only with explicit decision | Their decision |

## Key takeaways

1. Two kinds of repository, two rule sets: the workspace has one branch and milestone commits; service repositories use branches, pull requests and review.
2. One worktree per ticket replaces branch switching, so parallel sessions cannot disturb each other and nobody needs `git stash`.
3. Tag before anything destructive; never rewrite the workspace history.
4. Each "never" has a reason in an incident; the hook turns the dangerous commands into a question for a human.
5. The hook is one guard among several: it does not run tests, and worktree cleanup is manual (page 8).

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[5. One Source of Truth and Drift Checks]] | [[8. Case Studies: Incidents That Shaped the Layout]] | [[Appendix E: Change and Approval Rules]]

Navigation: Previous: [[5. One Source of Truth and Drift Checks]] | [[Home]] | Next: [[7. Privacy by Layout]]
