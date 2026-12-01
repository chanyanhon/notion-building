# Bugfix Workflow Demo

A small, dependency-free tool (Python 3 standard library only, no network, no tracker, tested on Python 3.12) that makes one idea runnable:

> One ticket, one folder, and a checklist that names the next mandatory step, with a save that refuses a contradiction.

Everything here is **synthetic**. **SIMULATION: a toy ticket workflow. Tickets (`TKT-n`), ids, dataset ledgers and values are invented, nothing talks to a tracker, a cloud account, git or a model, and the dates written into a case are a fixed toy date.** The step ids, their order, the approval flags, the tracker sequence and the rule classes mirror a real checklist (`tools/check_parity.py` compares them with the real code); the step texts do not.

## What it shows

| Idea (chapter) | Where in the demo |
|---|---|
| The ticket folder and the case record (2) | `tools/case.py new`, `show`, `list` |
| The checklist, the next step, approval stops, skip with a reason (3) | `case.py next`, `step`, `workflow.json` |
| Git first: the worktree step is step 1 (3, 5) | step `p0_git` (the step only; no git command is run) |
| Decisions with a decider label, the contract track needs them (3, 6) | `case.py decide`, rule class `contract_no_decisions` |
| The plan before any run, approval, advisory gaps (5) | `case.py plan`, rule classes `runs_no_plan`, `plan_empty`, `approval_no_approver` |
| Dataset pin: an older frozen version needs a recorded decision (5, 6) | `case.py plan --dataset-version`, `run_demo.py datasets` |
| Order of work: DEV before DEV test, UAT test before close-out (3) | `rules.done_requires`, classes `requires:<a>><b>` |
| Confirmation levels incl. `owner_confirmed`, regression pack, dataset candidate (6) | `case.py update --expected-value-status ... --feeding-status ...` |
| Tracker gates are proposals, not actions (3) | the `JIRA:` lines of `next` |
| Older records are not blocked by newer steps; legacy cases (3) | `added_later`, `legacy_step_ids`, `case.py checklist --init` |
| What the machine cannot prove (3, 6) | `run_demo.py rules` (last lines), `run_demo.py scenarios` rows that say "passes" |

## Layout

```
bugfix_workflow_demo/
  README.md                 this file
  EXPECTED_OUTPUT.md        real output of 24 commands, captured by tools/capture_expected.py
  workflow.json             the default workflow: 9 phases, 30 steps, rules, tracker gates (mirrors the real shape)
  workflows/
    generic_10_steps.json   a small generic starting point; use it with --workflow
  projects/demo_project/
    project.json            tracker key TKT
    cases/                  your tickets appear here, one folder each (git-ignored)
  datasets/                 five synthetic ledger files (form_alpha v1..v3, form_beta v1..v2) for the dataset pin
  tools/
    case.py                 the command line (kept from the first version)
    run_demo.py             tours: workflow, rules, scenarios, datasets, legacy, walkthrough
    scenarios.py            46 one-change-to-a-clean-record scenarios with the rule classes that must fire
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    check_parity.py         optional: compare with the REAL checklist code (read-only, in process)
    case_tool/
      case_workflow.py      loads the workflow, checklist logic, validate rules
      cases.py              the case record: create, load, save, validate
      dataset_pin.py        newer frozen versions of a pinned dataset version
      rule_classes.py       names for the classes of validate message
      paths.py              repo root, exit codes, toy clock
  tests/test_demo.py        unittest, 115 tests, deterministic (replaces the old bash smoke test)
```

Run the tests: `python3 -B -m unittest discover -s tests`. Everything below runs from this folder. Output is deterministic: no timestamps, no random numbers, no absolute paths. Tests, `capture_expected.py` and `walkthrough` use a temporary work folder (`DEMO_WORK`), so they leave no case behind.

Exit codes: `0` ok / PASS, `1` a rule refused the change (nothing was written) or `validate` found problems, `2` bad usage, unknown case or project, or a broken workflow file, `3` `check_parity.py` skipped (the real files were not found).

## Run it (about 10 minutes)

**The whole story first** (a temporary folder, nothing is left behind):

```
python3 -B tools/run_demo.py walkthrough
```

**1. The checklist and the next step.**

```
C="python3 -B tools/case.py"
$C new TKT-1 --environment prod --component invoice --item totalAmount
$C next TKT-1                          # 30 steps, [approval] flags, tracker lines, NEXT: p0_git
$C step TKT-1 p0_git done --evidence "ticket worktree created"
```

**2. The save refuses a contradiction (exit 1, nothing written).**

```
$C step TKT-1 p0_trace skipped         # a skip needs a reason
$C step TKT-1 p4_dev_test done         # needs p4_dev first
$C step TKT-1 p1_approval done         # needs plan.approved_by
$C update TKT-1 --status closed        # needs every step resolved
```

**3. The same machine accepts a label.**

```
$C plan TKT-1 --variants baseline,candidate --approver owner
$C plan TKT-1 --approved-by anyone     # prints: also run: case.py step <T> p1_approval done
$C step TKT-1 p1_approval done         # accepted: a string is not an approval
$C step TKT-1 p0_trace skipped --reason "n/a"     # accepted: presence is checked, meaning is not
```

**4. The dataset pin and the confirmation levels.**

```
python3 -B tools/run_demo.py datasets
$C plan TKT-1 --dataset-version form_alpha:v1      # REFUSED: a newer frozen version exists
$C decide TKT-1 dataset_version --question "Pin v1 or v2?" --choice "keep v1" --decided-by user
$C plan TKT-1 --dataset-version form_alpha:v1      # saved, with a WARNING naming v2
$C update TKT-1 --feeding-status candidate         # REFUSED: needs confirmed ground truth
$C update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate   # accepted
```

**5. Every rule class, one change at a time.**

```
python3 -B tools/run_demo.py rules
python3 -B tools/run_demo.py scenarios
python3 -B tools/run_demo.py workflow
```

**6. Another workflow, and a legacy case.**

```
$C --workflow workflows/generic_10_steps.json new TKT-2
$C --workflow workflows/generic_10_steps.json next TKT-2
python3 -B tools/run_demo.py legacy TKT-9
$C checklist TKT-9 --init
```

Or set `CASE_WORKFLOW=<file>`. A broken workflow file is rejected with a clean message (duplicate step ids, rules that name unknown steps, missing fields, not JSON).

## Change the workflow to fit your team

Everything about the process lives in a workflow JSON file:

| Key | Meaning |
|---|---|
| `steps` | The checklist, in order. Each step has `id`, `title`, `how`, `needs_approval`. |
| `statuses`, `root_causes`, `tracks` | Allowed case statuses, root causes, tracks. |
| `jira_status_sequence`, `jira_gates` | The tracker statuses in order, and which steps must be done before each is proposed. |
| `rules.plan_step`, `rules.approval_step` | The plan must exist when its step is done; the approval step needs `plan.approved_by`. |
| `rules.done_requires` | Step X cannot be done before Y is done. |
| `rules.late_statuses`, `rules.late_requires_resolved` | A late case status needs these steps resolved. |
| `rules.contract_track` | `{track, decisions_step}`: that track needs a recorded decision before the step is done. |
| `rules.pr_step` | A recorded PR needs this step (the PR draft) resolved. |
| `rules.added_later` | Steps added after cases existed: only expected in cases that already carry them. |
| `rules.legacy_step_ids` | Old step id to current id, migrated when a case is loaded. |

All rule keys except `steps`, `statuses`, `root_causes` and `tracks` are optional. The dataset pin rule is built in.

## Mirrored, not mirrored

`check_parity.py` compares the demo with the real checklist code. At the time of writing it reports everything it compares as agreeing; the table says what is compared and what is not.

| Real feature | In the demo |
|---|---|
| 30 steps in 9 phases, their order, approval flags | mirrored (compared) |
| step statuses, deciders, tracks, case statuses, root causes | mirrored (compared) |
| `owner_confirmed` and the other confirmation levels, regression-pack and dataset-candidate rules | mirrored (compared by 46 scenarios) |
| the worktree step `p0_git` | the step is mirrored; **no git command and no worktree** exist in the demo |
| dataset pin: refuse an older frozen version without a decision | mirrored (logic compared on synthetic ledgers laid out in a temporary folder) |
| tracker sequence and gates, next step, checklist markers, added-later steps, legacy step ids | mirrored (compared) |
| validate rule classes (checklist and record level) | mirrored (compared); the demo adds one class per `done_requires` pair |
| step titles and `how` texts | **not mirrored**: generic on purpose (no real script, account or profile names) |
| record fields `job_uuid`, `form`, `field`; schema name | **not mirrored**: the demo uses `reference_id`, `component`, `item` and its own schema name |
| the ground-truth update ledger and `gt-update` | **not mirrored**: the step `p6_gt_update` exists, the ledger does not |
| `promote`, `snapshot`, `materialize`, the classification commands | **not mirrored** |
| dates, `config_versions`, `deployments`, `retest`, `tuned_on` | **not mirrored**: the demo writes a fixed toy date |
| error output | **different**: the demo prints `REFUSED` and exit 1; the real script lets the error surface |

## Design decisions and limits

- **The machine checks shape, not truth.** A reason, an approver name, a `decided_by` label, evidence text and an `owner_confirmed` level pass if they exist. The scenarios marked "passes" are these gaps, kept on purpose.
- **A save validates the whole record first.** One invalid case blocks every later save of it until fixed (same as the real record). A hand edit is caught only when something runs `validate`.
- **The pin check refuses at save time.** In the real script the plan is saved through the same validating save, so pinning an older frozen version with no decision is refused there too (the warning line appears only when a decision already exists). The demo reproduces that order.
- **The workflow is data.** The engine is one small module; the 30-step default and the generic 10-step file use the same code.
- **The default workflow is production-shaped.** The first version of this demo defaulted to a 10-step workflow; that file is now `workflows/generic_10_steps.json`, and the old `full_30_steps_example.json` became the default `workflow.json`.
- **Toy clock.** Dates are a fixed value (`DEMO_TODAY` overrides it); nothing reads a real clock.
- **Not a security boundary.** It is a checklist helper, not an access control; the files are plain JSON that anyone can edit.
- **Counts are the demo's own.** 30 steps, 9 phases and the number of rule classes are read from the files here and compared with the real code at the time of writing; they can drift, which is what `check_parity.py` is for.

## Optional: parity with the real code

```
python3 -B tools/check_parity.py
```

It loads the real `case_workflow.py`, `cases.py` and `dataset_pin.py` from the workspace (read-only, in process, bytecode writing off), builds records in memory, copies the synthetic ledgers into a temporary folder in the real layout, and compares step ids and order, approval flags, statuses, the tracker sequence and gates, checklist markers, next-step answers, the dataset pin functions, and the rule classes that fire for the 46 scenarios. It also lists which commands of the real `case.py` the demo has. Exit 0 all agree, 1 a difference, 3 the real files were not found (the demo stands alone). `tests/test_demo.py` also runs it on a deliberately altered copy to show that a difference is reported.

## Rules to keep when you use it for real

- No customer or document values in `case.json`, `handoff.md`, the tracker or chat. Ids, counts and hashes only.
- Keep `data/` and `evidence/` out of git.
- Never skip a step without a reason that a reader can check.
- Do not add network calls or credentials to this repo.
