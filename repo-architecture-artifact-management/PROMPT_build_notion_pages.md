# PROMPT: Build the "Repository Architecture and Artifact Management" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Repository Architecture and Artifact Management: One Owner, One Home, One Checker". The presentation is for AI engineers who work in a multi-component OCR workspace, for their director, and for anyone who has to find, change or audit a file in it. It explains where every kind of artifact lives, who owns it, how copies are checked, how git and privacy are handled, and how to adopt the same principles in another repository.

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
Home: Repository Architecture and Artifact Management: One Owner, One Home, One Checker
  1. Why a Multi-Component Repo Feels Overwhelming
  2. Core Idea: Every Artifact Has One Owner, One Home and One Checker
  3. The Four Boxes
  4. The Artifact Catalogue
  5. One Source of Truth and Drift Checks
  6. Git Strategy for Two Kinds of Repositories
  7. Privacy by Layout
  8. Case Studies: Incidents That Shaped the Layout
  9. Live Demo: The Artifact Map Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Artifact Catalogue Table
  Appendix E: Change and Approval Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Repository Architecture and Artifact Management: One Owner, One Home, One Checker |
| 1 | 1. Why a Multi-Component Repo Feels Overwhelming |
| 2 | 2. Core Idea: Every Artifact Has One Owner, One Home and One Checker |
| 3 | 3. The Four Boxes |
| 4 | 4. The Artifact Catalogue |
| 5 | 5. One Source of Truth and Drift Checks |
| 6 | 6. Git Strategy for Two Kinds of Repositories |
| 7 | 7. Privacy by Layout |
| 8 | 8. Case Studies: Incidents That Shaped the Layout |
| 9 | 9. Live Demo: The Artifact Map Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Artifact Catalogue Table |
| A5 | Appendix E: Change and Approval Rules |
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
  - a block with language `markdown` becomes a Code block with language **Markdown**
  - preserve indentation and line breaks exactly

## Step 3: Convert links to real internal links

Every `[[Some Page Title]]` in the text must become a real Notion **page mention** (an `@` mention / link to page) pointing to the page with that exact title. Do not leave literal double square brackets in the final page. Do not link to external URLs. Do not use plain text that merely looks like a link.

If your interface cannot create page mentions, create standard internal page links (a link whose target is the page URL) and tell me.

This is what produces the backlinks. After linking, each content page should show backlinks from Home and from its neighbours.

## Step 4: Page properties and metadata

On the Home page, add these properties/lines near the top if the target database or workspace supports them; otherwise write them as plain text lines under the title (the Home text already contains Owner / Last reviewed / Audience / Length, so you only need to keep them):

- Owner: leave as the placeholder `<your name>` exactly as supplied. Do NOT invent a name.
- Last reviewed: 2026-11-26
- Tags (only if properties are supported): `OCR`, `Repository`, `Architecture`, `Governance`

## Step 5: Navigation consistency

The supplied text already contains `Navigation:` lines at the top (and, on the content pages, at the bottom) of every page. Keep them exactly. Make sure:

- Every "Previous" and "Next" points to the correct neighbour in this order: Home, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, then Appendix A, B, C, D, E, F, G, H.
- Page 1 has Home and Next only. Page 10 ends the numbered chain by pointing to Appendix A.
- Appendix H ends the whole chain (Previous and Home only).
- Appendix pages end with a "Back to [[Home]]" line.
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
4. Mermaid code blocks exist on pages 1, 2, 3, 5, 6, 7, 9, A1 and A5, with language set to Mermaid.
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
   - Keep code blocks fenced, with the language tag (`mermaid`, `json`, `bash`, `markdown`, `text`, or none). If a page body itself contains a fenced code block, use a longer outer fence so that the blocks do not break each other.
   - Replace each `[[Page Title]]` with the literal text `@Page Title` so I can recognise where to insert a page mention. Keep the title exactly.
3. A "Manual link checklist": a table with columns `Page`, `Where`, `Link target`, listing every `@` link location (so I can verify I replaced them all).
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 1, 2, 3, 5, 6, 7, 9, A1 and A5), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Repository Architecture and Artifact Management: One Owner, One Home, One Checker

# Repository Architecture and Artifact Management: One Owner, One Home, One Checker

> Home page. Sub-pages are listed in the contents table below.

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
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why a Multi-Component Repo Feels Overwhelming

# 1. Why a Multi-Component Repo Feels Overwhelming

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]]

---

**Time:** 3 minutes.
**Say this:** "If this workspace feels complicated, you are not slow. It really has many moving parts. The problem is not the number of parts. The problem is that, without a rule, you cannot tell which part owns which file."

## The honest count

Open the workspace root and count what you can see (at the time of writing, 2026-11-26):

| Kind | Count | Examples |
|---|---|---|
| Tracked packages in one workspace repository | 3 | `ocr_eval_mlflow` (runs experiments), `ocr_eval_projects` (projects, cases, checkers), `ocr_eval_workbench` (snapshots and reports) |
| Independent service repositories | 2 | `OCR_AWS/vision-document-ocr-service`, `OCR_AWS/ekyc_id_card_ocr` |
| Tracked support folders | 2 | `docs`, `.github` |
| Registered projects | 2 | a Japanese document project and a Philippine ID card project |
| Custom agents | 3 | a read-only guide, a bug-fix agent, a UAT-to-production release agent |
| Guide pages for workflows | 10 | `docs/guide/` |
| Ticket scenarios with templates | 25 | `ocr_eval_projects/projects/<project>/cases/_templates/` |
| Folders that exist on disk but are not in git | many | cases, knowledge, releases, deployments, dataset inputs, runtime data, `archive*`, `notion` |

Add three places outside the repository: the runtime folder `~/ocr_runtime/<project_id>/`, scratch folders in `/tmp`, and a secure mount for source documents. A newcomer sees all of these at once.

## The ten questions every newcomer asks

1. Where is the truth for a deployed profile?
2. Can I run an experiment in this folder?
3. What do I commit, and what do I never commit?
4. Why is my case folder not in git?
5. Which copy of this config do I edit?
6. Which dataset version is the newest?
7. Why do I have two checkouts of the service repository?
8. Where do my notes about this ticket go?
9. Who owns this file, and who must approve a change?
10. How do I know the documentation is still true?

Every one of these is a question about **ownership and location**. None is about OCR. That is why the layout needs a theory and not just a folder listing.

## What the confusion costs

These are real incidents, told without names or numbers that identify a customer. Page 8 tells the full stories.

| Symptom | What it cost | Page that explains the rule |
|---|---|---|
| A cloud-sync folder wrote old file versions over newer ones | Committed refactors appeared reversed on disk; time lost to false conflicts | [[8. Case Studies: Incidents That Shaped the Layout]] |
| The same profile existed in several places and one was older | A byte-for-byte mirror test failed for reasons nobody could explain at first | [[5. One Source of Truth and Drift Checks]] |
| Dataset version pins were stale in four places | Regression runs used an old ground truth for weeks | [[5. One Source of Truth and Drift Checks]] |
| A real key was committed in a test config | A rotation and an access review, because git history keeps everything | [[7. Privacy by Layout]] |
| A full test suite quietly talked to a real cloud account | 69 test failures that nobody understood, caused by one exported environment variable | [[8. Case Studies: Incidents That Shaped the Layout]] |
| `git stash` or `git clean` was considered while private data sat in ignored folders | A risk of unrecoverable loss, because ignored folders have no history | [[6. Git Strategy for Two Kinds of Repositories]] |

## A picture of the problem

```mermaid
flowchart LR
  Q[A newcomer with a question] --> A{Is the answer in a file?}
  A -->|yes| B[Which of the many copies?]
  A -->|no| C[Which folder should it live in?]
  B --> D[No rule: guess]
  C --> D
  D --> E[Silent drift, leaks, lost work]
```

The rest of this document replaces "guess" with "look it up": a short theory (page 2), four boxes (page 3), a catalogue (page 4), and checkers (page 5).

## A concrete example: one innocent edit

An engineer wants to change a hint for one field of a form. Without a rule, the file looks like this to them:

- a profile file in the service repository (what runs in production),
- a byte copy of that profile in the experiment package,
- an evaluation bundle with a similar name in the same package,
- a project copy of that bundle,
- a registry entry that stores a hash of the project copy.

Which one do they edit? With the rules in this document the answer is fixed: the evaluation bundle has one editable owner, the mirror is never edited by hand, the project copy is overwritten by a sync script, and the registry hash is checked. Page 2 follows this exact chain.

## Key takeaways

1. The workspace has many parts on purpose: separate owners, separate blast radius, separate git histories.
2. The ten newcomer questions are all about ownership and location, not about OCR.
3. Past incidents (sync overwrite, drift, stale pins, a committed key, test contamination) each came from a missing owner, home or checker.
4. The cure is a small, repeatable theory, not a bigger folder listing.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[3. The Four Boxes]] | [[Appendix B: Glossary and FAQ]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Every Artifact Has One Owner, One Home and One Checker

# 2. Core Idea: Every Artifact Has One Owner, One Home and One Checker

Navigation: Previous: [[1. Why a Multi-Component Repo Feels Overwhelming]] | [[Home]] | Next: [[3. The Four Boxes]]

---

**Time:** 5 minutes.
**Say this:** "For every file that matters we can answer three questions in one line: who decides what is true, where the original lives, and which script would tell us if a copy is wrong. If we cannot answer all three, that file is a risk."

## The idea

An **artifact** is anything we produce or depend on: a profile, a dataset version, a case record, a document, a script, a rule. Each artifact gets a triple.

| Part | Question it answers | Example |
|---|---|---|
| Owner | Who decides what is true, and who approves a change? | The service team owns the deployed profile; the experiment package owns the editable evaluation config |
| Home | Where does the one original live? | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/bundled_profiles/` |
| Checker | What proves that every copy still equals the original? | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --check` |

If a triple is incomplete, the artifact is either unowned (nobody fixes it), homeless (found in many places) or unchecked (drift stays invisible).

## The three rules

1. **One source of truth.** Every fact has one home. Other places link to it, or hold a derived copy.
2. **Derived copies are checked, not trusted.** A copy is allowed (offline runs, reproducibility) only if a script compares it to the original and fails loudly.
3. **Private stays local; only hashes, counts and IDs are tracked.** Customer values never enter git. The repository tracks code, config, templates and manifests. A manifest says "this document has this hash", never "this is the document".

Rules 1 and 2 are the subject of pages 3 and 5. Rule 3 is the subject of page 7.

## Worked example: one deployed profile and all its copies

The service repository holds a profile that production uses. Follow it through the workspace.

| Step | Where | What it is | Who changes it | Checker |
|---|---|---|---|---|
| 1 | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/bundled_profiles/` | The original (the deployed pipeline profile) | The service owner, by pull request only | The service repository's own tests and review |
| 2 | `ocr_eval_mlflow/config/bundled_profiles/` | A byte-for-byte mirror, about two dozen files | Nobody by hand; `sync_ocr_aws_config_mirror.py --write` copies it | `--check` of the same script, and `tests/test_ocr_aws_config_mirror.py` |
| 3 | `ocr_eval_mlflow/config/bundles/` | Evaluation bundles (overlays and policies kept apart from the mirror on purpose) | The experiment package owner | Reviewed with the experiment code |
| 4 | `ocr_eval_projects/projects/<project>/config/bundles/` | A project copy for reproducibility and offline runs | Nobody by hand; `sync_project_config.py --write` overwrites it | `sync_project_config.py` (default is check) |
| 5 | `ocr_eval_projects/projects/<project>/config/workbench/profile_registry.json` | A registry that stores a hash of each project bundle | The project | `registry_drift` inside `sync_project_config.py` |
| 6 | The service's runtime table in the cloud | The copy the running service reads | Pushed by a script, only after approval | A read-back diff after the push |

Two details matter.

- The mirror (step 2) and the evaluation bundles (step 3) are **different artifacts** that sit in the same package. The mirror holds the deployed shape. The bundles hold evaluation overlays. The mirror's own README says it is kept apart so provenance can tell source files from overlays.
- The project copy checker is wired to one project at the time of writing (the Japanese document project). The other project does not have the same copy pairs. Know the scope of a checker before you trust its PASS.

```mermaid
flowchart TD
  S[Original: service repo profile] -->|sync script write| M[Mirror in experiment package]
  M -. byte compare test .-> S
  E[Editable owner: forms, policies, bundles] -->|sync_project_config write| P[Project copy]
  P -. drift check .-> E
  P --> R[Registry with bundle hash]
  R -. registry check .-> P
  S -->|approved push script| D[Runtime table]
```

Solid arrows mean "copied from". Dotted arrows mean "checked against". Every solid arrow has a dotted arrow beside it.

## What "owner" means in practice

The owner is not the person who last touched the file. It is the role whose approval is required. Two examples from this workspace:

- The original profiles belong to the service repository. The workspace owns the **copies**. Changes reach the original only through a pull request in that repository.
- The identity-card service repository serves two markets. It is never edited without its own owner, because a change would reach both.

## Counter-example: a missing checker

A dataset version was pinned by name in a profile, a README, a guide and a constants file. Nobody owned the "which version is current" fact. When a new frozen version appeared, the four places went stale one by one, and regression runs used an older ground truth for weeks. The fix made the version chain itself the owner (a `lineage.json` ledger per version, queried by `dataset_version.py list`), and added a rule to grep for the old name after a new version. The lesson: a fact with many hand-edited homes will drift.

## Key takeaways

1. Give every artifact an owner, a home and a checker. If one is missing, write it down as a known gap.
2. A copy is fine; an unchecked copy is not.
3. Mirror files are never edited by hand: you change the original and re-sync.
4. Know what a checker covers. A PASS only speaks about the pairs the script compares.
5. Private values stay local; tracked files hold only hashes, counts, IDs and field names.

---

Related: [[3. The Four Boxes]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix A: Templates]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[1. Why a Multi-Component Repo Feels Overwhelming]] | [[Home]] | Next: [[3. The Four Boxes]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Four Boxes

# 3. The Four Boxes

Navigation: Previous: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[Home]] | Next: [[4. The Artifact Catalogue]]

---

**Time:** 8 minutes.
**Say this:** "The workspace is four boxes with one job each, plus a documentation box and an archive. When you are unsure where something goes, ask which box's job it is. The answer is almost always obvious."

## The boxes at a glance

| Box | Folder | Job in one line |
|---|---|---|
| 1. Service layer | `OCR_AWS/` (two independent repositories) | Deployed pipeline code and production configuration |
| 2. Experiment layer | `ocr_eval_mlflow/` | Run experiments, track them, own editable evaluation config and datasets |
| 3. Project and case layer | `ocr_eval_projects/` | Register projects, hold tickets (cases), knowledge, releases, checkers and bug-fix tooling |
| 4. Analysis layer | `ocr_eval_workbench/` | Select runs, build snapshots, compare, report |
| Support | `docs/`, `.github/` | Rules, guides, workspace map, custom agents |
| Archive | `archive/`, `archive_backup_OCR_eval/` | History only; never part of any workflow |

`ocr_eval_mlflow`, `ocr_eval_projects`, `ocr_eval_workbench`, `docs` and `.github` share **one** git repository (the workspace repository). `OCR_AWS/` is outside it: each service repository has its own git history, its own branches and its own remote.

## What flows where

```mermaid
flowchart LR
  subgraph B1[Box 1 Service layer]
    SVC[Deployed code and profiles]
  end
  subgraph B2[Box 2 Experiment layer]
    MIR[Mirror of profiles]
    CFG[Editable config and datasets]
    RUN[Runners and MLflow runs]
  end
  subgraph B3[Box 3 Project and case layer]
    CP[Project config copies]
    CASE[Cases and knowledge]
    CHK[Checkers and tooling]
  end
  subgraph B4[Box 4 Analysis layer]
    SNAP[Snapshots and reports]
  end
  SVC -->|byte mirror| MIR
  CFG -->|sync script| CP
  CP --> RUN
  RUN -->|runs tagged by ticket and project| SNAP
  CASE --> SNAP
  CHK -.guards.-> CP
  CHK -.guards.-> MIR
```

Read the arrows as "this box supplies that box". There is no arrow from the analysis box to anything else: it reads and reports, it never writes back into config.

## Box 1: Service layer (`OCR_AWS/`)

| Question | Answer |
|---|---|
| Purpose | The deployed extraction and classification service and its production profiles |
| Owns | Original profiles and feature configs, service code, service tests |
| Never does | Experiments, experiment files, customer sample documents committed to git |
| Example artifact | A bundled profile for one form |
| Who changes it, how | The service owner, by pull request from a `fix/` or `feat/` branch cut from a freshly pulled `develop` |

One of the two repositories serves two markets; it is never edited without its own owner. The workspace repository does not track `OCR_AWS/` at all (the folder is git-ignored), so a mistake there cannot be "fixed" by a workspace commit.

## Box 2: Experiment layer (`ocr_eval_mlflow/`)

| Question | Answer |
|---|---|
| Purpose | Run A/B experiments on frozen datasets with MLflow tracking |
| Owns | `config/forms`, `config/policies`, `config/bundles` (editable owner), the byte mirror of service profiles, dataset versions and their ground-truth lineage, `dataset_registry` release manifests |
| Never does | Edit the original service profiles (it keeps a mirror), keep runtime data inside the repository, track customer inputs or ground-truth values in git |
| Example artifact | A dataset version folder with a tracked `lineage.json` and ignored `input/` and `ground_truth/` |
| Who changes it, how | Engineers, by commit to the workspace repository; dataset versions only through `scripts/datasets/dataset_version.py` |

Runtime data (the MLflow store, run outputs, caches) lives in `~/ocr_runtime/<project_id>/`, outside both the repository and the cloud-sync folder.

## Box 3: Project and case layer (`ocr_eval_projects/`)

| Question | Answer |
|---|---|
| Purpose | Hold everything specific to one project and one ticket, and guard consistency |
| Owns | Per-project `project.json`, config copies, the profile registry, `cases/` (one `case.json` and one `handoff.md` per ticket), `knowledge/`, `releases/`, `deployments/`, tooling in `scripts/bugfix`, and the checkers in `scripts/` |
| Never does | Run experiments (box 2 does), store customer values in `case.json` |
| Example artifact | A case record with a machine-checked phase checklist |
| Who changes it, how | The engineer or agent on the ticket, with `case.py` commands; checker scripts by reviewed commit |

Most of its folders are local only. The tracked part is code, templates, `README.md` files and sanitized `*.example.json` files.

## Box 4: Analysis layer (`ocr_eval_workbench/`)

| Question | Answer |
|---|---|
| Purpose | Turn runs into comparable snapshots and reports |
| Owns | Snapshots, comparisons, report builders, a dashboard |
| Never does | Keep a config copy of its own; it reads bundles and registry from the project layer |
| Example artifact | An immutable snapshot of selected runs |
| Who changes it, how | Engineers, by commit; generated output goes to the runtime folder, not into the repository |

## Support and archive

- `.github/copilot-instructions.md` holds the rules every agent loads; `.github/workspace-map.json` is the single source of truth for folder ownership; `.github/agents/` holds one file per role. `docs/` holds living documentation, reviewed within 30 days.
- `archive/` and `archive_backup_OCR_eval/` are history. They are git-ignored and registered in the map as archive.

## Why four boxes and not one repository

| Reason | Effect |
|---|---|
| Blast radius | A change to evaluation code cannot alter production config; production config changes only through the service repository's review |
| Ownership | Each box has a different owner and approval path |
| Independent git | Service repositories have their own remotes, branches and release rhythm; they must not be switched or rebased by a workspace command |
| Privacy | The box that handles customer-shaped data (datasets, cases) can be ignored by default, and the box that holds code can be shared |
| Replaceability | The analysis box can be rewritten without touching how runs are made |

## Example: where does this go?

| You want to... | Box | Folder |
|---|---|---|
| Change a prompt hint for a form | 2 (editable owner), then re-sync copies | `ocr_eval_mlflow/config/bundles/` |
| Record why a ticket was closed without a fix | 3 | `cases/<TICKET>/handoff.md` and the knowledge file |
| Compare two runs and make a report | 4 | `ocr_eval_workbench/` scripts; output in the runtime folder |
| Fix a defect in service code | 1 | A `fix/` branch in a worktree of the service repository |
| Note a tooling gotcha | Support | `docs/lessons.md` |

## Key takeaways

1. Four boxes, one job each: service, experiment, project and case, analysis; plus support and archive.
2. Only the service layer is a separate git repository; it is never edited from a workspace commit.
3. The experiment box owns editable config; the project box holds checked copies and the case records.
4. The analysis box has no config of its own and never writes back.
5. When unsure where something goes, ask which box's job it is.

---

Related: [[4. The Artifact Catalogue]] | [[6. Git Strategy for Two Kinds of Repositories]] | [[Appendix D: Artifact Catalogue Table]]

Navigation: Previous: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[Home]] | Next: [[4. The Artifact Catalogue]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. The Artifact Catalogue

# 4. The Artifact Catalogue

Navigation: Previous: [[3. The Four Boxes]] | [[Home]] | Next: [[5. One Source of Truth and Drift Checks]]

---

**Time:** 6 minutes.
**Say this:** "This is the table you use when you find a file and wonder what it is. Group it, then look up whether it is in git, who owns it and what checks it. The full version is in Appendix D."

## How to read the catalogue

Each row answers the triple from page 2, plus two more columns:

| Column | Meaning |
|---|---|
| Where | Folder pattern (placeholders in angle brackets) |
| Git | **tracked** (in the workspace repository), **local** (git-ignored, on this machine only), **external** (another repository or outside the repository) |
| Owner | The role that approves a change |
| Frozen or living | Frozen artifacts are never edited after they are final; living artifacts are edited and re-dated |
| Checker | What detects a wrong or stale copy |

The authority for tracked versus local is `.gitignore` plus `docs/local-data-map.md`. Run `git check-ignore -v <path>` to see which rule applies to a path.

## Group 1: code and configuration

| Artifact | Where | Git | Owner | Frozen or living | Checker |
|---|---|---|---|---|---|
| Service code and tests | `OCR_AWS/<service repo>/` | external (own repository) | Service owner | Living, by pull request | Service tests and review |
| Original profiles and feature configs | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/{bundled_profiles,feature_configs}/` | external | Service owner | Living | Mirror test and mirror script |
| Byte mirror of the originals | `ocr_eval_mlflow/config/{bundled_profiles,feature_configs}/` | tracked | Copy of the service owner's files | Living (re-synced) | `sync_ocr_aws_config_mirror.py`, `tests/test_ocr_aws_config_mirror.py` |
| Editable evaluation config | `ocr_eval_mlflow/config/{forms,policies,bundles}/` | tracked | Experiment package owner | Living | Project copy check; the test suite |
| Project config copies | `ocr_eval_projects/projects/<project>/config/{forms,policies,bundles}/` | tracked | Copy of the experiment owner's files | Living (re-synced) | `sync_project_config.py` |
| Profile registry | `ocr_eval_projects/projects/<project>/config/workbench/profile_registry.json` | tracked | The project | Living | `registry_drift` (hash and metadata) |
| Scripts and packages | `*/scripts/`, `*/src/` | tracked | Package owner | Living | Tests; `docs/guide/scripts-catalog.md` is regenerated by `build_scripts_catalog.py` |

## Group 2: datasets and ground truth

| Artifact | Where | Git | Owner | Frozen or living | Checker |
|---|---|---|---|---|---|
| Dataset version manifest and ledger | `ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/{lineage.json,mlflow_dataset_manifest.json}` | tracked | Experiment package owner | Frozen when `status` is frozen | `dataset_version.py verify --all` |
| Dataset inputs and ground-truth values | `.../versions/<version>/{input,ground_truth}/` | local | Same | Frozen with the version | Hashes in the manifest |
| BU-reported case inputs and partial ground truth | `.../<dataset>/bu_reported_cases/<case>/` | local (reference file tracked) | Same | Frozen once promoted | Snapshot hashes |
| BU case snapshots | `.../bu_reported_cases/snapshots/<date>.json` | tracked | Same | Frozen | Hash-verified when materialized |
| Official release manifests | `ocr_eval_mlflow/dataset_registry/` | tracked | Same | Frozen | Content comparison in `sync_project_config.py` |

## Group 3: runs and evidence

| Artifact | Where | Git | Owner | Frozen or living | Checker |
|---|---|---|---|---|---|
| MLflow store and artifacts | `~/ocr_runtime/<project_id>/mlflow/` | external (outside repository) | Whoever ran the experiment | Append-only records | The MLflow client or viewer; never open the SQLite file directly |
| Reports, snapshots, caches, exports | `~/ocr_runtime/<project_id>/{reports,snapshots,cache,exports,runs}/` | external | Analysis layer | Snapshots frozen | Snapshot hashes |
| Ticket scratch | `/tmp/<ticket>_scratch/` | external, disposable | The engineer | Disposable | None: copy results into the case `evidence/` first |

## Group 4: cases, knowledge, releases

| Artifact | Where | Git | Owner | Frozen or living | Checker |
|---|---|---|---|---|---|
| Case record | `ocr_eval_projects/projects/<project>/cases/<TICKET>/case.json` | local | Engineer on the ticket | Living during the ticket | `case.py validate` |
| Case handoff | `.../cases/<TICKET>/handoff.md` | local | Same | Living | `check_handoffs` in `check_docs.py` (needs `last_reviewed`, live paths) |
| Knowledge per project and form | `.../knowledge/{project.md,forms/<form>.md}` | local | Project | Living; failed attempts kept | `check_knowledge` (review date within 90 days, section 1 present, live paths) |
| Release records and manifests | `.../releases/<dataset>/<release>/` | local (templates tracked) | Project | Frozen once released | `sync_project_config.py` compares document ids and hashes with the experiment package's release manifest |
| Deployment folders | `.../deployments/<release-id>/` | local (templates tracked) | Release owner | Living until closed | The release agent's hooks and phase checklist |
| Migrations and prompt iterations | `ekyc_id_card_ph/{migrations,prompt_iteration}/` | local (templates tracked) | Project | Living | Templates; manual |

## Group 5: documentation and agents

| Artifact | Where | Git | Owner | Frozen or living | Checker |
|---|---|---|---|---|---|
| Workspace map | `.github/workspace-map.json` | tracked | Workspace maintainer | Living | `check_workspace_map.py` |
| Shared rules | `.github/copilot-instructions.md` | tracked | Workspace maintainer | Living | Reviewed with the agents |
| Custom agents | `.github/agents/*.agent.md` | tracked | Workspace maintainer | Living | `check_agents` (pinned model, size cap, live hook scripts and paths) |
| Docs and guides | `docs/*.md`, `docs/guide/*.md` | tracked | Workspace maintainer | Living | `check_docs` (reviewed within 30 days, live backticked paths) |
| Knowledge templates | `docs/templates/knowledge/` | tracked | Workspace maintainer | Living | Kept outside `knowledge/` so the knowledge linter does not date-check them |
| Frozen history | git tags | tracked in git history | Workspace maintainer | Frozen | Tags are never edited |

## Group 6: secrets and local configuration

| Artifact | Where | Git | Owner | Frozen or living | Checker |
|---|---|---|---|---|---|
| Environment files | `.env`, `ocr_eval_mlflow/config/env/*.env.example` | real files local; `*.example` tracked | Each engineer | Living | `.gitignore` rules |
| Project company identifiers | `ocr_eval_projects/projects/<project>/bugfix_profile.json` | local; `bugfix_profile.example.json` tracked | Project | Living | Tools and tests read the real file; the example holds `<placeholders>` |
| Internal endpoints | `ocr_eval_mlflow/config/env/endpoints.local.json` | local; `endpoints.example.json` tracked | Engineer | Living | Tests use fake values from `tests/conftest.py` |

## Frozen versus living

| | Frozen | Living |
|---|---|---|
| Examples | A dataset version with status frozen, a BU snapshot, a released manifest, a git tag | Docs, the workspace map, case records, knowledge, config in the editable owner |
| How it changes | It does not. A new version is created instead | Edited in place, re-dated, re-checked |
| Where the change is recorded | A new version, a new snapshot, a ledger entry | git history, `last_reviewed`, the case checklist |
| Risk if you edit it anyway | Old runs and numbers can no longer be reproduced | Low, if the checker runs |

Rule of thumb: if a number or a decision was made on top of the artifact, treat it as frozen and add a successor.

## A reminder: "not in git" is not "backed up"

Local folders such as `cases/`, `knowledge/`, `deployments/` and `migrations/` have no git history. `docs/local-data-map.md` says to keep a separate copy if they must survive a disk loss. Page 8 lists this under known gaps.

## Key takeaways

1. Six groups cover everything: code and config, datasets, runs, cases and knowledge, docs and agents, secrets and local config.
2. For each artifact ask three things: tracked or local, who owns it, what checks it.
3. Frozen artifacts get successors, never edits; living artifacts get dates and checkers.
4. Every local-only folder has a tracked README or `_templates/` that explains it.
5. Local does not mean backed up.

---

Related: [[5. One Source of Truth and Drift Checks]] | [[7. Privacy by Layout]] | [[Appendix D: Artifact Catalogue Table]]

Navigation: Previous: [[3. The Four Boxes]] | [[Home]] | Next: [[5. One Source of Truth and Drift Checks]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. One Source of Truth and Drift Checks

# 5. One Source of Truth and Drift Checks

Navigation: Previous: [[4. The Artifact Catalogue]] | [[Home]] | Next: [[6. Git Strategy for Two Kinds of Repositories]]

---

**Time:** 7 minutes.
**Say this:** "We do not try to prevent copies. We make drift loud. Every copy has a script that compares it to its original, and one hook runs the cheap checks on every commit. Checked, not trusted."

## The problem in one line

Copies are useful (offline runs, reproducible projects). Copies that nobody compares become a second truth. Drift is not a mistake someone makes once; it is what happens by default when two files can differ.

## The mirror chain

```mermaid
flowchart LR
  A[Service repo originals] -->|sync_ocr_aws_config_mirror write| B[Mirror in experiment package]
  B -. mirror test and check mode .-> A
  C[Editable owners: forms, policies, bundles] -->|sync_project_config write| D[Project copies]
  D -. config_drift .-> C
  D --> E[profile_registry.json hashes]
  E -. registry_drift .-> D
  F[Release manifest, experiment side] -. release_drift .-> G[Release manifest, project side]
```

Two chains, two checkers, one pattern: **original, copy, command that overwrites the copy, command that compares**.

## What each checker verifies

| Checker | Scope | What it compares | Output and exit |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` (options `--source-root`, `--mirror-root`, `--check` or `--write`, optional `--manifest`) | Service `bundled_profiles` and `feature_configs` against the mirror | SHA-256 of every JSON file; lists missing, extra and changed files | Status PASS or BLOCKED. With `--write` it copies from the source and fails if parity is still not reached |
| `ocr_eval_mlflow/tests/test_ocr_aws_config_mirror.py` | The same two folders | File lists equal and every hash equal | A test failure. It reads `OCR_AWS/` inside the workspace, so the service repository must be checked out there |
| `ocr_eval_projects/scripts/sync_project_config.py` (option `--write`) | Project `forms`, `policies`, `bundles` against `ocr_eval_mlflow/config`; the profile registry; release manifests | Byte equality of copies; a copy file with no owner file counts as drift; registry bundle path exists, hash matches, profile id and form name match; release documents and ground-truth hashes agree | Lines `[DRIFT] ...`, then PASS or FAIL; exit 0 or 1. Default is check; `--write` overwrites drifted copies and never deletes |
| `ocr_eval_projects/scripts/check_workspace_map.py` | `.github/workspace-map.json` against the real folder tree | See next section | Lines `[MAP] ...`, PASS or FAIL |
| `ocr_eval_projects/scripts/check_docs.py` | Agents, docs, knowledge, handoffs, skills | See next section | Lines `[DOCS] ...`, PASS or FAIL |
| `ocr_eval_projects/scripts/bugfix/case.py validate` | Every ticket case | Checklist and rules of the bug-fix workflow | Validation result per case |
| `ocr_eval_mlflow/scripts/datasets/dataset_version.py verify --all --dataset-dir <dir>` | One dataset family | Ledger, parent chain and hashes of dataset versions | Verification result |

Note the scope limit again: the project copy pairs are defined for one project in the code. A PASS from `sync_project_config.py` does not speak about the other project.

## The workspace map checker

The map (`.github/workspace-map.json`, schema `ocr-workspace-map/v1`) is the single source of truth for folders and owners. `check_workspace_map.py` fails when:

- the map's `last_verified` date is older than `max_age_days` (30);
- an entry has a missing field, a status outside `active, legacy, runtime, external, archive`, or a git value outside `tracked, ignored, mixed`;
- a registered folder does not exist, or a listed key file is missing;
- an entry says `ignored` but the path is not actually ignored;
- an entry marked restricted data is fully tracked;
- a folder exists but is not in the map;
- a folder name looks accidental (it contains `$` or `(pwd)`), or a markdown file sits at the workspace root.

The maintenance rule in the map itself says: whoever adds, moves or deletes a folder or script updates the map and runs the checker in the same session. The checker refuses an old date, but a person sets the date; nothing updates it automatically.

## The docs linter

`check_docs.py` runs five groups of checks:

| Group | What fails |
|---|---|
| Skills | More than one `SKILL.md`, bad front matter, files over the size cap |
| Agents | `.github/agents/*.agent.md` without a description or a pinned `model:`, over 250 lines, a hook script that does not exist, a backticked path that does not exist; any file left in `.github/prompts/` |
| Docs | `docs/*.md` or `docs/guide/*.md` without `last_reviewed`, or reviewed more than 30 days ago; a file with a ticket-like name; dead backticked repository paths |
| Knowledge | A local knowledge file without `last_reviewed`, reviewed more than 90 days ago, without the section "1. Facts and gotchas", or with dead paths |
| Handoffs | A case `handoff.md` without `last_reviewed` or with dead paths |

The 30-day rule is deliberate: a page that nobody re-read in a month is treated as unverified. The maintenance document says to fix the page, never the checker, and to set `last_reviewed` only after actually reading the page against the code.

## The pre-commit hook

The workspace has one hook, `ocr_eval_projects/scripts/hooks/pre-commit`, installed per clone by `bash ocr_eval_projects/scripts/install_git_hooks.sh`. It copies the hook into the repository's hook folder, which matters because the git directory is separate from the working folder.

| What the hook runs | What it does not run |
|---|---|
| `check_docs.py` | The three test suites |
| `check_workspace_map.py` | `sync_project_config.py` (project copy drift) |
| `case.py validate` for each of the two projects | `dataset_version.py verify` |

If any of the three fails, the commit is blocked and a message points to `docs/maintenance.md`. Bypassing the hook (`--no-verify`) needs the user's approval, and the agent hooks ask before running such a command. Because tests and copy-drift checks are not in the hook, they are in the **health checks** instead.

## Health checks

Run at the start of a session and before the final commit (`docs/maintenance.md` lists the exact commands):

1. The three test suites (experiment, analysis, project packages).
2. `sync_project_config.py` (default check mode).
3. `check_workspace_map.py`.
4. `check_docs.py`.
5. `case.py validate` for both projects.
6. `dataset_version.py verify --all --dataset-dir <dir>` for each dataset that has a ledger.

All must pass. The known baseline in `docs/README.md` says whether any failure is accepted; at the time of writing there are no known failing tests.

## Checked, not trusted: what to do on a failure

| Failure | First move | Do not |
|---|---|---|
| Mirror test fails | Diff the original and the mirror; the mirror is usually older than the service develop branch. Run the mirror script with `--write`, then `sync_project_config.py --write`, then rerun the whole experiment test suite | Edit the mirror by hand, or delete the test |
| `[DRIFT] differs from owner` | Decide which side is right; if the owner is right run `sync_project_config.py --write` | Edit the copy and leave the owner stale |
| `registry hash stale` | Re-record the hash after you changed a bundle on purpose | Ignore it: the registry is the proof of which bundle a project uses |
| `[DOCS] last reviewed N days ago` | Read the page against the code, fix what is wrong, then set the date | Bump the date without reading |
| `[MAP] folder exists but is not in the map` | Register the folder with an owner, status and git value | Add it to `ignored_names` to silence it |

## A boundary: the original is not checked from here

The workspace checks that copies match originals. It does not change originals. If the original is wrong, the fix goes through a pull request in the service repository, and then the mirror is re-synced. That is the "owner" part of the triple at work.

## Key takeaways

1. Every copy has a command that overwrites it and a command that compares it. Add both when you add a copy.
2. Know each checker's scope: which folders, which project, which fields.
3. The pre-commit hook runs the docs linter, the map checker and the case validator; tests and copy-drift checks are in the health checks.
4. A stale page or map is a failure by design (30 days), so documents are re-read, not just kept.
5. On a failure, fix the original or re-sync the copy; never edit a copy by hand to make a check pass.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[6. Git Strategy for Two Kinds of Repositories]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[4. The Artifact Catalogue]] | [[Home]] | Next: [[6. Git Strategy for Two Kinds of Repositories]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Git Strategy for Two Kinds of Repositories

# 6. Git Strategy for Two Kinds of Repositories

Navigation: Previous: [[5. One Source of Truth and Drift Checks]] | [[Home]] | Next: [[7. Privacy by Layout]]

---

**Time:** 8 minutes.
**Say this:** "We have two kinds of git repository and one rule set for each. The workspace repository is ours: one branch, small commits, tags before anything destructive. The service repositories belong to someone else's release process: branches, pull requests, and one worktree per ticket so nobody ever switches anybody's branch."

## Two kinds, two sets of rules

| | Workspace repository | Service repositories |
|---|---|---|
| Where | The workspace root: `ocr_eval_mlflow`, `ocr_eval_projects`, `ocr_eval_workbench`, `docs`, `.github` | `OCR_AWS/vision-document-ocr-service`, `OCR_AWS/ekyc_id_card_ocr` (each its own repository) |
| Ignored by the other | Ignores `OCR_AWS/` entirely | Not aware of the workspace |
| Branches | `main` only. No ticket branches | `develop` (integration), `main` (production), short-lived `fix/` and `feat/` branches |
| How changes land | Milestone commits straight on `main` | Pull request from a `fix/` or `feat/` branch, reviewed by the service owner |
| Remote | None by default; adding one is the user's decision | Yes, with its own release rhythm |
| History | Never amended or rewritten; tags freeze states | Normal team history; force-push only after explicit approval |
| Hook | One pre-commit hook (docs, map, cases) | The service team's own checks |
| Who owns it | The workspace maintainer | The service owner (the eKYC repository also needs its owner's approval before a branch is created, because it serves two countries) |

The split follows page 3: the service layer ships to production and has a team around it; the workspace layer is where we experiment and keep records. Mixing their git rules would let one session's experiment end up inside a production branch.

## The workspace repository

- **One branch, `main`.** A second branch in a repository that holds private-adjacent tooling and records only creates merge work. Ticket work happens in the service repository, not here.
- **Start clean.** `git status` must be empty before work starts. If it is not, list the files and ask: another session may own them.
- **Milestone commits.** Commit when a step that matters is finished (a config copy re-synced, a dataset ledger changed, a tool plus its tests). The message says what and why. The bug-fix agent prefixes ticket-related commits with a ticket label (`<TICKET>: <what and why>`) and puts workspace tooling in separate commits (`tooling(<TICKET>): ...`). No other message format is enforced.
- **Cases, knowledge and evidence never dirty `git status`**, because they are git-ignored (page 7). Only tracked changes are committed.
- **Tags before anything destructive.** At the time of writing there are about twenty tags. They name the state just before an action, for example before a folder consolidation or before an experiment with the agent setup. The maintenance guide calls tags "frozen history": never edited. Deleting stale text in a doc is acceptable because a tag keeps the old version.
- **The git directory lives outside the working folder** (and outside any cloud-synced folder). The working folder holds a small `.git` pointer file. One consequence: hooks are not versioned with the code, so the hook is copied in by an installer.
- **History was restarted before publishing.** When sensitive files may have been tracked once, the documented approach is a clean first commit with the old history kept as a `git bundle` outside the repository. Several bundle files exist next to the git directory; this chapter does not give their names.

### The pre-commit hook

Installed once per clone with `bash ocr_eval_projects/scripts/install_git_hooks.sh`. The installer asks git where its hook folder is (`git rev-parse --git-path hooks`), copies `ocr_eval_projects/scripts/hooks/pre-commit` there and makes it executable. It works with a separate git directory.

The hook runs `check_docs.py`, `check_workspace_map.py` and `case.py validate` for both projects. If any fails, the commit is blocked. It does **not** run tests, `sync_project_config.py` or `dataset_version.py verify` (page 5). Bypassing it needs the user's approval.

## The service repositories

- **Never commit on `develop` or `main`.** Work happens on a `fix/` or `feat/` branch created from a freshly fetched base.
- **Push and pull requests only after approval.** Pull requests are created with a helper script that requires an explicit confirm option, and the agent hook asks before it runs.
- **Leave the main checkout on `develop`.** Ticket work does not happen there.
- **Deployment scripts do not run from a ticket worktree.** Configuration pushes to the cloud happen only after the pull request is merged, from a clean checkout of `origin/develop`, and the production scripts are run by the user in their own terminal.

## Worktree per ticket

Why a worktree and not `git checkout`:

| Problem with switching branches in one checkout | What a worktree gives |
|---|---|
| Two sessions share one working folder; the second one's `checkout` changes the first one's files | Each ticket has its own folder and its own branch |
| Uncommitted work blocks `checkout`, and the usual escape is `git stash` | Nothing is stashed; the other folder is simply left alone |
| Ignored private files sit in the same folder as tracked ones | Switching is replaced by changing folders, so nothing untracked is ever moved |
| Two sessions can pick the same ticket | Git itself refuses to check one branch out in two worktrees |

The helper is `ocr_eval_projects/scripts/bugfix/service_worktree.py`. Commands and options, read from its argparse:

| Part | Meaning |
|---|---|
| `add`, `remove`, `show` | The three commands |
| `--ticket` (required) | The ticket label; the folder name is its lower-case form |
| `--project` | Which project's service repository to use (default: the JP project). The repository comes from `git.service_repo` in that project's local `bugfix_profile.json` |
| `--topic` | Optional suffix of the branch name |
| `--base` | Base to branch from (default `origin/develop`) |

What `add` does, in order:

1. Refuses if the worktree folder already exists ("another session may own it").
2. Runs `git fetch origin --prune`.
3. If a branch `fix/<ticket-lower>*` already exists, checks it out in the new worktree. Otherwise creates `fix/<ticket-lower>[-<topic>]` from the fetched base, never from a local branch.
4. Links the main checkout's `.venv` and `.env` into the worktree (only if they exist there).
5. Prints a small JSON record: worktree path, branch, base, base SHA.

What `remove` does: deletes the two links and runs `git worktree remove` **without force**, so git refuses when the worktree has changes. It does not delete the branch. `show` prints the worktree list of the service repository (it still requires `--ticket`, which it does not use). The folder lives at `OCR_AWS/_worktrees/<ticket-lower>`.

```mermaid
flowchart TB
  subgraph WS[Workspace repository: one branch]
    M[main: milestone commits] --> T[tags before destructive steps]
  end
  subgraph SVC[Service repository]
    D[develop checkout: stays on develop]
    R[origin/develop and origin/main]
    D -. fetch .-> R
    R -->|add: branch from fetched base| W1[worktree: fix branch, ticket one]
    R -->|add: branch from fetched base| W2[worktree: fix branch, ticket two]
    W1 -->|approved push, pull request| R
    W2 -->|approved push, pull request| R
  end
  WS -. ignores .-> SVC
```

## The never-do list, with reasons

The agent hook (`ocr_eval_projects/scripts/hooks/agent_hooks.py`) turns the risky commands below into an **ask**: the user must confirm. It is a prompt, not a lock, and it only applies in sessions that use the agents.

| Never | Because | Backstop |
|---|---|---|
| `git stash` or `git clean -f` where private ignored folders exist | Ignored folders have no history. A branch switch once stashed private evaluation files and they had to be restored by hand | Hook asks |
| Reset, restore, checkout `--` or stash work you did not create | Another session may own it | Hook asks |
| Commit on `develop` or `main` of a service repository | Those branches go to release; review is the control | Convention, review |
| Switch or reset the main service checkout for ticket work | It is shared by every parallel session | Worktree design |
| Use `--force`, or remove a worktree another session owns | You would destroy someone's open work | Script refuses; hook asks on removal |
| Amend or rewrite history in the workspace repository | Tags and records point to it | Hook asks on amend |
| `--no-verify` | The hook is the only automatic guard on docs, map and cases | Hook asks |
| Push, create or abandon a pull request without approval | Others see it; hard to undo | Hook asks |
| A multi-line commit message typed into the terminal | Corrupted text was once written into a git object. Write a file and use `git commit -F` | Convention |
| Retry a failing `git rebase` again and again | A rebase can fail deterministically on paths with a literal `*`. Use `git merge --no-edit` if the diffs do not overlap | Convention |
| Run pytest in a shell with a cloud profile exported | Tests then talk to the real cloud (page 8) | Convention: `unset AWS_PROFILE` |

## Who may do what

| Action | Agent in a session | Workspace maintainer | Service owner |
|---|---|---|---|
| Commit on workspace `main` | Yes, tracked changes only, after a clean `git status` | Yes | No |
| Tag before a destructive step | Yes | Yes | No |
| Create a worktree and a `fix/` branch | Yes (PH: ask the owner first) | Yes | Yes |
| Commit on a `fix/` branch in its worktree | Yes | Yes | Yes |
| Push, open or abandon a pull request | Only after approval | Yes | Yes |
| Merge into `develop` or `main` | No | No | Yes |
| Remove a worktree | Only after approval | Yes | n/a |
| Force-push, rewrite published history | No | Only with explicit decision | Their decision |

## Key takeaways

1. Two kinds of repository, two rule sets: the workspace has one branch and milestone commits; service repositories use branches, pull requests and review.
2. One worktree per ticket replaces branch switching, so parallel sessions cannot disturb each other and nobody needs `git stash`.
3. Tag before anything destructive; never rewrite the workspace history.
4. Each "never" has a reason in an incident; the hook turns the dangerous commands into a question for a human.
5. The hook is one guard among several: it does not run tests, and worktree cleanup is manual (page 8).

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[5. One Source of Truth and Drift Checks]] | [[8. Case Studies: Incidents That Shaped the Layout]] | [[Appendix E: Change and Approval Rules]]

Navigation: Previous: [[5. One Source of Truth and Drift Checks]] | [[Home]] | Next: [[7. Privacy by Layout]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Privacy by Layout

# 7. Privacy by Layout

Navigation: Previous: [[6. Git Strategy for Two Kinds of Repositories]] | [[Home]] | Next: [[8. Case Studies: Incidents That Shaped the Layout]]

---

**Time:** 7 minutes.
**Say this:** "We do not rely on people remembering what is private. The folder layout decides. Real files are ignored, templates are tracked, and the things that must be traceable are stored as counts, hashes and IDs. If a path is ignored, it is private by construction."

## The rule in one line

Code, configuration, templates, manifests and hashes are tracked. Everything else lives locally. Customer or patient values never go to git, tickets, pull requests, knowledge files or docs.

## Tracked versus local

| Kind of artifact | Tracked in git | Local only (git-ignored) |
|---|---|---|
| Code and tests | All three experiment-side packages | Caches, virtual environments |
| Configuration | Forms, policies, bundles, the byte mirror, project copies | The real environment files, the local endpoints file |
| Datasets | Manifests, ledgers (hashes, counts, parent chain), templates | Inputs, ground truth, predictions, raw pages, archives, spreadsheets |
| Ticket work | Case templates and the scenario guide | Every case folder: checklist, handoff, evidence |
| Knowledge | Templates (kept outside the knowledge folder) | The knowledge files for each project and form |
| Releases and deployments | Templates only | The release and deployment folders |
| Company identifiers (account ids, hosts, page ids, SSO profile names) | A sanitized `*.example.json` next to the real file | The real `bugfix_profile.json`, the local endpoints file |
| Runs and reports | Nothing | The runtime folder outside the repository |
| Secrets | `.env.example` files | `.env` and `.env.*` files |
| Other repositories, archives, this documentation series | Nothing | Ignored by the workspace repository |

`docs/local-data-map.md` is the index. Each ignored folder has a tracked `README.md` or `_templates/` folder that explains it.

## Templates tracked, real files ignored

The trick is the ignore pattern. Ignore the **contents** of a folder, then re-include the guide and the templates:

```text
ocr_eval_projects/projects/*/cases/*
!ocr_eval_projects/projects/*/cases/README.md
!ocr_eval_projects/projects/*/cases/_templates/
```

Why `cases/*` and not `cases/`: git cannot re-include a file when its parent folder itself is ignored. With `folder/*` the folder stays visible to git, so the `README.md` and `_templates/` exceptions work. The same pattern is used for migrations, prompt iterations and releases. Deployments ignore each release subfolder (`deployments/*/`) and re-include `deployments/_templates/`. Datasets ignore by kind (`input/`, `ground_truth/`, `predictions/`, `*.csv`, `*.xlsx`, `*.zip`) and then re-include `datasets/_templates/`.

Two details worth copying:

- The knowledge templates live in `docs/templates/knowledge/`, **outside** the knowledge folder, because the docs linter date-checks every file inside the knowledge folder.
- Confirm a rule with `git check-ignore -v <path>` and preview what would be added with `git add -n .`.

## Why runtime lives outside the repository

Runs, the experiment-tracking store, caches, reports and snapshots live under `~/ocr_runtime/<project_id>/`, and `OCR_EVAL_PROJECT_ID` selects the project. Three reasons, in order of how much the documentation supports them:

1. **Customer data and run outputs must not sit where git commands act.** The security notes say: runtime data lives outside the workspace.
2. **The workspace moved out of a cloud-synced folder** after the sync service wrote old file versions over newer ones (page 8). Runtime data, which holds customer inputs and databases, is not placed in any synced folder either.
3. **The experiment store is a database file.** The rule is never to open it directly but through the tracking client or the viewer; keeping it outside the repository removes the temptation to commit it (database files are also ignored by pattern).

Per-ticket scratch goes to `/tmp/<ticket>_scratch/` or to the runtime folder and is disposable once numbers are copied into the case evidence.

## What tracked files may contain

| Allowed in tracked files | Not allowed |
|---|---|
| Counts and percentages | Document values, patient or customer data |
| Hashes of documents and versions | Customer file names (one superseded manifest of customer file names is kept local for that reason) |
| Field names | Ticket labels and job ids in documentation (they belong in the local case handoff) |
| Run ids (also fine in local records) | Account ids, host names, page ids, tokens, keys |
| Folder and script names | Raw predictions, screenshots, images |

A dataset manifest lists hashes of documents, not the documents. A ground-truth correction is recorded in the ledger as an operation, a source description, a row count and a hash; the corrected values stay in the ignored `ground_truth/sources/` folder. That is how "we can prove what changed" and "nothing private is in git" hold together.

The documentation has an internal difference you should know about: the data map says run ids and job ids are "fine anywhere", while the shared rules say job ids do not belong in tracked documentation or agent files. Practical reading: **local records may hold them; tracked files should not.**

## The one approved place for values

There is a single approved place where customer values may appear: the **audit comment** drafted in the last phase of a release, and written to the ticketing system, never to git. Local, restricted-audience report packages can also include approved values; the report tool has an option to redact them for a wider audience. The rule for everything else is the same: counts, hashes, field names and IDs.

## Secrets and company identifiers

- Environment files hold secrets. `.env` and `.env.*` are ignored; `!.env.example` re-includes the template. Examples sit next to the real files (`ocr_eval_mlflow/.env.example` and another for the eKYC environment).
- Company identifiers sit in `bugfix_profile.json` and `ocr_eval_mlflow/config/env/endpoints.local.json`. Tracked copies (`bugfix_profile.example.json`, `endpoints.example.json`) hold `<placeholders>`. Tests use fake values from `conftest.py`.
- A template is copied, then the copy is filled in. The template itself stays placeholders only.

## Pre-publish scan

Before the first push of any repository, scan **all tracked files, not only new ones**, for:

- ticket labels and the names of tickets inside file names (the docs linter rejects ticket-like **file names** in `docs/`, but it does not scan file content);
- cloud account ids, internal host names, job UUIDs, ticketing and wiki page ids, personal e-mail addresses.

Then remember that history counts. If sensitive files were ever tracked, a clean first commit with the old history kept as a bundle **outside** the repository is safer than deleting files in a later commit. Removing a remote locally does not unpublish anything: set the hosted repository to private or delete it. The scan is a manual step today; there is no automated content scanner in the hook.

```mermaid
flowchart LR
  subgraph Local[Local only]
    IN[Inputs, ground truth, predictions]
    CASE[Cases, evidence, knowledge, releases]
    RT[Runtime folder: runs, tracking store]
    ENV[.env, real profile, endpoints file]
  end
  subgraph Tracked[Tracked in git]
    CODE[Code and tests]
    CFG[Config and mirror]
    TPL[Templates and examples]
    MAN[Manifests: hashes, counts, ledgers]
  end
  IN -->|hash and count| MAN
  CASE -->|template shapes| TPL
  ENV -->|placeholders| TPL
  RT -. never copied .-> Tracked
  MAN --> SCAN{Pre-publish scan}
  CODE --> SCAN
  CFG --> SCAN
  TPL --> SCAN
```

## Practical checklist

1. Is the new folder in the map, with a git value of tracked, ignored or mixed?
2. If it holds real data, does the ignore rule use `folder/*` plus re-includes for the guide and templates?
3. Does `git check-ignore -v <path>` confirm it, and does `git add -n .` show only what you expect?
4. Is there a tracked template or README that explains the folder?
5. Do manifests and ledgers hold hashes and counts only?
6. Is every secret and company identifier in an ignored file with a tracked example?
7. Does runtime output go outside the repository and outside any synced folder?
8. Did you copy only structured results (counts, field names, ids) into the case evidence?
9. Before a first push: did you scan all tracked files and the history?
10. Does the user know that ignored folders have no backup (page 8)?

## Key takeaways

1. Privacy is a property of the layout: ignored path means private path.
2. Ignore contents (`folder/*`), re-include the guide and templates, and verify with `git check-ignore -v`.
3. Tracked files hold counts, hashes, field names and IDs; values stay in ignored folders or in one approved place.
4. Runtime data and secrets live outside the repository, and the workspace lives outside a synced folder.
5. Scan tracked files and history before the first push; today that scan is manual.

---

Related: [[3. The Four Boxes]] | [[4. The Artifact Catalogue]] | [[8. Case Studies: Incidents That Shaped the Layout]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[6. Git Strategy for Two Kinds of Repositories]] | [[Home]] | Next: [[8. Case Studies: Incidents That Shaped the Layout]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Incidents That Shaped the Layout

# 8. Case Studies: Incidents That Shaped the Layout

Navigation: Previous: [[7. Privacy by Layout]] | [[Home]] | Next: [[9. Live Demo: The Artifact Map Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Every rule in this layout has a scar behind it. These are eight incidents, with what they cost and what we changed. None of them was a clever attack; all of them were ordinary working days. At the end I will also tell you what we still do not solve."

> Before presenting: no ticket labels, no job ids, no values. Incidents are told by what happened, not by who or which ticket.

Pick two incidents for the 30-minute path (suggested: 1 and 3). Use all eight for the extended path.

## Incident 1: the sync service that wrote the past over the present

**What happened.** The workspace lived in a cloud-synced folder. Tracked files began to show as modified although nobody had edited them. The diff reverted a refactor that was already committed and pointed at paths that did not exist any more.

**What it cost.** Confusion about what was really on disk, and the risk of committing stale files over newer ones. The documentation records no lost commit.

**What was really wrong.** The sync service wrote older versions of files back over newer ones, and the file times were later than the commit that introduced the newer layout, so they looked fresh.

**What we did.** Moved the workspace and the git directory outside the synced folder. Handling rule for a suspicious diff: do not commit it, save the diff as a patch, compare with the last commit, ask the owner, then restore. Commit your own work by explicit paths. Move checklist: copy (not move), compare with a checksum dry run, rebuild virtual environments, because paths are embedded in them.

**Lessons.**
- Git and a sync service are two writers on the same files. Keep git folders out of synced folders.
- "Modified but nobody edited it" is a symptom, not a mystery.
- A second checkout that shares the git directory shares its HEAD and index: commit from one place only.

## Incident 2: the commit message that arrived corrupted

**What happened.** Multi-line text sent through the terminal (a here-document, a multi-line `-c` argument, a commit message with line breaks) came out duplicated and interleaved. In one case the garbled text was written into the commit itself, not only into the screen echo.

**What it cost.** A polluted commit, and shells that hung waiting for input.

**What was really wrong.** The terminal path used by the assistant corrupted multi-line input. The damage was real because git stored what it received.

**What we did.** A shared rule: write multi-line content to a real file first, then run a one-line command (`git commit -F file`, or run the script). Check the new file with `wc -c`. A newly created script may print nothing on its first run: run it again.

**Lessons.**
- The tool you type through is part of the system. Test it before trusting it with history.
- Prefer rules that make the dangerous input impossible (use a file) over rules that ask for care.

## Incident 3: the key in the history

**What happened.** A real gateway key for a development environment was found in a test configuration file in a service repository's branch history.

**What it cost.** A rotation and notification checklist: revoke the key, update local environment files, tell the team, check build-pipeline secrets, flag the repository to secret scanners.

**What was really wrong.** A configuration file was tracked as a "quick reference" for all environments. The key was assumed to be low risk because it was for development only, and there was no hook to catch secrets.

**What we did.** Keys now come from environment variables; the tracked configuration holds nulls; a committed `.env.example` documents the variable names. A rule that reviewers flag any key, password or token in configuration. The key value is deliberately not written in any documentation.

**Lessons.**
- "Only a dev key" is not a reason to track it.
- Removing a secret from the latest commit does not remove it from history.
- Optional hardening (a secret-scanning hook) was written down but not made mandatory; see the gaps below.

## Incident 4: the stash that nearly took the private data with it

**What happened.** While switching branches in a service repository, private evaluation files (data, outputs, manifests) were swept into a stash. They sat in that stash until they were restored to the right branch and verified as ignored.

**What it cost.** A recovery, and a close call: ignored files have no history, so a stash that is dropped or lost has no second copy.

**What was really wrong.** The private files lived in the same folder as the tracked code, and `git stash -u` and `git clean -fdx` treat untracked files as disposable.

**What we did.** Never stash or clean where private ignored folders exist. Use a separate worktree for a branch switch; if checkout reports a path conflict, stop and preserve the files. Later this became the worktree-per-ticket design (page 6), and the agent hook asks before stash, clean and reset.

**Lessons.**
- "Untracked" and "unimportant" are different things.
- The safest branch switch is not to switch.

## Incident 5: the rebase that failed on a star

**What happened.** `git rebase` failed with "would be overwritten" on a file that was byte-identical in both places, and failed the same way on every retry.

**What it cost.** Several wasted attempts on work that had no real conflict.

**What was really wrong.** Some tracked files have a literal `*` in the path, a naming convention of the configuration store's sort keys. The rebase safety check appears to treat the `*` as a pattern and flags a false overwrite. (This is our reading of the behaviour; we have not traced it into git itself.)

**What we did.** If the file-level diffs between the branches do not overlap and the rebase keeps failing, use `git merge --no-edit`. Do not keep retrying the rebase.

**Lessons.**
- A deterministic failure with a clean working tree is a clue about the tool, not about your work.
- Record the workaround where the next person will search for it. The trade-off is a merge commit instead of a linear history.

## Incident 6: the same version number in many places

**What happened.** After a new frozen dataset version was released, several files still named the old one: the project's local profile, a README, a guide reference and constants in the analysis package. Runs and checks used the old set for weeks.

**What it cost.** Comparisons against a stale ground truth, found late.

**What was really wrong.** "The current version" was written by hand in many places, and people also guessed the newest version from folder names, sort order or file times.

**What we did.** The newest version is the last frozen descendant in the parent chain of the dataset ledger, never a name or a date. A tool lists and verifies the chain. After a new frozen version: update the one active-version field in the project profile, search for the old name, and run the case validator after pinning. A plan pins "dataset folder : version", and an older version needs a recorded decision.

**Lessons.**
- A fact that must be right in many places belongs in one place plus a checker.
- Ask the ledger, not the folder name.

## Incident 7: the test run that called the real cloud

**What happened.** A cloud profile was exported in a persistent terminal for a local smoke test. The full test suite was then run in the same shell, and 69 tests failed. The same tests passed after the variable was unset.

**What it cost.** Time spent investigating "failing tests". Also a risk: the test setup reached real configuration and secret services during collection.

**What was really wrong.** Nothing in the code. The exported profile made the application's start-up code use real credentials instead of the mocked path the tests assume. This is the mirror image of an older problem, where tests failed because no credentials were present.

**What we did.** Rule: `unset AWS_PROFILE` before running tests, or run them in a fresh terminal (the bug-fix agent runs the full suite with `env -u AWS_PROFILE`). A related habit: after a big refactor, read each "pre-existing" failure's assertion. Several turned out to be real leftovers (dead keys, renamed envelopes, a manual helper collected as a test).

**Lessons.**
- The environment is an input to your tests. Name the variables that change behaviour.
- "Pre-existing" is a claim to check, not a reason to skip.

## Incident 8: the log that grew into a leak

**What happened.** Before the first publication, a review of tracked files found that the state log in the main README had accumulated ticket notes and job ids over time.

**What it cost.** A clean-up before publishing, and a decision to restart history from a clean first commit with the old history kept as a bundle outside the repository.

**What was really wrong.** A living document was used as a diary. Nobody scanned old content because each edit looked small.

**What we did.** Ticket state moved to the local case handoff; the README keeps repository-level facts only. The docs linter now rejects ticket-like file names in `docs/`. The pre-publish scan (page 7) covers all tracked files and the history.

**Lessons.**
- Privacy failures are slow. Scan the whole file, not the diff.
- Give each kind of note one home (page 2) and the diary stops growing in the wrong place.

## Known gaps and trade-offs

We list these so you can decide what to copy. Each has a compensating control.

| Gap or trade-off | Why we live with it | Compensating control |
|---|---|---|
| No CI workflow in the workspace repository; copy drift is found by a command, not by a gate | The workspace is a small, single-maintainer repository without a build server | Pre-commit hook for docs, map and cases; health checks before the final commit; the mirror test in the experiment suite |
| The hook does not run tests, project-copy drift or dataset verification | Keeping the hook fast keeps people from bypassing it | The same checks are in the health-check list, and the session-end routine repeats them |
| The hook is copied per clone and is not versioned with the code | The git directory sits outside the working folder | An installer script; the maintenance guide says to run it once per clone |
| The project-copy checker covers one project | The copy pairs are defined for that project in code | Know the scope; check the other project's copies by hand |
| Worktree cleanup is manual | An abandoned session may still hold uncommitted work | `remove` refuses when the worktree is dirty; the agent hook asks before removal |
| Hooks only protect sessions that use the agents; they ask, they do not block | A plain terminal is outside their reach | The shared rules, the pre-commit hook and the habit of tagging |
| Local-only folders (cases, knowledge, releases, deployments) have no history and no backup | Privacy by layout means git cannot hold them | The rule to keep a separate copy of what must survive a disk loss |
| No retention rule for runtime data | Old runs hold evidence and may be needed for reproduction | The runtime folder is outside the repository; scratch is disposable after results are copied |
| No automatic scan of tracked content for ticket ids or secrets | A scanner needs tuning to avoid false alarms | The manual pre-publish scan; the optional secret-scanner hook is documented, not installed |
| Automated rollback of cloud configuration was planned, not built | Pushes are rare and run by a person | Save the current item before a push; rollback is "restore from git, then push again" |

## Key takeaways

1. Rules here come from incidents; each "never" in page 6 and each ignore rule in page 7 has one behind it.
2. Most incidents were environmental (sync, terminal, exported variables), so the fixes are layout and convention, not heroics.
3. When a fact exists in many places, give it one home and one checker.
4. State the weaknesses openly with the compensating control; a team that knows its gaps does not trust the wrong guard.
5. Write the workaround where the next person will search for it.

---

Related: [[1. Why a Multi-Component Repo Feels Overwhelming]] | [[6. Git Strategy for Two Kinds of Repositories]] | [[7. Privacy by Layout]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Privacy by Layout]] | [[Home]] | Next: [[9. Live Demo: The Artifact Map Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Artifact Map Demo Repo

# 9. Live Demo: The Artifact Map Demo Repo

Navigation: Previous: [[8. Case Studies: Incidents That Shaped the Layout]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (4 minutes for the core path, see "The 4-minute version").
**Say this:** "Everything we talked about is one folder of Python scripts and a fake workspace. I will break the workspace on purpose, one thing at a time, and you will see which check notices, what it says, and how we repair it. Nothing here is real data."

> Before presenting: everything in the demo repo is synthetic. All values in the demo output are SIMULATION: synthetic and invented. Folder names, vendors, ids and hashes are invented, and the plants happen in a copy under `/tmp`, so the demo workspace stays clean. Details of the repo, and how it maps to the production tools, are in [[Appendix H: Demo Repo Location and Mapping to Production]]. Every command and every line of output on this page was run for this page, with `--today 2026-11-26`.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages) that makes the idea of [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] runnable. It has five checks, one runner, and a tool that breaks things on purpose:

| Tool | Job | Section in this series |
|---|---|---|
| `tools/check_mirror.py` | Service originals against their mirror, byte for byte (SHA-256) | [[5. One Source of Truth and Drift Checks]] |
| `tools/check_project_copies.py` | Project config copies against their owner files and the registry hashes | [[5. One Source of Truth and Drift Checks]] |
| `tools/check_workspace_map.py` | The workspace map against the real folder tree | [[3. The Four Boxes]] |
| `tools/check_privacy.py` | Tracked files only: ids, keys, tickets, document values; never prints the value | [[7. Privacy by Layout]] |
| `tools/check_docs.py` | Page freshness and dead path references | [[5. One Source of Truth and Drift Checks]] |
| `tools/run_health_checks.py` | Runs the five, prints one table; `--pre-commit` runs the cheap three | [[5. One Source of Truth and Drift Checks]] |
| `tools/plant.py` | Copies the workspace and injects one named fault into the copy | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]].

## The synthetic workspace

`demo_workspace/` is a miniature of the real layout: four boxes, a docs folder, and a map. It has 37 files. By the rules in `.demo_gitignore`, 31 are tracked and 6 are local only.

```
demo_workspace/
  .workspace-map.json                  the map: owner, status, git flag, last_verified
  .demo_gitignore                      decides what counts as "tracked"
  .local/document_values.txt           ignored: synthetic "document values" for the privacy check
  service_layer/                       BOX 1: originals (owner: service team)
    profiles/                            invoice_profile.json, receipt_profile.json
    feature_configs/                     features.json, limits.json
  experiment_layer/                    BOX 2: experiments (owner: evaluation team)
    config/
      profiles/                          MIRROR of service_layer/profiles (derived)
      feature_configs/                   MIRROR of service_layer/feature_configs (derived)
      forms/invoice_form.json            editable owner
      policies/                          promotion_policy.json, retry_policy.json (editable owners)
    datasets/invoice_set/
      manifest.json                      tracked
      ground_truth.csv, inputs/          ignored (contents stay local)
    tests/README.md
  project_layer/                       BOX 3: projects and cases (owner: project leads)
    projects/invoice_project/
      registry.json                      which copy came from which owner, with hashes
      bugfix_profile.example.json        tracked template (the real profile is ignored)
      config/                            COPIES of a form and a policy (derived)
      cases/_templates/case.template.json   tracked
      cases/CASE-001/case.json           ignored (a case folder is local only)
      knowledge/README.md                tracked
      knowledge/notes.md                 ignored
  analysis_layer/                      BOX 4: reports (owner: analysis team)
    reports/README.md                    tracked
    reports/summary_2026-11.md           ignored
  docs/                                guide pages with last_reviewed front matter
    README.md, troubleshooting.md
    guide/where_things_live.md, change_a_profile.md, session_end_checklist.md
```

Read it with the audience as a chain of copies: `service_layer/profiles` is the original, `experiment_layer/config/profiles` is its mirror, and `invoice_project/config` holds copies of the forms and policies that live under `experiment_layer/config`. Every derived copy has a checker. The six ignored files are exactly the kind of thing that must never reach git.

```mermaid
flowchart LR
  P[plant.py: copy the workspace, inject one fault] --> R[run_health_checks.py on the copy]
  R --> Q{Which row fails?}
  Q --> F[Read file, rule and Fix hint]
  F --> X[Repair: edit the owner, or run the check with --write]
  X --> R2[Run again: OVERALL PASS]
```

## Setup (30 seconds)

From the `artifact_map_demo/` folder, remove leftovers of an earlier run (`plant.py` refuses a folder that is not empty) and look at the list of faults:

```
rm -rf /tmp/ws_drift /tmp/ws_leak /tmp/ws_stale /tmp/ws_orphan /tmp/ws_blind
python3 tools/plant.py --list
```

Expected: ten lines, one per fault, each with the check that should catch it, for example `drift   edit a mirror file by hand  [check_mirror.py]`.

## Moment 1: the clean pass (1 minute)

```
$ python3 tools/run_health_checks.py --today 2026-11-26
Health checks (full) workspace=demo_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

OVERALL: PASS
```

Exit code 0. Always pass `--today 2026-11-26`: two checks compare dates with today, and the demo pages were last reviewed on 2026-11-20. Without it, the clean workspace itself starts failing the freshness rule after 2026-12-20.

**Say:** "Five checks, five rows, all green. This is the baseline. From here I only change one thing at a time."

**What it teaches.** A health check is one command and one table. The five rows are the five kinds of mistakes from [[1. Why a Multi-Component Repo Feels Overwhelming]]: duplicated config, copies, an unowned folder, leaked data, a stale page.

## Moment 2: drift in the mirror (2.5 minutes)

Plant the fault in a copy. Somebody edited the mirror file by hand instead of the original.

```
$ python3 tools/plant.py drift --out /tmp/ws_drift
Planted 'drift' in a copy: /private/tmp/ws_drift
Expected to be caught by: check_mirror.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
```

On macOS `/tmp` is a link to `/private/tmp`, which is why the first line shows `/private/tmp`. Now run the health check on the copy:

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
Health checks (full) workspace=ws_drift today=2026-11-26
check           result    problems
mirror          BLOCKED   1
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

--- mirror ---
[CHANGED] experiment_layer/config/profiles/invoice_profile.json: rule=mirror-equals-original: sha256 9c37a88d9890 (mirror) != a3e2f95d3709 (original). Fix: never edit the mirror; change the original in service_layer/profiles, then run `python3 tools/check_mirror.py --write` after the original is correct.

OVERALL: FAIL
```

Exit code 1. Only one row fails. The line names the file, the rule, both hashes (the first 12 characters of SHA-256 of the file) and the fix. Now repair it. The mirror is derived, so refresh it from the original:

```
$ python3 tools/check_mirror.py --workspace /tmp/ws_drift --write
[WRITE] experiment_layer/config/profiles/invoice_profile.json
PASS
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
Health checks (full) workspace=ws_drift today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

OVERALL: PASS
```

**Say:** "The tool did not guess which side was right. It said: the original wins, the mirror is derived. If the hand edit was actually the correct change, the fix is to make it in the original and then refresh. `--write` only ever overwrites the mirror."

**What it teaches.** Drift is loud, and the message carries the rule. The repair direction is built into the layout: owner to copy, never the other way. This is the mirror chain of page 5 in 30 seconds. In production the same pair is `sync_ocr_aws_config_mirror.py` (see [[Appendix C: Command Reference]]).

## Moment 3: the leak that is never printed (2 minutes)

Plant a debug note in a tracked doc: a UUID and a ticket-like id on one line.

```
$ python3 tools/plant.py leak --out /tmp/ws_leak
Planted 'leak' in a copy: /private/tmp/ws_leak
Expected to be caught by: check_privacy.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_leak --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_leak --today 2026-11-26
Health checks (full) workspace=ws_leak today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         FAIL      2
docs            PASS      0

--- privacy ---
[PRIVACY] docs/troubleshooting.md:15: rule=uuid: value=[masked, 36 chars]. Fix: remove the id; ids belong in local case files, tracked files keep only counts or hashes.
[PRIVACY] docs/troubleshooting.md:15: rule=ticket-id: value=[masked, 8 chars]. Fix: remove the ticket id; tracked docs describe the lesson, the ticket stays in the local case.

OVERALL: FAIL
```

Exit code 1. Point at three things: two rules fired on one line; the report gives file, line, rule and length; the value itself appears nowhere. Ask the audience: "What would have happened if this report printed the value?" (The log, the chat or the CI output would become a second leak.)

**Say:** "The check scans only tracked files. The case folders, the dataset contents and the local list of document values are ignored on purpose; they may hold such things locally. The privacy rule is not 'be careful', it is 'tracked files hold counts, hashes and ids that are not secret'."

**What it teaches.** [[7. Privacy by Layout]] in action: the layout decides what is scanned, and the scanner is built so that it cannot repeat what it finds. The demo has no counterpart for this scanner in the production workspace (see [[Appendix H: Demo Repo Location and Mapping to Production]]).

## Moment 4: the stale page (1 minute)

```
$ python3 tools/plant.py stale-doc --out /tmp/ws_stale
Planted 'stale-doc' in a copy: /private/tmp/ws_stale
Expected to be caught by: check_docs.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_stale --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_stale --today 2026-11-26
Health checks (full) workspace=ws_stale today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            FAIL      1

--- docs ---
[DOCS] docs/guide/where_things_live.md: rule=freshness: last_reviewed 2026-08-01 is 117 days old (limit 30). Fix: re-read the page, correct it, then set last_reviewed to today.

OVERALL: FAIL
```

**Say:** "A page that nobody re-read for a month is treated as unverified. The fix is to read it against the repository, not to change the date or the limit."

**What it teaches.** Freshness is a rule, not a hope. The check also finds dead references: a backticked path in a page that does not exist is reported with its line number (fault `dead-ref`, used in [[Appendix F: Demo Repo Exercise]]).

## Moment 5: the folder nobody owns (1 minute)

```
$ python3 tools/plant.py unregistered-folder --out /tmp/ws_orphan
Planted 'unregistered-folder' in a copy: /private/tmp/ws_orphan
Expected to be caught by: check_workspace_map.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_orphan --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_orphan --today 2026-11-26
Health checks (full) workspace=ws_orphan today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   FAIL      1
privacy         PASS      0
docs            PASS      0

--- workspace-map ---
[MAP] scratch_experiments: rule=no-unregistered-folder: top-level folder has no map entry (no owner). Fix: register it in .workspace-map.json, or move or delete it.

OVERALL: FAIL
```

**Say:** "A quick experiment left a folder at the top. Nothing is wrong with the files, but nobody owns the folder. The map is the single place that says what every folder is for. If it is not in the map, it is not in the workspace."

**What it teaches.** "One owner" is checkable. The same check fails when an entry has an empty owner, when a registered folder is gone, and when a folder flagged `ignored` would actually be tracked.

## Moment 6: what the pre-commit hook cannot see (2 minutes)

This is the most important moment. First, the cheap subset on the leak from moment 3:

```
$ python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ws_leak --today 2026-11-26
Health checks (pre-commit subset) workspace=ws_leak today=2026-11-26
check           result    problems
workspace-map   PASS      0
privacy         FAIL      2
docs            PASS      0

--- privacy ---
[PRIVACY] docs/troubleshooting.md:15: rule=uuid: value=[masked, 36 chars]. Fix: remove the id; ids belong in local case files, tracked files keep only counts or hashes.
[PRIVACY] docs/troubleshooting.md:15: rule=ticket-id: value=[masked, 8 chars]. Fix: remove the ticket id; tracked docs describe the lesson, the ticket stays in the local case.

Not run by --pre-commit: mirror, project-copies. They compare whole trees; run the full check (without --pre-commit) before you push. The production hook also leaves out the test suites and the config sync check.

OVERALL: FAIL
```

Exit code 1: the commit would be blocked. Now plant a fresh drift (do not reuse `/tmp/ws_drift`, you repaired it in moment 2) and run the same subset:

```
$ python3 tools/plant.py drift --out /tmp/ws_blind
Planted 'drift' in a copy: /private/tmp/ws_blind
Expected to be caught by: check_mirror.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_blind --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ws_blind --today 2026-11-26
Health checks (pre-commit subset) workspace=ws_blind today=2026-11-26
check           result    problems
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

Not run by --pre-commit: mirror, project-copies. They compare whole trees; run the full check (without --pre-commit) before you push. The production hook also leaves out the test suites and the config sync check.

OVERALL: PASS
```

Exit code 0. The same drift that the full check blocked in moment 2 passes here. The commit goes through.

**Say:** "The hook is the fast net. It runs on every commit, so it only runs the cheap checks. It catches the leak, and it misses the drift. That is not a bug in the demo; it is a trade-off. So we need a second gate: the full check before a push or a release. And we have to be honest that the production hook has the same blind spot: it runs the docs check, the map check and the case validation, and not the config sync check or the test suites."

**What it teaches.**

| Fault | Pre-commit subset | Full check |
|---|---|---|
| Leak (UUID, ticket id, value) | Blocks | Blocks |
| Stale page, dead reference | Blocks | Blocks |
| Unregistered folder, missing owner | Blocks | Blocks |
| Mirror drift | Passes | Blocks (`mirror`) |
| Project copy drift | Passes | Blocks (`project-copies`) |

A green commit is not a green release. Which check covers the blind spot, and where it should run, is Exercise 5 in [[Appendix F: Demo Repo Exercise]]. The trade-offs of the real hook are in [[5. One Source of Truth and Drift Checks]] and [[8. Case Studies: Incidents That Shaped the Layout]].

## How to run it live in 10 minutes

| Minute | Step | Command (from `artifact_map_demo/`) |
|---|---|---|
| 0:00 | Show the tree, run setup | `rm -rf /tmp/ws_drift ...`, `python3 tools/plant.py --list` |
| 0:30 | Moment 1: clean pass | `python3 tools/run_health_checks.py --today 2026-11-26` |
| 1:30 | Moment 2: drift, then repair | `plant.py drift`, health check, `check_mirror.py --write` |
| 4:00 | Moment 3: leak, masked | `plant.py leak`, health check |
| 6:00 | Moment 4 and 5: stale page, orphan folder | `plant.py stale-doc`, `plant.py unregistered-folder`, health check each |
| 8:00 | Moment 6: the blind spot | `--pre-commit` on the leak copy and on a fresh drift copy |
| 10:00 | Close | Ask: "which check would have caught your last surprise?" |

Rehearse once. Use a large terminal font. Type the commands, do not paste a script: the audience reads the table while you type. Keep `EXPECTED_OUTPUT.md` open on a second screen. It holds the output of every command, captured by `tools/capture_expected.py`, and a test fails if it is out of date.

### The 4-minute version

For the core path: Moment 2 (drift and repair), Moment 3 (the masked leak), and Moment 6 (the blind spot). Skip the clean pass, say "all green" and go straight to the drift. Plant both copies before you start so you only run the checks.

## If something goes wrong on stage

| What you see | Cause | What to do |
|---|---|---|
| `error: --out already exists and is not empty: /private/tmp/ws_drift` (exit 2) | A copy from an earlier run is still there | `rm -rf /tmp/ws_drift` and plant again, or use another folder name |
| `can't open file ... tools/run_health_checks.py` | You are not in `artifact_map_demo/` | `cd` into it. The tools also run from `tools/`, but the `tools/...` commands on this page assume the demo root |
| `error: workspace folder not found: ...` (exit 2) | The `--workspace` path is wrong, or the plant did not run | Run `plant.py` first, check the path |
| `argument --today: expected YYYY-MM-DD` (exit 2) | A date such as `26-11-2026` | Use `2026-11-26` |
| Unexpected `[DOCS]` freshness lines in the clean workspace | You left out `--today`, and the real date is past 2026-12-20 | Add `--today 2026-11-26`. This is the most likely failure after the date of this page |
| The first line shows `/private/tmp/...` instead of `/tmp/...` | macOS resolves the link | Say so; it is the same folder |
| Hashes differ from the page | You edited a file in `demo_workspace/` | Re-copy the demo folder. The plants never modify `demo_workspace/` themselves |
| The blind-spot moment is unconvincing: the subset passes, but so does the full check | You ran it on `/tmp/ws_drift`, which you already repaired in moment 2 | Plant a fresh `/tmp/ws_blind` with `drift` and run the subset on it, then the full check |
| Something else breaks | Unknown | `python3 -m unittest discover -s tests` (53 tests, about 15 seconds). If it passes, the demo is fine and the problem is the command. If you are out of time, show `EXPECTED_OUTPUT.md` and continue |

Never fix a demo failure by editing the check. The point of the demo is that the checks are right and the workspace is wrong.

## Lessons

- A health check is one command and one table; each row is one kind of mistake.
- The message carries the file, the rule, the fix and the direction of repair. A tool that says "mismatch" without the direction creates arguments.
- A privacy scanner must be unable to repeat what it finds.
- The fast hook and the full check are different gates. Say which one a green result belongs to.

## Takeaways

1. Break one thing at a time, in a copy, and watch which row of the table fails.
2. Mirror and copy drift are repaired from the owner with `--write`, never the other way around.
3. The report names file, line and rule, never the value.
4. A folder without a map entry has no owner, and the check says so.
5. The pre-commit subset passes a drift that the full check blocks. Run the full check before you push.

---

Related: [[5. One Source of Truth and Drift Checks]] | [[7. Privacy by Layout]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Incidents That Shaped the Layout]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our scripts to start. You need seven rules, one table and one hour. Add tooling only when a rule is broken twice."

## Seven rules that need no tooling

1. **Every artifact has one owner, one home and one checker.** If you cannot name the three for a file, that file is the first problem.
2. **A copy is allowed only with a command that overwrites it and a command that compares it.** Never edit a copy by hand; change the original and re-sync.
3. **Real data and secrets are ignored; templates and examples are tracked.** Ignore the contents of a folder (`folder/*`) and re-include its README and templates.
4. **Tracked files hold counts, hashes, field names and IDs, never values.** Values live in one approved place that is not git.
5. **One branch in your own repository, one worktree per task in someone else's.** Commit at milestones, tag before anything destructive, never rewrite history, never stash where private files exist.
6. **Ask before any step you cannot undo:** push, pull request, deploy, delete, a message to other people.
7. **Every session ends the same way:** update the handoff, update the map if a folder changed, run the checks, commit with a message that says what and why.

## One-hour setup for your own repository

| Minutes | Step | Result |
|---|---|---|
| 10 | **Owner table.** List your top-level folders: purpose, owner, tracked or local, what the folder never does. Keep it in one file (we use a JSON map) | You can answer "where does this live and who decides" |
| 10 | **Ignore pattern.** For each folder with real data or secrets, add `folder/*` and re-include `folder/README.md` and `folder/_templates/`. Test with `git check-ignore -v <path>` and `git add -n .` | Private by layout; structure stays visible |
| 15 | **Mirror and compare script.** Pick your most duplicated file set (configuration is usually it). Write two commands: one that copies original to copy, one that compares hashes and prints the differences. Exit code 1 on a difference | Drift is loud |
| 10 | **Map file and checker.** A small script that fails when a listed folder is missing, an unlisted folder exists, or the map's last-verified date is older than your limit (we use 30 days) | The map cannot rot silently |
| 10 | **Pre-commit hook.** Run the map checker, the docs freshness check and the case or record validator. Add an installer script that copies the hook into the git hooks folder; run it once per clone | Bad commits are blocked at the door |
| 5 | **Session-end checklist.** Write rule 7 as a short checklist file next to your docs and close every session with it | Handoffs and checks happen every time |

Use only the standard library and a shell.

## What to put in the first versions

| Piece | Smallest useful content |
|---|---|
| Map entry | `path`, `owner`, `status`, `git` (tracked, ignored or mixed), `last_verified` |
| Mirror compare | Walk both folders, hash every file, list missing, extra and changed |
| Docs freshness | Every page has a `last_reviewed` date; fail when older than your limit |
| Hook | Run the three checks; fail if any fails; print where to read more |
| Handoff note | What was done, what is open, what to check first |

Templates for all of these are in [[Appendix A: Templates]], and the demo repository in [[9. Live Demo: The Artifact Map Demo Repo]] shows working versions you can read in a few minutes.

## What NOT to copy yet

| Do not copy yet | Why |
|---|---|
| The full set of AI agents with hooks and model pinning | They solve our audited workflows. Start with the shared rules file and a read-only guide |
| Phase checklists with a machine-checked case file | Valuable only after you have repeated the same ticket workflow many times |
| Frozen dataset ledgers with parent chains | Needed when ground truth changes and runs must be reproducible; start with versioned folders and hashes |
| Per-project copy pairs and registries | Copy one pair first; extra scope means extra checkers to maintain |
| A worktree helper script | Do it by hand (`git worktree add`) for a month; script it when you repeat it |
| History rewriting or bundles | Only needed if sensitive data was ever tracked; prevention is cheaper |
| Long documentation sets | A short map and a short rules file beat a long guide nobody re-reads |

## A worked first day

| Moment | Action |
|---|---|
| Morning | Write the owner table for your top-level folders; mark which hold real data |
| Before lunch | Add the ignore patterns and a tracked README or template in each of those folders |
| Afternoon | Choose one duplicated configuration set; write the overwrite and compare commands; run the compare and read the first drift report |
| End of day | Install the hook, write the session-end checklist, make the first commit that says what and why, and tag it |

## What to expect

- The first week you will find files with no owner. That is the point.
- The first drift report will be longer than you like. Fix the originals, re-sync the copies, and keep the checker.
- Do not hide a failing check by editing the checker or bumping a date without reading the page.
- Ignored folders have no backup. Decide where a separate copy of your local-only records lives before you need it.

## What this approach is not

- It is not a security control. The hooks and checkers catch mistakes and drift; they do not stop a determined person. An agent hook is a guard rail inside a tool, not a firewall.
- It is partly enforced and partly habit. The map, docs and case checks run on every commit; the mirror test, the copy-drift check and the test suites run only when someone runs the health checks. Rules about not publishing values rely on people and on the pre-publish scan.
- It is not a backup. Ignored folders are outside git history. Plan their backup separately.
- It is not versioned in these slides. The Notion pages are a snapshot; the repository files win when they disagree.

## When this approach is overkill

| Situation | Do instead |
|---|---|
| One person, one repository, no customer data | The ignore pattern, a short README and a session-end habit are enough |
| Throw-away prototype | Skip the map and the hook; add them when a second person joins |
| No copied config anywhere | You do not need the mirror chain; keep the owner table |
| A team that already has CI with required checks | Run the same checks in CI instead of a local hook |

The adoption cost is real: the map and the docs freshness rule add a small recurring maintenance load. Pay it where a wrong or stale file has caused a real incident.

## Key takeaways

1. Seven rules cost nothing: one owner, copies with commands, ignore data and track templates, no values in git, careful git habits, ask before irreversible steps, end every session the same way.
2. One hour is enough for an owner table, an ignore pattern, a mirror compare, a map check, a hook and a session-end checklist.
3. Add tooling when a rule is broken twice, not before.
4. Do not copy the agents, the ledgers or the helper scripts on day one.
5. Name your local-only records and where their backup lives on day one.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a developer asks to register a folder, describe an artifact, write a handoff, set up an ignore rule, start a ticket case, install a hook or decide where a file belongs. Fill every field. Use placeholders and synthetic values only; never put document values, ticket labels, account ids, host names or keys into a template. Templates 1, 6, 7 and 8 are modelled on real files of this workspace; templates 2, 3 and 4 are working formats for your own repository and are not file formats that a checker in this workspace reads. Where a template differs from the production file, the text says so.

---

## 1. Workspace-map entry (JSON)

The map is one JSON file, `.github/workspace-map.json`, schema `ocr-workspace-map/v1`. It has a header (limits and lists) and one entry per folder. A checker (`check_workspace_map.py`) compares it with the real folder tree.

Header, with the keys the checker reads:

```json
{
  "schema": "ocr-workspace-map/v1",
  "last_verified": "<YYYY-MM-DD>",
  "max_age_days": 30,
  "status_values": ["active", "legacy", "runtime", "external", "archive"],
  "git_values": ["tracked", "ignored", "mixed"],
  "ignored_names": [".git", ".DS_Store", "__pycache__", ".pytest_cache", ".venv", ".env", ".gitignore", ".vscode"],
  "no_markdown_at_workspace_root": true,
  "forbidden_name_fragments": ["$", "(pwd)"],
  "registered_repo_roots": ["<top-level folder that is part of the repository>"],
  "extra_listed_roots": ["<folder whose children must also be registered>"],
  "entries": []
}
```

One entry:

```json
{
  "path": "<folder path from the workspace root>",
  "role": "<repo | config | data | code | tests | docs | service | archive | ...>",
  "status": "active",
  "scope": "<shared | jp | ph | none>",
  "data": "<code | config | restricted | none>",
  "git": "<tracked | ignored | mixed>",
  "purpose": "<one or two sentences: what it owns and what it never does>",
  "key_files": ["<path of a file that must exist>"],
  "validation": "<the command that proves this folder is healthy>"
}
```

| Field | Rule |
|---|---|
| `path` | Unique. The folder must exist, or the checker reports "registered but missing" |
| `role`, `status`, `scope`, `data`, `git`, `purpose` | Required. An empty value is reported as missing |
| `status` | One of the values listed in the header |
| `git` | `tracked` (all in the repository), `ignored` (checked with `git check-ignore`; a mismatch fails), `mixed` (some tracked, some ignored) |
| `data` | `restricted` plus `git: tracked` fails: restricted data must never be fully tracked |
| `key_files` | Optional. Each file must exist |
| `validation` | Optional text for humans; the checker does not run it |

Three notes:

- The production entry has **no `owner` field**. Ownership lives in the shared rules (the "Ownership" section of `.github/copilot-instructions.md`) and in `purpose`. The demo map in [[9. Live Demo: The Artifact Map Demo Repo]] adds an `owner` key and a per-entry `last_verified`, which is a simpler shape that is worth copying for your own repository.
- A folder that exists but is not listed fails the check, unless its name is in `ignored_names`. Do not add a name to `ignored_names` to silence a failure; register the folder.
- Update the header's `last_verified` in the same session in which you add, move or delete a folder or script. The checker refuses a date older than `max_age_days`, but a person sets the date.

## 2. Artifact record

Use this for any file or folder that matters and that does not yet have an owner, a home and a checker. It is the page-2 triple written down. Keep one record per artifact in a catalogue (a table or a folder of small files). This is a working format, not a checked file format.

```
Artifact:          <name in plain words>
Kind:              <code | config | dataset | run | case | knowledge | doc | agent | secret>
Home (original):   <one path pattern, placeholders in angle brackets>
Copies:            <each copy: path, how it is made (command), or "none">
Git:               <tracked | local (git-ignored) | external (another repository or outside the repository)>
Owner (approver):  <a role, not a person: the one whose approval a change needs>
Frozen or living:  <frozen (never edited, a successor is created) | living (edited and re-dated)>
Checker:           <the command that proves every copy equals the original, or "none: known gap">
Backup:            <where a separate copy lives if the artifact is local only, or "none: known gap">
Contains:          <what may appear inside: counts, hashes, field names, ids | values (restricted)>
Last reviewed:     <YYYY-MM-DD>
```

Worked example with the deployed profile of page 2:

```
Artifact:          Deployed pipeline profile (one per form)
Kind:              config
Home (original):   <service repo>/app/pipeline/resources/bundled_profiles/<profile>.json
Copies:            <experiment package>/config/bundled_profiles/<profile>.json, made by
                   sync_ocr_aws_config_mirror.py --write
Git:               external (service repository); the copy is tracked
Owner (approver):  Service owner, by pull request
Frozen or living:  Living
Checker:           sync_ocr_aws_config_mirror.py --check, and the mirror test in the experiment suite
Backup:            The service repository's own remote
Contains:          Field names and rules; no document values
Last reviewed:     <YYYY-MM-DD>
```

An artifact with "none" in Checker or Backup is not wrong. It is a known gap, and the record is where it is written down.

## 3. Ownership table

One row per top-level folder. This is the 10-minute step of the one-hour setup on page 10.

| Folder | Purpose in one line | Owner role | Git | Never does | Checker or validation |
|---|---|---|---|---|---|
| `<folder A>` | `<what it owns>` | `<role who approves a change>` | tracked, ignored or mixed | `<what must never happen here>` | `<command>` |
| `<folder B>` | | | | | |
| `<folder C>` | | | | | |

Filled with the shape of this workspace (roles generalized):

| Folder | Purpose in one line | Owner role | Git | Never does | Checker or validation |
|---|---|---|---|---|---|
| `OCR_AWS/` | Deployed service code and production config | Service owner | ignored by the workspace repository (own repositories) | Hold experiments; be edited from a workspace commit | The service's own tests and review |
| `ocr_eval_mlflow/` | Run experiments; own editable evaluation config and dataset versions | Experiment package owner | mixed | Edit the service originals; keep runtime data inside the repository | Package tests; mirror test |
| `ocr_eval_projects/` | Project registry, cases, knowledge, checkers | Workspace maintainer | mixed | Run experiments | Package tests; `sync_project_config.py`; `case.py validate` |
| `ocr_eval_workbench/` | Snapshots, comparisons, reports | Workspace maintainer | mixed | Keep a config copy of its own | Package tests |
| `docs/`, `.github/` | Rules, guides, map, agents | Workspace maintainer | tracked | Hold ticket progress or customer values | `check_docs.py`; `check_workspace_map.py` |

## 4. Session-end checklist

Close every session with this list. It is the shared rule "Finish every session" plus the health checks of `docs/maintenance.md`.

```
[ ] 1. State is written down where the next session will look.
       [ ] Case record updated (case.py step / update / decide) and cases/<TICKET>/handoff.md current
       [ ] Knowledge file updated (what was tried, what failed, what is now true)
       [ ] docs/README.md current-state block updated ONLY for a repository-level fact
[ ] 2. Structure is registered.
       [ ] A folder or script was added, moved or deleted: map entry updated, map last_verified set
       [ ] A script changed: docs/guide/scripts-catalog.md regenerated (build_scripts_catalog.py)
[ ] 3. Health checks pass (commands in docs/maintenance.md).
       [ ] The three test suites
       [ ] sync_project_config.py
       [ ] check_workspace_map.py
       [ ] check_docs.py
       [ ] case.py validate, for each project
       [ ] dataset_version.py verify --all, for each dataset that has a ledger
[ ] 4. Git is tidy.
       [ ] git status is understood (nothing of someone else's work was touched)
       [ ] Commit message says what and why (written to a file, used with git commit -F)
       [ ] Tag created before anything destructive
       [ ] Service repository checkout is back on develop; no push or pull request without approval
[ ] 5. Open items are listed, not assumed.
       [ ] Every pending approval (push, deploy, Jira or Confluence write, DynamoDB write, e-mail) is written as an open item
```

Rule of the maintenance guide: if a check fails, fix the page or the file, never the checker.

## 5. Handoff note

A handoff is the one file a cold-start session needs for one ticket. It lives next to the case record and is local only. Front matter is required: the docs linter fails a handoff without `last_reviewed` or with backticked paths that do not exist.

```markdown
---
last_reviewed: <YYYY-MM-DD>
owner: <role or name>
---
# <TICKET> handoff: <one-line title, no document values>

Scenario: <S01 to S25>. Track: <accuracy | contract | defect>. Environment: <dev | uat | prod>.

## 1. Outcome
One paragraph: what was wrong (field names, counts, hashes only), what was decided, and the end state.

## 2. Goal and decisions
- <key>: <question> -> <choice> (<user | default>, <date>)

## 3. Evidence (local, not approval)
- Job: <env> <job id>, trace file in evidence/
- Document: file name, size, SHA-256 (never the content)
- Runs: run ids and dataset version label (<dataset>:<version>), baseline and candidate
- Numbers: counts and rates for the target field, regressions named per document
- Config: backup files before and after

## 4. Git
- Worktree and branch: <service repo>/_worktrees/<ticket-lower>, fix/<ticket-lower>...
- Pull requests: state only (draft, open, merged, abandoned)
- Workspace commits: <TICKET>: <what and why>

## 5. State
Checklist state from case.py next <TICKET>; tracker status now; what is deployed where.

## 6. Open items (each needs an approval or an answer)
- [ ] <item, owner, what is needed>

Privacy: no customer or patient values, no tokens. Field names, counts, hashes, run ids and job ids are fine in this local file.
```

A minimal handoff for a repository without ticket tooling needs only three parts: what was done, what is open, what to check first (page 10).

## 6. Ignore pattern: keep the structure, hide the contents

The goal: the folder, its guide and its templates are tracked; everything a person puts into it stays local.

```text
# Local-only: real ticket folders. The guide and the templates stay tracked.
projects/*/cases/*
!projects/*/cases/README.md
!projects/*/cases/_templates/

# Local-only: one subfolder per release. Only the templates folder stays tracked.
projects/*/deployments/*/
!projects/*/deployments/_templates/

# Local-only: contents of a folder that has no guide of its own
projects/*/knowledge/*

# Real company identifiers (the sanitized *.example.json next to it is tracked)
projects/*/bugfix_profile.json

# Secrets: ignore every env file, keep the template
.env
.env.*
!.env.example

# Data by kind, anywhere under the datasets folder
datasets/**/input/
datasets/**/ground_truth/
datasets/**/*.csv
!datasets/_templates/
!datasets/_templates/**
```

What each line does:

| Line | Meaning | Why it is written this way |
|---|---|---|
| `projects/*/cases/*` | Ignore everything directly inside each `cases` folder | `cases/*` (the contents), not `cases/` (the folder). If git ignores a parent folder, it never looks inside, so a later `!` rule cannot bring a file back |
| `!projects/*/cases/README.md` | Track the guide | A leading `!` re-includes a path that an earlier line ignored. Order matters: the exception must come after the rule it overrides |
| `!projects/*/cases/_templates/` | Track the templates folder | The trailing `/` makes it match a folder; everything inside it is tracked |
| `projects/*/deployments/*/` | Ignore every release subfolder | The trailing `/` limits the rule to folders, so a loose file at the top of `deployments/` would still be tracked |
| `!projects/*/deployments/_templates/` | Track the release templates | Works because only the subfolders were ignored, not `deployments/` itself |
| `projects/*/knowledge/*` | Ignore all knowledge files | No re-include here: in this workspace the knowledge templates are kept outside, in `docs/templates/knowledge/` (see below) |
| `projects/*/bugfix_profile.json` | Ignore the real identifier file | A single file, so a plain path is enough. The tracked `bugfix_profile.example.json` has a different name and is not matched |
| `.env`, `.env.*`, `!.env.example` | Ignore every env file, then re-include the example | The `*` in `.env.*` would also match `.env.example`, so the re-include line must come after it |
| `datasets/**/input/` | Ignore any `input` folder at any depth | `**` means "any number of folders". Ignoring by kind keeps manifests, lineage files and READMEs next to the data tracked |
| `datasets/**/*.csv` | Ignore every CSV under datasets | Wide rules like this also hide your templates, so they are followed by an explicit re-include |
| `!datasets/_templates/` and `!datasets/_templates/**` | Track the template folder and everything in it | Two lines: one for the folder, one for its contents |

Lessons about the pattern:

- Put the knowledge templates **outside** the ignored folder. In this workspace the docs linter date-checks every file inside `knowledge/`, so tracked templates live in `docs/templates/knowledge/`.
- Verify every rule, never trust it: `git check-ignore -v <path>` prints the rule that matches (no output means "not ignored"), and `git add -n .` lists what would be added without adding it.
- A rule only hides files that are **not yet tracked**. A file that was committed once stays tracked after you add an ignore rule. Check `git ls-files <folder>` too.
- A pattern without a leading path (for example `archive/`) matches a folder with that name at any depth. In this workspace the plain rule `archive/` also matches `docs/archive/`; files there that were tracked before stay tracked, but a new file would be ignored (Appendix D, group 5).
- Put a tracked `README.md` or `_templates/` in every ignored folder, so a newcomer can see that the folder exists and what belongs in it.
- Register the folder in the map with `git: ignored` or `mixed`. The checker then proves the rule really ignores it.

## 7. Ticket-case folder skeleton

One folder per ticket, local only (the ignore pattern above keeps it out of git). A real folder is created by `case.py new`, not by copying files by hand.

```text
cases/<TICKET>/
  case.json        machine-readable state: status, root cause, track, decisions, plan, phase checklist, PRs, runs
  handoff.md       the human summary for the next session (template 5; front matter last_reviewed and owner)
  data/            the original document with its real extension, and ground_truth_partial.csv. NOTHING else
  evidence/        traces, config backups, PR and tracker drafts, message drafts, experiment summaries
```

Rules:

| Rule | Reason |
|---|---|
| `data/` holds only the original file and `ground_truth_partial.csv` | Notes with document values, scratch scripts, logs and JSON dumps do not belong in the case |
| Scratch goes to `/tmp/<ticket>_scratch/` | It is disposable; copy only structured results (counts, field names, ids) into `evidence/` |
| Copy only the evidence templates you need, from `cases/_templates/evidence/` | A template is copied, then the copy is filled in; the template stays placeholders only |
| Never copy the `_template_notes` key of the case template | It documents the allowed values and is not part of a real case |
| Start with `case.py next <TICKET>`; create with `case.py new <TICKET> --environment <env> --job-uuid <id> --form <form> --field <field>` | The command prints the next mandatory step; the checklist is the plan |
| Check sibling cases before inventing a new file or folder | A session once filled a case's `data/` folder with scratch files because it did not look at how sibling cases are laid out |

Shape of the start of `case.json` (excerpt of the template; the real template also lists every phase step as `{"status": "pending"}`):

```json
{
  "schema": "ocr-case/v1",
  "ticket": "<TICKET>",
  "project_id": "<project id>",
  "status": "intake",
  "environment": "<dev | uat | prod | unknown>",
  "root_cause": "unknown",
  "track": "accuracy",
  "artifacts": [],
  "decisions": [],
  "plan": {},
  "phases": {
    "p0_git": {"status": "pending"},
    "p1_decisions": {"status": "pending"},
    "p1_approval": {"status": "pending"}
  }
}
```

Allowed values: `status` is one of intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix. `track` is accuracy, contract or defect. A step status is pending, done, skipped or n_a.

## 8. Pre-commit hook skeleton

A hook that runs the cheap checks, plus an installer that copies it into place. The git directory may sit outside the working folder, and hooks are not versioned there, so the hook lives in the repository as a normal file and the installer copies it. This is the structure of the workspace's own hook with the project names replaced by placeholders.

`scripts/hooks/pre-commit`:

```bash
#!/usr/bin/env bash
# Blocks a commit when docs are stale, the map is out of date or a record breaks its rules.
# Bypass only with the owner's explicit approval.
set -u
set -o pipefail
root="$(git rev-parse --show-toplevel)"
py="$root/<path to the project python>"
cd "$root/<folder that holds the checkers>" || exit 1
status=0
"$py" scripts/check_docs.py | tail -20 || status=1
"$py" scripts/check_workspace_map.py | tail -5 || status=1
for project in <project one> <project two>; do
  "$py" scripts/<record tool> --project "$project" validate | tail -10 || status=1
done
if [ "$status" -ne 0 ]; then
  echo "pre-commit: FAILED. Fix the problems above (see docs/maintenance.md)." >&2
fi
exit $status
```

`scripts/install_git_hooks.sh`:

```bash
#!/usr/bin/env bash
# Usage, from the repository root: bash scripts/install_git_hooks.sh
set -eu
root="$(git rev-parse --show-toplevel)"
hooks="$(git rev-parse --git-path hooks)"
case "$hooks" in /*) ;; *) hooks="$root/$hooks" ;; esac
mkdir -p "$hooks"
cp "$root/scripts/hooks/pre-commit" "$hooks/pre-commit"
chmod +x "$hooks/pre-commit"
echo "installed $hooks/pre-commit"
```

| Line | Why it is there |
|---|---|
| `set -o pipefail` | Without it, `check | tail` returns the exit code of `tail`, and a failing check would not block the commit |
| `\| tail -N` | Keeps the output short; only the end of each report is shown |
| `\|\| status=1` | Run every check, remember a failure, report all of them at once |
| `git rev-parse --git-path hooks` | Asks git where the hook folder is, which works when the git directory is separate from the working folder |
| `chmod +x` | An unexecutable hook is silently ignored by git |

What this hook does not run: tests, copy-drift checks and dataset verification. They belong in the health checks (page 5). Install once per clone; install again after the hook file changes. Skipping it with `--no-verify` needs the owner's approval.

## 9. Where does X go? A decision tree

```mermaid
flowchart TD
  S["A new file or note"] --> Q1{"Real customer or patient values?"}
  Q1 -->|yes| A1["Ignored data folder or runtime folder. Track only a hash and a count"]
  Q1 -->|no| Q2{"A secret or a company identifier?"}
  Q2 -->|yes| A2["Real file ignored. Track a .example file with placeholders"]
  Q2 -->|no| Q3{"Output of a run: store, report, snapshot, cache?"}
  Q3 -->|yes| A3["Runtime folder outside the repository"]
  Q3 -->|no| Q4{"Disposable scratch: script, log, dump?"}
  Q4 -->|yes| A4["Scratch folder in tmp. Copy structured results to case evidence"]
  Q4 -->|no| Q5{"About one ticket?"}
  Q5 -->|yes| A5["cases/TICKET: case.json, handoff.md, data, evidence"]
  Q5 -->|no| Q6{"What we know about a project or form?"}
  Q6 -->|yes| A6["projects/PROJECT/knowledge"]
  Q6 -->|no| Q7{"Config or dataset?"}
  Q7 -->|yes| A7["Find its owner box (page 3). Change the original, then re-sync copies"]
  Q7 -->|no| A8["Code and tests in the package that owns the job; docs in docs"]
```

The same routing as a table. Every "Home" is a path pattern; "Git" says whether it reaches the repository.

| What you have | Home | Git | Then do |
|---|---|---|---|
| A prompt hint or a rule for a form's evaluation | `ocr_eval_mlflow/config/bundles/` (the editable owner) | tracked | `sync_project_config.py`, then `--write` if the copy drifted |
| A change to the deployed profile | A branch in the service repository | external | Pull request; after merge, re-sync the mirror with `sync_ocr_aws_config_mirror.py --write` |
| A hand edit to the byte mirror | Nowhere: do not edit it | tracked | Change the original instead |
| A correction to dataset ground truth | A new version made with `dataset_version.py` (new, add-change, apply, verify) | manifest and ledger tracked; values local | Ask first; never edit a frozen version |
| One document confirmed by the business unit | `bu_reported_cases` of the dataset, promoted with `case.py promote` | reference file tracked; inputs local | Check how many fields the scored run counts |
| Notes, trace, config backups, drafts for one ticket | `cases/<TICKET>/evidence/` and `handoff.md` | local | Never in `docs/` |
| The original document of a ticket | `cases/<TICKET>/data/` | local | With `ground_truth_partial.csv` only |
| Scratch scripts, logs, value dumps | `/tmp/<ticket>_scratch/` | external, disposable | Copy results into `evidence/` before it is cleaned |
| MLflow store, run outputs, reports, snapshots | `~/ocr_runtime/<project_id>/` | external | Set `OCR_EVAL_PROJECT_ID` before runs; never open the SQLite file directly |
| A bug, a failed attempt or a gotcha for one form | `projects/<project>/knowledge/forms/<form>.md` | local | Record failed attempts too |
| A tooling or infrastructure lesson | `docs/lessons.md` | tracked | Move a lesson there when it appears twice |
| Method or reference for a workflow | `docs/guide/` | tracked | Re-read and re-date within 30 days |
| A secret | `.env` (ignored) | local | Add the variable name to `.env.example` |
| A company identifier (account, host, page id) | `bugfix_profile.json` or `endpoints.local.json` | local | Fill the copy of the tracked `*.example.json` |
| Release evidence and tools | `projects/<project>/deployments/<release-id>/` | local | Templates are tracked |
| A new top-level folder | Where its box says | per its ignore rule | Register it in the map in the same session |
| A new or changed script | The `scripts/` folder of its package | tracked | Regenerate `docs/guide/scripts-catalog.md`; update the map date |
| A retired document | Delete the text | tracked | A git tag keeps the old version |
| A presentation or page builder | `notion/` | ignored (not part of the repository) | Keep it out of the workspace commits |

## Key points

1. Write the owner, the home and the checker for every artifact, and write "none" where one is missing.
2. A map entry has six required fields; the checker compares the map with the real folders and the git ignore state.
3. Ignore the contents of a folder (`folder/*`), re-include the guide and the templates, and test with `git check-ignore -v` and `git add -n .`.
4. A handoff, a session-end checklist and a hook are short files; their power comes from being used every time.
5. When unsure where a file goes, answer the questions of the decision tree in order: private, run output, scratch, ticket, knowledge, config or dataset.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[7. Privacy by Layout]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix D: Artifact Catalogue Table]]

Back to [[Home]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer common questions from newcomers, engineers and directors. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing" or "not verified", keep that wording: the answer depends on the state of the repository on 2026-11-26. For commands, use [[Appendix C: Command Reference]]; for the full list of artifacts, use [[Appendix D: Artifact Catalogue Table]]; for approval rules, use [[Appendix E: Change and Approval Rules]]. If a term here disagrees with `.github/workspace-map.json`, `.github/copilot-instructions.md`, `docs/local-data-map.md` or `docs/maintenance.md`, those files win and the disagreement is a documentation bug.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The model: owner, home, checker

| Term | Meaning |
|---|---|
| Artifact | Anything we produce or depend on: a profile, a dataset version, a case record, a document, a script, a rule |
| Artifact triple | The three facts every artifact needs: owner, home, checker (page 2). A missing part is a known gap, written down |
| Blast radius | How much a mistake in one place can damage. The four boxes exist to keep it small |
| Checker | The command or test that proves a copy equals its original, or that a record follows its rules. A checker has a scope: it speaks only about what it compares |
| Checked, not trusted | The rule for copies: a copy is allowed only if a script compares it with the original and fails loudly |
| Copy (derived copy) | A file made from an original for a reason (offline runs, reproducibility). Never edited by hand |
| Drift | A copy that has silently become different from its original. It is what happens by default when two files can differ |
| Home | The one place where the original of an artifact lives |
| Original | The file that decides what is true. Everything else is a copy of it |
| Owner | The role whose approval a change needs. Not the person who last touched the file |
| Single source of truth | The rule that every fact has one home; other places link to it or hold a checked copy |

### Boxes, folders and layers

| Term | Meaning |
|---|---|
| Analysis layer (box 4) | `ocr_eval_workbench`: selects runs, builds snapshots, compares, reports. Has no config of its own and never writes back |
| Archive | `archive/` and `archive_backup_OCR_eval/`: history only, never part of a workflow, git-ignored |
| Box | One of the four layers of page 3, each with one job and one owner |
| Experiment layer (box 2) | `ocr_eval_mlflow`: runs experiments, owns editable evaluation config, dataset versions and the mirror of service profiles |
| Project and case layer (box 3) | `ocr_eval_projects`: project registry, cases, knowledge, releases, checkers and bug-fix tooling |
| Runtime folder | `~/ocr_runtime/<project_id>/`, outside the repository and outside any synced folder. Holds the experiment-tracking store, run outputs, caches, reports and snapshots. The environment variable `OCR_EVAL_PROJECT_ID` selects the project |
| Service layer (box 1) | `OCR_AWS/`: two independent repositories with the deployed code and production configuration |
| Support folders | `docs/` and `.github/`: rules, guides, workspace map, custom agents |

### Config and copies

| Term | Meaning |
|---|---|
| Bundle (evaluation bundle) | An evaluation overlay kept in `ocr_eval_mlflow/config/bundles/`. Not the same as the mirror and not the same as a git bundle |
| Byte mirror | `ocr_eval_mlflow/config/{bundled_profiles,feature_configs}/`: files that must equal the service originals, byte for byte. Overwritten by a script, compared by a script and a test |
| Editable owner | The one place where evaluation config is edited: `ocr_eval_mlflow/config/{forms,policies,bundles}/` |
| Feature config | A per-form configuration item that the service reads at runtime, next to the bundled profile |
| Profile (bundled profile) | The pipeline configuration for one form, deployed with the service |
| Profile registry | `config/workbench/profile_registry.json` in a project: records which bundle a project uses and its hash |
| Project copy | A copy of the editable owner's files inside a project folder, kept for reproducibility and offline runs. Overwritten by `sync_project_config.py --write` |

### Git

| Term | Meaning |
|---|---|
| External | An artifact that is outside the workspace repository: another repository, or a folder outside the repository (such as the runtime folder) |
| Git bundle | A single file that holds a repository's history. Used to keep old history outside the repository after a clean restart. Not the same as an evaluation bundle |
| Git-ignored (ignored) | Matched by a `.gitignore` rule and not added to the repository. Has no history and no backup in git |
| Local-only | Exists on this machine and in no repository. In this series: git-ignored folders such as cases, knowledge, releases, deployments |
| Pointer file | A small `.git` file in the working folder that says where the real git directory is. The git directory lives outside the working folder |
| Service repository | An independent repository under `OCR_AWS/` with its own remote, branches (`develop`, `main`, `fix/`, `feat/`) and release process |
| Tag | A name for a commit. Tags are "frozen history": created before anything destructive and never edited |
| Tracked | Committed in the workspace repository |
| Workspace repository | The one repository that holds `ocr_eval_mlflow`, `ocr_eval_projects`, `ocr_eval_workbench`, `docs` and `.github`. One branch, `main` |
| Worktree | An extra working folder of a repository, with its own branch, sharing one git history. One per ticket in the service repository: `OCR_AWS/_worktrees/<ticket-lower>` |

### Data and records

| Term | Meaning |
|---|---|
| Case | The traceability record of one ticket: `case.json`, `handoff.md`, `data/`, `evidence/`. Local only |
| Cold start | A new person or a new AI session that begins with only the rules, the repository state and the handoff |
| Dataset version | A folder `versions/<version>/` of a dataset, with a manifest and a ledger. Frozen when its status says so |
| Frozen | Never edited once final. A change creates a successor (a new version, a new snapshot, a new tag) |
| Ground truth | The reference values a score is computed against. Values stay local; the ledger records hashes, counts and operations |
| Handoff | `cases/<TICKET>/handoff.md`: the human summary a cold start reads. Needs `last_reviewed` in its front matter |
| Knowledge file | `projects/<project>/knowledge/...`: what is known about a project or form, including failed attempts. Local only; reviewed within 90 days |
| Ledger (lineage ledger) | `lineage.json` of a dataset version: parent, status and the recorded changes. The newest version is the last frozen descendant in this chain, never a folder name |
| Living | Edited in place, re-dated and re-checked. Docs, the map, case records and knowledge are living |
| Manifest | A list of documents by hash and count, never the documents themselves |
| Release record | A local folder `deployments/<release-id>/` with the phases, reports and approval log of one release to production |
| Snapshot | A frozen manifest of selected BU cases or selected runs, verified by hashes |

### Checks and rules

| Term | Meaning |
|---|---|
| Agent hook | A script that a custom agent runs before a tool call. It asks the user before risky commands and denies a few. It only applies in sessions that use the agents |
| Ask-before list | The actions that need the user's confirmation: push, pull request create or abandon, cloud config write, deploy, delete, tracker comment or status change, e-mail, loading or unloading schedulers (Appendix E) |
| Docs linter | `check_docs.py`: front matter, freshness (30 days for docs, 90 days for knowledge), pinned agent model, live backticked paths |
| Health checks | The set of commands run at the start of a session and before the final commit: three test suites, copy-drift check, map check, docs check, case validation, dataset verification |
| Pre-commit hook | The one git hook of the workspace. Runs the docs linter, the map checker and the case validator. Does not run tests |
| Session-end routine | The four steps that close every session: write state down, register structure, run health checks, commit |
| Template file | A tracked file with `<placeholders>` that is copied, then the copy is filled. The template itself never holds real values |
| Example file | A tracked, sanitized twin of a local file (`*.example.json`, `.env.example`) that shows the shape of the real file |
| Workspace map | `.github/workspace-map.json`: the single source of truth for folders, status and git state. Checked against the real folders |

## FAQ

### For newcomers

**1. Why does this workspace have four boxes and two kinds of git repository?**
Each box has a different owner, approval path and blast radius. The service layer ships to production and has a team around it, so it keeps its own repositories. The other boxes share one workspace repository. Mixing the rules would let an experiment end up inside a production branch (page 3 and page 6).

**2. I want to change a profile. Which file do I edit?**
Never the mirror. If the change is a deployed behaviour, edit the original in the service repository on a `fix/` or `feat/` branch and open a pull request after approval. If it is an evaluation hint, edit the editable owner under `ocr_eval_mlflow/config/` and run the copy sync. The decision tree is in [[Appendix A: Templates]].

**3. Why is my case folder not in git? Where is it backed up?**
Case folders are git-ignored on purpose, because they can hold customer-shaped data. They are **not backed up** by git. `docs/local-data-map.md` says to keep a separate copy of `cases/`, `knowledge/`, `deployments/` and `migrations/` if they must survive a disk loss. No automatic backup is documented.

**4. Where do I put my notes about a ticket?**
In `cases/<TICKET>/handoff.md` and `case.json`, and the lessons in the knowledge file. Never in `docs/`, and never as ticket progress in `docs/README.md`.

**5. Can I run an experiment in `OCR_AWS/`?**
No. The service layer holds deployed code and production config only. Experiments run from `ocr_eval_mlflow`, and the runtime data goes to `~/ocr_runtime/<project_id>/`.

**6. What is a worktree and why do I need one?**
A second working folder with its own branch, sharing the repository history. One worktree per ticket means two sessions never switch each other's branch, and nobody needs `git stash`. `service_worktree.py add --ticket <TICKET>` creates it (page 6, Appendix C).

**7. How do I know which dataset version is the newest?**
Ask the ledger, not the folder. `dataset_version.py list --dataset-dir <dir>` shows the chain; the newest is the last frozen descendant. A plan pins `<dataset folder>:<version>`.

**8. A checker says my doc is stale and I only changed a comment. What do I do?**
Read the page against the code, fix what is wrong, then set `last_reviewed`. Do not bump the date without reading, and do not change the checker. The maintenance guide says: fix the page, never the checker.

**9. I added a folder. What else must I do?**
Register it in `.github/workspace-map.json` with role, status, scope, data, git and purpose, set the map's `last_verified`, and run `check_workspace_map.py` in the same session. If the folder holds real data, add an ignore rule that keeps a README or `_templates/` tracked.

### For engineers

**10. Does a PASS from a checker mean everything is in sync?**
No. A PASS speaks only about what that script compares. At the time of writing, the project-copy checker defines its copy pairs in code for one project, so a PASS says nothing about the other project. Know each checker's scope (page 5).

**11. What does the pre-commit hook actually stop?**
It runs the docs linter, the map checker and the case validator for both projects, and blocks the commit if one fails. It does not run the tests, the copy-drift check or the dataset verification. Those are in the health checks. The hook is installed per clone; if you forgot to install it, it does not run.

**12. Can the hook be bypassed?**
Yes. `git commit --no-verify` skips it, and a plain terminal is outside the agent hooks. Bypassing needs the user's approval by rule; the agent hook asks before such a command. It is a prompt, not a lock.

**13. Why must tests run without a cloud profile exported?**
With a profile exported in the shell, the full test suite once reached the real cloud and 69 tests failed. After unsetting it, none failed. Run tests in a fresh terminal or with the variable unset (page 8, Case study 7).

**14. Why does the terminal rule forbid multi-line strings?**
Multi-line text typed through the assistant's terminal came out duplicated and was once written into a commit. Write the text to a file, check it with `wc -c`, then use the file (`git commit -F <file>`). A newly created script may print nothing on its first run; run it again.

**15. How do I undo a configuration push?**
At the time of writing there is no automatic rollback. Before a push, save the current item; to roll back, restore the file from git and push again. A rollback feature was planned and not built. The production push and rollback scripts are run by the user in their own terminal, never by an agent.

**16. Can two people (or two AI sessions) work on one ticket?**
Not in the same worktree: the helper refuses to create a worktree folder that exists, and git refuses to check out one branch in two worktrees. Open items for the next session go into the handoff.

**17. Do the agents change things on their own?**
They follow the same rules as people. They ask before push, pull request, cloud writes, deploys, deletes, tracker writes and e-mail. A few commands are denied outright (writing dataset version files other than through the dataset tool, and running the production push scripts). Everything else is allowed. See Appendix E.

### For directors and auditors

**18. How do we know the layout is under control?**
Three things run: the pre-commit hook (docs, map, cases), the health checks (tests, copy drift, dataset verification) and the session-end routine. A stale document or an unregistered folder fails by design. Page 5 lists every checker with its scope.

**19. What stops customer data from reaching git?**
The layout: real data folders, case folders, knowledge and secrets are git-ignored, and tracked files hold only counts, hashes, field names and ids. There is **no automatic scan of tracked file content**. Before a first push, scanning all tracked files and the history is a manual step (page 7).

**20. What is the biggest remaining risk?**
The honest list is on page 8 under "Known gaps": no CI gate for copy drift, a hook that does not run tests, hooks that protect only sessions using the agents, local-only records with no backup and no retention rule for runtime data. The biggest single one is that local-only folders have no history.

**21. Is there continuous integration?**
Not for the workspace repository at the time of writing. Two package folders hold an old CI workflow from their standalone days; the map marks them as inactive legacy. Checks are run by command and by the hook.

**22. Does the workspace repository have a remote?**
By rule, none unless the user adds one, and pushing needs approval. At the time of writing, the local clone has a remote named `origin`; check `git remote -v` for the current state. This series does not record its address.

**23. How is a number or a decision made traceable?**
Through hashes, ids and records: dataset versions have a ledger, cases have a checklist and recorded decisions, releases have an approval log, and tags freeze states before destructive steps. Values themselves are not stored in tracked files.

**24. Is the demo repository the production code?**
No. It is a small synthetic workspace with stdlib-only tools that show the same ideas. See [[Appendix H: Demo Repo Location and Mapping to Production]].

**25. Can a small team without agents or ledgers use this?**
Yes. Page 10 lists seven rules that need no tooling and a one-hour setup. Add the agents, ledgers and helper scripts only when a rule has been broken twice.

**26. What does not transfer to another repository?**
The names, the two projects and the cloud-specific scripts. What transfers is the structure: owner, home and checker for every artifact; copies with an overwrite and a compare command; ignore the contents and track the templates; a map that is checked; a hook; a session-end routine. How well it works for a larger team is not verified here: this workspace has one maintainer role and a small number of parallel sessions.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[5. One Source of Truth and Drift Checks]] | [[8. Case Studies: Incidents That Shaped the Layout]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Artifact Catalogue Table]]

> AI reader note: this page lists the real production commands and the demo commands for this package. Use only the commands and options listed here. If a developer asks for an option that is not listed, say it is not documented here and point to the `--help` output or the source of the tool. Every production entry was checked against the script's `argparse` definition or source; most read-only commands were also run. Commands that change git or the environment (`install_git_hooks.sh`, `service_worktree.py add` and `remove`, the `--write` modes) were read, not executed. Never run a `--write` command against the real workspace to "see what happens": run the check first, read the list of drift, then write on purpose.

---

## Conventions

- All values in the demo output are SIMULATION: synthetic and invented. They are not repository values.

- Run from the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. The checkers locate the workspace from their own file path, so they give the same result from any folder. `docs/maintenance.md` runs them from `ocr_eval_projects/` with `../ocr_eval_mlflow/.venv/bin/python`; that works too.
- Exit codes: `0` success, `1` a rule failed, `2` bad usage. Where a tool differs, the entry says so.
- "Changes anything?" answers one question: does the command write a file, a git ref or a hook? "Read-only" means it only reads.
- Placeholders are in angle brackets: `<TICKET>`, `<dir>`. Replace them with your own values. This page contains no real ticket ids, job ids or document values, and examples must not either.

### Which command, when

| You want to know | Run | Changes anything? |
|---|---|---|
| Are the copies of project config equal to their owners? | `sync_project_config.py` | Read-only (default) |
| Is the byte mirror of the service config still equal to the service repo? | `sync_ocr_aws_config_mirror.py --check` | Read-only |
| Does the workspace map match the folders? | `check_workspace_map.py` | Read-only |
| Are the docs fresh and are their paths real? | `check_docs.py` | Read-only |
| Is every ticket case valid? | `case.py validate` | Read-only |
| What is the next mandatory step of a ticket? | `case.py next <TICKET>` | Read-only |
| Do the dataset versions still match their ledgers? | `dataset_version.py verify --all` | Read-only |
| Which worktrees does the service repo have? | `service_worktree.py show` | Read-only |
| Make the cheap checks run on every commit | `install_git_hooks.sh` | Writes the hook |
| Repair a drifted copy | `sync_project_config.py --write` or `sync_ocr_aws_config_mirror.py --write` | Writes |
| One worktree for one ticket | `service_worktree.py add` / `remove` | Writes git state |

## Production commands

### Health checks (the set from `docs/maintenance.md`)

The maintenance document lists the checks to run before you close a session. Together they are the "full" check of the production workspace. From the workspace root:

```
cd ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider tests
cd ../ocr_eval_workbench && .venv/bin/python -m pytest -q -p no:cacheprovider tests
cd ../ocr_eval_projects && PYTHONPATH=src:../ocr_eval_mlflow/src ../ocr_eval_mlflow/.venv/bin/python -m pytest -q -p no:cacheprovider tests
../ocr_eval_mlflow/.venv/bin/python scripts/sync_project_config.py
../ocr_eval_mlflow/.venv/bin/python scripts/check_workspace_map.py
../ocr_eval_mlflow/.venv/bin/python scripts/check_docs.py
../ocr_eval_mlflow/.venv/bin/python scripts/bugfix/case.py validate
../ocr_eval_mlflow/.venv/bin/python scripts/bugfix/case.py --project ekyc_id_card_ph validate
```

| Item | Detail |
|---|---|
| Purpose | Three test suites plus the four drift and rule checks described below |
| Exit codes | One per command; a session is clean when all are `0`. There is no single wrapper that runs them all and gives one exit code |
| Failure looks like | A failing test, or a `FAIL` line after problem lines from one of the checkers |
| Changes anything? | Read-only. The test suites were not run for this page; the five checker commands at the end were run and printed `PASS` |
| Related | The git hook runs only a subset (see `install_git_hooks.sh`) |

### `sync_project_config.py`

Script: `ocr_eval_projects/scripts/sync_project_config.py`.

| Item | Detail |
|---|---|
| Purpose | Check that the project config copies equal their editable owners in `ocr_eval_mlflow/config`, that the profile registry points at real bundles with the recorded hash, and that the release manifests agree |
| Command | `PY ocr_eval_projects/scripts/sync_project_config.py` |
| Options | `--write`: overwrite drifted copies from their owners. It never deletes a file. After writing it checks again |
| Output | One line per drift: `[DRIFT] <message>`; with `--write`, one `[WRITE] <path>` line per copy it wrote; the last line is `PASS` or `FAIL` |
| Exit codes | `0` PASS, `1` FAIL. Bad usage is `2` (argparse) |
| Failure looks like | `[DRIFT] ...` lines, then `FAIL` |
| Changes anything? | Default: read-only. `--write`: overwrites copy files in `ocr_eval_projects` |

Run the default first. Read the drift list. Use `--write` only when the owner is the correct side. This checker knows the copy pairs of one project; a `PASS` does not speak about other projects ([[5. One Source of Truth and Drift Checks]]).

### `sync_ocr_aws_config_mirror.py`

Script: `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py`.

| Item | Detail |
|---|---|
| Purpose | Compare the JSON resources of the service repository with the byte mirror in the experiment package, by SHA-256 (`--check`), or copy them over (`--write`) |
| Command | `PY ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --source-root <S> --mirror-root <M> --check` (or `--write`) |
| Options | `--source-root` (required): the service repository root, or its resources folder. The script looks for `app/pipeline/resources` first, then for the folder itself; either must contain `bundled_profiles` and `feature_configs`. `--mirror-root` (required): the mirror folder, which holds the same two subfolders. Exactly one of `--check` or `--write` (required). `--manifest <file>` (optional): also writes the full report, with an inventory of every file, as JSON |
| Output | One JSON line: `{"status": ..., "source_files": N, "mirror_files": N}`. With `--manifest` the file also lists `missing`, `extra` and `changed` files |
| Exit codes | `0` status `PASS`; `1` status `BLOCKED`; `2` argparse error (a required option is missing, or both modes were given) |
| Failure looks like | `"status": "BLOCKED"` and a non-zero exit. If the resource folders are not found, the script raises `ValueError` and Python exits with `1` and a traceback. If `--write` finishes but parity still fails (for example an extra file exists in the mirror), it raises `ValueError: mirror write completed but parity check failed` |
| Changes anything? | `--check`: read-only, except `--manifest`, which writes the report file. `--write`: copies every `*.json` from the source into the mirror; it never deletes extra mirror files |

Real run for this page, with the service repository checked out inside the workspace: source `OCR_AWS/vision-document-ocr-service/app/pipeline/resources`, mirror `ocr_eval_mlflow/config`, mode `--check`. Result: status `PASS`, 68 files on each side, exit `0`. The bug-fix agent runs `--write` only after a merge, from the `develop` branch of the service repository.

### `check_workspace_map.py`

Script: `ocr_eval_projects/scripts/check_workspace_map.py`.

| Item | Detail |
|---|---|
| Purpose | Compare `.github/workspace-map.json` with the real folder tree |
| Command | `PY ocr_eval_projects/scripts/check_workspace_map.py` |
| Options | None. There is no `--today` and no `--workspace` option |
| Fails when | The map's own `last_verified` is older than `max_age_days`; entries are duplicated, lack a field (`role`, `status`, `scope`, `data`, `git`, `purpose`) or have a bad status or git value; a registered folder or key file is missing; an entry flagged `ignored` is not ignored; restricted data is fully tracked; a folder name at the root is accidental; a Markdown file sits at the root; a folder exists that is not in the map |
| Output | `[MAP] <message>` per problem, then `PASS` or `FAIL` |
| Exit codes | `0` PASS, `1` FAIL |
| Failure looks like | `[MAP] <path>: folder exists but is not in the workspace map` |
| Changes anything? | Read-only. Whoever adds, moves or deletes a folder updates the map and the date in the same session |

### `check_docs.py`

Script: `ocr_eval_projects/scripts/check_docs.py`.

| Item | Detail |
|---|---|
| Purpose | Lint the skill, the agent files, `docs/`, the local knowledge files and the case handoffs |
| Command | `PY ocr_eval_projects/scripts/check_docs.py` |
| Options | None |
| Fails when | Skill, reference or agent files are too long or malformed; a page under `docs/` or `docs/guide/` has no `last_reviewed` or is older than 30 days; a local knowledge file has no `last_reviewed`, is older than 90 days, lacks the section `## 1. Facts and gotchas`, or names a path that does not exist; a handoff lacks `last_reviewed` or has dead paths |
| Output | `[DOCS] <message>` per problem, then `PASS` or `FAIL` |
| Exit codes | `0` PASS, `1` FAIL |
| Failure looks like | `[DOCS] <page>.md: last reviewed 41 days ago (max 30)` |
| Changes anything? | Read-only. The maintenance rule: fix the page, never the checker |

### `install_git_hooks.sh` and the pre-commit hook

Scripts: `ocr_eval_projects/scripts/install_git_hooks.sh` and `ocr_eval_projects/scripts/hooks/pre-commit`.

| Item | Detail |
|---|---|
| Purpose | Install the workspace pre-commit hook into the repository's hooks folder (the git directory may live outside the synced folder, so hooks are not versioned there) |
| Command | `bash ocr_eval_projects/scripts/install_git_hooks.sh`, from the workspace root, once per clone |
| Options | None |
| What it does | Resolves the hooks path with `git rev-parse --git-path hooks`, creates it, copies `hooks/pre-commit` into it, makes it executable, and prints `installed <path>/pre-commit` |
| Exit codes | `0` on success. The script uses `set -eu`, so it stops with a non-zero code on the first failing command, for example outside a git repository |
| Changes anything? | Yes. It writes the hook file, and overwrites an existing `pre-commit` hook of the same name |

What the installed hook runs on every commit, in order: `check_docs.py` (last 20 lines shown), `check_workspace_map.py` (last 5 lines), and `case.py validate` for each of the two projects (last 10 lines each). If any step fails, it prints `pre-commit: FAILED. Fix the problems above (see docs/maintenance.md).` to standard error and the commit is blocked (exit `1`). It does not run the test suites, `sync_project_config.py` or the mirror check. That is the blind spot shown in [[9. Live Demo: The Artifact Map Demo Repo]]. Bypassing the hook with `--no-verify` needs the user's approval.

### `service_worktree.py`

Script: `ocr_eval_projects/scripts/bugfix/service_worktree.py`. Creates or removes the per-ticket git worktree of the service repository, so that the main checkout stays on `develop` and parallel sessions never switch each other's branch.

| Item | Detail |
|---|---|
| Command | `PY ocr_eval_projects/scripts/bugfix/service_worktree.py <add\|remove\|show> --ticket <TICKET> [--project <id>] [--topic <word>] [--base <ref>]` |
| `--ticket` | Required for all three commands |
| `--project` | Default `vision_document_ocr`. The service repository path is read from the project's `bugfix_profile.json` |
| `--topic` | `add` only: becomes the branch suffix `fix/<ticket>-<topic>` (the ticket is lower-cased) |
| `--base` | `add` only: default `origin/develop`. The branch is cut from this ref after `git fetch origin --prune`, never from a local branch |
| Exit codes | `0` success. A failed git command, or a worktree folder that already exists, stops the script with a message and a non-zero exit. `2` for argparse errors |
| Failure looks like | `<path> already exists; reuse it (another session may own it) or ask before removing.` or `git <args> failed: <git message>` |

| Command | What it does | Changes anything? |
|---|---|---|
| `add` | Fetches `origin`. If a local branch `fix/<ticket>*` exists, it is reused; otherwise it creates `fix/<ticket>[-<topic>]` from `--base`. Creates the worktree at `<service repo parent>/_worktrees/<ticket>`, links the main checkout's `.venv` and `.env` into it, and prints JSON with `worktree`, `branch`, `base` and `base_sha` | Yes: a branch, a folder, two links |
| `remove` | Unlinks `.venv` and `.env`, then runs `git worktree remove` on the folder, without `--force`, so git refuses if the worktree has uncommitted changes. Prints `removed <path>` | Yes: removes the folder |
| `show` | Prints `git worktree list` for the service repository | Read-only. Run for this page; exit `0` |

A branch can be checked out in only one worktree, which also blocks two sessions on one ticket. The script never uses `--force`.

### `case.py`

Script: `ocr_eval_projects/scripts/bugfix/case.py [--project <id>] <command>`. The default project is `vision_document_ocr`; the hook also validates `ekyc_id_card_ph`.

| Command | Purpose | Output | Exit codes | Changes anything? |
|---|---|---|---|---|
| `list` | List all cases as a board: ticket, status, environment, root cause, form, field, number of PRs, regression pack flag | One line per case | `0` | Read-only |
| `validate` | Validate every case, and the links between cases and dataset changes | `[<TICKET>] <problem>` lines, then `PASS` or `FAIL` | `0` PASS, `1` FAIL | Read-only |
| `next <TICKET>` | Show the phase checklist, the recorded decisions, the Jira status gate, and the next mandatory step. It marks steps that need the user's approval with `STOP: ask the user for approval first` | A multi-line checklist | `0`; `2` when the case does not exist (the message names the command that creates it). For a legacy case without a checklist it prints a hint to run `checklist <TICKET> --init` and exits `0` | Read-only |

Failure of `validate` looks like `[<TICKET>] <problem>` followed by `FAIL`. Case folders are local only, so what `list` and `validate` show depends on the machine. Other `case.py` commands (`new`, `update`, `step`, `plan`, `decide`, `promote` and more) write case files; they are outside the scope of this page.

### `dataset_version.py`

Script: `ocr_eval_mlflow/scripts/datasets/dataset_version.py`. Only `list` and `verify` are covered here; the other commands change versions (`new`, `add-change`, `apply`, `freeze`) and need the user's approval.

| Item | `list` | `verify` |
|---|---|---|
| Command | `PY ocr_eval_mlflow/scripts/datasets/dataset_version.py list --dataset-dir <dir>` | `PY ... verify --dataset-dir <dir> (--version <v> \| --all)` |
| `--dataset-dir` | Required: `<datasets>/<family>/<country>/<dataset>` | Required |
| `--cases-root` | Optional, defaults to `ocr_eval_projects/projects` | Optional, same default |
| `--version` / `--all` | not used | One of the two is required |
| Output | One line per version: name, status, `parent=<v>` and `tickets=<ids>` | `[PASS] <dataset>/<version>` or `[FAIL] <dataset>/<version>` followed by indented `- <error>` lines |
| Exit codes | `0` | `0` all passed; `1` a version failed or a ledger error was raised (message on standard error); `2` with `[ERROR] verify needs --version or --all` when neither was given |
| Changes anything? | Read-only | Read-only (the verification code contains no file writes) |

Real run for this page on one dataset family: `list` printed one line per version and exited `0`; `verify --all` printed three `[PASS]` lines and exited `0`. Without `--version` or `--all`, the exit code was `2`.

## Demo commands

Run from the `artifact_map_demo/` folder, with `python3`. All tools read the workspace given by `--workspace` (default `demo_workspace` next to `tools/`). Use `--today 2026-11-26` where it is accepted so that the output matches [[9. Live Demo: The Artifact Map Demo Repo]]. All options below were verified with `--help` and by running them.

Output convention for every check: one line per problem, starting with a bracketed tag, then `rule=<name>` and a `Fix:` hint; the last line is the status word.

| Tool | Status word (exit 0 / exit 1) | Exit 2 |
|---|---|---|
| `check_mirror.py` | `PASS` / `BLOCKED` | bad usage |
| `check_project_copies.py`, `check_workspace_map.py`, `check_privacy.py`, `check_docs.py` | `PASS` / `FAIL` | bad usage |
| `run_health_checks.py` | all passed / a check failed | bad usage |
| `plant.py` | planted / not used | bad usage or unsafe `--out` |
| `capture_expected.py` | ok / out of date (`--check` only) | bad usage |

Exit 2 prints `error: <message>` to standard error, for example `error: workspace folder not found: <path>` or an argparse usage message.

### `tools/check_mirror.py`

| Item | Detail |
|---|---|
| Purpose | Compare each original JSON file in `service_layer/profiles` and `service_layer/feature_configs` with its mirror in `experiment_layer/config`, by SHA-256 |
| Options | `--workspace <dir>`; `--write` (overwrite the mirror from the originals; it also removes extra mirror files; it never edits an original) |
| Tags and rules | `[MISSING]` `mirror-complete`; `[EXTRA]` `mirror-no-extras`; `[CHANGED]` `mirror-equals-original` (both hashes shown, first 12 characters) |
| With `--write` | One `[WRITE] <file>` or `[REMOVE] <file>` line per change, then `PASS` |
| Changes anything? | Default: read-only. `--write`: changes the workspace you point it at. Never use `--write` on the shipped `demo_workspace`; use a planted copy |

### `tools/check_project_copies.py`

| Item | Detail |
|---|---|
| Purpose | Check each project copy against its owner file and the hash recorded in the project's `registry.json` |
| Options | `--workspace <dir>`; `--write` (refresh copies from their owners and update the registry hashes) |
| Tag and rules | `[DRIFT]` with `owner-exists`, `copy-exists`, `registry-current`, `copy-equals-owner`, `copy-registered` (an unregistered file in a project `config/` folder) |
| Messages | `copy-equals-owner` says whether the copy was edited by hand (registry hash equals the owner) or the owner moved on (the copy is stale) |
| With `--write` | `[WRITE] <copy>` and `[WRITE] <registry.json>: hash for <copy>` lines, then `PASS` |
| Changes anything? | Default: read-only. `--write`: writes copies and registries in the given workspace |

### `tools/check_workspace_map.py`

| Item | Detail |
|---|---|
| Purpose | Check the map `.workspace-map.json` against the folder tree and `.demo_gitignore` |
| Options | `--workspace <dir>`; `--today YYYY-MM-DD` |
| Tag and rules | `[MAP]` with `map-exists`, `schema`, `required-keys`, `unique-path`, `owner-set`, `status-valid`, `git-valid`, `path-exists`, `ignored-really-ignored`, `tracked-really-tracked`, `restricted-ignored`, `last-verified-valid`, `last-verified-not-future`, `last-verified-fresh`, `no-unregistered-folder`, `no-markdown-at-root` |
| Changes anything? | Read-only |

### `tools/check_privacy.py`

| Item | Detail |
|---|---|
| Purpose | Scan tracked files (by `.demo_gitignore`) for things that must never enter git |
| Options | `--workspace <dir>`; `--values-file <file>` (one local document value per line; default `<workspace>/.local/document_values.txt`) |
| Tag and rules | `[PRIVACY]` with `uuid`, `key-like`, `ticket-id`, `twelve-digit`, `document-value`. Standard names such as `SHA-256` and `UTF-8` are allowed. Output shows `value=[masked, N chars]`, never the match |
| Note line | `[NOTE] no local document values found; the document-value rule was skipped ...` when the values file is missing or empty. A note is not a failure |
| Changes anything? | Read-only. Binary files are skipped |

### `tools/check_docs.py`

| Item | Detail |
|---|---|
| Purpose | Check pages under `docs/`: front matter `last_reviewed`, freshness, and that every backticked path containing a `/` exists. Fenced code is ignored |
| Options | `--workspace <dir>`; `--today YYYY-MM-DD`; `--max-age-days N` (default 30) |
| Tag and rules | `[DOCS]` with `docs-exist`, `front-matter`, `freshness`, `path-exists` (with the line number) |
| Changes anything? | Read-only. Raising `--max-age-days` makes a stale page pass, which is the wrong fix; re-read the page instead |

### `tools/run_health_checks.py`

| Item | Detail |
|---|---|
| Purpose | Run the five checks as separate processes and print one summary table, then the detail of every failing check |
| Options | `--workspace <dir>`; `--today YYYY-MM-DD`; `--pre-commit` (run only `workspace-map`, `privacy`, `docs`, and print which checks were not run) |
| Order | `mirror`, `project-copies`, `workspace-map`, `privacy`, `docs` |
| Last line | `OVERALL: PASS` or `OVERALL: FAIL` |
| Changes anything? | Read-only |

### `tools/plant.py`

| Item | Detail |
|---|---|
| Purpose | Copy the workspace to `--out` and inject one named fault into the copy. `demo_workspace` is never modified |
| Usage | `plant.py <fault> --out <dir>`, or `plant.py --list` |
| Options | `--workspace <dir>` (the source to copy); `--out <dir>` (must not exist or be empty, and must lie outside the source); `--list` |
| Exit 2 | Unknown fault; `--out` not empty or inside the workspace; missing fault or `--out` (`fault and --out are required (or use --list)`) |
| Changes anything? | Writes only the `--out` copy |

| Fault | What it does | Caught by |
|---|---|---|
| `drift` | Edit a mirror file by hand | `check_mirror.py` |
| `copy-drift` | Edit a project config copy by hand | `check_project_copies.py` |
| `leak` | Put a UUID and a ticket-like id in a tracked doc | `check_privacy.py` |
| `leak-value` | Put a document value in a tracked doc | `check_privacy.py` |
| `stale-doc` | Set an old `last_reviewed` date | `check_docs.py` |
| `dead-ref` | Point a doc at a file that does not exist | `check_docs.py` |
| `unregistered-folder` | Add a top-level folder with no map entry | `check_workspace_map.py` |
| `missing-owner` | Blank the owner of a map entry | `check_workspace_map.py` |
| `stale-map-date` | Set an old `last_verified` date on a map entry | `check_workspace_map.py` |
| `ignored-but-tracked` | Stop ignoring the case folders | `check_workspace_map.py` and `check_privacy.py` |

### `tools/capture_expected.py`

| Item | Detail |
|---|---|
| Purpose | Regenerate `EXPECTED_OUTPUT.md` by running every demo command |
| Options | `--check`: do not write; exit `1` if `EXPECTED_OUTPUT.md` is out of date and print `PASS` when it is current |
| Changes anything? | Without `--check` it rewrites `EXPECTED_OUTPUT.md` inside the demo folder, the only tool that writes there. Run it only after you changed the behavior of a tool on purpose |

### The tests

```
python3 -m unittest discover -s tests -v
```

53 tests, about 15 seconds, exit `0` when all pass. Run on Python 3.12 and 3.14. One test fails when `EXPECTED_OUTPUT.md` is out of date.

---

Related: [[5. One Source of Truth and Drift Checks]] | [[9. Live Demo: The Artifact Map Demo Repo]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Artifact Catalogue Table

# Appendix D: Artifact Catalogue Table

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Change and Approval Rules]]

> AI reader note: this is the full reference table for "where does this artifact live, is it in git, who owns it and what checks it". Prefer it over memory when you answer a placement or ownership question. Path patterns use angle brackets for placeholders. The Git column says `tracked` (in the workspace repository), `local` (git-ignored, on this machine only), `external` (another repository, or outside the repository) or `mixed` (part tracked, part local). Where the tracked state could not be confirmed, the row says "Uncertain". The authority is the `.gitignore` files plus `docs/local-data-map.md`; if this table disagrees with them, they win and the table is out of date. The summary version with explanations is [[4. The Artifact Catalogue]].

---

## How this table was checked

On 2026-11-26 the rows were compared with the root `.gitignore` and the nested `.gitignore` files of the three packages, with `docs/local-data-map.md` and with `.github/workspace-map.json`. For representative paths, `git check-ignore -v <path>` and `git ls-files <folder>` were run. Not every path of every folder was tested, so a row is "verified" for the pattern, not for every file below it. Rows that depend on a rule that could not be confirmed carry the word "Uncertain".

Reading the columns:

| Column | Meaning |
|---|---|
| Artifact | What it is, in plain words |
| Home | The path pattern of the original |
| Git | tracked, local, external or mixed (see above) |
| Owner | The role whose approval a change needs |
| Versioning or freezing | How it changes over time: living (edited, re-dated), frozen (successor instead of edit), append-only, disposable |
| Checker | The command or test that detects a wrong, stale or leaked copy. "None" means a known gap |
| Notes | Gotchas, scope limits, uncertainty |

Owner roles used: Service owner (the team that owns a service repository), Experiment package owner (owner of `ocr_eval_mlflow`), Workspace maintainer (owner of docs, rules, map, checkers), Project (the project's engineers), Engineer on the ticket, Release owner, Each engineer.

## Group 1: Code and tests

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Service code and tests | `OCR_AWS/vision-document-ocr-service/`, `OCR_AWS/ekyc_id_card_ocr/` | external (own repositories) | Service owner | Living, by pull request from `fix/` or `feat/` branches | The service's own tests and review | The identity-card repository serves two markets and is never edited without its own owner. `OCR_AWS/` is git-ignored by the workspace repository |
| Ticket worktrees of the service repository | `OCR_AWS/_worktrees/<ticket-lower>/` | external | Engineer on the ticket | Disposable after the pull request is merged | `service_worktree.py show`; `remove` refuses a dirty worktree | Created with `service_worktree.py add`. Cleanup is manual |
| Experiment package code and tests | `ocr_eval_mlflow/{src,scripts,tests}/` | tracked | Experiment package owner | Living | Its test suite | Run tests with no cloud profile exported |
| Project package code and checkers | `ocr_eval_projects/{src,scripts,tests}/` | tracked | Workspace maintainer | Living | Its test suite | Holds `check_docs.py`, `check_workspace_map.py`, `sync_project_config.py`, `case.py` |
| Analysis package code and tests | `ocr_eval_workbench/{src,scripts,tests,dashboard}/` | tracked | Workspace maintainer | Living | Its test suite | No config of its own; generated output goes to the runtime folder |
| Script catalogue | `docs/guide/scripts-catalog.md` | tracked | Workspace maintainer | Regenerated | `build_scripts_catalog.py` regenerates it | Regenerate after a script is added, moved or removed |
| Git hook source | `ocr_eval_projects/scripts/hooks/pre-commit` | tracked | Workspace maintainer | Living | `install_git_hooks.sh` copies it | The installed copy sits in the git directory and is not versioned there |
| Agent hook script | `ocr_eval_projects/scripts/hooks/agent_hooks.py` | tracked | Workspace maintainer | Living | `check_agents` (inside `check_docs.py`) confirms that hook scripts named by agents exist | Edits to this folder ask for approval inside an agent session |
| Old standalone CI workflows | `ocr_eval_mlflow/.github/`, `ocr_eval_workbench/.github/` | tracked | Workspace maintainer | Legacy, inactive | None | The map marks them legacy. The workspace has no active CI gate |

## Group 2: Configuration

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Original profiles | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/bundled_profiles/` | external | Service owner | Living, by pull request | Service tests and review | The original. About two dozen files at the time of writing |
| Original feature configs | `.../app/pipeline/resources/feature_configs/` | external | Service owner | Living, by pull request | Service tests and review | File names contain `#` and `*` characters, which once broke a rebase |
| Byte mirror of the originals | `ocr_eval_mlflow/config/{bundled_profiles,feature_configs}/` | tracked | Copy of the service owner's files | Living (re-synced) | `sync_ocr_aws_config_mirror.py --check`; `tests/test_ocr_aws_config_mirror.py` | Never edited by hand. The test needs `OCR_AWS/` checked out inside the workspace |
| Editable evaluation config | `ocr_eval_mlflow/config/{forms,policies,bundles}/` | tracked | Experiment package owner | Living | The test suite; project copy check | The only editable owner of evaluation config |
| Handoff policy | `ocr_eval_mlflow/config/handoff/` | tracked | Experiment package owner | Living | The test suite | Not the same thing as a ticket handoff note |
| Project config copies | `ocr_eval_projects/projects/<project>/config/{forms,policies,bundles}/` | tracked | Copy of the experiment owner's files | Living (re-synced) | `sync_project_config.py` | Copy pairs are defined for one project in code. Uncertain: a PASS does not speak for the other project |
| Profile registry | `ocr_eval_projects/projects/<project>/config/workbench/profile_registry.json` | tracked | Project | Living | `registry_drift` inside `sync_project_config.py` | Records bundle path, hash, profile id and form name |
| Project definition | `ocr_eval_projects/projects/<project>/project.json` | tracked | Project | Living | The package tests | One folder per project |
| Runtime table (cloud copy of config) | The service's configuration tables in the cloud | external | Service owner | Updated by an approved push script | A read-back diff after the push | Pushes are run by the user, from a clean checkout after merge. The production push and rollback scripts are never run by an agent |

## Group 3: Datasets and ground truth

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Version ledger | `ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/lineage.json` | tracked | Experiment package owner | Frozen when its status is frozen | `dataset_version.py verify --all --dataset-dir <dir>` | Only new versions made with `dataset_version.py`. Older versions without a ledger are legacy and read-only |
| Version manifest | `.../versions/<version>/mlflow_dataset_manifest.json` (also `release_manifest.json` in the PH versions) | tracked | Experiment package owner | Frozen with the version | Hashes verified by the dataset tool | Uncertain: older versions use other manifest file names (for example `dataset_manifest.json`, `source_manifest.json`) |
| Inputs of a version | `.../versions/<version>/input/` | local | Experiment package owner | Frozen with the version | Hashes in the manifest | Ignored by the `input/` rule |
| Ground-truth values | `.../versions/<version>/ground_truth/` (sources in `ground_truth/sources/`) | local | Experiment package owner | Frozen with the version; changes only via recorded operations | The ledger holds operation, source description, row count and hash | Values never leave the ignored folder |
| Predictions, raw pages, selected inputs, archives | `.../predictions/`, `raw_pages/`, `selected_inputs/`, `archive/` | local | Experiment package owner | Disposable or frozen with its release | None | Ignored by name |
| Spreadsheets and CSV files under datasets | `ocr_eval_mlflow/datasets/**/*.csv`, `*.xlsx`, `*.zip` | local | Experiment package owner | Per file | None | Ignored by kind. Templates under `datasets/_templates/` are re-included |
| BU-reported cases (inputs, partial ground truth) | `.../<dataset>/bu_reported_cases/<case>/` | mixed: `case_ref.json` tracked, other files local | Experiment package owner | Frozen once promoted | Snapshot hashes when materialized | Uncertain: other file types in the folder are hidden only by kind rules (images, PDF, CSV) |
| BU case snapshots | `.../bu_reported_cases/snapshots/<date>.json` | tracked | Experiment package owner | Frozen | Hash verification when materialized | A changed expectation is a new snapshot |
| Synthetic test cases | `.../<dataset>/synthetic_cases/<name>/` | tracked | Experiment package owner | Living | None | A README and a manifest. Contains no customer data by design |
| Discovered cases | `ocr_eval_mlflow/datasets/**/discovered_cases/` | local | Experiment package owner | Disposable | None | Job ids of discovered cases |
| Superseded raw release manifest | `.../versions/full_raw_*/release_manifest.json` | local | Experiment package owner | History only | None | Lists customer file names with hashes, so it is ignored by an explicit rule |
| Official release manifests | `ocr_eval_mlflow/dataset_registry/<family>/<release>/` | tracked | Experiment package owner | Frozen | Content comparison in `sync_project_config.py` | Manifest, changelog and selection capacity files |
| Dataset templates and intake guide | `ocr_eval_mlflow/datasets/_templates/` | tracked | Experiment package owner | Living | None | Explains the ignored dataset folders |
| Field catalogue and review register | `ocr_eval_workbench/reviews/` | tracked | Workspace maintainer | Living | None | CSV files with no document values |

## Group 4: Runs, reports and evidence outside the repository

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Experiment-tracking store and artifacts | `~/ocr_runtime/<project_id>/mlflow/` | external | Whoever ran the experiment | Append-only records | The tracking client or viewer | Never open the SQLite file directly. Database files are also ignored by pattern |
| Run outputs, caches, catalogs, exports, reports, snapshots | `~/ocr_runtime/<project_id>/{runs,cache,catalog,exports,reports,snapshots}/` | external | Analysis layer | Snapshots frozen; the rest regenerated | Snapshot hashes | Set `OCR_EVAL_PROJECT_ID` before runs |
| Per-ticket run scratch and probe outputs | `~/ocr_runtime/<project_id>/<ticket-lower>*`, `~/ocr_runtime/diagnostic_probe/` | external | Engineer on the ticket | Disposable after the ticket is closed and numbers are in `evidence/` | None | May hold document values; never publish |
| Release raw results and backups | `~/ocr_runtime/<project_id>/deployments/<release-id>/` | external | Release owner | Kept until the release is closed | None | Holds raw run results |
| Audit-comment build scripts and outputs | `~/ocr_runtime/bu_audit/` | external | Release owner | Disposable | None | The one approved place where values may appear is the audit comment in the tracker, not git |
| Old runtime trees | `~/ocr_runtime/_legacy/` | external | Workspace maintainer | Read-only history | None | The map says to delete after the user confirms |
| Ticket scratch | `/tmp/<ticket>_scratch/` | external, disposable | Engineer on the ticket | Cleaned by the operating system | None | Copy results to `evidence/` first |
| Source documents for project releases | The approved secure mount named by `VISION_DATA_ROOT` | external | Project | Per release | Hashes in release manifests | Location named in `releases/_templates/README.md` |

## Group 5: Cases, knowledge, releases and project data

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Case record | `ocr_eval_projects/projects/<project>/cases/<TICKET>/case.json` | local | Engineer on the ticket | Living during the ticket | `case.py validate` | Contents ignored by `cases/*`. Created by `case.py new` |
| Case handoff | `.../cases/<TICKET>/handoff.md` | local | Engineer on the ticket | Living | `check_handoffs` in `check_docs.py` | Needs `last_reviewed` and live paths |
| Case original document and partial ground truth | `.../cases/<TICKET>/data/` | local | Engineer on the ticket | Frozen once confirmed | The document's name, size and hash are recorded in the case at step `p0_document`; `case.py validate` checks the checklist | Only the original file and `ground_truth_partial.csv` |
| Case evidence | `.../cases/<TICKET>/evidence/` | local | Engineer on the ticket | Living | `case.py validate` | Traces, config backups, drafts |
| Case guide and templates | `.../cases/README.md`, `.../cases/_templates/` | tracked | Workspace maintainer | Living | None | Case skeleton, handoff template, 25 scenario files, evidence templates |
| Knowledge per project and form | `.../knowledge/{project.md,forms/<form>.md}` | local | Project | Living; failed attempts kept | `check_knowledge` (reviewed within 90 days, section 1 present, live paths) | Contents ignored by `knowledge/*`; no README is tracked in this folder |
| Knowledge templates | `docs/templates/knowledge/` | tracked | Workspace maintainer | Living | None | Kept outside `knowledge/` so the knowledge linter does not date-check them |
| Dataset release records | `.../releases/<dataset>/<release>/` | local (templates tracked) | Project | Frozen once released | `sync_project_config.py` compares document ids and hashes with the experiment package's manifest | Ignored by `releases/*`; `releases/_templates/` tracked |
| Deployment (release to production) folders | `.../deployments/<release-id>/` | local (templates tracked) | Release owner | Living until closed | The release agent's hooks and phase checklist | Ignored by `deployments/*/`; `deployments/_templates/` tracked. Holds the pre-deployment report, decision log and approval log |
| Migrations | `ocr_eval_projects/projects/ekyc_id_card_ph/migrations/` | local (README and templates tracked) | Project | Living | Templates; manual | Layout and archive migrations |
| Prompt iteration journals | `.../ekyc_id_card_ph/prompt_iteration/` | local (templates tracked) | Project | Living | Templates; manual | The README is tracked inside `_templates/`, not in the folder itself |
| Project image data | `.../ekyc_id_card_ph/data/` | local (README tracked) | Project | Per category | None | Customer images. Ignored by `data/*`. Uncertain: a stale rule for an older folder name also exists in the package `.gitignore` |

## Group 6: Documentation, rules and agents

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Workspace map | `.github/workspace-map.json` | tracked | Workspace maintainer | Living | `check_workspace_map.py` | Refused when older than 30 days. A person sets the date |
| Shared rules | `.github/copilot-instructions.md` | tracked | Workspace maintainer | Living | Reviewed with the agents | Loaded in every chat. Verify it is not empty after copying (`wc -c`) |
| Custom agents | `.github/agents/*.agent.md` | tracked | Workspace maintainer | Living | `check_agents` (description, pinned model, 250-line cap, live hook scripts and paths) | Three agents at the time of writing. No prompt files and no skill |
| Docs and guides | `docs/*.md`, `docs/guide/*.md` | tracked | Workspace maintainer | Living | `check_docs`: `last_reviewed` within 30 days, live backticked paths | Fix the page, never the checker |
| Local-data map | `docs/local-data-map.md` | tracked | Workspace maintainer | Living | `check_docs` | The index of git-ignored folders |
| Tooling lessons | `docs/lessons.md` | tracked | Workspace maintainer | Living | `check_docs` | A lesson that appears twice moves here |
| Archived notes | `docs/archive/` | mixed. Uncertain | Workspace maintainer | Historical, not maintained | None | At the time of writing 15 files there are tracked, but the unanchored rule `archive/` ignores the folder, so a new file would be ignored. The map says tracked; the local-data map lists it as not part of the repository |
| Package READMEs and legacy docs | `*/README.md`, `ocr_eval_mlflow/docs/` | tracked | Package owner | Legacy docs are unverified | None | The map says to prefer the guide and the map over legacy docs |
| Presentation builders and page sets | `notion/` | local (ignored entirely) | Workspace maintainer | Per package | `build_prompt.py` inside a package | Not part of the workspace repository |

## Group 7: Git state

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| The workspace git directory | `~/git-dirs/ocr-workspace.git`, with a pointer file named `.git` in the workspace root | external | Workspace maintainer | History is never rewritten | `git status` clean at session start | Outside the working folder and outside any synced folder |
| Tags (frozen history) | in the workspace git directory | tracked (in history) | Workspace maintainer | Frozen: never edited | None | About twenty at the time of writing. Created before destructive steps |
| Old history bundles | next to the git directory | external | Workspace maintainer | Frozen | None | Four bundle files at the time of writing. Kept outside the repository after a clean restart of history |
| Installed pre-commit hook | the hooks folder reported by `git rev-parse --git-path hooks` | external | Workspace maintainer | Copied from the source file | `install_git_hooks.sh` | Not versioned there. Install once per clone |
| Remote of the workspace repository | `git remote -v` | external | Workspace maintainer | n/a | None | By rule none unless the user adds one. At the time of writing the local clone shows one named `origin`; pushing needs approval |

## Group 8: Secrets and company identifiers

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Environment files | `.env`, `**/.env`, `.env.*`, `env.dev` | local | Each engineer | Living | `.gitignore` rules | Real files only |
| Environment examples | `ocr_eval_mlflow/.env.example`, `ocr_eval_mlflow/config/env/*.env.example` | tracked | Experiment package owner | Living | None | Variable names and placeholders only |
| Project company identifiers | `ocr_eval_projects/projects/<project>/bugfix_profile.json` | local | Project | Living | Tools and tests read the real file | The tracked `bugfix_profile.example.json` holds `<placeholders>` |
| Internal endpoints | `ocr_eval_mlflow/config/env/endpoints.local.json` | local | Each engineer | Living | Tests use fake values from `tests/conftest.py` | The tracked `endpoints.example.json` shows the shape |
| Audit files with company identifiers | `ocr_eval_mlflow/migration/dev_uat_parity_audit_*.json` | local | Experiment package owner | Frozen evidence | None | Other files in the same folder (baseline and clean-checkout audits) are tracked |
| Editor settings | `.vscode/` | local | Each engineer | Living | None | Ignored by the root `.gitignore` |

## Group 9: Legacy, archive and other

| Artifact | Home | Git | Owner | Versioning or freezing | Checker | Notes |
|---|---|---|---|---|---|---|
| Frozen backup of the historical evaluation repository | `archive_backup_OCR_eval/` | local | Workspace maintainer | Frozen, read-only evidence | `check_workspace_map.py` (registered as archive, restricted data, ignored) | Never part of a workflow |
| Unrelated personal archive | `archive/` | local | Owner of the archive | n/a | `check_workspace_map.py` | Registered as archive in the map |
| Legacy rules for an older folder name | the `OCR_eval/` lines in the root `.gitignore` | tracked | Workspace maintainer | Legacy | None | Uncertain: the folder no longer exists; the lines are harmless |
| Tracker issues, wiki pages and pull requests | In the tracker, wiki and the service repository's remote | external | The team that owns the project or service | Per system | None | Written only after approval. Values appear only in the approved audit comment |
| Cloud-sync copy of the workspace | Not present: the workspace and its git directory sit outside the synced folder | external | n/a | n/a | n/a | Moved after a sync service wrote old versions over new ones (page 8, Case study 1) |

## Global ignore rules that surprise people

| Rule (root `.gitignore`) | Effect |
|---|---|
| `*.png`, `*.jpg`, `*.jpeg`, `*.pdf` | Any image or PDF anywhere is ignored. A file of this kind that must be tracked needs `git add -f` and an explicit decision |
| `**/exports/`, `**/outputs/`, `**/.runtime/`, `**/.snapshot/`, `*.db`, `*.log` | Generated output and databases are ignored wherever they appear |
| `archive/` (no leading path) | Matches a folder named `archive` at any depth, including `docs/archive/` and dataset `archive/` folders |
| `$PROJECT/`, `ocr_eval_mlflow/$(pwd)/` | Accidental folder names (an unexpanded shell variable and command). The map checker also fails on such names at the workspace root |
| Nested `.gitignore` of `ocr_eval_mlflow` | Repeats several root rules and adds some (for example `inputs/`, `ocr_outputs/`, `pipeline_results/`). The effective rule set is the union of all files |

## Findings that need a decision (not changed by this page)

1. **`docs/archive/`**: tracked and ignored at the same time (see Group 6). Decide whether to keep it tracked and add an exception, or to untrack it, and align the map and the local-data map.
2. **Dataset version file names**: the table above lists the names found in the repository (`lineage.json`, `mlflow_dataset_manifest.json`, `release_manifest.json`). The summary catalogue on page 4 names `manifest.json` for dataset versions; treat the repository as the authority.
3. **Copy checker scope**: the project-copy checker covers the copy pairs of one project; the second project's copies are not compared by it.
4. **No tracked guide in `knowledge/`**: the folder is ignored completely; its templates are in `docs/templates/knowledge/`.

## Key points

1. Look up the artifact by group, then read its Git, Owner and Checker columns before you edit or delete anything.
2. `external` and `local` both mean "not in the workspace repository", but only `external` rows usually have their own history or backup.
3. Frozen rows are never edited; they get successors.
4. A row with "None" in the Checker column is a known gap, not an oversight to fix by adding a script today.
5. When this table and the ignore files disagree, the ignore files win; fix the table and tell the maintainer.

---

Related: [[3. The Four Boxes]] | [[4. The Artifact Catalogue]] | [[7. Privacy by Layout]] | [[Appendix E: Change and Approval Rules]]

Back to [[Home]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Change and Approval Rules

# Appendix E: Change and Approval Rules

Navigation: Previous: [[Appendix D: Artifact Catalogue Table]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to decide whether you may do something alone, must ask the user first, or must not do it at all, and to explain who approves a change to which artifact. The ask-before list is taken word for word from the shared rules (`.github/copilot-instructions.md`); the agent hook list is read from `ocr_eval_projects/scripts/hooks/agent_hooks.py`. Do not change a rule, add an approval step or invent a threshold. If the user is unavailable, take the safer default, record it as a default and list it as an open item. If this page and the shared rules disagree, the shared rules win and the disagreement is a documentation bug.

---

## The four rules behind every row

1. **Decisions are the user's.** A choice that a consumer or the business unit will see (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) is asked with a question to the user and recorded.
2. **Ask before anything that cannot be undone or that others will see.** Draft first, act after confirmation.
3. **Originals are changed by their owner's process; copies are overwritten by a command.** Nobody edits a copy to make a check pass.
4. **No approval claims.** A smoke test, one document or a local run is not DEV, UAT or production approval. Say what was verified and where.

## Who may change what

"Approver" is the role whose approval a change needs (page 2). "Who edits" is who makes the change after approval.

| Artifact | Approver | Who edits | How |
|---|---|---|---|
| Service code, original profiles and feature configs | Service owner | Engineer or agent, on a branch | A `fix/` or `feat/` branch in a ticket worktree, cut from a freshly fetched `develop`; pull request after approval |
| Identity-card service repository | Its own owner, before the branch is created | Engineer | Same as above. The repository serves two markets, so a change reaches both |
| Byte mirror of the originals | Nobody: it is not edited | The sync script | `sync_ocr_aws_config_mirror.py --write`, after the pull request is merged, from `develop` |
| Editable evaluation config (`forms`, `policies`, `bundles`) | Experiment package owner | Engineer or agent | Commit to the workspace repository; then re-sync the project copies |
| Project config copies and the profile registry | Nobody: derived | The sync script | `sync_project_config.py` (check), then `--write` when the owner side is right |
| Dataset versions and ground truth | The user (and the business unit's confirmation or an owner rule for the value) | The dataset tool | `dataset_version.py` new, add-change, apply, verify, freeze. A frozen version is never edited |
| BU case promotion | The user | Engineer or agent | `case.py promote` with the confirmed fields only |
| Case record and handoff | Engineer on the ticket | Same | `case.py` commands and the handoff file; local only |
| Knowledge files | Project | Engineer or agent | Written the same day; failed attempts included |
| Workspace map, docs, shared rules, agents | Workspace maintainer | Engineer or agent | Reviewed commit; the map and docs update in the same session as the change |
| Hook scripts and agent files | Workspace maintainer | Engineer | Edits ask for approval inside an agent session |
| Cloud configuration tables | The user, per release or ticket | The user for production; an agent for DEV only with approval | Dry-run first; save the current item; read-back diff after the push |
| Tracker comments, status changes, wiki pages | The user | The agent drafts; writes only after approval | Draft in `evidence/`; the hook asks before a write |
| Pull requests and pushes | The user | Engineer or agent after approval | `open_pr.py` dry run, show, then `--confirm` |
| Tags and workspace commits | Workspace maintainer | Engineer or agent | Tag before destructive steps; milestone commits on `main` |

## The ask-before list (shared rules)

Ask the user before each of these, then act only after a confirmation:

- push
- pull request create or abandon
- DynamoDB write
- deploy
- delete
- Jira comment or status change
- e-mail
- loading or unloading schedulers

Draft first, act after confirmation.

### What the agent hook asks and denies

The hook of the two workflow agents is a second layer. It **asks** the user before the commands below and **denies** a few. It only applies in sessions that use those agents, and it is a prompt, not a lock.

| Hook decision | Trigger | Why |
|---|---|---|
| Ask | `git push` | Others see it |
| Ask | `--no-verify` | The pre-commit hook is the automatic guard on docs, map and cases |
| Ask | `git reset --hard`, `git clean -f`, `git stash`, `git checkout --`, `git restore` (not `--staged`) | They discard or hide uncommitted work, and ignored folders have no history |
| Ask | Force-deleting a branch (`git branch -D`), amending a commit | Rewrites or removes history |
| Ask | Removing a worktree (`git worktree remove`, `prune`, `service_worktree.py remove`) | Another session may own it |
| Ask | `rm -rf` | Destructive |
| Ask | Creating a pull request (`open_pr.py ... --confirm`) | Others see it |
| Ask | A DynamoDB write (put, delete, update, batch write), a deployment command, or a configuration push script without `--dry-run` | Shared cloud state |
| Ask | `dataset_version.py` new, add-change, apply or freeze | Changes ground truth |
| Ask | Sending documents to production (the regression send script, unless read-only options are used) | Needs an approved label and document set in the approval log |
| Ask | A tracker or wiki write (comment, transition, edit, create) | Others see it |
| Ask | A commit on a protected service branch (`develop`, `main`, `master`, or a `sandbox/` branch) | Those branches go to release |
| Ask | Editing the hook scripts or the agent files | They are the safety layer |
| Deny | Writing a dataset version file (ground truth, `lineage.json`, manifest, input) by anything other than `dataset_version.py` | Hand edits break the ledger |
| Deny | Running the production push, rollback or run-all scripts from an agent | The user runs them in their own terminal |

Everything else is allowed. There is no log of the questions and answers: a recorded approval is a case or release record (see the last section).

## Originals versus copies

| Artifact | Original | Copy | What you may do to the copy | How a copy changes |
|---|---|---|---|---|
| Deployed profile | Service repository `bundled_profiles/` | Mirror in the experiment package | Read, compare | The script overwrites it after the original is merged |
| Feature config | Service repository `feature_configs/` | Mirror in the experiment package | Read, compare | Same |
| Editable evaluation config | `ocr_eval_mlflow/config/{forms,policies,bundles}/` | Project copies | Read, compare | `sync_project_config.py --write` overwrites drifted copies and never deletes |
| Bundle hash | The project's bundle file | Registry entry | Read | Re-recorded on purpose after a deliberate change |
| Release manifest | Experiment package `dataset_registry/` | Project release folder | Read, compare | Content comparison; fix the side that is wrong |
| Cloud configuration | The file in git | The runtime table | Read | Approved push script, then a read-back diff |
| The checker's verdict | The scripts | A bumped date or a silenced name | Nothing | Never change a checker, a date or `ignored_names` to make a check pass |

Two edge cases:

- A copy that has a **hand edit** and an owner that has not moved: decide which side is right. If the copy is right, change the original through its process, then re-sync.
- A copy that has **no owner file** counts as drift, not as a free file.

## Order of operations when you change a configuration

The same ordering idea applies to every config: **original first, then copies, then checks, then record.**

```mermaid
flowchart TD
  A["1. Clean start: git status understood, case and plan, user approval"] --> B["2. Prove the change with experiments in the experiment layer"]
  B --> C["3. Change the ORIGINAL on a branch in a ticket worktree"]
  C --> D["4. Lint and full tests with no cloud profile exported"]
  D --> E["5. Draft the pull request. ASK. Then push and open"]
  E --> F["6. After merge: re-sync the mirror from develop, then project copies"]
  F --> G["7. Re-run the whole experiment test suite"]
  G --> H["8. Cloud push only after merge: dry-run, save current item, user runs production script"]
  H --> I["9. Read-back diff, record in case and handoff, session-end routine"]
```

### Changing a deployed profile (service original)

1. **Start clean.** `git status` of the workspace repository is understood. `case.py next <TICKET>` shows the checklist. The decisions that the business unit or consumers will see are asked and recorded with `case.py decide`.
2. **Worktree.** `service_worktree.py add --ticket <TICKET>` fetches, then branches `fix/<ticket-lower>` from the fetched base, never from a local branch. For the identity-card repository, ask its owner first.
3. **Plan and approval.** Show the plan and the decisions, wait, then record `case.py plan <TICKET> --approved-by <name>` and mark the approval step done.
4. **Prove it.** Run baseline and candidate in the experiment layer on the pinned dataset version. Name every document that got worse.
5. **Change the original.** Edit the file in the worktree, never the mirror. Commit on the branch with a message that says what and why (written to a file, used with `git commit -F`).
6. **Checks.** Lint clean; targeted tests; then the full service suite with no cloud profile exported (`env -u AWS_PROFILE`).
7. **Pull request.** Description saved in the case's `evidence/`; run the helper in dry-run mode, show it, **ask**, then `--confirm`.
8. **After merge only: copies.** From `develop` of the service repository: `sync_ocr_aws_config_mirror.py ... --check`, then `--write` if it reports a difference, then `sync_project_config.py --write`. Commit both in the workspace repository.
9. **Re-run the whole experiment suite.** A config edit that reached the mirror once added failures silently; the full suite is the proof.
10. **Cloud tables.** Only after the merge, from a clean checkout of the merged branch, never from a ticket worktree (the cloud items are shared by every ticket). Dry-run first, save the current item, then the **user** runs the production script. Check with a read-back diff.
11. **Record and close.** Case, handoff and knowledge updated; pending approvals written as open items; the service checkout back on `develop`; the worktree removed only after approval.

### Changing editable evaluation config

1. Edit the file under `ocr_eval_mlflow/config/{forms,policies,bundles}/`.
2. Run `sync_project_config.py` (check). Read the drift list. If the owner side is right, run it with `--write`.
3. If the checker reports a stale registry hash after a deliberate bundle change, re-record the hash on purpose; do not ignore it.
4. Run the three test suites and the other health checks. Commit with a message that says what and why.

### Changing ground truth or a dataset version

1. `dataset_version.py list --dataset-dir <dir>` to read the chain. The newest is the last frozen descendant.
2. Decide with the user: one document of one ticket goes to the BU-reported cases; a wrong or stale value on many documents becomes a new version.
3. Record the decision (`case.py decide`), then `new`, `add-change` (with the exact cell count), `apply`, `verify`, and `freeze` only with a BU confirmation or an owner rule. Each writing command asks first.
4. After a new frozen version, update the one active-version field in the project profile, search for the old name, and run `case.py validate`.

### Adding a folder or a script

1. Create it where its box says (page 3).
2. If it holds real data, add an ignore rule of the form `folder/*` and a tracked README or `_templates/`; check with `git check-ignore -v` and `git add -n .`.
3. Add or update the map entry and set the map's `last_verified`.
4. Script: regenerate `docs/guide/scripts-catalog.md`.
5. Run `check_workspace_map.py` and `check_docs.py`; commit.

## Action table: allowed alone, ask first, never

"Never" rows are things an agent or an engineer does not do without an explicit, recorded decision from the owner. Some are enforced by a hook or a script; the others are conventions. The last column says which.

| Action | Allowed alone | Ask first | Never | Enforced by |
|---|:---:|:---:|:---:|---|
| Read files, search, run read-only checks | x | | | n/a |
| Run the health checks and tests (no cloud profile exported) | x | | | Convention |
| Edit tracked files in the workspace working tree for the task | x | | | n/a |
| Commit tracked changes on workspace `main` after a clean `git status` | x | | | Pre-commit hook for docs, map, cases |
| Create a tag before a destructive step | x | | | Convention |
| Create a case with `case.py new`, update steps, write handoff and knowledge | x | | | Case validator |
| Record a decision the user made (`--decided-by user`) | x | | | Case validator |
| Record a safe default when the user is unavailable (`--decided-by default`) | x | | | Must also be listed as an open item |
| Run experiments and write to the runtime folder or the scratch folder | x | | | Convention |
| Create a worktree and a `fix/` branch (JP service) | x | | | Script |
| Create a branch in the identity-card repository | | x | | Owner approval, by rule |
| Commit on a `fix/` branch in its ticket worktree | x | | | Hook asks only on protected branches |
| Re-sync copies after a merge (`--check`, then `--write`) | x | | | Checkers |
| Push | | x | | Hook |
| Create or abandon a pull request | | x | | Hook |
| DynamoDB write, deploy, or a configuration push (dry-run is allowed alone) | | x | | Hook; production scripts are denied to agents |
| Run the production push, rollback or run-all scripts | | | x | Hook denies; the user runs them |
| Delete files or folders | | x | | Hook for `rm -rf` |
| Delete a git-ignored folder | | | x | Convention: ignored folders have no history |
| Tracker comment or status change; wiki page write | | x | | Hook |
| Send an e-mail or a message to other people | | x | | Convention (drafts only) |
| Load or unload a scheduler | | x | | Convention |
| `dataset_version.py` new, add-change, apply, freeze | | x | | Hook |
| Write a dataset version file by hand | | | x | Hook denies |
| Edit a frozen version, manifest or snapshot that a run used | | | x | Convention and verification |
| Widen the document set; remove a field from the skip list; accept a regression | | x | | Convention |
| Choose a consumer-facing behaviour (empty value, type change, stored jobs) | | x | | Convention |
| Skip the pre-commit hook with `--no-verify` | | x | | Hook |
| `git stash`, `git clean -f`, `git reset --hard`, `git restore`, `git checkout --` | | x | | Hook. Never where private ignored folders exist |
| Amend or rewrite history in the workspace repository | | | x | Hook asks; rule says never |
| Remove a worktree | | x | | Hook; `remove` refuses a dirty one |
| Commit on `develop` or `main` of a service repository | | | x | Hook asks; convention and review |
| Switch or reset the main service checkout for ticket work | | | x | Worktree design |
| Edit the byte mirror or a project copy by hand | | | x | Checkers fail |
| Change a checker, bump a date without reading, or add a name to `ignored_names` to pass | | | x | Convention |
| Edit the hook scripts or the agent files in an agent session | | x | | Hook |
| Publish document values, patient or customer data, tokens or credentials | | | x | Layout and convention; no content scanner |
| Disable TLS verification | | | x | Convention |
| Open the experiment-tracking SQLite file directly | | | x | Convention |
| Put ticket or session files in `docs/`, or ticket progress in `docs/README.md` | | | x | Docs linter rejects ticket-like file names in `docs/` |
| Call a smoke test, one document or a local run an approval | | | x | Convention |
| Type multi-line text into the terminal | | | x | Convention: write a file first |

## How approvals are recorded

There is no central approval register. An approval is recorded where the work is recorded, and it is local.

| What was approved | Where it is recorded | How |
|---|---|---|
| A ticket plan | The case record | `case.py plan <TICKET> --approved-by <name>`, and the approval step marked done |
| A consumer- or business-unit-facing choice | The case record | `case.py decide <TICKET> <key> --question ... --choice ... --decided-by user` |
| A default taken because the user was unavailable | The case record and the handoff | `--decided-by default`, plus a line in "Open items" of the handoff |
| A push, a pull request, a deploy, a tracker write | The user's answer to the question in the session; the result in the handoff | Handoff section "Git" holds pull request state; section "Open items" holds approvals still pending |
| A release step | The release folder | The approval log in the reports phase; a label must be approved there before documents are sent to production |
| An accepted regression or trade-off | The case record and the pull request description | A recorded decision, written in calm, factual wording |
| A ground-truth change | The version ledger and the case record | A change record with the decision and the exact count |
| Not approved yet | The handoff | Written as an open item, never assumed |

Limits, stated honestly:

- Case and release folders are local only and have no backup (page 8). The pull request and the tracker hold the shared part of the record.
- The hook prompts but does not write a log, so a question answered in chat is not an audit trail by itself. Write the decision into the case.
- Approval claims need a scope: say what was verified (for example "local evidence on frozen version X") and where, never "approved" without the environment.

## Key points

1. Four rules: decisions are the user's, ask before the irreversible, originals through process and copies by command, no approval claims.
2. The ask-before list is eight items; the agent hook adds more questions and two denials, but only inside agent sessions.
3. Order of operations: original, then copies, then checks, then record; the cloud push comes last and is run by the user.
4. Never change a checker, a date or an ignore list to make a check pass.
5. Record every approval in the case or release folder, and list anything pending as an open item.

---

Related: [[6. Git Strategy for Two Kinds of Repositories]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix D: Artifact Catalogue Table]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Change and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the "expected" lines and explain any difference. Do not show the answer key before the user has tried. All data is synthetic. Every step on this page was run when the page was written. If a user wants to print the value behind a `[PRIVACY]` finding, remind them that Exercise 2 is about not doing that.

---

## Before you start

All values in the demo output are SIMULATION: synthetic and invented.

You need Python 3 (the demo was tested on 3.12 and 3.14) and the demo folder `artifact_map_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 45 minutes for all five exercises, about 20 for exercises 1, 2 and 5.

Work in the `artifact_map_demo/` folder. Every exercise plants a fault in a copy under `/tmp`; the shipped `demo_workspace/` is never changed. Always pass `--today 2026-11-26`, so that the age checks give the same answer on any day.

```
rm -rf /tmp/ex1a /tmp/ex1b /tmp/ex2 /tmp/ex2c /tmp/ex3 /tmp/ex4 /tmp/ex4b /tmp/ex5 /tmp/ex5b
python3 -m unittest discover -s tests
python3 tools/run_health_checks.py --today 2026-11-26
```

Expected: `Ran 53 tests ... OK` (about 15 seconds), then a table with five `PASS` rows and `OVERALL: PASS`. If the baseline is not green, stop and fix that first.

On macOS, `plant.py` prints `/private/tmp/...` for a folder you named `/tmp/...`. They are the same folder.

## Exercise 1: find the planted drift and repair it

**Goal.** Find a drifted copy using only the health check, work out which side is right, and repair it in the right direction. Do it for both kinds of copy: the mirror and a project copy.

**Steps, part A: the mirror.**

1. Plant the fault and run the full health check on the copy.

```
python3 tools/plant.py drift --out /tmp/ex1a
python3 tools/run_health_checks.py --workspace /tmp/ex1a --today 2026-11-26
```

2. From the table, find the one failing row. From the detail, write down the file, the rule and the two hashes.
3. Compare the two files to see what changed:

```
diff demo_workspace/service_layer/profiles/invoice_profile.json /tmp/ex1a/experiment_layer/config/profiles/invoice_profile.json
```

4. Repair, then check again:

```
python3 tools/check_mirror.py --workspace /tmp/ex1a --write
python3 tools/run_health_checks.py --workspace /tmp/ex1a --today 2026-11-26
```

**Expected, part A.**

- Step 1: exit code 1. Only the `mirror` row fails (`BLOCKED`, 1 problem). One line: `[CHANGED] experiment_layer/config/profiles/invoice_profile.json: rule=mirror-equals-original: sha256 9c37a88d9890 (mirror) != a3e2f95d3709 (original). Fix: ...`
- Step 3: one changed line, `"temperature": 0.0` in the original and `"temperature": 0.7` in the mirror.
- Step 4: `[WRITE] experiment_layer/config/profiles/invoice_profile.json`, `PASS`, then a table with five `PASS` rows.

**Steps, part B: a project copy whose owner moved on.**

1. Copy the clean workspace and change the owner, not the copy. This edits the owner file for the form (the value `0.8` becomes `0.9`):

```
cp -R demo_workspace /tmp/ex1b
sed -i.bak 's/"min_confidence": 0.8/"min_confidence": 0.9/' /tmp/ex1b/experiment_layer/config/forms/invoice_form.json && rm /tmp/ex1b/experiment_layer/config/forms/invoice_form.json.bak
python3 tools/run_health_checks.py --workspace /tmp/ex1b --today 2026-11-26
```

2. Read the message. Then repair and look at what `--write` changed in the registry:

```
python3 tools/check_project_copies.py --workspace /tmp/ex1b --write
diff demo_workspace/project_layer/projects/invoice_project/registry.json /tmp/ex1b/project_layer/projects/invoice_project/registry.json
python3 tools/run_health_checks.py --workspace /tmp/ex1b --today 2026-11-26
```

**Expected, part B.**

- Step 1: exit code 1; only `project-copies` fails: `[DRIFT] project_layer/projects/invoice_project/config/invoice_form.json: rule=copy-equals-owner: the owner changed after the copy was made (copy is stale) (copy e19d2daa4ac3, owner 9c3b85f29294 = experiment_layer/config/forms/invoice_form.json). Fix: ...`
- Step 2: two `[WRITE]` lines (the copy, and the registry hash for it), `PASS`. The `diff` shows one changed line: the `sha256` of that copy in `registry.json`. The last table is all `PASS`.

**Think about.** (a) In part A somebody edited the mirror, and in part B the owner changed. Both are repaired with `--write`. What is different about the two situations, and who should you talk to in each case? (b) The edit in part B was legitimate. In which file would you make the change in a real workspace, and which command makes the copy follow?

## Exercise 2: find the leak without ever printing the value

**Goal.** Locate a leaked value in a tracked file and remove it, without printing the value to the terminal, to a log or to a chat. In real work that output would be copied somewhere. The tool gives you everything you need to do this.

**Steps.**

1. Plant a leak made of a UUID and a ticket-like id. Then run the privacy check only:

```
python3 tools/plant.py leak --out /tmp/ex2
python3 tools/check_privacy.py --workspace /tmp/ex2
```

2. Write down the file, the line number, the rules and the lengths. Prove that the report did not repeat the values. Count lines of the report that contain a UUID-shaped or a ticket-shaped string; the answer should be zero:

```
python3 tools/check_privacy.py --workspace /tmp/ex2 | grep -cE '[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-'
python3 tools/check_privacy.py --workspace /tmp/ex2 | grep -cE '[A-Z]{3}-[0-9]{4}'
```

3. Remove the line without displaying it. In a real repository you would open the file at that line in your editor, and delete the line there. For this exercise the leaked line is line 15, so you can delete it with a command that prints nothing:

```
sed -i.bak '15d' /tmp/ex2/docs/troubleshooting.md && rm /tmp/ex2/docs/troubleshooting.md.bak
python3 tools/run_health_checks.py --workspace /tmp/ex2 --today 2026-11-26
```

4. Now see why the case folders and the local value list are not scanned. Plant the fault that makes the case folders trackable, and run the map and privacy checks:

```
python3 tools/plant.py ignored-but-tracked --out /tmp/ex2c
python3 tools/check_privacy.py --workspace /tmp/ex2c
python3 tools/check_workspace_map.py --workspace /tmp/ex2c --today 2026-11-26
```

**Expected.**

- Step 1: exit code 1 and two lines on `docs/troubleshooting.md:15`: `rule=uuid: value=[masked, 36 chars]` and `rule=ticket-id: value=[masked, 8 chars]`, each with a `Fix:` hint.
- Step 2: both counts print `0`. The report holds file, line, rule and a length, and nothing else.
- Step 3: the full health check ends with five `PASS` rows and `OVERALL: PASS`.
- Step 4: `check_privacy.py` now fails on `project_layer/projects/invoice_project/cases/CASE-001/case.json:2` with `rule=ticket-id: value=[masked, 8 chars]`, and `check_workspace_map.py` fails with `rule=restricted-ignored` for the cases folder ("restricted-data folder would accept tracked files").

**Think about.** (a) Why is a report that repeats the value a second leak? (b) The case folder contains a ticket-like id and nobody minds, until the ignore rule disappears. Which two checks noticed, and why do you need both of them? (c) Why does the scanner not read `.local/document_values.txt`?

## Exercise 3: unregister a folder and detect it

**Goal.** See that "one owner" is a checkable property, and find the limit of the check.

**Steps.**

1. Copy the clean workspace and remove the map entry of the first folder, `service_layer`. You can delete the first block of `entries` in `/tmp/ex3/.workspace-map.json` in an editor (remember the trailing comma), or run this single-line helper:

```
cp -R demo_workspace /tmp/ex3
python3 -c "import json; p='/tmp/ex3/.workspace-map.json'; d=json.load(open(p)); d['entries']=[e for e in d['entries'] if e['path']!='service_layer']; json.dump(d,open(p,'w'),indent=2)"
python3 tools/check_workspace_map.py --workspace /tmp/ex3 --today 2026-11-26
```

2. Restore the map, then remove only the entry `analysis_layer` and keep its child entry `analysis_layer/reports`:

```
cp demo_workspace/.workspace-map.json /tmp/ex3/.workspace-map.json
python3 -c "import json; p='/tmp/ex3/.workspace-map.json'; d=json.load(open(p)); d['entries']=[e for e in d['entries'] if e['path']!='analysis_layer']; json.dump(d,open(p,'w'),indent=2)"
python3 tools/check_workspace_map.py --workspace /tmp/ex3 --today 2026-11-26
```

3. Optional: restore the map and create a new top-level folder, `mkdir /tmp/ex3/scratch_experiments`, and run the check again. Then register the folder in the map (copy an entry, change `path`, `owner`, `last_verified`) and run the check a third time.

**Expected.**

- Step 1: exit code 1 and one line: `[MAP] service_layer: rule=no-unregistered-folder: top-level folder has no map entry (no owner). Fix: register it in .workspace-map.json, or move or delete it.`
- Step 2: `PASS`, exit code 0. The check does not notice that `analysis_layer` itself has no entry.
- Step 3: the new folder is reported with the same rule; after you add an entry, the check passes.

**Think about.** (a) Step 2 passes, although a folder lost its owner entry. Why? Read `check_workspace_map.py`, the variable `top_registered`. (b) The production check compares the exact path of each folder with the registered paths. Would it behave like step 1, or like step 2, in this case? (c) What does this tell you about trusting a green check?

## Exercise 4: the stale doc

**Goal.** Detect a page that nobody re-read, understand why the freshness limit is not a setting to tune, and repair it the right way. Then meet the second doc rule, dead references.

**Steps.**

1. Plant a stale page and run the docs check:

```
python3 tools/plant.py stale-doc --out /tmp/ex4
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-11-26
```

2. Try the lazy fix and look at the result:

```
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-11-26 --max-age-days 200
```

3. Do the real fix. Open `/tmp/ex4/docs/guide/where_things_live.md`. Compare its table with the real folders in `/tmp/ex4` (does each home exist, is each owner the one in `.workspace-map.json`?). Only when you have read it, set the date to today:

```
sed -i.bak 's/last_reviewed: 2026-08-01/last_reviewed: 2026-11-26/' /tmp/ex4/docs/guide/where_things_live.md && rm /tmp/ex4/docs/guide/where_things_live.md.bak
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-11-26
```

4. See what a month does to a clean workspace. Ask the check for a later day:

```
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-12-27
```

5. Plant the second kind of fault, a dead reference, and repair it:

```
python3 tools/plant.py dead-ref --out /tmp/ex4b
python3 tools/check_docs.py --workspace /tmp/ex4b --today 2026-11-26
sed -i.bak 's/invoice_profile_v2.json/invoice_profile.json/' /tmp/ex4b/docs/guide/change_a_profile.md && rm /tmp/ex4b/docs/guide/change_a_profile.md.bak
python3 tools/check_docs.py --workspace /tmp/ex4b --today 2026-11-26
```

**Expected.**

- Step 1: exit code 1; `[DOCS] docs/guide/where_things_live.md: rule=freshness: last_reviewed 2026-08-01 is 117 days old (limit 30). Fix: re-read the page, correct it, then set last_reviewed to today.`
- Step 2: `PASS`. The check is satisfied, and the page is exactly as unverified as before.
- Step 3: `PASS`.
- Step 4: exit code 1 and five `[DOCS]` lines with `rule=freshness`, one for every page of the workspace: four were reviewed on 2026-11-20 (37 days) and the page you fixed on 2026-11-26 (31 days).
- Step 5: first `[DOCS] docs/guide/change_a_profile.md:7: rule=path-exists: `service_layer/profiles/invoice_profile_v2.json` does not exist. Fix: ...` with the line number; after the repair, `PASS`.

**Think about.** (a) Which of steps 2 and 3 is the honest repair, and what does `last_reviewed` claim when you set it? (b) Step 4 shows that all pages go stale in the same week if you review them all on one day. What does that mean for how a team should schedule reviews? (c) Why does the docs check ignore paths inside fenced code blocks?

## Exercise 5: explain the pre-commit blind spot and name the check that covers it

**Goal.** Show, with two faults, that the fast gate misses drift, and decide which check covers the hole and where it should run.

**Steps.**

1. Plant a mirror drift and run the cheap subset, then the full check:

```
python3 tools/plant.py drift --out /tmp/ex5
python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ex5 --today 2026-11-26
python3 tools/run_health_checks.py --workspace /tmp/ex5 --today 2026-11-26
```

2. Name the single tool that finds it when you run it alone:

```
python3 tools/check_mirror.py --workspace /tmp/ex5
```

3. Repeat with a project copy drift and write down the tool:

```
python3 tools/plant.py copy-drift --out /tmp/ex5b
python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ex5b --today 2026-11-26
python3 tools/check_project_copies.py --workspace /tmp/ex5b
```

4. Read the last paragraph of the `--pre-commit` output, and the hook illustration in the demo `README.md`. Then write one paragraph: which production commands play the part of `check_mirror.py` and `check_project_copies.py`, and where would you run them?

**Expected.**

- Step 1: the subset shows three rows (`workspace-map`, `privacy`, `docs`) all `PASS`, then `Not run by --pre-commit: mirror, project-copies...` and `OVERALL: PASS` (exit 0). The full check shows `mirror BLOCKED 1` and `OVERALL: FAIL` (exit 1).
- Step 2: the `[CHANGED]` line and the word `BLOCKED`.
- Step 3: the subset passes again; `check_project_copies.py` prints `[DRIFT] ... rule=copy-equals-owner: the copy was edited by hand after registration ...` and `FAIL`.

**Think about.** (a) Why does the subset leave out the two copy checks? (b) If you made the hook run everything, what would you lose? (c) A green commit and a green release are different claims. Write the sentence you would put in a release checklist.

---

## Answer key

### Exercise 1

- Part A: only the `mirror` check fails. The original in `service_layer/profiles` is the truth, the mirror is derived. `--write` overwrites the mirror from the original and never touches the original. The diff shows `temperature` `0.0` in the original and `0.7` in the mirror.
- Part B: the copy is stale because the owner changed after the copy was made. The registry hash still held the old owner hash, so the tool can say so. `--write` refreshes the copy and the registry hash, which is why the registry file has one changed line.
- (a) In part A (and in the planted `copy-drift`), someone edited a derived file. The change may have been needed, so ask who edited it and move the change into the owner. In part B nobody did anything wrong: the owner changed and the copy was not refreshed yet, which is routine.
- (b) The change belongs in the owner file, `experiment_layer/config/forms/invoice_form.json`. `check_project_copies.py --write` makes the copy and the registry follow. In production the equivalent is `sync_project_config.py --write` (see [[Appendix C: Command Reference]]).

### Exercise 2

- The check reports file, line, rule and the length of the match, never the match. The `grep` counts of `0` prove it.
- Step 3 deletes line 15 only because the plant is known to be on line 15. In real work open the file at that line in an editor, so that the value never reaches a terminal log. If it was a real secret, removing it from the file is not enough: rotate it, and remember that git history keeps it (see [[8. Case Studies: Incidents That Shaped the Layout]]).
- (a) A report is copied into chats, tickets and CI logs. If it repeats the value, the leak has spread to every place the report went.
- (b) `check_workspace_map.py` noticed that the restricted folder would accept tracked files (the layout is wrong). `check_privacy.py` noticed that the content is already trackable (the data is in scope). The first guards the layout before data arrives, the second finds data that arrived anyway.
- (c) The local value list is in the ignored `.local/` folder, so it is not a tracked file. The scanner reads it only as a list of patterns. If it were tracked, it would itself be a leak.

### Exercise 3

- Step 1 is detected with the rule `no-unregistered-folder`: a folder without an entry has no owner.
- Step 2 passes because the check collects the first path segment of every registered entry (`top_registered`). The entry `analysis_layer/reports` registers the name `analysis_layer`, so the parent is never reported. This is a limit of the demo, not a feature.
- (b) By reading `workspace_map.py` in `ocr_eval_projects/src`: the production check compares the exact relative path of each folder with the registered paths, so the parent would be reported like in step 1. This was read in the source, not run on a modified map.
- (c) A green check proves only what it tests. Know the rules of each check, and test the check itself: remove the thing it should protect and see whether it complains. That is what the planted faults do.

### Exercise 4

- Step 2 passes because the limit was raised, not because the page was reviewed. That is why the maintenance rule says: fix the page, never the checker. Step 3 is the honest repair, but only if you really compared the page with the folders first. Setting `last_reviewed` is a claim: "I read this page against the repository on this date."
- (b) A single review day makes every page stale on the same day. Spread reviews over the month, or review a few pages every week (the maintenance document has a weekly routine).
- (c) Fenced code blocks hold examples and sample output, which may mention paths on purpose. Only paths in running text and tables are claims about the repository.
- Step 5: the line number points at the dead reference; the repair restores the correct path.

### Exercise 5

- Step 1: the subset runs `workspace-map`, `privacy` and `docs` only. The mirror drift is invisible to it, so the commit would go through. The full check blocks it.
- Step 2: `check_mirror.py` (rule `mirror-equals-original`). Step 3: `check_project_copies.py` (rule `copy-equals-owner`).
- Production counterparts: `sync_ocr_aws_config_mirror.py --check` for the mirror, `sync_project_config.py` for the project copies, and the test suite of the experiment package, which also compares the mirror. The installed hook runs `check_docs.py`, `check_workspace_map.py` and `case.py validate`, so it has the same blind spot as the demo. Run the two sync checks, and the test suites, before a push, a pull request or a release, which is the list in the health checks section of [[Appendix C: Command Reference]].
- (a) The two copy checks compare whole trees and, in production, need the service repository and the test suites. That is slower than a commit should be, and a slow hook gets bypassed.
- (b) Speed, and with it the habit of committing small and often. A hook that people skip with `--no-verify` protects nothing.
- (c) For example: "Before a push or release, the full health check passed on this commit (mirror, project copies, map, docs, case validation, tests). A passing commit hook does not mean this." The case studies page lists the missing CI gate as a known gap.

---

Related: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake, and to diagnose a problem they describe. Every row has what goes wrong, why it hurts, and what to do instead. The rows come from incidents, lessons and rules of this workspace (docs, knowledge notes and agent rules), told without ticket labels, job ids or values. Where a cause was not established, the row says so. Do not invent additional mistakes or thresholds; point to [[Appendix E: Change and Approval Rules]] for what needs approval and to [[Appendix C: Command Reference]] for commands.

---

## Placement mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Putting scratch scripts, logs or value notes into a case's `data/` folder | `data/` is for the original document and `ground_truth_partial.csv` only. Notes with document values end up beside evidence | Scratch goes to `/tmp/<ticket>_scratch/`; copy only counts, field names and ids into `evidence/` |
| Creating ticket or session files in `docs/` | `docs/` is shared, tracked and public to the team. The docs linter rejects ticket-like file names for this reason | Ticket state goes to `case.json` and `handoff.md`; lessons go to `knowledge/` |
| Writing ticket progress into the repository README | A living document used as a diary once collected ticket notes and job ids, and forced a clean restart of history | Keep the README to repository-level facts; ticket progress lives in the local case handoff |
| Running experiments in `OCR_AWS/` | The service layer holds deployed code and production config only; an experiment file there is a risk for the next deploy | Run experiments from the experiment package; send results to the runtime folder |
| Keeping the tracking store, caches or reports inside the repository or a synced folder | Customer-shaped data sits where git commands act; a synced folder can overwrite files | Use `~/ocr_runtime/<project_id>/` and set `OCR_EVAL_PROJECT_ID` |
| Creating a folder and not registering it in the workspace map | The map checker fails ("exists but is not in the workspace map"), and nobody knows who owns it | Add an entry with role, status, scope, data, git and purpose, and set the map date in the same session |
| Putting knowledge templates inside the knowledge folder | The knowledge linter date-checks every file in that folder, so a template starts failing after 90 days | Keep templates in `docs/templates/knowledge/` |
| Adding a config copy to the analysis layer "just for this report" | The analysis layer has no config of its own; a hidden copy is a second truth with no checker | Read bundles and the registry from the project layer |
| Using the image the business unit attached instead of the original from storage | The business unit may crop or edit the image, so you analyse a different document | Fetch the original from storage and record its name, size and hash in the case |
| Keeping the only copy of a number in chat or in a scratch folder | The operating system cleans scratch folders; chat is not a record | Copy structured results into the case `evidence/` the same day |

## Copies and drift mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Editing the byte mirror by hand | The mirror test fails, and the next sync overwrites the edit. The original is still wrong | Change the original through its process, then run the sync script |
| Editing a project copy instead of the editable owner | The checker reports drift; `--write` then overwrites your edit | Edit the owner under `ocr_eval_mlflow/config/`, then re-sync |
| Changing a checker, bumping a date or adding a name to `ignored_names` to make a check pass | The check now says nothing, and the next reader trusts it | Fix the page or the file the check is about; the maintenance rule is "fix the page, never the checker" |
| Running a `--write` sync before reading the drift list | You may overwrite the side that was right | Run the check first, decide which side is right, then write |
| Syncing the mirror from a branch that is not merged | The mirror then holds unmerged config; failures show up later in unrelated tests | Sync the mirror and the project copies only after the merge, from `develop` |
| Not re-running the whole experiment test suite after a config change | A config that reached the mirror once added failures nobody saw | Run the full suite after every config edit and after every sync |
| Believing a PASS covers everything | The project-copy checker knows the copy pairs of one project; a PASS says nothing about the other | Learn the scope of each checker (page 5) and check the other project's copies by hand |
| Leaving an extra file in the mirror | `--write` copies but never deletes, so parity can stay broken ("mirror write completed but parity check failed") | Decide to remove the extra file deliberately, then re-run the check |
| Adding a copy with only one of the two commands | A copy without a compare command is the beginning of drift; one without an overwrite command gets edited by hand | Add both: the command that overwrites and the command that compares, exit code 1 on a difference |
| Choosing "the newest dataset version" by folder name, sort order or file time | You may compare against the wrong data and find out weeks later | Ask the ledger: the newest is the last frozen descendant in the parent chain |
| Pinning a dataset as `<version>:<dataset>` (swapped) | The newer-version check goes blind | Pin `<dataset folder>:<version>` and run `case.py validate` after pinning |
| Writing "the current version" by hand in several files | After a new frozen version, the old name stays in four places and runs use stale ground truth | Keep one active-version field, search for the old name after each new version, and let the ledger decide |
| Assuming the original is checked from the workspace | The workspace compares copies with originals; it never fixes an original | If the original is wrong, fix it by pull request in the service repository, then re-sync |
| Pushing cloud config from a ticket worktree or a feature branch | The cloud items are shared by every ticket; one push can overwrite another ticket's profile | Push only after merge, from a clean checkout of the merged branch, dry-run first, with the current item saved |

## Git mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| `git stash` or `git clean -f` where private ignored folders exist | Ignored files have no history; a stash that is dropped or lost has no second copy. This once nearly happened with evaluation data | Use a separate worktree to switch work; if checkout reports a path conflict, stop and preserve the files |
| Switching the main service checkout to another branch for a ticket | The checkout is shared by every parallel session | One worktree per ticket; the main checkout stays on `develop` |
| Committing on `develop` or `main` of a service repository | Those branches go to release; review is the control | Work on a `fix/` or `feat/` branch; merge is the service owner's step |
| Retrying a failing `git rebase` again and again | A rebase can fail deterministically on paths containing a literal `*`; retries only waste time | If the diffs do not overlap, use `git merge --no-edit` and note the workaround |
| Typing a multi-line commit message into the terminal | The text came out duplicated and was once written into the commit object | Write the message to a file, check it with `wc -c`, use `git commit -F <file>` |
| Amending or rewriting history in the workspace repository | Tags and records point to existing commits | Make a new commit; tag before anything destructive |
| Bypassing the pre-commit hook with `--no-verify` without approval | It is the only automatic guard on docs, map and cases | Fix what the hook reports; if you must bypass, ask the user |
| Pushing, or opening a pull request, without approval | Others see it, and it is hard to undo | Draft first, show it, ask, then act |
| Forgetting a tag before a destructive step | There is no named state to return to | Tag first; the maintenance guide calls tags "frozen history" |
| Leaving the service checkout on a feature branch at the end of a session | The next session starts from the wrong base | Leave it on `develop`; ticket work lives in the worktree |
| Starting work with a dirty `git status` you did not read | The changes may belong to another session | List the files and ask before you touch them; never reset, restore or clean work you did not create |
| Keeping the workspace and its git directory in a cloud-synced folder | The sync service once wrote old versions over new ones and reversed committed work on disk | Keep the git directory and the workspace outside synced folders; commit by explicit paths |
| Assuming the local branch equals the deployed code | Web and worker deployments can run different versions | Check the deployed version, logs and image history before blaming code |
| Deleting a tracked file and not checking `git status` afterwards | Deleted prompt and reference files under `.github/` once reappeared untracked; the cause was not established (possibly a restore by sync or an editor) | After deletions, run `git status` and decide again |

## Privacy mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Tracking a "development only" key in a test config | A real key stayed in history; it needed rotation, an access review and a team notice | Read keys from environment variables, track `.env.example`, and flag any key in review |
| Removing a secret in a new commit and calling it fixed | Git history keeps it | Rotate and revoke the key; if sensitive files were ever tracked, restart history from a clean commit and keep the old history in a bundle outside the repository |
| Putting document values in a handoff, knowledge file, PR, tracker comment or doc | Customer or patient data leaks to a wider audience | Use counts, hashes, field names and ids; the audit comment is the one approved place for values |
| Putting job ids and ticket labels into tracked documentation | The shared rules keep them out of tracked docs and agent files; the data map says ids are "fine anywhere", so people disagree | Treat local records as the place for ids; tracked files hold none |
| Committing sample documents of a new form without asking | They contain personal data | Ask first; if a commit is unshared, reset it and force-push with approval; use filter tools only if it spread over several commits |
| Ignoring the folder (`cases/`) instead of its contents (`cases/*`) | Git never looks inside an ignored folder, so the README and templates cannot be re-included | Ignore `folder/*`, re-include the README and `_templates/`, test with `git check-ignore -v` |
| Filling in a template file instead of a copy of it | The tracked template now holds real values | Copy, then fill the copy; the template stays placeholders only |
| Scanning only the diff before publishing | Privacy failures are slow; old lines in a living document carry the leak | Scan all tracked files and the history before the first push |
| Removing the remote locally and thinking the repository is unpublished | The hosted copy is still there | Set the hosted repository to private or delete it |
| Treating "ignored" as "backed up" | Ignored folders have no history and no backup | Decide where a separate copy of cases, knowledge, deployments and migrations lives |
| Tracking a manifest that lists customer file names | File names can identify customers | Track hashes and counts; keep the list local (one superseded manifest is ignored for this reason) |
| Disabling TLS verification to get around a proxy | It turns off the protection of the connection | Never disable it; use `aws sso login` and the SDK's regional endpoints, and ask the user to open the login URL |
| Trusting a value in a ground-truth file or a rule without checking it | A wrong value becomes a wrong rule that causes the error it was meant to measure | Verify the value first; when ground truth changes, check the profile for rules that force the same field |

## Documentation mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Setting `last_reviewed` without reading the page against the code | The date says "true"; the page may not be | Read, fix, then date. A stale page is a failure by design (30 days) |
| Leaving stale text with a warning instead of deleting it | Readers follow the old text; the linter cannot tell | Delete it; a git tag keeps the old version |
| Writing a fact in two places | They drift apart | One owner per fact; link to it |
| Backticking a path that does not exist, or renaming a file without updating pages | The docs linter fails on dead paths, and readers get lost | Update pages in the same commit as the change |
| Adding a script and not regenerating the scripts catalogue | The catalogue lies about what exists | Run `build_scripts_catalog.py` |
| Trusting legacy docs over the map and the guide | The map marks older package docs as unverified | Use the map, the shared rules and `docs/guide/` first |
| Writing a long guide nobody re-reads | It goes stale unnoticed | A short map and a short rules file beat a long guide |
| Forgetting to update the map's `last_verified` | The map checker refuses an old date | Update it in the same session as any folder or script change |
| Copying a generated or copied file and not checking it is not empty | A zero-byte rules file silently turns the rules off | After `cp` or `git commit -F` of a just-created file, check it with `wc -c` |
| Failing to record where a workaround lives | The next person re-discovers it | Put it in `docs/lessons.md` or the knowledge file, where people search |

## Sessions and handoff mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Leaving important state only in a chat | A new session cannot read it | Write the case, the handoff and the knowledge entry before you stop |
| Taking a business-unit or consumer-facing decision silently | The choice (empty value, type change, behaviour for stored jobs) is the user's | Ask, record with `case.py decide`; if the user is unavailable, record a default and list it as an open item |
| Calling a smoke test or one document an approval | Business units and production test elsewhere | Say what was verified and where; "local evidence, not production approval" |
| Two sessions working on one ticket | Branches and files collide | The worktree helper and git refuse a second checkout; open items go to the handoff |
| Creating files in a case without looking at sibling cases | Layout differs between tickets | Read a sibling case first; follow the case README |
| Skipping the session-end routine | Handoff, map and checks get out of date together | Run the checklist in [[Appendix A: Templates]] every time |
| Assuming an approval that was never given | A push, deploy or tracker write is hard to undo | Write each pending approval as an open item |
| Recording only what worked | Failed attempts are the expensive part to rediscover | Record failed attempts in the knowledge file, with date and evidence |
| Reading "pre-existing failure" as "not my problem" | After a big refactor, several turned out to be real leftovers | Read each assertion before you dismiss it |

## Tooling mistakes

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Running the test suite with a cloud profile exported | The suite reached the real cloud and many tests failed; the same tests passed with the variable unset | `unset AWS_PROFILE` or use a fresh terminal (or `env -u AWS_PROFILE`) before tests |
| Using bare `python` instead of the project's virtual environment | Another interpreter lacks the project's packages | Use `ocr_eval_mlflow/.venv/bin/python` |
| Using a here-document or a multi-line string in the terminal | Output got duplicated, shells hung, and one commit was corrupted | Create a real file, then run it with a one-line command |
| Expecting a new script to print on its first run | A newly created script often prints nothing the first time | Run it again before you assume it failed |
| Opening the experiment-tracking SQLite file directly | The rules forbid it; the docs do not spell out the reason (a live database is the usual risk) | Use the tracking client or the viewer |
| Piping a long test run through `tail` | The lessons say not to: a full service suite takes several minutes, and piped output shows nothing until the end | Redirect output to a file and read the file |
| Copying the hook but not installing it | The hook is not versioned with the git directory, so it never runs | Run `install_git_hooks.sh` once per clone, and again after the hook file changes |
| Writing a hook without `set -o pipefail` | `check \| tail` returns the exit code of `tail`, so a failing check does not block the commit | Keep `set -o pipefail`, as the workspace hook does |
| Letting an AWS command hang on the pager, or leaving a background job in a stopped state | It looks like a hang | Use `--no-cli-pager` or `AWS_PAGER=""`, and redirect stdin or run synchronously |
| Using `sed -i` the Linux way on macOS | It fails or edits wrongly | Prefer an edit tool; on macOS `sed -i` needs an empty-string argument |
| Writing a test fake that lacks an attribute the code uses | A test once passed on an error swallowed by a try block | Give fakes every attribute the code touches, and check that tests can fail |

## Key points

1. Most mistakes come from a missing owner, home or checker; add the missing one instead of adding a warning.
2. The expensive mistakes are the quiet ones: a stale copy, a stale pin, a silenced check, an unread diff.
3. Never edit a copy, a checker or a date to make a check pass.
4. Private by layout means: ignore the contents, track the template, keep values out of tracked files, and know that ignored does not mean backed up.
5. Before you stop: write the handoff, list the open approvals, run the checks.

---

Related: [[8. Case Studies: Incidents That Shaped the Layout]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix E: Change and Approval Rules]] | [[Appendix B: Glossary and FAQ]]

Back to [[Home]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: use this page to tell a user where the demo repo is, how to run it, how it relates to the real tools, and what it deliberately leaves out. Do not claim the demo is the production code, and do not claim that every demo check has a production counterpart: the privacy scanner has none. The production facts on this page come from reading the scripts and their source modules.

---

## Where it is

All values in the demo output are SIMULATION: synthetic and invented.

The demo repo is the folder `artifact_map_demo` next to these pages, in the workspace at `notion/repo-architecture-artifact-management/artifact_map_demo/`. It is a plain folder of files with no dependencies and no network access. To share it, copy the folder. It is not a git repository of its own and has no remote.

## What you need

- Python 3. The 53 tests pass on Python 3.12 and on 3.14.
- A shell. The commands in this series were written for macOS and Linux (`sed -i.bak`, `cp -R`, `grep`).
- Nothing else. No packages, no accounts, no data.

## Layout

```
artifact_map_demo/
  README.md                  what it is, how to run it, mapping, limits
  EXPECTED_OUTPUT.md         real output of every command, captured by tools/capture_expected.py
  demo_workspace/            the synthetic workspace the tools check (37 files, see below)
  tools/
    common.py                hashing, a small gitignore subset, argument helpers, exit-code convention
    check_mirror.py          originals against their mirror, SHA-256
    check_project_copies.py  project copies against owners and registry hashes
    check_workspace_map.py   the map against the folder tree
    check_privacy.py         tracked files against id, key, ticket and value patterns
    check_docs.py            freshness and dead path references
    run_health_checks.py     runs the five; --pre-commit runs the cheap three
    plant.py                 injects one named fault into a copy of the workspace
    capture_expected.py      regenerates EXPECTED_OUTPUT.md from real runs
  tests/test_artifact_map_demo.py    53 unittest tests
```

`demo_workspace/` has the four boxes (`service_layer`, `experiment_layer`, `project_layer`, `analysis_layer`), a `docs/` folder, a map (`.workspace-map.json`), an ignore file (`.demo_gitignore`) and a local-only folder (`.local/`). Of its 37 files, 31 count as tracked and 6 as local only. The full tree is in [[9. Live Demo: The Artifact Map Demo Repo]].

Nothing is generated when you run the tools, except that `plant.py` creates a copy where you tell it to (use `/tmp/...`) and Python may leave `__pycache__` folders, which the tools ignore. Delete the copies to start again.

## Run the checks

```
python3 -m unittest discover -s tests -v
python3 tools/run_health_checks.py --today 2026-11-26
```

Expected: `Ran 53 tests ... OK`, then a table of five `PASS` rows and `OVERALL: PASS`. The tests never modify `demo_workspace/`; they work on temporary copies. One test fails when `EXPECTED_OUTPUT.md` is out of date, so the output on the pages of this series is checked mechanically.

## How the demo maps to production

The demo is a model of the rules, not a copy of the code. Production paths are relative to the workspace root.

| Demo tool | Production tool | Same idea | Difference |
|---|---|---|---|
| `tools/check_mirror.py` | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` (`--check`, `--write`), and the mirror test in the experiment package | Every original JSON file has a byte-identical mirror, compared by SHA-256; `--write` refreshes the mirror from the original | Production compares the `bundled_profiles` and `feature_configs` folders of the service repository with `ocr_eval_mlflow/config`, and prints one JSON status line (optionally a full report with `--manifest`). The demo prints one line per problem, with the rule and the fix. Production `--write` only copies and never deletes, and fails if parity is still not reached; the demo `--write` also removes extra mirror files |
| `tools/check_project_copies.py` | `ocr_eval_projects/scripts/sync_project_config.py` (default check, `--write`) | Copies equal their editable owners; a registry records hashes; `--write` refreshes copies from owners and never edits an owner | Production compares `forms`, `policies` and `bundles` of one project with `ocr_eval_mlflow/config`, checks that each registry bundle exists with the recorded hash, and checks release manifests. The demo has one registry per project and no release manifests. The demo message also says whether the copy was edited by hand or the owner moved on; production messages were not compared line by line |
| `tools/check_workspace_map.py` | `ocr_eval_projects/scripts/check_workspace_map.py` over `.github/workspace-map.json` | The map is the single source of truth for folders; every folder is registered; the git flag and the restricted flag are checked | Production has no options, checks the map's own `last_verified` against `max_age_days`, requires the fields `role`, `status`, `scope`, `data`, `git`, `purpose`, checks key files, forbidden name fragments at the root, registered repository roots and extra listed roots, and asks git (`git check-ignore`) whether a path is ignored. The demo requires an `owner`, has a `last_verified` date and optional `max_age_days` per entry, and simulates the ignore rules itself. Production compares exact paths, so a registered child does not hide an unregistered parent (see the limits below) |
| `tools/check_docs.py` | `ocr_eval_projects/scripts/check_docs.py` | Pages carry `last_reviewed`; more than 30 days is stale; backticked paths must exist | Production has no options. It also lints the skill, the agent files (length, pinned model, hook scripts), the local knowledge files (90-day window, required section) and the case handoffs. The demo checks `docs/` only, and takes `--today` and `--max-age-days` |
| `tools/check_privacy.py` | **No production equivalent** | The rule "tracked files hold counts, hashes and ids, never values, keys or personal data" | Production states the rule in prose and enforces it by layout (ignored folders, the map's restricted flag). The docs linter rejects ticket-like file names in `docs/` but does not read file content. The pre-publish scan of tracked files and history is manual. The demo makes the rule executable on content, and shows the one property a real scanner needs: it never prints what it finds |
| `tools/run_health_checks.py` | The list in `docs/maintenance.md` (three test suites, `sync_project_config.py`, `check_workspace_map.py`, `check_docs.py`, `case.py validate`) | One run of every check before a session ends | Production has no single wrapper and no single exit code; each command is run on its own. The demo also does not run test suites |
| `tools/run_health_checks.py --pre-commit` | `ocr_eval_projects/scripts/hooks/pre-commit`, installed by `install_git_hooks.sh` | A cheap subset on every commit, with a message that names what is not run | The production hook runs `check_docs.py`, `check_workspace_map.py` and `case.py validate` for two projects. It does not run the mirror check, `sync_project_config.py` or the tests. The demo subset is `workspace-map`, `privacy`, `docs`. The demo only illustrates a hook (see the README); it never installs one |
| `tools/plant.py` | **No production equivalent** | Test a check by breaking the thing it should protect | This page found no tool in the production workspace that injects faults into a copy. Use it for training and for testing your own checks |
| `.workspace-map.json` | `.github/workspace-map.json` | A map entry per folder with status and git flag | Different schema name (`artifact-map-demo/v1` and `ocr-workspace-map/v1`) and different fields |
| `.demo_gitignore` | The workspace `.gitignore` | Ignore contents, re-include the guide and templates | The demo supports `*`, `?`, `!` and a trailing `/` only; real git has more |
| `registry.json` | The profile registry of the project | Records which copy came from which owner, with a hash | The demo records the hash of the copy's owner file; the production registry records bundles and profile ids |

Not in the demo at all: the service repositories and their worktrees (`service_worktree.py`), the case checklist (`case.py`), the dataset version ledger (`dataset_version.py`), and the agent files. They are described in [[6. Git Strategy for Two Kinds of Repositories]] and [[Appendix C: Command Reference]].

## Differences and limits of the demo

- **Tracked means "not matched by `.demo_gitignore`", not "known to git".** The tools never run git. A real hook should use `git ls-files`, and a real map check should ask git, as the production check does.
- **The ignore rules are a subset.** Wildcards inside one path segment, `!` and a trailing `/`. There is no `**` and there are no character classes.
- **Only JSON files are mirrored,** and the folder pairs are fixed in `MIRROR_PAIRS` in `tools/common.py`. Production has two resource folders and the pair list lives in the script.
- **The privacy patterns are examples.** They find UUID-shaped ids, ticket-like ids, 12-digit numbers, long tokens after `key`, `token` or `secret`, and the lines of a local value list. They cannot know whether a value is truly sensitive. They do not scan binary files or git history.
- **The pre-commit subset skips two checks on purpose.** That is the blind spot of [[9. Live Demo: The Artifact Map Demo Repo]]. The production hook has the same blind spot.
- **One gap in the map check.** If an entry of a nested folder, such as `analysis_layer/reports`, is registered, the top-level folder `analysis_layer` counts as registered even when its own entry is deleted. The production check compares exact paths and does not have this gap. See Exercise 3 in [[Appendix F: Demo Repo Exercise]].
- **The age checks use a date you can fix.** The demo pages carry `last_reviewed: 2026-11-20`, so a clean workspace starts to fail the 30-day rule after 2026-12-20 unless you pass `--today 2026-11-26`.
- **One owner per box is a convention in the demo.** The owner strings (`service team`, `project leads`) are labels. Nothing checks that they are real people or teams.

## How to adapt it to your own repo

Start small. The demo tools are a template, not a product.

| Step | What to do | Where |
|---|---|---|
| 1 | Copy `tools/` into your repo. Keep `common.py`, which holds the shared helpers | your repo's tools folder |
| 2 | Write your map: one entry per top-level folder with path, owner, status, git flag and date. Start from the template in [[Appendix A: Templates]] | your `.workspace-map.json` or a similar file |
| 3 | Set your mirror pairs: the original folder and its derived copy | `MIRROR_PAIRS` in `tools/common.py` |
| 4 | Set your project copies: the registry file and its entries (copy, owner, hash) | one `registry.json` per project, found by `check_project_copies.py` |
| 5 | Replace the ignore-file reading with `git ls-files` and `git check-ignore` | `tracked_files` and `IgnoreRules` in `tools/common.py` |
| 6 | Adapt the privacy patterns to your own identifiers. Add your own local list of forbidden values, kept outside git | `RULES` and `TICKET_ALLOWLIST` in `tools/check_privacy.py` |
| 7 | Decide your freshness window and which folders hold pages | `check_docs.py` and `max_age_days` in the map |
| 8 | Run `run_health_checks.py` by hand for a week. Then install the cheap subset as a git hook (the README shows a two-line hook) and run the full check before every push or release | `.git/hooks`, or the hook mechanism of your repo |
| 9 | Plant faults in a copy to test that each check complains. Add a function and a row to `FAULTS` in `tools/plant.py` and a test for every new check | `tools/plant.py`, `tests/` |

Three rules when you adapt it:

1. **Change the check, not the fault.** If a check stops complaining about a planted fault, the check is broken.
2. **Keep the output masked.** A check that prints the secret it found is a second leak.
3. **Keep the full check.** Do not make the hook slower to close the blind spot. Add a second gate that runs before a push or a release.

## Data note

Every value in the demo is invented. Folder names, owners, ids, hashes and documents are synthetic, and the "document values" in `.local/document_values.txt` are made-up vendor names. Do not replace them with real data, and do not paste real output from your own workspace into the demo or into these pages.

---

Related: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix C: Command Reference]] | [[5. One Source of Truth and Drift Checks]]

Back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 1, 2, 3, 5, 6, 7, 9, A1 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
