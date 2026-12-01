# Series Index: Twelve Packages on Running a Traceable OCR Delivery Practice

This page indexes the whole series. Every package has the same shape: a Home page, ten numbered pages, appendices A to H, a runnable demo (or paper workshop) and a core path of 30 minutes. Everything the demos show is SIMULATION: synthetic and invented.

## Ground rule

- No customer data and no document values, in any page, demo or note.
- No ticket ids. Cases are told by letter (see `_series_kit/case_registry.md`).
- Every demo value is labelled SIMULATION. Numbers from real work are rounded and marked as from one case.
- Run `check_package.py` before a package is built into Notion (see "How to build").

## The twelve packages, in presentation order

| # | Package folder | Home title | Idea in one sentence | Audience | Kind | Core time | Key pages |
|---|---|---|---|---|---|---|---|
| 1 | `repo-architecture-artifact-management` | Repository Architecture and Artifact Management: One Owner, One Home, One Checker | Every artifact has one owner, one home and one checker, so nothing is lost or duplicated. | AI engineers in the workspace, the director, anyone who audits a file | Demo | 30 min | 2, 3, 5, 9, 10 |
| 2 | `bu-bugfix-jira-workflow` | BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs | One ticket, one folder, evidence first, so a fix can be traced and a repeat bug stopped. | AI engineers, managers, PMs and BU liaisons, QA, auditors | Demo | 30 min | 2, 3, 4, 6, 9, 10 |
| 3 | `ocr-eval-trust-framework` | Trustworthy Evaluation: Ground Truth Governance and A/B Gates | A number needs an identity: ledger, pin and gate decide whether it can be trusted. | AI engineers, data scientists, QA, auditors, PMs, the director | Demo | 30 min | 2, 4, 5, 6, 8, 9 |
| 4 | `extraction-pipeline-patterns` | Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First | Pull the cheapest lever first and measure every document. | AI engineers, PMs, QA, reviewer managers | Demo | 30 min | 2, 3, 4 to 6, 7, 9 |
| 5 | `confidence-and-review-economics` | Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk | Confidence is a routing signal, not a guarantee; it sets review workload. | AI engineers, PMs, reviewer managers, QA, the director | Demo | 30 min | 2, 3, 4, 5, 9 |
| 6 | `config-release-governance` | Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises | Every change has a source, a gate and a way back. | AI engineers, DevOps, PMs, QA, auditors, the director | Demo | 30 min | 2, 3, 4, 5, 6, 9 |
| 7 | `observability-incident-triage` | Observability and Incident Triage: From a Job ID to a Root Cause in Minutes | Evidence before theory: one job id leads to a track and a root-cause bucket. | AI engineers, SRE and DevOps, PMs, QA, auditors | Demo | 30 min | 2, 3, 4, 5, 9 |
| 8 | `model-cost-latency-playbook` | Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing | A model is a role-fit decision measured on four axes. | AI engineers, PMs, the director, QA, SRE | Demo | 30 min | 2, 3, 5, 7, 9 |
| 9 | `form-country-onboarding` | Form and Country Onboarding: From First Document to a Frozen Baseline | Ground truth first, then schema, then levers. | AI engineers, tech leads, PMs, QA, the director | Workshop | 30 min (about 70 extended) | 2, 3, 4, 6, 9 |
| 10 | `contract-change-stakeholder-comms` | Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message | Shape at the boundary, record the decision, say only what is proven. | AI engineers, PMs, BU liaisons, QA, auditors, the director | Workshop | 30 min (about 69 extended) | 2, 3, 4, 5, 7, 9 |
| 11 | `ai-agent-harness-governance` | AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit | Instructions alone do not bind an agent; layered controls do. | AI engineers who tune agents, managers, security reviewers, auditors | Demo | 30 min | 2, 3, 4, 5, 9 |
| 12 | `field-notes-lessons-anthology` | Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice | A lesson is a control you can adopt; the series distilled by role. | Everyone who attends the series | Workshop | 30 min (about 74 extended) | 2, 3 to 7 by role, 8, 9 |

## Which package answers which pain

| Pain | Package | Start at |
|---|---|---|
| We cannot trace what was fixed or why | `bu-bugfix-jira-workflow` | 2, 3 |
| Bugs come back after they were closed | `bu-bugfix-jira-workflow` | 6 |
| The BU blames us (or we blame the BU) | `bu-bugfix-jira-workflow`, `observability-incident-triage` | BU 6; OB 4 |
| We do not trust the numbers | `ocr-eval-trust-framework` | 1, 2, 5 |
| Too many LOW fields, review load is unclear | `confidence-and-review-economics` | 4, 5, 6 |
| The repository is confusing | `repo-architecture-artifact-management` | 1, 3, 4 |
| Config and release surprises | `config-release-governance` | 1, 5, 6 |
| Triage is slow | `observability-incident-triage` | 3, 4 |
| Which model should we use, and what does it cost | `model-cost-latency-playbook` | 2, 5, 6 |
| Onboarding a new form or country | `form-country-onboarding` | 3, 4, 6 |
| Contract changes and what to tell stakeholders | `contract-change-stakeholder-comms` | 2, 4, 7 |
| Controlling an AI coding agent | `ai-agent-harness-governance` | 2, 3, 4 |

## Suggested six-session plan

| Session | Theme | Packages |
|---|---|---|
| 1 | Orientation and workflow | 1 repository architecture, 2 BU bugfix |
| 2 | Evidence and numbers | 3 evaluation trust, 7 observability |
| 3 | Pipeline and review load | 4 extraction patterns, 5 confidence and review |
| 4 | Change and release | 6 config and release, 8 model, cost and latency |
| 5 | Growth and communication | 9 form and country onboarding, 10 contract changes |
| 6 | Control and wrap-up | 11 agent harness, 12 field notes anthology |

Each package takes its 30-minute core path; the three workshop packages (9, 10, 12) can use the extended path when the group wants hands-on time.

## How to build a package into Notion

- Each package folder has `PROMPT_build_notion_pages.md`, generated by `build_prompt.py` in the same folder (`python3 -B build_prompt.py`). Paste the prompt into the Notion builder; rebuild it after every page edit.
- `_series_kit/` is the shared kit:
  - `STYLE_GUIDE`: wording, page shape and label rules.
  - `PIPELINE`: the steps from facts to a built package.
  - `LESSONS`: what went wrong in earlier packages, so it is not repeated.
  - `case_registry.md`: the lettered cases and which pages use them.
  - `check_package.py`: the checks (`python3 -B _series_kit/check_package.py <package>`); expect 0 FAIL and 0 WARN.
- The user-level agent "Notion Package Builder" (`~/Library/Application Support/Code/User/prompts/notion-package-builder.agent.md`) drives the pipeline end to end for a new package.

## Open decisions

1. Real service folder names are kept in the pages. Decide whether to keep them or replace them with neutral names before the series is shared outside the team.
2. The validator per form is unclear in the documentation. Confirm it with the owners and record it.
3. A repo memory note contains an exposed credential. It should be removed (and the credential rotated).
