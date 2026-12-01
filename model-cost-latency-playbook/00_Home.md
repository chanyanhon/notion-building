# Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who choose or change models, product managers and BU liaisons who ask what a change costs the consumer, the director who owns the budget and the risk, QA and auditors who read the evidence of a change, SRE or DevOps who watch latency and rollbacks, and new engineers who touch a model setting for the first time
**Length:** 30 minutes (core path) or about 63 minutes of talking plus the Appendix F exercise (planned at about 60 minutes, ILLUSTRATIVE)

---

## The idea in one sentence

A model is a role-fit decision, not a leaderboard entry: choose and change it per role (reader, second reader, box drawer, classifier), measure it on four axes (accuracy, stability, latency, cost) against a baseline that was also measured, prove which model actually ran, write the gates and the rollback before the run, and say plainly which axes the repository does not measure.

## Who this is for

You may recognise these problems:
- A model was picked because of a headline score, then turned out slow, unstable or full of retries on our forms.
- Someone wrote "effort low" in a config and the model ran at its default depth, because its name did not match the routing rule.
- A candidate model "never ran": the deployed configuration was read once per warm container, so the experiment arm served the old model.
- A run showed no errors, yet one lane had silently covered for a failed primary call.
- Two latency numbers were compared that came from different concurrency, timeouts or proxy load.
- Nobody can say what a document costs, because no cost per document is recorded anywhere.
- A model change was proposed with no rollback written down.
- A note in the repository names the "current" model and is two role swaps old.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 5, a short 7, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | about 63 minutes of talking plus the Appendix F exercise (planned about 60 minutes, ILLUSTRATIVE) |

Core path timing: page 1 (3 min), page 2 (5 min), page 3 (5 min), page 5 (7 min), page 7 shortened to the latency stages and the verdict words (4 min), page 9 shortened to the scenario walk-through (3 min), page 10 (3 min). That is 30 minutes. The extended path adds page 4 (6 min), page 6 (6 min), the rest of page 7 (4 min), page 8 (10 min) and the rest of page 9 (7 min), which is 33 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | What can a model change do to quality, speed and spend, and what is our evidence? | [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[1. Why Model Choice Becomes Guesswork]], [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] |
| PM or BU liaison | Will a model change alter what the consumer sees, and who decides? | [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]], [[10. Minimum Version You Can Adopt Tomorrow]] |
| AI engineer | How do I change a model without guessing, and how do I know it ran? | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[5. Evaluating a Model Change]], [[Appendix A: Templates]], [[Appendix D: Model Role and Setting Catalogue]] |
| QA or auditor | What evidence does a model change leave, and which claims are not measured? | [[5. Evaluating a Model Change]] | [[Appendix E: Model Decision and Gate Rules]], [[7. Latency, Concurrency and the Execution Contract]] |
| SRE or DevOps | What drives latency and retries, and how do we roll a model back? | [[7. Latency, Concurrency and the Execution Contract]] | [[6. Cost and Call Counts]], [[Appendix C: Command Reference]] |
| New engineer | Where is each model set, and what do I check before I touch it? | [[3. The Model Roles in the Pipeline]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]], [[9. Live Demo: The Model Selection Demo Repo]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Model Choice Becomes Guesswork]] | Five vignettes of silent failure and what the repository does not record | 3 min |
| 2 | [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | Role-fit, the four axes, a decision picture, an ILLUSTRATIVE scorecard, one recorded pass | 5 min |
| 3 | [[3. The Model Roles in the Pipeline]] | The six roles, where each model is set, the state at the time of writing, code versus config | 5 min |
| 4 | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | Family routing by name, effort and budgets, retries, limiter, timeouts, silent-failure classes | 6 min |
| 5 | [[5. Evaluating a Model Change]] | The evaluation ladder, staged repeats, gates, proving the served model, noise, committed tools versus scratch | 7 min |
| 6 | [[6. Cost and Call Counts]] | The call-count formula, an ILLUSTRATIVE cost example, what is and is not recorded | 6 min |
| 7 | [[7. Latency, Concurrency and the Execution Contract]] | Latency stages, overlap, p95, concurrency, the execution contract and its verdict words | 8 min (4 min on the core path) |
| 8 | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | Model-change stories told by letter, each with the control it produced, and the case index | 10 min |
| 9 | [[9. Live Demo: The Model Selection Demo Repo]] | A runnable simulator on invented models M1 to M6: screening, pairing, gates, noise, contract, failures | 10 min (3 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set that needs no tooling, what this approach is not, when it is overkill | 3 min |
| A | [[Appendix A: Templates]] | Model change plan, screening record, four-axis scorecard, decision record, rollback note | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real commands, marked read-only or writing, and the demo commands | reference |
| D | [[Appendix D: Model Role and Setting Catalogue]] | Roles by config key, current model class and effort; the only place with real model names | reference |
| E | [[Appendix E: Model Decision and Gate Rules]] | Repository gates, series guidance and demo choices kept apart | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how each part maps to the real service and harness | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how a habit turns into a "rule" nobody can find.
- **Repository rule**: written in code, a config file, a script, an agent file or a document of the workspace, and checkable there. Pages name the file or the script.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Demo choice**: a decision made only for the demo. It is labelled "SIMULATION". The demo calls no model; its models M1 to M6 are invented.

## Honest limits, up front

- No cost per document, per form or per month is recorded in the repository. Prices per million tokens exist for ten candidates in one knowledge file. Any cost figure in this series is ILLUSTRATIVE and built from call counts.
- No production latency percentiles are recorded. Latency numbers come from a local harness over a shared proxy ("harness only").
- Findings are "on these forms, this data, at that time". Frozen sets are small (a handful to a few dozen documents per form), so a gap of a point or two is inside the noise unless repeated. No page ranks models.
- The validator-only screening scripts and the LOW/HIGH simulation of the validator study were scratch files outside the repository. The method is described; it is not reproducible from committed code.
- Model labels are classes (Model class A, B, D, J). Real names appear only in Appendix D, "at the time of writing"; re-read the config before you quote it.
- The approach is a measurement discipline. It is not a performance guarantee and not a production approval.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, event names, rule classes, counts and synthetic values appear. Do not add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, host names, URLs, profile names or secrets when you edit it. Cases are told as letters (Case AY and so on) with generic descriptions. Counts that change with time are marked "at the time of writing" or rounded. Every number in a worked example is ILLUSTRATIVE unless the page says it is recorded; demo values are SIMULATION.

## Companion presentations

- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the push order, the backup and the rollback that a model change must follow; this series says what to measure before that procedure starts.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains what HIGH and LOW cost the reviewer; this series explains how a model change moves them.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the lever order; the model is one of the later levers there.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains the frozen datasets, the pins and the gates that this series applies to models.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" explains how to read the call events that prove which model ran.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket workflow in which a model change is one possible fix.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains how an agent is kept to the staged-repeat and gate rules.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the silent-failure table in page 4. If you are about to change a model, read page 3 (where it is set), page 4 (what the service sends) and fill in Appendix A, section "Model change plan". If you audit a change, read page 5, "Prove the model that ran".

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about where a model is set, prefer [[Appendix D: Model Role and Setting Catalogue]]; for gates and decisions, [[Appendix E: Model Decision and Gate Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `app/pipeline/llm_service.py`, `app/pipeline/features/extraction.py`, `app/pipeline/features/confidence.py`, `app/pipeline/confidence/bbox_detection.py`, `app/pipeline/classification/service.py` and `app/core/config.py` in the service repository, the bundled profiles and feature configs under `app/pipeline/resources/`, `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py` and `ekyc_matrix.py`, `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` and `catalog/comparability.py`, `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`, `docs/guide/metrics-and-privacy.md`, `docs/guide/experiments.md` and `.github/agents/bu-bugfix.agent.md`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent model rankings, prices, costs, thresholds, commands or option names. Never write a real model name outside Appendix D, and never write a secret, a document value, an identifier of a ticket or job, or a URL into any page.
