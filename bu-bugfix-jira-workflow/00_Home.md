# BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who fix production bugs reported by a business unit (BU), managers and the director who need to know what "fixed" means, PMs and BU liaisons who talk to the reporter, QA and auditors who read what a ticket leaves behind, SRE and DevOps who deploy the result, and new engineers who pick up a ticket
**Length:** 30 minutes (core path) or about 62 minutes of talking plus the Appendix F exercise (planned at about 45 minutes, ILLUSTRATIVE)

---

## The idea in one sentence

One ticket gets one folder, and a machine-checked checklist inside that folder drives the work from the first trace to the last Jira comment, so that every fix is traceable, is tested on the original document and on frozen data, and becomes a permanent regression case that stops the same bug from coming back.

## Who this is for

You may recognise these problems:
- You cannot say what was done for a ticket three weeks ago: the state lives in chat, memory and scattered files.
- BU says "still wrong" after you said "fixed", because you tested an image they had cropped, or the wrong environment, or never reproduced the bug at all.
- A fix helped the reported document and made other documents worse, and the aggregate number hid it.
- A bug you fixed comes back, or a new fix breaks an old ticket.
- A job record or a log expired before anyone looked at it.
- Everyone works a different way, and an AI assistant skips the steps that look routine.
- A real customer value ended up in a comment, a note or a commit.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4 shortened to the evidence rules, 6, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | about 62 minutes of talking plus the Appendix F exercise (planned about 45 minutes, ILLUSTRATIVE) |

Core path timing: page 1 (3 min), page 2 (5 min), page 3 (6 min), page 4 shortened to intake, original and parity (4 min), page 6 (6 min), page 9 shortened to the first scripted tour (3 min), page 10 (3 min). That is 30 minutes. The extended path adds the rest of page 4 (3 min), page 5 (7 min), page 7 (5 min), page 8 (10 min) and the rest of page 9 (7 min), which is 32 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | What does "fixed" mean here, and what proof do I get? | [[6. Stopping Repeat Bugs and BU Blame]] | [[1. The Pain Points]], [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] |
| PM or BU liaison | What do I tell BU, and when is it safe to say "fixed"? | [[3. The Ticket Lifecycle]] | [[4. Evidence First: Intake, Trace, Original and Parity]], [[Appendix E: Decision and Approval Rules]] |
| AI engineer | How do I work a ticket so that every step is checkable? | [[2. Core Idea: One Ticket, One Folder]] | [[4. Evidence First: Intake, Trace, Original and Parity]], [[5. Planning and Experiments: Levers, Gates and Staged Repeats]], [[Appendix D: Reference Example, the 30-Step Workflow]] |
| QA or auditor | What does a ticket leave behind, and how far can I trust it? | [[2. Core Idea: One Ticket, One Folder]] | [[6. Stopping Repeat Bugs and BU Blame]], [[Appendix E: Decision and Approval Rules]] |
| SRE or DevOps | In what order do code, config and environments move? | [[3. The Ticket Lifecycle]] | [[7. Architecture in Four Boxes]], [[Appendix C: Command Reference]] |
| New engineer | Where do I start, and what must I never skip? | [[10. Minimum Version You Can Adopt Tomorrow]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]], [[Appendix F: Demo Repo Exercise]], [[Appendix G: Common Mistakes]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. The Pain Points]] | Five recurring pains with short vignettes and the root cause of each | 3 min |
| 2 | [[2. Core Idea: One Ticket, One Folder]] | The case folder, the fields of the case record, the checklist, the three rules, a state diagram | 5 min |
| 3 | [[3. The Ticket Lifecycle]] | Nine phases, the Jira status sequence, the worktree rule, the three tracks, the approval gates, a flow diagram | 6 min |
| 4 | [[4. Evidence First: Intake, Trace, Original and Parity]] | Trace, stored result, the original document, the BU copy, parity, root-cause buckets, tracks and negative results | 7 min (4 min on the core path) |
| 5 | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | Decisions, the plan, lever order, the escalation loop, dataset identity, staged repeats, the ten gates, a flow diagram | 7 min |
| 6 | [[6. Stopping Repeat Bugs and BU Blame]] | Dataset promotion, the BU pack, owner-confirmed ground truth, ground-truth versions, honest status in Jira | 6 min |
| 7 | [[7. Architecture in Four Boxes]] | Who owns what, artifact rules, git and worktrees, with pointers to the architecture series | 5 min |
| 8 | [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] | Cases told by letter, scenarios S01 to S25, and the case index | 10 min |
| 9 | [[9. Live Demo: The Bugfix Workflow Demo Repo]] | A runnable mini case workflow with real pasted output | 10 min (3 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Six steps that need no tooling, what this approach is not, when it is overkill | 3 min |
| A1 | [[Appendix A: Templates]] | Case record, handoff, plan, decision, PR description, Jira comment, BU message and manager email templates | reference |
| A2 | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| A3 | [[Appendix C: Command Reference]] | Real and demo commands, options, outputs and exit codes, marked read-only or writing | reference |
| A4 | [[Appendix D: Reference Example, the 30-Step Workflow]] | Our detailed example: the nine phases and thirty steps | reference |
| A5 | [[Appendix E: Decision and Approval Rules]] | The ask-before list, hook classes, decisions, Jira gates, the Phase 9 exception, the privacy rule | reference |
| A6 | [[Appendix F: Demo Repo Exercise]] | Hands-on trial, including changing the workflow | reference |
| A7 | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| A8 | [[Appendix H: Demo Repo Location and Mapping to Production]] | Where the demo repo lives, module map, what it mirrors and what it does not | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how a habit turns into a "rule" nobody can find.
- **Repository rule**: written in the agent file `.github/agents/bu-bugfix.agent.md`, a script, or a workspace document, and checkable there. Pages name the file or the script.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Demo choice**: a decision made only for the toy demo. It is labelled "SIMULATION". The demo is a mini re-implementation of the case workflow; its tickets are synthetic.

## Honest limits, up front

- The checklist proves that a record is consistent, not that a step was really done. Evidence is optional text; the approval flag is advisory; "decided by" is self-declared.
- Some text inside the checklist code is older than the agent file. At the time of writing, the baseline and candidate step titles still say "3 repeats" while the agent file says to run 1 and 1 first, and several "how" hints point to a file that no longer exists. The agent file wins. Page 5 and Appendix D say which.
- A fix is judged on frozen data and a handful of documents. That is evidence, not production approval.
- The workflow was built for two projects of one team. Treat the numbers and gate values as that team's choices (the agent file), not as universal thresholds.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, step ids, counts, hashes, field names and synthetic values appear. Do not add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, bucket or table names, host names, URLs, profile names or secrets when you edit it. Cases are told as letters (Case AW and so on) with generic descriptions. Counts that change with time are marked "at the time of writing" or rounded. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository; demo values are SIMULATION.

## Companion presentations

- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains the single-owner rule, the workspace map, git-ignored data and the worktree layout that page 7 only summarises.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" goes deep on the trace, the stored result and the root-cause buckets that page 4 introduces.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the config push order and the promotion that pages 3 and 5 only name.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains why the checklist, hooks and commit-time check exist; this series explains what each phase does.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" and "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explain the levers and the confidence terms used on page 5.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains frozen data, pins and gates in depth; page 5 and page 6 use them.
- "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message" explains the contract track and the message to the consumer.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and page 4. If you are about to work a ticket, read page 4, then page 5, and keep Appendix D open.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about steps, prefer [[Appendix D: Reference Example, the 30-Step Workflow]]; for commands, [[Appendix C: Command Reference]]; for approvals and privacy, [[Appendix E: Decision and Approval Rules]]; for warnings, [[Appendix G: Common Mistakes]]; for the demo, [[Appendix F: Demo Repo Exercise]] and [[Appendix H: Demo Repo Location and Mapping to Production]]. The authoritative sources in the repository are `.github/agents/bu-bugfix.agent.md` (the procedure), `ocr_eval_projects/scripts/bugfix/case.py` with `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` and `cases.py` (the checklist and the record), `ocr_eval_projects/scripts/hooks/agent_hooks.py` (the hooks), `docs/guide/tickets-and-cases.md` and `ocr_eval_projects/projects/vision_document_ocr/cases/README.md` (scenarios S01 to S25). If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, options, step ids, statuses or gate values. Never write a customer value, a ticket or job identifier, or a secret into any page.
