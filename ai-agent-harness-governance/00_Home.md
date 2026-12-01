# AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who write or tune coding agents, engineering managers who roll them out, the director who owns the risk, QA and auditors who read what an agent leaves behind, security reviewers who ask "what is enforced", and new engineers who start a session with an agent
**Length:** 30 minutes (core path) or about 61 minutes of talking plus the Appendix F exercise (planned at about 60 minutes, ILLUSTRATIVE)

---

## The idea in one sentence

An instruction file does not make an AI agent follow a workflow, so put each rule at the cheapest layer that can actually enforce it (a read-only tool list, a checklist the agent cannot silently skip, a hook that asks or denies, a commit-time check, a human approval), test that harness with cold-start replays, and say plainly which rules are still only advice.

## Who this is for

You may recognise these problems:
- Two agents were given the same written workflow and both skipped the steps that were boring: the trace, the plan, the lint run, the dry run.
- An agent committed on the shared branch, or ran a command that needed a human first, because the rule was a sentence and the sentence was not in its head at that moment.
- A choice that belongs to the consumer of the API (an empty value, a type change) was made silently by the agent.
- After a session nobody can say what the agent did, which steps it skipped and why, or who approved what.
- The instruction file grew to tens of kilobytes, and parts of it are now wrong, but nothing tells you which parts.
- A hook was added to stop a risky command, and nobody knows what the hook cannot see.
- A model upgrade or a different effort setting changed behaviour, and no test noticed.
- Someone wrote "approved" in a record because a step was done, not because a person approved it.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | about 61 minutes of talking plus the Appendix F exercise (planned about 60 minutes, ILLUSTRATIVE) |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (5 min), page 4 (6 min), page 5 (6 min), page 9 shortened to the layer-by-layer replay table (3 min), page 10 (3 min). That is 30 minutes. The extended path adds page 6 (6 min), page 7 (8 min), page 8 (10 min) and the rest of page 9 (7 min), which is 31 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director | What can go wrong when an agent works in our repository, and who is accountable? | [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]], [[8. Case Studies: When the Agent Took a Shortcut]] |
| Engineering manager | How do we roll this out without building a platform first? | [[10. Minimum Version You Can Adopt Tomorrow]] | [[3. The Agent Design: One Agent per Audited Workflow]], [[7. Lessons from Running Agents on Real Tickets]] |
| AI engineer | How do I write an agent that follows a workflow, and how do I know it does? | [[3. The Agent Design: One Agent per Audited Workflow]] | [[4. The Checklist as a State Machine]], [[6. Testing the Harness Itself]], [[Appendix A: Templates]] |
| QA or auditor | What evidence does an agent leave, and how far can I trust it? | [[4. The Checklist as a State Machine]] | [[Appendix D: Control Catalogue]], [[Appendix E: Approval and Privacy Rules]] |
| Security | What is enforced, what is advisory, and what can a hook not see? | [[5. Hooks, Approvals and Privacy Rules]] | [[Appendix D: Control Catalogue]], [[Appendix G: Common Mistakes]] |
| New engineer | How do I start a session, and what must I never skip at the end? | [[3. The Agent Design: One Agent per Audited Workflow]] | [[4. The Checklist as a State Machine]], [[Appendix C: Command Reference]], [[9. Live Demo: The Mini Harness Demo Repo]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]] | The replay finding and five failure modes (skip, shortcut, over-eager action, silent assumption, stale instruction) with vignettes | 3 min |
| 2 | [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | Nine control layers with what each can and cannot enforce, the cheapest-layer principle, a diagram | 4 min |
| 3 | [[3. The Agent Design: One Agent per Audited Workflow]] | Three agents, pinned models, tool lists, the reviewer handoff, file size and structure, shared versus agent-specific rules | 5 min |
| 4 | [[4. The Checklist as a State Machine]] | The case record, phases and steps, statuses, decisions, the plan, `next`, what `validate` refuses and what it cannot check | 6 min |
| 5 | [[5. Hooks, Approvals and Privacy Rules]] | The three hook events, deny and ask classes, the Stop hook, the pre-commit hook, the ask-before list, fail-open behaviour, enforced versus procedural | 6 min |
| 6 | [[6. Testing the Harness Itself]] | Cold-start replays, the regression tests of the scripts, what is not tested, a replay protocol you can run | 6 min |
| 7 | [[7. Lessons from Running Agents on Real Tickets]] | More than twenty lessons grouped by instructions, tools, models, terminal, memory, handoff and drift | 8 min |
| 8 | [[8. Case Studies: When the Agent Took a Shortcut]] | Agent-behaviour incidents told by letter, each with the control it produced, and the case index | 10 min |
| 9 | [[9. Live Demo: The Mini Harness Demo Repo]] | A runnable toy harness: scripted agents against stacked control layers | 10 min (3 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set and a checklist that needs no tooling, what this approach is not, when it is overkill | 3 min |
| A | [[Appendix A: Templates]] | Agent file skeleton, checklist JSON skeleton, hook rule table, replay protocol sheet, session start and end checklist, approval record, decision record | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real commands, marked read-only or writing, and the demo commands | reference |
| D | [[Appendix D: Control Catalogue]] | Each control with its layer, location, what it enforces, its bypass class and how to verify it | reference |
| E | [[Appendix E: Approval and Privacy Rules]] | The ask-before list, never-publish rules, the single exception, and an enforcement matrix | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how each part maps to the real harness | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how a habit turns into a "rule" nobody can find.
- **Repository rule**: written in a shared-rules file, an agent file, a script or a document of the workspace, and checkable there. Pages name the file or the script.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Demo choice**: a decision made only for the toy demo. It is labelled "SIMULATION". The demo calls no model; its scripted agents are fixed lists of actions, not a claim about how any real model behaves.

## Honest limits, up front

- The hooks are guard rails, not a security boundary. They read command text. They fail open on an internal error.
- The checklist proves that a record is consistent, not that a step was done or that a person approved. The approval flag is advisory; the evidence field is optional; the label of who decided is self-declared.
- Which model works best rests on two replays of one ticket. This series does not rank models.
- At the time of writing there is no continuous-integration job for the harness, and no recorded live run of the agent hooks inside the editor was found: the scripts are tested, the editor wiring is a manual check.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, event names, rule classes, counts and synthetic values appear. Do not add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, host names, URLs, profile names or secrets when you edit it. No page describes a working way around the hooks. Cases are told as letters (Case BD and so on) with generic descriptions. Counts that change with time are marked "at the time of writing" or rounded. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository.

## Companion presentations

- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket workflow whose checklist this series dissects. This series explains why that workflow needed a machine-checked state; that one explains what each phase does.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the release workflow that the second workflow agent follows, and why production writes stay with a human.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains the single-owner rule, the workspace map and the doc linter that this series treats as a control layer.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" explains the trace step that agents were found skipping.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains the dataset pin and the staged repeats that the checklist refers to.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" and "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explain the domain content of the tickets the agents work on; this series does not repeat it.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the enforcement table in page 5. If you are about to write an agent, read page 3 and fill in Appendix A, section "Agent file skeleton". If you audit an agent's record, read page 4, "What it cannot check".

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about a control, prefer [[Appendix D: Control Catalogue]]; for approvals and privacy, [[Appendix E: Approval and Privacy Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `.github/copilot-instructions.md` (shared rules), `.github/agents/*.agent.md` (the three agents), `ocr_eval_projects/scripts/hooks/agent_hooks.py` and `ocr_eval_projects/scripts/hooks/pre-commit` (hooks), `ocr_eval_projects/scripts/bugfix/case.py` with `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` and `cases.py` (the checklist), `ocr_eval_projects/scripts/check_docs.py` with `ocr_eval_projects/src/ocr_eval_projects/doc_lint.py` (the linter), `docs/maintenance.md` and `docs/lessons.md`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent hook patterns, thresholds, step names, commands or model rankings. Never write a secret, a document value, an identifier of a ticket or job, or a way to evade a hook into any page.
