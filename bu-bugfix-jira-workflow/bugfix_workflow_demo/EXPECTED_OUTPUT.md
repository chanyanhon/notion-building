# Expected output

Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below, in this order, against one fresh temporary work folder, and writes this file). All commands run from the `bugfix_workflow_demo/` folder. **SIMULATION**: a toy ticket workflow, invented tickets (TKT-n), no network, no tracker. The output has no timestamps and no random numbers, so it is the same on every run. Where a command prints the whole checklist again after a change, the repeated checklist lines are replaced by one marked line.


## The workflow

Nine phases, 30 steps, 9 flagged for approval. Five steps are marked 'added later' so that older records without them stay valid. The tracker gate needs the steps listed.

```
$ python3 -B tools/run_demo.py workflow
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
9 phases, 30 steps, 9 flagged for approval. Added-later steps: p4_dev_test, p6_gt_update, p7_uat_test, p8_dev_done, p8_notify.
step           phase  flag      added
-------------  -----  --------  -----
p0_git         p0
p0_context     p0
p0_jira        p0
p0_trace       p0
p0_document    p0
p0_config      p0
p0_classify    p0
p1_decisions   p1
p1_plan        p1
p1_approval    p1     approval
p2_baseline    p2
p2_candidate   p2
p2_gates       p2
p3_branch      p3
p3_tests       p3
p3_pr_draft    p3
p3_pr_open     p3     approval
p4_dev         p4     approval
p4_dev_test    p4               later
p5_confluence  p5     approval
p5_jira        p5     approval
p5_comms       p5
p6_sync        p6
p6_knowledge   p6
p6_dataset     p6
p6_gt_update   p6     approval  later
p7_uat         p7     approval
p7_uat_test    p7               later
p8_dev_done    p8     approval  later
p8_notify      p8     approval  later
tracks: accuracy, contract, defect
case statuses: intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix
root causes: unknown, config, prompt, postprocess, crop_region, model, code, data_gt, infra, not_reproducible
tracker sequence: REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
tracker gate 'Dev Test' needs done: p4_dev, p4_dev_test, p5_jira
tracker gate 'Dev Done' needs done: p7_uat_test, p8_dev_done
[exit 0]
```


## The rules

The classes of message a save can refuse. The last class stands for one rule per pair in `done_requires`. The advisory gaps are listed at the end: the machine checks that a field exists, not that it is true.

```
$ python3 -B tools/run_demo.py rules
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
26 classes of validate message (the last one stands for one class per pair of steps):
class                   level      what it refuses
----------------------  ---------  -------------------------------------------------------------------------------
pin_malformed           plan       the pinned dataset version is not <dataset>:<version>
pin_newer_exists        plan       an older frozen version is pinned and no decision names why
schema                  record     wrong record schema
missing_field           record     ticket, project, tracker key or created date missing
ticket_prefix           record     ticket id does not start with the project's tracker key
expected_status         record     unknown confirmation level
feeding_status          record     unknown dataset-feeding status
root_cause              record     root cause not in the workflow list
case_status             record     case status not in the workflow list
feeding_unconfirmed     record     a dataset candidate needs confirmed ground truth
regression_unconfirmed  record     a regression-pack case needs confirmed ground truth
artifact_in_git         record     evidence files must stay out of git
artifact_hash           record     every artifact carries a SHA-256
track                   checklist  track not in the workflow list
decision                checklist  a decision needs a choice and a valid decider
unknown_step            checklist  a step id that is not in the workflow
step_status             checklist  step status not pending, done, skipped or n_a
needs_reason            checklist  a skipped or n_a step needs a reason
runs_no_plan            checklist  runs recorded before any plan
plan_empty              checklist  the plan step is done and the plan is empty
approval_no_approver    checklist  the approval step is done and nobody is named
contract_no_decisions   checklist  the contract track needs recorded decisions
late_early_pending      checklist  a late status needs the early steps resolved
pr_no_draft             checklist  a PR is recorded but its draft step is pending
closed_pending          checklist  a closed case has pending steps
requires:<a>><b>        checklist  step a cannot be done before step b (one class per pair in rules.done_requires)
pairs in this workflow: p4_dev_test>p4_dev, p7_uat_test>p7_uat, p8_dev_done>p7_uat_test, p8_notify>p8_dev_done
Advisory, NOT enforced by any rule: that a human really approved (a name string passes), that a decision's decided_by is true, that evidence text is real, that owner_confirmed has a recorded decision behind it.
[exit 0]
```


## One small change per rule class

Each row changes a clean record in memory and shows the classes that fire. Rows that say 'passes' are the advisory gaps: a placeholder reason, an approver label, an older case without the later steps.

```
$ python3 -B tools/run_demo.py scenarios
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
    change to a clean record                                                           classes that fire
--  ---------------------------------------------------------------------------------  --------------------------------
ok  clean new case                                                                     -
ok  unknown step id                                                                    unknown_step
ok  invalid step status                                                                step_status
ok  invalid track                                                                      track
ok  decision with an invalid decider                                                   decision
ok  decision without a choice                                                          decision
ok  skip without a reason                                                              needs_reason
ok  n_a without a reason                                                               needs_reason
ok  skip with a placeholder reason (passes: presence is checked, meaning is not)       -
ok  runs recorded before a plan                                                        runs_no_plan
ok  plan step done, plan empty                                                         plan_empty
ok  approval done without an approver                                                  approval_no_approver
ok  approval done with any approver label (passes: a string is not an approval)        -
ok  contract track, decisions step done, none recorded                                 contract_no_decisions
ok  contract track, decisions step done, one recorded (passes)                         -
ok  late status, early steps pending                                                   late_early_pending
ok  PR recorded before its draft step                                                  pr_no_draft
ok  DEV test without DEV deploy                                                        requires:p4_dev_test>p4_dev
ok  UAT test without UAT deploy                                                        requires:p7_uat_test>p7_uat
ok  tracker close-out without UAT test                                                 requires:p8_dev_done>p7_uat_test
ok  notify without close-out                                                           requires:p8_notify>p8_dev_done
ok  closed with one step pending                                                       closed_pending
ok  closed with every step resolved (passes)                                           -
ok  closed, record lacks the added-later steps (passes: older cases are not blocked)   -
ok  legacy record without a checklist, status closed (passes: rules need a checklist)  -
ok  pin is not <dataset>:<version>                                                     pin_malformed
ok  pin an older frozen version, no decision                                           pin_newer_exists
ok  pin an older frozen version, decision recorded (passes)                            -
ok  pin the newest frozen version (passes: a draft successor is ignored)               -
ok  pin a version whose only successor is a draft (passes)                             -
ok  pin a dataset with no ledger (passes: nothing to compare)                          -
ok  wrong schema                                                                       schema
ok  created date missing                                                               missing_field
ok  ticket does not start with the tracker key                                         ticket_prefix
ok  invalid case status                                                                case_status
ok  invalid root cause                                                                 root_cause
ok  invalid confirmation level                                                         expected_status
ok  invalid feeding status                                                             feeding_status
ok  dataset candidate, level unknown                                                   feeding_unconfirmed
ok  dataset candidate, level pending_bu                                                feeding_unconfirmed
ok  dataset candidate, level bu_confirmed (passes)                                     -
ok  dataset candidate, level owner_confirmed (passes)                                  -
ok  regression pack, level unknown                                                     regression_unconfirmed
ok  regression pack, level owner_confirmed (passes)                                    -
ok  artifact without a SHA-256                                                         artifact_hash
ok  artifact tracked in git                                                            artifact_in_git
46 scenarios, 0 not as expected
[exit 0]
```


## The synthetic dataset ledgers

A plan may pin a dataset version. Pinning an older frozen version is refused unless a decision named dataset_version is recorded. A draft successor does not count.

```
$ python3 -B tools/run_demo.py datasets
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
dataset     version  parent  status
----------  -------  ------  ------
form_alpha  v1       -       frozen
form_alpha  v2       v1      frozen
form_alpha  v3       v2      draft
form_beta   v1       -       frozen
form_beta   v2       v1      draft
Pinning a version (plan --dataset-version), with no dataset_version decision recorded:
  form_alpha:v1  -> REFUSED: plan pins form_alpha:v1 but newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...
  form_alpha:v2  -> accepted
  form_beta:v1   -> accepted
  form_gamma:v1  -> accepted
  form_alpha     -> REFUSED: dataset_version must look like <dataset>:<version>, for example form_alpha:v1
[exit 0]
```


## A new case and its checklist

`new` makes the folder and 30 pending steps. `next` prints the checklist (markers: [ ] pending, [x] done, [-] skipped, [~] n_a, [approval] a human must say yes) and the next mandatory step.

```
$ python3 -B tools/case.py new TKT-1 --environment prod --component invoice --item totalAmount
TKT-1/case.json created
[exit 0]
```

```
$ python3 -B tools/case.py next TKT-1
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[ ] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[ ] p0_context    Read the project profile, the project notes and the notes for the form
[ ] p0_jira       Read the tracker ticket and all comments
[ ] p0_trace      Read the log trace of the job
[ ] p0_document   Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[ ] p0_config     Back up and diff the deployed config (read-only)
[ ] p0_classify   Classify the root cause and the track (accuracy, contract or defect)
[ ] p1_decisions  Record every consumer-facing or requester-facing decision (empty value, type change, stored jobs)
[ ] p1_plan       Write the plan before spending any model calls (variants, documents, repeats, gates, approver, pinned dataset version)
[ ] p1_approval   A human approves the plan and the decisions [approval]
[ ] p2_baseline   Baseline runs of the current behaviour on the frozen dataset (staged: 1 run first, 3 only if the candidate improves); tracking tags ticket and role=baseline
[ ] p2_candidate  Candidate runs of the changed behaviour, same dataset version; tracking tag role=candidate
[ ] p2_gates      Gates evaluated against the worst baseline run; every regressing document is named
[ ] p3_branch     Commits are on the fix branch only (code with tests, then config); nothing on the base branch
[ ] p3_tests      Targeted tests, the full test suite and the linter pass
[ ] p3_pr_draft   The pull request description (length-limited) is drafted and shown to the user
[ ] p3_pr_open    Push the branch and open the pull request [approval]
[ ] p4_dev        DEV deploy: code (build pipeline) and config (config store) are both live in DEV and the read-back diff is clean [approval]
[ ] p4_dev_test   DEV test: a real job is verified on DEV with code and config both live
[ ] p5_confluence Update the form's field-name page when a schema field or an output type changed (otherwise n_a with a reason) [approval]
[ ] p5_jira       Tracker 'Implementation update' comment drafted once the fix is developed and DEV-verified, posted after approval [approval]
[ ] p5_comms      Manager email and requester message drafts saved in evidence/ (drafts only, never sent by the agent)
[ ] p6_sync       Mirror and project config copies synced from the base branch after the merge
[ ] p6_knowledge  Knowledge note, docs state and handoff.md updated
[ ] p6_dataset    Regression pack and dataset feeding decided (needs confirmed ground truth; otherwise record 'not now' and why)
[ ] p6_gt_update  Ground-truth version update decided (n_a with a reason unless the frozen ground truth is shown to be wrong) [approval]
[ ] p7_uat        UAT deploy, last and batched with other tickets: promotion check, develop-to-UAT PR, config push after the merge [approval]
[ ] p7_uat_test   UAT test: we retest the ticket ourselves in UAT with a real job
[ ] p8_dev_done   Tracker status 'Dev Done' set (only after p7_uat_test; proposed, needs approval) [approval]
[ ] p8_notify     Tracker comment after 'Dev Done' informing the PM (outcome, environments, what to expect) [approval]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```


## The save refuses a contradiction (exit 1, nothing written)

Skip without a reason, a DEV test before the DEV deploy, an approval with no approver.

```
$ python3 -B tools/case.py step TKT-1 p0_trace skipped
REFUSED: nothing was written
  - p0_trace: skipped needs a reason
[exit 1]
```

```
$ python3 -B tools/case.py step TKT-1 p4_dev_test done
REFUSED: nothing was written
  - p4_dev_test done but p4_dev is not done
[exit 1]
```

```
$ python3 -B tools/case.py step TKT-1 p1_approval done
REFUSED: nothing was written
  - p1_approval done but plan.approved_by is missing
[exit 1]
```


## The same machine accepts a label

Write a plan, name any approver, mark the step done: accepted. Nothing shows that a person approved.

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[... 30 checklist lines omitted: same layout as the `next` output above ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```

```
$ python3 -B tools/case.py plan TKT-1 --approved-by anyone
plan approved; also run: case.py step <T> p1_approval done
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[... 30 checklist lines omitted: same layout as the `next` output above ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p1_approval done
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[... 30 checklist lines omitted: same layout as the `next` output above ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```


## A skip with a reason

A reason must exist; its meaning is not checked. The row shows [-] and the reason.

```
$ python3 -B tools/case.py step TKT-1 p0_trace skipped --reason n/a
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[... 30 checklist lines omitted: same layout as the `next` output above ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```


## The case record

ids, statuses, decisions, step evidence; fixed toy dates (no real clock).

```
$ python3 -B tools/case.py show TKT-1
{
  "schema": "ticket-case/v1",
  "ticket": "TKT-1",
  "project_id": "demo_project",
  "jira_project": "TKT",
  "status": "intake",
  "created": "2000-01-01",
  "updated": "2000-01-01",
  "environment": "prod",
  "reference_id": null,
  "component": "invoice",
  "item": "totalAmount",
  "root_cause": "unknown",
  "expected_value_status": "unknown",
  "artifacts": [],
  "prs": [],
  "runs": [],
  "regression_pack": false,
  "dataset_feeding": {
    "status": "not_candidate"
  },
  "notes": [],
  "track": "accuracy",
  "decisions": [],
  "plan": {
    "variants": "baseline,candidate",
    "documents": "5",
    "repeats": 3,
    "gates": "no regression",
    "approver": "owner",
    "approved_by": "anyone",
    "approved_on": "2000-01-01"
  },
  "phases": {
    "p0_git": {
      "status": "pending"
    },
    "p0_context": {
      "status": "pending"
    },
    "p0_jira": {
      "status": "pending"
    },
    "p0_trace": {
      "status": "skipped",
      "date": "2000-01-01",
      "reason": "n/a"
    },
    "p0_document": {
      "status": "pending"
    },
    "p0_config": {
      "status": "pending"
    },
    "p0_classify": {
      "status": "pending"
    },
    "p1_decisions": {
      "status": "pending"
    },
    "p1_plan": {
      "status": "pending"
    },
    "p1_approval": {
      "status": "done",
      "date": "2000-01-01"
    },
    "p2_baseline": {
      "status": "pending"
    },
    "p2_candidate": {
      "status": "pending"
    },
    "p2_gates": {
      "status": "pending"
    },
    "p3_branch": {
      "status": "pending"
    },
    "p3_tests": {
      "status": "pending"
    },
    "p3_pr_draft": {
      "status": "pending"
    },
    "p3_pr_open": {
      "status": "pending"
    },
    "p4_dev": {
      "status": "pending"
    },
    "p4_dev_test": {
      "status": "pending"
    },
    "p5_confluence": {
      "status": "pending"
    },
    "p5_jira": {
      "status": "pending"
    },
    "p5_comms": {
      "status": "pending"
    },
    "p6_sync": {
      "status": "pending"
    },
    "p6_knowledge": {
      "status": "pending"
    },
    "p6_dataset": {
      "status": "pending"
    },
    "p6_gt_update": {
      "status": "pending"
    },
    "p7_uat": {
      "status": "pending"
    },
    "p7_uat_test": {
      "status": "pending"
    },
    "p8_dev_done": {
      "status": "pending"
    },
    "p8_notify": {
      "status": "pending"
    }
  }
}
[exit 0]
```


## Board and validate

```
$ python3 -B tools/case.py list
TKT-1      intake             prod     unknown          component=invoice item=totalAmount prs=0 regression=False
[exit 0]
```

```
$ python3 -B tools/case.py validate
PASS
[exit 0]
```


## A closed status needs every step resolved

Refused with the list of pending steps.

```
$ python3 -B tools/case.py update TKT-1 --status closed
REFUSED: nothing was written
  - status closed but intake/plan steps still pending: p0_git, p0_context, p0_jira, p0_config, p0_classify, p1_decisions, p1_plan
  - closed case with pending steps: p0_git, p0_context, p0_jira, p0_document, p0_config, p0_classify, p1_decisions, p1_plan, p2_baseline, p2_candidate, p2_gates, p3_branch, p3_tests, p3_pr_draft, p3_pr_open, p4_dev, p4_dev_test, p5_confluence, p5_jira, p5_comms, p6_sync, p6_knowledge, p6_dataset, p6_gt_update, p7_uat, p7_uat_test, p8_dev_done, p8_notify
[exit 1]
```


## A generic 10-step workflow

Same engine, another JSON file. The plan reminder names this workflow's own approval step.

```
$ python3 -B tools/case.py --workflow workflows/generic_10_steps.json new TKT-2
TKT-2/case.json created
[exit 0]
```

```
$ python3 -B tools/case.py --workflow workflows/generic_10_steps.json plan TKT-2 --approved-by anyone
plan approved; also run: case.py step <T> plan_approval done
TKT-2  status=intake  track=bug  component=None  item=None
[... 10 checklist lines omitted: same layout as the `next` output above ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): To Do -> In Progress -> In Review -> Done
NEXT: context - Read the ticket and all its comments, and any notes about this component
  how: open the ticket; read every comment; read the knowledge note for the component if one exists
[exit 0]
```


## A legacy case without a checklist

Older records are left alone; --init adds the checklist.

```
$ python3 -B tools/run_demo.py legacy TKT-9
legacy case TKT-9 written (no phase checklist); try: case.py checklist TKT-9, then --init
[exit 0]
```

```
$ python3 -B tools/case.py checklist TKT-9
TKT-9 has no phase checklist (legacy case); run: case.py checklist TKT-9 --init
[exit 0]
```

```
$ python3 -B tools/case.py checklist TKT-9 --init
TKT-9  status=intake  track=accuracy  component=None  item=None
[... 30 checklist lines omitted: same layout as the `next` output above ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```


## A broken workflow file is rejected (exit 2)

A file that is valid JSON but is not a workflow (here the project settings file) is a clean error, not a traceback.

```
$ python3 -B tools/case.py --workflow projects/demo_project/project.json list
workflow error: projects/demo_project/project.json: 'steps' must be a non-empty list
[exit 2]
```


## The walkthrough

One contract ticket from intake to a refused close, in a temporary folder. Checklist lines are hidden to keep it short.

```
$ python3 -B tools/run_demo.py walkthrough
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
One ticket, in a temporary folder. Checklist lines are hidden; refusals, NEXT and tracker lines are shown.

# A new contract-ticket gets a case folder and a checklist of pending steps.
$ python3 -B tools/case.py new TKT-1 --environment prod --component invoice --item totalAmount
TKT-1/case.json created
[exit 0]

# next names the first mandatory step: git first.
$ python3 -B tools/case.py next TKT-1
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# A skip without a reason is refused; nothing is written.
$ python3 -B tools/case.py step TKT-1 p0_trace skipped
REFUSED: nothing was written
  - p0_trace: skipped needs a reason
[exit 1]

# A skip with a reason is accepted (the machine checks that a reason exists, not what it says).
$ python3 -B tools/case.py step TKT-1 p0_trace skipped --reason 'no trace exists for this job type'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# Classify, then try to close the decisions step on the contract track with no decision recorded.
$ python3 -B tools/case.py update TKT-1 --root-cause config --track contract
TKT-1/case.json updated
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_decisions done
REFUSED: nothing was written
  - contract track: p1_decisions done but no decisions recorded
[exit 1]

# Record the decision (who decided is a label, not proof), then the step is accepted.
$ python3 -B tools/case.py decide TKT-1 empty_value --question 'Empty value: null or []?' --choice null --decided-by user
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_decisions done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# Pin an older frozen dataset version in the plan: refused, a newer frozen version exists and no decision names it.
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
REFUSED: nothing was written
  - plan pins form_alpha:v1 but newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...
[exit 1]

# Record the decision to keep the older version; the plan is saved and the warning still names the newer one.
$ python3 -B tools/case.py decide TKT-1 dataset_version --question 'Pin v1 or the newer frozen v2?' --choice 'keep v1: the ground truth of v2 is under review' --decided-by user
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
WARNING: newer frozen version(s) of form_alpha: v2; show them to the user and record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_plan done --evidence 'plan written before any run'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# The approval step cannot be marked done before an approver is named; then it can (a string is not an approval).
$ python3 -B tools/case.py step TKT-1 p1_approval done
REFUSED: nothing was written
  - p1_approval done but plan.approved_by is missing
[exit 1]
$ python3 -B tools/case.py plan TKT-1 --approved-by owner
plan approved; also run: case.py step <T> p1_approval done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_approval done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# Order of work: a DEV test cannot be done before the DEV deploy; a late status needs the early steps.
$ python3 -B tools/case.py step TKT-1 p4_dev_test done
REFUSED: nothing was written
  - p4_dev_test done but p4_dev is not done
[exit 1]
$ python3 -B tools/case.py update TKT-1 --status pr_open
REFUSED: nothing was written
  - status pr_open but intake/plan steps still pending: p0_git, p0_context, p0_jira, p0_config, p0_classify
[exit 1]

# Resolve the early steps; the late status is accepted.
$ python3 -B tools/case.py step TKT-1 p0_git done --evidence 'ticket worktree created'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_context done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_jira - Read the tracker ticket and all comments
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_jira done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_config done --evidence 'config backup before'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_classify done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py update TKT-1 --status pr_open
TKT-1/case.json updated
[exit 0]

# A dataset candidate needs confirmed ground truth; the workspace owner can confirm it (owner_confirmed).
$ python3 -B tools/case.py update TKT-1 --feeding-status candidate
REFUSED: nothing was written
  - only BU-confirmed or owner-confirmed ground truth can become a dataset candidate
[exit 1]
$ python3 -B tools/case.py update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate
TKT-1/case.json updated
[exit 0]

# The tracker gate only proposes a status; it needs DEV deploy, DEV test and the posted comment.
$ python3 -B tools/case.py step TKT-1 p4_dev done --evidence 'build and config live, read-back clean'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p4_dev_test done --evidence JOB-A
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p5_jira done
JIRA: status gate 'Dev Test' (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]

# Closing with pending steps is refused.
$ python3 -B tools/case.py update TKT-1 --status closed
REFUSED: nothing was written
  - closed case with pending steps: p0_document, p2_baseline, p2_candidate, p2_gates, p3_branch, p3_tests, p3_pr_draft, p3_pr_open, p5_confluence, p5_comms, p6_sync, p6_knowledge, p6_dataset, p6_gt_update, p7_uat, p7_uat_test, p8_dev_done, p8_notify
[exit 1]

# validate sees every case on disk: this one is consistent.
$ python3 -B tools/case.py validate
PASS
[exit 0]
[exit 0]
```
