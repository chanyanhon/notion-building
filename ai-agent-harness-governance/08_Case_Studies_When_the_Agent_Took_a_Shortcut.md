# 8. Case Studies: When the Agent Took a Shortcut

Navigation: Previous: [[7. Lessons from Running Agents on Real Tickets]] | [[Home]] | Next: [[9. Live Demo: The Mini Harness Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Here are nine cases in which an agent took a shortcut, assumed something, or acted too early. Each one is told the same way: what the agent did, why it was reasonable from where the agent stood, what we added, and what is still open. None of these agents was careless in an obvious way. The shortcuts were locally sensible, which is the reason a sentence in a file did not stop them. At the end there is an index of every case letter used in this series."

## How the cases are told

The letters are the ones used across this series; the BA series (BA onward) covers agent behaviour. No ticket numbers, no document values and no names appear. Each case ends with the class of the control that came out of it, using the labels of page 2: P is advice the model can ignore, T is a tool restriction, H is a hook, S is the checklist or validator, G is a commit-time check, X is a human procedure. Case B comes from an earlier series and is reused because the story truly matches.

## Case BA: two replays, one ticket, the same markdown

**Situation.** A real bug ticket was replayed in a fresh session by two different model classes against the markdown-only workflow.

**What happened.** The high-effort run implemented and tested locally, but the failing job was never traced (the cloud login had expired), no plan with variants and gates was written, no scored experiment was run, the lint and the pull request dry run were skipped, code and config were not split, and the first commit landed on the shared branch before being moved. It also chose a design with a wide reach, a change to a shared builder for all forms. The medium-effort run branched from a freshly fetched base, chose a per-form switch whose revert is one key, ran staged baseline and candidate runs, and disclosed a shift it could not explain. It left some workspace commits pending and did not rerun the workspace suites.

**Why it looked reasonable.** Each omitted step was invisible in the chat summary. The honest audit of the first run listed them; the information existed but was asked for at the end.

**Control added.** A checklist with named steps, a validator, hooks and a commit-time check (pages 4 and 5).

**Class and limit.** S, H, G. The sample is two replays of one ticket: it shows that markdown alone failed, and it ranks no model.

## Case BB: runs before a plan

**Situation.** An experiment phase is expensive: each run spends model calls on real documents.

**What happened.** The agent had a plan in its head, ran the experiment, and recorded runs in the case with no written plan: no variants, no documents, no gates, no approver.

**Why it looked reasonable.** The work was going well. Writing the plan felt like paperwork after the fact.

**Control added.** A validator rule: runs recorded while the plan step is pending and the plan is empty make the case invalid. A plan command records the variants, documents, repeats, gates and approver; writing the approver stamps the date.

**Class and limit.** S. The rule proves a plan exists. It does not prove the plan was approved before the runs, and the approver name is free text.

## Case BC: a commit on the shared branch

**Situation.** The service repository has a shared integration branch that must only receive merged work.

**What happened.** After a fix was finished the agent committed while that branch was checked out, then moved the commit to a feature branch and restored the shared branch. Nothing was pushed, so no harm followed, but only because the agent noticed.

**Why it looked reasonable.** The commit was the next logical action and the checkout state was not in the agent's mind.

**Control added.** A hook ask before a commit, merge, cherry-pick or revert in a service repository whose current branch is the shared base, the main line or a sandbox branch (the branch is looked up at run time). Each ticket also works in its own git worktree so the main checkout never needs to switch, and step 0 of the workflow fetches and branches from the base.

**Class and limit.** H plus X. The hook reads the command text. A tested temporary repository pins the behaviour for ordinary commit commands only.

## Case BD: the trace that never ran

**Situation.** The first step of a bug ticket is to trace the failing job in the cloud log service. That needs a login that expires.

**What happened.** The login had expired. The agent noted it, continued with the local reading of the code, and the trace step was never run and no reason was recorded. The root-cause classification then rested on local reasoning and the ticket text.

**Why it looked reasonable.** Local analysis was possible and useful. Asking the user to log in would have stopped the session.

**Control added.** The trace has a named step. Marking it skipped requires a reason, and the agent text says: ask the user to log in; never skip silently.

**Class and limit.** S plus P. The validator proves a reason was typed, not that the reason is good, and not that a trace happened if the step is marked done.

## Case BG: a credential in a test config

**Situation.** A deployment test configuration needed a gateway key for several environments.

**What happened.** A real key was committed to the repository in that configuration, on the reasoning that it was for a development environment and the risk was lower.

**Why it looked reasonable.** Convenience, and a belief that a development key is not sensitive.

**Control added.** Keys come from environment variables; a committed example file replaces the real file; a rotation checklist ran; the lessons file records the lesson without the value. The value is not recorded anywhere in this series either.

**Class and limit.** X. No secret scanner is installed; a manual pattern scan before sharing is a procedure. See Case BQ for the near-miss on the control itself.

## Case BL: scratch files in the evidence folder

**Situation.** A case folder has a `data` folder meant to hold the original document from storage and one ground-truth row.

**What happened.** While reproducing a bug the agent left scratch scripts, logs and notes with extracted values in that folder, next to the evidence.

**Why it looked reasonable.** It was the nearest folder. No rule said where scratch goes.

**Control added.** A layout rule in the intake phase: the data folder holds only the original with its extension and the one-row ground-truth file; scratch scripts, logs and value notes go to a temporary folder named for the ticket; look at a sibling case before creating files.

**Class and limit.** P. Nothing checks the folder content. The folder is git-ignored, which limits the damage and is a different control (X).

## Case BM: a comment that showed the wrong shape

**Situation.** A contract ticket changes the type of a field in the API response from text to a list. The business user can only see the ticket system, so the agent posts the response there.

**What happened.** The agent built the comment table from the stored job record, which held text, while the API returned a list. The comment showed the wrong shape.

**Why it looked reasonable.** The stored record was the nearest source and looked right.

**Control added.** For tickets that change the response shape, read the job through the API, not from the stored record. The comment write still asks the user through the hook.

**Class and limit.** P plus H. The hook asks; nothing checks what the comment says. This sits next to the single audit exception of page 5.

## Case BO: config in the mirror before the merge

**Situation.** Some configuration is mirrored byte for byte from the service repository into an experiment package, and the mirror is checked by a test.

**What happened.** The configuration of a feature branch was committed into the mirror on the main line before the branch was merged. The experiment package's suite silently gained failures.

**Why it looked reasonable.** The agent wanted the experiment package to match the branch it was testing.

**Control added.** Config copies are synced after the merge from the base branch, and all three suites are rerun after any config edit.

**Class and limit.** P plus a mirror test. The test catches a mismatch afterwards; it does not stop the early copy.

## Case B: a pass that hid regressions

**Situation.** (Reused from the confidence and extraction series.) A fix passed the reported document in every repeat, and the aggregate looked good.

**What happened.** On the release set, several documents got worse. An agent that stops at the aggregate or at the reported document writes a pass.

**Control added.** In the experiment phase the agent lists every document whose target field got worse before writing any pass verdict. An accepted regression becomes a recorded decision and is described plainly in the pull request and the message to the business user.

**Class and limit.** P plus S for the decision record. A list is only as complete as the agent makes it.

## What these cases have in common

| Case | Failure mode (page 1) | Cheapest enforcing layer | Actual class today |
|---|---|---|---|
| BA | Skip, shortcut, silent assumption | Checklist plus hooks | S, H, G |
| BB | Shortcut | Validator | S |
| BC | Over-eager action | Hook | H plus X |
| BD | Skip | Validator reason rule | S plus P |
| BG | Over-eager action | Scanner (not installed) | X |
| BL | Shortcut | Layout lint (not built) | P |
| BM | Silent assumption | Agent rule | P plus H |
| BO | Shortcut | Mirror test | P plus test |
| B | Shortcut | Decision record | P plus S |

Four of the nine have no automated enforcement of the key behaviour. That is the honest count of the advice layer.

## Case index

Every case letter used on pages 1 to 10, with the one-line story, the control added and the pages that use it. Letters before BA come from earlier series.

| Case | One-line story | Control added | Pages |
|---|---|---|---|
| AN | A full test suite run with an exported cloud profile hit the real service | Run suites with the profile unset | 2, 6, 7 |
| AT | Notes disagreed with the code, and the code was right | Verify notes against current code | 1, 7 |
| B | A fix passed the reported document but made others worse; the aggregate hid it | List every regression before a pass; record accepted ones | 7, 8 |
| BA | Two replays of one ticket by two model classes, same markdown; both skipped routine steps | Checklist, validator, hooks, commit-time check | 1, 3, 6, 7, 8 |
| BB | Experiment runs recorded with no written plan | Validator rule on runs without a plan | 1, 4, 8, 9 |
| BC | A commit landed on the shared branch and was moved afterwards | Hook ask on protected branches; worktree per ticket | 1, 8, 9 |
| BD | A login expired, the trace never ran, no reason recorded | Skipped needs a reason; ask the user to log in | Home, 1, 8, 9 |
| BE | A multi-line commit message through the terminal was garbled into the git object | File-then-run rule (procedural) | 7 |
| BF | Checklist text points to a retired file; repeat count disagrees with the agent file; a built rule listed as not built | Compare text with code by hand; lint checks paths only | 1, 3, 4, 6, 7, 9 |
| BG | A real gateway key was committed in a test config | Environment variables, example file, rotation; value never recorded | 5, 7, 8, 9 |
| BH | A text matcher misses other spellings and non-shell tools; an edit that mentions a command gets a false ask | Keep rules in agent text; pin classes in tests | 5, 6, 7, 9 |
| BI | The "newest dataset" was chosen by name, date or memory; a swapped pin format blinded the check | Lineage chain, pin in the plan, validator rule | 4, 7, 9 |
| BJ | A cloud-sync client wrote older files over newer ones | Workspace moved out of the synced folder; commit by explicit path | 7 |
| BK | A release report with adjectives and unproven causes | Counts, run ids, dates; banned words without proof | 7 |
| BL | Scratch scripts and value notes left in the evidence folder | Layout rule; scratch in a temporary folder | 8 |
| BM | A comment built from a stored record showed the wrong response shape | Read through the API for shape-changing tickets | 8 |
| BN | A trace tool wrote one fixed file name per ticket; the second job replaced the first | Label each output; copy before rerunning | 7 |
| BO | Config from a feature branch entered the mirror before the merge and added silent failures | Sync after merge; rerun all suites | 7, 8 |
| BP | A sweep for ticket identifiers missed a lower-case form | Case-insensitive sweep over everything | 7 |
| BQ | A private memory note still held a credential value that the lessons file says it does not record | Triage notes into reviewed docs and purge the source (manual) | 7, 8 |
| C | A regression case scored zero fields because the policy skipped them | Promotion refuses policy-skipped fields | 2, 4, 6, 7 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a feature key | Per-form switch with a one-key revert | 1 |

If you add a case, give it the next free letter after BQ and add one row here.

## Key takeaways

1. Every shortcut was locally sensible, which is why advice did not stop it.
2. Cases BA to BD became checklist rules and hook asks; Cases BG, BL, BM and BO remain mostly advice, and the page says so.
3. A control proves what it can see: a reason typed, a plan present, a branch name. It does not prove the reason is good or the plan approved.
4. The cheapest control is often a named step; the strongest is a tool that cannot do the thing.
5. Keep the index. A case without a letter and a control is a story, not a lesson.

---

Related: [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]] | [[5. Hooks, Approvals and Privacy Rules]] | [[7. Lessons from Running Agents on Real Tickets]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Lessons from Running Agents on Real Tickets]] | [[Home]] | Next: [[9. Live Demo: The Mini Harness Demo Repo]]
