# Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who fix tickets about API output, PMs and BU liaisons who relay the answer, the director who owns the risk of a breaking change, QA and auditors who read what was promised, and new engineers who meet their first "the value is right but BU says it is wrong" ticket
**Length:** 30 minutes (core path) or about 69 minutes (extended path, including the full 20-minute workshop, planned time, ILLUSTRATIVE)

---

## The idea in one sentence

When an extracted value is right but the consumer rejects it, the defect is often the shape (a string where a list is needed, `null` where `[]` is expected), so change the shape at the API boundary behind a per-form switch, record every consumer-facing decision with the name of who made it, and write each message (Jira, PM, BU, manager) with only what the evidence proves.

## Who this is for

You may recognise these problems:
- BU reports a field as wrong, and when you compare it with the document the value is correct; only its type or structure does not fit the consumer.
- A breaking type change reached consumers without a dated notice, or the notice did not say what happens to jobs that were already stored.
- Nobody wrote down who chose `null` or `[]`, so the choice was made silently by whoever coded it.
- A message said "approved" after a local run, or "BU is wrong" after a correct output.
- A fix was claimed, BU repeated the test, and the answer was "still wrong"; the thread turned into blame.
- A rollback note said "remove the key and everything returns to text", and that was only partly true.
- The documentation page for the field names did not change, so consumers learned the new type from the first failing call.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, one exercise from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, with the full workshop on page 9 (answer key in Appendix F) | about 69 minutes (ILLUSTRATIVE planning figure) |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (5 min), page 4 (5 min), page 5 (5 min), page 9 one exercise only (5 min), page 10 (3 min). That is 30 minutes. The extended path adds page 6 (6 min), page 7 (8 min), page 8 (10 min) and the other 15 minutes of the workshop on page 9, which is 39 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director | When is a change to what we return a breaking change, and who accepts it? | [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[6. Decisions to Record and Who Makes Them]], [[8. Case Studies: Contract and Communication Cases]] |
| PM or BU liaison | What do I tell BU, and what must never be in the message? | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix E: Wording and Approval Rules]], [[1. Why Right Values Still Get Rejected]] |
| AI engineer | How do I choose the track and the design with the smallest blast radius? | [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[4. Design Options and Blast Radius]], [[5. Mechanics: How a List Field Reaches the Consumer]], [[Appendix C: Command Reference]] |
| QA or auditor | What evidence backs each sentence in a message? | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix D: Decision Catalogue]], [[Appendix E: Wording and Approval Rules]] |
| SRE or DevOps | What happens to stored jobs and to a rollback? | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[4. Design Options and Blast Radius]], [[Appendix H: Source Map and Where to Look in the Repository]] |
| New engineer | What do I do on my first contract ticket? | [[10. Minimum Version You Can Adopt Tomorrow]] | [[9. Workshop: Paper Exercises]], [[Appendix A: Templates]], [[Appendix G: Common Mistakes]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Right Values Still Get Rejected]] | Five rejection vignettes (type, structure, empty value, separator, scorer) and the three questions behind them | 3 min |
| 2 | [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | The three ideas, a diagram of where each lives, what the approach is not | 4 min |
| 3 | [[3. Accuracy, Contract or Defect: Choosing the Track]] | The triage table, a decision tree, the neighbouring scenarios that look like contract tickets | 5 min |
| 4 | [[4. Design Options and Blast Radius]] | Five design options, a blast-radius table, how to write the options sheet | 5 min |
| 5 | [[5. Mechanics: How a List Field Reaches the Consumer]] | The verified path from config key to `GET /v1/result`, the effect on confidence, stored jobs and rollback, the splitter | 5 min |
| 6 | [[6. Decisions to Record and Who Makes Them]] | The four contract decisions, the expected-value levels, defaults, how a decision is recorded and what the validator checks | 6 min |
| 7 | [[7. The Message Set: Jira, PM, BU, Manager]] | Structure and limits of the four messages, status gates, the field-name page, the consumer notice | 8 min |
| 8 | [[8. Case Studies: Contract and Communication Cases]] | At least eight contract and communication cases and the case index | 10 min |
| 9 | [[9. Workshop: Paper Exercises]] | Six paper exercises with invented data tables | about 20 min, estimate (5 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set that needs no tooling, what this approach is not, when it is overkill | 3 min |
| A | [[Appendix A: Templates]] | Four message templates, decision record, consumer notice, field-doc row, design options sheet | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Verified commands, marked read-only or writing | reference |
| D | [[Appendix D: Decision Catalogue]] | Each decision key with options, default, owner and effect | reference |
| E | [[Appendix E: Wording and Approval Rules]] | Correct and incorrect wording pairs, the ask-before list, status gates | reference |
| F | [[Appendix F: Workshop Exercise Answer Key]] | Answers to the six exercises | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Source Map and Where to Look in the Repository]] | Where each fact lives in the repository | reference |

## Three kinds of statement

This document separates three kinds of statement.
- **Repository rule**: written in a shared-rules file, an agent file, a template, a script or the service code, and checkable there. Pages name the file or the script.
- **Series guidance**: our advice in this series. It is labelled "guidance" or "series analysis". The decision tree, the blast-radius table and the safer defaults are guidance.
- **Workshop choice**: invented data for the paper exercises. It is labelled SIMULATION. No sample message in this document is a real message.

## Honest limits, up front

- The shaping mechanism described here fits one kind of change: a field that the pipeline keeps as text and that the API returns as a list. Other contract changes (a new field, a rename) need other code.
- The decision validator only refuses an empty decision list on the contract track. It does not check that the four named decisions exist. The discipline is manual.
- The tool that compares a baseline and a candidate is tied to one form's folder and one default field. Its list check splits on line breaks only, while the service splits on more separators.
- The shape marker is stored with each job, so removing the config key reverts new jobs only.
- There is no automatic consumer notice in the repository. A breaking change is announced by a person.
- No page measures how many consumers a type change breaks. This series gives no such number.

## Ground rule for this document

This document contains no customer data and no real message text. Only folder names, script names, field-name patterns, counts and synthetic values appear. Do not add document values, ticket or job identifiers, comment or page identifiers, pull request numbers, commit hashes, account identifiers, host names, URLs, profile names, person names or secrets when you edit it. Cases are told as letters (Case F and so on) with generic descriptions. Every sample message is invented and marked SIMULATION. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository. Counts that change with time are marked "at the time of writing".

## Companion presentations

- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket workflow, the phases and the Jira statuses that page 7 relies on.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains the checklist, the decision record and the hooks that make the decisions on page 6 auditable.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the deploy order that decides what you may tell BU about an environment.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" explains the stored-original rule and the parity proof used in the "still wrong" protocol.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains why the confidence step compares text, which is the reason for the design on pages 4 and 5.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains expected-value ownership and the gates referred to on page 6.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the wording pairs in [[Appendix E: Wording and Approval Rules]]. If you are about to answer BU, read page 7 and fill in the Jira comment template in [[Appendix A: Templates]]. If you teach this, run page 9 with the answer key hidden.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. For commands, prefer [[Appendix C: Command Reference]]; for decisions, [[Appendix D: Decision Catalogue]]; for wording and approvals, [[Appendix E: Wording and Approval Rules]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `.github/copilot-instructions.md` (shared rules), `.github/agents/bu-bugfix.agent.md` (the workflow), `ocr_eval_projects/scripts/bugfix/case.py` with `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (decisions and checklist), the scenario and evidence templates under the project's `cases/_templates` folder, and, in the service repository, `app/pipeline/response_shape.py`, `app/pipeline/executor.py`, `app/pipeline/context.py` and `app/routers/ocr.py`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, options, thresholds, status names or step names. Never write a document value, a real message, an identifier of a ticket, job, comment or page, or a secret into any page.
