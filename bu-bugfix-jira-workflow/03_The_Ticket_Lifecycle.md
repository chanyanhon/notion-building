# 3. The Ticket Lifecycle

Navigation: Previous: [[2. Core Idea: One Ticket, One Folder]] | [[Home]] | Next: [[4. Evidence First: Intake, Trace, Original and Parity]]

---

**Time:** 6 minutes.
**Say this:** "A ticket runs through nine phases. Evidence first, then a plan that someone approves, then an experiment on frozen data, then a pull request, then DEV, then drafts, then wrap-up with the regression case, then UAT, last and batched, then the Jira status and the notice. The order is fixed on purpose. Code goes before config, DEV before UAT, and nothing is pushed, deployed or posted without a human yes."

## The flow

```mermaid
flowchart LR
  A[0 Intake: git, context, Jira, trace, original, config, classify] --> B[1 Plan and approval]
  B --> C[2 Experiment on frozen data and gates]
  C --> D[3 Fix branch, tests, PR]
  D --> E[4 DEV deploy and real job]
  E --> F[5 Drafts: Jira, comms, field names]
  F --> G[6 Wrap-up: sync, knowledge, regression case]
  G --> H[7 UAT, batched, and own retest]
  H --> I[8 Dev Done and PM notice]
  I -.-> J[9 UAT audit comment for BU]
```

In Notion, paste the block above into a code block and set the language to Mermaid.

## The nine phases and thirty steps

At the time of writing the checklist has 30 steps (Appendix D has the full list with the meaning of each). A step marked `[approval]` stops the agent until the user says yes.

| Phase | Purpose | Step ids | Approval steps |
|---|---|---|---|
| 0 Intake and triage | Evidence before opinion | p0_git, p0_context, p0_jira, p0_trace, p0_document, p0_config, p0_classify | none |
| 1 Plan | Decisions and plan before spending model calls | p1_decisions, p1_plan, p1_approval | p1_approval |
| 2 Experiment | Baseline and candidate on one dataset version; gates | p2_baseline, p2_candidate, p2_gates | none |
| 3 Implement | Fix branch, tests, PR draft, PR | p3_branch, p3_tests, p3_pr_draft, p3_pr_open | p3_pr_open |
| 4 DEV | Code and config live in DEV; one real job | p4_dev, p4_dev_test | p4_dev |
| 5 Drafts | Field-name page, Jira comment, manager and BU drafts | p5_confluence, p5_jira, p5_comms | p5_confluence, p5_jira |
| 6 Wrap-up | Sync copies, knowledge, regression case, ground-truth version | p6_sync, p6_knowledge, p6_dataset, p6_gt_update | p6_gt_update |
| 7 UAT, last | Promote develop to uat, push config, own retest | p7_uat, p7_uat_test | p7_uat |
| 8 Dev Done | Jira status and PM notice | p8_dev_done, p8_notify | both |

Phase 9 has no checklist step: after the UAT retest, the UAT response is shown to BU in a Jira comment (see "After UAT" below).

## Step 0 is git

Before anything is read or changed, the workspace and the service repo are put in order (step `p0_git`).

| Repository | Rule |
|---|---|
| Service repo (the deployed code) | Each ticket gets its own git worktree under `OCR_AWS/_worktrees/<ticket-lower>`, on a branch `fix/<ticket>` made from the fetched base (`origin/develop` unless a `base_branch` decision says otherwise). The main checkout stays on `develop`. Parallel sessions never switch each other's branch. |
| Workspace repo | `git status --short` must be empty first; stay on `main`; cases, knowledge and evidence are git-ignored, so only tooling and config copies are committed, with the message `<TICKET>: <what and why>` |

The tool is `service_worktree.py` with `add`, `remove` and `show`. If it refuses because the worktree exists or the branch is checked out elsewhere, another session owns it: stop and ask. The PH service repo asks the owner before any branch is created. Case BC is why: a commit once landed on the shared branch and had to be moved afterwards.

## Three tracks

The root cause and the track are set at the end of phase 0 (`case.py update <TICKET> --root-cause <bucket> --track ...`).

| Track | When | What is different |
|---|---|---|
| accuracy | A value is wrong or blank and a prompt, hint, postprocess rule, crop or profile can fix it | Staged A/B on the official release set, with gates |
| contract | The value is right but the shape or type is wrong for the consumer | Two or three design options with blast radius first; shape at the API boundary behind a per-form config key; consumer decisions are asked |
| defect | Code logic, crash or wrong type | Reproduce first with a failing unit test on the base branch; one end-to-end run on the BU document; a small regression sample |

Pages 4 and 5 go through the differences in detail.

## The order that never changes

1. **PR first.** Code and tests on the fix branch, a PR description of at most 4000 characters, a dry run, then push and PR only after approval.
2. **Merge, then config.** After the merge, the DynamoDB config is pushed one ticket at a time from a clean checkout of the merged branch, never from a fix branch or a ticket worktree, because the items are shared by every session. Back up the items first; dry-run; push; read back and diff.
3. **DEV before UAT.** A real job on DEV needs code and config both live. Only then may the Jira status be proposed as Dev Test.
4. **UAT is last and batched.** Several tickets go together, some time later. See below.

The series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" covers the push order and rollback in depth. Case AK is why the order matters: a feature branch pushed to the shared DEV config before its code changed live behaviour.

## The Jira status sequence

Jira enforces a fixed sequence and it cannot be skipped: REQUIREMENT DONE, then In Progress, then Dev Test, then Dev Done. The agent moves one step at a time, each with its own confirmation. Only Dev Test and Dev Done are gated by the tool; In Progress is proposed by the agent's own text after `p0_jira`.

| Situation | Checklist state | Proposed status |
|---|---|---|
| Work starts and Jira shows REQUIREMENT DONE | p0_jira done | In Progress (ask first) |
| Code and config live in DEV, a real job passed, the comment is posted | p4_dev, p4_dev_test, p5_jira done | Dev Test (ask first) |
| Our own UAT retest passed and phase 8 is reached | p7_uat_test, p8_dev_done done | Dev Done (ask first) |
| Only code or only config deployed, or a test failed | the step is not done | no change |

`case.py next` prints the status the case allows; for the first step it prints none, because `jira_gate` returns nothing for In Progress. The code (`jira_gate`) allows Dev Test only when all three of p4_dev, p4_dev_test and p5_jira are done, and Dev Done only when p8_dev_done and p7_uat_test are done. Jira labels are never used. The BU retest is not part of this workflow: the PM handles BU and closes the ticket.

## UAT, last and batched

Step 7a asks the user whether to push now or to batch. If the user says go, a read-only check runs: `uat_promote_check.py`. It fetches origin, counts commits that exist only on uat and prints a verdict.

| Verdict | Meaning | Action |
|---|---|---|
| SAFE | uat is an ancestor of develop and every commit belongs to the listed tickets | Offer a PR from develop to uat; complete with Rebase and fast-forward |
| REVIEW | Still fast-forwardable, but commits of other tickets would go along | List them; the user accepts or waits |
| BLOCKED | uat has commits that develop lacks | No fast-forward; the owner reviews the diff |
| NOTHING | uat already contains develop | Go to step 7b |

Freeze rule: while a develop-to-uat PR waits, no other PR may complete into develop or uat. After the PR completes, develop and uat must point to the same commit. Step 7b then pushes config ticket by ticket, verifies a real job and runs our own retest.

## After UAT

Phase 8 proposes Dev Done and posts a comment for the PM. Phase 9 is a user-approved exception: BU can only see Jira, so the UAT response for the fields BU reported is shown in a Jira comment. That is the single place where real values may appear. Page 6 and Appendix E describe it at class level.

## Key takeaways

1. Nine phases and about thirty steps, in a fixed order; the checklist and `case.py next` keep the order.
2. Git comes first: a worktree per ticket on `fix/<ticket>`, the main checkout stays on develop (Case BC).
3. PR before config; config pushed from a clean checkout of the merged branch; DEV before UAT (Case AK).
4. Jira moves one status at a time, and each move needs a confirmation; the checklist says which move is allowed.
5. UAT is last and batched; a read-only promote check gives SAFE, REVIEW, BLOCKED or NOTHING.

---

Related: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Appendix E: Decision and Approval Rules]]

Navigation: Previous: [[2. Core Idea: One Ticket, One Folder]] | [[Home]] | Next: [[4. Evidence First: Intake, Trace, Original and Parity]]
