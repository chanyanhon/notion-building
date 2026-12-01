# 2. Core Idea: One Ticket, One Folder

Navigation: Previous: [[1. The Pain Points]] | [[Home]] | Next: [[3. The Ticket Lifecycle]]

---

**Time:** 5 minutes.
**Say this:** "The core idea is small. A ticket gets one folder. In that folder a record holds a checklist, and a command tells you the next mandatory step. Every step ends as done, skipped or not applicable, and skipped or not applicable needs a reason. A second file, the handoff, lets someone else, or a new AI session, continue without reading the chat. That is all. Everything else in this series hangs on those two files."

## The folder layout

Everything about a ticket lives under one project folder. The generic name is on the left; our exact name is in the second column.

```
projects/<project>/
  bugfix_profile.json     project settings: accounts, log groups, config tables, PR target, gates
  knowledge/              project.md and forms/<form>.md: lessons per form
  cases/<TICKET>/
    case.json             state and phase checklist (the machine-readable source of truth)
    handoff.md            the human story for the next session
    data/                 the S3 original (with its extension) and ground_truth_partial.csv ONLY
    evidence/             traces, config backups, PR and Jira drafts, experiment summaries
  releases/  deployments/ release records and deploy records (other workflows)
```

The whole `cases/` tree is git-ignored; only the guide and the templates (`cases/_templates/`) are tracked. Two projects use the same layout: `vision_document_ocr` (the default) and `ekyc_id_card_ph`, each with its own Jira project key.

## What each part is for

| Part | Purpose | In git? |
|---|---|---|
| `case.json` | The plan and the state: status, root cause, track, decisions, plan, phases, runs | No (local only) |
| `handoff.md` | Lets anyone continue without chat history; front matter with `last_reviewed` and `owner`; no customer values | No |
| `data/` | Only the original document and a one-row ground truth. Never notes, scripts or logs | No |
| `evidence/` | Proof: traces, config backups, drafts, probe rounds, experiment summaries | No |
| `knowledge/forms/<form>.md` | One file per form: bug faced, what was tried, the gotcha; written after every ticket | No (local only) |
| `bugfix_profile.json` | Accounts, log groups, tables, gates; read at the start of every ticket | No (only an example file is tracked) |

Scratch scripts, run logs and value dumps do not belong in the case: they go to a temporary folder named after the ticket (`/tmp/<ticket>_scratch/`). This rule exists because of Case BL.

## What the case record holds

The record is created by `case.py new`. These are the fields of the default record (checked in `cases.py`).

| Group | Fields |
|---|---|
| Identity | `ticket`, `project_id`, `jira_project`, `created`, `updated` |
| Where | `environment`, `job_uuid`, `form`, `field` |
| Diagnosis | `root_cause`, `track`, `expected_value_status` |
| Plan and decisions | `plan` (variants, documents, repeats, gates, approver, approved_by, dataset_version), `decisions` |
| Evidence pointers | `artifacts` (each with a SHA-256), `runs`, `prs`, `deployments`, `config_versions`, `notes` |
| Dataset | `regression_pack`, `dataset_feeding`, `gt_updates` |
| Progress | `status`, `retest`, `phases` (the checklist) |

Allowed values (all from `cases.py` and `case_workflow.py`):

| Field | Values |
|---|---|
| `status` | intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix |
| `root_cause` | unknown, config, prompt, postprocess, crop_region, model, code, data_gt, infra, not_reproducible |
| `track` | accuracy, contract, defect |
| `expected_value_status` | unknown, pending_bu, bu_confirmed, owner_confirmed |
| step status | pending, done, skipped, n_a |
| decision `decided_by` | user, default, bu, owner |

The record never holds extracted values. It holds hashes, ids, counts and references.

## The checklist is the plan

At the time of writing the checklist has nine phases and thirty steps (Appendix D lists them). `case.py next <TICKET>` prints the checklist and the first step that is still pending. Steps that need a human yes are marked `[approval]`, and the agent stops there.

```
case.py next <TICKET>                  # checklist, Jira status gate, NEXT step
case.py step <TICKET> p0_trace done --evidence "<what proves it>"
case.py step <TICKET> p0_trace skipped --reason "<why>"
case.py decide <TICKET> <key> --question ... --choice ... --decided-by user
```

Consumer-facing choices (an empty value as `null` or `[]`, a type change, what happens to stored jobs) are asked and recorded with `decide`. If the user is not available the safer default is taken, recorded with `--decided-by default` and listed as an open item.

## The status moves with the work

```mermaid
flowchart LR
  I[intake] --> T[triaged]
  T --> E[experimenting]
  E --> P[pr_open]
  P --> D[deployed_dev]
  D --> U[deployed_uat]
  U --> W[waiting_bu_retest]
  W --> C[closed]
  I -.-> X[wont_fix]
  E -.-> X
```

The diagram shows the usual order. The code validates that `status` is one of the nine values; it does not enforce the order. It does enforce some consistency (next section).

## What `validate` refuses

`case.py validate` checks every case. At class level it refuses:

| Class | Example of what is refused |
|---|---|
| Missing or wrong fields | Unknown value in an enumeration; the ticket does not start with the Jira project key |
| Missing reasons | A step marked skipped or n_a without a reason |
| Out-of-order work | MLflow runs recorded but no plan; plan approved but no `approved_by`; a PR recorded while the draft step is pending |
| Out-of-order deploys | DEV test done without DEV deploy; UAT test done without UAT deploy; Dev Done before the UAT test |
| Unsafe closure | A closed case with pending steps; a late status while early intake or plan steps are pending |
| Data rules | A dataset candidate or regression case without confirmed ground truth; an artifact without SHA-256 or tracked in git; an unresolved newer frozen dataset version |

What it cannot check: that a step was really done, that evidence text is true, or that a person really approved. Those stay with the reviewer. The agent hooks run `validate` when a session ends and block once if it fails.

## Three rules that make it work

1. **The checklist is the plan.** Nothing is skipped silently.
2. **The handoff makes it resumable.** `handoff.md` records the goal, design, evidence, the fix branch name and head, and open items.
3. **No customer data in git, Jira or chat.** Only counts, hashes, field names and case ids.

## Key takeaways

1. One ticket, one folder; the record in it is the plan and the memory.
2. `case.py next` prints the next mandatory step; every step ends as done, skipped or n_a, with a reason when it is not done.
3. Consumer-facing choices are asked and recorded, never guessed; a default is labelled as a default.
4. `validate` checks consistency, not truth; evidence is still text a person has to read.
5. `data/` holds the original and one ground-truth row only; scratch goes to a temporary folder (Case BL).

---

Related: [[Appendix A: Templates]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]]

Navigation: Previous: [[1. The Pain Points]] | [[Home]] | Next: [[3. The Ticket Lifecycle]]
