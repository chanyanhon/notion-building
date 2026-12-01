# 9. Live Demo: The Bugfix Workflow Demo Repo

Navigation: Previous: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Everything on the slides is one idea: a ticket is a folder, and a checklist inside it names the next step and refuses to save a contradiction. Here is that idea as a small folder of Python, with no network and no tracker. I will create a ticket, ask what comes next, then do four things a tired person does: skip a step with no reason, test on DEV before deploying to DEV, approve a plan nobody wrote, and close a ticket with open steps. The save refuses each one and writes nothing. Then I will show you what it still cannot refuse: a name typed as an approver, and a reason that says n/a. Every ticket and value is invented. The lesson is the refusal and the exit code, not the data."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every ticket (`TKT-n`), reference, dataset ledger and value is invented, nothing talks to a tracker, a cloud account, git or a model, and the dates written into a case are a fixed toy date (2000-01-01).** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, in a temporary work folder. `python3 -B tools/capture_expected.py --check` printed `EXPECTED_OUTPUT.md is up to date`, the 115 tests passed (`Ran 115 tests ... OK`), and `python3 -B tools/check_parity.py` printed `PARITY: all agree`. Where this page trims an output it says so with a "[... trimmed: N ... ]" line; no word of a result is changed. The checklist lines that `step`, `plan` and `decide` print again after a change are trimmed to the changed rows (the pending rows are counted, not repeated); `next` prints all 30 once. Nothing here is a real ticket, a real job id or a real document value. Layout and the mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from the checklist code that we read: the 30 step ids in 9 phases and their order, which steps are flagged for approval, the tracker sequence (REQUIREMENT DONE, In Progress, Dev Test, Dev Done) and the two steps that the tool gates (`Dev Test` and `Dev Done`), the three tracks, the case statuses, the root causes, the four confirmation levels including `owner_confirmed`, the classes of message a save refuses, and the rule that pinning an older frozen dataset version is refused until a decision names why.
- **Series guidance**: the order in which this page tells the story and what to say about each refusal.
- **Demo choice**: the ticket ids, the fixed date, the five dataset ledgers (`form_alpha`, `form_beta`), the generic step titles and `how` texts, the word `REFUSED` and the exit codes of the demo tool. These are labelled "SIMULATION" or "demo" in the tool output or in the code.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages). It re-implements the case workflow of chapters 2, 3 and 5 on synthetic tickets: a case record (`case.json`), a checklist of 30 steps, a plan with an approval, recorded decisions, a dataset pin, and a save that validates the whole record before it writes.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/case.py` | The command line: `new`, `update`, `show`, `list`, `validate`, `next`, `checklist`, `step`, `plan`, `decide` | [[2. Core Idea: One Ticket, One Folder]], [[3. The Ticket Lifecycle]] |
| `tools/run_demo.py` | Tours: `workflow`, `rules`, `scenarios`, `datasets`, `legacy`, `walkthrough` | this page |
| `tools/scenarios.py` | 46 one-change scenarios, each with the rule classes that must fire | [[3. The Ticket Lifecycle]], [[6. Stopping Repeat Bugs and BU Blame]] |
| `tools/case_tool/` | The engine: `case_workflow.py` (checklist and rules), `cases.py` (the record), `dataset_pin.py`, `rule_classes.py`, `paths.py` | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| `tools/check_parity.py` | Optional: compares the demo with the real checklist code, read-only | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| `tools/capture_expected.py` | Regenerates or checks `EXPECTED_OUTPUT.md` | this page |
| `workflow.json`, `workflows/generic_10_steps.json` | The default 30-step workflow and a small generic one | [[Appendix D: Reference Example, the 30-Step Workflow]] |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
bugfix_workflow_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of the commands, with exit codes
  .gitignore                __pycache__/, *.pyc, projects/*/cases/, work/
  workflow.json             the default workflow: 9 phases, 30 steps, rules, tracker gates
  workflows/
    generic_10_steps.json   a small generic workflow; use it with --workflow
  projects/demo_project/
    project.json            tracker key TKT
    cases/                  your tickets appear here, one folder each (git-ignored)
  datasets/                 five synthetic ledger files for the dataset pin
  tools/
    case.py  run_demo.py  scenarios.py
    case_tool/              case_workflow.py  cases.py  dataset_pin.py  rule_classes.py  paths.py
    check_parity.py         optional: demo against the REAL checklist code, read-only
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        115 unittest tests
```

```mermaid
flowchart LR
  C[case.py command] --> M[change the record in memory]
  M --> V{validate the whole record}
  V -->|a problem| R[REFUSED, exit 1, nothing written]
  V -->|none| W[write case.json]
  W --> N[print checklist, NEXT and the tracker gate]
```

The idea behind the design: a save never writes an invalid record, and a person who is not sure what to do next runs `next`. The same engine runs the 30-step default and the 10-step generic file, because the process is data.

## Setup (1 minute, before the audience arrives)

Open a terminal in the `bugfix_workflow_demo/` folder and run:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
export DEMO_WORK=$(mktemp -d)
```

Expected: `Ran 115 tests ... OK` (exit 0), then `EXPECTED_OUTPUT.md is up to date` (exit 0). `-B` stops Python from writing `__pycache__` folders into the demo. `DEMO_WORK` sends every case to a temporary folder, so the demo leaves no case behind. Without it, cases go to `projects/demo_project/cases/` (git-ignored) and stay there. Set it in the same terminal that you use on stage; a new terminal does not have it. Do not edit the demo folder.

```
$ python3 -B -m unittest discover -s tests
----------------------------------------------------------------------
Ran 115 tests in 4.023s

OK
[exit 0]
```

```
$ python3 -B tools/capture_expected.py --check
EXPECTED_OUTPUT.md is up to date
[exit 0]
```

The seconds of the unit-test run vary; nothing else on this page does.

## Moment 1: the whole story in one command (1 minute 30 seconds)

`walkthrough` replays one contract ticket from intake to a refused close, in its own temporary folder (so it does not touch your `DEMO_WORK`). Checklist lines are hidden; refusals, `NEXT` lines, tracker lines and `WARNING` lines are shown. Read the `#` comments aloud: each one names what to notice. Look for five things: a refusal always says `nothing was written`; a skip needs a reason; a plan that pins an older frozen dataset version is refused, then accepted with a warning once a decision exists; the approval step needs a name, and any name works; the tracker status line says `none yet` until the right steps are done.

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

## Moment 2: the checklist and the next step (1 minute 15 seconds)

The workflow is a table: 9 phases, 30 steps, 9 flagged for approval, 5 marked "later" (steps that were added after cases already existed, so older records stay valid). The two tracker gates are the only status changes the tool proposes by itself; the first status of the sequence, `In Progress`, is proposed by the agent's text after the tracker ticket is read, not by this tool.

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

Now a ticket. `new` makes the folder and 30 pending steps. `next` prints the checklist (`[ ]` pending, `[x]` done, `[-]` skipped, `[~]` not applicable, `[approval]` a human must say yes) and names the first step that is still pending. The first step is git: the worktree.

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

A step is marked with its evidence. Evidence is an id, a count or a path, never a document value.

```
$ python3 -B tools/case.py step TKT-1 p0_git done --evidence 'ticket worktree created'
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 29 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

## Moment 3: the save refuses a contradiction (1 minute)

Four things a tired person does. Each exits with code 1 and prints `nothing was written`. Say the sentence and run `echo $?` once so that the audience sees the code.

| Command | One sentence |
|---|---|
| `step ... p0_trace skipped` | "A skip needs a reason." |
| `step ... p4_dev_test done` | "You cannot test on DEV before the DEV deploy." |
| `step ... p1_approval done` | "You cannot mark an approval done when no plan names an approver." |
| `update ... --status closed` | "You cannot close a ticket that has open steps." |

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

```
$ python3 -B tools/case.py update TKT-1 --status closed
REFUSED: nothing was written
  - status closed but intake/plan steps still pending: p0_context, p0_jira, p0_trace, p0_config, p0_classify, p1_decisions, p1_plan, p1_approval
  - closed case with pending steps: p0_context, p0_jira, p0_trace, p0_document, p0_config, p0_classify, p1_decisions, p1_plan, p1_approval, p2_baseline, p2_candidate, p2_gates, p3_branch, p3_tests, p3_pr_draft, p3_pr_open, p4_dev, p4_dev_test, p5_confluence, p5_jira, p5_comms, p6_sync, p6_knowledge, p6_dataset, p6_gt_update, p7_uat, p7_uat_test, p8_dev_done, p8_notify
[exit 1]
```

The last message appears twice because two rules fire: a late status needs the early steps resolved, and a closed case needs every step resolved. A save reports every problem it finds, not only the first.

## Moment 4: the same machine accepts a label (1 minute)

Now write a plan, name any approver, mark the approval step done. The machine accepts. Nothing shows that a person approved. Then skip a step with the reason `n/a`: accepted, because the machine checks that a reason exists, not what it says.

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 29 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py plan TKT-1 --approved-by anyone
plan approved; also run: case.py step <T> p1_approval done
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 29 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p1_approval done
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 8 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p0_trace skipped --reason n/a
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

This is the honest limit of any checklist: it can force a human to type something; it cannot force it to be true. The things a reviewer must still read are the evidence, the decider and the reason (Appendix E).

## Moment 5: every rule class, one change at a time (1 minute 15 seconds)

`rules` lists the 26 classes of message a save can refuse (the last class stands for one rule per pair of steps in `done_requires`), and ends with the advisory gaps: what no rule checks. `scenarios` changes a clean record in memory in 46 ways and shows the classes that fire. Rows that say "passes" are the gaps, kept on purpose.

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

The tool prints `46 scenarios, 0 not as expected`; the exit code is 0 when every row behaves as the story says and 1 when a row differs. The check against the real code (Moment 8) runs the same 46 records through both.

## Moment 6: the dataset pin and the confirmation levels (1 minute 15 seconds)

A plan may pin a dataset version (chapter 5: baseline and candidate must use the same one). Here the demo has five synthetic ledgers. Pinning an older frozen version is refused, unless a decision named `dataset_version` is recorded. A draft successor does not count: `form_beta:v1` has only a draft `v2`, so it is accepted. The refusal comes from the save, so nothing is written; after the decision, the same plan is saved and a `WARNING` still names the newer version, because the user must see it.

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

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
REFUSED: nothing was written
  - plan pins form_alpha:v1 but newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...
[exit 1]
```

```
$ python3 -B tools/case.py decide TKT-1 dataset_version --question 'Pin v1 or v2?' --choice 'keep v1' --decided-by user
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
decision dataset_version: keep v1 (by user)
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
WARNING: newer frozen version(s) of form_alpha: v2; show them to the user and record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
decision dataset_version: keep v1 (by user)
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

Then the confirmation levels (chapter 6). A dataset candidate needs confirmed ground truth: either BU-confirmed or owner-confirmed. The level is a label on the record. The demo accepts `owner_confirmed` with no decision behind it; whether a decision exists is checked by a person.

```
$ python3 -B tools/case.py update TKT-1 --feeding-status candidate
REFUSED: nothing was written
  - only BU-confirmed or owner-confirmed ground truth can become a dataset candidate
[exit 1]
```

```
$ python3 -B tools/case.py update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate
TKT-1/case.json updated
[exit 0]
```

## Moment 7: a hand-edited record (45 seconds)

`case.json` is a plain file. Anyone can edit it. The tool does not watch the file; it checks the whole record whenever it saves, and when you run `validate`. Mark `p4_dev_test` done by hand (the one-line edit below changes the record the same way an editor would), then run `validate`: it finds the contradiction. From then on every save of that case is refused until the record is consistent again, even a save of an unrelated step. `list` still works, because it only reads.

```
python3 -B -c "import json,os; p=os.environ['DEMO_WORK']+'/demo_project/cases/TKT-1/case.json'; d=json.load(open(p)); d['phases']['p4_dev_test']={'status':'done'}; json.dump(d,open(p,'w'),indent=2)"
```

```
$ python3 -B tools/case.py validate
[TKT-1] p4_dev_test done but p4_dev is not done
FAIL
[exit 1]
```

```
$ python3 -B tools/case.py step TKT-1 p0_context done
REFUSED: nothing was written
  - p4_dev_test done but p4_dev is not done
[exit 1]
```

```
$ python3 -B tools/case.py list
TKT-1      intake             prod     unknown          component=invoice item=totalAmount prs=0 regression=False
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p4_dev done --evidence x
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 7 pending checklist line(s), same layout as the `next` output ...]
[x] p4_dev        DEV deploy: code (build pipeline) and config (config store) are both live in DEV and the read-back diff is clean [approval]
[x] p4_dev_test   DEV test: a real job is verified on DEV with code and config both live
[... trimmed: 11 pending checklist line(s), same layout as the `next` output ...]
decision dataset_version: keep v1 (by user)
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

The fix is to do the missing step (or to put the file back by hand). A hand edit is therefore caught late and loudly, not silently. In the real workspace the git pre-commit hook and the agent's end-of-session check repeat `validate`, so a commit or a session end is the point where it is caught (Appendix E).

## Moment 8: is the demo the real checklist? (optional, 30 seconds)

`check_parity.py` loads the real `case_workflow.py`, `cases.py` and `dataset_pin.py` from the workspace, read-only and in process, builds records in memory, and compares step ids and order, approval flags, statuses, deciders, tracks, root causes, the tracker sequence and gates, checklist markers, the next-step answers, the dataset pin functions, and the rule classes that fire for the 46 scenarios. It writes nothing next to the real files. The output below shows the first rows and the last block; the middle rows are the same shape (`OK` plus what was compared).

```
$ python3 -B tools/check_parity.py
Parity: demo vs the real checklist code (read-only, in process; SIMULATION records)
Real files: ocr_eval_projects/src/ocr_eval_projects/{case_workflow,cases,dataset_pin}.py
Structure (real: 30 steps; demo: 30 steps)
  OK   step ids and their order
  OK   phase order (9 phases)
  OK   approval flags (9 flagged in the real list)
  OK   step statuses
  OK   deciders
  OK   tracks  real=('accuracy', 'contract', 'defect') demo=('accuracy', 'contract', 'defect')
  OK   case statuses
  OK   root causes
  OK   confirmation levels (incl. owner_confirmed)
  OK   dataset-feeding statuses
  OK   tracker status sequence
  OK   late statuses
  OK   early steps that a late status needs
  OK   added-later steps
  OK   legacy step ids
  OK   legacy ids migrated on load
Checklist behaviour (markers, next step, tracker gate)
  OK   markers [x] [-] [~] [ ] and [approval]: new case
  OK   next step: new case  real=p0_git demo=p0_git
[... trimmed: 69 line(s) ...]
  OK   dataset candidate, level owner_confirmed (passes)  demo=- real=-
  OK   regression pack, level unknown  demo=['regression_unconfirmed'] real=['regression_unconfirmed']
  OK   regression pack, level owner_confirmed (passes)  demo=- real=-
  OK   artifact without a SHA-256  demo=['artifact_hash'] real=['artifact_hash']
  OK   artifact tracked in git  demo=['artifact_in_git'] real=['artifact_in_git']
Commands of the real case.py
  mirrored by the demo:   checklist, decide, list, new, next, plan, show, step, update, validate
  not mirrored (listed):  cls-adopt, cls-promote, cls-verify, gt-update, materialize, promote, snapshot
Not compared, by design
  - titles and `how` texts of the steps (the demo's are generic and name no real script, account or profile)
  - record field names job_uuid, form, field (the demo uses reference_id, component, item) and the schema name
  - the ground-truth update ledger and the gt-update command (the step p6_gt_update exists, the ledger does not)
  - the git worktree itself: the step p0_git exists; no git command is run
  - promote, snapshot, materialize and the classification-dataset commands
  - real dates (the demo writes a fixed toy date), and config_versions, deployments, retest, tuned_on fields
  - anything that talks to a tracker, a cloud account, git or a model (the demo has none; it only prints the tracker status it would propose)
PARITY: all agree
[exit 0]
```

PASS means everything that is compared agrees at the time of writing. It also prints, by design, what is not compared: the step titles, the record field names, the ground-truth ledger, the git worktree itself, the promote, snapshot and materialize commands, the dates, and anything that talks to a tracker or the cloud. Exit 0 means all agree, 1 a difference, 3 the real files were not found (the demo stands alone). With no checkout it prints `SKIPPED` and exits 3.

## Moment 9: the advisory gaps (30 seconds, no command)

Point back at the last line of `rules`. It names four things that no rule enforces: that a human really approved (a name passes), that a decision's `decided_by` is true, that evidence text is real, and that `owner_confirmed` has a recorded decision behind it. Then say the sentence of the page: "A checklist moves the failure from forgetting to lying. Forgetting is silent; lying leaves a name, a date and a reason in the record, and that is something a reviewer can read."

## The three-command version (core path, 3 minutes)

If you have only three minutes, create the ticket before the talk (`python3 -B tools/case.py new TKT-1 --environment prod --component invoice --item totalAmount`) and run these three.

```
python3 -B tools/case.py next TKT-1
python3 -B tools/case.py step TKT-1 p1_approval done
python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
```

| Command | One sentence | Exit |
|---|---|---|
| `next` | "One command names the next mandatory step and the tracker status the case allows." | 0 |
| `step ... p1_approval done` | "A step cannot be marked done on a contradiction; nothing is written." | 1 |
| `plan ... --dataset-version form_alpha:v1` | "An older frozen dataset version needs a recorded decision." | 1 |

## How to run it live in 10 minutes

The times are guidance for the presenter, not a measurement.

| Minutes | What | Command (from the demo folder) |
|---|---|---|
| 0:00 | Setup done before the talk | `unittest`, `capture_expected.py --check`, `export DEMO_WORK=$(mktemp -d)` |
| 0:00 | Moment 1: the whole story | `run_demo.py walkthrough` |
| 1:30 | Moment 2: the checklist and the next step | `run_demo.py workflow`, `case.py new`, `next`, `step ... p0_git done` |
| 2:45 | Moment 3: the refusals | four commands exiting 1 |
| 3:45 | Moment 4: a label is accepted | `plan`, `plan --approved-by`, `step ... p1_approval done`, `step ... skipped --reason` |
| 4:45 | Moment 5: rule classes | `run_demo.py rules`, `scenarios` |
| 6:00 | Moment 6: dataset pin, confirmation levels | `run_demo.py datasets`, `plan --dataset-version`, `decide`, `update --feeding-status` |
| 7:15 | Moment 7: a hand-edited record | the one-line edit, `validate`, `step`, `list` |
| 8:00 | Moment 8: parity with the real code | `check_parity.py` |
| 8:30 | Moment 9: the advisory gaps | none |
| 9:00 | Wrap-up: what the demo does not model | none |

If you run late, drop Moments 1, 5 and 8 and keep the three-command version.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| `no case for TKT-1 in demo_project; create it first: ...` and exit code 2 | The case was not created, or this terminal does not have `DEMO_WORK` set (each terminal and each walkthrough has its own work folder) | Run `export DEMO_WORK=...` again in this terminal, then `case.py new` |
| `REFUSED: nothing was written` and exit code 1 | That is the lesson: a rule refused the change | Run `echo $?`, read the `-` lines, say which rule it is |
| `REFUSED: ... case already exists: case.json for TKT-1` | You ran `new` twice in the same work folder | Use another ticket number, for example `TKT-2` |
| `usage: ... invalid choice: ...` and exit code 2 | A mistyped step id, status or option; the message lists the valid choices | Copy a step id from `next` |
| `EXPECTED_OUTPUT.md is out of date` and exit code 1 | Someone edited a tool, or the Python minor version differs (tested on 3.12 only) | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` as the reference |
| `validate` prints `FAIL` after a hand edit | Moment 7, or an edit you did not intend | Do the missing step, or restore the file by hand |
| `check_parity.py` prints `SKIPPED: the real ocr_eval_projects files were not found ...` and exits 3 | The demo is not inside the workspace | Skip it; pass `--real-root <workspace root>` if you have the workspace |
| `workflow error: ...` and exit code 2 | A `--workflow` file that is not a workflow (duplicate step ids, a rule naming an unknown step, not JSON) | Use `workflow.json` or `workflows/generic_10_steps.json` |
| Old tickets are in the board | You ran without `DEMO_WORK`; cases stayed in `projects/demo_project/cases/` | They are git-ignored; remove the case folders you created |
| The audience asks "is this our real tool?" | The demo is a mini re-implementation | Say: "It shares the step ids, the flags and the rule classes with the real checklist; it does not share the step texts, git, the ground-truth ledger or any system. Appendix H lists what is and is not mirrored." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| The git worktree itself | The demo has the step `p0_git` but runs no git command and creates no worktree; the real rule (one worktree and branch per ticket, the main checkout stays on the base branch) is enforced by a script and by people | [[3. The Ticket Lifecycle]], [[7. Architecture in Four Boxes]] |
| The ground-truth update ledger and `gt-update` | The step `p6_gt_update` exists; the lineage ledger, the link between a ticket and a change, and the freeze do not | [[6. Stopping Repeat Bugs and BU Blame]] |
| `promote`, `snapshot`, `materialize`, the classification commands | Turning a BU case into the permanent regression set is not simulated | [[6. Stopping Repeat Bugs and BU Blame]] |
| The text of the steps | Titles and `how` lines are generic on purpose: they name no real script, account or profile. The step ids, order and approval flags are the real ones | [[Appendix D: Reference Example, the 30-Step Workflow]] |
| Experiments, gates and staged repeats | The plan stores text (variants, documents, repeats, gates); nothing runs and no gate number is evaluated | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] |
| The trace, the original document and the config backup | The demo records that the step is done and an evidence string; it reads no log and no document | [[4. Evidence First: Intake, Trace, Original and Parity]] |
| The agent hooks | The real workspace asks or denies risky commands and refuses to end a session when checks fail; the demo has no hook | [[Appendix E: Decision and Approval Rules]] |
| The tracker, a pull request, a deploy, a UAT promotion check | The demo prints the tracker status it would propose and never sets one | [[3. The Ticket Lifecycle]], [[Appendix C: Command Reference]] |
| Real record fields and error output | The real record has `job_uuid`, `form`, `field`; the demo has `reference_id`, `component`, `item`. The real script lets a refused save surface as an error; the demo prints `REFUSED` and exits 1 | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| Approval | A done approval step is a label with a name. It is not an approval | [[Appendix E: Decision and Approval Rules]] |
| Real tickets, documents and customers | Every value is a placeholder: **SIMULATION** | [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] |

## Where "SIMULATION" appears

The tools print the label themselves, so a screenshot is never mistaken for a record.

| Where | The label |
|---|---|
| Every tour of `run_demo.py`, second line | "SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker." |
| `check_parity.py` | "SIMULATION records" in its first line |
| `EXPECTED_OUTPUT.md` | Intro line: SIMULATION, invented tickets (TKT-n), no network, no tracker |
| `case.json` dates | A fixed toy date (2000-01-01); `DEMO_TODAY` overrides it |
| Ticket ids | Always `TKT-n`; evidence strings are placeholders |

## Key takeaways

1. The checklist is a machine: one command names the next step, and a save that contradicts the record is refused with exit code 1 and nothing written. A person who is unsure runs `next`.
2. The order of work is data: a DEV test needs the DEV deploy, a tracker close-out needs the UAT test, a late status needs the early steps. A refusal lists every rule that fired, not only the first.
3. The machine checks shape, not truth: an approver name, a reason that says `n/a`, a `decided_by` label and an `owner_confirmed` level pass if they exist. Reviewers carry the rest; that is why the evidence is an id, a count or a path.
4. A dataset pin is a decision, not a default: an older frozen version is refused until a decision names why, and a hand-edited record is caught by `validate` and blocks later saves until it is fixed.
5. The demo shares step ids, approval flags, statuses and rule classes with the real checklist (the parity check agrees at the time of writing), and does not share the step texts, git, the ground-truth ledger, the hooks or any system.

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
