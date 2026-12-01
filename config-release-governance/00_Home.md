# Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who change pipeline configuration, DevOps who push it, PMs and BU liaisons who ask "is it deployed", QA who guard the regression gate, auditors, and the director who approves a production release
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A pipeline change that lives in a database is only as safe as the path that puts it there, so every change needs a named source in git, a gate it passes before each environment, and a recorded way back, and nobody should push to a shared environment without answering three questions: which commit is this, what is there now, and how do I return to it.

## Who this is for

You may recognise these problems:
- A config change was merged, but nobody can say whether it is live in DEV, UAT or production.
- The config is live but the code that reads it is not (or the other way round).
- DEV and UAT behave differently and nobody knows which copy of the config is right.
- A push from a feature branch overwrote another ticket's profile.
- There was no backup before the push, or no read-back after it, so "it worked" is an opinion.
- Someone wrote "approved" after one smoke test on one document.
- A change passed UAT and still surprised production.
- Nobody can say how long a rollback takes, or whether a restore removes what a push created.
- Several merged changes waited for a production push window and the team lost track of which ones.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (6 min), page 4 (6 min), page 5 (6 min), page 9 shortened to the three key commands (2 min), page 10 (3 min). That is 30 minutes. Pages 6, 7 and 8 are the depth: safe push mechanics, rollback and its limits, and the case studies. The extended path adds pages 6 (8 min), 7 (8 min), 8 (10 min) and the rest of page 9 (8 min), about 64 minutes in total, plus the exercise in Appendix F.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | What is the risk of a release, who approves it, and what evidence do I get? | [[5. The Release Workflow: Gates from Scope to Close]] | [[1. Why Config Changes Hurt More Than Code Changes]], [[7. Rollback and Its Honest Limits]] |
| PM or BU liaison | What does "deployed" mean in DEV, UAT and production, and what is waiting? | [[4. The Three Environments and the Promotion Path]] | [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | How does my merged change reach users, and what must I deploy besides the code? | [[3. The Config Layers and What Each One Needs]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]], [[Appendix C: Command Reference]] |
| DevOps | Which script writes where, what does it not check, and how do I go back? | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]], [[Appendix E: Environment and Approval Rules]] |
| QA | Which regression gate decides, with which threshold, and which evidence counts? | [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix D: Release Gate Catalogue]], [[Appendix A: Templates]] |
| Auditor | Which backups, approvals and read-back proofs exist for a release? | [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[Appendix E: Environment and Approval Rules]], [[Appendix G: Common Mistakes]] |
| New joiner | What are the pieces and in which order do I touch them? | [[3. The Config Layers and What Each One Needs]] | [[4. The Three Environments and the Promotion Path]], [[9. Live Demo: The Release Gate Demo Repo]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Config Changes Hurt More Than Code Changes]] | Why shared mutable config is riskier than code; five real vignettes | 3 min |
| 2 | [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | The three parts, the three questions before any push, who may act | 4 min |
| 3 | [[3. The Config Layers and What Each One Needs]] | Every config layer, what the running service reads, what to deploy for which change | 6 min |
| 4 | [[4. The Three Environments and the Promotion Path]] | DEV, UAT, PROD, access, parity checks, the promotion verdicts SAFE, REVIEW, BLOCKED, NOTHING | 6 min |
| 5 | [[5. The Release Workflow: Gates from Scope to Close]] | The release agent's gates G0 to G7, the regression threshold, approvals | 6 min |
| 6 | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | What the push scripts do and do not do, and the procedure that compensates | 8 min |
| 7 | [[7. Rollback and Its Honest Limits]] | What exists, what was planned and not built, what is unknown | 8 min |
| 8 | [[8. Case Studies: Surprises We Met on the Way to Production]] | Cases where a change surprised us, the cause and the rule | 10 min |
| 9 | [[9. Live Demo: The Release Gate Demo Repo]] | A runnable synthetic demo of promotion, push, gate and rollback | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set and a checklist that needs no tooling | 3 min |
| A | [[Appendix A: Templates]] | Change record, pre-push checklist, backup manifest, read-back report, release verdict, rollback plan, promotion decision record | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real commands, marked read-only or writing, and the demo commands | reference |
| D | [[Appendix D: Release Gate Catalogue]] | Gates G0 to G7, their evidence, the threshold formulas, the verdict words | reference |
| E | [[Appendix E: Environment and Approval Rules]] | Ask-before list, who runs what, production access, Jira gates, freeze rule | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how teams end up believing a habit is a rule.
- **Repository rule**: written in an agent file, a script or a document of the workspace, and checkable there. Pages say "the release agent's rules" or name the script.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Demo choice**: a decision made only for the synthetic demo. It is labelled "SIMULATION".

Where a script or a document was not read in full (the release kit scripts are local to each release and were not read), the page says so.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, pull request numbers, commit hashes, account IDs, table names, bucket names, host names, profile names of the cloud login, or secrets when you edit it. Cases are told as letters (Case B and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository.

## Companion presentations

- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the profile files, feature configs, mirrors and project copies live and who owns them. Page 3 uses that map and does not repeat it.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains frozen datasets, pins and the A/B protocol behind the regression numbers used in page 5.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains the HIGH and LOW routing that the post-deployment comparison reads.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers whose JSON changes this document ships.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket-level path from a bug report to a merged fix and a DEV and UAT push. This document starts where that one hands over: batching tickets, promoting, and releasing to production.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the table in page 3 ("change type, what to deploy, where to verify"). If you are about to push something today, read page 6 first.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about a gate or a verdict, prefer [[Appendix D: Release Gate Catalogue]]; for who may do what, [[Appendix E: Environment and Approval Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `.github/agents/uat-to-prod-deploy.agent.md` (release gates), `.github/agents/bu-bugfix.agent.md` (ticket-level DEV and UAT path), `docs/guide/releases-and-deployments.md`, `docs/lessons.md`, the scripts `init_dynamodb.py`, `init_feature_config.py`, `check_dynamodb.py` and `compare_deployed_config.py` in the service repository, and `ocr_eval_projects/scripts/bugfix/config_snapshot.py`, `uat_promote_check.py` and `open_pr.py`; if this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, thresholds, timings or counts of pending pushes; the state of what is deployed changes daily and is not recorded here. Never write document values, job IDs, account IDs or secrets into any page.
