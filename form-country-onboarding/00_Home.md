# Form and Country Onboarding: From First Document to a Frozen Baseline

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers and tech leads who add a document form or a country, PMs and BU liaisons who plan the effort, QA and auditors who check the baseline, and the director who decides when a form is ready
**Length:** 30 minutes (core path) or about 70 minutes (extended path, including the workshop)

---

## The idea in one sentence

Onboarding a new form or country goes faster and breaks less when you read the ground truth first, derive the schema from it, audit the defaults the tools carry from the first project, pull one lever at a time with a journal, and stop by a written rule that the code already computes.

## Who this is for

You may recognise these problems:
- The schema was written from a field list, and the ground truth turned out to have different columns.
- A prompt instruction changed nothing, and nobody noticed for three iterations.
- A profile change showed 0.0 points and was read as "converged", but the parameter was never used.
- A run on a new country silently read the first country's configuration.
- A check printed PASS for a project it was never written to cover.
- The form worked locally and failed on the first real job, because the service has a second store.
- Tuning went on for weeks because nobody had written down when to stop.
- The second country started from a blank page, and nobody knew what was shared and what differed.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 6, one exercise from 9, and 10 | about 30 minutes (estimate) |
| Extended path | All numbered pages, with the full workshop on page 9 and Appendix F as the answer key | about 70 minutes |

Core path timing: page 1 (3 min), page 2 (3 min), page 3 (5 min), page 4 (4 min), page 6 (7 min), page 9 shortened to one exercise (5 min), page 10 (3 min). That is 30 minutes. Pages 5, 7 and 8 are the depth: the hardcoding audit, a second country and classification, and the cases. The extended path adds page 5 (6 min), page 7 (7 min), page 8 (10 min) and the rest of page 9 (15 min), 68 minutes in total.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | How many steps are there, who owns them, and when is a form "done"? | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[6. Iteration, Journals and the Stop Rule]], [[10. Minimum Version You Can Adopt Tomorrow]] |
| PM or BU liaison | What do you need from us, and why does it take this long? | [[1. Why Onboarding Takes Longer Than Expected]] | [[4. Ground Truth and Schema Derivation]], [[Appendix D: Onboarding Checklist]] |
| AI engineer | In which order do I work, and what do I check before I tune? | [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[5. Auditing for Hardcodings]], [[6. Iteration, Journals and the Stop Rule]] |
| QA or auditor | Which evidence says a baseline is frozen and the stop was justified? | [[6. Iteration, Journals and the Stop Rule]] | [[Appendix A: Templates]], [[Appendix E: Ownership and File Map]] |
| SRE or DevOps | Which parts live in the service repository and move only by pull request? | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[7. A Second Country and Classification: What Changes]], [[Appendix E: Ownership and File Map]] |
| New engineer | What do I run, in which order, and what does each script not do? | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix C: Command Reference]], [[9. Workshop: Paper Exercises]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Onboarding Takes Longer Than Expected]] | Why the plan is short and the work is long; five surprises | 3 min |
| 2 | [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | The order of work, the cheapest-lever-first table, the loop diagram | 3 min |
| 3 | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | Thirteen steps, three owners, tool gaps | 5 min |
| 4 | [[4. Ground Truth and Schema Derivation]] | The two-row convention, the loader contract, scope, policy, converters, a worked example | 4 min |
| 5 | [[5. Auditing for Hardcodings]] | Classes of hardcoding, the current defaults, how to audit a new form or country | 6 min |
| 6 | [[6. Iteration, Journals and the Stop Rule]] | The journal, the approach categories, the stop rule as the code computes it | 7 min |
| 7 | [[7. A Second Country and Classification: What Changes]] | What a second country shares and what differs; classification onboarding | 7 min |
| 8 | [[8. Case Studies: Onboarding Surprises]] | Cases, the cause and the rule | 10 min |
| 9 | [[9. Workshop: Paper Exercises]] | Six paper exercises with invented data; core path uses one | about 20 min (estimate) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set and a checklist that needs no tooling | 3 min |
| A | [[Appendix A: Templates]] | Onboarding plan, ground-truth intake record, schema derivation sheet, hardcoding audit sheet, journal entry, stop-rule decision record, new-country skeleton | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Verified commands, marked read-only or writing | reference |
| D | [[Appendix D: Onboarding Checklist]] | Every step with the evidence that closes it | reference |
| E | [[Appendix E: Ownership and File Map]] | Which file lives where, who owns it, tracked or local | reference |
| F | [[Appendix F: Workshop Exercise Answer Key]] | Answers to the workshop with the reasoning | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Source Map and Where to Look in the Repository]] | Where each claim comes from in the repository | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how teams end up believing a habit is a rule.
- **Repository rule**: written in a script, a test or a document of the workspace, and checkable there. Pages name the file.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Workshop choice**: a decision made only for the paper exercises. It is labelled "SIMULATION".

Known tool gaps (for example, no tool creates the root version of a new dataset) are stated as gaps, not as rules.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, counts and invented values appear. Do not add document values, job IDs, ticket IDs, pull request numbers, commit hashes, account IDs, table names, bucket names, host names or secrets when you edit it. Cases are told as letters (Case DA and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE or SIMULATION unless the page says it comes from the repository.

## Companion presentations

- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains which folder owns which file; page 3 and Appendix E use that map.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains frozen datasets, pins and the gates behind the numbers used here.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers you pull after the baseline.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the service-side push and release that step 11 of the lifecycle hands over to.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains the confidence routing that a new form also needs.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket-level path once a form is live.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the table of tool gaps in page 3. If you are about to start a form today, read page 4 first and open the ground-truth file before you open anything else.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering about the stop rule, prefer page 6 and the code in `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` with its tests; for the ground-truth contract, page 4 and `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`; for the scaffold, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/scaffold.py`; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The shared documents are `docs/guide/forms-datasets.md`, `docs/guide/experiments.md`, `docs/guide/metrics-and-privacy.md` and `docs/guide/ekyc-ph.md`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Known disagreements at the time of writing: the PH guide words its plateau rule differently from the code (page 6), and the sources disagree on how many PH categories there are (page 7). Do not invent commands, thresholds or counts; the state of the repository changes daily. Never write document values, job IDs, account IDs or secrets into any page.
