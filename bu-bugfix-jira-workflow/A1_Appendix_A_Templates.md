# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: these are placeholder templates. Sections A to E match the demo repo described in [[Appendix H: Demo Repo Location and Mapping to Production]]; sections F to P are record and message skeletons that follow the agent file `.github/agents/bu-bugfix.agent.md`. Angle brackets are placeholders to replace. Content marked SIMULATION is invented to show the shape and is not real. Do not paste real document values, ticket identifiers or job identifiers into shared copies of these templates.

---

## A. Ticket folder skeleton

```
cases/<TICKET>/
  case.json
  handoff.md
  data/        (the stored original + a one-row expected result only; keep out of git)
  evidence/    (traces, config backups, drafts, PR and tracker drafts; keep out of git)
```

Scratch scripts, run logs and value dumps do not belong in the folder. Put them in a scratch folder outside the repository (for example `/tmp/<ticket>_scratch/`) and keep document values out of every file except the one-row ground-truth file.

## B. case.json (the demo repo's real structure)

These are the keys the demo tool writes. Values are placeholders.

```json
{
  "schema": "ticket-case/v1",
  "ticket": "<TICKET>",
  "project_id": "<project>",
  "jira_project": "<tracker key>",
  "status": "intake",
  "created": "<date>",
  "updated": "<date>",
  "environment": "<dev|uat|prod|unknown>",
  "reference_id": null,
  "component": "<free label, for example the product or document type>",
  "item": "<free label, for example the field or feature affected>",
  "root_cause": "unknown",
  "expected_value_status": "unknown",
  "artifacts": [],
  "prs": [],
  "runs": [],
  "regression_pack": false,
  "dataset_feeding": {"status": "not_candidate"},
  "notes": [],
  "track": "accuracy",
  "decisions": [
    {
      "key": "<decision key>",
      "question": "<what was asked>",
      "choice": "<what was chosen>",
      "decided_by": "<user|default|bu|owner>",
      "date": "<date>"
    }
  ],
  "plan": {
    "variants": "<text>",
    "documents": "<text>",
    "repeats": 1,
    "gates": "<text>",
    "approver": "<name>",
    "approved_by": "<name>",
    "approved_on": "<date>",
    "dataset_version": "<dataset>:<version>"
  },
  "phases": {
    "<step id>": {
      "status": "<pending|done|skipped|n_a>",
      "date": "<date>",
      "reason": "<required for skipped and n_a>",
      "evidence": "<optional>"
    }
  }
}
```

### Extra keys of the production case record

The production tool carries more keys than the demo. At the time of writing they include the following; the demo does not mirror all of them.

```json
{
  "job_uuid": "<job id, local file only>",
  "form": "<form name>",
  "field": "<field name>",
  "config_versions": {"before": null, "after": null},
  "deployments": [],
  "retest": {"status": "not_requested", "notes": null},
  "dataset_feeding": {"status": "not_candidate", "target_version": null, "tuned_on": false},
  "gt_updates": [{"dataset": "<dataset>", "version": "<version>", "change_id": "<id>"}]
}
```

Never put extracted values in the case record: use hashes and references. An artifact entry needs a hash and must not be tracked in git.

### Allowed values

| Key | Allowed values |
|---|---|
| `status` | from `workflow.json`. In the real workflow: `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix` |
| `root_cause` | from `workflow.json`. In the real workflow: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` |
| `track` | from `workflow.json`. In the real workflow: `accuracy`, `contract`, `defect` |
| `expected_value_status` | `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed` (fixed in the tool) |
| `dataset_feeding.status` | `not_candidate`, `candidate`, `added`, `rejected` (fixed in the tool) |
| `decisions[].decided_by` | `user`, `default`, `bu`, `owner` (fixed in the tool) |
| `phases[].status` | `pending`, `done`, `skipped`, `n_a` (fixed in the tool) |
| step ids | the `id` values of the steps in `workflow.json` |

The allowed values for status, root cause and track belong to your team. Change them in `workflow.json`, not in the code.

## C. workflow.json (the file you adapt to your team)

```json
{
  "name": "<name of your workflow>",
  "description": "<what it is for>",
  "statuses": ["intake", "in_progress", "closed"],
  "root_causes": ["unknown", "config", "code", "not_reproducible"],
  "tracks": ["accuracy", "contract", "defect"],
  "jira_status_sequence": ["To Do", "In Progress", "Done"],
  "jira_gates": [
    {"status": "Done", "requires": ["<step id>", "<step id>"]}
  ],
  "rules": {
    "plan_step": "<step id where the plan is written>",
    "approval_step": "<step id where a human approves the plan>",
    "done_requires": {"<step id>": ["<step that must be done first>"]},
    "late_statuses": ["closed"],
    "late_requires_resolved": ["<steps that must not be pending in a late status>"],
    "contract_track": {"track": "contract", "decisions_step": "<step id>"},
    "pr_step": "<step id of the PR draft>",
    "added_later": ["<step ids older cases may lack>"],
    "legacy_step_ids": {"<old id>": "<new id>"}
  },
  "steps": [
    {
      "id": "<short id>",
      "title": "<what must be true when this step is done>",
      "how": "<command or instruction for the person or AI doing it>",
      "needs_approval": false
    }
  ]
}
```

Rules for a valid file: at least one step, unique step ids, every step has `id`, `title`, `how` and a true or false `needs_approval`, and every step id used in `rules` and `jira_gates` must exist. The tool rejects an invalid file with a clear message.

Two ready-made examples ship with the demo repo: `workflows/generic_10_steps.json` (a small start) and `workflow.json` (30 steps in 9 phases, explained in [[Appendix D: Reference Example, the 30-Step Workflow]]).

## D. handoff.md template

```
---
last_reviewed: <date>
owner: <name>
---

# <TICKET> handoff: <component> <item> (<environment> case)

Ticket state lives in case.json next to this file.

## 1. Goal and decisions
- Bug: <one or two sentences, no document values>
- Decisions (who decided): <list>

## 2. Evidence (no document values)
- Original input: <file name>, <size>, sha256 <first 8 characters>
- Reproduction on the deployed system: <result as counts>
- Experiment results: <counts, run references>
- Real job verified: <environment, date>

## 3. Open items
- <what is still unconfirmed or blocked, and what is needed>

## 4. Git
- Service worktree: <path>, branch: <name>, base: <ref and short commit>, pushed: <yes|no>
- Workspace repo: branch <name>, last commit <short>
```

## E. Knowledge note per component (one row per ticket)

| Ticket | Bug faced | What we tried | Gotcha |
|---|---|---|---|
| <TICKET> | <short description> | <levers and results> | <what to remember> |

## F. Plan record (written before any model call)

Command shape (placeholders): `case.py plan <TICKET> --variants "<text>" --documents "<text>" --repeats <n> --gates "<text>" --approver <name> --dataset-version <dataset>:<version>`; after approval `case.py plan <TICKET> --approved-by <name>` and `case.py step <TICKET> p1_approval done`.

```
Plan for <TICKET> (track: <accuracy|contract|defect>)
- Lever order tried so far: <free checks, smoke, ...>
- Variants: baseline = <current behaviour>; candidate = <ONE change>
- Dataset: <dataset>:<version> (pinned; newer frozen version? <none | decision key>)
- Documents run: <n> of <N> with ground truth; ground-truth rows with a target value: <k>
- What this can and cannot prove: <for example "k = 0: only no-regression on blanks">
- BU pack: promoted cases of this form <count>; matrix reruns them automatically (--bu-cases auto)
- Repeats: 1 baseline + 1 candidate first; 3 + 3 only after an audited improvement
- Gates (ten clauses in the agent file, worst baseline run): <list or "as in the agent file">
- Approver: <name>
```

## G. Decision record

Command shape: `case.py decide <TICKET> <key> --question "<text>" --choice "<text>" --decided-by <user|default|bu|owner>`.

```
Decision <key>
- Question: <what was asked>
- Options considered: <A, B, C with one-line consequences>
- Choice: <what was chosen>
- Decided by: <user|default|bu|owner>   (default means: the user was unavailable; list as an open item)
- Consequence for the consumer or BU: <one line>
```

## H. Worktree record (the evidence of step p0_git)

```
Service repo: <service repo name>   main checkout left on: <develop, untouched>
Worktree: <service repo parent>/_worktrees/<ticket-lower>
Branch: fix/<ticket-lower>[-<topic>]   created from <fetched base ref> @ <short commit>
Reused or new: <new | reused existing fix/<ticket>* branch>
Status check: git status --short --branch -> <clean | list of modified tracked files, then ASK>
Workspace repo: <branch main> @ <short commit>, git status --short empty: <yes|no>
Evidence line: "<worktree path> fix/<...> from <base>@<sha>; workspace main@<sha>"
```

If the worktree exists or the branch is checked out elsewhere, another session owns it: stop and ask. Never force, remove or reset it.

## I. Escalation-round log (accuracy track, at most three rounds)

```
Round <1|2|3>   told to the user at the start: <yes>
1. View: control arm n=<>, diagnostic arm n=<> (at least 8 each); failure class <>; control stability <>
   Hypothesis (no document values): <where to look>
2. Adjust: ONE change to the target hint; file <name>; sha256 <first 8 characters>
3. Predict without the diagnostic field, ONE pass: n=<8>, exact <x>/<n>; baseline same session <y>/<n>
   Clearly better? <yes|no>  (no: write the round down and go to the next hint)
4. Audit (only if yes): outputs real, no document-specific wording, conflicts with other sentences <none|list>,
   expected regressions <list>; extra repeats <results>; release documents <n> x <runs>: regressions <list + failure class>
5. Repeat or stop: <next round | negative result and question to the user>
```

Failure classes used in the agent file: whitespace, dropped, substituted, extra, empty.

## J. Hint record (one per candidate hint)

```
Target: <form>.<field>    Hint file: <name>    sha256: <first 8 characters>
Change from the previous hint: <one sentence, general wording>
Same-session baseline: <exact rate>   Candidate: <exact rate>   n per arm: <>
Documents that got worse: <labels and failure class | none>
Verdict: <dropped | audited | accepted by decision <key>>
```

## K. Ground-truth change record

Tool shape (the version tool asks the user before `new`, `add-change`, `apply` and `freeze`): `new --from <frozen> --to <next>`, `add-change --ticket <> --trigger <bu_rule|gt_error|schema_change|policy_change> --decision-key <> --field <> --op <set_if_blank|replace_exact|drop_column|add_column|fill_from_file|replace_from_file|keep_documents> --expect-changed <count> --confirmation-kind <bu|owner_rule|pipeline_probe> --confirmation-ref <> --reason <>`, `apply`, `verify`, `freeze --approved-by <name>`.

```
Change <change_id> in <dataset> <version> (state: <draft|frozen>)
- Ticket (case letter in shared text): <>    Trigger: <>    Decision key: <>
- Field: <>    Operation: <>    Cells changed (counts only): <n>
- Confirmation: <bu | owner_rule | pipeline_probe>   Reference: <where the confirmation is recorded>
- Reason: <one sentence, no values>
- Linked in the case: case.py gt-update <TICKET> --dataset <> --version <> --change-id <>
- Step p6_gt_update evidence: "<dataset> <version> <change_id> <draft|frozen>"
```

A probe confirmation never freezes a version.

## L. PR description (at most 4000 characters, saved in evidence/)

```
## Objective
<one or two sentences>
## Root cause
<bucket and one-line explanation, no values>
## Change
<code | config | both; files by role; what is off by default>
## Related PRs and merge order
<none | list by reference>
## Results
| Arm | Target field | Whole form | HIGH-wrong | p95 latency | Failed |
|---|---|---|---|---|---|
| baseline (worst of n) | <> | <> | <> | <> | <> |
| candidate | <> | <> | <> | <> | <> |
Regressing documents: <labels or none>   BU pack: <no promoted case worse | list>
## Trade-offs
<accepted regressions, each with its decision key>
## Tests
<targeted, full suite counts, linter clean>
## Deployment and rollback
<order: PR merge, config push after the merge; rollback: restore backed-up items or revert and redeploy>
```

## M. Tracker comment skeleton (SIMULATION content)

The agent's headings are fixed; the content below is INVENTED and labelled SIMULATION.

```
## Implementation update
SIMULATION: The fix is developed and verified on DEV. UAT: pending batched deploy.

### Root cause
SIMULATION: the crop band missed the table on one layout variant of FormA, so fieldA was read as empty.

### Fix
SIMULATION: config-only change to the crop band of FormA; no code change.

### Evidence
Local, not production approval. SIMULATION: baseline 1 run, candidate 1 run, fieldA recall 0 of 1 -> 1 of 1; no other document of the set got worse.

### DEV status
SIMULATION: one real job verified on DEV after code and config were live.

### Validation
SIMULATION: ten gate clauses applied against the worst baseline run; all passed on this sample.

### Next steps
SIMULATION: promote to UAT with the next batch, retest in UAT, then notify the PM.

No status transition was made.
```

## N. BU message skeleton (draft only, SIMULATION content)

The agent saves the draft and never sends it. Dates and contacts stay placeholders.

```
Case: <TICKET>
What was fixed: SIMULATION: fieldA on FormA is now returned when the table sits in the lower band.
Document to re-test: <the document BU reported>
Expected result: SIMULATION: fieldA present with the value BU stated.
Environment: <UAT | production>
Deadline: <date placeholder>     Contact: <contact placeholder>
Note: SIMULATION: one unrelated field on another layout is still LOW; it is out of scope of this change.
```

## O. Manager email (six short lines, draft only)

```
1. What was wrong: <one line>
2. What changed: <one line>
3. Numbers: <two numbers> and the regression: <document count or none>
4. Risk: <one line>
5. Decision needed: <one line or none>
6. Dates: <placeholders>
```

## P. Closing comment to the PM (after Dev Done)

```
## Fix delivered
Outcome: <fixed | not reproduced | negative result>   Environments: <DEV, UAT>
What to expect: <one or two lines, no document values>
No status transition was made.
```

---

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
