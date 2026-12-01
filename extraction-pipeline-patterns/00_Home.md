# Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who build and tune LLM-based document extraction, PMs and BU liaisons, QA, reviewer managers, and the director who owns the tuning budget
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A field that is read wrongly can be fixed at six levels (a hint, a deterministic rule, a crop or resolution change, a second reading lane, a different model, or code), each level costs more and touches more fields than the one before, so you pull the cheapest lever first, measure every document after every change, and stop by a rule instead of by fatigue.

## Who this is for

You may recognise these problems:
- You tune a field by rewording the prompt, the reported document gets fixed, and three other documents quietly get worse.
- The same lever is tried five times with slightly different wording, and nobody wrote down what was already tried.
- A bug is "fixed in config" but the behaviour lives in code, or the other way round, and the timeline estimate was wrong.
- Each form is tuned in isolation, so the same mistake (a crop calibrated on one layout) appears again on the next form.
- One run looked like a win, the next run did not, and nobody knew how large the normal run-to-run noise was.
- There is no rule for when to stop: a handwriting limit of the model gets another week of hints.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, one of 4, 5 or 6 (your choice), 7 in short form, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (3 min), page 2 (5 min), page 3 (6 min), one of pages 4, 5 or 6 in short form (5 min), page 7 in short form (3 min), page 9 shortened to three demo commands (5 min), page 10 (3 min). That is 30 minutes. Choose page 4 for a talk to engineers who own crops, page 5 for prompt owners, page 6 for people who maintain rules. The extended path adds the full versions: page 4 (8 min), page 5 (8 min), page 6 (8 min), page 7 (8 min), page 8 (10 min) and the rest of page 9 (10 min in full), about 69 minutes in total for all ten pages, plus the exercise in Appendix F.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | Why does tuning have a method and a stop rule, and what does a stop cost or save? | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[1. Why Tuning an Extractor Goes Wrong]], [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] |
| PM or BU liaison | What does "config only" versus "code" mean for the timeline and for the next deployment? | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | Which lever do I pull first, and how do I know it worked? | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]], [[7. The Escalation Loop: Seeing What the Model Sees]], [[Appendix E: Lever Decision Rules]] |
| QA | How do I see a per-document regression that the average hides? | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix A: Templates]], [[Appendix G: Common Mistakes]] |
| Reviewer manager | Which levers reduce LOW, and which can quietly raise it? | [[6. Post-Processing Rules: The Deterministic Lever]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]], [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] |
| New engineer | Where does each lever live in the repository? | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[4. Regions, Crops and Resolution]], [[Appendix H: Demo Repo Location and Mapping to Production]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Tuning an Extractor Goes Wrong]] | The five classic failures, each with a short anonymised story | 3 min |
| 2 | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | The lever ladder, the stop rule, a symptom-to-lever table | 5 min |
| 3 | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | Lanes, bundled profiles, feature configs, merge semantics, config versus code | 6 min |
| 4 | [[4. Regions, Crops and Resolution]] | Segmentation modes, band edges, layout variants, the empty-versus-wrong signature | 8 min |
| 5 | [[5. Prompts and Hints: What Works and What Does Not]] | Hint structure, general wording, contagion, A/A control, hint drift | 8 min |
| 6 | [[6. Post-Processing Rules: The Deterministic Lever]] | Rule families, per-lane placement, traps, rule versus hint | 8 min |
| 7 | [[7. The Escalation Loop: Seeing What the Model Sees]] | The diagnostic probe loop, rounds, observer effect, stop and ask rules | 8 min |
| 8 | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | Eight or more cases and a case index | 10 min |
| 9 | [[9. Live Demo: The Lever Simulator Demo Repo]] | A runnable synthetic simulator of the levers and their side effects | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules and a one-page lever checklist, no tooling needed | 3 min |
| A | [[Appendix A: Templates]] | Lever plan, hint record, probe round log, regression table, verdict | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions | reference |
| C | [[Appendix C: Command Reference]] | Real production commands and demo commands | reference |
| D | [[Appendix D: Post-Processing Rule Catalogue]] | Every rule type with parameters, an invented example and its trap | reference |
| E | [[Appendix E: Lever Decision Rules]] | Entry and exit conditions per lever, stop and ask list | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the simulator | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Simulator layout and how it maps to the real code | reference |

## Ground rule for this document

This document contains no customer data. Only folder names, script names, field descriptions, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, account IDs, host names, bucket names or secrets when you edit it. Cases are told as letters (Case G and so on) with generic descriptions. Hint wording shown here is invented: real hint text names real document content and must not be copied into this document. Every effect size produced by the demo is a SIMULATION with invented parameters. Counts from real runs are labelled as one case and are never a promise for the next case.

## Companion presentations

- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains how a result becomes trustworthy: frozen ground truth, denominators, staged repeats and gates. This document uses those gates and does not repeat them.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains how a bug report becomes a traced, planned and reviewed fix. The lever order in page 2 is Phase 1 of that workflow.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains what HIGH and LOW mean and what a lever does to the review queue. Page 6 and page 8 touch it; it owns the metrics.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the service code, the profiles, the mirrors and the cases live, and who may change them.

This document is about one question: which lever, in which order, with which evidence.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the symptom table in it, then the stop rule.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about a rule type, prefer [[Appendix D: Post-Processing Rule Catalogue]]; for lever order and stop rules, [[Appendix E: Lever Decision Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are the service code under `OCR_AWS/vision-document-ocr-service/app/pipeline/` (`service.py` for lane and merge logic, `features/extraction.py` for the dual-lane run, `postprocess_engine.py` for the rules, `pdf_segmenter.py` for crops, `resources/bundled_profiles/` and `resources/feature_configs/` for configuration), `ocr_eval_mlflow/docs/field-diagnostic-probe.md` and `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` for the probe, and `.github/agents/bu-bugfix.agent.md` for the lever order and stop rules. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, thresholds, rule types or effect sizes that are not in those files. Field counts, crop counts and rule counts change with every ticket: re-count them in the current profiles before quoting them. Never write document values, job IDs or secrets into any page.
