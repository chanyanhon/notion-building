# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Decision and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the bugfix workflow demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every ticket (`TKT-n`), dataset ledger and value in the demo is invented (SIMULATION); the lesson is the refusal and the exit code, not the data. Do not give the answer before the user has tried. If a user's output differs, check the Python version, whether a tool or the workflow file was edited, and whether `DEMO_WORK` was set in this terminal, then run `python3 -B tools/capture_expected.py --check`. The demo has no network, tracker, git or cloud access and holds no customer data.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `bugfix_workflow_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 75 minutes for all five exercises, 10 to 20 minutes each (ILLUSTRATIVE planning figure, not a measurement).

Work in the `bugfix_workflow_demo/` folder. Do not edit the tools. Run the checks first:

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 115 tests ... OK`, then `EXPECTED_OUTPUT.md is up to date` (exit 0 for both). Start every exercise with a fresh work folder, so that the answer key matches and nothing stays behind:

```
export DEMO_WORK=$(mktemp -d)
C="python3 -B tools/case.py"
```

To see an exit code, run `echo $?` right after a command; it is half of every answer here. Page references: the method is chapters 2, 3, 5 and 6, the demo is chapter 9, the options are in [[Appendix C: Command Reference]], the step list is [[Appendix D: Reference Example, the 30-Step Workflow]].

## Exercise 1: one ticket from intake to an approved plan

**Goal.** Practice chapters 2 and 3: the checklist names the next step, a skip needs a reason, the contract track needs a decision, and an approval needs a name.

**Steps.**

1. Create a ticket and read the checklist:

```
$C new TKT-1 --environment prod --component invoice --item totalAmount
$C next TKT-1
```

   - a. How many steps are there, and how many are flagged `[approval]`?
   - b. Which step is `NEXT`, and what does the `JIRA:` line say about the tracker status?

2. Mark the first step done, with evidence, then ask again:

```
$C step TKT-1 p0_git done --evidence "ticket worktree created"
```

   - c. Which step is `NEXT` now?

3. Try to skip the trace step without a reason, then with one:

```
$C step TKT-1 p0_trace skipped
$C step TKT-1 p0_trace skipped --reason "no trace exists for this job type"
```

   - d. What is the exit code of the first command, and was anything written?
   - e. How does the second command show the skip, and which step is `NEXT` afterwards? Why?

4. Classify the ticket as a contract change and try to close the decisions step:

```
$C update TKT-1 --root-cause config --track contract
$C step TKT-1 p1_decisions done
$C decide TKT-1 empty_value --question "Empty value: null or []?" --choice null --decided-by user
$C step TKT-1 p1_decisions done
```

   - f. What does the first `p1_decisions done` say, and what changed for the second?

5. Write the plan, then approve it:

```
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner
$C step TKT-1 p1_plan done --evidence "plan written before any run"
$C step TKT-1 p1_approval done
$C plan TKT-1 --approved-by owner
$C step TKT-1 p1_approval done
$C validate
```

   - g. What does the first `p1_approval done` say? What does `--approved-by` print?
   - h. After the approval, which step is `NEXT`? What does that tell you about how `next` chooses?

## Exercise 2: break the order on purpose

**Goal.** Practice chapter 3's order of work. Predict the message and the exit code first, then run.

**Steps.**

1. Create a clean ticket and predict the result of each attempt (write the exit code and the idea of the message):

```
$C new TKT-1 --environment prod
$C step TKT-1 p4_dev_test done
$C step TKT-1 p7_uat_test done
$C step TKT-1 p8_dev_done done
$C step TKT-1 p8_notify done
$C step TKT-1 p1_plan done
$C update TKT-1 --status pr_open
$C update TKT-1 --status closed
$C update TKT-1 --status launched
$C update TKT-1 --run run-1
$C update TKT-1 --pr pr-1
$C new BAD-1
$C new TKT-1
$C step TKT-9 p0_git done
```

2. Run them and compare. Then check that nothing changed:

```
$C show TKT-1
$C validate
```

   - a. Which two of the thirteen attempts exit with `2`, and what separates them from the ones that exit with `1`?
   - b. Why does the `closed` attempt print two `-` lines?
   - c. Which messages name the pair of steps (a step and its prerequisite)?
   - d. After all of this, what does `validate` print?

## Exercise 3: the dataset pin and the confirmation levels

**Goal.** Practice chapters 5 and 6: baseline and candidate must use the same dataset version, an older frozen version needs a decision, and only confirmed ground truth can feed a dataset.

**Steps.**

1. Look at the five synthetic ledgers and what pinning each does:

```
python3 -B tools/run_demo.py datasets
$C new TKT-1 --environment prod
```

   - a. Which versions are frozen and which are drafts? Which pins does the table refuse, and why?

2. Try four pins in a plan (the same plan options each time; add `--dataset-version`):

```
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v1
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v2
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_beta:v1
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha
```

   - b. Which are accepted, which refused, and what is the exit code of a refusal?
   - c. Why is `form_beta:v1` accepted although `form_beta:v2` exists?

3. Pin the older version with a recorded decision:

```
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v1
$C decide TKT-1 dataset_version --question "Pin v1 or v2?" --choice "keep v1" --decided-by user
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v1
```

   - d. What changes between the first and the third command? What does the third print before the checklist?

4. Try to make the case a dataset candidate and a regression-pack case:

```
$C update TKT-1 --feeding-status candidate
$C update TKT-1 --regression-pack yes
$C update TKT-1 --expected-value-status pending_bu --feeding-status candidate
$C update TKT-1 --expected-value-status owner_confirmed --regression-pack yes --feeding-status candidate
```

   - e. Which are refused, with what message, and which is accepted?
   - f. What did the accepted command require in the record, and what did it not require?

## Exercise 4: what the machine cannot prove, and a hand-edited record

**Goal.** Practice chapter 6's honest limits and the demo's one hidden trap: the file can be edited by hand.

**Steps.**

1. Fill the record with labels and see what the machine accepts:

```
$C new TKT-1 --environment prod
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner
$C plan TKT-1 --approved-by anyone
$C step TKT-1 p1_approval done
$C step TKT-1 p0_trace skipped --reason "n/a"
$C update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate
$C show TKT-1 | grep -E 'expected_value_status|decisions|approved_by|candidate'
```

   - a. Which of these did the machine accept, and which facts did it not check? Read the last output: is there a decision behind `owner_confirmed`?

2. Edit the record by hand: mark `p4_dev_test` done while `p4_dev` is pending, then see what happens:

```
python3 -B -c "import json,os; p=os.environ['DEMO_WORK']+'/demo_project/cases/TKT-1/case.json'; d=json.load(open(p)); d['phases']['p4_dev_test']={'status':'done'}; json.dump(d,open(p,'w'),indent=2)"
$C validate
$C step TKT-1 p0_context done
$C step TKT-1 p4_dev done --evidence "build and config live"
$C validate
$C new TKT-2 --environment prod
$C step TKT-2 p0_git done
$C list
```

   - b. Who noticed the edit, and when? Did the save of an unrelated step succeed?
   - c. What fixed it? Did the second ticket suffer?

3. Add the checklist to an older record:

```
python3 -B tools/run_demo.py legacy TKT-9
$C checklist TKT-9
$C checklist TKT-9 --init
$C validate
```

   - d. What does the middle command say, and why does `validate` not complain about the legacy case before `--init`?

## Exercise 5: change the workflow, then break the file

**Goal.** Practice the idea that the process is data (chapter 2 and Appendix H): add a step and a rule, see the engine follow, then see it reject a broken file.

This is the only exercise that writes inside the demo folder: it creates `workflows/my_workflow.json`. Delete the file when you are done.

**Steps.**

1. Copy the generic workflow:

```
cp workflows/generic_10_steps.json workflows/my_workflow.json
```

2. In `workflows/my_workflow.json`, add this object to `steps`, right after the step `verify`, and change the rule `"ship": ["verify"]` in `done_requires` to `"ship": ["verify", "security_review"]`:

```
    {
      "id": "security_review",
      "title": "Security review of the change",
      "how": "ask the security reviewer; record the outcome as an id or a count",
      "needs_approval": true
    },
```

3. Run it (note that `--workflow` comes before the command):

```
$C --workflow workflows/my_workflow.json new TKT-3
$C --workflow workflows/my_workflow.json next TKT-3
$C --workflow workflows/my_workflow.json step TKT-3 verify done
$C --workflow workflows/my_workflow.json step TKT-3 ship done
python3 -B tools/run_demo.py --workflow workflows/my_workflow.json rules
```

   - a. How many steps does `next` print, and where is `security_review`?
   - b. After `verify done`, what does the `JIRA:` line say? Is the new step part of that gate?
   - c. What does `ship done` say? Which pairs does `rules` list for this workflow?

4. Break the file on purpose. Give two steps the same id, then (in a fresh copy) make a rule name a step that does not exist:

```
$C --workflow workflows/my_workflow.json list
```

   - d. What is the message and the exit code in each case?

5. Run the generic workflow as it is, and (inside the workspace) the parity check:

```
$C --workflow workflows/generic_10_steps.json new TKT-4
$C --workflow workflows/generic_10_steps.json next TKT-4
python3 -B tools/check_parity.py
rm workflows/my_workflow.json
```

   - e. What is the tracker sequence of the generic workflow? What does the parity check say, and why does it not care about your workflow file?

## Answer key (SIMULATION)

All values were produced by running the commands on 2026-11-27 with Python 3.12.4. They are invented.

### Exercise 1 (SIMULATION)

- a. 30 steps; 9 are flagged `[approval]` (`p1_approval`, `p3_pr_open`, `p4_dev`, `p5_confluence`, `p5_jira`, `p6_gt_update`, `p7_uat`, `p8_dev_done`, `p8_notify`).
- b. `NEXT: p0_git` (git first: the worktree). The `JIRA:` line says `status gate none yet (propose only; changing the tracker needs the user's approval)` and the allowed order `REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done`. The gate stays empty until `p4_dev`, `p4_dev_test` and `p5_jira` are done.
- c. `NEXT: p0_context`.
- d. Exit `1`. The output is `REFUSED: nothing was written` and `- p0_trace: skipped needs a reason`. Nothing was written: the step stays pending.
- e. The row becomes `[-] p0_trace      Read the log trace of the job (no trace exists for this job type)`, exit `0`. `NEXT` is still `p0_context`: `next` names the first step that is still pending in the workflow order, and `p0_context` was never done.
- f. The first says `REFUSED: nothing was written` and `- contract track: p1_decisions done but no decisions recorded` (exit `1`). After `decide` the checklist prints `decision empty_value: null (by user)` and the second `p1_decisions done` is accepted. The `decided_by` value is a label from a fixed list; the tool does not check who really decided.
- g. `- p1_approval done but plan.approved_by is missing` (exit `1`). `plan --approved-by owner` prints `plan approved; also run: case.py step <T> p1_approval done`, then the checklist. The approval is a label with a name: any name works.
- h. `NEXT: p0_context` again, and `validate` prints `PASS`. The approval step is only the tenth in the order; `next` still points to the first pending step, so a late step can be done while earlier ones are pending (a late status is what is guarded, Exercise 2).

### Exercise 2 (SIMULATION)

| Attempt | Exit | Message idea |
|---|---|---|
| `step ... p4_dev_test done` | 1 | `p4_dev_test done but p4_dev is not done` |
| `step ... p7_uat_test done` | 1 | `p7_uat_test done but p7_uat is not done` |
| `step ... p8_dev_done done` | 1 | `p8_dev_done done but p7_uat_test is not done` |
| `step ... p8_notify done` | 1 | `p8_notify done but p8_dev_done is not done` |
| `step ... p1_plan done` | 1 | `p1_plan done but plan is empty` |
| `update ... --status pr_open` | 1 | `status pr_open but intake/plan steps still pending: p0_git, p0_context, p0_jira, p0_trace, p0_config, p0_classify, p1_decisions, p1_plan, p1_approval` |
| `update ... --status closed` | 1 | the same message with `closed`, and `closed case with pending steps: ...` listing all 30 steps (two lines) |
| `update ... --status launched` | 2 | `invalid choice: 'launched'` with the list of statuses (an argparse usage error; nothing reached the engine) |
| `update ... --run run-1` | 1 | `runs recorded but no plan (p1_plan): write the plan before spending effort` |
| `update ... --pr pr-1` | 1 | `PR recorded but p3_pr_draft is pending` |
| `new BAD-1` | 1 | `ticket does not start with jira_project key` |
| `new TKT-1` (again) | 1 | `case already exists: case.json for TKT-1` |
| `step TKT-9 p0_git done` | 2 | `no case for TKT-9 in demo_project; create it first: ...` |

- a. `update --status launched` and `step TKT-9 ...` exit `2`: a usage error and an unknown case, so no rule was evaluated. Exit `1` means a rule looked at a well-formed request and refused it, and nothing was written.
- b. Two rules fire for a closed status: a late status needs the early steps resolved (the first line, listing the nine early steps) and a closed case needs every step resolved (the second, listing all 30). A save reports every problem, not only the first.
- c. The four `requires` messages: `p4_dev_test` after `p4_dev`, `p7_uat_test` after `p7_uat`, `p8_dev_done` after `p7_uat_test`, `p8_notify` after `p8_dev_done`. They come from the `done_requires` rule of the workflow file.
- d. `PASS`: every refused change left the record untouched (`show` prints the same 30 pending steps).

### Exercise 3 (SIMULATION)

- a. `form_alpha` `v1` and `v2` are frozen, `v3` is a draft; `form_beta` `v1` is frozen, `v2` is a draft. The table refuses `form_alpha:v1` (`newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...`) and `form_alpha` (`dataset_version must look like <dataset>:<version>, for example form_alpha:v1`). It accepts `form_alpha:v2`, `form_beta:v1` and `form_gamma:v1`.
- b. `form_alpha:v1` is refused (exit `1`, `nothing was written`, with the message of a. above). `form_alpha:v2` and `form_beta:v1` are accepted (exit `0`, the checklist is printed). `form_alpha` is refused with the `must look like` message.
- c. A draft successor is ignored: only a newer frozen version counts, and `form_beta:v2` is still a draft. `form_gamma:v1` is accepted too, because there is no ledger to compare with.
- d. The first is refused; the third is saved because a decision named `dataset_version` now exists (it prints the checklist with `decision dataset_version: keep v1 (by user)`). Before the checklist it prints `WARNING: newer frozen version(s) of form_alpha: v2; show them to the user and record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user`. The warning stays so that the user still sees the newer version.
- e. `update --feeding-status candidate` is refused: `only BU-confirmed or owner-confirmed ground truth can become a dataset candidate`. `--regression-pack yes` is refused: `regression_pack requires expected_value_status bu_confirmed or owner_confirmed`. `--expected-value-status pending_bu --feeding-status candidate` is refused with the first message. `--expected-value-status owner_confirmed --regression-pack yes --feeding-status candidate` is accepted (`TKT-1/case.json updated`).
- f. It required a confirmation level in `bu_confirmed` or `owner_confirmed`. It did not require a recorded decision behind `owner_confirmed`: the demo's help text says it should, and the rule list names it as an advisory gap.

### Exercise 4 (SIMULATION)

- a. All six commands exit `0`. The machine accepted: an approver called `anyone` and the approval step done; a skip with the reason `n/a`; the level `owner_confirmed` with a candidate status. It checked that each field exists, not that it is true. The filtered `show` prints `"expected_value_status": "owner_confirmed"`, `"status": "candidate"`, `"decisions": []` and `"approved_by": "anyone"`: there is no decision behind `owner_confirmed`.
- b. `validate` noticed it, when you ran it: `[TKT-1] p4_dev_test done but p4_dev is not done` and `FAIL` (exit `1`). The save of an unrelated step was refused with the same message (`REFUSED: nothing was written`, exit `1`): one invalid record blocks every later save of that case until it is fixed. `list` and `show` still work because they only read.
- c. Doing the missing step (`step TKT-1 p4_dev done --evidence "build and config live"`), after which `validate` prints `PASS`. (Putting the file back by hand would do too.) The second ticket was not affected: `TKT-2` saved normally, and `list` shows both.
- d. `TKT-9 has no phase checklist (legacy case); run: case.py checklist TKT-9 --init`, exit `0`. The checklist rules only apply to cases that carry a checklist, so a legacy case passes `validate`; `--init` adds the 30 pending steps and the rules apply from then on. Older records are not blocked by newer steps.

### Exercise 5 (SIMULATION)

- a. 11 lines, one per step; `security_review` is the ninth, between `verify` and `ship`, flagged `[approval]`. The tracker sequence line says `To Do -> In Progress -> In Review -> Done`.
- b. `JIRA: status gate 'In Review' (propose only; changing the tracker needs the user's approval)`. The gate in the file is `{"status": "In Review", "requires": ["verify"]}`: the new step is not part of it, because you did not add it to `jira_gates`. A rule and a gate are two separate settings.
- c. `REFUSED: nothing was written` and `- ship done but security_review is not done` (exit `1`). `rules` lists the pairs `ship>verify, ship>security_review, wrap_up>ship`.
- d. A duplicate id: `workflow error: workflows/<file>: step ids must be unique`, exit `2`. A rule that names an unknown step: `workflow error: workflows/<file>: rules refer to unknown step ids: no_such_step`, exit `2`. Both are clean messages, not tracebacks, and no case is touched.
- e. `To Do -> In Progress -> In Review -> Done`; `next` starts with `NEXT: context`. `check_parity.py` prints `PARITY: all agree` (exit `0`) inside the workspace; when the real files are not found it prints a `SKIPPED` line and exits `3` (read in the code, not run here). It compares the demo's default 30-step workflow with the real checklist code; your workflow file is not part of that comparison.

---

Related: [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[3. The Ticket Lifecycle]] | [[6. Stopping Repeat Bugs and BU Blame]]

Navigation: Previous: [[Appendix E: Decision and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
