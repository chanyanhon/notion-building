# 7. Architecture in Four Boxes

Navigation: Previous: [[6. Stopping Repeat Bugs and BU Blame]] | [[Home]] | Next: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]]

---

**Time:** 5 minutes.
**Say this:** "For a bug fix you only need to know four boxes and who owns each. The rule that matters most: the deployed service is touched by pull request only, every ticket works in its own worktree, and customer data never enters git. The full picture lives in another presentation; here is the map."

Everything about repository layout, owners, the workspace map and the folder checker is told in depth in the package "Repository Architecture and Artifact Management: One Owner, One Home, One Checker". This page keeps only what a ticket needs.

## Four boxes

```mermaid
flowchart LR
  A[Service repo: deployed code and config] --- B[Experiment repo: runs, form and policy config]
  B --- C[Case repo: tickets, cases, knowledge, tooling]
  C --- D[Report repo: snapshots, comparisons, reports]
```

The first column below is the generic name; the second is the exact folder name in our team, for team reference.

| Box | Our exact name | Role in a ticket | Rule |
|---|---|---|---|
| Service repo | `OCR_AWS` (independent repos inside) | Deployed pipeline code and JSON config | Changes by pull request only; no experiments there; never commit on `develop` or `main` |
| Experiment repo | `ocr_eval_mlflow` | Runs experiments, holds form, policy and bundle config and the datasets tool | Runs are tagged by ticket; config copies follow the service after a merge |
| Case repo | `ocr_eval_projects` | Cases, knowledge, releases, bug-fix tooling | This is the topic of this presentation; ticket data is local only |
| Report repo | `ocr_eval_workbench` | Snapshots, comparisons, reports | No config of its own |

The workspace repo that holds the last three boxes has one branch, `main`, and no remote. Each service repo inside `OCR_AWS` is a separate git repo with its own remote.

## Where a ticket's things live

| Thing | Home | In git? |
|---|---|---|
| `case.json`, `handoff.md`, `data/`, `evidence/` | the case folder in the case repo | no (local only; templates are tracked) |
| Lessons per form | the project's `knowledge/` folder | no (local only) |
| Fix branch and commits | the service repo, in the ticket's worktree | yes, on `fix/<ticket>` |
| Promotion records (`case_ref.json`, snapshots) | next to the frozen dataset | yes (hashes only) |
| Inputs, ground truth, predictions | git-ignored dataset folders | never |
| Scratch scripts, logs, value dumps | a temporary folder outside the workspace, named after the ticket | never |

## The ticket worktree rule (step `p0_git`)

A git worktree per ticket is mandatory in the current agent file. The service helper `service_worktree.py add` creates `OCR_AWS/_worktrees/<ticket>` on a `fix/<ticket>` branch from the fetched base, so the main service checkout stays on `develop` and parallel sessions never switch each other's branch. Never switch, commit in or reset the main checkout for ticket work. If the helper refuses because the worktree or branch exists, another session owns it: stop and ask. DynamoDB scripts never run from a ticket worktree; they run after the merge from a clean checkout of the merged branch (Case BC tells what happens without a worktree; the release side is page 6 of the config and release package).

## Artifact rules

- Customer data (inputs, ground truth, predictions, evidence) stays out of git.
- Frozen datasets and BU snapshots are immutable. New BU cases go into the BU reported set.
- One machine-readable map lists every folder and its owner. Markdown can go stale; the map is the source of truth, and a checker compares it with the disk.
- Config copies in the experiment and case repos are synced from the service only after the merge (Case BO: a feature branch's config entered the copy early and added silent failures).
- The workspace repo is committed at milestones with the ticket in the message; nothing is pushed, amended or rewritten without the user.

## What goes wrong when the boxes are mixed

| Mix-up | Consequence | Control |
|---|---|---|
| Experiment files created in the service repo | The deployed repo carries history it does not need | Experiments live in the experiment repo only |
| Ticket work in the main service checkout | Another session's branch is switched or its work lost | One worktree per ticket; the hook asks before removing one |
| Config from a feature branch copied into the experiment repo | Failures that appear in unrelated suites | Sync after merge, then run all three suites |
| Customer values pasted into a case note, Jira or a PR | A privacy incident that cannot be unpublished | Counts, hashes and field names only; one approved audit exception (page 6) |
| A folder with no owner in the map | Nobody knows whether it may be deleted | Add it to the map when it is created |

## Honest limits

- The map says who owns a folder; it does not stop anyone from editing it. Hooks ask before risky commands and deny a few writes, but they are a seat belt, not a lock (see "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit").
- Local-only means one machine: there is no backup in this design for case folders at the time of writing.
- A cloud-sync client once overwrote newer files with older ones (Case BJ): keep the workspace outside a synced folder.

## Key takeaways

1. Four boxes, four owners: service, experiments, cases, reports.
2. The deployed service changes by pull request only, from a ticket worktree on a fix branch.
3. Ticket records and customer data are local only; git holds hashes and code.
4. Config copies sync after the merge, never from a feature branch (Case BO).
5. For layout, owners and the checker, read the architecture package; do not re-derive it here.

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[3. The Ticket Lifecycle]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[6. Stopping Repeat Bugs and BU Blame]] | [[Home]] | Next: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]]
