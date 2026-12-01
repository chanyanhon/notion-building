# Repository Architecture and Artifact Management: One Owner, One Home, One Checker

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-26 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who work in the multi-component OCR workspace, their director, and anyone who has to find, change or audit a file in it
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

Every artifact in the workspace has one owner, one home and one checker: the owner decides what is true, the home is the single place where the original lives, and the checker is a script that proves every copy still matches, so nobody has to remember anything.

## Who this is for

You may recognise these problems:
- You do not know where the truth for a deployed profile is, and you find three copies that look alike.
- Someone asks "can I run an experiment in this folder?" and nobody is sure.
- Config exists in several places and quietly drifts apart.
- A ticket folder, a knowledge note or a ground-truth file is "not in git" and you do not know why, or where it went.
- Branches and checkouts of the service repository collide when two people (or two AI sessions) work in parallel.
- Documents go stale, and nobody notices until someone follows them.
- You are afraid that customer data or a key ends up in a commit.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (3 min), page 2 (5 min), page 3 (8 min), page 5 (7 min), page 9 shortened to the three key commands (4 min), page 10 (3 min). Pages 4, 6, 7 and 8 are the depth: the full catalogue, git strategy, privacy and the incidents that shaped the layout.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | What is the risk, and how do we know the layout is under control? | [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[7. Privacy by Layout]], [[8. Case Studies: Incidents That Shaped the Layout]] |
| New engineer | Where does each thing live, and what may I touch? | [[3. The Four Boxes]] | [[4. The Artifact Catalogue]], [[Appendix D: Artifact Catalogue Table]] |
| AI engineer | How do I change something without breaking someone else? | [[5. One Source of Truth and Drift Checks]] | [[6. Git Strategy for Two Kinds of Repositories]], [[Appendix E: Change and Approval Rules]] |
| DevOps | How do config and releases move, and what can I roll back? | [[5. One Source of Truth and Drift Checks]] | [[6. Git Strategy for Two Kinds of Repositories]], [[Appendix C: Command Reference]] |
| QA or BU liaison | Where does the evidence for a ticket or a release live? | [[4. The Artifact Catalogue]] | [[7. Privacy by Layout]], [[Appendix A: Templates]] |
| Security or auditor | What can never enter git, and how is that enforced? | [[7. Privacy by Layout]] | [[8. Case Studies: Incidents That Shaped the Layout]], [[Appendix G: Common Mistakes]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why a Multi-Component Repo Feels Overwhelming]] | The ten questions every newcomer asks, and what confusion has cost | 3 min |
| 2 | [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | The artifact triple, three rules, one profile followed through its copies | 5 min |
| 3 | [[3. The Four Boxes]] | Service, experiment, project and analysis layers, plus docs and archive | 8 min |
| 4 | [[4. The Artifact Catalogue]] | Every kind of artifact: where, tracked or local, owner, checker | 6 min |
| 5 | [[5. One Source of Truth and Drift Checks]] | The mirror chain, the checkers, the pre-commit hook, health checks | 7 min |
| 6 | [[6. Git Strategy for Two Kinds of Repositories]] | One workspace repository, independent service repositories, worktrees | 8 min |
| 7 | [[7. Privacy by Layout]] | Tracked versus local, templates, runtime outside the repo | 7 min |
| 8 | [[8. Case Studies: Incidents That Shaped the Layout]] | Incidents, lessons, and the known gaps | 10 min |
| 9 | [[9. Live Demo: The Artifact Map Demo Repo]] | A runnable synthetic workspace with a planted drift, leak and stale doc | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules, no tooling needed, one-hour setup | 3 min |
| A | [[Appendix A: Templates]] | Map entry, artifact record, ownership table, session-end checklist, handoff, ignore pattern | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions | reference |
| C | [[Appendix C: Command Reference]] | Real production and demo commands | reference |
| D | [[Appendix D: Artifact Catalogue Table]] | The full catalogue as one reference table | reference |
| E | [[Appendix E: Change and Approval Rules]] | Who may change what, and what needs approval | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Five hands-on exercises | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Ground rule for this document

This document contains no customer data. Only folder names, script names, counts, hashes and synthetic values appear. Do not add document values, job IDs, ticket IDs, account IDs, host names, bucket names or secrets when you edit it. Incidents are told as Case letters and generic descriptions.

## Companion presentations

- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains the data and the numbers that live inside this layout.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains how one ticket moves through the project and case layer described here.

This document is the map; those two are the journeys on it.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the table in page 3.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about where something lives or who owns it, prefer [[Appendix D: Artifact Catalogue Table]] and [[Appendix E: Change and Approval Rules]]. Use [[Appendix C: Command Reference]] for commands and [[Appendix G: Common Mistakes]] for warnings. The authoritative sources in the repository are `.github/workspace-map.json` (folder ownership), `.github/copilot-instructions.md` (shared rules), `docs/local-data-map.md` (git-ignored folders) and `docs/maintenance.md` (routines); if this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, options, folder names or approval rules that are not listed in the appendices or in those files. Never write document values, job IDs or secrets into any page.
