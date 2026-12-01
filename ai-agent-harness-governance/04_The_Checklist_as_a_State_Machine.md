# 4. The Checklist as a State Machine

Navigation: Previous: [[3. The Agent Design: One Agent per Audited Workflow]] | [[Home]] | Next: [[5. Hooks, Approvals and Privacy Rules]]

---

**Time:** 6 minutes.
**Say this:** "The plan of the work lives in a file, not in the chat. Each ticket has a record with about thirty named steps. A script prints the next step and stops the agent at the steps that need a person. A validator refuses records that contradict themselves: runs with no plan, a skip with no reason, a ticket closed with steps pending. That is a state machine. But be exact about what it proves. It proves the record is consistent. It does not prove the step happened, and it does not prove a person approved."

## The idea

The replays in page 1 showed that an agent forgets steps it cannot see. The fix is to make the steps visible and external: a record next to the ticket, a command that prints the next step, and a validator that runs at the end of the session and at commit time. The record is the plan, the progress and the audit trail in one file.

## The record

The case file is local only and git-ignored (customer-adjacent data stays out of the repository; templates are tracked). Its schema is versioned. The keys that matter for this series:

| Key | Meaning | Values |
|---|---|---|
| `status` | Where the ticket is in its life | intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix |
| `track` | Which workflow fixes it | accuracy, contract, defect |
| `root_cause` | The bucket from triage | ten values, from unknown to not_reproducible |
| `expected_value_status` | How firm the target value is | unknown, pending_bu, bu_confirmed, owner_confirmed |
| `plan` | Variants, documents, repeats, gates, approver, dataset pin | free fields; `approved_by` stamps `approved_on` |
| `decisions` | Consumer-facing choices | list of key, question, choice, decided_by, date |
| `runs`, `prs` | What was executed and opened | lists |
| `phases` | The checklist | step id to status, date, optional reason and evidence |

SYNTHETIC excerpt (invented values):

```json
{
  "schema": "ocr-case/v1",
  "status": "experimenting",
  "track": "contract",
  "plan": { "approved_by": "<name>", "approved_on": "2026-01-15" },
  "decisions": [
    { "key": "empty_value", "question": "null or empty list?", "choice": "empty list",
      "decided_by": "user", "date": "2026-01-15" }
  ],
  "phases": {
    "p0_trace": { "status": "skipped", "date": "2026-01-14", "reason": "login failed; user asked to log in" },
    "p1_plan": { "status": "done", "date": "2026-01-15" }
  }
}
```

## Phases and steps

There are nine phases in the checklist (p0 to p8) and, at the time of writing, 30 steps, checked by importing the table. Nine steps are flagged as needing the user's approval. The bug-fix agent describes one more phase (9) for the single audit exception; it has no checklist step.

| Phase | Purpose | Steps (approval-flagged marked with a star) |
|---|---|---|
| 0 Intake | Git first, context, ticket, trace, original document, deployed config, classification | p0_git, p0_context, p0_jira, p0_trace, p0_document, p0_config, p0_classify |
| 1 Plan | Decisions, plan, user approval | p1_decisions, p1_plan, p1_approval* |
| 2 Experiment | Baseline, candidate, gates | p2_baseline, p2_candidate, p2_gates |
| 3 Implement | Branch, tests, pull request draft, pull request | p3_branch, p3_tests, p3_pr_draft, p3_pr_open* |
| 4 DEV | Deploy and test in DEV | p4_dev*, p4_dev_test |
| 5 Drafts | Documentation page, ticket comment, messages | p5_confluence*, p5_jira*, p5_comms |
| 6 Wrap-up | Config sync, knowledge, dataset decision, ground-truth update | p6_sync, p6_knowledge, p6_dataset, p6_gt_update* |
| 7 UAT | Deploy last and batched; our own retest | p7_uat*, p7_uat_test |
| 8 Dev Done | Status change and the notification | p8_dev_done*, p8_notify* |

Five of these steps were added later (the ground-truth update, the DEV test, the UAT test, Dev Done and notify); cases opened before them are not blocked by their absence. Two older step names are renamed when a case is loaded.

## Statuses, decisions, plan

- Step status: `pending`, `done`, `skipped`, `n_a`. A skip or an n_a needs a reason. A done may carry a reason and evidence; both optional. Evidence is meant to be identifiers, never document values.
- Decisions: key, question, choice, and `decided_by` in `user`, `default`, `bu`, `owner`. The same key replaces the earlier decision, so the history of a changed decision is not kept. If the user is unavailable the agent takes the safer default, records it as `default` and lists it as an open item.
- Plan: written with `case.py plan`. Writing the approver's name stamps a date and prints a reminder to mark the approval step. A plan can pin a dataset as `<dataset>:<version>`; the tool warns when a newer frozen version exists.

## `next`: the agent's compass

`case.py next <ticket>` prints, in this order: a header (ticket, status, track, form, field); one line per step with a mark (`[x]` done, `[-]` skipped, `[~]` n_a, `[ ]` pending), the id, the title, an approval flag and any reason; one line per decision; the Jira status the case allows next (a proposal only), with the fixed sequence of statuses; and the next pending step, with a stop line when that step needs approval. SYNTHETIC and abbreviated:

```
[x] p0_git        Git first ...
[-] p0_trace      Read the CloudWatch trace ... (login failed; user asked to log in)
[x] p1_plan       Write the plan before spending LLM calls ...
[ ] p1_approval   User approves the plan and the decisions [approval]
decision empty_value: empty list (by user)
NEXT: p1_approval - User approves the plan and the decisions
  STOP: ask the user for approval first
```

The next step is the first pending one in table order. The Jira gate is computed: "Dev Test" once the DEV deploy, the DEV test and the ticket comment are done; "Dev Done" once the Dev Done step and our own UAT test are done. The sequence of statuses cannot be skipped, so the agent moves one status at a time, and each is asked.

```mermaid
stateDiagram-v2
  [*] --> pending
  pending --> done: step done
  pending --> skipped: needs a reason
  pending --> n_a: needs a reason
  skipped --> done: step done
  n_a --> done: step done
  done --> pending: step pending
  done --> [*]
```

The diagram shows the status of one step. Moving a step is one command; the record may be set back to pending. The validator, not the status machine, carries the cross-step rules below.

## What `validate` refuses

Grouped, from the code. Each group is one class of the failures in page 1.

| Group | Refused |
|---|---|
| Shape | Unknown step ids; a status outside the four; a track outside the three; a decision with no choice or a decider outside the four; missing schema keys |
| Skips | A skip or an n_a without a reason |
| Order of work | Runs recorded while the plan step is pending and the plan is empty (Case BB); the plan step done with an empty plan; a pull request recorded while its draft step is pending; the DEV test done without the DEV deploy; the UAT test done without the UAT deploy; the Dev Done step without the UAT test; the notify step without the Dev Done step |
| Approval | The plan-approval step done without an approver string in the plan |
| Decisions | A contract-track case with the decisions step done and no decisions |
| Lifecycle | A late status (pull request open, deployed, waiting for retest, closed) while an early intake or plan step is pending; a closed case with any pending step |
| Dataset | A malformed dataset pin; a newer frozen dataset version in the lineage with no decision recorded under the pin key (Case BI); a dataset candidate or regression pack without a confirmed expected value; an artifact tracked in git or without a hash |

Saving runs the validator first. A command that would produce an invalid record raises an error and writes nothing. The pre-commit hook and the Stop hook run `validate` for both projects.

## What it cannot check

This section is for auditors. Read it before you quote the record as evidence.

| Not checked | Consequence |
|---|---|
| That a step flagged as needing approval was approved | The flag only changes what `next` prints. Any actor can mark the step done |
| That evidence exists or is true | Evidence is optional free text. In the local records at the time of writing, roughly nine in ten done steps carry some evidence text; that is a habit, not a rule |
| That `decided_by: user` is true | The label is self-declared. The record has no actor and no signature |
| That the plan was approved before the runs | The validator checks that an approver string exists, not the order in time |
| That the trace happened, that the baseline ran before the candidate, that a gate was met | Only the absence of a reason is caught |
| That the record matches the command history | There is no event log. A hand edit that stays consistent passes |
| That the text of the steps is right | The "how" strings of some steps point to a retired file and one says three repeats where the agent says a staged start (Case BF) |

Case C is the general warning: a green result on an empty set. The validator can say "consistent"; only a person reading the evidence can say "true". The honest way to describe this record to an auditor is as an attestation log with some mechanical consistency checks. The ground-truth ledger and the dataset tool are instruments; the case file is a notebook.

## Legacy and drift

Cases opened before the checklist existed carry no phases and are skipped by the workflow rules. They stay valid. The checklist table lives in code and the agent file describes the same order in prose: two places that must agree, with no check that they do.

## Key takeaways

1. The checklist makes the plan external: a record with about thirty named steps, nine flagged for approval, printed by `next` with a stop line.
2. The validator refuses contradictions: runs before a plan, skips without reasons, closing with steps pending, a late status with early steps open.
3. A save that would be invalid writes nothing, so a consistent record is the default.
4. The approval flag is advisory, the evidence is optional, the deciding label is self-declared: treat the record as an attestation log.
5. For audit, pair the record with instruments that verify (dataset tool, test results, commit messages), not with the record alone.

---

Related: [[3. The Agent Design: One Agent per Audited Workflow]] | [[5. Hooks, Approvals and Privacy Rules]] | [[6. Testing the Harness Itself]] | [[Appendix A: Templates]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[3. The Agent Design: One Agent per Audited Workflow]] | [[Home]] | Next: [[5. Hooks, Approvals and Privacy Rules]]
