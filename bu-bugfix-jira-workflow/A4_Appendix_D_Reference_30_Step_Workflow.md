# Appendix D: Reference Example, the 30-Step Workflow

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Decision and Approval Rules]]

> AI reader note: this page lists the CURRENT checklist of one team's bugfix workflow, step by step, as read from the code at the time of writing (the step table in the case-workflow module and the checks in the case-validation code). It is an example to learn from, not a template to copy. Other teams have other systems. The demo repo ships the same shape as `workflow.json` (30 steps, 9 phases) and a smaller `workflows/generic_10_steps.json`. Where this page and the agent file `.github/agents/bu-bugfix.agent.md` disagree, the agent file wins; the differences are listed in "Known gaps between the checklist text and the agent file".

---

## Why this example exists

One production ticket touches many systems: the tracker, logs, object storage, an experiment tracker, a database of runtime config, git, pull requests, a wiki and several environments. The checklist keeps them in one traceable order inside the case record. Your team will have different systems. The useful part is the shape: intake, plan with approval, experiment with gates, change, deploy and verify in stages, communicate honestly, wrap up, promote, close.

At the time of writing the checklist has 30 steps in 9 phases (`p0` to `p8`): 7, 3, 3, 4, 2, 3, 4, 2 and 2 steps. "Phase 9" in the agent file (the UAT audit evidence for BU) has no checklist step; see [[Appendix E: Decision and Approval Rules]].

## How the systems are merged into one flow

```mermaid
sequenceDiagram
  participant E as Engineer or AI
  participant J as Tracker
  participant L as Logs
  participant S as Storage
  participant M as Experiment tracker
  participant G as Git and PR
  participant D as Config database
  participant C as Wiki
  E->>G: worktree on a fix branch (git first)
  E->>J: read ticket and comments
  E->>L: read the job trace
  E->>S: download the original input
  E->>D: back up deployed config (read-only)
  E->>E: classify, record decisions, write plan
  E->>E: human approves the plan
  E->>M: baseline and candidate runs, tagged by ticket
  E->>G: commits, tests, pull request after approval
  E->>D: push config to DEV after the merge
  E->>L: verify one real job on DEV
  E->>C: update field documentation if the schema changed
  E->>J: post the update comment, status Dev Test
  E->>G: promote develop to UAT (batched, pre-check first)
  E->>D: push config to UAT after the merge
  E->>J: status Dev Done and notify the PM
```

## How to read the tables

- **Approval = yes** means the code flags the step with `[approval]` in `case.py next` and in the checklist view; the agent must stop and ask. The flag is advisory: the validator does not refuse a step marked done without a recorded approval (the exceptions are `p1_approval` and the order rules below).
- **Evidence** is what goes into `--evidence` or `--reason`: ids, counts, hashes, file names, never document values. The code accepts any text, or none.
- **Machine check** is what `case.py validate` can refuse, at the time of writing. A step with no check of its own is **advisory**: the record says done, and nothing in the code can tell whether it really was.
- The "late-status intake rule" says that a case in a late status (PR open, deployed to DEV or UAT, waiting for BU, closed) must not still have an intake or plan step pending. The "closing rule" says that a closed case has no pending step.

## Phase 0: Intake (7 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p0_git` | Git first: the workspace repo is clean on its main branch, and the service repo has a worktree for this ticket on a fix branch, created from the freshly fetched base (the default base, or a recorded `base_branch` decision). The main service checkout is left alone. | worktree path, branch, base and short commit; workspace branch and short commit | no | late-status intake rule; closing rule |
| `p0_context` | Read the project profile (accounts, log groups, PR target, gates), the project knowledge note and the form's knowledge note. | "read project and form notes" | no | late-status intake rule; closing rule |
| `p0_jira` | Read the tracker ticket with every comment; note the tracker status. | status at the time | no | late-status intake rule; closing rule |
| `p0_trace` | Read the job trace and the complete stored result. Capture it on day one: DEV and UAT logs and job records expire. May be skipped only with a reason. | trace file name, marker counts, one label per job | no | late-status intake rule; closing rule |
| `p0_document` | Download the original document from storage by job id. It is the golden source; compare it with any BU copy by hash and size. | file name, size, SHA-256, "matches BU copy yes/no/none" | no | closing rule only (left out of the late-status rule so that cases opened before the step existed are not blocked) |
| `p0_config` | Back up and diff the deployed config, read-only. | backup folder, item counts | no | late-status intake rule; closing rule |
| `p0_classify` | Classify the root cause and set the track. | root cause and track | no | late-status intake rule; closing rule. Separately, `root_cause` and `track` must come from the fixed lists |

Root causes (from the code): `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`. Tracks: `accuracy` (quality of values), `contract` (shape or type of the output for consumers), `defect` (a deterministic bug). Case status values: `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`.

## Phase 1: Plan (3 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p1_decisions` | Record every consumer-facing or BU-facing decision (empty value, type change, behaviour for stored jobs, base branch, dataset version). | decision keys | no | late-status intake rule; on the contract track, done with no decision recorded is refused |
| `p1_plan` | Write the plan before any model call: variants, documents (n of N), ground-truth rows with a target value, the BU-pack cases of the form, repeats, gates, approver, pinned dataset version. | the plan fields; counts only | no | done with an empty plan is refused; recorded runs with this step pending and no plan are refused; a pinned dataset version with a newer frozen version needs a recorded decision |
| `p1_approval` | The user approves the plan and the decisions. | approver name | **yes** | done without an approver in the plan is refused |

## Phase 2: Experiment (3 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p2_baseline` | Run the current behaviour on the pinned frozen dataset, tagged as the baseline. Staged: one run first, three in total only after an audited improvement (see the known gaps). | experiment-tracker run ids (added with `case.py update --run`) | no | closing rule |
| `p2_candidate` | Run the changed behaviour the same way: same dataset version, same session, interleaved. | run ids | no | closing rule |
| `p2_gates` | Compare against the worst baseline run, apply the gate clauses and name every regressing document. | verdict and named regressions, as counts and document labels | no | closing rule. **Advisory**: the verdict is free text |

## Phase 3: Implement (4 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p3_branch` | Commits are on the fix branch only (code with tests first, then config that switches it on); rebased on the latest base while unpushed; nothing committed on the base. | branch name, base and head short commits | no | closing rule. **Advisory** (a pre-tool hook asks before a commit on a protected service branch) |
| `p3_tests` | Targeted tests, the full service suite and the linter pass on the worktree. | test counts | no | closing rule. **Advisory** |
| `p3_pr_draft` | The PR description (4000 characters at most) is drafted, run through the dry-run and shown to the user. | draft file name | no | a case with a PR recorded and this step pending is refused |
| `p3_pr_open` | Push and open the PR, target `develop`, squash merge. | PR reference kept in the case | **yes** | closing rule. **Advisory** (hooks ask before a push and before the confirmed PR creation) |

## Phase 4: DEV (2 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p4_dev` | Code and config are both live in DEV and the read-back diff is clean. Order: PR merged first, then the config push from a clean checkout of merged `develop`, one ticket at a time. | build result, diff result | **yes** | required before `p4_dev_test`; part of the Jira gate for `Dev Test` |
| `p4_dev_test` | A real job verified on DEV with code and config both live. | job reference kept in the case | no | done without `p4_dev` is refused; part of the Jira gate for `Dev Test` |

## Phase 5: Communicate (3 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p5_confluence` | Update the form's field-name wiki page when a schema field or an output type changed; otherwise `n_a` with a reason. | page version before the change | **yes** | closing rule. **Advisory** |
| `p5_jira` | The "Implementation update" comment is drafted once the fix is DEV-verified and posted after approval. | draft file name; posted yes or no | **yes** | part of the Jira gate for `Dev Test` |
| `p5_comms` | Manager email and BU message drafts are saved in `evidence/`. The agent never sends them and does not ask for confirmation. | draft file names | no | closing rule. **Advisory** (optional use) |

## Phase 6: Wrap up (4 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p6_sync` | Mirror and project config copies are synced from `develop` after the merge, then the test suites run. | commit label, counts | no | closing rule. **Advisory** |
| `p6_knowledge` | Knowledge note, repository docs state (only for a repository-level fact) and `handoff.md` are updated. | file names | no | closing rule. **Advisory** |
| `p6_dataset` | Decide whether the case becomes a regression case, or record "not now" and what is needed. A confirmed value comes from BU or from the owner (`bu_confirmed` or `owner_confirmed`); a derived value stays `pending_bu`. | decision key, snapshot name, confirmed field count | no | the step itself: closing rule. Separately: a regression pack flag, or a dataset status of candidate or added, needs a confirmed expected-value status |
| `p6_gt_update` | Ground-truth version update. `n_a` with a reason unless the ticket shows the frozen set's ground truth is wrong or stale. | dataset, version, change id, draft or frozen | **yes** | an entry in the case needs dataset, version and change id, and `case.py validate` checks it against the dataset ledger |

## Phase 7: UAT, last and batched (2 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p7_uat` | Promote `develop` to `uat` together with other tickets: ask the user, run the read-only pre-check (verdict `SAFE`, `REVIEW`, `BLOCKED` or `NOTHING`), open the promotion PR after approval, then push config after the merge and verify a real job. | pre-check verdict, number of commits only on the target branch, UAT job reference | **yes** | required before `p7_uat_test` |
| `p7_uat_test` | We retest the ticket ourselves in UAT with a real job. The BU retest is the PM's, not ours. | UAT job reference kept in the case | no | done without `p7_uat` is refused; required before `p8_dev_done`; part of the Jira gate for `Dev Done` |

## Phase 8: Close (2 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p8_dev_done` | Tracker status `Dev Done`, proposed and set only after the user confirms. | status change confirmed | **yes** | done without `p7_uat_test` is refused; part of the Jira gate for `Dev Done` |
| `p8_notify` | A tracker comment informs the PM (outcome, environments, what to expect; no document values). Then the case status becomes `closed`. | comment posted yes or no | **yes** | done without `p8_dev_done` is refused |

## Steps that are older or newer than the rest

Five steps were added after the first version of the checklist: `p6_gt_update`, `p4_dev_test`, `p7_uat_test`, `p8_dev_done` and `p8_notify`. A case that does not carry them yet is not blocked by them: `case.py next` skips them and the closing rule ignores them. Two ids were renamed when UAT became the last, batched step: `p4_uat` is now `p7_uat` and `p6_close` is now `p6_dataset`; old case files are migrated on load. A legacy case with no checklist at all stays unvalidated until `case.py checklist <TICKET> --init`.

## Steps marked `[approval]`

At the time of writing nine steps carry the flag: `p1_approval`, `p3_pr_open`, `p4_dev`, `p5_confluence`, `p5_jira`, `p6_gt_update`, `p7_uat`, `p8_dev_done` and `p8_notify`. `case.py next` prints "STOP: ask the user for approval first" when the next step is one of them. Some actions that need approval are not a step of their own, for example a Jira status change proposed by the gate below, or a push of the fix branch. They rely on the agent file and on the hooks; see [[Appendix E: Decision and Approval Rules]].

## The rules `case.py validate` enforces

| Rule | Message idea |
|---|---|
| Skipped or `n_a` needs a reason | `<step>: skipped needs a reason` |
| The status of every step is `pending`, `done`, `skipped` or `n_a` | status must be one of ... |
| A decision needs a choice and a decider from `user`, `default`, `bu`, `owner` | decision needs a choice and decided_by |
| The track is `accuracy`, `contract` or `defect` | track must be one of ... |
| Runs recorded, plan step pending, no plan | write the plan before spending LLM calls |
| `p1_plan` done but the plan is empty | plan is empty |
| `p1_approval` done but no approver | `plan.approved_by` is missing |
| Contract track, `p1_decisions` done, no decisions | no decisions recorded |
| Late status with an intake or plan step pending | intake rule |
| PR recorded but `p3_pr_draft` pending | PR rule |
| `p4_dev_test` done but `p4_dev` not done | order rule |
| `p7_uat_test` done but `p7_uat` not done | order rule |
| `p8_dev_done` done but `p7_uat_test` not done | Jira status rule |
| `p8_notify` done but `p8_dev_done` not done | order rule |
| Closed case with a pending step | closing rule |
| Pinned dataset version with a newer frozen version and no recorded decision | pin rule |
| Regression pack or dataset candidate without a confirmed expected value | confirmation rule |
| An artifact tracked in git, or without a hash | artifact rule |

## The Jira status gate

`case.py next` prints the status the case currently allows. It is a proposal only; changing Jira needs the user's approval, and the tracker enforces its own order.

| Situation | Status the case allows |
|---|---|
| `p4_dev`, `p4_dev_test` and `p5_jira` all done | `Dev Test` |
| `p7_uat_test` and `p8_dev_done` both done | `Dev Done` |
| otherwise | none yet |

The tracker's own order is `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`. Move one step at a time, each with its own confirmation from the user. `In Progress` is proposed when the work starts (at `p0_jira`); the case does not compute it.

## Known gaps between the checklist text and the agent file

These are text differences at the time of writing. The agent file wins.

| Where | What the checklist text says | What the agent file says |
|---|---|---|
| `p2_baseline` and `p2_candidate` titles | "3 repeats" | one baseline and one candidate first; the 3 + 3 only after an audited improvement; never started automatically |
| `p1_plan` hint | `--repeats 3` in the example command | the same staged rule; the plan states the repeats that will be run first |
| "how" hints of `p4_dev`, `p4_dev_test`, `p5_jira`, `p5_comms`, `p7_uat`, `p7_uat_test`, `p8_dev_done` and `p8_notify` | point to a reference file for the phase | that reference file no longer exists; the phase text lives in the agent file |
| `p6_dataset` hint | "BU-confirmed GT only" | BU-confirmed or owner-confirmed ground truth |

## How to adapt this to your team

1. Start from the 10-step `workflows/generic_10_steps.json` in the demo, not from this page.
2. Add a step only when a real problem needs it, and write the problem next to the step.
3. For each system your team uses, ask: where is it first touched, and what must be recorded?
4. Mark `needs_approval` on every step that changes a shared system, and say in writing that the flag is advisory.
5. Write the order rules (`done_requires`) for steps that must never run out of order.
6. Run the demo's unit tests after editing, and add a test for each new rule.

---

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Decision and Approval Rules]]
