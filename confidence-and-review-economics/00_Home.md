# Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who tune the extraction and validation pipeline, PMs and BU liaisons, reviewer managers, QA, and the director who owns the review budget
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A document is read twice, and the agreement of the two readings routes each field either straight through (HIGH) or to a person (LOW); so the questions that matter are not "how accurate are we" but "how many values must a person look at, and how many wrong values pass without anyone looking", and both can be measured, priced and changed safely.

## Who this is for

You may recognise these problems:
- Nobody can say in business terms what HIGH and LOW mean, or whether a LOW is an error.
- The LOW rate is high, reviewers are overloaded, and the discussion stops at "the model is not accurate enough".
- A wrong value reached a downstream system and nobody can say how often that happens.
- Two people quote different "confidence" numbers for the same run, because they used different denominators.
- Someone changed the validator, the comparator or a rule, and nobody measured the side effects on other fields.
- A form-wide percentage looked fine while one field was LOW on almost every document.
- You are asked to set a threshold, and you are not sure which numbers come from the repository and which must come from the business.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (6 min), page 4 (6 min), page 5 (6 min), page 9 shortened to the three key commands (2 min), page 10 (3 min). That is 30 minutes. Pages 6, 7 and 8 are the depth: what drives LOW, how to change confidence safely, and the case studies. The extended path adds pages 6 (8 min), 7 (8 min), 8 (10 min) and the rest of page 9 (8 min), about 64 minutes in total, plus the exercise in Appendix F.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | How much review work and how much silent error risk does this create, and what does it cost? | [[5. From Metrics to Review Workload and Risk]] | [[1. Why Confidence Is a Business Question]], [[8. Case Studies: Numbers That Moved]] |
| PM or BU liaison | What does LOW mean for reviewers and for the SLA, and what do I tell the business? | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[4. The Four Outcomes and the Metrics That Describe Them]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | Which levers lower LOW without raising silent errors, and how do I change one safely? | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]], [[Appendix E: Threshold and Gate Rules]] |
| DevOps or QA | How is each number measured, with which denominator, and what do the gates say? | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix D: Metric Dictionary]], [[Appendix C: Command Reference]] |
| Reviewer manager | How big is the queue, which fields fill it, and how do I size the team? | [[5. From Metrics to Review Workload and Risk]] | [[6. What Drives LOW: A Root-Cause Taxonomy]], [[Appendix A: Templates]] |
| New joiner | How is HIGH or LOW actually decided in code? | [[3. How HIGH and LOW Are Decided]] | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]], [[9. Live Demo: The Confidence Economics Demo Repo]] |
| Auditor | What controls exist over wrong values that skip review, and where is the evidence? | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[7. Changing Confidence Safely]], [[Appendix E: Threshold and Gate Rules]], [[Appendix G: Common Mistakes]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Confidence Is a Business Question]] | Two costs instead of one accuracy number; three real examples | 3 min |
| 2 | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | The two-reader design, the four-quadrant picture, the three questions | 4 min |
| 3 | [[3. How HIGH and LOW Are Decided]] | The comparator order, canonical rules, blanks, the second lane, the known gap | 6 min |
| 4 | [[4. The Four Outcomes and the Metrics That Describe Them]] | Formulas, denominators, worked example, denominator traps | 6 min |
| 5 | [[5. From Metrics to Review Workload and Risk]] | Workload and risk formulas, an illustrative model, sensitivity, who decides | 6 min |
| 6 | [[6. What Drives LOW: A Root-Cause Taxonomy]] | Causes of LOW, how to diagnose each, the lever | 8 min |
| 7 | [[7. Changing Confidence Safely]] | One change at a time, staged repeats, gates, validator on-boarding | 10 min |
| 8 | [[8. Case Studies: Numbers That Moved]] | Cases where a number moved, what was really wrong, lessons | 10 min |
| 9 | [[9. Live Demo: The Confidence Economics Demo Repo]] | A runnable synthetic demo of the metrics, the economics and the gates | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules, a spreadsheet model, no tooling needed | 3 min |
| A | [[Appendix A: Templates]] | Review-capacity plan, threshold decision record, change verdict, LOW triage sheet, field card | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real production and demo commands | reference |
| D | [[Appendix D: Metric Dictionary]] | Every confidence, coverage and presence metric with its denominator | reference |
| E | [[Appendix E: Threshold and Gate Rules]] | The gates in the repository and how to decide pass, fail or inconclusive | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Ground rule for this document

This document contains no customer data. Only folder names, script names, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, account IDs, host names, bucket names or secrets when you edit it. Cases are told as letters (Case W and so on) with generic descriptions. Every parameter in the economics model is illustrative unless the page says it comes from the repository; real parameters must come from the business owner.

## Companion presentations

- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains how the numbers on these pages are made trustworthy: frozen ground truth, denominators and the A/B protocol. This document uses its results and does not repeat its metric chapter.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains how a bug report about a LOW or a wrong value moves from ticket to fix, and where the gates in page 7 are applied.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the comparator, the validator configuration, the datasets and the cases live, and who owns them.

This document is about one signal, confidence; those three are the journeys around it.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the formula table in page 4.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about a confidence metric, prefer [[Appendix D: Metric Dictionary]]; for gates and thresholds, [[Appendix E: Threshold and Gate Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `docs/guide/metrics-and-privacy.md` (definitions, denominators, gates), `docs/guide/uat-confidence.md` (UAT confidence workflow), `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` (metric formulas), `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` (experiment-side comparison), and the service comparator `app/pipeline/confidence/comparison.py` in the service repository; if this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, thresholds, cost figures or reviewer times that are not listed in the appendices or in those files: the economics numbers in this document are illustrative, and business thresholds are decisions for the business owner. Never write document values, job IDs or secrets into any page.
