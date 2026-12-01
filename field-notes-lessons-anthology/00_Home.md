# Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the other packages of this series on this date; the repository wins if they disagree)
**Audience:** a director or manager, product managers and BU liaisons, AI engineers, QA and evaluators, SRE or DevOps, auditors and security reviewers, and new engineers; anyone who attends the series and wants the distilled lessons without reading eleven packages
**Length:** 30 minutes (core path) or about 74 minutes of talking plus the Appendix F exercises (extended path)

---

## The idea in one sentence

A lesson is only worth keeping if it turns into a control you can adopt (a habit, a template, a script, a hook or a review), so this anthology gives forty short lessons, each with its why, its control, its evidence in the series and the people it is for, plus seven decision checklists for the moments that hurt most.

## Who this is for

You may recognise these problems:
- You have read, or been told about, a long series of packages and cannot say which five things to start with tomorrow.
- A lesson was learned once, written in a note, and learned again a month later.
- You are a manager, PM or auditor and want the rules that protect you, not the scripts behind them.
- You are an engineer and want the shortest route from "a symptom" to "the cheapest control that stops it".
- You need a checklist before you change a prompt, push config, change a model, tell BU a fix is done, add an agent step, change ground truth, or start a triage.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, one lessons chapter for your perspective (3, 4, 5, 6 or 7), 8 shortened, 9 shortened (estimates), and 10 | 30 minutes |
| Extended path | All numbered pages, with the full workshop on page 9, plus Appendix F as a hands-on follow-up | about 74 minutes of talking plus Appendix F |

Core path timing: page 1 (4 min), page 2 (5 min), one lessons chapter (8 min), page 8 shortened to the themes table and the case index headings (5 min), page 9 shortened to Exercise 1 (5 min), page 10 (3 min). That is 30 minutes. The extended path adds the other four lessons chapters, the rest of page 8 (3 min) and the rest of page 9 (15 min).

## Perspective table

Read the lessons chapter for your perspective first. The last column is a ten-minute reading path in the source packages (plain text names: this package does not link to other packages, because links resolve only inside a package).

| You are | Your main question | Start here | Ten-minute reading path in the source packages |
|---|---|---|---|
| Director or manager | What do we risk, and which controls protect us? | [[3. Lessons for Directors, Managers and Auditors]] | Package "Confidence and Review Economics", page "1. Why Confidence Is a Business Question" (3 min); package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back" (4 min); package "Model, Cost and Latency Playbook", page "10. Minimum Version You Can Adopt Tomorrow" (3 min) |
| PM or BU liaison | What do I say, and what must I never say? | [[4. Lessons for PMs and BU Liaisons]] | Package "Contract Changes and Stakeholder Communication", page "1. Why Right Values Still Get Rejected" (3 min) and page "7. The Message Set: Jira, PM, BU, Manager" (8 min); about 11 minutes |
| AI engineer | Which lever, in which layer, and how do I prove it? | [[5. Lessons for AI Engineers]] | Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document" (5 min); package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory" (4 min); about 9 minutes |
| QA or evaluator | Can I trust this number? | [[6. Lessons for QA and Evaluation]] | Package "Trustworthy Evaluation", page "1. Why Our Numbers Cannot Be Trusted" (about 3 min, estimate) and page "9. Minimum Version You Can Adopt Tomorrow" (about 3 min, estimate); package "Extraction Pipeline Patterns", page "10. Minimum Version You Can Adopt Tomorrow" (3 min); about 9 minutes |
| SRE, DevOps or security | What is deployed, how do I get back, and what leaks? | [[7. Lessons for SRE, DevOps and Security]] | Package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back" (4 min); package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory" (4 min); package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow" (3 min); about 11 minutes |
| Auditor | What is enforced, and what is only advice? | [[3. Lessons for Directors, Managers and Auditors]] | Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker" (5 min); package "AI Agent Harness Governance", page "2. Core Idea: Layers of Control and What Each One Can Enforce" (4 min); about 9 minutes |
| New engineer | Where do things live, and what do I check first? | [[3. Lessons for Directors, Managers and Auditors]] (lessons L01 and L02), then [[5. Lessons for AI Engineers]] | Package "Repository Architecture and Artifact Management", page "1. Why a Multi-Component Repo Feels Overwhelming" (3 min) and page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker" (5 min); package "Observability and Incident Triage", page "10. Minimum Version You Can Adopt Tomorrow" (3 min); about 11 minutes |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. How to Use This Anthology]] | Anatomy of a lesson card, perspective codes, how to adopt a lesson, the map of the series | 4 min |
| 2 | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | Lesson to control, the five layers, the cheapest layer that can enforce it, a diagram | 5 min |
| 3 | [[3. Lessons for Directors, Managers and Auditors]] | Nine lessons L01 to L09 on ownership, privacy, routing, rollback, enforcement and model choice | 8 min |
| 4 | [[4. Lessons for PMs and BU Liaisons]] | Nine lessons L10 to L18 on contract versus accuracy, decisions, wording, stored jobs and stopping | 8 min |
| 5 | [[5. Lessons for AI Engineers]] | Nine lessons L19 to L27 on levers, layers, checklists, regressions, noise and silent failures | 8 min |
| 6 | [[6. Lessons for QA and Evaluation]] | Lessons on the identity of a number, ground truth, denominators, regression tests and dataset pins (L28 and upward) | 5 min |
| 7 | [[7. Lessons for SRE, DevOps and Security]] | Lessons on both config stores, clean pushes, served models, triage artifacts, latency and secrets (up to L40) | 5 min |
| 8 | [[8. Cross-Package Themes, Tensions and Case Index]] | Themes across packages, tensions between packages and how we resolve them, what is not yet covered, the case index | 8 min (5 min on the core path) |
| 9 | [[9. Workshop: Decision Checklists in Practice]] | Five paper exercises on invented scenarios: pick controls, run a checklist, spot the violated lesson, plan adoption, resolve a tension | 20 min (5 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Five habits to start with, what this approach is not, when it is overkill | 3 min |
| A | [[Appendix A: Templates]] | Lesson record, adoption plan, retro or incident review, control register | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions | reference |
| C | [[Appendix C: Tool and Command Index]] | Where each package's main tools and commands are described (pointers only) | reference |
| D | [[Appendix D: Lesson Catalogue]] | All lessons L01 to L60 with perspective, control layer, evidence and case letter | reference |
| E | [[Appendix E: Decision Checklists]] | Seven checklists of 8 to 10 checks, each with a pointer | reference |
| F | [[Appendix F: Workshop Exercise Answer Key]] | Answers and discussion for the page 9 exercises | reference |
| G | [[Appendix G: Common Mistakes]] | Mistakes consolidated across packages, by category | reference |
| H | [[Appendix H: Package Index and Reading Paths]] | Every package in one table and seven ten-minute reading paths | reference |

## Honest limits, up front

- This anthology selects and reorders; it adds no new evidence. Every lesson points to a page in another package, and the other package wins if they disagree.
- The packages disagree in a few places (the stop rule wording, crop advice, a few counts). Page 8 lists them and says which reading this anthology uses.
- Lessons are "what we found on these forms, in this repository, at that time". They are not universal laws.
- Counts that change with time are marked "at the time of writing" or left out. Numbers on a lesson card appear only if the cited page states them.
- Some lessons rest on written notes rather than on code or tests. The cards say so where it matters.
- It is a map to controls, not a replacement for the source packages and not an approval of any change.

## Ground rule for this document

This document contains no customer data. Only package names, page titles, case letters, folder and tool names, counts and synthetic values appear. Do not add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, host names, URLs, profile names, secrets or person names when you edit it. Cases are told as letters (Case AK and so on) with generic descriptions; the letters are the same in every package. Cross-package references are plain text of the form: Package "<Home title before the colon>", page "<page title>". Workshop data on page 9 is SIMULATION; any time or effort estimate is ILLUSTRATIVE.

## Companion presentations

This anthology draws on eleven other packages, named here by their Home title:
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker"
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk"
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First"
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises"
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes"
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit"
- "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing"
- "Form and Country Onboarding: From First Document to a Frozen Baseline"
- "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message"
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs"
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates"

## Suggested reading order

Read pages 1 and 2, then the lessons chapter for your perspective, then page 8 and page 10. Page 9 is a workshop for a group; read Appendix E before you run it. If you have ten minutes, read page 2 and the lesson cards of your perspective; each card is 6 to 10 lines. If you are about to make a risky change, go straight to [[Appendix E: Decision Checklists]] and pick the checklist for your moment.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering "which control stops this problem", prefer [[Appendix D: Lesson Catalogue]]; for a checklist before a specific action, [[Appendix E: Decision Checklists]]; for where a tool or command is described, [[Appendix C: Tool and Command Index]]; for warnings, [[Appendix G: Common Mistakes]]. This package has no authority of its own: the authoritative sources are the pages it cites in the other packages and, behind them, the repository files those pages name. If this package and a cited page disagree, the cited page wins and the disagreement is a documentation bug to report. Do not invent lessons, numbers, thresholds, commands or option names, do not copy ticket identifiers from older pages, and never write a secret, a document value, an identifier of a ticket or job, or a URL into any page.
