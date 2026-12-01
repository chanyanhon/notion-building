# 8. Case Studies: Incidents That Shaped the Layout

Navigation: Previous: [[7. Privacy by Layout]] | [[Home]] | Next: [[9. Live Demo: The Artifact Map Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Every rule in this layout has a scar behind it. These are eight incidents, with what they cost and what we changed. None of them was a clever attack; all of them were ordinary working days. At the end I will also tell you what we still do not solve."

> Before presenting: no ticket labels, no job ids, no values. Incidents are told by what happened, not by who or which ticket.

Pick two incidents for the 30-minute path (suggested: 1 and 3). Use all eight for the extended path.

## Incident 1: the sync service that wrote the past over the present

**What happened.** The workspace lived in a cloud-synced folder. Tracked files began to show as modified although nobody had edited them. The diff reverted a refactor that was already committed and pointed at paths that did not exist any more.

**What it cost.** Confusion about what was really on disk, and the risk of committing stale files over newer ones. The documentation records no lost commit.

**What was really wrong.** The sync service wrote older versions of files back over newer ones, and the file times were later than the commit that introduced the newer layout, so they looked fresh.

**What we did.** Moved the workspace and the git directory outside the synced folder. Handling rule for a suspicious diff: do not commit it, save the diff as a patch, compare with the last commit, ask the owner, then restore. Commit your own work by explicit paths. Move checklist: copy (not move), compare with a checksum dry run, rebuild virtual environments, because paths are embedded in them.

**Lessons.**
- Git and a sync service are two writers on the same files. Keep git folders out of synced folders.
- "Modified but nobody edited it" is a symptom, not a mystery.
- A second checkout that shares the git directory shares its HEAD and index: commit from one place only.

## Incident 2: the commit message that arrived corrupted

**What happened.** Multi-line text sent through the terminal (a here-document, a multi-line `-c` argument, a commit message with line breaks) came out duplicated and interleaved. In one case the garbled text was written into the commit itself, not only into the screen echo.

**What it cost.** A polluted commit, and shells that hung waiting for input.

**What was really wrong.** The terminal path used by the assistant corrupted multi-line input. The damage was real because git stored what it received.

**What we did.** A shared rule: write multi-line content to a real file first, then run a one-line command (`git commit -F file`, or run the script). Check the new file with `wc -c`. A newly created script may print nothing on its first run: run it again.

**Lessons.**
- The tool you type through is part of the system. Test it before trusting it with history.
- Prefer rules that make the dangerous input impossible (use a file) over rules that ask for care.

## Incident 3: the key in the history

**What happened.** A real gateway key for a development environment was found in a test configuration file in a service repository's branch history.

**What it cost.** A rotation and notification checklist: revoke the key, update local environment files, tell the team, check build-pipeline secrets, flag the repository to secret scanners.

**What was really wrong.** A configuration file was tracked as a "quick reference" for all environments. The key was assumed to be low risk because it was for development only, and there was no hook to catch secrets.

**What we did.** Keys now come from environment variables; the tracked configuration holds nulls; a committed `.env.example` documents the variable names. A rule that reviewers flag any key, password or token in configuration. The key value is deliberately not written in any documentation.

**Lessons.**
- "Only a dev key" is not a reason to track it.
- Removing a secret from the latest commit does not remove it from history.
- Optional hardening (a secret-scanning hook) was written down but not made mandatory; see the gaps below.

## Incident 4: the stash that nearly took the private data with it

**What happened.** While switching branches in a service repository, private evaluation files (data, outputs, manifests) were swept into a stash. They sat in that stash until they were restored to the right branch and verified as ignored.

**What it cost.** A recovery, and a close call: ignored files have no history, so a stash that is dropped or lost has no second copy.

**What was really wrong.** The private files lived in the same folder as the tracked code, and `git stash -u` and `git clean -fdx` treat untracked files as disposable.

**What we did.** Never stash or clean where private ignored folders exist. Use a separate worktree for a branch switch; if checkout reports a path conflict, stop and preserve the files. Later this became the worktree-per-ticket design (page 6), and the agent hook asks before stash, clean and reset.

**Lessons.**
- "Untracked" and "unimportant" are different things.
- The safest branch switch is not to switch.

## Incident 5: the rebase that failed on a star

**What happened.** `git rebase` failed with "would be overwritten" on a file that was byte-identical in both places, and failed the same way on every retry.

**What it cost.** Several wasted attempts on work that had no real conflict.

**What was really wrong.** Some tracked files have a literal `*` in the path, a naming convention of the configuration store's sort keys. The rebase safety check appears to treat the `*` as a pattern and flags a false overwrite. (This is our reading of the behaviour; we have not traced it into git itself.)

**What we did.** If the file-level diffs between the branches do not overlap and the rebase keeps failing, use `git merge --no-edit`. Do not keep retrying the rebase.

**Lessons.**
- A deterministic failure with a clean working tree is a clue about the tool, not about your work.
- Record the workaround where the next person will search for it. The trade-off is a merge commit instead of a linear history.

## Incident 6: the same version number in many places

**What happened.** After a new frozen dataset version was released, several files still named the old one: the project's local profile, a README, a guide reference and constants in the analysis package. Runs and checks used the old set for weeks.

**What it cost.** Comparisons against a stale ground truth, found late.

**What was really wrong.** "The current version" was written by hand in many places, and people also guessed the newest version from folder names, sort order or file times.

**What we did.** The newest version is the last frozen descendant in the parent chain of the dataset ledger, never a name or a date. A tool lists and verifies the chain. After a new frozen version: update the one active-version field in the project profile, search for the old name, and run the case validator after pinning. A plan pins "dataset folder : version", and an older version needs a recorded decision.

**Lessons.**
- A fact that must be right in many places belongs in one place plus a checker.
- Ask the ledger, not the folder name.

## Incident 7: the test run that called the real cloud

**What happened.** A cloud profile was exported in a persistent terminal for a local smoke test. The full test suite was then run in the same shell, and 69 tests failed. The same tests passed after the variable was unset.

**What it cost.** Time spent investigating "failing tests". Also a risk: the test setup reached real configuration and secret services during collection.

**What was really wrong.** Nothing in the code. The exported profile made the application's start-up code use real credentials instead of the mocked path the tests assume. This is the mirror image of an older problem, where tests failed because no credentials were present.

**What we did.** Rule: `unset AWS_PROFILE` before running tests, or run them in a fresh terminal (the bug-fix agent runs the full suite with `env -u AWS_PROFILE`). A related habit: after a big refactor, read each "pre-existing" failure's assertion. Several turned out to be real leftovers (dead keys, renamed envelopes, a manual helper collected as a test).

**Lessons.**
- The environment is an input to your tests. Name the variables that change behaviour.
- "Pre-existing" is a claim to check, not a reason to skip.

## Incident 8: the log that grew into a leak

**What happened.** Before the first publication, a review of tracked files found that the state log in the main README had accumulated ticket notes and job ids over time.

**What it cost.** A clean-up before publishing, and a decision to restart history from a clean first commit with the old history kept as a bundle outside the repository.

**What was really wrong.** A living document was used as a diary. Nobody scanned old content because each edit looked small.

**What we did.** Ticket state moved to the local case handoff; the README keeps repository-level facts only. The docs linter now rejects ticket-like file names in `docs/`. The pre-publish scan (page 7) covers all tracked files and the history.

**Lessons.**
- Privacy failures are slow. Scan the whole file, not the diff.
- Give each kind of note one home (page 2) and the diary stops growing in the wrong place.

## Known gaps and trade-offs

We list these so you can decide what to copy. Each has a compensating control.

| Gap or trade-off | Why we live with it | Compensating control |
|---|---|---|
| No CI workflow in the workspace repository; copy drift is found by a command, not by a gate | The workspace is a small, single-maintainer repository without a build server | Pre-commit hook for docs, map and cases; health checks before the final commit; the mirror test in the experiment suite |
| The hook does not run tests, project-copy drift or dataset verification | Keeping the hook fast keeps people from bypassing it | The same checks are in the health-check list, and the session-end routine repeats them |
| The hook is copied per clone and is not versioned with the code | The git directory sits outside the working folder | An installer script; the maintenance guide says to run it once per clone |
| The project-copy checker covers one project | The copy pairs are defined for that project in code | Know the scope; check the other project's copies by hand |
| Worktree cleanup is manual | An abandoned session may still hold uncommitted work | `remove` refuses when the worktree is dirty; the agent hook asks before removal |
| Hooks only protect sessions that use the agents; they ask, they do not block | A plain terminal is outside their reach | The shared rules, the pre-commit hook and the habit of tagging |
| Local-only folders (cases, knowledge, releases, deployments) have no history and no backup | Privacy by layout means git cannot hold them | The rule to keep a separate copy of what must survive a disk loss |
| No retention rule for runtime data | Old runs hold evidence and may be needed for reproduction | The runtime folder is outside the repository; scratch is disposable after results are copied |
| No automatic scan of tracked content for ticket ids or secrets | A scanner needs tuning to avoid false alarms | The manual pre-publish scan; the optional secret-scanner hook is documented, not installed |
| Automated rollback of cloud configuration was planned, not built | Pushes are rare and run by a person | Save the current item before a push; rollback is "restore from git, then push again" |

## Key takeaways

1. Rules here come from incidents; each "never" in page 6 and each ignore rule in page 7 has one behind it.
2. Most incidents were environmental (sync, terminal, exported variables), so the fixes are layout and convention, not heroics.
3. When a fact exists in many places, give it one home and one checker.
4. State the weaknesses openly with the compensating control; a team that knows its gaps does not trust the wrong guard.
5. Write the workaround where the next person will search for it.

---

Related: [[1. Why a Multi-Component Repo Feels Overwhelming]] | [[6. Git Strategy for Two Kinds of Repositories]] | [[7. Privacy by Layout]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Privacy by Layout]] | [[Home]] | Next: [[9. Live Demo: The Artifact Map Demo Repo]]
