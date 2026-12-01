# Trustworthy Evaluation: Ground Truth Governance and A/B Gates

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers and data scientists who build, evaluate and ship LLM-based extraction pipelines, QA and auditors who judge the evidence, PMs and BU liaisons who report numbers, and the director who decides on them
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A metric is only evidence if you can say what data, which ground-truth version, which comparator, which configuration and how many repeats produced it, so we give every number an identity, we govern ground truth like code, and we gate every change against measured noise.

## Who this is for

You may recognise these problems:
- A change "improved" the target document, but nobody checked the other documents.
- The same configuration gives different numbers on different days, and nobody knows how big the normal spread is.
- Accuracy moved, and nobody can say whether the model, the data or the ground truth changed.
- A wrong ground-truth value was copied into a configuration rule and then produced the very error it was meant to measure.
- A regression test passed because the policy had switched off the very fields it was meant to protect.
- Two reports use the word "correct" and mean different match rules.
- A fix is merged and the same document breaks again a month later.
- Someone compared two runs scored on different versions of the ground truth.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 6 (short), 7 (short), one case from 8, 9 (three commands), 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (4 min), page 2 (5 min), page 6 shortened to the staged-repeats rule and the gate table (5 min), page 7 shortened to the scorer split and the A/A control (4 min), one case from page 8 (6 min), page 9 shortened to the three key commands (3 min), page 10 (3 min). That is 30 minutes.

The extended path adds the depth pages 3 (8 min), 4 (10 min) and 5 (8 min): data layers, ground-truth governance and metric definitions. With the full versions of pages 6 to 9 the numbered pages take about 74 minutes, and Appendix F adds a hands-on exercise.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | Can I believe this number, and what would make me stop believing it? | [[1. Why Our Numbers Cannot Be Trusted]] | [[8. Case Studies: Numbers That Lied]], [[10. Minimum Version You Can Adopt Tomorrow]] |
| PM or BU liaison | What does "the case passes" or "accuracy is X" really cover, and what do I tell BU? | [[3. The Data Layers]] | [[5. Metrics and Denominators]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | Which data and gate must I use before I claim an improvement? | [[6. The Experiment Protocol]] | [[4. Ground Truth Governance]], [[Appendix C: Command Reference]] |
| QA or auditor | Which identity, which comparator and which gate stand behind a figure? | [[2. Core Idea: A Number Needs an Identity]] | [[Appendix E: Gate and Decision Rules]], [[Appendix D: Metric Dictionary]] |
| SRE or DevOps | Which load and which execution contract make latency comparable? | [[7. Comparators, Scorers and the Noise Rules]] | [[5. Metrics and Denominators]], [[Appendix E: Gate and Decision Rules]] |
| New engineer | What are the pieces and in which order do I use them? | [[3. The Data Layers]] | [[9. Live Demo: The Eval Trust Demo Repo]], [[Appendix F: Demo Repo Exercise]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Our Numbers Cannot Be Trusted]] | Eight ways an evaluation number misleads, each met in our own work | 4 min |
| 2 | [[2. Core Idea: A Number Needs an Identity]] | The identity of a number, four questions it must answer, the identity line | 5 min |
| 3 | [[3. The Data Layers]] | Frozen versions, BU cases, snapshots, scope, the policy skip list, the newest-frozen pin | 8 min |
| 4 | [[4. Ground Truth Governance]] | Lineage ledger, states, the seven change operations, confirmation levels, enforced rules, a real chain | 10 min |
| 5 | [[5. Metrics and Denominators]] | What counts as correct, presence, HIGH and LOW with a worked example, denominators, sample size | 8 min |
| 6 | [[6. The Experiment Protocol]] | Staged A/B, repeats, gates against the worst baseline, when to stop | 8 min |
| 7 | [[7. Comparators, Scorers and the Noise Rules]] | Comparator tiers, the service versus experiment scorer, A/A noise, execution contract, concurrency, reuse before rerun | 8 min |
| 8 | [[8. Case Studies: Numbers That Lied]] | Eight or more cases where a number misled us, with the cause and the rule | 10 min |
| 9 | [[9. Live Demo: The Eval Trust Demo Repo]] | A runnable synthetic demo of the ledger, the pin and the gate | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules, no tooling needed, honest limits | 3 min |
| A | [[Appendix A: Templates]] | Plan, verdict, ground-truth change and identity templates | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and statistical questions | reference |
| C | [[Appendix C: Command Reference]] | Production and demo commands, options and exit codes | reference |
| D | [[Appendix D: Metric Dictionary]] | Every metric: definition, denominator, use | reference |
| E | [[Appendix E: Gate and Decision Rules]] | Gates, thresholds, what to do on fail or inconclusive | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on trial with the demo repo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how a habit gets mistaken for a rule.
- **Repository rule**: written in a script, a model or a guide of the workspace and checkable there (for example "a frozen version is never edited"). Pages name the script or the guide.
- **Series guidance**: our advice in this series (for example "log the identity line next to every number"). It is labelled "guidance".
- **Demo choice**: a decision made only for the synthetic demo. It is labelled "SIMULATION".

## Ground rule for this document

This document contains no customer data. Only counts, hashes, field names, script names and synthetic values appear. Do not add document values, screenshots of real documents, job IDs, ticket IDs in any form, pull request numbers, commit hashes, account IDs, table or bucket names, host names, login profile names or secrets when you edit it. Cases are told as letters (Case A and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository, and demo values are SIMULATION.

## Companion presentations

This presentation covers the evaluation layer: the data and the numbers that every other workflow relies on. The other presentations in the series:
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" covers the per-ticket workflow that uses the data layers and gates described here.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" owns the HIGH and LOW definitions, the comparator tiers and the review economics. Page 5 summarises them and points there.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers whose effect these gates measure.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" uses the regression gate before a release.
- "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing" applies the repeats and gates to model changes.
- "Form and Country Onboarding: From First Document to a Frozen Baseline" starts a new form's ground truth and baseline.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains which artifacts are tracked and which stay local.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains how the pin and plan checks are machine-enforced.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" and "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message" use these numbers when they investigate and when they tell a consumer.
- "Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice" collects short lessons, several of them about evaluation.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the identity line in it, then the gate table in page 6. If you are about to freeze or pin a dataset today, read pages 3 and 4 first.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question, prefer the appendices: [[Appendix C: Command Reference]] for commands, [[Appendix D: Metric Dictionary]] for metric definitions, [[Appendix E: Gate and Decision Rules]] for thresholds and decisions, [[Appendix F: Demo Repo Exercise]] for guiding a hands-on trial, and [[Appendix G: Common Mistakes]] for warnings. The authoritative sources in the repository are `docs/guide/metrics-and-privacy.md` (definitions, denominators, gates), `docs/guide/forms-datasets.md` (datasets, ground-truth versions, BU cases), the lineage model `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py` with the script `dataset_version.py`, `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py` and the evaluation code in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/`; if this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, options, metric names or thresholds that are not listed in the appendices or the sources. Never write document values, job IDs, ticket IDs or secrets into any page.
