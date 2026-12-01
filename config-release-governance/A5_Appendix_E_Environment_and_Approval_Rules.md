# Appendix E: Environment and Approval Rules

Navigation: Previous: [[Appendix D: Release Gate Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "may I run this", "who runs this", "does this need approval", "is production really read-only", "who changes the Jira status" and "when is a freeze in force". It separates three kinds of statement: rules written in the repository (the shared instructions file `.github/copilot-instructions.md`, the BU Bugfix agent file, the release agent file and the hook script `ocr_eval_projects/scripts/hooks/agent_hooks.py`), guidance of this series and demo choices. Everything was read on 2026-11-27. A hook is a second line of defence, not an access-control boundary: it matches command text, and we did not test every way a command can be written. Whether the production login is a read-only cloud role was not verified from the repository. Do not quote account ids, profile names, table names or host names; they are in the project profile file, not here.

---

## 1. Where each statement comes from

| Statement | Source | Status |
|---|---|---|
| Ask before push, pull request create or abandon, database write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers | Shared instructions file | Repository rule |
| Decisions that face a consumer or the BU are the user's, asked and recorded | Shared instructions file | Repository rule |
| Never publish document values, customer data, tokens or credentials | Shared instructions file | Repository rule |
| No approval claim from a smoke test, one document or a local run | Shared instructions file | Repository rule |
| The environment is set per command, SSO login by the user, never disable TLS verification | Shared instructions file | Repository rule |
| Production writes belong to the user; the assistant never runs the push or restore scripts of the release kit | Release agent, Principle 4 | Repository rule, also enforced by a hook |
| Push from a clean checkout of the merged branch, never a feature branch or a ticket worktree | BU Bugfix agent Phase 4, release agent G5 | Repository rule |
| Freeze rule | BU Bugfix agent Phase 7, release agent G5 | Repository rule |
| Jira statuses move one step at a time, each with the user's confirmation | BU Bugfix agent Phases 4 and 8 | Repository rule |
| Read-only production for the assistant | The two agent files and the hook | Procedural rule; the cloud role is not verified |
| The same exported login steers push scripts and tests | Case AN and the push scripts' lack of an environment argument | Verified in the code of the scripts and in the notes of the case |
| Backup before every push, pinned once for production | Both agents | Repository rule |

## 2. The ask-before list

The shared instructions list the actions that need the user's confirmation. The hook turns most of them into a prompt for the user.

| Action | Rule `[RULE]` | The hook (what we read) |
|---|---|---|
| `git push` | Ask | Asks |
| Create a pull request | Ask: a dry run first, then `--confirm` after approval | Asks on `open_pr.py ... --confirm` |
| Push profiles or feature configs | Ask; user runs production | Asks on the init scripts unless `--dry-run` is present in the command |
| Direct database write through the cloud command line (put, delete, update, batch write) | Ask | Asks |
| Deploy (function update, container service update, application-configuration deployment) | Ask | Asks on those command forms |
| Delete files or branches, `rm -rf`, `git reset --hard`, `git clean`, `git stash`, `git restore`, discarding checkout, amending a commit, removing a worktree | Ask | Asks on each pattern |
| Bypass git hooks (`--no-verify`) | Never without the user's approval | Asks |
| Commit, merge, cherry-pick or revert on the service repository's develop, main, master or a sandbox branch | Never | Asks |
| Change a ground-truth dataset version | Ask: each of `new`, `add-change`, `apply`, `freeze` | Asks; writes to dataset version files by other means are denied |
| Send documents to production | Only an exact approved run (label and document set) recorded in the approval log | Asks on the production test script unless the command is a check or a list |
| Write to Jira or Confluence (comment, status change, edit, create, update) | Ask | Asks on those tool names |
| Edit the agent files or the hook scripts | Ask | Asks |
| Send email | Ask | Not covered by the hook; drafts only |
| Load or unload schedulers | Ask | Not covered by the hook |

Denied by the hook (the user runs them in their own terminal): the production config push script, the production rollback script and the chain script of the release kit, when started with a shell or `source`. This matches Principle 4 of the release agent: a typed confirmation word does not protect against an agent that can type it.

Not covered by the hook that we found `[GUIDANCE]`: a push through a script that is not one of the named ones, a push written in a language other than the patterns expect, and anything the user does outside the agent. The rule, not the hook, is the guard.

## 3. Who runs what

| Step | DEV | UAT | PROD |
|---|---|---|---|
| Read-only checks (comparison with git, backup scan, trace, promotion check) | Assistant | Assistant | Assistant, only read-only steps and with a valid login; trace and snapshot scripts accept `prod` but were not tested there |
| Backup before a push | Assistant after approval (case evidence folder) | Assistant after approval | The user or the kit's read-only scan; pinned once |
| Dry run of the push | Assistant after approval | Assistant after approval | Assistant prepares, the user reviews |
| The config push | The assistant after approval, or the user | The same, one ticket at a time | The user only |
| The restore | The assistant after approval, or the user | The same | The user only |
| Code deploy | The deploy tool; the user triggers or confirms | The same | The user, in the deploy tool |
| Pull request create and merge | Created by the assistant after approval; merged in the repository host by the user | Same | Created or drafted; merge type chosen by the user |
| Sending documents | Assistant for a real job per ticket, one job | Assistant for the UAT runs of the plan | Only an exact approved run, recorded in the approval log |
| Jira status change | The user confirms each step | The user confirms | The user; what happens to Jira after production is a team rule |
| The release decision | n/a | n/a | The user: go, no-go, rollback |
| Back-merge pull requests | The user | The user | The user |

Branch and source for the push `[RULE]`: a clean checkout of `origin/develop` (DEV), of `origin/uat` after the promotion (UAT), and for production one commit pinned by the dry run. Never a feature branch or a ticket worktree. One ticket at a time; if another session is pushing to the same environment, wait and ask.

## 4. Read-only production is procedural

What we verified `[RULE]`:
- The release agent: read-only production steps (backup scan, verify, dry run) are allowed with a valid production login; production writes belong to the user; the agent may send test documents to production only for an exact run the user approved in the session.
- The hook denies the agent the production push, rollback and chain scripts, and asks before the production test script runs.
- The BU Bugfix agent describes the production profile as read-only for the assistant.

What we could not verify:
- Whether the production login used by the assistant is a read-only role at the cloud level. The release agent lists "a production read-only SSO profile for monitoring" among its planned improvements, which suggests one may not exist for monitoring; the BU Bugfix agent describes the profile as read-only. They are not the same statement.
- Whether the trace and snapshot scripts work with the production login.

Guidance `[GUIDANCE]`: ask DevOps for the permissions of the production login, and record the answer in the release record. Until then state the rule as "procedural: by rule and by a hook, not by role".

## 5. Environment is chosen by the login

`[RULE]` and verified in the push scripts: none of the init scripts has an environment argument; the credentials and the default table names decide the target. `check_dynamodb.py` has no login option either. `compare_deployed_config.py` takes a profile and sets it for itself.

The same exported login steers the tests (Case AN): a full test suite run in a shell with a cloud login exported reached the real service and failed 69 tests; with the login unset the same test file had 0 failures. The release agent applies the lesson in its own commands: set the login inline for the one command that needs it (the profile check against UAT), and run the matrix runner with the login unset.

| Habit `[GUIDANCE]` | Why |
|---|---|
| Never export a cloud login for a whole session | The next script or test will use it without asking |
| Set the login inline for one command | The environment is then visible in the command |
| Check the active login with a read-only call before any write | The dry run does not show the environment |
| Unset the login before the test suite | Otherwise tests reach the real service (69 failures in Case AN) |
| Never paste a profile name into chat or a ticket | It names an account |

## 6. Jira status gates

Jira enforces a fixed sequence that cannot be skipped: REQUIREMENT DONE, In Progress, Dev Test, Dev Done. The BU Bugfix agent moves one step at a time, each after the user's confirmation, after reading the current status and the available transitions.

| Situation | Status the case allows |
|---|---|
| Work on the ticket starts (confirmed with the four-line start reply) | In Progress |
| Code and config both deployed in DEV, read-back diff clean, a real job verified, and the Jira comment posted | Dev Test |
| We retested the ticket in UAT with a real job and the closing step is reached | Dev Done |
| Only code or only config deployed, or a test failed | No change; say what is missing |

Never used for this workflow: To Do, Done, Cancel or any other transition; never backwards without the user's explicit instruction. The business unit's retest is not part of the workflow: the PM handles the BU and closes the ticket. For a production release, status moves are the user's decisions; what happens to Jira after production is a team rule, so the release agent asks. A Jira comment may hold a UAT audit table with real values only in the one approved exception of the bug-fix procedure; never in git, knowledge or chat.

## 7. Freeze rule

`[RULE]`: while a develop-to-uat pull request or a back-merge request is open, no other pull request completes into `develop` or `uat` (bug-fix agent). The release agent adds `main`: from the first pull request until verification, no other pull request completes into `develop`, `uat` or `main`. Reason: it would change the source or the target and break the fast-forward, or add a commit to a promotion nobody reviewed.

| Check | When |
|---|---|
| The freeze starts | At the first pull request of the promotion or release |
| After a completed promotion, `git rev-parse origin/develop origin/uat` shows the same hash | Immediately after completion; if not, stop and tell the user |
| For production, `origin/main` contains `origin/uat` | After the merge, before the code deploy |
| The freeze ends | After verification (release; release agent) or after the back-merge (promotion). `[GUIDANCE]` "the freeze ends after the back-merge" is guidance of this series, not written in either agent file |

If `main` has commits that `uat` lacks, the pull request `uat` to `main` is a merge without fast-forward, never a squash, and `main` is merged back into `uat` and `develop` by the user afterwards. A merge style that rewrites commits leaves copies with new hashes and makes the next promotion check say BLOCKED.

## 8. Approval records

`[RULE]` (approval log form): every production write (push, restore), every send of documents to production, the pull request `uat` to `main`, every Jira status change and every Jira comment each need their own row. An approval for one step does not cover another. A row holds exactly what was approved (step with commit id, run id, document set or backup id), the approver, the channel, the time, conditions and a valid-until.

A decision taken as a safer default because the user was unavailable is marked `default` and listed as an open item; it is not an approval. Never claim approval from a smoke test, one document or a local run.

## 9. Quick decision table

| Question | Answer |
|---|---|
| May the assistant run the dry run of a push? | Yes, after approval in DEV and UAT; in production it prepares it and the user reviews |
| May the assistant run the push in DEV? | After approval, from a clean checkout of the merged branch, one ticket at a time |
| May the assistant run the push in production? | No |
| May the assistant send test documents to production? | Only an exact run approved in this session and recorded |
| May I push from my ticket branch because nobody else is working? | No |
| Do I need approval to read back a push? | The read-only comparison is allowed; the second backup follows the same approval as the first |
| May the assistant change a Jira status? | Only the next step, after the user's confirmation |
| May I quote a document value in a ticket comment? | Only in the one approved exception; never elsewhere |
| Is the production login read-only? | By rule yes; at the cloud level not verified |

---

Related: [[4. The Three Environments and the Promotion Path]] | [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix D: Release Gate Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Release Gate Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
