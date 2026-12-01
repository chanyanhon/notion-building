# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake, and to diagnose a problem they describe. Every row has what goes wrong, why it hurts, and what to do instead. The rows come from incidents, lessons and rules of this workspace (docs, knowledge notes and agent rules), told without ticket labels, job ids or values. Where a cause was not established, the row says so. Do not invent additional mistakes or thresholds; point to [[Appendix E: Change and Approval Rules]] for what needs approval and to [[Appendix C: Command Reference]] for commands.

---

## Placement mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Putting scratch scripts, logs or value notes into a case's `data/` folder | `data/` is for the original document and `ground_truth_partial.csv` only. Notes with document values end up beside evidence | Scratch goes to `/tmp/<ticket>_scratch/`; copy only counts, field names and ids into `evidence/` |
| Creating ticket or session files in `docs/` | `docs/` is shared, tracked and public to the team. The docs linter rejects ticket-like file names for this reason | Ticket state goes to `case.json` and `handoff.md`; lessons go to `knowledge/` |
| Writing ticket progress into the repository README | A living document used as a diary once collected ticket notes and job ids, and forced a clean restart of history | Keep the README to repository-level facts; ticket progress lives in the local case handoff |
| Running experiments in `OCR_AWS/` | The service layer holds deployed code and production config only; an experiment file there is a risk for the next deploy | Run experiments from the experiment package; send results to the runtime folder |
| Keeping the tracking store, caches or reports inside the repository or a synced folder | Customer-shaped data sits where git commands act; a synced folder can overwrite files | Use `~/ocr_runtime/<project_id>/` and set `OCR_EVAL_PROJECT_ID` |
| Creating a folder and not registering it in the workspace map | The map checker fails ("exists but is not in the workspace map"), and nobody knows who owns it | Add an entry with role, status, scope, data, git and purpose, and set the map date in the same session |
| Putting knowledge templates inside the knowledge folder | The knowledge linter date-checks every file in that folder, so a template starts failing after 90 days | Keep templates in `docs/templates/knowledge/` |
| Adding a config copy to the analysis layer "just for this report" | The analysis layer has no config of its own; a hidden copy is a second truth with no checker | Read bundles and the registry from the project layer |
| Using the image the business unit attached instead of the original from storage | The business unit may crop or edit the image, so you analyse a different document | Fetch the original from storage and record its name, size and hash in the case |
| Keeping the only copy of a number in chat or in a scratch folder | The operating system cleans scratch folders; chat is not a record | Copy structured results into the case `evidence/` the same day |

## Copies and drift mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Editing the byte mirror by hand | The mirror test fails, and the next sync overwrites the edit. The original is still wrong | Change the original through its process, then run the sync script |
| Editing a project copy instead of the editable owner | The checker reports drift; `--write` then overwrites your edit | Edit the owner under `ocr_eval_mlflow/config/`, then re-sync |
| Changing a checker, bumping a date or adding a name to `ignored_names` to make a check pass | The check now says nothing, and the next reader trusts it | Fix the page or the file the check is about; the maintenance rule is "fix the page, never the checker" |
| Running a `--write` sync before reading the drift list | You may overwrite the side that was right | Run the check first, decide which side is right, then write |
| Syncing the mirror from a branch that is not merged | The mirror then holds unmerged config; failures show up later in unrelated tests | Sync the mirror and the project copies only after the merge, from `develop` |
| Not re-running the whole experiment test suite after a config change | A config that reached the mirror once added failures nobody saw | Run the full suite after every config edit and after every sync |
| Believing a PASS covers everything | The project-copy checker knows the copy pairs of one project; a PASS says nothing about the other | Learn the scope of each checker (page 5) and check the other project's copies by hand |
| Leaving an extra file in the mirror | `--write` copies but never deletes, so parity can stay broken ("mirror write completed but parity check failed") | Decide to remove the extra file deliberately, then re-run the check |
| Adding a copy with only one of the two commands | A copy without a compare command is the beginning of drift; one without an overwrite command gets edited by hand | Add both: the command that overwrites and the command that compares, exit code 1 on a difference |
| Choosing "the newest dataset version" by folder name, sort order or file time | You may compare against the wrong data and find out weeks later | Ask the ledger: the newest is the last frozen descendant in the parent chain |
| Pinning a dataset as `<version>:<dataset>` (swapped) | The newer-version check goes blind | Pin `<dataset folder>:<version>` and run `case.py validate` after pinning |
| Writing "the current version" by hand in several files | After a new frozen version, the old name stays in four places and runs use stale ground truth | Keep one active-version field, search for the old name after each new version, and let the ledger decide |
| Assuming the original is checked from the workspace | The workspace compares copies with originals; it never fixes an original | If the original is wrong, fix it by pull request in the service repository, then re-sync |
| Pushing cloud config from a ticket worktree or a feature branch | The cloud items are shared by every ticket; one push can overwrite another ticket's profile | Push only after merge, from a clean checkout of the merged branch, dry-run first, with the current item saved |

## Git mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| `git stash` or `git clean -f` where private ignored folders exist | Ignored files have no history; a stash that is dropped or lost has no second copy. This once nearly happened with evaluation data | Use a separate worktree to switch work; if checkout reports a path conflict, stop and preserve the files |
| Switching the main service checkout to another branch for a ticket | The checkout is shared by every parallel session | One worktree per ticket; the main checkout stays on `develop` |
| Committing on `develop` or `main` of a service repository | Those branches go to release; review is the control | Work on a `fix/` or `feat/` branch; merge is the service owner's step |
| Retrying a failing `git rebase` again and again | A rebase can fail deterministically on paths containing a literal `*`; retries only waste time | If the diffs do not overlap, use `git merge --no-edit` and note the workaround |
| Typing a multi-line commit message into the terminal | The text came out duplicated and was once written into the commit object | Write the message to a file, check it with `wc -c`, use `git commit -F <file>` |
| Amending or rewriting history in the workspace repository | Tags and records point to existing commits | Make a new commit; tag before anything destructive |
| Bypassing the pre-commit hook with `--no-verify` without approval | It is the only automatic guard on docs, map and cases | Fix what the hook reports; if you must bypass, ask the user |
| Pushing, or opening a pull request, without approval | Others see it, and it is hard to undo | Draft first, show it, ask, then act |
| Forgetting a tag before a destructive step | There is no named state to return to | Tag first; the maintenance guide calls tags "frozen history" |
| Leaving the service checkout on a feature branch at the end of a session | The next session starts from the wrong base | Leave it on `develop`; ticket work lives in the worktree |
| Starting work with a dirty `git status` you did not read | The changes may belong to another session | List the files and ask before you touch them; never reset, restore or clean work you did not create |
| Keeping the workspace and its git directory in a cloud-synced folder | The sync service once wrote old versions over new ones and reversed committed work on disk | Keep the git directory and the workspace outside synced folders; commit by explicit paths |
| Assuming the local branch equals the deployed code | Web and worker deployments can run different versions | Check the deployed version, logs and image history before blaming code |
| Deleting a tracked file and not checking `git status` afterwards | Deleted prompt and reference files under `.github/` once reappeared untracked; the cause was not established (possibly a restore by sync or an editor) | After deletions, run `git status` and decide again |

## Privacy mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Tracking a "development only" key in a test config | A real key stayed in history; it needed rotation, an access review and a team notice | Read keys from environment variables, track `.env.example`, and flag any key in review |
| Removing a secret in a new commit and calling it fixed | Git history keeps it | Rotate and revoke the key; if sensitive files were ever tracked, restart history from a clean commit and keep the old history in a bundle outside the repository |
| Putting document values in a handoff, knowledge file, PR, tracker comment or doc | Customer or patient data leaks to a wider audience | Use counts, hashes, field names and ids; the audit comment is the one approved place for values |
| Putting job ids and ticket labels into tracked documentation | The shared rules keep them out of tracked docs and agent files; the data map says ids are "fine anywhere", so people disagree | Treat local records as the place for ids; tracked files hold none |
| Committing sample documents of a new form without asking | They contain personal data | Ask first; if a commit is unshared, reset it and force-push with approval; use filter tools only if it spread over several commits |
| Ignoring the folder (`cases/`) instead of its contents (`cases/*`) | Git never looks inside an ignored folder, so the README and templates cannot be re-included | Ignore `folder/*`, re-include the README and `_templates/`, test with `git check-ignore -v` |
| Filling in a template file instead of a copy of it | The tracked template now holds real values | Copy, then fill the copy; the template stays placeholders only |
| Scanning only the diff before publishing | Privacy failures are slow; old lines in a living document carry the leak | Scan all tracked files and the history before the first push |
| Removing the remote locally and thinking the repository is unpublished | The hosted copy is still there | Set the hosted repository to private or delete it |
| Treating "ignored" as "backed up" | Ignored folders have no history and no backup | Decide where a separate copy of cases, knowledge, deployments and migrations lives |
| Tracking a manifest that lists customer file names | File names can identify customers | Track hashes and counts; keep the list local (one superseded manifest is ignored for this reason) |
| Disabling TLS verification to get around a proxy | It turns off the protection of the connection | Never disable it; use `aws sso login` and the SDK's regional endpoints, and ask the user to open the login URL |
| Trusting a value in a ground-truth file or a rule without checking it | A wrong value becomes a wrong rule that causes the error it was meant to measure | Verify the value first; when ground truth changes, check the profile for rules that force the same field |

## Documentation mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Setting `last_reviewed` without reading the page against the code | The date says "true"; the page may not be | Read, fix, then date. A stale page is a failure by design (30 days) |
| Leaving stale text with a warning instead of deleting it | Readers follow the old text; the linter cannot tell | Delete it; a git tag keeps the old version |
| Writing a fact in two places | They drift apart | One owner per fact; link to it |
| Backticking a path that does not exist, or renaming a file without updating pages | The docs linter fails on dead paths, and readers get lost | Update pages in the same commit as the change |
| Adding a script and not regenerating the scripts catalogue | The catalogue lies about what exists | Run `build_scripts_catalog.py` |
| Trusting legacy docs over the map and the guide | The map marks older package docs as unverified | Use the map, the shared rules and `docs/guide/` first |
| Writing a long guide nobody re-reads | It goes stale unnoticed | A short map and a short rules file beat a long guide |
| Forgetting to update the map's `last_verified` | The map checker refuses an old date | Update it in the same session as any folder or script change |
| Copying a generated or copied file and not checking it is not empty | A zero-byte rules file silently turns the rules off | After `cp` or `git commit -F` of a just-created file, check it with `wc -c` |
| Failing to record where a workaround lives | The next person re-discovers it | Put it in `docs/lessons.md` or the knowledge file, where people search |

## Sessions and handoff mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Leaving important state only in a chat | A new session cannot read it | Write the case, the handoff and the knowledge entry before you stop |
| Taking a business-unit or consumer-facing decision silently | The choice (empty value, type change, behaviour for stored jobs) is the user's | Ask, record with `case.py decide`; if the user is unavailable, record a default and list it as an open item |
| Calling a smoke test or one document an approval | Business units and production test elsewhere | Say what was verified and where; "local evidence, not production approval" |
| Two sessions working on one ticket | Branches and files collide | The worktree helper and git refuse a second checkout; open items go to the handoff |
| Creating files in a case without looking at sibling cases | Layout differs between tickets | Read a sibling case first; follow the case README |
| Skipping the session-end routine | Handoff, map and checks get out of date together | Run the checklist in [[Appendix A: Templates]] every time |
| Assuming an approval that was never given | A push, deploy or tracker write is hard to undo | Write each pending approval as an open item |
| Recording only what worked | Failed attempts are the expensive part to rediscover | Record failed attempts in the knowledge file, with date and evidence |
| Reading "pre-existing failure" as "not my problem" | After a big refactor, several turned out to be real leftovers | Read each assertion before you dismiss it |

## Tooling mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Running the test suite with a cloud profile exported | The suite reached the real cloud and many tests failed; the same tests passed with the variable unset | `unset AWS_PROFILE` or use a fresh terminal (or `env -u AWS_PROFILE`) before tests |
| Using bare `python` instead of the project's virtual environment | Another interpreter lacks the project's packages | Use `ocr_eval_mlflow/.venv/bin/python` |
| Using a here-document or a multi-line string in the terminal | Output got duplicated, shells hung, and one commit was corrupted | Create a real file, then run it with a one-line command |
| Expecting a new script to print on its first run | A newly created script often prints nothing the first time | Run it again before you assume it failed |
| Opening the experiment-tracking SQLite file directly | The rules forbid it; the docs do not spell out the reason (a live database is the usual risk) | Use the tracking client or the viewer |
| Piping a long test run through `tail` | The lessons say not to: a full service suite takes several minutes, and piped output shows nothing until the end | Redirect output to a file and read the file |
| Copying the hook but not installing it | The hook is not versioned with the git directory, so it never runs | Run `install_git_hooks.sh` once per clone, and again after the hook file changes |
| Writing a hook without `set -o pipefail` | `check \| tail` returns the exit code of `tail`, so a failing check does not block the commit | Keep `set -o pipefail`, as the workspace hook does |
| Letting an AWS command hang on the pager, or leaving a background job in a stopped state | It looks like a hang | Use `--no-cli-pager` or `AWS_PAGER=""`, and redirect stdin or run synchronously |
| Using `sed -i` the Linux way on macOS | It fails or edits wrongly | Prefer an edit tool; on macOS `sed -i` needs an empty-string argument |
| Writing a test fake that lacks an attribute the code uses | A test once passed on an error swallowed by a try block | Give fakes every attribute the code touches, and check that tests can fail |

## Key points

1. Most mistakes come from a missing owner, home or checker; add the missing one instead of adding a warning.
2. The expensive mistakes are the quiet ones: a stale copy, a stale pin, a silenced check, an unread diff.
3. Never edit a copy, a checker or a date to make a check pass.
4. Private by layout means: ignore the contents, track the template, keep values out of tracked files, and know that ignored does not mean backed up.
5. Before you stop: write the handoff, list the open approvals, run the checks.

---

Related: [[8. Case Studies: Incidents That Shaped the Layout]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix E: Change and Approval Rules]] | [[Appendix B: Glossary and FAQ]]

Back to [[Home]]
