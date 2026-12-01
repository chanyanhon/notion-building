# PROMPT: Build the "Config and Release Governance" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises". The presentation is for AI engineers who change pipeline configuration, DevOps engineers who push it, PMs and BU liaisons who ask whether something is deployed, QA engineers who guard the regression gate, auditors, and the director who approves a production release. It explains the config layers and what each one needs, the three environments and the promotion path, the release gates G0 to G7, how to push config safely (backup, dry-run, read-back), rollback and its honest limits, and a minimum version a team can adopt tomorrow. It includes a live demo of a synthetic release gate demo repo; every store, commit, ticket letter and number in the demo is invented and labelled SIMULATION.

The full text of every page is supplied below, between markers of the form `<<<PAGE n START>>>` and `<<<PAGE n END>>>`. Your job is to turn that text into real Notion pages, with working internal links (which produce backlinks), consistent navigation, and correct formatting.

# CAPABILITY CHECK (do this first, before anything else)

Determine which situation you are in, and tell me in one short message before starting:

- **Situation A: you can create Notion pages directly** (you have a Notion integration, API, MCP tool or similar). Then create the pages for real, following the steps below. Ask me once for the parent location if you cannot determine it.
- **Situation B: you cannot access Notion** (plain chat only). Then do NOT pretend. Instead, produce for each page a single copy-paste-ready block in Notion-compatible Markdown (see "OUTPUT FORMAT FOR SITUATION B"), plus a short step-by-step manual build guide for the links.

If you are unsure, assume Situation B.

# HARD RULES (never break these)

1. **Do not change the meaning of the text.** You may fix obvious typos and Markdown glitches. You may NOT add new claims, numbers, examples, names, ticket IDs, file paths or screenshots.
2. **Do not shorten, summarise or reorder** the supplied text. Every heading, table, list item, code block and sentence must appear in the corresponding Notion page.
3. **No customer data.** The text contains none. Do not add any. If you are ever tempted to add example document values, names, job IDs, account IDs, host names or hashes, do not.
4. **Do not publish anything publicly.** Do not enable "Share to web" or any public link. Keep default workspace/team permissions.
5. **Do not delete or overwrite** any existing Notion page. If a page with the same title already exists in the target location, stop and ask me.
6. **Keep the page titles exactly as given** (including the numbering and punctuation), because the internal links depend on them.
7. **Language:** keep the text in English as supplied. Do not translate.
8. If something in these instructions conflicts with what is technically possible in Notion, tell me explicitly what you did instead. Never silently skip a requirement.

# TARGET STRUCTURE

Create one parent page and eighteen child pages, all as sub-pages under the Home page:

```
Home: Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises
  1. Why Config Changes Hurt More Than Code Changes
  2. Core Idea: Every Change Has a Source, a Gate and a Way Back
  3. The Config Layers and What Each One Needs
  4. The Three Environments and the Promotion Path
  5. The Release Workflow: Gates from Scope to Close
  6. Pushing Config Safely: Backup, Dry-Run, Read-Back
  7. Rollback and Its Honest Limits
  8. Case Studies: Surprises We Met on the Way to Production
  9. Live Demo: The Release Gate Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Release Gate Catalogue
  Appendix E: Environment and Approval Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises |
| 1 | 1. Why Config Changes Hurt More Than Code Changes |
| 2 | 2. Core Idea: Every Change Has a Source, a Gate and a Way Back |
| 3 | 3. The Config Layers and What Each One Needs |
| 4 | 4. The Three Environments and the Promotion Path |
| 5 | 5. The Release Workflow: Gates from Scope to Close |
| 6 | 6. Pushing Config Safely: Backup, Dry-Run, Read-Back |
| 7 | 7. Rollback and Its Honest Limits |
| 8 | 8. Case Studies: Surprises We Met on the Way to Production |
| 9 | 9. Live Demo: The Release Gate Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Release Gate Catalogue |
| A5 | Appendix E: Environment and Approval Rules |
| A6 | Appendix F: Demo Repo Exercise |
| A7 | Appendix G: Common Mistakes |
| A8 | Appendix H: Demo Repo Location and Mapping to Production |

In the supplied text, the Home page is referred to as `[[Home]]`. Treat `[[Home]]` as a link to the Home page titled above. Every other `[[...]]` is a link to the page whose exact title appears inside the double brackets.

# STEP-BY-STEP PROCEDURE (Situation A)

Work in this order. Do not skip steps.

## Step 1: Create the page shells

1. Create the Home page with the Home title. Leave the body empty for now.
2. Under Home, create the eighteen child pages with the exact titles from the table. Leave bodies empty for now.
3. Create all nineteen pages first, before writing any content, so every link target exists.

## Step 2: Fill the bodies

For each page, copy the supplied text into the page body, converting Markdown to native Notion blocks:

- `#` first-line heading: do NOT repeat it as a heading block inside the body, because the Notion page title already shows it. Skip the first `#` line only.
- Heading mappings, use exactly:
  - `##` becomes **Heading 2**
  - `###` becomes **Heading 3**
  - `####` becomes **Heading 3** as well (Notion has no Heading 4; keep the text exactly)
  - Do not use Heading 1 anywhere in the body.
- Paragraphs become Text blocks.
- `-` lists become Bulleted list. `1.` lists become Numbered list.
- `- [ ]` items become **To-do** blocks (unchecked). Lines that start with `[ ]` inside a fenced code block stay inside the code block, as plain text.
- Markdown tables become **simple Notion tables** (or table blocks). Keep the header row as the table header (turn on "header row"). A backslash before a pipe inside a table cell (`\|`) means a literal pipe character.
- `> ...` blockquotes become **Callout** blocks (use the light-bulb or info icon). Do not use a plain Quote block for callouts.
- `---` horizontal rules become **Divider** blocks.
- Inline code in backticks stays inline code. Bold (`**text**`) stays bold.
- Fenced code blocks become **Code** blocks:
  - a block with the language `mermaid` becomes a Code block with language set to **Mermaid**
  - a block with no language, or with the language `text`, or showing a folder tree or plain text, becomes a Code block with language **Plain Text**
  - a block with language `json` becomes a Code block with language **JSON**
  - a block with language `bash` becomes a Code block with language **Bash**
  - a block with language `python` becomes a Code block with language **Python**
  - a block with language `markdown` becomes a Code block with language **Markdown**
  - preserve indentation and line breaks exactly

## Step 3: Convert links to real internal links

Every `[[Some Page Title]]` in the text must become a real Notion **page mention** (an `@` mention / link to page) pointing to the page with that exact title. Do not leave literal double square brackets in the final page. Do not link to external URLs. Do not use plain text that merely looks like a link.

If your interface cannot create page mentions, create standard internal page links (a link whose target is the page URL) and tell me.

This is what produces the backlinks. After linking, each content page should show backlinks from Home and from its neighbours.

## Step 4: Page properties and metadata

On the Home page, add these properties/lines near the top if the target database or workspace supports them; otherwise write them as plain text lines under the title (the Home text already contains Owner / Last reviewed / Audience / Length, so you only need to keep them):

- Owner: leave as the placeholder `<your name>` exactly as supplied. Do NOT invent a name.
- Last reviewed: 2026-11-27
- Tags (only if properties are supported): `OCR`, `Release`, `Config`, `Governance`

## Step 5: Navigation consistency

The supplied text already contains `Navigation:` lines at the top (and, on the content pages, at the bottom) of every page. Keep them exactly. Make sure:

- Every "Previous" and "Next" points to the correct neighbour in this order: Home, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, then Appendix A, B, C, D, E, F, G, H.
- Page 1 has Home and Next only. Page 10 ends the numbered chain by pointing to Appendix A.
- Appendix H ends the whole chain (Previous and Home only).
- Appendix pages end with a "Back to [[Home]]" line or with a closing `Navigation:` line, as supplied. Keep whichever the page has.
- Every `Related:` line contains working links.

## Step 6: Visual polish (only these, nothing else)

- Keep the first block of each content page as the `Navigation:` line.
- Callouts (from `>` blockquotes) use a neutral colour.
- Add no cover images, no emoji, no extra icons, no colours, no extra decoration beyond what is stated above. The company document should look plain and professional.
- Do not add a table of contents block. The Home page already has its own contents table.

## Step 7: Verification (mandatory)

After building, verify and report on each of these. Do not claim a check passed unless you actually checked it:

1. All 19 pages exist with the exact titles, and the 18 child pages are inside Home.
2. Count of `[[...]]` occurrences remaining anywhere: it must be 0.
3. Each page's headings, tables, lists, to-do items and code blocks match the supplied text (compare block counts per page).
4. Mermaid code blocks exist on pages 2, 3, 4, 5, 6, 7 and 9, with language set to Mermaid.
5. Every link opens the right page (test at least: Home to each of the 18 children, each page's Previous/Next, and the Related lines).
6. Backlinks: open Page 2 and confirm it lists backlinks from at least Home, 1 and 3.
7. No page is shared publicly.
8. No text containing the strings `<your name>` was altered, and no real personal data was added.

# OUTPUT FORMAT FOR SITUATION B (you cannot access Notion)

Produce, in this order:

1. A "Build plan" list: the 19 page titles in creation order.
2. For each of the 19 pages, one fenced block labelled with the exact page title, containing the page body as clean Markdown that Notion converts well on paste:
   - Do not include the first `#` title line (the Notion page title is typed separately).
   - Keep tables as Markdown tables.
   - Keep `- [ ]` to-dos.
   - Keep code blocks fenced, with the language tag (`mermaid`, `json`, `bash`, `python`, `markdown`, `text`, or none). If a page body itself contains a fenced code block, use a longer outer fence so that the blocks do not break each other.
   - Replace each `[[Page Title]]` with the literal text `@Page Title` so I can recognise where to insert a page mention. Keep the title exactly.
3. A "Manual link checklist": a table with columns `Page`, `Where`, `Link target`, listing every `@` link location (so I can verify I replaced them all).
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 4, 5, 6, 7 and 9), turn `@Page Title` into page mentions, and how to verify backlinks.

# REPORTING

When finished, reply with:

1. Which situation you were in (A or B).
2. A table: page title, created (yes/no), blocks converted, links converted, issues.
3. Verification results for each of the 8 checks above (pass / fail / not checked, with a one-line reason).
4. A list of anything you changed from the supplied text, even if tiny (typo fixes). If you changed nothing, say "No text changes".
5. A list of anything you could not do, and what I should do manually.

Do not add marketing language, opinions about the content, or suggestions to rewrite it unless I ask.

# THE PAGE TEXT

Everything between the markers below is the exact text to use. Markers themselves are NOT part of the page text.

<<<PAGE 0 START: HOME>>>
Notion title: Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises

# Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises

> Home page. Sub-pages are listed in the contents table below.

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
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Config Changes Hurt More Than Code Changes

# 1. Why Config Changes Hurt More Than Code Changes

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]]

---

**Time:** 3 minutes.
**Say this:** "A code change goes through a build, a test run and a deploy that somebody owns. A config change is a JSON file that someone copies into a shared database with a script. It has no build, no version and no lock, and most likely the next document processed reads it. That is why a one-line config change can hurt more than a hundred lines of code."

## The situation in one picture

The extraction service reads its behaviour from two kinds of items in a database: a profile (prompt, hints, schema, post-processing rules) and a feature config (which profile, which model, which channel). Both are written from JSON files in git by small scripts. The files are reviewed in a pull request. The copy that the service actually reads is not reviewed by anyone; it is whatever the last script run put there.

| | A code change | A config change |
|---|---|---|
| Where the running copy lives | An image built by a pipeline from a branch | A row in a shared table per environment |
| How it gets there | Build and deploy, owned by a pipeline | A script run by a person with a cloud login |
| Review | Pull request, tests, build | The pull request reviews the file, not the row |
| Version | Image tag | The scripts write the constant "1.0" in every item |
| Undo | Redeploy the previous image | Restore a backup, if somebody took one |
| Who else is affected | Everyone after the deploy | Everyone after the push, on that environment, most likely from the next job (not load-tested) |

The service repository has no step that pushes config to the database in any of its pipeline files (we searched the pipeline definitions for the push scripts and found none). Config reaches the database only when a person runs a script.

## Five reasons config is riskier

1. **The review sees the file, not the state.** A merged pull request proves the JSON in git is acceptable. It does not prove the database holds that JSON. Nothing keeps them equal. A hand edit, a push from another branch or a missed push all leave git looking healthy.
2. **The state is shared and the last writer wins.** The init scripts write whole items with a put. Two tickets that touch the same profile do not merge; the second push replaces the first.
3. **There is no compile step.** A wrong value type or a missing item fails when a job first reads it, not when you push.
4. **Every environment is a separate copy.** DEV, UAT and production each have their own tables. A change that is in one is not in the others unless someone pushed it there.
5. **The environment is chosen by the login.** The init scripts have no environment argument. The cloud login and the default table names decide where the write lands (page 6).

## Five vignettes

**Case AJ: the second script was forgotten.** A new form was pushed to DEV with the profile script only. The profile item existed. The first real job failed with "feature config not found", because the feature config lives in a separate table with a separate script, and the profile is reached through it. Rule: a form is pushed only after both scripts have run, and the profile script itself prints a reminder about the second one.

**Case AK: the branch that was pushed before its code.** A feature branch with new keys in a profile was pushed to the shared DEV table while the deployed service still ran the older develop code. The new keys were inert. One changed post-processing flag was not: it would have changed the behaviour of live jobs, and the items had to be patched back by hand. Rule: push only from a clean checkout of the merged branch, never from a feature branch or a ticket worktree, and compare the full payload with develop, not only the new keys.

**Case AL: the number that failed only on the real database.** The database hands numbers to the code as decimals. Local JSON and hand-built test data hide this. A rule that formats an integer crashed only on the real database path. The first fix was a narrow cast in the one rule; the read path of both stores on current develop also converts decimals (verified in the code at the time of writing, while the lessons file still describes the older state). Rule: run the local smoke against the real database copy at least once before calling a new form tested.

**Case B: the fix that passed its own document.** A fix passed the reported document three times out of three, but on the full release set 7 of 13 documents got worse and the gate failed. Config looked fine in review; the damage showed only in the regression run. Rule: the gate for a release is the full set against a pinned baseline, not the ticket's document.

**Case AS: code and data out of step.** A result schema showed a field, but the stored data held null for it. The API and the worker are two separate deploy releases from one repository, rolled independently, and one of them was behind. Rule: before blaming code or config, check that both releases run the same build.

## What these have in common

| Symptom | What was missing |
|---|---|
| Works in DEV, fails in UAT (Case AJ) | A record of what was pushed where |
| One ticket's change vanishes or leaks (Case AK) | One source and one clean checkout |
| Passes tests, fails on the real database (Case AL) | A check on the real path |
| Ticket passes, release gets worse (Case B) | A gate on the whole set |
| Field is null in the data (Case AS) | A check that the parts are the same version |

## One change, four copies

Take one edit to a hint in one profile. Follow it:

| Step | Where the change exists | Who can see it |
|---|---|---|
| Edited and committed | A branch in the service repository | Anyone who reads the branch |
| Merged | The develop branch | Everyone, and it is reviewed |
| Pushed to DEV | The profile item in the DEV table | Only whoever reads that table or runs a job |
| Promoted and pushed to UAT, then production | Two more items, one per environment | The same: only a read of that environment shows it |

After the merge, one file has become four copies that no tool keeps equal. Each later step is a separate decision by a person, and a skipped step leaves no trace in git. This is why the series asks for evidence at each step and not for trust.

## Questions to ask your own team today

| Question | If the answer is "I do not know" |
|---|---|
| Which commit does each environment's config come from right now? | You have drift you cannot see; start with a read-only comparison (page 4) |
| Who last pushed to each environment, and from which branch? | A feature-branch push may be live (Case AK) |
| Where is the backup taken before the last push? | There is no way back; see page 7 |
| Does a merged change wait somewhere for a production push window? | Merged does not mean deployed; list the waiting changes with the date each was merged |

## What a team should expect

The aim is not to make config changes slow. It is to make three things cheap: knowing what is deployed, proving what you pushed, and going back. The rest of this series builds that: page 2 gives the model, pages 3 and 4 the layers and environments, page 5 the release gates, page 6 the push mechanics and pages 7 and 8 the limits and cases.

## Key takeaways

1. Config is state in shared tables, not code in a build; nothing keeps git and the database equal except the procedure.
2. A pull request reviews a file; it does not prove what the database holds.
3. The init scripts write whole items, keep no version and take no environment argument, so the last writer and the login decide.
4. A ticket's own test does not protect a release; the whole set against a baseline does (Case B).
5. Every surprise on the next pages has the same shape: an unrecorded difference between what git says and what an environment holds.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[3. The Config Layers and What Each One Needs]] | [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix G: Common Mistakes]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Every Change Has a Source, a Gate and a Way Back

# 2. Core Idea: Every Change Has a Source, a Gate and a Way Back

Navigation: Previous: [[1. Why Config Changes Hurt More Than Code Changes]] | [[Home]] | Next: [[3. The Config Layers and What Each One Needs]]

---

**Time:** 4 minutes.
**Say this:** "Before anybody pushes anything to a shared environment, three questions must have written answers. Which commit is this? What is there now? How do I get back? If one answer is missing, we do not push. Everything else in this series is a way to make those answers cheap."

## The idea

A config change is safe to ship when it has three things.

| Part | Meaning | What it looks like in this workspace |
|---|---|---|
| **Source** | One place the change comes from, with one owner | A commit on a named branch of the service repository: the clean checkout of the merged develop for DEV, of uat for UAT, and one pinned commit for production |
| **Gate** | A check, and a person who approves, before the next environment | The promotion check, the regression gate, the dry run, the user's approval and the read-back |
| **Way back** | A saved copy of what was there, and a tested way to put it back | A backup of the affected items taken just before the push; a restore from that backup; a code redeploy of the previous image |

The three are independent. A source without a gate is a push from a branch that nobody checked. A gate without a source is a check on something you cannot name. A way back without a source cannot be repeated.

## The three questions before any push

| Question | A good answer | A missing answer looks like |
|---|---|---|
| What is the source commit? | "The clean checkout of origin/develop, commit recorded in the case" | "The branch I was working on" (Case AK) |
| What is the current state? | "A backup of the affected items, taken today, with a hash" | "It should be the same as git" |
| How do I get back? | "Restore that backup, then read back and compare" | "I will push the old file again" (this needs the old file and ignores items the push created, see page 7) |

If you cannot answer one of them, the next action is to get the answer, not to push.

## The model in one diagram

```mermaid
flowchart LR
  S[Source: merged commit in git] --> G1{Gate: promotion check and approval}
  G1 -->|pass| B[Backup of the current items]
  B --> D[Dry run]
  D --> P[Push by the person with the login]
  P --> R[Read back and compare with the source]
  R -->|equal| V[Real job on that environment]
  R -->|different| W[Way back: restore the backup]
  V -->|fails| W
  V -->|ok| C[Record the evidence and close]
```

The diagram is the whole procedure. Pages 4, 5 and 6 fill in each box for DEV, UAT and production.

## Who may act

The shared rules of the workspace set an ask-before list: a push, a pull request, a database write, a deploy, a delete, a Jira comment or status change, an email, loading a scheduler. The assistant drafts; the user confirms.

| Action | Who does it | Rule |
|---|---|---|
| Prepare backup, dry run, comparison, report | The assistant, with the user's login | Read-only steps; allowed |
| Push config to DEV or UAT | The assistant after an explicit approval, or the user | The hook asks before any push script without a dry-run flag |
| Push or restore config in production | The user, in their own terminal | The release agent's Principle 4; a hook denies the agent running the production push, rollback and run-all scripts |
| Create a pull request | After approval | The pull-request script is a dry run unless confirmed |
| Decide release or no release | The user | The release agent records it in a decision log |

A typed confirmation word does not protect against an agent that can type it; that is why production writes are denied to the agent by a hook and not only guarded by a prompt. The hook is a second line of defence; the rule remains the first.

## Source, gate and way back in one real example

Case AK again. The source was a feature branch, which is the wrong source: it holds only that ticket's view of the files. The gate was missing: nothing compared the pushed payload with develop, so the flipped flag was not seen until later. The way back was a manual patch of the affected items; a backup taken immediately before the push would have turned it into a restore. After the case, the rule became part of the bug-fix procedure: push only from a clean checkout of the merged branch, one ticket at a time, with a backup immediately before and a read-back after.

## Rules, guidance and choices

| Kind | Example |
|---|---|
| Repository rule | The user runs the production push and restore; no push from a ticket worktree; a backup is pinned once per release |
| Series guidance | Answer the three questions in writing before every push, also in DEV |
| Demo choice | The demo's safe wrapper refuses a push unless the checkout is clean (SIMULATION) |

## What this model does not give you

It does not make a push atomic, it does not add versions to items, and it does not detect a hand edit made after your read-back. It makes the procedure repeatable and the evidence visible. The limits are on page 7.

## Key takeaways

1. Source, gate and way back are three separate things; a change needs all three.
2. Answer three questions in writing before any push: which commit, what is there now, how do I go back.
3. The source is a clean checkout of the merged branch, never a feature branch or a ticket worktree.
4. Production writes belong to the user; the assistant prepares and verifies read-only.
5. The model gives repeatability and evidence, not atomicity or versioning.

---

Related: [[1. Why Config Changes Hurt More Than Code Changes]] | [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix E: Environment and Approval Rules]]

Navigation: Previous: [[1. Why Config Changes Hurt More Than Code Changes]] | [[Home]] | Next: [[3. The Config Layers and What Each One Needs]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Config Layers and What Each One Needs

# 3. The Config Layers and What Each One Needs

Navigation: Previous: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[Home]] | Next: [[4. The Three Environments and the Promotion Path]]

---

**Time:** 6 minutes.
**Say this:** "'Config' is not one thing. There are at least seven places a setting can live, and each needs its own push. The running service reads only the database copies of the profile and the feature config; the JSON in git is the source, not what runs. So the first question for any change is: which layer is this, and what must I deploy for it?"

## The layers

| Layer | Source in git | Deployed copy | Written by | Needs a code build? |
|---|---|---|---|---|
| Bundled profile (prompt, hints, schema, post-processing rules, layout) | `app/pipeline/resources/bundled_profiles/<profile_id>.json` in the service repository | One profile item per profile id in the profile table of the environment | `init_dynamodb.py --profile-id <id>` | Only if the change uses a rule type or key the deployed code does not know |
| Feature config (which profile, model, channel, options) | `app/pipeline/resources/feature_configs/<country>#<doc_type>/<channel>#<feature_id>.json` | One item per file in the feature-config table; key `<country>#<doc_type>` plus `<channel>#<feature_id>` | `init_feature_config.py --filter <country>#<doc_type>` | Same as above |
| Classification profiles | `app/pipeline/resources/classification/` | A third table keyed by profile id; read only while the table setting is non-empty, otherwise files inside the image are used | `push_classification_profiles.py` | Same as above |
| Service settings overrides | Not in the profile folders | The cloud's application-configuration service, read by the service | `init_appconfig.py` (bootstrap of the application, environment and hosted configuration; later updates not verified here) | Not for a value; yes for a new setting |
| Deployment values (replicas, table names, secret ids, broker) | `helm/values.<env>.yaml` and `devsecops/*.yml` | The cluster, at deploy time | The code pipelines | It is part of the build and deploy |
| Workspace mirror and project copies | `ocr_eval_mlflow/config/{forms,policies,bundles}`, project config copies | Not deployed; used by experiments | `sync_ocr_aws_config_mirror.py` and `sync_project_config.py` (`--check` or `--write`) | No |
| Code (API and worker) | The service repository | Two separate deploy releases | The code pipelines in the deploy tool | It is the build |

The mirror and project copies belong to the repository architecture series; see "Repository Architecture and Artifact Management" for owners and checkers. The rule that matters here: they are synced from develop after a merge, never from a feature branch (page 6).

## What the running service reads

```mermaid
flowchart LR
  J[Job starts] --> F[Resolve feature config in the database]
  F -->|exact channel item| P[Profile id from the feature config]
  F -->|else wildcard channel item| P
  F -->|neither exists| E1[Error: feature config not found]
  P --> L[Load profile item from the database]
  L -->|item missing| E2[Error: config not found]
  L -->|item found| X[Run extraction with that profile]
```

What we verified in the code (at the time of writing, on develop):
- The extraction path builds the database-backed stores. A missing profile item raises an error; in the paths we read there is no fallback from the database to the bundled file. The classification path differs: The classification profile table is read only while the service's classification table setting is non-empty; otherwise the files inside the image are used.
- Feature config lookup tries the exact channel first and the wildcard channel (`*`) second. If neither exists it raises an error naming the key. The feature config carries the profile id and, optionally, a secondary profile id and its own table and region.
- Items are converted from database decimals to plain numbers when read.
- The read code we saw does not check the `enabled` attribute that the scripts write.
- Files-backed stores exist for local development and evaluation. They are not what the deployed request path builds.

What we did not verify: how long a profile stays cached inside a running worker. The executor keeps a small cache inside one executor object, and the request and task code create the executor when they run, so a push most likely applies from the next job; we did not load-test that. Say "most likely from the next job", not "instantly".

So the JSON in git is the source and the database item is the running copy. They are equal only if someone pushed and nobody edited the item since.

## What to deploy for which change

| Change type | What to deploy | Where to verify |
|---|---|---|
| Edit a hint, rule parameter or prompt in an existing profile | Push the profile item | Read back the profile (`check_dynamodb.py --compare-local`, or a before and after snapshot diff), then one real job |
| Change a model, a channel option or the profile reference in a feature config | Push the feature configs of that country and form | Compare feature configs with the deployed items (`compare_deployed_config.py`), then one real job |
| New form | Code if it needs new rules or schema handling, then both pushes | Both tables read back; the `feature_configs/<country>#<doc_type>/` folder exists; one real job (Case AJ) |
| New rule type or new key the code reads | Code build and deploy of API and worker first, then the config | Both deploy releases on the same build; then read-back and a real job |
| Classification change | Push the classification profile | That script skips existing profiles unless forced; read back, then one real job |
| New or changed service setting | The settings service, plus a cold start if the reader caches | The effective value in the runtime log, not the written value (Case Q) |
| Cluster or pipeline setting | The code pipeline | The parity audit (page 4) |
| Mirror or project copy | Sync after the merge | `--check` and the test suites |

## Order of operations after a merge

1. Merge the pull request into develop (squash).
2. Deploy the code of the merged develop: API and worker are two separate releases; check both ran.
3. Take a clean checkout of the merged branch. Never use a feature branch or a ticket worktree.
4. Back up the affected items, dry-run, push, read back (page 6).
5. Verify with a real job on that environment and record the job.
6. Sync the mirror and project copies from the merged develop and run the test suites.

Code first, config second, is the order in the bug-fix procedure and the release agent. The reason: new code must tolerate old config for the window between the two. The release agent also recommends testing both orders locally, and the rollback, if time allows, and recording "not tested" if not.

## Why not from a feature branch or a ticket worktree

A branch holds its own view of the files. The items in the database are shared by every ticket and every session on that environment. A push from a branch replaces another ticket's item with an older or different version of the same file. The environment you push to is chosen by the login, not by the branch, so the branch discipline is the only guard (Case AK). The same logic applies to the feature-config script: without `--filter` it uploads every country and form in the folder, so an unfiltered push from the wrong checkout touches all of them.

## Cases

**Case AJ: one form, two tables.** Pushing a form means two scripts and two tables. After the profile alone, the first job failed on the missing feature config. The profile script now ends with a printed reminder; the checklist item is "the feature-config folder for this country and form exists and was pushed".

**Case Q: the value written is not the value in effect.** For a different service of ours, a model switch went through the settings service. The value was written and read back correctly, but warm containers had read it once and kept it, so the comparison between two arms measured repeat noise. Rule: verify the effective value in the runtime log, and force a cold start when the reader caches.

## Key takeaways

1. There are at least seven places a setting lives; each has its own source, copy and push.
2. The running service reads the database copies of the profile and the feature config; git is the source, not what runs.
3. A form needs both the profile and the feature config; a missing feature config fails at the first job.
4. Deploy code first, then config, from a clean checkout of the merged branch; verify with a real job.
5. A value is live only when the runtime proves it, not when the script printed success.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[Home]] | Next: [[4. The Three Environments and the Promotion Path]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. The Three Environments and the Promotion Path

# 4. The Three Environments and the Promotion Path

Navigation: Previous: [[3. The Config Layers and What Each One Needs]] | [[Home]] | Next: [[5. The Release Workflow: Gates from Scope to Close]]

---

**Time:** 6 minutes.
**Say this:** "There are three environments, each with its own tables, its own login and its own branch. A change moves DEV, then UAT, then production, and at each step the same two questions are asked: is the source what we think, and is the target what we think? The promotion check answers the first for the code branches with four verdicts. The parity and read-back checks answer the second for config. Neither is automatic; a person runs them."

## The three environments

| | DEV | UAT | PROD |
|---|---|---|---|
| Purpose | A ticket is verified here first | Batched tickets are retested and regressed here | Real traffic |
| Code branch | develop | uat | main, reached by a pull request from uat |
| Config source for the push | A clean checkout of the merged develop | A clean checkout of uat after the promotion | One commit, pinned by the dry run |
| Who pushes config | The assistant after approval, or the user | The same, one ticket at a time | The user only |
| Backup before the push | Case evidence folder (snapshot script) | Case evidence folder (snapshot script) | One backup per release, pinned once |
| Login | A cloud login profile for the environment | The same for UAT | The same for production; the assistant only reads |

The branch and source rows are the procedures of the bug-fix agent (DEV and UAT) and the release agent (production). The deploy definitions in the service repository are started by hand: the four environment pipeline files for deployment have no automatic trigger, and the continuous-integration file triggers on develop. The deploy definitions also include a SIT environment, the values folder has a SIT file and the deployment test harness accepts "sit"; none of the workflow documents describe SIT, so this series treats it as out of scope.

## Access model

- Each environment has its own entry in the project's `bugfix_profile.json` under `environments`: account, SSO profile, region, log group, bucket and the two config tables. The values are read from that file; they are not copied into chat or documents.
- A person signs in with the environment's SSO profile (`aws sso login --profile <profile> --no-browser`) and opens the printed URL. A session can expire in the middle of a run.
- The environment is chosen only by that login (and the default table names). None of the init scripts has an environment argument.
- Production is read-only for the assistant by rule: the push and restore scripts are denied to it by a hook, and the release agent sends test documents to production only for an exact, approved run. Whether the production login itself is a read-only role at the cloud level cannot be verified from the repository: the bug-fix agent describes the production profile as a read-only role, while the release agent lists a dedicated read-only monitoring profile among its planned improvements. Treat the rule as procedural until the role is checked with DevOps.
- `trace_job.py` and `config_snapshot.py` accept `--env prod`. The release agent says they support only DEV and UAT; that sentence is out of date against the scripts.

## Is the target what we think? Parity and drift checks

| Check | What it compares | Writes? | Output |
|---|---|---|---|
| `check_dynamodb.py --compare-local` | One profile item against the local JSON; also checks the key, the `enabled` flag, a non-empty version and payload | No | Exit 1 on any error |
| `compare_deployed_config.py` | The feature configs of one country and form, and every profile they reference, against git (a ref or the working tree) | No | Exit 0 identical, 1 differences, 2 cannot read; long values shown as length and a short hash |
| `config_snapshot.py backup` then `diff` | Items in both tables before and after a push | Local files only | Counts, and keys that were added, removed or changed; never values |
| `verify_dev_uat_parity.py` | Static deployment files of DEV and UAT, without contacting the cloud or the cluster | No | A structured audit result |
| Component cross-check (release gate G2) | Code head, deployment files, tables against git, and a trace of one UAT job | No | Rows in a form; "not checked" is allowed |

Caution: if `compare_deployed_config.py` runs from a working tree and no `--git-ref` is given, it compares the working tree, including uncommitted edits. Use `--git-ref` with the ref you mean.

Drift we met (generic): hand edits in production are possible because writes are manual, so the release agent compares the release files with a backup of live production and not only with git. A static audit of DEV and UAT deployment files found a UAT service pointing at the DEV message broker and a UAT service without an explicit secret id, both most likely from copied values (Case AM). Notes say the files were corrected afterwards; we did not re-audit them for this page, and whether the corrected files are what runs in the cluster needs runtime evidence, which the audit marked as pending.

## The promotion check: develop to uat

`uat_promote_check.py` is read-only. It fetches origin (unless `--no-fetch`), then:

1. Lists the commits on the target that the source lacks (`source..target`). The target is `origin/uat`, the source `origin/develop`.
2. Lists the commits the promotion would carry (`target..source`) and the last line of the content difference.
3. Finds ticket keys in the commit subjects. If you pass `--tickets`, commits whose keys do not intersect that list are "other ticket" commits.
4. Gives a verdict in a fixed order.

```mermaid
flowchart TD
  A[Fetch and list both sides] --> B{Target has commits the source lacks}
  B -->|yes| BL[BLOCKED]
  B -->|no| C{Source has commits the target lacks}
  C -->|no| N[NOTHING]
  C -->|yes| D{Commits of tickets not on the list}
  D -->|yes| R[REVIEW]
  D -->|no| S[SAFE]
```

| Verdict | Meaning | Exit code | Action in the bug-fix procedure |
|---|---|---|---|
| BLOCKED | The target has commits the source lacks | 1 | No rebase and fast-forward. Review the difference with the owner, or merge without fast-forward knowing the histories stay different. Create the pull request only if the user asks |
| NOTHING | The target already contains the source | 1 | Nothing to promote; go on to the config push |
| REVIEW | Fast-forward is possible, but commits of other tickets come along | 0 | List them and ask the user to accept or wait |
| SAFE | The target is an ancestor of the source and every commit belongs to the listed tickets | 0 | Offer a pull request with "Rebase and fast-forward" |

The order matters: BLOCKED is tested before NOTHING, NOTHING before REVIEW. The ticket test only runs if you pass tickets. The description written by `--write-description` is cut to 4000 characters (the limit of the pull request field) and lists at most 40 promoted commits.

Why can uat be ahead of develop? At the time of writing the workspace overview noted that uat can hold commits that develop lacks and that a back-merge decision was open; run the check for the current state. In general git terms, a merge style that rewrites commits also leaves copies with new hashes; if such a copy exists on one branch only, the next check sees it as a commit only on the target. We do not assert the current state of the branches here; run the check.

## Freeze rule and back-merge

While a develop to uat pull request or a back-merge request is open, no other pull request completes into develop or uat (the bug-fix agent's rule). The release agent adds main: from the first pull request until verification, no other pull request completes into develop, uat or main. After a completed promotion, `git rev-parse origin/develop origin/uat` must show the same hash, otherwise stop. For production, the release agent says: if main has commits that uat lacks, the pull request uat to main uses a merge without fast-forward, never a squash; afterwards main is merged back into uat and develop, by the user.

A repository hazard: tracked files with a literal `*` in the name (the wildcard feature configs) can make a rebase fail with a false "would be overwritten" message (Case AR). Use a merge when the diffs do not overlap.

## Key takeaways

1. Each environment has its own tables, login and branch; the environment is chosen by the login, never by a script argument.
2. Promote develop to uat only after `uat_promote_check.py`: BLOCKED, NOTHING, REVIEW, SAFE, tested in that order.
3. Config parity is checked by read-only scripts that a person must run; nothing runs them for you.
4. Production is read-only for the assistant by rule; the role itself was not verified here.
5. Freeze the target branches while a promotion or release is open, and compare the two heads afterwards.

---

Related: [[3. The Config Layers and What Each One Needs]] | [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix E: Environment and Approval Rules]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[3. The Config Layers and What Each One Needs]] | [[Home]] | Next: [[5. The Release Workflow: Gates from Scope to Close]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. The Release Workflow: Gates from Scope to Close

# 5. The Release Workflow: Gates from Scope to Close

Navigation: Previous: [[4. The Three Environments and the Promotion Path]] | [[Home]] | Next: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]]

---

**Time:** 6 minutes.
**Say this:** "A production release is eight gates, G0 to G7. Each gate has exit evidence written in a release record, and a gate is passed only when its rows are filled. The user, not the assistant, decides release or no release, and runs every production write. The rules here are the release agent's rules; the scripts behind them are a local kit that this series did not read."

## The gates

| Gate | Question it answers | Exit evidence |
|---|---|---|
| G0 Intake and git state | Which release, which tickets, are the health checks green? | Release folder and record opened; health checks recorded; the four-line reply (scope, gates, decisions, approvals) |
| G1 Scope and readiness (read-only) | Which commits go to production and which ticket owns each? | Scope matrix complete; every commit mapped or decided; merge type chosen; config push scope decided |
| G2 UAT regression gate | Does the newest frozen dataset still pass on UAT, and does every BU-reported case pass 3 of 3? | Dataset pins; run inventory with distinct job ids; component cross-check rows or "not checked"; production baseline taken before the code deploy |
| G3 Findings | A BU ticket is still wrong: why, and what do we do? | A finding and a decision for every field that is not 3 of 3 |
| G4 Reports and go/no-go | What does the evidence say, and does the user release? | Report approved as final by the user; go or no-go in the decision log |
| G5 Deployment | Are code and config live, and equal to what we planned? | Pull request merged and verified; code deployed; backup pinned and hashed; dry run reviewed; push by the user; verify passed for the pinned commit |
| G6 Post-deployment | Did production behave like UAT, and do we roll back? | Post run complete; verdict recorded and decided by the user |
| G7 Closeout | What do we keep and merge back? | Back-merge requests; lessons recorded; health checks run again |

```mermaid
flowchart LR
  G0[G0 Intake] --> G1[G1 Scope]
  G1 --> G2[G2 UAT regression]
  G2 --> G3[G3 Findings]
  G3 --> G4{G4 Go or no-go}
  G4 -->|no-go| X[Stop or delay]
  G4 -->|go| G5[G5 Deploy: code first, then config]
  G5 --> G6{G6 Post run}
  G6 -->|pass| G7[G7 Close]
  G6 -->|trigger| RB[Rollback decision by the user]
  RB --> G7
```

## The principles that override habit

The release agent opens with seven principles, learned in a real release.
1. Report only what the evidence shows: counts, run ids and dates, not adjectives. An unexplained failure is "not identified". Words banned without proof: accident, flaky, model drift, not our fault, proven, verified, no regression.
2. The user decides: release or not, accepting a finding, delaying a ticket.
3. Measure before you blame the product: the wrong score may come from the scorer, the ground-truth version, the scope or the file key.
4. Production writes belong to the user.
5. Customer data stays local.
6. Never edit a script while it runs, and never overwrite another tool's evidence.
7. Do not infer a result from another result; a row not checked says "not checked".

## The artifacts

One folder per release, local and git-ignored (only the templates are tracked), with subfolders for intake, pre-deployment evidence, reports, deployment, post-deployment and closeout, plus the release's own copy of the script kit. Raw results and backups live outside the repository. The release record is the state file; there is no tracked tool that validates it yet, and the agent lists such a tool as planned, not built.

## The regression gate

- **Dataset identity.** Use the newest frozen dataset version of each affected form, never a draft and never "the newest at that moment". Pin version, ground-truth hash and counts in the record. Case AP: a release copy of the ground truth lacked fields added later, so correct output was scored wrong. The snapshot runner stops in that case unless the user accepts the older ground truth.
- **Scoring.** The policy scorer decides. The endpoint returns list fields as lists of strings while ground truth holds text; the scorer splits both sides. Case AQ: several tickets looked wrong in UAT only because of list shape. The kit's own cell comparison is for production versus UAT differences and is not mixed into the same table.
- **Runs.** The full release set once on UAT. Every BU-reported case of the sprint three times, each repeat a separate run id with its own job ids. A resumed run reuses saved results, creates no new jobs and counts as zero repeats. Pass rule: every confirmed field correct 3 of 3; 2 of 3 is a finding.
- **Baseline.** The same documents are sent to production before the code deploy, with the same scoring. A baseline taken after the deploy is not a baseline: its run time must be before "code deployed".

## Findings: a BU ticket that is still wrong

In order, and never "re-run until green": scoring artifact? Repeat (stable-wrong, stable-correct, unstable). Parity: same image hash, config equal to git, trace of a failing job against the real UAT job. Production baseline of that document with at least 3 runs. Local reproduction only if approved. Then a written finding and options: accept and keep open, block the ticket or release, test a change in DEV first, delay.

Case C: a BU regression case scored zero fields because the form's policy skipped them. A pass on zero fields proves nothing, so the procedure checks the number of fields evaluated. Case AO: a closed ticket that had passed UAT later failed again in repeated runs; image, config and input matched, and the cause was not identified at the time of writing. The release agent's answer is a rule, not a cause: prove parity before assigning responsibility (release scenario R09).

## Post-deployment comparison (G6)

After the push and the verify, the same documents go to production with the label `post`. Per document and field, cells are compared on the pinned ground truth. UAT cells are classed stable-correct (3 of 3), stable-wrong (0 of 3) or unstable. Then:

- `d_AA`: the largest pairwise disagreement between the UAT repeats, per form.
- `d_PU`: the mean disagreement between production post and the UAT runs.
- PASS when all three hold: (1) `d_PU <= d_AA + max(1 percentage point, 2 cells)`; (2) no BU-confirmed field moves from stable-correct to wrong; (3) stable-correct to wrong flips do not exceed `ceil(d_AA x number of stable cells)`.
- A confirmed-field flip: send that document twice more to production before any rollback talk.

The agent text does not define the unit of `d`. Clause (3) multiplies it by a cell count, so we read `d` as a fraction of compared cells; the kit script was not read. ILLUSTRATIVE example, form A: 400 cells compared. UAT repeats disagree in at most 6 cells: `d_AA` = 1.5 percent. Production post disagrees with UAT in 9 cells on average: `d_PU` = 2.25 percent. The allowance is 1.5 + max(1.0, 0.5) = 2.5 percent, so (1) holds. With about 390 of the 400 cells counted as stable (when UAT repeats disagree in 6 cells, at most 9 cells can be unstable), (3) allows ceil(0.015 x 390) = 6 flips. "Stable cells" is not defined in the agent text either; here it means cells that do not change between repeats, whether right or wrong.

Honest limits, stated in the agent file and accepted by the user in a past release: the noise band comes only from the BU-case repeats; the rest of the set runs once on UAT. A production-versus-UAT difference on a document without repeats is written "cannot tell run-to-run variation from a change"; it is neither regression nor pass. Our own reading: because the band uses a maximum and the comparison a mean, the rule is lenient by construction. A decision whether to require repeats of a fixed subset is open.

## Verdict words: two documents

| Where | Words |
|---|---|
| The release agent, G6 (post-deployment verdict) | PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED |
| `release_scenarios.md` (verdicts in reports) | PASS, BLOCKED, FINDING (accepted), FINDING (open), ROLLED_BACK |

They overlap but are not the same. Say which document you follow in the report. In both, the report ends with one verdict and the approver's name, and a smoke test, a single document or a local run is never claimed as approval.

## Jira and the user's approvals

Status moves are the user's decisions, one step at a time, in the fixed sequence of the workflow (REQUIREMENT DONE, In Progress, Dev Test, Dev Done). What happens to Jira after production is a team rule: the agent asks. The user also approves the run plan and its cost, each production document send, the pull request and its merge type, the code deploy, the config push and any restore.

## Key takeaways

1. Eight gates; a gate is passed only when its exit rows are filled in the release record.
2. The user decides release or not and runs every production write; the assistant prepares and verifies.
3. Pin the newest frozen dataset, take the production baseline before the code deploy, and repeat every BU case 3 times as separate runs.
4. PASS needs the post-versus-UAT disagreement within the UAT noise band plus no confirmed field flipping to wrong; the noise band is known only from repeats.
5. Report counts and run ids; "not checked" and "not identified" are acceptable entries, adjectives are not.

---

Related: [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix D: Release Gate Catalogue]] | [[Appendix E: Environment and Approval Rules]]

Navigation: Previous: [[4. The Three Environments and the Promotion Path]] | [[Home]] | Next: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Pushing Config Safely: Backup, Dry-Run, Read-Back

# 6. Pushing Config Safely: Backup, Dry-Run, Read-Back

Navigation: Previous: [[5. The Release Workflow: Gates from Scope to Close]] | [[Home]] | Next: [[7. Rollback and Its Honest Limits]]

---

**Time:** 8 minutes.
**Say this:** "The two push scripts are plain upserts. They do not take a backup, do not read back, do not check the branch, do not know which environment they hit and stamp every item with the same version. All safety comes from the procedure around them: backup, dry run, push from a clean checkout, read back, real job. If you remember one sentence: the script prints 'Uploaded', and that sentence proves nothing."

## What the init scripts do and do not do

We read both scripts in the service repository (`init_dynamodb.py` and `init_feature_config.py`) at the time of writing.

| Question | `init_dynamodb.py` (profile) | `init_feature_config.py` (feature configs) |
|---|---|---|
| What does it write? | One item per run: the profile file named by `--profile-id` | One item per file under the country and form folders, or all of them |
| How does it write? | A put of the whole item (upsert) | A put of the whole item (upsert) |
| Scope option | `--profile-id` (one profile). A default profile id exists in the script, so omit it only on purpose | `--filter <country>#<doc_type>` (an exact folder name). Without it every country and form in the folder is uploaded |
| Dry run | `--dry-run`: prints each put with a 120 character payload preview, writes nothing | `--dry-run`: the same idea, with a shorter preview |
| Default without `--dry-run` | Real write | Real write |
| Other options | `--table-name`, `--region`, `--config-root`, `--create-table` | The same four |
| Item attributes | `enabled` always true; `version` always the text "1.0"; floats stored as decimals | The same |
| Environment argument | None. The credentials and the default table names decide the target | None |
| Backup before writing | No | No |
| Read-back after writing | No | No |
| Delete of stale items | No (no delete call exists in the scripts) | No |
| Check of git branch, commit or clean tree | No | No |
| Reminder | Prints a reminder that feature configs are a separate table and script | None |

Consequences in plain words: the target is whatever login is active; the content is whatever the checkout in your hands holds; a mistake in either is accepted silently; and the "version" cannot tell you which commit produced an item. The scripts create the connection with the default credential chain, so the exported login (or the default one) is the only environment selector.

A note on filters, because they are easy to mix up: the push filter is an exact folder name (`jp#some_form`), while the backup filter (below) is a substring that must appear anywhere in an item's JSON. Use the same words, then check the item counts both print.

## The procedure that compensates

This is the procedure of the bug-fix agent for DEV and UAT, and the release agent for production, with our additions marked guidance.

| Step | Action | Evidence kept |
|---|---|---|
| 0 | Answer the three questions of page 2 in writing: source commit, current state, way back | The case or release record |
| 1 | Make sure the code the config needs is already live in that environment | Deploy time, and both releases (API and worker) on the same build |
| 2 | Take a clean checkout of the merged branch: `origin/develop` for DEV, `origin/uat` for UAT, the pinned commit for production. Never a feature branch or a ticket worktree | The commit id of the checkout |
| 3 | Check nobody else is pushing to that environment; if another session is, wait and ask | A note in the record |
| 4 | Back up the affected items immediately before the push (`config_snapshot.py backup`) | The backup folder and its item counts |
| 5 | Dry run of the profile push, then of the feature-config push | The dry-run output, read for the right keys and the right count |
| 6 | The push, one ticket at a time, with approval | The command and its output |
| 7 | Read back: backup again with another label, and `diff` the two folders | A diff that lists only the expected keys |
| 8 | Compare with git: `check_dynamodb.py --compare-local` for a profile, `compare_deployed_config.py` for feature configs | Exit codes 0 |
| 9 | One real job on that environment, job id recorded | The job id |
| 10 | Sync the mirror and project copies from the merged branch | The checker output |

Production adds the release kit: a backup pinned once, a dry run that pins the config commit, a push run by the user with a typed confirmation word, and a verify step that must print `VERIFY PASSED`. Those scripts are local to each release and were not read for this series; the behaviour above is the release agent's description of them.

## The backup and the read-back in detail

`config_snapshot.py backup --env <dev|uat|prod> --ticket <id> --filter <text> --label <word>`:
- scans both config tables of the environment named in the project's profile file (the profile table and the feature-config table);
- keeps the items whose canonical JSON contains the filter text, for example a profile id or `<country>#<form>`;
- writes one file per table into a folder named from the label, the environment and a timestamp, under the case's evidence folder;
- prints only the item counts and file paths; it reads, never writes to the cloud.

`config_snapshot.py diff <left> <right>` compares two backup folders by item key and prints three lists: only in the left, only in the right, and changed. It never prints values. It exits 0 when all three are empty and 1 otherwise.

Three habits follow from this behaviour (guidance):
1. **Read the counts.** A backup of a brand new form returns zero items; that is correct, and it also tells you that nothing in the backup can restore that form's state (page 7).
2. **Diff before and after.** A read-back diff that shows exactly the keys you meant to change is proof. A diff that shows other keys means someone else wrote in between, or your filter was wider than you intended.
3. **Do not diff against nothing.** A diff of two empty folders exits 0 and proves nothing; check the counts first.

`check_dynamodb.py --compare-local` checks a profile item: it exists, the key matches the profile id, `enabled` is true, the version is not empty, the payload is not empty and is a dictionary or valid JSON, and then compares with the local file and names the first differing top-level keys. It covers profiles only. It has no argument for the cloud login; the exported login decides. `compare_deployed_config.py --profile <login> --country <c> --doc-type <d> [--git-ref <ref>]` covers the feature configs of one form and every profile they reference. Without `--git-ref` it reads the working tree, uncommitted edits included.

## The sequence

```mermaid
sequenceDiagram
  participant U as User or assistant with approval
  participant C as Clean checkout of the merged branch
  participant S as Snapshot script
  participant I as Init scripts
  participant E as Environment tables
  U->>C: update and check the commit id
  U->>S: backup before (filter, label)
  S->>E: scan, read only
  S-->>U: counts and backup folder
  U->>I: dry run (profile, then feature configs)
  I-->>U: lines "would put", nothing written
  U->>I: real push, one ticket
  I->>E: put whole items
  U->>S: backup after (new label)
  S->>E: scan, read only
  U->>S: diff before and after
  S-->>U: only the expected keys
  U->>E: one real job, record the job id
```

## Cases

**Case AJ: pushed, printed success, first job failed.** Only the profile script ran. Nothing in the script output said the new form was unusable. The read-back of the profile table looked perfect. Only a real job exposed the missing feature config. What would have caught it: a checklist line "both tables", and the real job in step 9.

**Case AK: a flag changed under live code.** A feature branch pushed to shared DEV changed one post-processing flag. With a before and after backup the diff would have listed the changed profile key at once. What would have caught it: step 2 (clean checkout) and step 7 (the diff of the whole payload).

**Case AN: the test suite that was not a test.** A full test suite run in a shell that had a cloud login exported made 69 tests reach the real service and fail; with the login unset the same test file had 0 failures. The lesson for pushes is the mirror image: the exported login steers every script in that shell, so set it inline per command and unset it before tests (page 8).

## What the procedure still does not give you

- No atomicity: a push of several items can stop halfway, and a half-pushed state is real.
- No lock: a second person can write between your backup and your push; the diff may show their change as yours.
- No detection of a hand edit made after your read-back.
- No proof that the running service has picked the value up; only a real job (and, for services that cache settings, the runtime log) proves that.
- Step 4 is a scan of the whole table. We did not measure its duration; do not promise it will be quick.

## Key takeaways

1. The init scripts are upserts without backup, read-back, branch check, environment argument or real version; the login and the checkout are the only guards.
2. Take a backup immediately before the push and a second one after; the diff of the two is the proof.
3. Push from a clean checkout of the merged branch, one ticket at a time, profile and feature configs both.
4. Printed success is not evidence; a real job on that environment is.
5. Know the limits: no lock, no atomicity, no hand-edit detection.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[7. Rollback and Its Honest Limits]] | [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[5. The Release Workflow: Gates from Scope to Close]] | [[Home]] | Next: [[7. Rollback and Its Honest Limits]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Rollback and Its Honest Limits

# 7. Rollback and Its Honest Limits

Navigation: Previous: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Home]] | Next: [[8. Case Studies: Surprises We Met on the Way to Production]]

---

**Time:** 8 minutes.
**Say this:** "Rollback here is a manual procedure that depends on a backup somebody took before the push. It is not automatic, it has not been rehearsed as far as the repository shows, and we do not know how long it takes. There is also a question we cannot answer from the repository: does a restore remove what the push created? Say that out loud before a release, not during an incident."

## What exists

| Rollback of | What the repository describes | Who acts |
|---|---|---|
| Config in DEV or UAT | Restore the items backed up into the case evidence just before the push, or revert in git and redeploy (the bug-fix agent's words). The lessons file adds: take the git version again (`git checkout origin/main -- <profile path>`) and push it | The assistant with approval, or the user |
| Config in production | The user runs the restore script of the release kit after a dry run, with a typed confirmation word; then reads back, re-runs the verify, and runs the same documents with the label `rollback` | The user only; a hook denies the agent |
| Code | Redeploy the previous production image in the deploy tool, then re-verify that the config still fits that image; do not assume | The user |
| A ticket in the release | A fix already in uat that must go needs a revert pull request and a new UAT cycle (finding option B) | The user decides |

The restore script, the verify script and the typed words belong to the release kit, which is local to each release and which this series did not read. Everything about their behaviour is the release agent's description.

## What does not exist

| Idea | Status |
|---|---|
| Automatic rollback | Not built |
| A `--rollback-to-git-version` option, a metadata block with a commit id, draft and active status, a version table, an export before every push | Planned in July, not built; the init scripts have none of these options |
| A real item version | No; every item carries the same constant text |
| A delete helper | No script deletes items; the lessons file says to use the raw cloud command line for old keys |
| Point-in-time recovery | Considered and noted as whole-table only; not part of the procedure |
| A rollback drill | The release agent says to test both deploy orders and the rollback path "if time allows", otherwise record "not tested". We found no record that it was done |
| Config tooling that diffs a release against the pinned production backup and pushes only changed in-scope items | Listed as a planned improvement |

## A question we cannot answer: what does a restore leave behind?

The init scripts only put items. A backup holds the items that existed, matching the filter, at backup time. Two cases follow from that, as a hypothesis (we did not test the restore script; its header was read, see below):

| Situation | A restore that only puts the backed-up items would... |
|---|---|
| An existing item was changed by the push | Put the old content back. This works |
| The push created a new item (a new form's feature configs, a new profile) | Leave the new item in place, because it is not in the backup and nothing deletes it |

If the second row is true, rolling back a new form leaves the new form live and half-reverted. A rollback plan for a release that adds items must therefore name the items to delete by hand, who deletes them, and how that is proved (a read-back that lists the key as absent). Ask DevOps this week how the kit's restore treats items that are not in the backup; the answer decides your plan. Case AJ shows the situation: a first push of a new form creates items, and a backup of that form taken before the push would be empty. The kit's own script header (read by a reviewer, not tested) says items that did not exist at backup time are not deleted; treat as documented, not proven.

## Why the backup is pinned and taken once

The release agent pins the production backup once. A second backup, taken after a partial push, would hold a half-pushed state and a restore from it would restore the damage. Replacing a pinned backup needs an explicit option and the user's decision. For DEV and UAT, the habit is a backup labelled `before` immediately before each push, one ticket at a time, so each restore point is one ticket wide. Two tickets pushed between two backups share a restore point and cannot be undone separately.

## When to roll back: decision criteria

The release agent's triggers (any one): the verify step failed; a regression against the baseline on a confirmed field; a new error pattern; failed jobs. The decision is the user's, and the agent fills a rollback record if a rollback was considered or done. Before the discussion starts, the rules ask for two things: a confirmed-field flip is checked by sending that document twice more to production, and production is compared with UAT only inside the noise band of page 5.

```mermaid
flowchart TD
  T[Trigger seen] --> V{Verify failed or failed jobs?}
  V -->|yes| D[User decides: config, code or both]
  V -->|no| F{Confirmed field flipped to wrong?}
  F -->|yes| R2[Send that document twice more to production]
  R2 --> F2{Still wrong?}
  F2 -->|yes| D
  F2 -->|no| K[Record as noise, keep monitoring]
  F -->|no| E{New error pattern?}
  E -->|yes| D
  E -->|no| K
  D --> C{Scope}
  C -->|config| RC[Restore pinned backup, dry run first]
  C -->|code| RD[Redeploy previous image, re-check config fit]
  C -->|both| RB[Config and code, then re-verify]
  RC --> RV[Read back, verify, run same documents with label rollback]
  RD --> RV
  RB --> RV
```

## How long does a rollback take?

We do not know. No document or record we read states a time to roll back. The steps are known (user login, dry run, restore, read back, verify, a run of the documents), but the run of the documents sends real production jobs and its duration was not recorded; a code rollback depends on the length of the deploy pipeline. Do not quote a number to a director. Measure it in a rehearsal.

## Rehearsal advice (guidance)

1. Rehearse in UAT with a harmless ticket: backup, change, read back, restore, read back again. Time each step.
2. Include an item that the push creates, and check whether the restore leaves it behind. This answers the question above.
3. Test both orders on a local copy: old code with new config, new code with old config. This is the agent's own suggestion for G5.
4. Keep the release record's rollback plan in the pull request description; the description has room for a rollback line.
5. Write down who can run the production restore, who approves, and what to do if that person is unreachable.

## Communication during a rollback (guidance)

| Who | What to tell them | What to leave out |
|---|---|---|
| Director | Trigger, scope (config, code or both), who decided, the state now | Adjectives, guesses about cause |
| BU and PM | Which tickets are affected, which environment, what to retest | Document values |
| DevOps | The backup folder and its hash, the pinned commit, the dry-run summary | Anything not recorded |
| Jira | A calm factual comment per ticket after approval, one status step at a time | Values, blame |

Record the rollback in the rollback record: trigger, who decided and when, scope, backup folder and hash, dry run, restore result, re-verify result, the post-rollback check, follow-up owner.

## Cases

**Case AK: the near-miss that was patched by hand.** The changed flag in shared DEV was patched back by a one-off script on two items. It worked because someone knew exactly which items. A backup taken right before the push would have made it a restore.

**Case AO: nothing to roll back to.** A closed ticket that passed UAT failed in later repeated runs while image, config and input matched. A rollback would not have helped: there was no changed config to undo. The rule: prove parity first (page 5); rolling back without a cause only hides the cause.

## Key takeaways

1. Rollback is manual: restore a pinned backup (config), redeploy the previous image (code), by the user in production.
2. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist.
3. We do not know whether a restore removes items the push created; plan the manual delete for new forms.
4. The decision is the user's, on named triggers; time to roll back is unknown until you measure it.
5. Rehearse once in UAT, including an item the push creates, before you need it.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix A: Templates]]

Navigation: Previous: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Home]] | Next: [[8. Case Studies: Surprises We Met on the Way to Production]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Surprises We Met on the Way to Production

# 8. Case Studies: Surprises We Met on the Way to Production

Navigation: Previous: [[7. Rollback and Its Honest Limits]] | [[Home]] | Next: [[9. Live Demo: The Release Gate Demo Repo]]

---

**Time:** 10 minutes. Tell three or four cases in full (AJ, AK, AL and AN make a good set) and point to the index for the rest.
**Say this:** "Every case here has the same shape: something we believed about an environment was not true, and nothing in the process made the difference visible. For each one I give the symptom, the cause, the fix and the rule, and then the control that would have caught it. None of them needed a clever tool; they needed one recorded check."

Cases are told by letter, without tickets, hosts or values. Facts come from the repository and its notes at the time of writing; where a case ends with an unknown, it says so.

## Case AJ: one form, two tables

- **Symptom.** A new form was pushed to DEV. The first real job failed with "feature config not found" although the profile loaded.
- **Cause.** Only the profile script was run. Feature configs live in a separate table with a separate script. The form had been reported as ready before a job ran.
- **Fix.** The two missing feature-config items were pushed and read back. The profile script now prints a reminder, and the deployment checklist has a line for it.
- **Rule.** A form is pushed only after both scripts; check that the form's folder under the feature configs exists before calling it ready.
- **What would have caught it.** Step 9 of page 6 (a real job) or a backup count for the second table.

## Case AK: the branch pushed before its code

- **Symptom (risk).** The question "do we need to roll back the database?" after a feature branch was pushed to the shared DEV table.
- **Cause.** The branch held new keys and a changed flag; the deployed code was older.
- **Finding.** The new keys were inert on the older code. One changed post-processing flag for a default profile was not: it would have changed live behaviour. Two items were patched back by a one-off script.
- **Rule.** Compare the full payload against develop, not only the new keys; never push from a feature branch or a ticket worktree; push after the code is live, from a clean checkout of the merged branch.
- **What would have caught it.** A backup immediately before the push and a diff after it; the clean-checkout rule.

## Case AL: the number that failed only on the real database

- **Symptom.** A post-processing rule crashed with an invalid-format error, only when the profile came from the database.
- **Cause.** The database returns numbers as decimals. Local JSON files and hand-built test data hold plain numbers, so every test passed.
- **Fix at the time.** A narrow cast in the one rule. The owner declined a conversion in the shared store because of its reach across all forms.
- **Today.** On current develop the read code of both stores converts decimals to plain numbers, and the check script has a conversion and a test (verified in the code at the time of writing). The lessons file still tells the older story: see Case AT.
- **Rule.** Run the local smoke against the database copy at least once before calling a new form tested, and test with a decimal-bearing fake.
- **What would have caught it.** A test on the real path.

## Case AM: copied values in deployment files

- **Symptom.** A static audit of the DEV and UAT deployment files returned "blocked".
- **Cause.** Values copied between environments: a UAT service pointed at the DEV message broker, and another lacked an explicit secret id.
- **Fix.** The files were corrected, according to the notes; we did not re-audit them for this series.
- **Open.** The audit's runtime evidence (image digest, pod environment, connectivity) was marked pending, so we cannot say the cluster matches the files.
- **Rule.** Audit the deployment files with a structured script, then collect runtime evidence before UAT is called ready. No automatic pipeline step runs the script; a person does.
- **What would have caught it.** A parity audit before the first UAT deploy.

## Case AN: the test run that hit the real service

- **Symptom.** A full test suite of the service failed with 69 failures in confidence and profile-router tests.
- **Cause.** The shell that ran it had a cloud login exported. The application's start-up code then called the real settings service, secrets and database instead of the test doubles.
- **Fix.** Unset the login before the tests: 0 failures. An older mirror image existed: tests failing when no credentials were present.
- **Rule.** Set the login inline for the one command that needs it, never export it for a session, and unset it before the suite.
- **Why it belongs in a release chapter.** The same exported login steers the init scripts (page 6): it decides which environment a push lands in.
- **What would have caught it.** A habit, or a test fixture that refuses to run with a login present.

## Case AO: passed UAT, failed again, cause unknown

- **Symptom.** A ticket closed after passing UAT failed again in later repeated runs.
- **Checked.** The image hash was the same, the deployed config matched git and the input matched.
- **Cause.** Not identified at the time of writing.
- **What changed in the process.** A rule to repeat BU cases three times as separate runs, a parity proof before any blame, and release scenario R09. The report wording is "not identified", not "flaky".
- **Rule.** Prove parity (hash, config, trace) before assigning responsibility; an unexplained failure stays unexplained in the record.

## Case AP: the release copy of the ground truth was older

- **Symptom.** Correct output was scored wrong for a field.
- **Cause.** The release's copy of the ground truth lacked fields added to the frozen dataset later, so the cell was blank on the answer side.
- **Fix.** Pin the newest frozen version by its lineage, with its hash and counts. The snapshot runner stops when a newer frozen version exists unless the user accepts the older one with an explicit option.
- **Rule.** Never choose a dataset by name or date; stale pins are searched for after each new frozen version.

## Case AQ: lists scored as text

- **Symptom.** Several tickets looked wrong in UAT.
- **Cause.** The endpoint returns list fields as lists of strings; the comparison treated them as one text.
- **Fix.** The policy scorer splits both sides. The release kit's own cell comparison is not mixed into the same table.
- **Rule.** First question for a wrong cell: is it a scoring artifact? Never mix counts from two scorers.

## Case AR: the false rebase error

- **Symptom.** A rebase failed with "would be overwritten" on a clean tree, repeatedly.
- **Cause.** Tracked files with a literal `*` in the name (the wildcard feature configs) trip the rebase.
- **Fix.** A merge when the diffs do not overlap.
- **Rule.** Do not retry a deterministic failure; remember it when choosing how a promotion is completed (page 4).

## Case AS: schema ahead of data

- **Symptom.** The result schema showed a field; the stored data held null for it.
- **Cause.** The API and the worker are separate deploy releases of one repository and were rolled independently; one was behind. A branch could also have been deployed by hand.
- **Diagnosis order.** The job trace, then the stored result, then the image history.
- **Fix needed:** redeploy both releases from one image.
- **Rule.** Record "code deployed (API and worker)" as a gate and compare both builds before blaming code or config.

## Case AT: the notes that were older than the code

- **Symptom.** While preparing this series, three sentences in the notes did not match the code. The lessons file says the check script crashes on decimals and that the owner declined the shared-store fix; the code today has both a conversion in the check script and one in the stores. The release agent says two tools support only DEV and UAT; both scripts accept `prod` as an environment choice.
- **Cause.** Notes are written at one date; code moves. The agent's planned-improvement list also still lists a production section of the profile file, which now exists.
- **Fix.** Report the discrepancies to the owners; here, say "at the time of writing".
- **Rule.** When a note and a script disagree, the script wins, and the note gets a ticket. Do not repeat a stale sentence on a slide. Whether the production login really works with those scripts was not tested.

## Cases told elsewhere

Case B (a fix that passed its own document and failed the full release set) is told on page 1 and Case C (a policy that skipped every field) on page 5. Case Q (a setting read once per warm container) is on page 3.

## A pattern without a letter

Several merged config changes have waited for a production push window. We cannot quote the current number: the state changes daily and is not recorded in this series. The pattern matters because "merged" and "deployed" are different words (page 1), because a waiting change can be pushed with a stale checkout, and because a wait lengthens the gap between UAT evidence and production. Guidance: keep a dated list of merged and not pushed changes per environment, and re-check the date of the evidence before the push.

## Case index

| Case | One-line story | Lesson | Pages |
|---|---|---|---|
| AJ | New form pushed with the profile script only; first job failed on a missing feature config | A form needs both tables; test with a real job | 1, 3, 6, 7, 8, 9, 10 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | Push only from a clean checkout of the merged branch; back up and diff | 1, 2, 3, 6, 7, 8, 9, 10 |
| AL | Decimal numbers crashed a rule only on the real database path | Test the real path; read the code, not an old note | 1, 8, 9, 10 |
| AM | A UAT service pointed at the DEV broker and lacked a secret id (copied values) | Audit deployment files, then gather runtime evidence | 4, 8 |
| AN | Test suite with an exported cloud login hit the real service (69 failures) | Set the login inline per command; unset before tests | 6, 8, 10 |
| AO | A ticket that passed UAT failed again in repeats; image, config and input matched; cause unknown | Prove parity first; write "not identified" | 5, 7, 8 |
| AP | The release copy of the ground truth lacked later fields; correct output scored wrong | Pin the newest frozen version with its hash | 5, 8, 10 |
| AQ | List fields returned as lists but scored as text | Rule out a scoring artifact first | 5, 8, 10 |
| AR | Rebase failed falsely on tracked files with a literal `*` in the name | Merge, do not retry | 4, 8 |
| AS | API and worker on different builds; schema showed a field, data held null | Record both builds before blaming code or config | 1, 8 |
| AT | Notes (lessons, agent file) disagreed with the current code | The script wins; file a documentation bug | 8, 10 |
| B | A fix passed its document 3 of 3, but 7 of 13 release documents got worse | The gate is the full set against a baseline | 1, 8, 10 |
| C | A BU regression case scored zero fields because the policy skipped them | A pass on zero fields proves nothing | 5, 8 |
| Q | A settings change on another service was read once per warm container | Verify the effective value in the runtime log | 3, 8 |

## What the cases share

| Control | Cases it would have caught |
|---|---|
| Both tables pushed and read back | AJ |
| Clean checkout of the merged branch; backup and diff | AK |
| A test on the real path | AL, AN |
| Parity audit with runtime evidence | AM, AO, AS |
| Pinned frozen dataset and policy scorer | AP, AQ, B, C |
| Check the notes against the code | AT |

## Key takeaways

1. Most surprises are an unrecorded difference between what git says and what an environment holds or runs.
2. A form needs both pushes, a real job, and a clean checkout of the merged branch.
3. Test the real path: the database, the real login and the real deploy order behave differently from local files.
4. Rule out scoring and dataset artifacts before blaming the product (Cases AP, AQ).
5. When the cause is unknown, write "not identified" and keep the parity proof; do not call it flaky.

---

Related: [[1. Why Config Changes Hurt More Than Code Changes]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Rollback and Its Honest Limits]] | [[Home]] | Next: [[9. Live Demo: The Release Gate Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Release Gate Demo Repo

# 9. Live Demo: The Release Gate Demo Repo

Navigation: Previous: [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (2 minutes in the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and three invented environments. I will promote a change, push it with the plain script and watch the job fail, push it again with a wrapper that refuses to start until the checks pass, roll it back and see what the rollback leaves behind, and finish with the regression gate. Nothing here is real data and every number is invented. The lesson is in the shape of each result and in the exit code, not in the numbers."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every store, commit, ticket letter and number is invented.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, and `python3 -B tools/capture_expected.py --check` printed PASS, so the shipped `EXPECTED_OUTPUT.md` equals what the commands print. The 106 tests passed (`Ran 106 tests ... OK`). Where this page trims an output, it says so with a "[... trimmed ...]" line; no number is changed. The ticket letters (`TKT-A` and so on) are invented and are not the case letters of page 8. Layout and mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from a script or an agent file that we read (the promotion check, the push scripts, the backup and diff script, the gate rule of the release agent).
- **Series guidance**: the procedure of page 6 and the rollback hypothesis of page 7.
- **Demo choice**: the safe wrapper, the restore tool, the fault injections, the job rules and every number. They are labelled "SIMULATION" or "DEMO CHOICE" in the tool output itself.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no cloud login, no packages). It has three fake environments (`dev`, `uat`, `prod`) held as JSON files, a tiny git simulation with three branches, and the tools that make the idea of [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] runnable. Everything is deterministic: no timestamps, no random numbers, commit ids derived from the commit content.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/store.py` | A fake environment: whole-item put (upsert), constant version text, no delete method | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/gitsim.py` | Branches `develop`, `uat`, `main` as commit lists; rebased copies, merges, a checkout with uncommitted edits | [[4. The Three Environments and the Promotion Path]] |
| `tools/seed.py` | The invented world: tickets A, B, C, Z, the seven promotion histories, two hand edits | this page |
| `tools/promote_check.py` | The promotion check: SAFE, REVIEW, BLOCKED, NOTHING | [[4. The Three Environments and the Promotion Path]] |
| `tools/push.py` | Init-script-like push: `--profile-id`, `--filter`, `--dry-run`, no safety rails | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/snapshot.py` | Backup and diff of the affected items | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/safe_push.py` | The safe wrapper: nine steps, dry run by default (a demo choice) | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/job.py` | A simulated strict service job, a lenient local run, a simulated code deploy | [[3. The Config Layers and What Each One Needs]] |
| `tools/parity.py` | Drift audit: environment against environment, against git, one profile check | [[4. The Three Environments and the Promotion Path]] |
| `tools/rollback.py` | Restore a backup; report leftovers and stale items (a demo choice) | [[7. Rollback and Its Honest Limits]] |
| `tools/gate.py` | The post-deployment regression gate with the variance threshold | [[5. The Release Workflow: Gates from Scope to Close]] |
| `tools/faults.py` | Seven fault injections, each shown naive versus guarded | [[8. Case Studies: Surprises We Met on the Way to Production]] |
| `tools/run_demo.py` | The single entry point, plus the `walkthrough` | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
release_gate_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 46 commands in 38 moments (plus the 20 steps of the walkthrough), with exit codes
  tools/
    run_demo.py             entry: reset | state | scenarios | promote | git | push | safe-push | snapshot | parity | rollback | job | gate | faults | walkthrough
    common.py  store.py  gitsim.py  seed.py  promote_check.py  push.py  snapshot.py
    safe_push.py  job.py  parity.py  rollback.py  gate.py  faults.py
    check_parity.py         optional: demo verdicts against the REAL uat_promote.assess
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        106 unittest tests
  work/                     created at run time (git-ignored): repo.json, stores/, evidence/
```

```mermaid
flowchart LR
  D[develop: TKT-Z, A, B, C] --> P1{promote_check}
  P1 -->|SAFE: fast-forward| U[uat: TKT-Z, A]
  U --> P2{promote_check}
  P2 -->|SAFE| M[main: TKT-Z]
  U --> SP1[safe_push uat]
  M --> SP2[safe_push prod]
  SP1 --> ST[(stores: dev, uat, prod)]
  SP2 --> ST
  ST --> J[job run]
  ST --> PAR[parity audit]
  ST --> G[gate]
  ST --> RB[rollback]
```

The world after `reset` (SIMULATION): `main` holds TKT-Z only, `uat` holds TKT-Z and TKT-A, `develop` holds TKT-Z, A, B and C. Each environment store follows its own branch. `dev` supports a new code feature (`validator_hints_v2`) that `uat` and `prod` do not run yet. TKT-B adds a new form (`form_c`: one profile item and two feature-config items). TKT-C changes the hints of `form_b` and needs the new code feature. `dev` and `prod` each carry one hand edit that git does not know.

## Setup (1 minute)

Open a wide terminal (150 columns or more; 14 lines of `EXPECTED_OUTPUT.md` are longer than 150 characters, for example the advice sentence of a BLOCKED verdict, and wrap anyway). From the `release_gate_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 106 tests ... OK`, then `PASS` (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Do not edit the demo folder. State lives in `work/` (git-ignored; override with `--work <folder>` or the environment variable `DEMO_WORK`); `python3 -B tools/run_demo.py reset` rebuilds it.

## Moment 1: the whole story in one command (optional, 2 minutes)

```
$ python3 -B tools/run_demo.py walkthrough
WALKTHROUGH (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)

--- 1. Start from a known synthetic world
$ python3 tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
[exit 0] Three environments; prod is behind uat, uat is behind develop.

--- 2. Promotion check develop -> uat
$ python3 tools/run_demo.py promote --tickets TKT-B,TKT-C
develop f3c00ae  ->  uat b0dbc31
commits only on uat: 0 (must be 0)
commits promoted: 2
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
content difference: 4 file(s) changed
VERDICT: SAFE - uat is an ancestor of develop: choose Rebase and fast-forward, no commit is rewritten and no merge commit is added.
[exit 0] SAFE: uat is an ancestor of develop; both commits belong to the listed tickets.

[... trimmed: steps 3 to 17 (complete the promotion, code before config, one ticket at a time to uat, parity, promotion to main, pushes to prod, the gate) ...]

--- 18. Rollback of TKT-B: dry run
$ python3 tools/run_demo.py rollback --login prod --backup evidence/TKT-B/config_before_prod --post evidence/TKT-B/config_after_prod
RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_prod login=prod
  backup holds 0 item(s): 0 would change, 0 already equal
  stale check against the read-back folder: 0 item(s) changed since the push
  leftovers (match the filter, not in the backup; created by the push or by someone else): 3
    leftover: form_c.profile_v1
    leftover: c1#form_c|*#extraction
    leftover: c1#form_c|*#validation
RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves.
[exit 1] Exit 1: the backup is empty; the new form's three items are leftovers.

[... trimmed: step 19 (restore without the manual delete: RESTORED WITH LEFTOVERS) ...]

--- 20. Rollback of TKT-B: manual delete step
$ python3 tools/run_demo.py rollback --login prod --backup evidence/TKT-B/config_before_prod --post evidence/TKT-B/config_after_prod --confirm --delete-leftovers
RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_prod login=prod
  backup holds 0 item(s): 0 would change, 0 already equal
  stale check against the read-back folder: 0 item(s) changed since the push
  leftovers (match the filter, not in the backup; created by the push or by someone else): 3
    leftover: form_c.profile_v1
    leftover: c1#form_c|*#extraction
    leftover: c1#form_c|*#validation
  manual step: removed 3 leftover item(s) with the raw cloud CLI (stand-in)
RESULT: RESTORED CLEAN: every backed-up item equals the backup and no leftover remains (read-back). Re-run the same documents before calling it done.
[exit 0] Clean read-back; this step is not in the init scripts.

WALKTHROUGH COMPLETE
```

Exit code 0. (The walkthrough runs the 20 steps in order; it exits 1 if any step returns a code other than the one it expects.)

Read the story it tells: a promotion is checked before it is completed; code reaches the environment before the config that needs it; each ticket is pushed on its own, with a backup and a read-back; the gate reads production after the push; and a rollback of a new form is not finished until somebody deletes what the push created. The next moments take the same story apart one piece at a time.

**Say:** "Twenty steps, one exit code each. The last three are the ones people forget: a dry run that already reports leftovers, a restore that leaves three items behind, and the manual step that no init script performs."

## Moment 2: the promotion check, four verdicts and why BLOCKED happens

```
$ python3 -B tools/run_demo.py scenarios
Promotion histories (SIMULATION); run: promote --scenario NAME
  safe                   uat is an ancestor of develop; both new commits belong to the expected tickets.
  review                 Fast-forward is possible, but one commit of an unlisted ticket (TKT-E) comes along.
  nothing                uat already holds everything on develop.
  blocked_rebased_copy   uat holds a rebased COPY of TKT-A (same subject and content, new hash): to the check it is a commit only on uat.
  blocked_uat_only       uat holds a commit that exists nowhere else (work of another team).
  merged_no_ff           develop was merged into uat WITH a merge commit: uat now has a commit develop lacks.
  after_back_merge       the same history after uat was merged back into develop: the heads are equal.
```

Exit code 0. Now the case people do not believe until they see it: the content on the two branches is almost the same, and the check still says BLOCKED.

```
$ python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy
scenario blocked_rebased_copy: uat holds a rebased COPY of TKT-A (same subject and content, new hash): to the check it is a commit only on uat.
develop f3c00ae  ->  uat 834bfd4
commits only on uat: 1 (must be 0)
commits promoted: 3
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
  b0dbc31 TKT-A: tune hints of form_a
  [only on uat] 834bfd4 TKT-A: tune hints of form_a
content difference: 4 file(s) changed
VERDICT: BLOCKED - uat has 1 commit(s) that develop lacks. Rebase and fast-forward would rewrite them or diverge again: review the diff with the owner or use Merge (no fast-forward).
```

Exit code 1. `TKT-A` appears twice: once as the original on `develop` (hash `b0dbc31`, listed as "promoted") and once as a copy on `uat` (hash `834bfd4`, listed as "only on uat"). The check compares commit hashes, not subjects or content (`source..target` against `target..source`), so a copy made by a rebase or a squash looks like new work on `uat`. That is the reason page 4 says to promote with a fast-forward only when the verdict is SAFE.

The other histories, each run for this page (the full output of each is in `EXPECTED_OUTPUT.md`):

| Command | What it shows | Verdict | Exit code |
|---|---|---|---|
| `promote --scenario safe` | `uat` is an ancestor of `develop`; two promoted commits, both from listed tickets | SAFE | 0 |
| `promote --scenario review` | A fast-forward is possible, but one commit of an unlisted ticket (`TKT-E`) comes along; marked `[other ticket]` | REVIEW | 0 |
| `promote --scenario nothing` | `uat` already holds `develop` | NOTHING | 1 |
| `promote --scenario blocked_uat_only` | A commit that exists nowhere else (work of another team) | BLOCKED | 1 |
| `promote --scenario merged_no_ff` | `develop` was merged into `uat` with a merge commit; 0 promoted, 1 only on `uat` | BLOCKED | 1 |
| `promote --scenario after_back_merge` | The same history after `uat` was merged back into `develop`; heads equal | NOTHING | 1 |

Exit code 1 for NOTHING looks wrong until you remember what the exit code means: "do not create a pull request". The real script behaves the same (page 4). The order of the tests is the real order: BLOCKED, then NOTHING, then REVIEW, then SAFE. The last row is the way out of BLOCKED after a merge commit: the back-merge makes the heads equal.

**Say:** "BLOCKED does not say the content differs. It says a commit exists on the target that the source does not have. A rebase or a squash produces exactly that, with a new hash."

## Moment 3: the unguarded push, success printed, job fails

First the dry run of the profile push. It prints what it would put and nothing else: no comparison with the live item, no branch, no environment check.

```
$ python3 -B tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
$ python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1 --dry-run
Source      : working tree of the checkout
Login       : uat (SIMULATION: stands for the exported login; the real script prints only a table name)
Profile ID  : form_c.profile_v1

Resolved 1 config item(s) to upload:
  bundled_profile/form_c.profile_v1

[dry-run] PUT  config_type='bundled_profile'  config_key='form_c.profile_v1'
          profile_id='form_c.profile_v1' enabled=True version='1.0'
          payload (51 chars): {"dpi": 300, "hints": "hint set 1", "max_pages": 4}

Done.

Reminder: this script only pushes the BUNDLED PROFILE. Feature configs live in a SEPARATE table
and are pushed by a SEPARATE script.
```

Both commands exit 0. Note the checkout: it is `develop`, and the target login is `uat`. Nothing complains. Then the feature-config script with no `--filter`:

```
$ python3 -B tools/run_demo.py push features --login uat --dry-run
Source      : working tree of the checkout
Login       : uat (SIMULATION: stands for the exported login)

Found 8 feature config(s) to upload:
  pk='c1#form_a'                     sk='*#extraction'
  pk='c1#form_a'                     sk='*#validation'
  pk='c1#form_b'                     sk='*#extraction'
  pk='c1#form_b'                     sk='*#validation'
  pk='c1#form_c'                     sk='*#extraction'
  pk='c1#form_c'                     sk='*#validation'
  pk='c2#form_x'                     sk='*#extraction'
  pk='c2#form_x'                     sk='*#validation'

[... trimmed: the eight "[dry-run] PUT" blocks, one per item, each with a short config preview ...]

Done - 8 item(s) processed.
```

Exit code 0. Eight items for a change that touched one form. Now the real push of the profile only, with a backup before, a backup after and a diff:

```
$ python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label before
profile_table: 0 items matching filter -> evidence/TKT-B/config_before_uat/profile_table.json
feature_table: 0 items matching filter -> evidence/TKT-B/config_before_uat/feature_table.json
$ python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1
Source      : working tree of the checkout
Login       : uat (SIMULATION: stands for the exported login; the real script prints only a table name)
Profile ID  : form_c.profile_v1

Resolved 1 config item(s) to upload:
  bundled_profile/form_c.profile_v1

Uploaded bundled_profile/form_c.profile_v1
Done.

Reminder: this script only pushes the BUNDLED PROFILE. Feature configs live in a SEPARATE table
and are pushed by a SEPARATE script.
$ python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label after
profile_table: 1 items matching filter -> evidence/TKT-B/config_after_uat/profile_table.json
feature_table: 0 items matching filter -> evidence/TKT-B/config_after_uat/feature_table.json
$ python3 -B tools/run_demo.py snapshot diff evidence/TKT-B/config_before_uat evidence/TKT-B/config_after_uat
profiles:
  only_left: []
  only_right: ['form_c.profile_v1']
  changed: []
features:
  only_left: []
  only_right: []
  changed: []
```

The backup and the push exit 0; the diff exits 1, which only means "there are differences", and here that is what we expect. Read the first backup: 0 items in each table, because the form is new. The checks that look at the profile now pass, and the real job fails:

```
$ python3 -B tools/run_demo.py parity check --env uat --profile-id form_c.profile_v1 --compare-local
CHECK PROFILE on uat (SIMULATION of check_dynamodb.py)
  OK bundled_profile/form_c.profile_v1 - 59 chars, 3 keys
    OK matches local file
PASSED - item valid. (This covers the profile item only: not the feature configs, not a real job.)
$ python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
service job on uat (c1#form_c): FAIL
  - feature config missing: c1#form_c|*#extraction
  - feature config missing: c1#form_c|*#validation
```

The first command exits 0 and the second exits 1. This is Case AJ of page 8, on invented data: the profile read-back is perfect, the script printed "Uploaded", and the form is unusable.

**Say:** "Four green lines and one red line. The green lines checked the profile. The red line is the only one that ran what a user runs. Printed success is not evidence."

## Moment 4: the safe push wrapper, refusals first, then dry run, then confirm

The wrapper is a **demo choice**, not a script of the repository (page 6 describes the procedure; page 10 says to build such a wrapper after a month of doing it by hand). It runs nine steps; every check before step 7 refuses with exit 1 and writes nothing. Set up a clean `uat` checkout first:

```
$ python3 -B tools/run_demo.py reset
$ python3 -B tools/run_demo.py git ff uat develop
uat fast-forwarded to f3c00ae (develop)
$ python3 -B tools/run_demo.py git checkout uat
checked out uat (clean)
```

All three exit 0 (the output of `reset` is the same three lines as in moment 3 and is left out). Now three refusals:

```
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  FAIL  --filter missing: the real feature script would then push every folder
RESULT: REFUSED at step 3: --filter missing: the real feature script would then push every folder. Nothing was written.
$ python3 -B tools/run_demo.py safe-push --env uat --login prod --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                FAIL  login=prod env=uat
RESULT: REFUSED at step 1: the exported login is 'prod' but you named 'uat'. Nothing was written.
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-C
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
[4/9] code the config needs is live in the env     FAIL  needs=validator_hints_v2 env supports base
RESULT: REFUSED at step 4: the profile needs code 'validator_hints_v2' which uat does not run yet (deploy code first). Nothing was written.
```

Each of the three exits 1. A fourth refusal (step 2) happens when the checkout is not `uat` or has an uncommitted edit (the order of the steps matters: step 2 refuses before the scope is even looked at); it is the subject of the `wrong_branch` fault below. Now deploy the code that TKT-C needs (a simulated code deploy), and run the wrapper for TKT-B with no `--confirm`: a **dry run**.

```
$ python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
code deployed to uat: supports base, validator_hints_v2
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_c.profile_v1 folder=c1#form_c
[4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=3 changed=0 unchanged=0
        new       form_c.profile_v1
        new       c1#form_c|*#extraction
        new       c1#form_c|*#validation
RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves the diff above.
```

Both exit 0. The dry run compares each item with the live one and says new, changed or unchanged. That diff is what the person approves; "ask before a database write" has a concrete object. Then the same command with `--confirm`:

```
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_c.profile_v1 folder=c1#form_c
[4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=3 changed=0 unchanged=0
        new       form_c.profile_v1
        new       c1#form_c|*#extraction
        new       c1#form_c|*#validation
[6/9] backup of the affected items                 PASS  profiles=0 features=0 -> evidence/TKT-B/config_before_uat
[7/9] push (upsert of whole items)                 PASS  3 item(s) put
[8/9] read-back diff equals the dry-run diff       PASS  keys touched=3 expected=3
[9/9] one real job on the environment              PASS  job runs
RESULT: PUSHED AND VERIFIED for TKT-B. This is evidence for the owner's decision, not approval.
```

Exit code 0. Step 8 passes only if the keys touched by the push equal the keys of the dry run and each stored item equals the file of the checkout. Step 9 is the strict job that failed in moment 3.

**Say:** "Nine steps, and seven of them are ones we already say aloud. The wrapper only writes them down and refuses to go on. The last line is not approval; it is evidence for a person."

## Moment 5: the seven faults, naive against guarded

```
$ python3 -B tools/run_demo.py faults list
missing_feature_config
wrong_value_type
wrong_branch
stale_backup
filter_omitted
pushed_before_code
leftovers_after_restore
```

Exit code 0. Every fault is shown twice: what the plain scripts do ("NAIVE") and what the procedure does ("GUARDED"). `faults <name>` exits 0 when the fault reproduced and was caught as designed, 1 if not, 2 for an unknown name.

| Fault | What goes wrong | Caught by | Page 8 family |
|---|---|---|---|
| `missing_feature_config` | Only the profile is pushed; the profile check passes; the job fails | Scope rule (both tables) and the real job | Case AJ |
| `wrong_value_type` | A later commit writes a number as text; the lenient local run passes, the file and the store agree, the strict job fails | The real job (step 9); the backup restores the old item | Case AL (same family: passes on the easy path, fails on the real one) |
| `wrong_branch` | A feature branch is still checked out; the push goes to the shared environment | The clean-checkout check (step 2); afterwards the parity audit | Case AK |
| `stale_backup` | A restore without a read-back folder overwrites another writer's later change and says "RESTORED CLEAN" | Comparing live items with the read-back taken right after the push | none (page 7) |
| `filter_omitted` | Eight items are uploaded for a two-item change; a hand edit in production is replaced | The declared-scope rule (step 3) | none (page 6) |
| `pushed_before_code` | The profile needs code that production does not run | Step 4, "is the code the config needs live?" | none (page 3, code first) |
| `leftovers_after_restore` | A restore cannot remove what the push created | The leftovers report and a read-back | Case AJ is the same situation (page 7) |

Two of them in full (the others are in `EXPECTED_OUTPUT.md`). The first is the one from moment 3, now in one command:

```
$ python3 -B tools/run_demo.py faults missing_feature_config
=== FAULT missing_feature_config (SIMULATION) ===
TKT-B adds form_c: one profile and two feature configs. The push scripts are separate.
NAIVE   push profile only: the script printed 1 'Uploaded' line(s) and 'Done.'
NAIVE   check_dynamodb-style read-back (profile item vs file): exit 0 (PASSED)
NAIVE   real job: FAIL - feature config missing: c1#form_c|*#extraction
NAIVE   real job: FAIL - feature config missing: c1#form_c|*#validation
GUARDED safe_push with a profile and NO feature folder:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
          [1/9] login matches the environment                PASS  login=uat env=uat
          [2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
          [3/9] scope declared (profile and feature folder)  FAIL  --filter missing: the real feature script would then push every folder
          RESULT: REFUSED at step 3: --filter missing: the real feature script would then push every folder. Nothing was written.
[... trimmed: the GUARDED run with both profile and feature folder, nine PASS lines ...]
CAUGHT BY: the scope rule (both tables) and the real job, not by the profile read-back.
FAULT missing_feature_config: reproduced and caught as designed
```

Exit code 0. The second is the one that the checkout rule exists for:

```
$ python3 -B tools/run_demo.py faults wrong_branch
=== FAULT wrong_branch (SIMULATION) ===
A feature branch (TKT-E) is still checked out; the push goes to the shared UAT environment.
NAIVE   push from the feature checkout: 1 'Uploaded' line(s); no branch check exists
NAIVE   parity of uat against its own branch afterwards:
          GIT PARITY uat vs ref uat (tip b0dbc31) (SIMULATION)
          profiles: git has 3, uat has 3
          profiles:
            only in git: 0
            only in uat: 0
            differing: 1
              form_a.profile_v1  differing keys: ['hints']  hash 88d211a1 vs 850c29ee
          features: git has 6, uat has 6
          features:
            only in git: 0
            only in uat: 0
            differing: 0
          RESULT: DIFFERENCES FOUND
GUARDED safe_push from the same checkout:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-E
          [1/9] login matches the environment                PASS  login=uat env=uat
          [2/9] clean checkout of the target branch          FAIL  checkout=fix/tkt-e want=uat uncommitted=0
          RESULT: REFUSED at step 2: checkout is 'fix/tkt-e', the branch for uat is 'uat'. Nothing was written.
CAUGHT BY: the clean-checkout-of-the-target-branch check (step 2); afterwards, a parity audit against the branch.
FAULT wrong_branch: reproduced and caught as designed
```

Exit code 0. The naive push changed `hints` of `form_a` in the shared environment, and the only evidence is a parity audit that somebody has to run.

**Say:** "Seven faults, seven different catchers. No single check catches all seven: the profile read-back misses the first two, the checkout rule misses the third, a backup does not help with the fourth and seventh. That is why the procedure is a list."

## Moment 6: rollback, and what it leaves behind (a hypothesis)

The restore tool is a **demo choice** that follows the HYPOTHESIS of page 7: a restore that only puts back the backed-up items. We did not test the real restore script of the release kit, so ask DevOps how it treats items that are not in the backup. The kit's own script header (read by a reviewer, not tested) says items that did not exist at backup time are not deleted; treat as documented, not proven. The time to roll back is unknown. The fault:

```
$ python3 -B tools/run_demo.py faults leftovers_after_restore
=== FAULT leftovers_after_restore (SIMULATION) ===
TKT-B creates new items (a new form). Rolling back means restoring the backup taken before the push.
push: verified; the backup holds 0 item(s) of the new form (it did not exist)
RESTORE dry run:
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_uat login=uat
            backup holds 0 item(s): 0 would change, 0 already equal
            stale check against the read-back folder: 0 item(s) changed since the push
            leftovers (match the filter, not in the backup; created by the push or by someone else): 3
              leftover: form_c.profile_v1
              leftover: c1#form_c|*#extraction
              leftover: c1#form_c|*#validation
          RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves.
RESTORE --confirm:
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_uat login=uat
            backup holds 0 item(s): 0 would change, 0 already equal
            stale check against the read-back folder: 0 item(s) changed since the push
            leftovers (match the filter, not in the backup; created by the push or by someone else): 3
              leftover: form_c.profile_v1
              leftover: c1#form_c|*#extraction
              leftover: c1#form_c|*#validation
          RESULT: RESTORED WITH LEFTOVERS: 3 item(s) the backup cannot remove. The old state is NOT fully back.
job for the new form after the 'rollback': still runs (the new form is still live)
[... trimmed: the third restore, with --delete-leftovers (the manual step), which ends RESTORED CLEAN ...]
job for the new form after the manual delete: fails, as intended
CAUGHT BY: the leftovers report and a read-back. HYPOTHESIS of page 7: the real restore may behave the same; ask DevOps.
FAULT leftovers_after_restore: reproduced and caught as designed
```

Exit code 0. Three things to read. First, the backup of a new form is empty, so a restore has nothing to put back. Second, the "rollback" ran and the new form still serves jobs. Third, only a manual delete, which no init script performs (the demo stands in for a raw cloud command), brings the old state back, and only then does the job for the new form fail, as it should. The exit codes of the tool itself carry the lesson: `rollback` exits 1 on a dry run that finds leftovers, 1 after a restore with leftovers, and 0 only after a clean read-back (or a dry run with nothing to report).

**Say:** "I do not know whether our real restore behaves like this. The demo says it can, and the cost of asking is one question to DevOps. A rollback plan for a new form that does not name who deletes what is not a plan."

## Moment 7: the regression gate, scenarios and the worked example

The gate is the rule of the release agent's G6 (page 5), as written: PASS when `d_PU <= d_AA + max(1 percentage point, 2 cells)`, no BU-confirmed field goes from stable-correct to wrong, and the flips do not exceed `ceil(d_AA x number of stable cells)`. The unit of `d` (a fraction of compared cells) and the meaning of "stable cells" are our readings; the kit scripts behind the rule were not read. All values are invented.

```
$ python3 -B tools/run_demo.py gate list
pass               d_AA 6 cells, d_PU 9 cells, 6 flips: every clause holds, two of them on the boundary.
confirmed_flip     Aggregate numbers look calm, but one BU-confirmed field went from correct to wrong.
drift              Production reads 40 stable cells wrong that UAT reads right three times out of three.
lenient_noise      Noisy UAT repeats widen the band: 20 stable cells flip to wrong and the gate still passes.
no_repeats_signal  A difference only on documents without repeats: the gate cannot tell noise from a change.
two_repeats        Only two UAT repeats exist: the noise band cannot be measured.
```

Exit code 0. The calm case first, with two clauses on the boundary:

```
$ python3 -B tools/run_demo.py gate run --scenario pass
GATE scenario pass (SIMULATION: values are invented)
note: d_AA 6 cells, d_PU 9 cells, 6 flips: every clause holds, two of them on the boundary.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 1.50 % (6 of 400 cells, largest pairwise disagreement)
  d_PU = 2.25 % (mean of [9, 9, 9] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 2.50 %
  UAT cells: stable-correct 394, stable-wrong 0, unstable 6 (stable cells 394)
  flips stable-correct -> wrong: 6 (limit ceil(d_AA x 394) = 6); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  form_a gate: PASS
[... trimmed: the same block for form_b (200 cells, all clauses hold, form_b gate: PASS) ...]
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code 0. Then the case where the averages look calm and one field is not:

```
$ python3 -B tools/run_demo.py gate run --scenario confirmed_flip
GATE scenario confirmed_flip (SIMULATION: values are invented)
note: Aggregate numbers look calm, but one BU-confirmed field went from correct to wrong.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 1.50 % (6 of 400 cells, largest pairwise disagreement)
  d_PU = 0.75 % (mean of [1, 1, 7] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 2.50 %
  UAT cells: stable-correct 394, stable-wrong 0, unstable 6 (stable cells 394)
  flips stable-correct -> wrong: 1 (limit ceil(d_AA x 394) = 6); confirmed-field flips: 1
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: FAILS
    clause 3 flips <= ceil(d_AA x stable cells): holds
  RECHECK: send that document twice more to production before any rollback discussion (agent rule)
  form_a gate: FAIL
GATE RESULT: FAIL
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code 1. And the property of the rule that we flagged on page 5, the leniency of a noisy band: 20 stable cells flip to wrong and the gate still passes, because the noisy UAT repeats widened the allowance.

```
$ python3 -B tools/run_demo.py gate run --scenario lenient_noise
GATE scenario lenient_noise (SIMULATION: values are invented)
note: Noisy UAT repeats widen the band: 20 stable cells flip to wrong and the gate still passes.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 15.00 % (60 of 400 cells, largest pairwise disagreement)
  d_PU = 10.00 % (mean of [20, 20, 80] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 16.00 %
  UAT cells: stable-correct 340, stable-wrong 0, unstable 60 (stable cells 340)
  flips stable-correct -> wrong: 20 (limit ceil(d_AA x 340) = 51); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  form_a gate: PASS
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code 0. The other three scenarios, run for this page:

| Command | What it shows | Result | Exit code |
|---|---|---|---|
| `gate run --scenario drift` | 40 stable cells read wrong in production: `d_PU` 10.50 % against an allowance of 2.50 %, 40 flips against a limit of 6; clauses 1 and 3 fail | FAIL | 1 |
| `gate run --scenario no_repeats_signal` | Clauses hold; 12 of 160 cells on documents without repeats differ: "cannot tell run-to-run variation from a change (neither regression nor pass)" | PASS (with that line) | 0 |
| `gate run --scenario two_repeats` | Only two UAT repeats: "UNDECIDED: 2 UAT repeat(s): fewer than 3, the noise band cannot be measured" | UNDECIDED | 3 |

Finally the arithmetic of the page 5 example, from counts:

```
$ python3 -B tools/run_demo.py gate worked-example
WORKED EXAMPLE from counts (ILLUSTRATIVE inputs, as in the page 5 example)
  d_AA = 6/400 = 1.50 %
  d_PU = 9/400 = 2.25 %
  allowance = 1.50 + max(1.00, 0.50) = 2.50 %
  clause 1 (d_PU <= allowance): holds
  flip limit = ceil(d_AA x 390) = 6
  definitions: stable cells = cells that do not change between repeats; with d_AA = 6 cells, at most 9 cells can be unstable.
```

Exit code 0. This is the example of page 5: 400 cells, `d_AA` 6 cells, `d_PU` 9 cells, 390 stable cells, flip limit 6. Two honest remarks. The worked example uses 390 stable cells as the bound of the example (at most 9 cells can be unstable when `d_AA` is 6 cells), while the `pass` scenario counts 394 stable cells because its UAT repeats leave exactly 6 cells unstable; both give a flip limit of 6. And the gate prints PASS, FAIL or UNDECIDED only; the verdict words of the release agent (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED) are the user's to pick, and the gate only supplies evidence.

**Say:** "The rule is three clauses, and the second one is the one that matters to a BU: no confirmed field may turn wrong. The aggregate can look calm and the gate still fails. The third scenario is the uncomfortable one: when the UAT repeats are noisy, the band is wide and twenty flips pass."

## Moment 8: drift, two audits

Two read-only audits. The first compares two environments. It finds four kinds of drift: items only in `dev` (the new form's feature configs), a profile that differs (TKT-C is not in `uat`), a feature config that differs (the hand edit in `dev`) and different code support.

```
$ python3 -B tools/run_demo.py parity envs dev uat
PARITY dev vs uat (SIMULATION)
profiles:
  only in dev: 0
  only in uat: 0
  differing: 1
    form_b.profile_v1  differing keys: ['hints', 'needs_code']  hash f4ac4941 vs c9f48a8a
features:
  only in dev: 2
    c1#form_c|*#extraction
    c1#form_c|*#validation
  only in uat: 0
  differing: 1
    c1#form_b|*#extraction  differing keys: ['timeout_s']  hash cd846e1d vs fb44a20f
code features differ: dev=['base', 'validator_hints_v2'] uat=['base']
RESULT: DIFFERENCES FOUND
```

Exit code 1 (the same audit run on identical environments exits 0). The second compares one environment with its own branch. The hand edit in `prod` is not in git, so git cannot explain it:

```
$ python3 -B tools/run_demo.py parity git --env prod --ref main
GIT PARITY prod vs ref main (tip 0317f0e) (SIMULATION)
profiles: git has 3, prod has 3
profiles:
  only in git: 0
  only in prod: 0
  differing: 0
features: git has 6, prod has 6
features:
  only in git: 0
  only in prod: 0
  differing: 1
    c2#form_x|*#extraction  differing keys: ['timeout_s']  hash 4fd57440 vs cc03f7e0
RESULT: DIFFERENCES FOUND
```

Exit code 1. Without `--ref`, the audit compares with the working tree of the checkout, uncommitted edits included, as the real `compare_deployed_config.py` does (page 4). The values are never printed: a hash and the names of the differing keys are enough to start a conversation.

**Say:** "A hand edit is invisible to every check that starts from git. The only way to see it is to ask the environment. In the release agent's words, compare the release files with a backup of live production, not only with git."

## Moment 9: is the promotion check the real one? (optional)

The demo's `promote_check.py` is a re-implementation. To show that it agrees with the real library, `check_parity.py` builds each promotion history as a real git repository in a temporary folder, loads the real `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` from its file, runs its `assess(..., fetch=False)` (no network) and compares:

```
$ python3 -B tools/check_parity.py
PARITY of promote_check.py with the real uat_promote.assess (histories are SIMULATION; the real code ran on a temporary git repo, no network)
scenario               demo     real     target-only  promoted  other-ticket  match
safe                   SAFE     SAFE     0/0          2/2       0/0           yes
review                 REVIEW   REVIEW   0/0          3/3       1/1           yes
nothing                NOTHING  NOTHING  0/0          0/0       0/0           yes
blocked_rebased_copy   BLOCKED  BLOCKED  1/1          3/3       0/0           yes
blocked_uat_only       BLOCKED  BLOCKED  1/1          2/2       0/0           yes
merged_no_ff           BLOCKED  BLOCKED  1/1          0/0       0/0           yes
after_back_merge       NOTHING  NOTHING  0/0          0/0       0/0           yes
RESULT: all scenarios agree (count columns read demo/real)
```

Exit code 0. It exits 1 on a mismatch and 3 (SKIPPED) if the real file or git is not found, so it is not part of `EXPECTED_OUTPUT.md`. It compares verdict logic only: not the advice text, not the content-difference line. It does not touch any remote: the real `assess` is run with `fetch=False`.

## The three-command version (core path)

| # | Command | One sentence |
|---|---|---|
| 1 | `python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy` | "Same content, new hash: the promotion check says BLOCKED, and exit code 1 means do not open the pull request." |
| 2 | `python3 -B tools/run_demo.py faults missing_feature_config` | "The script says Uploaded, the profile check passes, the job fails: only a real job proves the push." |
| 3 | `python3 -B tools/run_demo.py faults leftovers_after_restore` | "A restore of the backup does not remove what the push created: name who deletes what." |

If a fourth command fits: `python3 -B tools/run_demo.py gate run --scenario confirmed_flip` ("calm average, one confirmed field turned wrong: FAIL").

## How to run it live in 10 minutes

| Minute | Moment | Command | Land this |
|---|---|---|---|
| 0:00 | Setup (before the audience arrives) | `python3 -B -m unittest discover -s tests` and `python3 -B tools/capture_expected.py --check` | It is real code with tests |
| 0:00 | 2. Promotion | `scenarios`, then `promote --scenario blocked_rebased_copy` | BLOCKED is about hashes, not content |
| 1:30 | 3. Unguarded push | `reset`, `push profile ... --dry-run`, `push features --login uat --dry-run`, `push profile ...`, `job run ...` | Success printed, job fails |
| 3:30 | 4. Safe wrapper | `git ff uat develop`, `git checkout uat`, `safe-push ... --login prod`, `safe-push` without `--confirm`, then with `--confirm` | Refusals, a dry run to approve, then evidence |
| 5:30 | 5. Faults | `faults list`, `faults wrong_branch`, `faults filter_omitted` | Seven faults, seven different catchers |
| 7:00 | 6. Rollback | `faults leftovers_after_restore` | The honest limit, as a hypothesis |
| 8:30 | 7. Gate | `gate run --scenario confirmed_flip`, `gate run --scenario lenient_noise` | A confirmed flip fails; a noisy band is lenient |
| 9:30 | 8. Drift | `parity git --env prod --ref main` | A hand edit that git does not know |
| 10:00 | Close | Ask: "Which of these seven faults could your last push have hit?" | The procedure is a list |

Tips for the stage:
- Run each command once before the audience arrives, so the terminal history holds them. Press the up arrow instead of typing.
- The `reset` between moments matters: it rebuilds the world. Moments 3 and 4 each start with `reset`. The `walkthrough` and every `faults` command also rebuild the `work/` folder, so run `reset` again after them before you continue a moment by hand.
- Say "simulation" each time a number appears, and say "exit code" each time you run something: the exit code is half of every answer here.
- Skip the per-item dry-run blocks of the no-filter push when short on time; the count (8 items for one form) carries the point.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers or ids differ from this page | Someone edited a tool, or the Python minor version differs (the demo was tested on 3.12 only) | Run `python3 -B tools/capture_expected.py --check`; use `EXPECTED_OUTPUT.md` as the reference |
| `capture_expected.py --check` prints FAIL and exits 1 | The shipped `EXPECTED_OUTPUT.md` differs from what the commands print now | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` |
| `ERROR: ...` and exit code 2 | An unknown scenario, fault or branch, or a missing evidence folder; the message lists the valid choices | Read the message; exit code 2 means "usage", never a verdict |
| `safe-push` refuses at step 2 although you did nothing wrong | The checkout is not `uat` (you ran a `git checkout` earlier) or the checkout has an uncommitted edit | `python3 -B tools/run_demo.py git state`, then `git checkout uat`; or `reset` |
| `rollback` says `cannot read manifest.json` | The backup folder path is wrong or the push was never confirmed | Paths are relative to `work/`: `evidence/<ticket>/config_before_<env>` |
| `job run` passes where the page says FAIL (or the other way round) | The world is not in the state of the moment (a previous push, a previous restore) | `reset` and repeat the moment from its first command |
| Exit code 1 or 3 looks like a crash | It is the lesson: 1 is refused, FAIL, BLOCKED or differences; 3 is undecided | Run `echo $?` and say what the code means |
| `python3 -B tools/run_demo.py reset --help` rebuilds the world instead of printing help | `reset` and `state` take no options and ignore `--help` | Do not worry; `reset` is what you wanted anyway |
| `check_parity.py` prints SKIPPED and exits 3 | The real `uat_promote.py` or git is not found | Skip it on stage; it is optional (see [[Appendix H: Demo Repo Location and Mapping to Production]]) |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show how the checks behave, not how our environments are. Page 8 has the cases." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| A real database | No conditional writes, no throttling, no eventual consistency, no scan cost, no cache in a running worker; the job reads the store directly | [[3. The Config Layers and What Each One Needs]] (how long a worker keeps a profile is unknown) |
| The real restore script | The demo restore only puts items; the real script of the release kit was not tested | [[7. Rollback and Its Honest Limits]] |
| Time to roll back | Nothing is measured; the demo runs in milliseconds | [[7. Rollback and Its Honest Limits]] (unknown until rehearsed) |
| A second writer | One writer at a time is the norm; the two staged cases (`stale_backup`, step 8 of the wrapper) are arranged by hand. The wrapper cannot detect a second writer that changes an item it is about to overwrite anyway: the read-back shows it as "your" change | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| The release kit | Pinned backup, pinned commit, typed confirmation words, `VERIFY PASSED`: local to each release, not read | [[5. The Release Workflow: Gates from Scope to Close]] |
| The gate beyond arithmetic | Dataset pinning, repeats with distinct job ids, the baseline before the code deploy and the user's verdict are procedure, not code here. The unit of `d` and "stable cells" are our readings | [[Appendix D: Release Gate Catalogue]] |
| Real tickets, real forms, real documents | Every store item, ticket letter and number is invented: **SIMULATION** | [[8. Case Studies: Surprises We Met on the Way to Production]] |
| Pull requests and approvals | `git ff` stands for a pull request completed with Rebase and fast-forward; nobody approves anything here. A PASS or a VERIFIED is never approval | [[Appendix E: Environment and Approval Rules]] |
| The branch rule of production | In the demo `prod` is pushed from `main`; in a real release config goes from one pinned commit | [[4. The Three Environments and the Promotion Path]] |
| Ticket tags | The demo uses letters (`TKT-A`); the real check looks for keys that contain digits (`check_parity.py` maps letters to digits) | [[Appendix H: Demo Repo Location and Mapping to Production]] |

## Where "SIMULATION" appears

The tools print the label themselves, so a screenshot is never mistaken for a measurement.

| Where | The label |
|---|---|
| `reset` | "SIMULATION: stores, commits and numbers are invented; nothing here is real data." |
| `push profile` and `push features` | "Login: uat (SIMULATION: stands for the exported login ...)": the real scripts have no such option |
| `safe-push` | "SIMULATION wrapper; the real scripts have none of these steps" |
| `rollback` | "SIMULATION; the real restore script was not read" |
| `parity` | "(SIMULATION)" on every audit header |
| `gate` | "SIMULATION: values are invented"; the worked example says "ILLUSTRATIVE inputs" |
| `faults` | "=== FAULT name (SIMULATION) ===" |
| `check_parity.py` | "histories are SIMULATION; the real code ran on a temporary git repo" |

## Key takeaways

1. One folder, one entry point, invented data: every claim of pages 3 to 7 is a command you can run, and the exit code is part of the answer.
2. BLOCKED is about commit hashes on the target, not about content; exit code 1 for NOTHING and BLOCKED means "do not open the pull request".
3. The push script prints success and checks nothing; a green profile check says nothing about the feature configs, and a real job is the only proof. A wrapper that refuses before it writes (login, clean checkout of the target branch, scope, code live), shows a dry-run diff to approve, backs up, pushes, reads back and runs a job turns the procedure of page 6 into evidence; it is a demo choice, and no check catches all seven faults.
4. A restore may leave items behind; the demo shows the hypothesis, the real restore was not read, and time to roll back is unknown. Rehearse once.
5. The gate is arithmetic plus a rule that no confirmed field may turn wrong; a noisy UAT band makes it lenient, and a PASS is evidence, not approval.

---

Related: [[3. The Config Layers and What Each One Needs]] | [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Release Gate Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need a new tool to start. You need seven rules, one page of notes per push and the discipline to answer three questions in writing. Do that for a month, then decide which part to automate."

## The seven rules

1. **One source.** Config is pushed only from a clean checkout of the merged branch (`develop` for DEV, `uat` for UAT, one named commit for production). Never from a feature branch, a ticket worktree or an unsaved edit.
2. **Three answers before any push, in writing.** Which commit; what is there now; how do I get back (page 2).
3. **Backup right before the push, and again after.** The diff of the two is your read-back. Read the item counts.
4. **Dry run first, read it.** Check the key names and the item count against what you meant.
5. **Both pieces, one ticket at a time.** A form is the profile and its feature configs. Do not mix tickets between two backups.
6. **A real job proves it.** Printed success is not evidence. Record the job id (not the document values).
7. **No claim without evidence.** A smoke test or one document is not approval. Reports say "not checked" or "not identified" when that is true.

## The one-page push note

Copy this into the ticket or the release record before every push. It should take a few minutes (our estimate, not measured) and is the whole system in miniature. A longer template is in [[Appendix A: Templates]].

| Line | Fill in |
|---|---|
| Environment and login | Which environment, which login profile is active in this shell |
| Source | Branch, commit id of the clean checkout |
| Scope | Which profile ids, which `<country>#<form>` filters; confirm no filter is missing |
| Code live first? | Yes or no, and the deploy time; API and worker both |
| Backup before | Folder and item counts |
| Dry run | Output read, count as expected |
| Pushed | By whom, when, command |
| Backup after and diff | Only the expected keys changed |
| Real job | Job id |
| Way back | The backup folder; items the push created that a restore may not remove |

## Seven things to do this week

| Who | Action |
|---|---|
| Everyone | Unset the cloud login in any shell where you run tests; set it inline per command (Case AN) |
| AI engineer | Make the push note a habit for DEV; check that new forms have both pushes (Case AJ) |
| DevOps | Find out how the release kit's restore treats items that are not in the backup (page 7); write down the answer |
| QA | Confirm the release uses the newest frozen dataset and a scorer that splits list fields (Cases AP, AQ) |
| PM or BU liaison | Keep a dated list of changes that are merged but not pushed, per environment |
| Director | Ask for the rollback time to be measured once in UAT; do not accept a guess |
| Auditor | Ask for one release's backup folder, dry-run output, read-back diff and job id |

## The cheapest checks, in order of value

| Check | Cost (guidance; not measured) | Catches |
|---|---|---|
| Clean checkout and commit id in the note | A minute | Case AK |
| Item counts of the backup and the dry run | A minute | Wrong filter, empty backup, missing table (Case AJ) |
| Backup, push, backup, diff | Minutes (the scan time was not measured) | A silent overwrite, a hand edit between steps |
| One real job per ticket, per environment | Minutes | A missing feature config, a type problem on the real path (Cases AJ, AL) |
| `uat_promote_check.py` before a promotion | Seconds | A target that holds commits the source lacks |
| Read the note against the code when they disagree | Minutes | Stale rules (Case AT) |

## A month later: what to automate first

Guidance, not repository rules. Start with whatever hurt you: a script that wraps the push with the checks of page 6 (it should refuse a dirty or wrong-branch checkout, take the backups, run the diff and print a report); then a scheduled read-only comparison of each environment with git; then a recorded rollback rehearsal. The release agent's planned list points the same way: tooling that diffs a release against the pinned backup of production and pushes only in-scope, changed items. The demo in page 9 shows such a wrapper on synthetic data (SIMULATION).

## What this approach is not

- It is not an approval process by itself. It gives evidence; people approve.
- It is not atomic or versioned. Items still carry a constant version and a push can stop halfway.
- It does not detect a hand edit made after your read-back, or a change by someone else between your backup and your push.
- It does not replace the regression gate of page 5. A clean push of a bad change is still a bad change (Case B).
- It does not prove the rollback works. Only a rehearsal does.
- It is not a recommendation to automate everything on day one.

## When this is overkill

| Situation | A lighter version |
|---|---|
| A local scratch environment nobody else reads | Keep the clean checkout and the real job; skip the backups |
| A one-line change to a private test profile that you created today | Dry run and a real job are enough |
| A change that is a pure code release with no config | Page 5's gates still apply; the push note does not |

It is not overkill for any shared environment, and never for production: there the rules are the release agent's, not optional.

## Key takeaways

1. Seven rules and a one-page push note give most of the safety; no new tool is needed to start.
2. Answer which commit, what is there now, how to get back, before every push.
3. Backup before and after, dry run, real job: the proof is a diff and a job id, not printed success.
4. Unset the cloud login in shells that run tests; set it inline.
5. Automate the wrapper after a month of doing it by hand, and rehearse the rollback once.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix A: Templates]]

Navigation: Previous: [[9. Live Demo: The Release Gate Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to record a config change, check a push before it happens, describe a backup, report a read-back, write a release verdict, plan a rollback or record a promotion decision. Fill every `<placeholder>`. Never invent a value: a count that comes from a script output is marked `[MEASURED]`, a limit that comes from the release agent or a script is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a statement we could not verify is `[HYPOTHESIS]`, and an invented example value is `[ILLUSTRATIVE]`. Templates 1 to 3 and 7 are guidance of this series; the repository has its own forms for a release (release record, scope matrix, approval log, decision log, post-deployment report, rollback record) in the `_templates` folder of the project's deployments folder, and templates 5 and 6 are built on those. Never put document values, job ids, ticket ids, table names, account ids or host names into a filled template that leaves your machine. Counts, hashes, field names and folder names are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count or hash that a script printed, copied with the command that printed it | The person who ran the command |
| `[REPOSITORY RULE]` | A rule written in an agent file, a template of the repository or a script; copy it, do not edit it | Copy from [[Appendix D: Release Gate Catalogue]] or [[Appendix E: Environment and Approval Rules]] |
| `[GUIDANCE]` | Our advice in this series; a team may change it | The owner of the change |
| `[HYPOTHESIS]` | A statement about behaviour we did not verify, with the check that would settle it | Leave the marker until the check is done |
| `[ILLUSTRATIVE]` | An invented value that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one change that goes to one environment: the change record (1) is opened first, the promotion decision record (7) is filled when code branches are promoted, the pre-push checklist (2) is worked through immediately before the push, the backup manifest (3) is written when the backup is taken, the read-back diff report (4) after the push. The release verdict (5) closes a production release. The rollback plan (6) is written before the push, not during an incident.

Keep filled templates next to the ticket or the release record, which are local and git-ignored. Do not paste them into a shared prompt or a public page.

## 1. Change record

One per change (one ticket, one logical change). It answers the three questions of [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] before anything is pushed. `[GUIDANCE]`

```markdown
# Change record: <ticket label>, <form or area>

Prepared by: <name>     Date: <YYYY-MM-DD>     Status: DRAFT | APPROVED | PUSHED | VERIFIED | ROLLED_BACK

## What changes
- Layer(s) (page 3): bundled profile | feature config | classification profile | service setting | deployment values | code | mirror or project copy
- Profile ids touched: <ids>
- Feature-config folders touched: <country>#<doc_type> | none
- Keys or fields changed: <names only, no values>
- Code the config depends on: none | <feature or rule type> (needs a build first)
- Both deploy releases (API and worker) on that build: yes | no | not applicable

## Question 1: which commit is the source
- Merged branch: develop | uat | main | pinned commit
- Commit id of the clean checkout: <id>     Checkout clean: yes | no
- Pull request merged: yes | no     Merge type: <type>

## Question 2: what is there now
- Environment: dev | uat | prod
- Backup folder: <path>     Items in profile table: <n> [MEASURED]     Items in feature-config table: <n> [MEASURED]
- Item does not exist yet (new form): yes | no  (an empty backup is correct for a new form and holds nothing to restore)
- Equal to git before the push: yes | no | not checked   (command and exit code: <...>)

## Question 3: how do we get back
- Rollback plan: see the rollback plan (template 6) <path>
- Items the push creates: <keys or none>

## Gate and approvals
- Previous environment verified with a real job: <job id> | not applicable
- Evidence that this change does not touch another ticket's items: <diff or note>
- Approved by: <name>, <date>, for exactly: <step, commit id, scope>
- Another session pushing to this environment now: no | yes, waiting

## After the push
- Read-back diff report: <path>     Real job on this environment: <job id>     Mirror and project copies synced: yes | no
```

Notes:
- "Approved for exactly" matters: an approval for a DEV push does not cover UAT, and an approval of a dry run does not cover the push.
- The status `VERIFIED` is set only after the real job. `[REPOSITORY RULE]` (bug-fix procedure: both code and config live, then one real job).

## 2. Pre-push checklist

Work it top to bottom in the shell that will run the push. Every line is a yes, a no or a recorded value; a blank line is a no. Steps follow page 6. `[GUIDANCE]` unless marked.

```markdown
# Pre-push checklist: <ticket label>, <environment>

Run by: <name>     Date and time: <...>

## A. Is the target the one I mean
[ ] The login active in this shell is the one for <environment> (checked with a read-only call, not by memory)
[ ] No other environment's login is exported in this shell
[ ] The tables named in the dry-run output are the tables of <environment>   (names stay out of chat and tickets)
[ ] Nobody else is pushing to this environment now (asked or checked)

## B. Is the source the one I mean
[ ] Clean checkout of the merged branch: origin/develop (DEV) | origin/uat (UAT) | pinned commit (PROD) [REPOSITORY RULE]
[ ] Not a feature branch and not a ticket worktree [REPOSITORY RULE]
[ ] `git status` is empty and the commit id is recorded: <id>
[ ] The code this config needs is live in this environment, API and worker both [REPOSITORY RULE]
[ ] The profile file exists in the checkout; the feature-config folder for the country and form exists

## C. Is the scope the one I mean
[ ] The profile push names one profile id (`--profile-id`)
[ ] The feature-config push has `--filter <country>#<doc_type>`; without it every country and form would be uploaded
[ ] The dry run printed the expected number of items: profile <n>, feature configs <n>
[ ] A filter typo prints "nothing to upload" and exits 0; the count above is not zero

## D. Can I come back
[ ] Backup taken immediately before the push (label `before`), counts recorded: <n> and <n>
[ ] The rollback plan names the items the push creates and who deletes them by hand if needed
[ ] For production: the backup is pinned once and hashed; the config commit is pinned by the dry run [REPOSITORY RULE]

## E. After the push (do not skip)
[ ] A second backup with another label; the diff lists only the expected keys
[ ] The profile check against the local file exits 0 (profile only; feature configs have their own comparison)
[ ] Feature configs compared with the same git ref (not the working tree) exits 0
[ ] One real job on this environment; job id recorded: <id>
[ ] Mirror and project copies synced from the merged branch and the checkers run
```

Notes:
- The push scripts print a success line; none of lines E is covered by it.
- If a line is "no", stop and ask; do not push and fix later.

## 3. Backup manifest

The snapshot script writes the item files and prints counts; it does not write a manifest. Write this by hand, or let a wrapper write it (the demo's safe wrapper does). The production release kit pins one backup and hashes it; that is the release agent's description and was not read as code. `[GUIDANCE]` for the form, `[REPOSITORY RULE]` for pinning once.

```markdown
# Backup manifest: <label> of <ticket label or release id>

Taken by: <name>     Date and time (UTC): <...>     Environment: dev | uat | prod
Command: <backup command with its filter and label, no values>
Filter text: <profile id or country#form>     (a substring of the item JSON, not an exact key)
Checkout commit at the time: <id>     Login used: <role, not the profile name>

| Table | Items kept | Items scanned | File |
|---|---|---|---|
| Profile table | <n> [MEASURED] | not printed | <file name> |
| Feature-config table | <n> [MEASURED] | not printed | <file name> |

Folder hash (sha256 of the item files): <hash>     (production backups: pinned once; replacing it needs the user's decision)
Held in: <path, outside git>
Contains document values: no (items are configuration)     Contains secrets: no | check before sharing

## What this backup can and cannot restore
- Items present now and changed by the push: restorable from this backup.
- Items the push will create (new form, new profile): not in this backup. [HYPOTHESIS: a put-only restore leaves them in place; confirm with DevOps]
- Taken after a partial push: do not use as the restore point; mark it `suspect`.
```

## 4. Read-back diff report

Written after the push. The diff compares two backup folders by item key and never prints values, so the report holds keys and counts. A diff that is empty because both folders are empty proves nothing. `[GUIDANCE]`, built on the behaviour of the snapshot script's `diff` (`[REPOSITORY RULE]`: exit 0 when all three lists are empty, 1 otherwise).

```markdown
# Read-back diff report: <ticket label>, <environment>

Run by: <name>     Date and time (UTC): <...>
Before folder: <path>     Items: profile <n>, feature configs <n> [MEASURED]
After folder: <path>      Items: profile <n>, feature configs <n> [MEASURED]
Counts checked before reading the diff (both non-zero or an empty first backup explained): yes | no

| List | Keys | Expected? |
|---|---|---|
| Only in before | <keys or none> | <yes/no; a key here means an item disappeared> |
| Only in after | <keys or none> | <yes/no; new form: expected> |
| Changed | <keys or none> | <yes/no> |

Expected keys declared in the change record: <list>
Unexpected keys: none | <list>     (unexpected means someone else wrote in between, or the filter was wider than intended)

## Compared with git
- Profile check against the local file: exit <code>
- Feature configs against git ref <ref>: exit <code>     (0 identical, 1 differences, 2 cannot read)

## Real job
- Environment: <env>     Job id: <id>     Result: <outcome in words, no values>
- Both code and config live at the time of the job: yes | no

## Verdict for this push
VERIFIED | NOT VERIFIED: <reason>     Next step: <none | restore | investigate>
```

## 5. Release verdict

Two documents use two sets of verdict words ([[Appendix D: Release Gate Catalogue]]). Name the document you follow. Fill the evidence rows from the release record, not from memory. The repository's own forms are the pre-deployment report and the post-deployment report; this template is the one-page front sheet. `[GUIDANCE]` for the sheet, words and rules `[REPOSITORY RULE]`.

```markdown
# Release verdict: <release id>

Verdict document followed: release agent (G6 words) | release scenario guide (report words)
Verdict: <one word from the chosen set>     Decided by: <the user's name>     At (UTC): <...>

## Evidence (each row: value, run id or artifact, "not checked" is allowed)
| Item | Value | Evidence |
|---|---|---|
| Dataset pins per form | <frozen version, ground-truth hash, n of N with ground truth> | <run inventory> |
| BU-reported cases | <n cases>, each <3 of 3 | findings> | <gate sheet> |
| Production baseline taken before the code deploy | yes | no | <run id, run time, deploy time> |
| Config backup pinned and hashed | <hash> | <path> |
| Config commit pinned by the dry run | <id> | <dry-run summary> |
| Push run by the user | <date, who> | <push log> |
| Config read-back | VERIFY PASSED | FAILED | <verify output> |
| Post run label `post` complete | yes | no | <run id> |
| d_AA per form | <value> | <how computed> |
| d_PU per form | <value> | <how computed> |
| Clause 1: d_PU <= d_AA + max(1 pp, 2 cells) | holds | fails | <numbers> |
| Clause 2: no confirmed field correct to wrong | holds | fails | <cells> |
| Clause 3: flips <= ceil(d_AA x stable cells) | holds | fails | <numbers> |
| Documents without UAT repeats | "cannot tell run-to-run variation from a change" | <n> |
| Monitoring (errors, 30 minutes against the hour before) | <result> | not done: <reason, owner> |

## Open items
- <finding, owner, decision id>

## Wording check (the release agent's banned words without proof)
[ ] No "accident", "flaky", "model drift", "not our fault", "proven", "verified", "no regression" without evidence
[ ] Every number traces to a run id
[ ] No approval is claimed from a smoke test, one document or a local run
```

Notes:
- The release agent's G6 words are PASS, PASS WITH OPEN ITEMS and ROLLBACK RECOMMENDED. The scenario guide's report words are PASS, BLOCKED, FINDING (accepted), FINDING (open) and ROLLED_BACK. Do not mix them in one report.
- A verdict is the user's decision; the assistant prepares the table and a recommendation.

## 6. Rollback plan

Written before the push and kept with the change record or the release record. The repository's rollback record (trigger, decided by, scope, backup used, dry-run summary, restore result, re-verify result, post-rollback check, follow-up) is filled only if a rollback is considered or done; this plan is what you decide in advance. `[GUIDANCE]` for the plan; the triggers and who runs what are `[REPOSITORY RULE]`.

```markdown
# Rollback plan: <ticket label or release id>

Written by: <name>     Date: <...>     Reviewed by: <name>
Scope of this release: config | code | both     Environment: <env>

## Triggers (any one starts the discussion; the user decides)
- Verify failed | a confirmed field regressed against the baseline (after sending that document twice more) | a new error pattern | failed jobs | other: <...>

## Config rollback
- Restore point: <backup folder and hash>     Taken at: <time>     One ticket wide: yes | no (shared with <tickets>)
- Who runs the restore: <the user | the assistant after approval in DEV or UAT>     If unreachable: <name>
- Restore is a dry run first: yes     Typed confirmation (production): the kit's own word
- Items the push CREATES (not in the backup): <keys or none>
- Delete items the push created by hand: <who, with which tool, approved by whom, proved by a read-back that lists the key as absent>   [HYPOTHESIS: the restore only puts backed-up items; ask DevOps how the restore treats items that are not in the backup, or rehearse it in UAT]
- After the restore: read back, compare with the backup, re-run the verify, run the same documents with label `rollback`

## Code rollback
- Previous image: <identifier>     Who redeploys: <the user>     Config fit with that image re-checked: yes | no
- Do not assume the old image reads the new config, or the new image the old config

## Communication
- Director: <who tells, what>     BU and PM: <tickets affected>     DevOps: <backup folder, pinned commit>     Jira: comment per ticket, one status step at a time, after approval

## Not known (fill after a rehearsal)
- Time to roll back, config: <unknown | measured in a rehearsal on <date>>
- Time to roll back, code: <unknown | pipeline length>
- Rehearsal done: no | yes, date <...>, found: <...>
```

Notes:
- Never write a number for "time to roll back" that was not measured. The repository records none.
- A plan for a new form always has an item in the line "Items the push creates".

## 7. Promotion decision record

Fill it when `develop` is promoted to `uat` (or `uat` to `main`) and keep it with the case or release record. The four verdicts are the ones of the promotion check; the algorithm is in [[4. The Three Environments and the Promotion Path]]. `[GUIDANCE]` for the form, `[REPOSITORY RULE]` for the verdicts and actions.

```markdown
# Promotion decision record: <source> to <target>

Run by: <name>     Date and time (UTC): <...>
Tickets expected in this promotion: <list>     Fetched before the check: yes | no (--no-fetch)

## Check output
- Commits only on the target (`source..target`) [MEASURED]: <n>
- Commits the promotion carries (`target..source`) [MEASURED]: <n>
- Of those, commits of tickets not on the list: <n>
- Verdict: BLOCKED | NOTHING | REVIEW | SAFE     Exit code: <0 or 1>
- Last line of the content difference: <text without values>

## Decision (the user decides)
| Verdict | Action in the procedure | Chosen |
|---|---|---|
| SAFE | Pull request completed with Rebase and fast-forward | <yes/no> |
| REVIEW | List the other tickets' commits; the user accepts or waits | <accept | wait> |
| BLOCKED | No rebase and fast-forward; review the difference with the owner, or merge without fast-forward knowing the histories stay different | <owner review | merge no fast-forward | stop> |
| NOTHING | Nothing to promote; go on to the config push | <yes> |

Merge type chosen: <type>     Why: <reason>
Pull request created: no | yes (after approval)

## Freeze
- No other pull request completes into develop, uat or main until this one completes: <started at, ended at>
- After completion: the two heads (`origin/develop`, `origin/uat`) show the same hash: yes | no | not applicable (then stop and tell the user)
- Back-merge needed: no | yes, by the user: <date>

## Open items
- <list>
```

Notes:
- BLOCKED is tested before NOTHING, NOTHING before REVIEW, so a target with extra commits is never reported as "nothing to do".
- A rebased copy of a commit counts as a commit only on the target (same content, different hash). The demo reproduces this.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix E: Environment and Approval Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a DevOps engineer, a PM or BU liaison, a QA engineer, an auditor or a director asks about moving configuration from DEV to UAT to production. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "hypothesis" or "not verified", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27; the release kit scripts behind the production steps are local to each release and were not read in full, so statements about them are the release agent's description. Never add document values, job ids, ticket ids, table names or host names to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Config and where it lives

| Term | Meaning |
|---|---|
| Bundled profile | One JSON file in the service repository that describes one reading of a form (prompt, hints, schema, post-processing rules, layout). Its deployed copy is one item in the profile table |
| Classification profile | A profile for the document-class step. Pushed by its own script into a third table; that script skips existing profiles unless forced |
| Config versus code | Config is a value in a profile or a feature config and is changed by a push. Code is the program that reads it and is changed by a build and a deploy. A change can need either or both, and the order matters (code first) |
| Deployment values | Settings of the cluster and the pipelines (replicas, table names, secret ids, broker). They travel with the code pipelines, not with the config push |
| Feature config | A JSON per country, form, channel and feature that names the profile, the model and options. Deployed as one item per file in the feature-config table. Looked up by exact channel first, then the wildcard channel |
| Mirror and project copies | Copies of the service's profiles and policies kept in the evaluation workspace for experiments. They are never deployed and are synced after a merge, from the merged develop |
| Profile table, feature-config table | The two database tables that the running service reads for profiles and feature configs. Their real names stay out of documents |
| Service setting | A value read from the cloud's application-configuration service. Written by a different script; verify the effective value in the runtime log, not the written one |
| Source of truth | The git file on the merged branch. The database item is the running copy; they are equal only if someone pushed and nobody edited the item since |

### Environments and promotion

| Term | Meaning |
|---|---|
| Back-merge | After a promotion to uat or production, merging the target branch back into the lower branches so that histories do not diverge; done by the user |
| BLOCKED, NOTHING, REVIEW, SAFE | The four verdicts of the promotion check, tested in this order. BLOCKED: the target has commits the source lacks. NOTHING: the target already contains the source. REVIEW: a fast-forward works but commits of other tickets come along. SAFE: the target is an ancestor of the source and every commit belongs to the listed tickets |
| Clean checkout | A checkout of exactly the merged branch (or a pinned commit) with an empty `git status`, used as the source of a push. Never a feature branch or a ticket worktree |
| Drift | A difference between two environments, or between an environment and git, that nobody decided. Found by the parity and comparison scripts, not by reading code |
| DEV, UAT, PROD | The three environments, each with its own tables, login and branch (develop, uat, main). The environment of a push is chosen by the login, not by the script |
| Freeze rule | While a promotion pull request, a back-merge or a release is open, no other pull request completes into develop, uat or main |
| Parity | The state in which two things that should be equal are equal: image, config and input of a failing job against the job that passed. Proven before anyone assigns responsibility |
| Promotion | Moving the code of a lower branch to the next one (develop to uat, uat to main). Config is a separate step after it |
| SIT | An environment that appears in deployment definitions and in the deployment test harness; no workflow document describes it, so this series leaves it out |

### Push mechanics

| Term | Meaning |
|---|---|
| Backup | A local copy of the affected items taken immediately before a push, written by the snapshot script. Kept outside git because it is environment data |
| Constant version stamp | Every item written by the init scripts carries the same version text, so it cannot tell which commit produced an item |
| Dry run | The push scripts' `--dry-run`: prints each put with a payload preview and writes nothing. It shows scope and count, not whether the target is the right environment |
| Exported login | A cloud login exported into the shell session. It decides which environment every script and every test in that shell touches (Case AN) |
| Init scripts | The two push scripts for profiles and feature configs. Plain upserts: no backup, no read-back, no branch check, no environment argument, no delete |
| Pinned backup | The production backup taken once and hashed by the release kit; a second backup would capture a half-pushed state, so replacing it needs the user's decision |
| Read-back | Taking a second backup after a push and diffing it against the first; the proof that exactly the expected keys changed |
| Upsert | Write the whole item whether or not it exists. An upsert never deletes anything |

### Release and evidence

| Term | Meaning |
|---|---|
| Baseline | The same documents sent to production before the code deploy, scored the same way. Valid only if its run time is before "code deployed" |
| BU-reported case | A case reported by the business unit, promoted into a regression pack with its confirmed fields. In a release every such case of the sprint runs 3 times on UAT |
| d_AA, d_PU | The release agent's disagreement measures: the largest pairwise disagreement between UAT repeats per form, and the mean disagreement between production post and the UAT runs. We read them as fractions of compared cells; the kit script was not read |
| Frozen dataset | An immutable version of the ground truth. A release pins the newest frozen version by version, hash and counts, never a draft |
| Gate | A checkpoint G0 to G7 with exit evidence in the release record. A gate is passed only when its exit rows are filled |
| Noise band | The run-to-run disagreement of the same environment, estimated here only from the BU-case repeats |
| Release kit | A folder of scripts local to each release: preflight, backup, dry run, push, verify, rollback, the production regression test and a comparison. Git-ignored; its description is in a tracked file of the templates folder |
| Release record | The state file of a release: refs, dataset pins, backup, timeline, decisions, open items. There is no tracked tool that validates it yet |
| Stable-correct, stable-wrong, unstable | The classes of a UAT cell across three repeats: 3 of 3, 0 of 3, or in between |
| Verdict words | PASS, PASS WITH OPEN ITEMS and ROLLBACK RECOMMENDED in the release agent's G6; PASS, BLOCKED, FINDING (accepted), FINDING (open) and ROLLED_BACK in the release scenario guide. Different documents, different words |

### Rollback

| Term | Meaning |
|---|---|
| Leftover | An item the push created that a put-only restore would not remove. Stated as a hypothesis in this series; the demo models it |
| Rollback plan | The decision made before the push: restore point, who runs it, items to delete by hand, how it is proved |
| Rollback record | The repository's form filled when a rollback is considered or done |
| Rehearsal | Doing backup, change, read-back, restore and read-back in UAT with a harmless ticket, with each step timed |

## FAQ

### Concepts

**1. Why is a config change riskier than a code change?**
It is invisible in code review, it lives in shared mutable state, the last writer wins, and nothing compiles it. Details: [[1. Why Config Changes Hurt More Than Code Changes]].

**2. Which copy does the running service read?**
In the paths we read, the database copy of the profile and of the feature config. The file in git is the source, not what runs. How long a worker keeps a profile in memory was not verified: say "most likely from the next job".

**3. Is there a fallback from the database to the bundled file?**
Not in the extraction paths we read: a missing profile item raises an error. We state no precedence between the two beyond that. For classification: The classification profile table is read only while the service's classification table setting is non-empty; otherwise the files inside the image are used.

**4. What are the three questions before any push?**
Which commit is the source, what is there now, and how do I get back. They are written down before the push, in the change record of [[Appendix A: Templates]].

**5. What is the difference between "merged", "deployed" and "verified"?**
Merged is a git fact. Deployed means the code build and the config push reached that environment. Verified means a real job on that environment proved it. Page 1 treats the gap between them as the main risk.

### Pushing

**6. Does the push script take a backup?**
No. It also does not read back, check the branch, check a clean tree, accept an environment argument or delete anything. The procedure of [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] supplies all of that.

**7. How does the script know which environment to write to?**
It does not. The exported login and the default table names decide. Check the login before every push, and set it inline for one command rather than exporting it.

**8. What does `--dry-run` prove?**
Which items would be put and how many. It does not prove that the target is the environment you mean, that the code is live or that the checkout is the merged branch.

**9. What happens if I omit the filter on the feature-config push?**
Every country and form in the folder is uploaded. A typo in the filter uploads nothing and the script still exits 0 ("nothing to upload"), so read the count.

**10. Why back up immediately before the push and again after?**
The first is the restore point and the second is the read-back. The diff of the two lists the keys that changed; it should be exactly the keys you declared.

**11. Can I push from my ticket worktree if my change is the only one?**
No. The database items are shared by every ticket and session on that environment, and the branch holds its own view of the files. Push from a clean checkout of the merged branch, one ticket at a time.

**12. Is "Uploaded" in the script output evidence?**
No. A new form pushed with only the profile script printed success and the first real job failed (Case AJ). The evidence is the read-back, the comparison with git and one real job.

### Environments and promotion

**13. What does BLOCKED mean and what do I do?**
The target branch has commits the source lacks. Do not use Rebase and fast-forward; review the difference with the owner, or merge without fast-forward knowing that the histories stay different. A rebased copy of a commit is enough to cause it.

**14. Why can uat be ahead of develop?**
Work of another team may exist only on uat, and a merge style that rewrites commits leaves copies with new hashes. We do not assert the current state of the branches; run the promotion check.

**15. Is production read-only for the assistant?**
By rule and by a hook, the assistant does not run the production push and restore scripts. Whether the production login itself is a read-only cloud role was not verified from the repository. Treat it as procedural until DevOps confirms.

**16. Do the trace and snapshot scripts work against production?**
Their parsers accept `prod`; the release agent says they support only DEV and UAT. The sentence in the agent file is out of date against the scripts; whether they work with the production login was not tested.

### Release and gates

**17. What decides that a release is good enough?**
The user, on evidence: the regression gate, the BU gate of 3 of 3 per confirmed field, the production baseline and the G6 post-deployment comparison. The assistant prepares and recommends; it does not decide.

**18. Why is the post-deployment threshold called lenient?**
Our reading: the allowance uses a maximum over repeats while the comparison uses a mean, and the noise band is known only from the BU-case repeats. This is our reading of the text, not a statement in the agent file. See [[Appendix D: Release Gate Catalogue]].

**19. What if a document has no UAT repeats?**
The release agent writes "cannot tell run-to-run variation from a change": neither a regression nor a pass. Only BU-confirmed fields with 3 repeats decide pass or fail.

**20. Why must the baseline be taken before the code deploy?**
A baseline after the deploy measures the new code, so it cannot say what production did before. The run time must be earlier than "code deployed".

**21. Which verdict words do I use?**
Name the document you follow. The release agent's G6 uses PASS, PASS WITH OPEN ITEMS and ROLLBACK RECOMMENDED; the scenario guide uses PASS, BLOCKED, FINDING (accepted), FINDING (open) and ROLLED_BACK.

**22. May I write "flaky" or "no regression"?**
Not without proof. The release agent bans accident, flaky, model drift, not our fault, proven, verified and no regression unless the evidence supports them. An unexplained failure is "not identified" (Case AO).

### Rollback and limits

**23. How long does a rollback take?**
Unknown. No document or record we read states a time. Measure it in a rehearsal; do not quote a number.

**24. Does a restore remove items that the push created?**
Hypothesis: no, because a put-only restore does not delete. A keyword search of the kit's helper found a put call for the restore and no delete call; that is not a full read. Plan to delete such items by hand and prove it with a read-back, and ask DevOps.

**25. Is there an automatic rollback or a real item version?**
No. Both were planned and not built. Every item carries the same version text.

### Governance

**26. Who may change Jira statuses?**
Only the user confirms each status change, one step at a time in the fixed sequence REQUIREMENT DONE, In Progress, Dev Test, Dev Done. What happens to Jira after production is a team rule: the agent asks.

**27. What if the notes and the script disagree?**
The script wins, and the note gets a ticket (Case AT). Say "at the time of writing" when you quote either.

**28. Can I quote how many production pushes are pending?**
No. It changes daily and is not recorded in this series. Keep a dated list of merged and not pushed changes per environment.

**29. Does the demo prove the real scripts are safe?**
No. It models the procedure and the failures; every value is SIMULATION. It mirrors the real promotion check by comparing verdicts, and it models the push and restore, not the real database.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Release Gate Catalogue]]

> AI reader note: this page lists the real commands that matter for moving config from DEV to UAT to PROD (the two push scripts, the profile check, the deployed-config comparison, the backup and diff script, the promotion check, the pull-request script, the job trace, the deployment test suite), the release kit scripts as the release agent names them, and every command of the release gate demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings; none was run for this page, because several write to a cloud resource, send real documents or create a pull request. Demo commands were all run. Every command that writes to a cloud resource is marked "user runs this": the assistant prepares it and asks first. Never paste document values, job ids, table names or host names from a command's output into chat, tickets or documents.

---

## Conventions

- Paths of production scripts are relative to the workspace root. The two push scripts, the profile check and the comparison live in the service repository (`OCR_AWS/vision-document-ocr-service/scripts/`) and are run from that repository's root with its own virtual environment (the default `--config-root` values are relative to that root). The backup, promotion, pull-request and trace scripts live in `ocr_eval_projects/scripts/bugfix/` and run with the project Python, `ocr_eval_mlflow/.venv/bin/python` (`PY` below).
- Exit codes: `0` success. A script that ends with an uncaught exception (for example a missing file) exits `1` with a traceback. `argparse` errors exit `2`. Where a script uses another convention, the entry says so.
- Two columns decide whether to run a command: **Changes anything?** (does it write a file, a cloud item, a pull request or send a document?) and **Who runs it**. The marks:
  - **Read-only**: reads files or the cloud and prints. Nothing is written except where the entry says so.
  - **Writes local files**: reads the cloud, writes a local folder (git-ignored case evidence or `/tmp`).
  - **WRITES to the cloud**: changes shared state. **User runs this** (or the assistant after an explicit approval for DEV and UAT, per the bug-fix procedure; production only by the user).
  - **Creates real jobs**: sends documents to a deployed service. Ask first.
- Commands that read AWS need a valid SSO session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). Profile names, regions, table names, hosts and keys come from the project's `bugfix_profile.json`, from the script's defaults or from the service `.env`; they are deliberately not repeated here.
- The environment is chosen by the login, not by the script (except where an `--env` option exists): see [[4. The Three Environments and the Promotion Path]]. Check which login is active in the shell before any command that writes.
- Verdict words differ between documents: see [[Appendix D: Release Gate Catalogue]].

### Which command, when

| You want to know | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Is the promotion `develop` to `uat` safe? | `uat_promote_check.py` | Read-only (fetches `origin` unless `--no-fetch`; optionally writes the description file) | Assistant |
| What is in the environment now, before a push? | `config_snapshot.py backup` | Writes local files; reads both config tables | Assistant after approval |
| What would a push upload? | `init_dynamodb.py --dry-run`, `init_feature_config.py --dry-run` | Read-only (prints, writes nothing) | Assistant after approval |
| Push a profile or feature configs | `init_dynamodb.py`, `init_feature_config.py` without `--dry-run` | **WRITES to the cloud** | **User runs this** (assistant only after the approvals of the procedure) |
| What did a push change? | `config_snapshot.py backup` again, then `config_snapshot.py diff` | Writes local files; the diff reads only local files | Assistant |
| Does a profile item equal the repository file? | `check_dynamodb.py --compare-local` | Read-only (reads one table) | Assistant |
| Do the feature configs and their profiles equal git? | `compare_deployed_config.py` | Read-only (reads both tables) | Assistant |
| Why did one job do what it did? | `trace_job.py` | Writes local files; reads logs (and one job record with `--result`) | Assistant |
| Does the deployed endpoint work? | `test_deployment.py` | **Creates real jobs** | **User runs this**, never production without approval |
| Open the pull request | `open_pr.py` (dry run), then `--confirm` | `--confirm` creates a pull request | **User approves**; assistant creates only after approval |
| Production backup, push, verify, restore | The release kit scripts `02` to `06` | `04` and `06` WRITE to the cloud | **User runs this** |
| What does the push procedure look like, runnable? | `run_demo.py safe-push` (demo) | Read-only to anything real | Anyone |

## Production commands

### A. `OCR_AWS/vision-document-ocr-service/scripts/init_dynamodb.py`: push one bundled profile

Purpose: put one bundled profile file into the profile table. It writes a whole item (`config_type` = `bundled_profile`, `config_key` = the profile id, `profile_id`, `enabled` true, `version` the text `1.0`, `payload`); floats are stored as decimals. Method and limits: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]].

```
cd OCR_AWS/vision-document-ocr-service
python scripts/init_dynamodb.py --profile-id <profile_id> --dry-run
```

| Option | Meaning | Default |
|---|---|---|
| `--profile-id` | Profile to upload (the file `bundled_profiles/<id>.json` under the config root) | A default profile id exists in the script: leave the option out only on purpose |
| `--config-root` | Folder that contains `bundled_profiles/` | `app/pipeline/resources` (relative to the current folder) |
| `--table-name` | Target table | The script's default table name |
| `--region` | Target region | The script's default region |
| `--dry-run` | Print each put with a 120-character payload preview; write nothing | off |
| `--create-table` | Create the table first (idempotent: "already exists" is a warning) | off |

Changes anything? **WRITES to the cloud** unless `--dry-run`. User runs this. It has no environment argument: the exported credentials (the default credential chain) and the table name decide the target. It does not back up, read back, check the git branch or the clean tree, or delete anything. It stamps every item with the same version text. After the run it prints a reminder that feature configs are a separate table and script. Exit `0` when done; a missing profile file raises an uncaught `FileNotFoundError` (exit `1`, traceback).

### B. `OCR_AWS/vision-document-ocr-service/scripts/init_feature_config.py`: push feature configs

Purpose: put the feature-config files of one `<country>#<doc_type>` folder (or of all folders) into the feature-config table. Each file `<channel>#<feature_id>.json` becomes one item (`pk` = `<country>#<doc_type>`, `sk` = `<channel>#<feature_id>`, plus `country`, `channel`, `doc_type`, `feature_id`, `config`, `enabled` true, `version` the text `1.0`).

```
cd OCR_AWS/vision-document-ocr-service
python scripts/init_feature_config.py --filter <country>#<doc_type> --dry-run
```

| Option | Meaning | Default |
|---|---|---|
| `--filter COUNTRY#DOCTYPE` | Upload only this folder: an **exact folder name**. Without it **every** country and form in the folder is uploaded | none (all) |
| `--config-root` | Folder that contains the `<country>#<doc_type>/` folders | `app/pipeline/resources/feature_configs` |
| `--table-name`, `--region` | Target table and region | The script's defaults |
| `--dry-run` | Print each put with a 100-character config preview; write nothing | off |
| `--create-table` | Create the table first (idempotent) | off |

Changes anything? **WRITES to the cloud** unless `--dry-run`. User runs this. Same absences as the profile script (no environment argument, backup, read-back, branch check, delete). Directories or files whose names lack the `#` are skipped with a warning on stderr. Exit codes: `1` if the config root does not exist; **`0` when no file matched** ("nothing to upload"), so a typo in `--filter` exits 0; otherwise `0` when done.

### C. `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py`: check one profile item

Purpose: read one profile item and check that it exists, that its `profile_id` equals its key, that `enabled` is true, that the version is not empty and the payload is not empty and is a dictionary or valid JSON; with `--compare-local` also compare the payload with the repository file and name the first differing top-level keys.

```
cd OCR_AWS/vision-document-ocr-service
python scripts/check_dynamodb.py --profile-id <profile_id> --compare-local
```

| Option | Meaning | Default |
|---|---|---|
| `--profile-id` | Profile to check | A default profile id exists in the script |
| `--config-root` | Folder that contains `bundled_profiles/` | `app/pipeline/resources` |
| `--table-name`, `--region` | Table and region | The script's defaults |
| `--compare-local` | Compare the payload with the local file | off |

Changes anything? Read-only (one `get_item`). It has no option for a login or an environment: the exported credentials decide. It covers profiles only, not feature configs. Exit `1` if any error was found, `0` otherwise (a missing local file under `--compare-local` is a warning and still exits `0`); a missing profile file in the config root raises an uncaught exception (exit `1`).

### D. `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py`: feature configs and their profiles against git

Purpose: compare the feature configs of one country and form, and every profile they reference (`profile_id`, `secondary_profile_id`), between a local source and the deployed tables. Before trusting any metric as "production behaviour", run it.

```
cd OCR_AWS/vision-document-ocr-service
python scripts/compare_deployed_config.py --profile <sso-profile> --country <c> --doc-type <d> --git-ref HEAD
```

| Option | Meaning | Default |
|---|---|---|
| `--profile` | AWS profile to use (required); the script sets it for itself | none |
| `--country`, `--doc-type` | The form to compare (required) | none |
| `--git-ref` | Read the local side from this git ref; without it the **working tree is read, uncommitted edits included** | working tree |
| `--region`, `--feature-table`, `--profile-table` | Overrides | The service settings |

Changes anything? Read-only. It imports the service code, so run it with the service's own Python. Long values are printed as length and a short hash. Exit `0` identical, `1` differences, `2` cannot read (no local feature configs, credentials, network, permissions). The output line `local=... deployed=...` names the tables: do not paste it outside the case evidence.

### E. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff

Purpose: before and after a push. `backup` scans both config tables of the named environment, keeps the items whose canonical JSON contains the filter text, and writes one file per table into the case evidence folder. `diff` compares two such folders by item key. The environment's tables and SSO profile come from the project's `bugfix_profile.json`.

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env uat --ticket <TICKET> --filter <profile id or country#form> --label before
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env uat --ticket <TICKET> --filter <same> --label after
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <before folder> <after folder>
```

| Option | Meaning | Default |
|---|---|---|
| `--project` (global) | Project registered in `ocr_eval_projects` | `vision_document_ocr` |
| `backup --env` | `dev`, `uat` or `prod` (required) | none |
| `backup --ticket` | The case folder that receives the backup (required) | none |
| `backup --filter` | Substring that must appear in the item JSON (required): a profile id or `<country>#<form>` | none |
| `backup --label` | Word in the folder name | `before` |
| `diff LEFT RIGHT` | Two backup folders | none |

Changes anything? `backup` reads the whole of both tables (a paged scan; its duration was not measured) and writes `config_<label>_<env>_<timestamp>/` with one JSON file per table under the case's git-ignored `evidence/` folder; it prints only item counts and paths. `diff` reads only local files and prints one JSON object with three lists (`only_left`, `only_right`, `changed`) and never prints values; both tables' files are merged into one set of three lists. Exit: `backup` `0`; `diff` `0` when all three lists are empty, `1` otherwise. The release agent says this script supports only DEV and UAT; the parser accepts `prod`, which was not tested here.

### F. `ocr_eval_projects/scripts/bugfix/uat_promote_check.py`: the promotion check

Purpose: can `develop` be promoted to `uat` with Rebase and fast-forward? Algorithm, verdict order and the reason `uat` can be ahead: [[4. The Three Environments and the Promotion Path]]. The logic lives in `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py`.

```
PY ocr_eval_projects/scripts/bugfix/uat_promote_check.py --repo OCR_AWS/vision-document-ocr-service --tickets <T1,T2> [--write-description /tmp/uat_pr.md]
```

| Option | Meaning | Default |
|---|---|---|
| `--repo` | Service repository clone whose `origin` is the remote (required) | none |
| `--source`, `--target` | Refs to compare | `origin/develop`, `origin/uat` |
| `--tickets` | Comma-separated ticket keys expected in this promotion; commits whose subject keys do not intersect the list are printed as `[other ticket]` and give REVIEW | none (then no REVIEW) |
| `--no-fetch` | Do not fetch `origin` first | off (it fetches) |
| `--write-description PATH` | Write the pull request description (cut to 4000 characters, at most 40 promoted commits listed) | none |

Changes anything? Read-only for the repository content: it runs `git fetch origin` (updates remote-tracking refs, contacts the remote) unless `--no-fetch`, and `git log`, `rev-parse` and `diff --stat`. It writes a file only with `--write-description`. Exit `0` SAFE or REVIEW, `1` BLOCKED or NOTHING; a git failure raises an exception (exit `1`). The verdict order is BLOCKED, NOTHING, REVIEW, SAFE. Ticket keys are found by a pattern of 2 to 6 capital letters, a hyphen and digits.

### G. `ocr_eval_projects/scripts/bugfix/open_pr.py`: create a pull request (dry run by default)

Purpose: create the Azure DevOps pull request after the user approves. By default nothing is created.

```
PY ocr_eval_projects/scripts/bugfix/open_pr.py --repo OCR_AWS/vision-document-ocr-service --source <branch> --target <branch> --title "<title>" --description-file /tmp/pr.md
PY ocr_eval_projects/scripts/bugfix/open_pr.py ... --confirm
```

| Option | Meaning | Default |
|---|---|---|
| `--repo` | Local clone whose `origin` is the pull request repository (required) | none |
| `--source` | Source branch (required) | none |
| `--target` | Target branch | `pull_request_target` of the project's `bugfix_profile.json` |
| `--title`, `--description-file` | Title and description text file (required) | none |
| `--project` | Project registered in `ocr_eval_projects` | `vision_document_ocr` |
| `--confirm` | Really create the pull request | off |

Changes anything? Without `--confirm`: **dry run**: it builds the request, prints `[DRY-RUN] <repository>: <source> -> <target>, description N/4000 characters` and exits `0`; it makes no network call. With `--confirm`: **creates a pull request** with the stored git credential (never printed) and prints its id. **User approves first.** For a release the merge type is chosen by the user (page 5); this script sets none.

### H. `ocr_eval_projects/scripts/bugfix/trace_job.py`: one job's trace

Purpose: read the log events of one job into the case evidence folder and print marker counts. Needed for the parity proof of page 5 (compare a failing job with the real UAT job).

```
PY ocr_eval_projects/scripts/bugfix/trace_job.py --env uat --job <job id> --ticket <TICKET> [--label <word>] [--days 30] [--result]
```

| Option | Meaning | Default |
|---|---|---|
| `--env` | `dev`, `uat` or `prod` (required) | none |
| `--job` | Job or trace id (required) | none |
| `--ticket` | Case that receives the evidence (required) | none |
| `--days` | How far back to search | 30 |
| `--label` | Suffix of the events file | none |
| `--result` | Also read the full stored result of the job (a `get_item`) and save it to `/tmp/<ticket lowercase without hyphen>_scratch/` | off |

Changes anything? Writes local files only; it reads the log group and, with `--result`, one job record. The events file and the result file hold document values: keep them out of chat and out of git. Exit `0`; `2` if no events were found (try another environment; DEV logs expire). The release agent says this script supports only DEV and UAT; the parser accepts `prod`.

### I. `OCR_AWS/vision-document-ocr-service/scripts/test_deployment.py`: the deployment test suite

Purpose: submit test documents to a deployed endpoint, poll for results and validate them; also a classification test. It acquires a token with an API key that comes from environment variables (`DEPLOYMENT_TEST_<ENV>_API_KEY`) or the service `.env`.

```
cd OCR_AWS/vision-document-ocr-service
python scripts/test_deployment.py --env uat --verbose
```

| Option | Meaning | Default |
|---|---|---|
| `--env` | `dev`, `sit`, `uat`, `prod` or `local` | `dev` |
| `--config` | The environment config file | `tests/deployment_tests/config.json` |
| `--test-data` | Folder of test images (git-ignored) | `tests/deployment_tests/test_data` |
| `--output-file` | Where to save the JSON report | auto-named in `tests/deployment_tests/results/` |
| `--verbose` | DEBUG logging | off |
| `--skip-extraction`, `--skip-classification` | Skip one part | off |

Changes anything? **Creates real jobs** on the environment (and a local report). User runs this; against production only for an exact, approved run. Exit `1` if configuration or authentication fails or the overall status is FAIL; `0` otherwise, including PARTIAL and review statuses (timeouts do not fail the run). In the code we read, only three form types are looked up for test images (the folder README lists more). It passes only if the deployed code and config are what you think: it is a check of the whole path, not of one table.

### J. The release kit scripts (as the release agent names them)

The release kit is a folder of scripts that is local to each release. This series did not read it: the entries below restate the release agent's text (`.github/agents/uat-to-prod-deploy.agent.md`, phases G5 and G6) and nothing more.

| Script | What the agent says it does | Who runs it |
|---|---|---|
| `02_backup_prd.sh` | Read-only scan; the pre-push backup is **pinned once** (`PINNED_BACKUP`); replacing it needs `--new` and the user's decision | Assistant may prepare; production access is the user's |
| `03_dryrun_push.sh` | Checks out the git ref in `env.sh` and **pins its commit** (`CONFIG_SHA`); the push and verify scripts refuse any other commit | Assistant prepares, the user reviews the dry run |
| `04_push_config.sh` | The push; **typed confirmation `PUSH-PRD`** | **User runs this** |
| `05_verify.sh` | Must print `VERIFY PASSED` (profiles and feature configs) | The user (a hook denies the agent the push and restore scripts) |
| `06_rollback.sh` | Restores the pinned pre-push backup after a dry run; **typed confirmation `RESTORE-PRD`** | **User runs this** |
| `run_all.sh` | Chains the read-only steps; its single approval covers the sequence only when the user runs it | User |

What happens to items that the backup does not hold is not documented in the agent text: see [[7. Rollback and Its Honest Limits]].

### What this page could not verify

- The production commands were not run: the two push scripts, the pull-request script with `--confirm`, the deployment tests and the trace write or create something; the read-only ones need credentials. Their behaviour comes from reading the code.
- The release kit scripts were not read; their names, typed words and behaviour are the release agent's description.
- Whether `config_snapshot.py` and `trace_job.py` work against the production profile was not tested (they accept `prod`; the agent says otherwise).
- The length of a table scan, the length of a rollback and how long a worker keeps a profile were not measured.
- Other scripts exist (`push_classification_profiles.py`, `init_appconfig.py`, `verify_dev_uat_parity.py`); they are described in [[3. The Config Layers and What Each One Needs]] and [[4. The Three Environments and the Promotion Path]] and are not covered here.

## Demo commands

All demo commands run from the `release_gate_demo/` folder with the standard library only, and change nothing outside the demo's `work/` folder. Use `python3 -B` so that no `__pycache__` folders are written. The entry point is `python3 -B tools/run_demo.py <subcommand>`. A leading `--work <folder>` (or the environment variable `DEMO_WORK`) moves the state folder (default `./work`). Output is deterministic. **SIMULATION: every store, commit, ticket letter and number is invented.**

Exit codes of the demo: `0` ok, PASS, SAFE, verified, identical; `1` refused, FAIL, BLOCKED, NOTHING, differences, leftovers; `2` bad usage (unknown name, missing option, missing evidence folder; `run_demo.py` with no subcommand); `3` undecided (the gate with too few repeats, `check_parity.py` skipped). The tools of the demo write only into `work/`; `capture_expected.py` is the only one that writes outside it (`EXPECTED_OUTPUT.md`).

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The world after a fresh start | `run_demo.py reset`, `run_demo.py state` | 0 |
| The seven promotion histories | `run_demo.py scenarios` | 0 |
| A promotion check | `run_demo.py promote [--scenario NAME] [--tickets A,B]` | 0, 1, 2 |
| Branch operations (checkout, fast-forward, merge, edit) | `run_demo.py git ...` | 0, 1, 2 |
| An unguarded push | `run_demo.py push profile|features --login ENV ...` | 0, 1, 2 |
| The safe wrapper | `run_demo.py safe-push --env ENV --login ENV --ticket T ...` | 0, 1, 2 |
| A backup and a diff | `run_demo.py snapshot backup|diff` | 0, 1, 2 |
| Drift and a profile check | `run_demo.py parity envs|git|check` | 0, 1, 2 |
| A simulated job or code deploy | `run_demo.py job run|deploy-code` | 0, 1, 2 |
| A restore and its leftovers | `run_demo.py rollback --login ENV --backup FOLDER` | 0, 1, 2 |
| The regression gate | `run_demo.py gate run|list|worked-example` | 0, 1, 2, 3 |
| The seven faults | `run_demo.py faults [name|list|all]` | 0, 1, 2 |
| The whole story | `run_demo.py walkthrough` | 0, 1 |
| Demo against the real promotion library | `check_parity.py` | 0, 1, 3 |

### `run_demo.py reset` and `state`

`reset` rebuilds the synthetic world in `work/` (repository `repo.json`, three stores, removes `evidence/`) and prints three lines. `state` prints the branch tips with commit counts, the checkout and the number of uncommitted edits, and per environment the item counts and the code features it supports. Neither takes options and both ignore `--help` (`reset --help` rebuilds the world). Exit `0`.

### `run_demo.py scenarios`

No options. Lists the seven promotion histories: `safe`, `review`, `nothing`, `blocked_rebased_copy`, `blocked_uat_only`, `merged_no_ff`, `after_back_merge`. Exit `0`.

### `run_demo.py promote`

The demo of `uat_promote_check.py`. Verdict order BLOCKED, NOTHING, REVIEW, SAFE; commits only on the target are `source..target`; promoted commits are `target..source`.

| Option | Meaning | Default |
|---|---|---|
| `--scenario NAME` | Run on a named history instead of the world (not shown by `promote --help`); sets `--tickets` for that scenario unless you pass it | none |
| `--source`, `--target` | Branches | `develop`, `uat` |
| `--tickets` | Comma-separated tickets expected; others are `[other ticket]` | none |
| `--repo` | JSON repository file | `<work>/repo.json` |
| `--no-fetch` | Accepted for parity; the demo never fetches | off |
| `--write-description` | Write the pull request description | none |

Exit `0` SAFE or REVIEW, `1` BLOCKED or NOTHING, `2` unknown scenario or bad usage.

### `run_demo.py git`

A tiny git simulation on `work/repo.json`. Subcommands: `log [BRANCH]` (default: all three), `state`, `checkout BRANCH`, `ff TARGET SOURCE` (a pull request completed with Rebase and fast-forward; refused with exit `1` when the target has commits the source lacks), `merge TARGET SOURCE [--no-ff]` (`--no-ff` always adds a merge commit), `edit PROFILE_ID KEY VALUE` (an uncommitted edit in the checkout). Exit `0`; `1` for a refused fast-forward; `2` for an unknown branch or profile.

### `run_demo.py push profile` and `push features`

Demo of the two init scripts: whole-item put, constant version `1.0`, no backup, no read-back, no branch check, no delete.

| Option | Meaning | Default |
|---|---|---|
| `--login dev\|uat\|prod` | **Demo device:** stands for the exported login that decides the target (the real scripts have no such option); required | none |
| `--dry-run` | Print the puts and write nothing | off |
| `profile --profile-id ID` | The profile to push | `form_a.profile_v1` |
| `features --filter COUNTRY#DOCTYPE` | Exact folder name; all folders if omitted | none (all) |

Exit `0` done or dry run; `1` profile file missing, or no feature config found (the real feature script exits `0` in that case); `2` bad usage.

### `run_demo.py safe-push`

The safe wrapper: a **DEMO CHOICE**, not a repository script. Nine steps: 1 login equals the environment, 2 clean checkout of the target branch (`develop` for dev, `uat` for uat, `main` for prod), 3 scope declared (profile id and feature folder, both in the checkout), 4 the code the profile needs is live (the profile's `needs_code`), 5 dry-run diff (new, changed, unchanged), 6 backup, 7 push, 8 read-back diff equals the dry-run diff and each stored item equals its file, 9 one strict simulated job.

| Option | Meaning | Default |
|---|---|---|
| `--env dev\|uat\|prod` | The environment (required) | none |
| `--login dev\|uat\|prod` | The exported login (demo device; required) | none |
| `--ticket T` | Ticket label, names the evidence folder (required) | none |
| `--profile-id ID` | The profile | none (step 3 refuses without it) |
| `--filter COUNTRY#DOCTYPE` | The feature folder | none (step 3 refuses without it) |
| `--confirm` | Perform steps 6 to 9 | off: dry run, stops after step 5 |

Exit `0` verified, or dry run; `1` refused before the write (nothing written) or verification failed after it (the write happened; the report names the backup); `2` bad usage.

### `run_demo.py snapshot`

| Command | Options | What it does |
|---|---|---|
| `snapshot backup` | `--env` (required), `--ticket` (required), `--filter` (required, repeatable: a substring of the item JSON), `--label` (default `before`) | Writes `evidence/<ticket>/config_<label>_<env>/` with one file per table and a manifest; prints the counts. No timestamp in the name |
| `snapshot diff LEFT RIGHT` | two evidence folders (paths relative to `work/` or absolute) | Prints `only_left`, `only_right`, `changed` for profiles and for features; never values |

Exit: `backup` `0`; `diff` `0` identical, `1` differences; `2` bad usage.

### `run_demo.py parity`

Read-only audits; never writes to a store.

| Command | Options | What it does |
|---|---|---|
| `parity envs LEFT RIGHT` | two of `dev`, `uat`, `prod` | Items only on one side, items that differ (key names and a short hash), and different code support |
| `parity git --env ENV [--ref BRANCH]` | `--ref`: a branch; without it the working tree of the checkout, uncommitted edits included | Environment against git |
| `parity check --env ENV --profile-id ID [--compare-local]` | | Item exists, key, `enabled`, version, payload; with `--compare-local` equal to the file. Covers the profile only |

Exit `0` identical or passed, `1` differences or failed, `2` cannot read.

### `run_demo.py job`

| Command | Options | What it does |
|---|---|---|
| `job run` | `--env` (required), `--profile-id` (required), `--filter COUNTRY#DOCTYPE` (required), `--mode service\|local` (default `service`) | The simulated job. `service` is strict: profile item present and enabled, integer keys really integers, needed code live, both feature configs present. `local` is lenient: reads the files of the checkout, coerces numbers, ignores code support |
| `job deploy-code` | `--env`, `--feature` (both required) | Marks a code feature as supported by that environment |

Exit `0` pass, `1` fail, `2` bad usage.

### `run_demo.py rollback`

The restore tool: a **DEMO CHOICE** that follows the hypothesis of page 7. Default is a dry run.

| Option | Meaning | Default |
|---|---|---|
| `--login ENV` | The exported login (demo device); must equal the environment of the backup | required |
| `--backup FOLDER` | The "before" evidence folder of the push | required |
| `--post FOLDER` | The read-back ("after") folder of the same push; lets the tool refuse a stale backup | none (then "stale check: NOT POSSIBLE") |
| `--confirm` | Perform the writes | off |
| `--delete-leftovers` | The manual step that stands for a raw cloud delete: remove items the push created | off |
| `--allow-stale` | Restore although items changed after the push | off |

Exit `0` restored clean (or a dry run with nothing to report), `1` refused, or leftovers remain, or a dry run that found leftovers or stale items; `2` bad usage or an evidence folder without a manifest.

### `run_demo.py gate`

| Command | Options | What it does |
|---|---|---|
| `gate list` | none | The six scenarios: `pass`, `confirmed_flip`, `drift`, `lenient_noise`, `no_repeats_signal`, `two_repeats` |
| `gate run` | `--scenario NAME` (default `pass`) | Evaluates the three clauses: `d_PU <= d_AA + max(1 pp, 2 cells)`; no confirmed field correct to wrong; flips `<= ceil(d_AA x stable cells)` |
| `gate worked-example` | `--cells N` (400), `--daa-cells N` (6), `--dpu-cells N` (9), `--stable N` (390) | The arithmetic of the page 5 example from counts (ILLUSTRATIVE). Prints clause 1 and the flip limit |

Exit of `gate run`: `0` PASS, `1` FAIL, `2` unknown scenario, `3` UNDECIDED (fewer than 3 UAT repeats). `gate worked-example` always exits `0`, even when it prints "FAILS" for clause 1.

### `run_demo.py faults`

`faults [name|list|all]` (default `all`): `missing_feature_config`, `wrong_value_type`, `wrong_branch`, `stale_backup`, `filter_omitted`, `pushed_before_code`, `leftovers_after_restore`. Each fault rebuilds the `work/` folder and runs a naive and a guarded variant. Exit `0` when the fault reproduced and was caught as designed, `1` otherwise, `2` for an unknown name.

### `run_demo.py walkthrough`

No options. Runs the 20 steps of the story (reset, promotion check, fast-forward, code before config, three pushes to uat and three to prod, parity, gate, three rollback steps) in `work/` and prints the exit code of each. Exit `0`; `1` if any step returns an unexpected code.

### Helpers

| Command | What it does | Exit |
|---|---|---|
| `python3 -B tools/capture_expected.py` | Re-runs every command of `EXPECTED_OUTPUT.md` in a fresh temporary folder and rewrites the file (the only demo command that writes outside `work/`) | 0 |
| `python3 -B tools/capture_expected.py --check` | Prints PASS or FAIL without writing | 0 PASS, 1 out of date |
| `python3 -B tools/check_parity.py [--real-src FOLDER]` | Builds each promotion history as a real git repository in a temporary folder, runs the real `uat_promote.assess(..., fetch=False)` and compares verdict, commits only on the target, promoted and other-ticket commits. `--real-src`: per its help text, a folder that contains `ocr_eval_projects/uat_promote.py` (not tested; the default finds the real file under `ocr_eval_projects/src/` by walking up) | 0 all agree, 1 mismatch, 3 skipped (real file or git not found) |

### The tests

```
python3 -B -m unittest discover -s tests
```

106 tests, about 7 seconds, exit `0` when all pass.

### Small oddities of the demo

- `reset` and `state` ignore `--help` and run (so `reset --help` rebuilds the world).
- `promote --help` does not mention `--scenario`; `run_demo.py` strips it before the tool sees the options.
- `gate worked-example` always exits `0`; read its text for "holds" or "FAILS".
- `parity envs uat uat` prints the line "only in uat" twice (the left and the right side have the same name).
- `push features` with no matching folder exits `1`; the real script exits `0` ("nothing to upload"). The demo's `--help` says "nothing to upload" exits `1`.
- A step-2 refusal of `safe-push` happens before the scope is checked: with an uncommitted edit in the checkout, every scope error is masked until the checkout is clean.

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[9. Live Demo: The Release Gate Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Release Gate Catalogue]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Release Gate Catalogue

# Appendix D: Release Gate Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Environment and Approval Rules]]

> AI reader note: this is the single list of the production release gates G0 to G7, with for each gate its purpose, its exit evidence, who approves, what blocks it and which form holds the evidence; the threshold formulas of the regression and post-deployment checks; and the verdict words of the two documents that use them. Everything about the gates comes from the release agent (`.github/agents/uat-to-prod-deploy.agent.md`), the documents of the release folder templates and `docs/guide/releases-and-deployments.md`, read on 2026-11-27. These are repository rules; where this page gives a reading or an opinion it says "our reading" or "guidance". The release kit scripts behind the steps were NOT read as code (section 8 says exactly what was read). Do not claim that a gate "passed" for a real release unless the release record has its exit rows filled. Never add document values, job ids, ticket ids, pull request numbers, table names, account ids or host names.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in the release agent, a template of the release folder or the release guide | "the release agent says", `[RULE]` |
| Series guidance | Our advice, which a team may change | "guidance", `[GUIDANCE]` |
| Demo choice | Made only for the synthetic demo | "SIMULATION" or "demo choice" |

## 2. The gates at a glance

| Gate | Purpose | Who approves or decides | Main blocker | Form that holds the evidence |
|---|---|---|---|---|
| G0 Intake and git state | Name the release, open the record, confirm health checks | The user answers the four-line start reply | Health checks fail, or the workspace is not clean and the user has not decided | Release record |
| G1 Scope and readiness | Know which commits and which config go to production | The user: unlisted commits, merge type, config scope per item | A commit of no listed ticket; a production-only commit that conflicts; develop-only work that would be promoted | Scope and ticket matrix, release record |
| G2 UAT regression gate | Pin the data, run the evidence, take the baseline | The user approves the run plan and its cost | A newer frozen dataset than the pin; fewer than 3 runs; a repeat that would reuse saved results | Run inventory, BU gate sheet, component cross-check |
| G3 Findings | Explain every BU field that is not 3 of 3 | The user chooses option A, B, C or D | The scorer not ruled out; production better than UAT on a confirmed field | Finding (one per field), decision log |
| G4 Reports and go/no-go | Show the evidence; the user releases or not | The user marks the report FINAL and records go or no-go | A report with adjectives, banned words or numbers without a run id | Pre-deployment report, decision log, approval log |
| G5 Deployment | Code live, config pushed, read back | The user: pull request and merge type, code deploy, config push | The backup is not pinned, or the config commit differs from the pinned one | Checklist, dry-run summary, push log, verify output |
| G6 Post-deployment | Production behaves like UAT, or roll back | The user records the verdict | VERIFY FAILED, a confirmed-field regression, a new error pattern, failed jobs | Post-deployment report, rollback record |
| G7 Closeout | Back-merge, record lessons, re-check health | The user performs the back-merges | Health checks fail again; worktrees or files not cleaned | Lessons entry, closeout |

Rule `[RULE]`: a gate is passed only when its exit rows are filled in the release record. The release record is the state file; a machine check of it is a planned improvement, not built.

## 3. Gate by gate

### G0: Intake and git state

| Item | Content |
|---|---|
| Purpose | Fix the release id and baseline of the repositories; confirm the tools and tests are healthy before the release starts |
| Evidence required | A release folder and release record opened with refs and tool version; health checks recorded (the three test suites, the config-copy check, the workspace-map check and the docs check); the scorer commit for list fields confirmed present |
| Who approves | The user, by answering the four-line start reply: scope (tickets, forms), gates to run, decisions needed, approvals needed |
| What blocks | A dirty workspace repository the user has not accepted; a failing health check reported but not understood |
| Rules `[RULE]` | Never commit on the service repository's develop, main or uat; any change to the service repository goes to a feature branch and a pull request to develop, with approval |

### G1: Scope and readiness (read-only)

| Item | Content |
|---|---|
| Purpose | Establish exactly what would reach production |
| Evidence required | The preflight output: commits `origin/main..origin/uat`, production-only commits, a test merge, develop-only commits (must not be promoted; named), infrastructure files changed (expected none), config files changed. Every commit mapped to a ticket. Per ticket: case validated, UAT job, Jira status. Affected forms and which have a dataset. The config push scope decided per item, with the release files compared against the backup of live production |
| Who approves | The user: any commit of an unlisted ticket, the merge type, whether out-of-scope config items (other countries) are pushed |
| What blocks | A commit that belongs to no listed ticket; production-only commits (they force "Merge, no fast-forward", never a squash); develop-only work that would be promoted; a form of another country without its owner's approval |
| Rule `[RULE]` | Rebase and fast-forward only when `uat` contains all of `main`; the push scripts push all profiles and all feature configs of the chosen ref, so scope is decided, not assumed |

### G2: UAT regression gate

| Item | Content |
|---|---|
| Purpose | Show that the newest frozen data still passes on UAT, that every BU-reported case passes 3 of 3, and that a production baseline exists before the deploy |
| Evidence required | Dataset pins (version, ground-truth hash, documents with ground truth, n of N); the run inventory with distinct job ids per repeat and reused results equal to 0; the full release set run once on UAT; every promoted BU case run 3 times (separate run ids); the production baseline run before "code deployed"; the component cross-check rows or "not checked" |
| Who approves | The user approves the run plan: documents, forms, repeats, cost counted as jobs; each production send needs its own approved label and document set |
| What blocks | A newer frozen dataset than the one pinned; a draft used as evidence; a result resting on fewer than 3 runs; a repeat made with `--resume`; a baseline taken after the code deploy |
| Rules `[RULE]` | The policy-based scorer is authoritative for the gate; the kit's own cell comparison is for production-versus-UAT cell differences and is labelled so; counts from the two are not mixed in one table. One canary document per form before any full production send |

Component cross-check rows `[RULE]` (the template lists these; unchecked rows say "not checked"): code deployed in UAT against `origin/uat`; infrastructure files against production; profile table and feature-config table of UAT against git; models of the last good UAT job; segmenter settings; the image hash against the case's original; the scorer commit; the dataset version.

### G3: Findings

| Item | Content |
|---|---|
| Purpose | Turn a BU field that is not 3 of 3 into a decision, not into a re-run until green |
| Evidence required | In order: scoring artifact ruled in or out (list shape, ground-truth version, scope or key mismatch, expected blank against predicted value, skipped columns of the policy), the repeat classification (stable-wrong, stable-correct, unstable), parity (image hash, config equals git, trace of a failing job against the real UAT job, commits since that touch the form), a production baseline of that document with at least 3 runs, a local reproduction only if approved. Then a written finding: proven, not proven, ruled out, impact against production |
| Who approves | The user chooses: A accept and keep the ticket open, B block the ticket or release (a fix already in `uat` needs a revert pull request and a new UAT cycle), C test a change in DEV first (a separate bug-fix session), D delay |
| What blocks | The scorer not ruled out; production better than UAT on a confirmed field (a regression: recommend block) |
| Rule `[RULE]` | A Jira comment or status change about a finding needs approval |

### G4: Reports and go/no-go

| Item | Content |
|---|---|
| Purpose | Present the evidence so that the user can decide |
| Evidence required | The pre-deployment report: separate tables for UAT and for production, every number traceable to a run id, no banned words. Optional: production baseline against UAT. A review of the report by a second model, stored as the review file |
| Who approves | The user marks the report DRAFT as FINAL and records `go` or `no-go` in the decision log |
| What blocks | An adjective in place of a count; "proven", "verified" or "no regression" without proof; a hypothesis not labelled as one |
| Rule `[RULE]` | A pre-deployment report is not a production approval; it ends with one verdict and the approver's name |

### G5: Deployment

| Item | Content |
|---|---|
| Purpose | Put code and config into production in the right order and prove it |
| Evidence required | A freeze from the first pull request until verification; the pull request `uat` to `main` merged with the merge type of G1, checked that `origin/main` contains `origin/uat`; the code deploy time and who; the production backup pinned once and hashed; the dry run reviewed and the config commit pinned; the push run by the user; VERIFY PASSED for the pinned commit |
| Who approves | The user: the pull request and its merge, the code deploy (in the deploy tool), the config push (typed confirmation) |
| What blocks | A second backup replacing the pinned one without the user's decision; a config commit different from the pinned one; a push from a ticket worktree or a feature branch; code not yet live |
| Rules `[RULE]` | Code first, then config. The agent never runs the push or restore scripts; a hook denies them. Before go-live, if time allows, test both deploy orders and the rollback path locally; otherwise record "not tested" |

### G6: Post-deployment verification and rollback

| Item | Content |
|---|---|
| Purpose | Decide whether production behaves like UAT |
| Evidence required | The same documents run with label `post`; the cell comparison on the pinned ground truth; `d_AA`, `d_PU`, the three clauses (section 4); monitoring of errors for 30 minutes against the hour before (production monitoring is assigned to DevOps, or recorded "not done: reason, owner"); the verdict; a rollback record if a rollback was considered |
| Who approves | The user records the verdict and decides on rollback |
| What blocks | Rollback triggers (any one): VERIFY FAILED, a regression on a confirmed field against the baseline, a new error pattern, failed jobs |
| Rule `[RULE]` | A confirmed-field flip: send that document twice more to production before any rollback discussion |

### G7: Closeout

| Item | Content |
|---|---|
| Purpose | Keep what was learned and leave the repositories consistent |
| Evidence required | Back-merge pull requests (`main` into `uat` and `develop`) requested; lessons recorded; health checks run again; the workspace repository clean |
| Who approves | The user performs the back-merges |
| What blocks | Health checks failing again; a worktree created by the agent removed without asking |
| Rule `[RULE]` | Only worktrees the agent created are removed, after asking. A cold replay of a finished release as acceptance test of the agent is recommended in the agent file, and was not done for this series |

## 4. Threshold formulas

All from the release agent's G6 `[RULE]`; the arithmetic is ILLUSTRATIVE unless it says otherwise.

| Quantity | Definition in the agent text | Our reading `[GUIDANCE]` |
|---|---|---|
| `d_AA` | The largest pairwise disagreement between the UAT repeats, per form | A fraction of compared cells; the unit is not defined in the text |
| `d_PU` | The mean disagreement between production post and the UAT runs | Same unit |
| Stable-correct, stable-wrong, unstable | UAT cells across 3 repeats: 3 of 3, 0 of 3, in between | "Stable cells" in clause 3 is not defined; we read it as cells that do not change between repeats, right or wrong |

PASS needs all three clauses:

| Clause | Formula | Plain words |
|---|---|---|
| 1 | `d_PU <= d_AA + max(1 percentage point, 2 cells)` | Production post may differ from UAT by no more than the UAT noise plus a floor of 1 point or 2 cells |
| 2 | No BU-confirmed field moves from stable-correct to wrong | A confirmed field is not allowed to flip, whatever the aggregate says |
| 3 | Stable-correct to wrong flips `<= ceil(d_AA x number of stable cells)` | Flips are limited to what the noise would produce |

ILLUSTRATIVE worked example (the same one as page 5): 400 cells compared; UAT repeats disagree in at most 6 cells so `d_AA` = 1.5 percent; production post disagrees with UAT in 9 cells on average so `d_PU` = 2.25 percent. Clause 1: allowance 1.5 + max(1.0, 0.5) = 2.5 percent, so it holds. Clause 3 with about 390 stable cells allows ceil(0.015 x 390) = 6 flips.

Other numeric rules `[RULE]` that decide a gate:

| Rule | Where |
|---|---|
| Every BU-confirmed field correct 3 of 3; 2 of 3 or fewer is a finding | G2 |
| A pass on zero fields proves nothing; the number of fields evaluated must equal the number of confirmed fields | Bug-fix procedure; Case C |
| At least 3 production runs of a document before "same as production" | G3 |
| Monitoring window: 30 minutes against the hour before | G6 |
| A pull request description is cut to 4000 characters | G5 |
| The production send token lasts 15 minutes; the script refreshes it | G2 |

Honest limits `[RULE]`, accepted by the user in a past release: the noise band comes only from the BU-case repeats; a difference on a document without repeats is written "cannot tell run-to-run variation from a change". Our reading `[GUIDANCE]`: because `d_AA` is a maximum and `d_PU` a mean, clause 1 is lenient by construction, and a noisy band lets more flips through. The demo shows this (scenario `lenient_noise`, SIMULATION). Whether to require repeats of a fixed subset is open.

## 5. Verdict vocabularies

| Where | Words | Used for |
|---|---|---|
| Release agent, G6 | PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED | The post-deployment verdict, recorded in the post-deployment report and decided by the user |
| Release scenario guide (`release_scenarios.md`), "verdict words used in reports" | PASS, BLOCKED, FINDING (accepted), FINDING (open), ROLLED_BACK | The verdict that ends a pre-deployment report; the scenario table also uses WRONG for a BU gate sheet |
| BU gate sheet cells | OK, WRONG, EXPECTED-BLANK-OK | One cell per ticket run; an expected blank is a confirmed value |
| Promotion check | BLOCKED, NOTHING, REVIEW, SAFE | develop to uat only; exit 0 for SAFE and REVIEW, 1 for BLOCKED and NOTHING |
| Verify step | VERIFY PASSED, VERIFY FAILED | The config read-back at G5, per the kit's header text |
| Release record status | DRAFT, IN_PROGRESS, DEPLOYED, VERIFIED, ROLLED_BACK, CLOSED | The state of the release |
| Finding status | open, accepted, blocked, fixed | One finding |

The two release vocabularies overlap (PASS) but are not the same: BLOCKED belongs to the scenario guide and the promotion check, and means different things in each; ROLLBACK RECOMMENDED and ROLLED_BACK are different facts. Say which document you follow. We do not map one set to the other.

## 6. Scenarios and which gates they use

From the release scenario guide `[RULE]` (R01 to R10); the guide lists the templates for each.

| Scenario | Gates in practice |
|---|---|
| R01 Normal release | All, G0 to G7 |
| R02 Hotfix, single ticket | A shorter scope; skipping the broad cross-check only if the user records it in the decision log; the BU gate stays 3 of 3 |
| R03 Blocked: a BU ticket still wrong in UAT | G2 to G4 with a finding; the verdict BLOCKED for the ticket or the release |
| R04 Regression gate failed | G2 and G4; accepted regression needs a written owner decision; the threshold is variance-based |
| R05 Config-only release | No code row; backup pinned, dry run, read-back diff; no pull request `uat` to `main` unless config JSON is in the repository diff |
| R06 Code-only release | The config row says "none"; still verify with real jobs |
| R07 Other country touched | The owner of the other country is asked before the pull request; BLOCKED promotion verdicts apply |
| R08 Rollback | G6 and the rollback record: restore the pinned backup, read back, re-verify, record who approved |
| R09 Post-release failure with identical config | Parity proof against the pinned backup before anyone assigns responsibility (Case AO) |
| R10 Dry run or rehearsal | Tools `01` to `03` only; the release record is marked DRAFT; no approval-log entries for a push |

## 7. Stop-and-ask conditions

The release agent stops and asks when `[RULE]`: a commit belongs to no listed ticket; a production-only commit conflicts; develop-only work would be promoted; a newer frozen dataset exists than the pinned one; a form has no dataset or belongs to another country; a result rests on fewer than 3 runs; a repeat would reuse saved results; a BU field is wrong in UAT and the scorer is not ruled out; production behaves better than UAT on a confirmed field; the backup is not pinned or the config commit differs from the pinned one; any write to production, Jira, a shared branch or the database; the user is unavailable for a decision (the safer default is taken, marked `default`, and listed as an open item).

## 8. What was and was not read

| Part | Status |
|---|---|
| The release agent file | Read in full on 2026-11-27 |
| The release guide and the forms and scenario guide in the deployments templates folder (including the description of the kit) | Read |
| The hook script that asks before or denies actions | Read |
| The kit's shell scripts and Python helpers (preflight, backup, dry run, push, verify, rollback, production test, comparison) | NOT read as code. Their names, typed confirmation words and behaviour are the release agent's and the kit description's text. A keyword search of the restore helper found one put call and no delete call; this is a lead for the leftover hypothesis of [[7. Rollback and Its Honest Limits]], not a verification |
| The kit script that computes `d_AA` and `d_PU` | NOT read; the unit of `d` and "stable cells" are readings |
| A real release folder | Not opened for evidence; no numbers from a real release are quoted here |
| Whether the production login is read-only at the cloud level | Not verifiable from the repository |

Discrepancies found in the sources (do not repeat the stale sentence): the release agent says the trace and snapshot scripts support only DEV and UAT, and the scripts accept `prod`; its list of planned improvements still lists a production section of the project profile file, which exists now; rollback automation, a tracked release tool with a state file and a report check are planned, not built.

---

Related: [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix A: Templates]] | [[Appendix E: Environment and Approval Rules]] | [[9. Live Demo: The Release Gate Demo Repo]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Environment and Approval Rules]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Environment and Approval Rules

# Appendix E: Environment and Approval Rules

Navigation: Previous: [[Appendix D: Release Gate Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "may I run this", "who runs this", "does this need approval", "is production really read-only", "who changes the Jira status" and "when is a freeze in force". It separates three kinds of statement: rules written in the repository (the shared instructions file `.github/copilot-instructions.md`, the BU Bugfix agent file, the release agent file and the hook script `ocr_eval_projects/scripts/hooks/agent_hooks.py`), guidance of this series and demo choices. Everything was read on 2026-11-27. A hook is a second line of defence, not an access-control boundary: it matches command text, and we did not test every way a command can be written. Whether the production login is a read-only cloud role was not verified from the repository. Do not quote account ids, profile names, table names or host names; they are in the project profile file, not here.

---

## 1. Where each statement comes from

| Statement | Source | Status |
|---|---|---|
| Ask before push, pull request create or abandon, database write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers | Shared instructions file | Repository rule |
| Decisions that face a consumer or the BU are the user's, asked and recorded | Shared instructions file | Repository rule |
| Never publish document values, customer data, tokens or credentials | Shared instructions file | Repository rule |
| No approval claim from a smoke test, one document or a local run | Shared instructions file | Repository rule |
| The environment is set per command, SSO login by the user, never disable TLS verification | Shared instructions file | Repository rule |
| Production writes belong to the user; the assistant never runs the push or restore scripts of the release kit | Release agent, Principle 4 | Repository rule, also enforced by a hook |
| Push from a clean checkout of the merged branch, never a feature branch or a ticket worktree | BU Bugfix agent Phase 4, release agent G5 | Repository rule |
| Freeze rule | BU Bugfix agent Phase 7, release agent G5 | Repository rule |
| Jira statuses move one step at a time, each with the user's confirmation | BU Bugfix agent Phases 4 and 8 | Repository rule |
| Read-only production for the assistant | The two agent files and the hook | Procedural rule; the cloud role is not verified |
| The same exported login steers push scripts and tests | Case AN and the push scripts' lack of an environment argument | Verified in the code of the scripts and in the notes of the case |
| Backup before every push, pinned once for production | Both agents | Repository rule |

## 2. The ask-before list

The shared instructions list the actions that need the user's confirmation. The hook turns most of them into a prompt for the user.

| Action | Rule `[RULE]` | The hook (what we read) |
|---|---|---|
| `git push` | Ask | Asks |
| Create a pull request | Ask: a dry run first, then `--confirm` after approval | Asks on `open_pr.py ... --confirm` |
| Push profiles or feature configs | Ask; user runs production | Asks on the init scripts unless `--dry-run` is present in the command |
| Direct database write through the cloud command line (put, delete, update, batch write) | Ask | Asks |
| Deploy (function update, container service update, application-configuration deployment) | Ask | Asks on those command forms |
| Delete files or branches, `rm -rf`, `git reset --hard`, `git clean`, `git stash`, `git restore`, discarding checkout, amending a commit, removing a worktree | Ask | Asks on each pattern |
| Bypass git hooks (`--no-verify`) | Never without the user's approval | Asks |
| Commit, merge, cherry-pick or revert on the service repository's develop, main, master or a sandbox branch | Never | Asks |
| Change a ground-truth dataset version | Ask: each of `new`, `add-change`, `apply`, `freeze` | Asks; writes to dataset version files by other means are denied |
| Send documents to production | Only an exact approved run (label and document set) recorded in the approval log | Asks on the production test script unless the command is a check or a list |
| Write to Jira or Confluence (comment, status change, edit, create, update) | Ask | Asks on those tool names |
| Edit the agent files or the hook scripts | Ask | Asks |
| Send email | Ask | Not covered by the hook; drafts only |
| Load or unload schedulers | Ask | Not covered by the hook |

Denied by the hook (the user runs them in their own terminal): the production config push script, the production rollback script and the chain script of the release kit, when started with a shell or `source`. This matches Principle 4 of the release agent: a typed confirmation word does not protect against an agent that can type it.

Not covered by the hook that we found `[GUIDANCE]`: a push through a script that is not one of the named ones, a push written in a language other than the patterns expect, and anything the user does outside the agent. The rule, not the hook, is the guard.

## 3. Who runs what

| Step | DEV | UAT | PROD |
|---|---|---|---|
| Read-only checks (comparison with git, backup scan, trace, promotion check) | Assistant | Assistant | Assistant, only read-only steps and with a valid login; trace and snapshot scripts accept `prod` but were not tested there |
| Backup before a push | Assistant after approval (case evidence folder) | Assistant after approval | The user or the kit's read-only scan; pinned once |
| Dry run of the push | Assistant after approval | Assistant after approval | Assistant prepares, the user reviews |
| The config push | The assistant after approval, or the user | The same, one ticket at a time | The user only |
| The restore | The assistant after approval, or the user | The same | The user only |
| Code deploy | The deploy tool; the user triggers or confirms | The same | The user, in the deploy tool |
| Pull request create and merge | Created by the assistant after approval; merged in the repository host by the user | Same | Created or drafted; merge type chosen by the user |
| Sending documents | Assistant for a real job per ticket, one job | Assistant for the UAT runs of the plan | Only an exact approved run, recorded in the approval log |
| Jira status change | The user confirms each step | The user confirms | The user; what happens to Jira after production is a team rule |
| The release decision | n/a | n/a | The user: go, no-go, rollback |
| Back-merge pull requests | The user | The user | The user |

Branch and source for the push `[RULE]`: a clean checkout of `origin/develop` (DEV), of `origin/uat` after the promotion (UAT), and for production one commit pinned by the dry run. Never a feature branch or a ticket worktree. One ticket at a time; if another session is pushing to the same environment, wait and ask.

## 4. Read-only production is procedural

What we verified `[RULE]`:
- The release agent: read-only production steps (backup scan, verify, dry run) are allowed with a valid production login; production writes belong to the user; the agent may send test documents to production only for an exact run the user approved in the session.
- The hook denies the agent the production push, rollback and chain scripts, and asks before the production test script runs.
- The BU Bugfix agent describes the production profile as read-only for the assistant.

What we could not verify:
- Whether the production login used by the assistant is a read-only role at the cloud level. The release agent lists "a production read-only SSO profile for monitoring" among its planned improvements, which suggests one may not exist for monitoring; the BU Bugfix agent describes the profile as read-only. They are not the same statement.
- Whether the trace and snapshot scripts work with the production login.

Guidance `[GUIDANCE]`: ask DevOps for the permissions of the production login, and record the answer in the release record. Until then state the rule as "procedural: by rule and by a hook, not by role".

## 5. Environment is chosen by the login

`[RULE]` and verified in the push scripts: none of the init scripts has an environment argument; the credentials and the default table names decide the target. `check_dynamodb.py` has no login option either. `compare_deployed_config.py` takes a profile and sets it for itself.

The same exported login steers the tests (Case AN): a full test suite run in a shell with a cloud login exported reached the real service and failed 69 tests; with the login unset the same test file had 0 failures. The release agent applies the lesson in its own commands: set the login inline for the one command that needs it (the profile check against UAT), and run the matrix runner with the login unset.

| Habit `[GUIDANCE]` | Why |
|---|---|
| Never export a cloud login for a whole session | The next script or test will use it without asking |
| Set the login inline for one command | The environment is then visible in the command |
| Check the active login with a read-only call before any write | The dry run does not show the environment |
| Unset the login before the test suite | Otherwise tests reach the real service (69 failures in Case AN) |
| Never paste a profile name into chat or a ticket | It names an account |

## 6. Jira status gates

Jira enforces a fixed sequence that cannot be skipped: REQUIREMENT DONE, In Progress, Dev Test, Dev Done. The BU Bugfix agent moves one step at a time, each after the user's confirmation, after reading the current status and the available transitions.

| Situation | Status the case allows |
|---|---|
| Work on the ticket starts (confirmed with the four-line start reply) | In Progress |
| Code and config both deployed in DEV, read-back diff clean, a real job verified, and the Jira comment posted | Dev Test |
| We retested the ticket in UAT with a real job and the closing step is reached | Dev Done |
| Only code or only config deployed, or a test failed | No change; say what is missing |

Never used for this workflow: To Do, Done, Cancel or any other transition; never backwards without the user's explicit instruction. The business unit's retest is not part of the workflow: the PM handles the BU and closes the ticket. For a production release, status moves are the user's decisions; what happens to Jira after production is a team rule, so the release agent asks. A Jira comment may hold a UAT audit table with real values only in the one approved exception of the bug-fix procedure; never in git, knowledge or chat.

## 7. Freeze rule

`[RULE]`: while a develop-to-uat pull request or a back-merge request is open, no other pull request completes into `develop` or `uat` (bug-fix agent). The release agent adds `main`: from the first pull request until verification, no other pull request completes into `develop`, `uat` or `main`. Reason: it would change the source or the target and break the fast-forward, or add a commit to a promotion nobody reviewed.

| Check | When |
|---|---|
| The freeze starts | At the first pull request of the promotion or release |
| After a completed promotion, `git rev-parse origin/develop origin/uat` shows the same hash | Immediately after completion; if not, stop and tell the user |
| For production, `origin/main` contains `origin/uat` | After the merge, before the code deploy |
| The freeze ends | After verification (release; release agent) or after the back-merge (promotion). `[GUIDANCE]` "the freeze ends after the back-merge" is guidance of this series, not written in either agent file |

If `main` has commits that `uat` lacks, the pull request `uat` to `main` is a merge without fast-forward, never a squash, and `main` is merged back into `uat` and `develop` by the user afterwards. A merge style that rewrites commits leaves copies with new hashes and makes the next promotion check say BLOCKED.

## 8. Approval records

`[RULE]` (approval log form): every production write (push, restore), every send of documents to production, the pull request `uat` to `main`, every Jira status change and every Jira comment each need their own row. An approval for one step does not cover another. A row holds exactly what was approved (step with commit id, run id, document set or backup id), the approver, the channel, the time, conditions and a valid-until.

A decision taken as a safer default because the user was unavailable is marked `default` and listed as an open item; it is not an approval. Never claim approval from a smoke test, one document or a local run.

## 9. Quick decision table

| Question | Answer |
|---|---|
| May the assistant run the dry run of a push? | Yes, after approval in DEV and UAT; in production it prepares it and the user reviews |
| May the assistant run the push in DEV? | After approval, from a clean checkout of the merged branch, one ticket at a time |
| May the assistant run the push in production? | No |
| May the assistant send test documents to production? | Only an exact run approved in this session and recorded |
| May I push from my ticket branch because nobody else is working? | No |
| Do I need approval to read back a push? | The read-only comparison is allowed; the second backup follows the same approval as the first |
| May the assistant change a Jira status? | Only the next step, after the user's confirmation |
| May I quote a document value in a ticket comment? | Only in the one approved exception; never elsewhere |
| Is the production login read-only? | By rule yes; at the cloud level not verified |

---

Related: [[4. The Three Environments and the Promotion Path]] | [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix D: Release Gate Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Release Gate Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Environment and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the release gate demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number and every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every store, commit, ticket letter and number in the demo is invented (SIMULATION): never quote one as evidence about a real environment, a real push or a real release. The safe wrapper, the restore tool and the fault injections are demo choices, not repository tools; the gate formula comes from the release agent's text and the release kit scripts behind it were not read. If the user's output differs, first check the Python minor version, the state of the `work/` folder (run `reset`) and whether a tool was edited; do not "correct" the user's output to match the key.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `release_gate_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 60 minutes for all five exercises, 10 to 15 minutes each.

Work in the `release_gate_demo/` folder. The tools write only into its `work/` folder (git-ignored), and `reset` rebuilds it, so you cannot break anything permanent. Do not edit the tools. If you want to change a number, copy the folder to `/tmp` first.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 106 tests ... OK`, then `PASS` (exit code 0 for both). If the baseline is not green, stop and fix that first. To see an exit code, run `echo $?` right after a command; it is half of every answer here. Start each exercise with `python3 -B tools/run_demo.py reset`: the world has state, and `faults` and `walkthrough` also rebuild it.

All numbers are SIMULATION. The lesson is the shape of each result.

## Exercise 1: predict, then measure, the four promotion verdicts

**Goal.** Practice page 4: a promotion check is about commit hashes on the target, in a fixed order, and its exit code means "do not open the pull request".

**Steps.**

1. List the seven histories and, on paper, predict the verdict and the exit code of each one from its one-line description before you run anything:

```
python3 -B tools/run_demo.py scenarios
```

2. Run each one and write down the verdict, "commits only on uat" and the exit code:

```
python3 -B tools/run_demo.py promote --scenario safe
python3 -B tools/run_demo.py promote --scenario review
python3 -B tools/run_demo.py promote --scenario nothing
python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy
python3 -B tools/run_demo.py promote --scenario blocked_uat_only
python3 -B tools/run_demo.py promote --scenario merged_no_ff
python3 -B tools/run_demo.py promote --scenario after_back_merge
```

3. Run the check on the real demo world with three different ticket lists and compare:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py promote
python3 -B tools/run_demo.py promote --tickets TKT-B
python3 -B tools/run_demo.py promote --tickets TKT-B,TKT-C
```

4. Reproduce the BLOCKED-after-merge-commit state by hand, then remove it with a back-merge:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git merge uat develop --no-ff
python3 -B tools/run_demo.py promote --tickets TKT-B,TKT-C
python3 -B tools/run_demo.py git merge develop uat
python3 -B tools/run_demo.py promote --tickets TKT-B,TKT-C
```

5. Try the fast-forward in the wrong direction and then the right one:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff develop uat
python3 -B tools/run_demo.py git ff uat develop
```

**Questions.**

- In `blocked_rebased_copy` the content difference is "4 file(s) changed", close to the SAFE case. Why is the verdict BLOCKED anyway? Which two lines of the output show the same ticket twice?
- Why do NOTHING and BLOCKED exit 1 while REVIEW exits 0? What does a person do after each?
- What changes the verdict between the three runs of step 3? Which clause of the algorithm is the ticket list used in?
- In step 4, why does a merge commit make the check BLOCKED, and what exactly removes the state?

## Exercise 2: drift first, then an unguarded push whose job fails

**Goal.** See that the push script prints success and checks nothing, that a green profile check says nothing about the feature configs, and that drift is invisible to anything that starts from git. This is Case AJ on invented data.

**Steps.**

1. Start clean and look at the drift that exists before anyone pushes anything:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py parity envs dev uat
python3 -B tools/run_demo.py parity git --env prod --ref main
```

2. Push TKT-B's profile (a new form) to `uat` with the plain script: first a dry run, then the feature-config dry run with no filter, then a backup, the real profile push, a second backup and a diff:

```
python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1 --dry-run
python3 -B tools/run_demo.py push features --login uat --dry-run
python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label before
python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1
python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label after
python3 -B tools/run_demo.py snapshot diff evidence/TKT-B/config_before_uat evidence/TKT-B/config_after_uat
```

3. Run the checks and the jobs:

```
python3 -B tools/run_demo.py parity check --env uat --profile-id form_c.profile_v1 --compare-local
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c --mode local
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
```

4. Finish the push with the second script, scoped to the form, and run the job again:

```
python3 -B tools/run_demo.py push features --login uat --filter c1#form_c
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
```

5. Try two small variations and note what the script says and what exit code it gives: a typo in the folder name, and a profile id that does not exist:

```
python3 -B tools/run_demo.py push features --login uat --filter c1#nothing --dry-run
python3 -B tools/run_demo.py push profile --login uat --profile-id nope --dry-run
```

**Questions.**

- Name the four kinds of drift in step 1 and say which of them git could never explain.
- How many items would the feature-config script upload without `--filter`, and how many does the change need?
- What did the first backup of step 2 hold, and what does that mean for a later restore (see Exercise 4)?
- Which checks of step 3 were green and which one red? Why did the profile check pass? What does the lenient `--mode local` job tell you, and what does it not tell you?
- Which exit code does the diff of step 2 give, and why is that the expected result?
- In step 5, what is different between the demo and the real feature script?

## Exercise 3: the safe wrapper: refusals, a dry run, a confirmed push

**Goal.** Walk through the nine steps, provoke each refusal in turn and notice that the order of the steps decides which refusal you see. The wrapper is a demo choice (page 6, page 10), not a repository tool.

**Steps.**

1. Start clean and run the wrapper straight away. The checkout after `reset` is `develop`:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
```

2. Promote and check out `uat`, then provoke three refusals:

```
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1
python3 -B tools/run_demo.py safe-push --env uat --login prod --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b
```

3. Make an uncommitted edit and try again, with a correct command and then with a command that also lacks `--profile-id`:

```
python3 -B tools/run_demo.py git edit form_c.profile_v1 dpi 150
python3 -B tools/run_demo.py git state
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --filter c1#form_c
```

4. Start clean again, deploy the code, and run TKT-B as a dry run, then confirmed, then TKT-C confirmed, then the audits:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b --confirm
python3 -B tools/run_demo.py parity git --env uat --ref uat
python3 -B tools/run_demo.py parity envs dev uat
```

**Questions.**

- Which step refuses in each command of steps 1 to 3? Why do the two commands of step 3 give the same answer although the second also lacks `--profile-id`?
- What does the dry run of TKT-B list, and what does the dry run of TKT-C list (compare the "new", "changed" and "unchanged" counts)? Why is "unchanged" useful to the person who approves?
- What does step 8 compare, and what would it print if another writer had changed an unrelated item between steps 6 and 7?
- After both pushes, `parity git --env uat --ref uat` is identical, but `parity envs dev uat` is not. What is the remaining difference and where does it come from?
- Which of the nine steps would you not trust a wrapper to do for you, and why (think about approval)?

## Exercise 4: rollback, leftovers and a stale backup

**Goal.** Rehearse page 7: a restore of a backup puts items back; it does not remove what the push created; and a restore of an old backup can overwrite someone else's later change. The restore tool is a demo choice that follows the hypothesis of page 7; the real restore script was not read.

**Steps.**

1. A new form pushed to `uat`, then a restore with no read-back folder, then with it:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
python3 -B tools/run_demo.py rollback --login dev --backup evidence/TKT-B/config_before_uat
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat --post evidence/TKT-B/config_after_uat
```

2. Confirm the restore, run the job, then do the manual step and run the job again:

```
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat --post evidence/TKT-B/config_after_uat --confirm
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat --post evidence/TKT-B/config_after_uat --confirm --delete-leftovers
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
```

3. A changed item instead of a new one (TKT-C changes `form_b`): push it, restore it and look at the audit:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b --confirm
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-C/config_before_uat --post evidence/TKT-C/config_after_uat --confirm
python3 -B tools/run_demo.py parity git --env uat --ref uat
```

4. The stale backup:

```
python3 -B tools/run_demo.py faults stale_backup
```

**Questions.**

- Why does the first rollback of step 1 refuse, and what is its exit code? What does the dry run without `--post` say it cannot do?
- What does the backup of TKT-B hold, how many leftovers does the dry run list, and what is the exit code of the dry run?
- After the confirmed restore: what is the exit code, what does the job say, and what does that mean for a rollback of a new form? After the manual step: the same three questions.
- In step 3, what did the restore put back, how many leftovers, what exit code? Why is the audit still not identical, and is that a failure?
- In step 4, what does the naive restore say, and what has it done? What stops the guarded one, and which input made that possible?
- What do you now want to ask DevOps this week (page 7)?

## Exercise 5: the regression gate by hand and by tool

**Goal.** Compute the three clauses of the release agent's G6 rule yourself, then check them with the tool and see where the rule is strict and where it is lenient. All numbers are invented. The unit of `d` (a fraction of compared cells) and the meaning of "stable cells" are readings, not definitions from the agent text.

**Steps.**

1. List the scenarios and run the boundary case:

```
python3 -B tools/run_demo.py gate list
python3 -B tools/run_demo.py gate run --scenario pass
```

2. By hand: 400 compared cells, `d_AA` is 8 cells, `d_PU` is 12 cells, about 385 cells are stable. Write down `d_AA` and `d_PU` as percentages, the allowance, whether clause 1 holds, and the flip limit of clause 3. Then check with the tool:

```
python3 -B tools/run_demo.py gate worked-example --daa-cells 8 --dpu-cells 12 --stable 385
```

3. Find the boundary of the page 5 example (`d_AA` 6 cells of 400) by changing `d_PU`, and see what happens when the UAT repeats do not disagree at all:

```
python3 -B tools/run_demo.py gate worked-example --dpu-cells 10
python3 -B tools/run_demo.py gate worked-example --dpu-cells 11
python3 -B tools/run_demo.py gate worked-example --daa-cells 0
python3 -B tools/run_demo.py gate worked-example --stable 300
```

4. Run the four scenarios that are not on the boundary and note result and exit code of each:

```
python3 -B tools/run_demo.py gate run --scenario confirmed_flip
python3 -B tools/run_demo.py gate run --scenario drift
python3 -B tools/run_demo.py gate run --scenario lenient_noise
python3 -B tools/run_demo.py gate run --scenario two_repeats
```

5. Ask for an unknown scenario and read the error:

```
python3 -B tools/run_demo.py gate run --scenario nope
```

**Questions.**

- What do you get for step 2, and is your hand answer the same as the tool's? What does the line "definitions: ..." at the end of the tool's output say, and is it correct for these inputs?
- At which value of `d_PU` does clause 1 flip from holds to fails in step 3 (for `d_AA` = 6 cells)? What does `d_AA` = 0 do to the allowance and to the flip limit? What does a change of the stable-cell count do?
- Which clause fails in `confirmed_flip` while the aggregate is calm, and what does the output tell you to do before any rollback discussion?
- In `drift`, which clauses fail? In `lenient_noise`, how many cells flipped to wrong, and why does the gate still pass? Which sentence of page 5 describes this?
- Why is `two_repeats` neither PASS nor FAIL, and what exit code says so? Does the worked example ever exit with a non-zero code?
- Which parts of the real G6 procedure does the tool not cover at all (name three)?

## Answer key (SIMULATION)

All values were produced by the commands above (SIMULATION).

### Exercise 1 (SIMULATION)

- Step 2, verdict and exit code: `safe` SAFE 0 (2 promoted, 0 only on uat); `review` REVIEW 0 (3 promoted, 1 `[other ticket]`); `nothing` NOTHING 1; `blocked_rebased_copy` BLOCKED 1 (1 only on uat, 3 promoted); `blocked_uat_only` BLOCKED 1 (1 only on uat, 2 promoted); `merged_no_ff` BLOCKED 1 (1 only on uat, 0 promoted); `after_back_merge` NOTHING 1.
- `blocked_rebased_copy`: `uat` holds a copy of TKT-A with another hash (`834bfd4`); `develop` holds the original (`b0dbc31`). The two lines are `b0dbc31 TKT-A: tune hints of form_a` under "commits promoted" and `[only on uat] 834bfd4 TKT-A: tune hints of form_a`. The check compares hashes (`source..target` must be empty), not subjects or content, so a copy made by a rebase or squash is a commit only on the target.
- NOTHING and BLOCKED exit 1 because the script's contract is "exit 0 only when a pull request can be created": SAFE and REVIEW exit 0. After NOTHING there is nothing to do (go to the config push). After BLOCKED nobody uses a rebase and fast-forward: review the difference with the owner, or merge without fast-forward knowing the histories stay different. After REVIEW the person decides whether the other tickets may come along.
- Step 3: no ticket list: SAFE (2 promoted; with no list, no commit counts as "other"); `--tickets TKT-B`: REVIEW (the TKT-C commit is marked `[other ticket]`); `--tickets TKT-B,TKT-C`: SAFE. The ticket list is the third clause (after BLOCKED and NOTHING), and only matters when a list is given. All three exit 0.
- Step 4: the merge commit exists on `uat` only: `commits only on uat: 1 (must be 0)`, `commits promoted: 0`, `[only on uat] 89f6253 Merge develop into uat`, BLOCKED, exit 1. After `git merge develop uat` (a fast-forward of `develop` to the merge commit: the back-merge) both heads are `89f6253`, the verdict is NOTHING, exit 1.
- Step 5: `git ff develop uat` is refused with exit 1: "cannot fast-forward 'develop' to 'uat': 'develop' has commits 'uat' lacks"; `git ff uat develop` works ("uat fast-forwarded to f3c00ae (develop)").

### Exercise 2 (SIMULATION)

- Step 1, `parity envs dev uat`: items only in `dev` (the two feature configs of `form_c`); a profile that differs (`form_b.profile_v1`, keys `hints` and `needs_code`: TKT-C is not in `uat`); a feature config that differs (`c1#form_b|*#extraction`, key `timeout_s`: the hand edit in `dev`); and different code support (`dev` has `validator_hints_v2`, `uat` does not). Exit 1. `parity git --env prod --ref main`: one differing feature config, `c2#form_x|*#extraction`, key `timeout_s`; exit 1. Git could never explain the two hand edits (`dev`'s `timeout_s` and `prod`'s `timeout_s`): they are not in any commit; the other differences are explained by the branches.
- Step 2: the profile dry run lists one put, with a 51-character payload preview; the feature dry run without `--filter` found 8 feature configs (4 forms of 2 items: `form_a`, `form_b`, `form_c` under `c1` and `form_x` under `c2`); the change needs 2. Both exit 0. The first backup holds 0 items in each table (the form is new, so the backup cannot restore it); the second holds 1 profile item. The diff lists `only_right: ['form_c.profile_v1']` and exits 1: "differences found", which is what you expect after a push.
- Step 3: `parity check --compare-local` passes (`PASSED - item valid`, "59 chars, 3 keys", "matches local file", exit 0): the item exists and equals the file, and the check covers the profile only. The lenient `--mode local` job passes (exit 0): it reads the files of the checkout, where the feature configs exist. The strict service job fails (exit 1): "feature config missing: c1#form_c|*#extraction" and "... |*#validation". The only red line is the only one that behaves like a user. The local job tells you the files are consistent; it does not tell you what the environment holds.
- Step 4: the scoped feature push uploads 2 items and exits 0; the job then passes (exit 0).
- Step 5: `--filter c1#nothing`: "No feature config files found - nothing to upload." and exit 1 in the demo; the real `init_feature_config.py` prints the same kind of line and exits 0, so a typo in a real filter does not fail. `--profile-id nope`: "Bundled profile not found: bundled_profiles/nope.json", exit 1 (the real script raises an exception, also exit 1).

### Exercise 3 (SIMULATION)

- Step 1: step 2 refuses ("checkout is 'develop', the branch for uat is 'uat'"), exit 1. Step 2 of the exercise: no `--filter`: refused at step 3 ("--filter missing: the real feature script would then push every folder"); `--login prod`: refused at step 1 ("the exported login is 'prod' but you named 'uat'"); TKT-C: refused at step 4 ("the profile needs code 'validator_hints_v2' which uat does not run yet (deploy code first)"). All exit 1, nothing written.
- Step 3: with one uncommitted edit both commands refuse at step 2 ("the checkout has 1 uncommitted edit(s)", `uncommitted=1`), exit 1: step 2 refuses before the scope is looked at, so the missing `--profile-id` is not even reported. Fix the first error, and the next one shows.
- Dry run of TKT-B: `new=3 changed=0 unchanged=0` (`form_c.profile_v1` and the two feature configs), exit 0 (nothing written). Confirmed: backup `profiles=0 features=0` (a new form), push 3 items, read-back `keys touched=3 expected=3`, job runs, `PUSHED AND VERIFIED`. TKT-C: `new=0 changed=1 unchanged=2`; backup `profiles=1 features=2`; `keys touched=1 expected=1`. "Unchanged" tells the approver that the two feature configs of `form_b` are not part of the change.
- Step 8 compares the keys that the before/after backups say were touched with the keys of the dry-run diff, and also each stored item with the file of the checkout. A change by another writer to an unrelated item would be reported as "UNEXPECTED keys changed (another writer, or the filter was wider than meant)" and step 8 would FAIL. A second writer who changes an item the push overwrites anyway is not detectable (it is shown as your change); the demo says so in its limits.
- `parity git --env uat --ref uat`: IDENTICAL (4 profiles, 8 feature configs, exit 0). `parity envs dev uat`: one difference, `c1#form_b|*#extraction`, key `timeout_s`, exit 1: the hand edit in `dev`, which git and `uat` do not know.
- Last question: any answer that keeps the approval (step 5's diff) and the decision to push with a person; the wrapper only refuses, prints and records. The wrapper's last line says "evidence for the owner's decision, not approval".

### Exercise 4 (SIMULATION)

- Step 1: the first rollback refuses ("the backup is from 'uat' but the login is 'dev'"), exit 1; a backup belongs to one environment. The dry run without `--post` prints "stale check: NOT POSSIBLE (no --post folder): a later change by someone else would be overwritten silently". Both dry runs list 3 leftovers (`form_c.profile_v1`, `c1#form_c|*#extraction`, `c1#form_c|*#validation`), say "backup holds 0 item(s)" and exit 1.
- Step 2: the confirmed restore ends `RESTORED WITH LEFTOVERS: 3 item(s) the backup cannot remove. The old state is NOT fully back.`, exit 1, and the job passes (exit 0): the new form is still live. After `--delete-leftovers`: "manual step: removed 3 leftover item(s) with the raw cloud CLI (stand-in)", `RESTORED CLEAN`, exit 0; the job now fails (exit 1) with "profile item 'form_c.profile_v1' is missing" and the two missing feature configs, as it should: the old state is back.
- Step 3: the restore puts back `form_b.profile_v1` (1 would change, 2 already equal), stale check 0, leftovers 0, `RESTORED CLEAN`, exit 0. The audit then reports differences because the branch `uat` contains TKT-B and TKT-C and `uat` now holds neither (`profiles: git has 4, uat has 3`; `form_c.profile_v1` and two feature configs only in git; `form_b.profile_v1` differing in `hints` and `needs_code`), exit 1. It is not a failure: after a rollback the environment is meant to differ from the branch, which is why the way back must also say what happens to the branch (a revert pull request, page 7).
- Step 4: the naive restore (no `--post`) prints `RESTORED CLEAN` and has put the old hints back: "hints now: 'hint set 2' - the other writer's change is gone and nothing said so". The guarded one prints "1 item(s) changed since the push: form_a.profile_v1" and `REFUSED: the backup is stale for the items above (restoring would overwrite later changes). Nothing was written.`; the hints stay 'hint set 5 (other ticket)'. The input that made it possible is the read-back ("after") folder of the same push, given with `--post`.
- The question for DevOps: how does the release kit's restore treat items that are not in the backup, and how is a stale backup detected?

### Exercise 5 (SIMULATION)

- Step 1: `pass`: `d_AA` = 1.50 % (6 of 400), `d_PU` = 2.25 % (mean of 9, 9, 9), allowance 2.50 %, UAT cells stable-correct 394, unstable 6, flips 6 against a limit of `ceil(0.015 x 394)` = 6, all three clauses hold on form_a and form_b is calm: `GATE RESULT: PASS`, exit 0.
- Step 2: `d_AA` = 8/400 = 2.00 %, `d_PU` = 12/400 = 3.00 %, allowance = 2.00 + max(1.00, 0.50) = 3.00 %, so clause 1 holds on the boundary (`<=`), and the flip limit is `ceil(0.02 x 385)` = `ceil(7.7)` = 8. The tool prints exactly that. Its last line, "with d_AA = 6 cells, at most 9 cells can be unstable", is a fixed sentence about the page 5 example; it does not follow your `--daa-cells`, so it is not true for these inputs (a demo oddity). The exit code is 0.
- Step 3: `--dpu-cells 10` (2.50 %): holds; `--dpu-cells 11` (2.75 %): FAILS (allowance 2.50 %). With `--daa-cells 0`: allowance 1.00 % (the `max(1 pp, 2 cells)` term alone), `d_PU` 2.25 % fails, and the flip limit is 0. `--stable 300`: flip limit `ceil(0.015 x 300)` = 5. All four exit 0, because the worked example always does; read its text, not its exit code.
- Step 4: `confirmed_flip`: clause 2 FAILS (1 confirmed-field flip) although `d_PU` is 0.75 % and the flips are 1 of 6 allowed; "RECHECK: send that document twice more to production before any rollback discussion (agent rule)"; FAIL, exit 1. `drift`: clauses 1 and 3 FAIL (`d_PU` 10.50 % against 2.50 %; 40 flips against a limit of 6); FAIL, exit 1. `lenient_noise`: 20 stable cells flipped to wrong; `d_AA` 15.00 % widens the allowance to 16.00 % and the flip limit to 51, so all clauses hold: PASS, exit 0. This is the leniency page 5 describes: the band is the maximum of the UAT repeats' disagreement, the comparison is a mean. `two_repeats`: `UNDECIDED: 2 UAT repeat(s): fewer than 3, the noise band cannot be measured`, exit 3.
- Step 5: `ERROR: unknown scenario 'nope' (choose from: pass, confirmed_flip, drift, lenient_noise, no_repeats_signal, two_repeats)`, exit 2: usage, never a verdict.
- Not covered by the tool (any three): dataset pinning (newest frozen version, ground-truth hash), repeats with distinct job ids, the production baseline taken before the code deploy, the policy scorer, the run inventory, the user's verdict, the Jira steps.

---

Related: [[9. Live Demo: The Release Gate Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix D: Release Gate Catalogue]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[Appendix E: Environment and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter, without ticket ids, job ids or values), from the release agent and the BU Bugfix agent, from reading the two push scripts, the snapshot, comparison and promotion scripts and the hook script, and from the demo's seven faults. A row that rests on an unverified statement says so. Marks: Case letters refer to [[8. Case Studies: Surprises We Met on the Way to Production]]; "demo" means the synthetic demo, where every value is SIMULATION. Never add document values, job ids, ticket ids, table names, account ids or host names when you use these rows in a ticket or a message.

---

## Source and layers

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Treating "merged" as "deployed" | The running service reads the database copy and the deployed build, not the file on develop; users see neither the change nor the bug | Say merged, deployed and verified separately; verify with a real job on that environment |
| Pushing only the profile for a new form | The feature config is a separate table and script; the first job fails with "feature config not found" (Case AJ) | Push both, read both tables back, run one real job |
| Pushing config before the code that reads it | A new key or rule type that the deployed code does not know is ignored or fails | Code first, then config; check the API and the worker are on the same build |
| Forgetting that API and worker are two deploy releases | One side stays behind; the schema shows a field and the stored data holds null (Case AS) | Record both builds as part of "code deployed" and compare them |
| Editing the database item by hand to fix it quickly | Git no longer equals the environment, and the next push silently overwrites the edit or keeps it | Change the file in git, merge, and push from a clean checkout |
| Assuming the bundled file is a fallback for a missing database item | In the paths we read there is none; a missing item raises an error | Check the item exists with the profile check before the first job |
| Assuming a cache or a setting is picked up instantly | A setting read once per warm container keeps the old value (Case Q); for profiles the cache duration was not verified | Say "most likely from the next job"; verify the effective value in the runtime log; force a cold start when the reader caches |
| Calling a mirror or project copy "deployed" | They are for experiments; nothing reads them in production | Sync them after the merge and name them as copies |
| Changing deployment values and expecting a config push to carry them | Replicas, broker and secret ids travel with the code pipelines | Use the pipeline; run the parity audit of the deployment files |
| Copying values from one environment's deployment file to another | A UAT service pointed at the DEV broker and another lacked a secret id (Case AM) | Audit the files with the structured script and collect runtime evidence |

## Push mechanics

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Believing "Uploaded" in the output | The scripts print success whatever the target or content; there is no read-back | Read back with a second backup and a diff, then run a real job |
| Pushing without a backup | There is no restore point; the old item is gone | Back up immediately before every push, one ticket at a time |
| Taking the backup long before the push | Someone else may have written in between; the restore point is stale | Back up immediately before; read the counts |
| Omitting `--filter` on the feature-config push | Every country and form in the folder is uploaded | Always pass the exact folder name; read the dry-run count |
| Typing the filter wrongly and trusting exit 0 | A filter that matches nothing prints "nothing to upload" and still exits 0 | Read the item count in the dry run; a zero is an error |
| Leaving out `--profile-id` on the profile push | A default profile id exists in the script; the wrong profile is pushed | Always name the profile; read the dry-run output |
| Using the push backup filter and the push filter as if they were the same | The backup filter is a substring of the item JSON; the push filter is an exact folder name | Use the same words, then compare the item counts both print |
| Diffing two empty folders and reading exit 0 as proof | An empty diff of empty backups proves nothing | Check the counts first; an empty first backup is right only for a new form |
| Reading a read-back diff that lists extra keys as noise | Extra keys mean another writer, or a filter wider than intended | Stop; find who wrote; decide before going on |
| Comparing feature configs to the working tree | Uncommitted edits are included and the comparison says "equal" | Pass the git ref you mean |
| Trusting the constant version text to say what is deployed | Every item carries the same version; it cannot identify a commit | Record the commit id of the checkout in the change record |
| Pushing several tickets between two backups | The restore point is shared and cannot be undone per ticket | One ticket at a time, a backup before each |
| Running a push while another session is pushing | No lock exists; the diff shows their change as yours | Ask or check; wait |
| Pushing profile and feature configs in a mixed order without a plan | A half-pushed state is real; there is no atomicity | Push in a stated order, read back both, keep the dry-run output |

## Environment and login

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Exporting a cloud login for the whole session | Every script and test in that shell uses it; a push lands in the wrong environment, or tests reach the real service (Case AN) | Set it inline for one command; unset before tests |
| Assuming the dry run shows the environment | It shows items, not the account | Check the active login with a read-only call before any write |
| Running the full test suite with a login exported | 69 tests reached the real service and failed in one case | Unset the login first; expect 0 failures |
| Pasting a profile name or a table name into a ticket | It names an account or a resource | Say "an SSO profile for the environment"; keep names in the project profile file |
| Assuming the production login is read-only at the cloud level | It was not verified; the rule is procedural | Ask DevOps; record the answer; until then say "by rule and by a hook" |
| Believing the release agent that trace and snapshot support only DEV and UAT | The scripts accept `prod`; the agent sentence is out of date | Read the script; say whether it was tested with the production login |

## Promotion and branches

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Pushing config from a feature branch or a ticket worktree | The branch holds another view of the files and overwrites another ticket's item (Case AK) | Push from a clean checkout of the merged branch |
| Skipping the promotion check | A promotion with extra commits on the target is not a fast-forward | Run it; read the verdict; BLOCKED, NOTHING, REVIEW, SAFE in that order |
| Offering Rebase and fast-forward after BLOCKED | It cannot work and rewrites commits | Review with the owner, or merge without fast-forward knowing the histories stay different |
| Thinking a rebased copy is "the same commit" | Same content, different hash: it counts as a commit only on the target | Look at the commits only on the target; use a merge style that keeps hashes |
| Retrying a rebase that failed with "would be overwritten" on a clean tree | Tracked files with a literal `*` in the name trip it every time (Case AR) | Use a merge when the diffs do not overlap |
| Completing another pull request while a promotion is open | The source or target changes and the fast-forward breaks | Freeze develop, uat and main until verification or back-merge |
| Not comparing the two heads after a promotion | A stale difference goes unseen | `git rev-parse origin/develop origin/uat` must show one hash; otherwise stop |
| Squashing the pull request `uat` to `main` when main has extra commits | History is rewritten and the next promotion is BLOCKED | Merge without fast-forward; back-merge `main` into `uat` and `develop` |
| Forgetting the back-merge | The branches diverge again | Make it a G7 row; the user performs it |
| Letting merged config changes wait for a push window without a dated list | A stale checkout is pushed, and the gap to the UAT evidence grows | Keep a dated list of merged and not pushed changes per environment; re-check the evidence date before the push |

## Regression gate and evidence

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing the dataset by name or by "newest at that moment" | A release copy of the ground truth lacked later fields; correct output was scored wrong (Case AP) | Pin the newest frozen version with its hash and counts; stop if a newer one appears |
| Using a draft dataset as gate evidence | It can change | Only frozen versions |
| Scoring lists as text | Several tickets looked wrong in UAT only because of list shape (Case AQ) | The policy scorer splits both sides; never mix its counts with the kit's cell comparison |
| Counting a pass on zero fields as a pass | The policy skipped the confirmed fields (Case C) | Check that the fields evaluated equal the confirmed fields |
| Making a repeat with `--resume` | It reuses saved results, creates no jobs and counts as zero repeats | A repeat is a separate run id with its own job ids; prove it in the inventory |
| Taking the production baseline after the code deploy | It measures the new code | The run time must be before "code deployed" |
| Declaring the release good because the aggregate is calm | A confirmed field can flip to wrong inside a calm aggregate | Clause 2: no confirmed field moves from correct to wrong |
| Reading a production-versus-UAT difference on an unrepeated document as a regression or as a pass | The noise band is known only from the BU-case repeats | Write "cannot tell run-to-run variation from a change" |
| Sending all documents to production without a canary | A bad token or a wrong form wastes the run and creates real jobs | One canary per form first; approved label and document set |

## Findings and reporting

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Re-running until green | It hides instability | Classify the cells; write the finding with proven, not proven, ruled out |
| Blaming the product before the scorer | The wrong score may come from the scorer, the ground-truth version, the scope or the file key | Rule out a scoring artifact first, offline, with no new jobs |
| Writing "flaky", "model drift" or "not our fault" | They assert a cause that was not proven | Write "not identified" and keep the parity proof (Case AO) |
| Assigning responsibility without a parity proof | Image, config and input may all match | Prove the image hash, config equals git and a trace first (scenario R09) |
| Quoting a number without a run id | It cannot be traced | Every number carries a run id and a date |
| Using adjectives instead of counts | The reader cannot verify | "wrong 4 of 4 UAT runs, one date" |
| Repeating a stale sentence from a note | The note was older than the code (Case AT) | The script wins; file a ticket on the note; say "at the time of writing" |
| Quoting a pending count of production pushes | It changes daily and is not recorded here | Describe the pattern; keep a dated list elsewhere |

## Rollback

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Having no rollback plan until something fails | Nobody knows who runs it, with which backup | Write the plan before the push (Appendix A, template 6) |
| Assuming a restore removes what the push created | Hypothesis: a put-only restore leaves new items in place; the demo models it | Name items to delete by hand; prove with a read-back; ask DevOps or rehearse |
| Quoting a time to roll back | No time is recorded anywhere | Say "unknown"; measure it in a rehearsal |
| Taking a second production backup after a partial push | It holds a half-pushed state | The pinned backup is taken once; replacing it needs the user's decision |
| Restoring a stale backup over later changes | Another ticket's item is overwritten | Compare the backup with the post-push state; allow a stale restore only deliberately |
| Rolling back without a changed config to undo | It only hides the cause (Case AO) | Prove parity first; roll back on named triggers |
| Rolling back code without checking the config fit | The old image may not read the current config | Re-verify the config against that image |
| Patching by hand because there was no backup | It worked once because someone knew the items (Case AK) | Take the backup; a patch becomes a restore |

## Approvals and governance

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "approved" after a smoke test or one document | The claim has no evidence | The release verdict is the user's, on the gates |
| Letting the assistant run the production push or restore | A typed word does not protect against an agent that can type it | The user runs them in their own terminal; a hook denies the agent |
| Jumping Jira statuses | Jira enforces REQUIREMENT DONE, In Progress, Dev Test, Dev Done | One step at a time, each confirmed; never backwards |
| Taking a decision for the user when they are away | A consumer-facing choice is theirs | Take the safer default, mark it `default`, list it as an open item |
| Putting document values or ids into tickets, chat or git | Privacy | Only counts, hashes, field names and folders; values in the one approved exception only |
| Building a harness and calling it audited without a cold replay | Gaps appear only when a fresh session follows it | Replay a finished release in a new session and fix what it gets wrong |

---

Related: [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix A: Templates]] | [[Appendix E: Environment and Approval Rules]] | [[10. Minimum Version You Can Adopt Tomorrow]]

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the release gate demo lives, which demo tool mirrors which production tool or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real environments?" The answer is almost always no: it shows how the checks, the push, the rollback and the gate behave on invented data; nothing in it was measured on a real environment (SIMULATION). The mapping was verified on 2026-11-27 by reading the production files named below, and the promotion check was compared with the real library by running the demo's parity tool. Three things are NOT mappings to repository tools and must never be presented as such: the safe push wrapper is a demo choice (there is no wrapper in the repository), the restore tool is a model of a hypothesis (the real restore script of the release kit was not read), and the gate formula comes from the text of the release agent file (the kit scripts that compute it were not read). Re-verify after any change to the scripts named here.

---

## Where it is

The demo is the folder `release_gate_demo/` inside the folder of this series (`notion/config-release-governance/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except `tools/check_parity.py`, which reads the real file `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` when you ask it to (and builds temporary git repositories in a temporary folder).

## What you need

- Python 3 (tested on 3.12.4). Only the standard library; no `pip install`, no network, no cloud login, no credentials. `check_parity.py` also needs `git` on the path.
- A wide terminal (150 columns or more).
- Use `python3 -B` to avoid writing `__pycache__` folders. Run all commands from the `release_gate_demo/` folder. State lives in `work/` (git-ignored; override with `--work` or `DEMO_WORK`).

## Layout

```
release_gate_demo/
  README.md                 what is real and what is a demo choice, the run guide, limits
  EXPECTED_OUTPUT.md        real captured output of 46 commands in 38 moments, plus the 20 steps of the walkthrough, with exit codes
  tools/
    run_demo.py             entry point; walkthrough of 20 steps
    common.py               exit codes, canonical JSON, item_key, diff_items (mirror the real helpers), ENV_BRANCH
    store.py                fake environment: whole-item put, constant version stamp, no delete method
    gitsim.py               branches as commit lists, content-derived commit ids, rebased copies, merges, checkout with uncommitted edits
    seed.py                 the synthetic world: tickets Z, A, B, C, seven promotion histories, two hand edits
    promote_check.py        the promotion check
    push.py                 init-script-like push
    snapshot.py             backup and diff
    safe_push.py            the safe wrapper (demo choice)
    job.py                  simulated strict service job, lenient local run, simulated code deploy
    parity.py               envs, git, check
    rollback.py             restore with leftovers and stale checks (demo choice)
    gate.py                 the regression gate
    faults.py               seven fault injections
    check_parity.py         optional: demo verdicts against the real uat_promote.assess
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        106 unittest tests, deterministic
```

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 106 tests ... OK` and `PASS`, exit code 0. `EXPECTED_OUTPUT.md` was captured on Python 3.12; commit ids come from the commit content and nothing depends on the date, so the output is the same on any day, but a different Python minor version is untested. If `--check` prints FAIL after you changed nothing, say which Python version you use rather than regenerating the file.

The optional parity check:

```
python3 -B tools/check_parity.py
```

Run on 2026-11-27 it compared seven promotion histories with the real `assess`: all verdicts, the numbers of commits only on the target, promoted commits and other-ticket commits agreed (the exact output is in [[9. Live Demo: The Release Gate Demo Repo]], moment 9), exit code 0. It prints SKIPPED and exits 3 if the real file or git is not found, and exits 1 on a mismatch. It compares verdict logic only, not advice text or the content-difference line.

## How the demo maps to production

Paths are relative to the workspace root; the service scripts are in `OCR_AWS/vision-document-ocr-service/scripts/`.

| Demo | Production | How faithful |
|---|---|---|
| `tools/promote_check.py` | `ocr_eval_projects/scripts/bugfix/uat_promote_check.py` and `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` (`assess`, `render_description`) | Verdict order BLOCKED, NOTHING, REVIEW, SAFE; commits only on the target are `source..target`, promoted are `target..source`; "other ticket" only when a list is given; exit 0 for SAFE and REVIEW and 1 for the others; description cut to 4000 characters, at most 40 promoted commits listed. Verified by reading and by `check_parity.py`. Differences: ticket tags are letters (`TKT-A`), the real pattern wants digits; the advice texts differ (the real BLOCKED text names an owning team); the demo's defaults are `develop` and `uat`, the real ones `origin/develop` and `origin/uat`; no fetch |
| `tools/gitsim.py` | `git` (log ranges, fast-forward, merge, checkout) | A model: commit ids are derived from content, a rebased copy keeps its subject and content with a new id, `ff` stands for a pull request completed with Rebase and fast-forward. It does not model pull requests, approvals or the false rebase error of Case AR |
| `tools/push.py` | `init_dynamodb.py` and `init_feature_config.py` | Whole-item put; profile push with `--profile-id` (a default exists); feature push with `--filter` as an exact folder name and all folders without it; `--dry-run` with a 120-character (profile) and 100-character (feature) preview and no write; constant version `1.0`; `enabled` true; the reminder line after the profile push; no backup, no read-back, no branch check, no delete, no environment argument. Verified by reading both scripts. Differences: `--login` is a demo device (the real scripts have none); no `--table-name`, `--region`, `--config-root`, `--create-table`; item shapes are simplified; the demo exits 1 when no feature config matches, the real script exits 0 |
| `tools/store.py` | The profile table and the feature-config table | A model: JSON files, whole-item put, no delete method, one constant version stamp. No conditional writes, no throttling, no eventual consistency, no decimals |
| `tools/common.py` (`canonical_json`, `item_key`, `diff_items`) | `ocr_eval_projects.bugfix.canonical_json`, `item_key`, `diff_items` | The same logic (a profile item is keyed by its profile id, a feature item by `pk|sk`; diff by key, never values) |
| `tools/snapshot.py` | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | `backup` keeps the items whose canonical JSON contains the filter text; `diff` compares by key, prints only keys, exits 0 or 1. Verified by reading. Differences: a repeatable `--filter`, no timestamp in the folder name, a manifest file, the demo diff prints the profile table and the feature table separately (the real one merges both tables into one set of three lists), the real script scans a real table |
| `tools/parity.py check` | `check_dynamodb.py --compare-local` | The same checks in spirit (item exists, key, `enabled`, version, payload, equality with the file); profiles only |
| `tools/parity.py git` | `compare_deployed_config.py` (`--git-ref`, working tree without it) | Environment against a ref; differing key names and a short hash, never values. The real script covers the feature configs of one form and the profiles they reference and exits 0, 1 or 2; the demo covers everything and exits 0 or 1 |
| `tools/parity.py envs` | None | **No real counterpart.** The repository has no environment-against-environment audit for the config tables; the nearest is `ocr_eval_mlflow/scripts/audit/verify_dev_uat_parity.py`, which compares static deployment files, not table items. The demo audit is an idea, not a tool |
| `tools/job.py` | A real job on the environment (and `trace_job.py` for its trace) | Invented rules: a profile item present and enabled, integer keys really integers, needed code live, both feature configs present. The `local` mode stands for a lenient local run. `trace_job.py` is not modelled |
| `tools/safe_push.py` | **No repository tool.** The procedure of page 6 (and the release agent's G5 steps in outline) | **A demo choice.** The nine steps map to page 6 as follows: 1 login (the "environment and login" line of the push note), 2 clean checkout (procedure step 2), 3 scope (the exact filter and both tables), 4 code first (procedure step 1), 5 dry run (step 5), 6 backup (step 4), 7 push (step 6), 8 read-back (step 7 and part of 8), 9 one real job (step 9). Not in the wrapper: "check nobody else is pushing" (step 3), the sync of the mirror and project copies (step 10), the ticket-at-a-time rule, and every approval |
| `tools/rollback.py` | The release kit's `06_rollback.sh` (restore of the pinned pre-push backup after a dry run, typed confirmation) and the bug-fix agent's restore | **A model of a hypothesis.** The real script was not tested (its header was read by a reviewer); the demo implements a put-only restore, which leaves items the push created. The stale-backup check and the `--delete-leftovers` step are demo choices |
| `tools/gate.py` | The release agent's phase G6 (`.github/agents/uat-to-prod-deploy.agent.md`) | The three clauses as written: `d_PU <= d_AA + max(1 percentage point, 2 cells)`, no BU confirmed field from stable-correct to wrong, flips `<= ceil(d_AA x stable cells)`; UAT cells classed stable-correct, stable-wrong, unstable; the recheck rule for a confirmed flip; the "cannot tell run-to-run variation from a change" line. **The formula comes from the agent's text; the kit scripts behind it were not read.** The unit of `d` and "stable cells" are our readings |
| `tools/faults.py` | Case AJ (missing feature config), AK (wrong branch), AL (a type that passes locally and fails on the real path: same family), and the procedure of pages 3, 6 and 7 | Reconstructions of the shape of each failure, not replays. `stale_backup`, `filter_omitted`, `pushed_before_code` and `leftovers_after_restore` have no lettered case |
| `tools/run_demo.py walkthrough` | The path of pages 4 to 7 | A story of 20 steps; the real release has more steps and approvals |
| `tools/check_parity.py` | `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` | Runs the real `assess(..., fetch=False)` on temporary git repositories and compares verdicts and counts |

Not modelled at all: the pull request itself (`open_pr.py`: a dry run by default, `--confirm` creates it; page 4 and Appendix C), the release kit's pinned backup and pinned commit (`PINNED_BACKUP`, `CONFIG_SHA`), its typed confirmation words and its verify step (`VERIFY PASSED`), `trace_job.py`, the deployment test suite, Jira, and the AWS login itself.

## Honest gaps: read before quoting the demo

1. **The safe wrapper is a demo choice, not a repository tool.** There is no script that takes a backup, shows a diff, checks the branch and reads back in one run. Page 6 describes the procedure; page 10 says to build a wrapper after a month of doing it by hand. If someone asks "which command do we run?", the answer is the init scripts plus the snapshot script plus a person, not `safe-push`.
2. **The restore is a hypothesis.** The release kit's restore script was not tested. The kit's own script header (read by a reviewer, not tested) says items that did not exist at backup time are not deleted; treat as documented, not proven. Whether it removes items that are not in the backup is unknown; the demo's answer ("no") is a plausible reading of upsert-only scripts, not a fact. Time to roll back is unknown and unmeasured.
3. **The gate formula comes from the release agent text.** The kit scripts that compute `d_AA`, `d_PU` and the stable cells are local to each release and were not read. The demo implements the arithmetic as the agent file writes it, with our reading of the unit and of "stable cells". The worked example uses 390 stable cells (the example of page 5), the `pass` scenario 394; both give a flip limit of 6.
4. **The promotion check is the only piece verified against the real code at runtime.** Everything else is mapped by reading.
5. **Environment-against-environment parity has no real tool.** `parity envs` shows the idea; the real checks compare an environment with git.
6. **The branch rule per environment is a demo choice.** The demo pushes `dev` from `develop`, `uat` from `uat` and `prod` from `main`; the release agent pins one commit for production.

## Differences and limits of the demo

| Topic | Demo | Production | Consequence |
|---|---|---|---|
| Store | JSON files, whole-item put, no delete method | Cloud tables | No conditional writes, throttling, consistency or scan cost; a table scan duration is unknown |
| Caching in a running service | The job reads the store directly | A worker may keep a profile for some time (not verified) | A push "applies from the next job" is a hypothesis (page 3) |
| Items | A few keys per item, invented | Real profiles and feature configs | The diff and hash lines show shapes, not content |
| Writers | One at a time; two staged cases | Several people and sessions | A second writer is only staged by hand; the wrapper cannot see one that overwrites an item it is about to overwrite anyway |
| Rollback | A put-only restore model | Unknown script behaviour; the kit's header (read by a reviewer, not tested) says nothing is deleted: documented, not proven | Ask DevOps; rehearse once in UAT |
| Gate | Arithmetic on invented counts | The kit computes from run results | The demo shows the rule's shape and its leniency, not a real regression |
| Approvals | None | The user approves each push, merge and restore | A PASS or VERIFIED in the demo is never approval |
| Environments | Three fake stores; `--login` stands for the login | One SSO login per environment, chosen outside the script | The real scripts have no environment argument: the demo's `--login` is a device |
| Jira, pull requests, deploy pipelines | Not modelled (`git ff` stands for a pull request) | Real | The demo cannot say anything about statuses or pipelines |
| Data | 4 tickets, 3 forms, 2 countries, a handful of items | Real forms | Small on purpose, so the story fits on a screen |

## How to adapt it to your own process

The point of adapting is to ask "what would this check do on a change shaped like ours?", never to produce a number to quote.

1. **Copy the folder** and work in the copy.
2. **Describe your world.** In `tools/seed.py` set the tickets, the files per ticket (`profile_payload`, `extraction_config`, `validation_config`, `form_files`), the code feature that one ticket needs (`NEW_CODE`) and the promotion histories (`SCENARIO_TICKETS`, `SCENARIO_NOTES`, `scenario_repo`). Use only invented names; never put real profile ids, table names or document values in it.
3. **Describe what a job needs.** In `tools/job.py` set `REQUIRED_FEATURES`, `INT_PROFILE_KEYS` and `INT_FEATURE_KEYS` to the rules your real service enforces (confirm them by reading the service code, as page 3 did).
4. **Describe your branches.** `ENV_BRANCH` in `tools/common.py` maps each environment to the branch it is pushed from; change it if your release pins a commit.
5. **Add your own faults** as functions in `tools/faults.py` that take the work folder and return True when the fault reproduced and was caught as designed, and register them in the `FAULTS` dictionary.
6. **Update the tests and the expected output deliberately.** Many of the 106 tests assert the invented numbers of the original world; rewrite the assertions you need, then regenerate `EXPECTED_OUTPUT.md` with `python3 -B tools/capture_expected.py` and keep the SIMULATION sentence.
7. **Label everything.** Keep "SIMULATION" in every output that shows an invented value, and say in any page that quotes it which parts are demo choices.

## Never load real data

The demo needs shapes, not content. Do not put real profile ids, table names, host names, ticket ids, job ids, document values or credentials into the demo folder, its tests or its expected output. If you adapt the world, keep the adapted copy out of version control if it contains anything you do not want to publish.

## Data note

All data in the demo is synthetic. Ticket letters (`TKT-A` and so on), form names (`form_a`), countries (`c1`, `c2`) and every item are invented; no real form, customer, ticket, environment or table is represented. The ticket letters are not the case letters of page 8.

---

Related: [[9. Live Demo: The Release Gate Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 4, 5, 6, 7 and 9 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
