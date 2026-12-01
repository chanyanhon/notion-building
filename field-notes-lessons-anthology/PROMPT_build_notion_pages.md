# PROMPT: Build the "Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice". The presentation is for a director or manager, product managers and BU liaisons, AI engineers, QA and evaluators, SRE and DevOps engineers, auditors and security reviewers, and new engineers who want the distilled lessons of a series of eleven other presentations without reading all of them. It turns each lesson into a control (a habit, a template, a script, a hook or a review) with a pointer to the page that proves it, gives forty lesson cards by perspective, the cross-package themes and the tensions between packages, a paper workshop on seven decision checklists (all data in the workshop is invented and labelled SIMULATION, and every time estimate is labelled ILLUSTRATIVE), a minimum version a team can adopt tomorrow, a catalogue of sixty lessons, a common-mistakes list and a package index with reading paths. References to other packages are plain text and are NOT links: do not try to link them.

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
Home: Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice
  1. How to Use This Anthology
  2. Core Idea: A Lesson Is a Control You Can Adopt
  3. Lessons for Directors, Managers and Auditors
  4. Lessons for PMs and BU Liaisons
  5. Lessons for AI Engineers
  6. Lessons for QA and Evaluation
  7. Lessons for SRE, DevOps and Security
  8. Cross-Package Themes, Tensions and Case Index
  9. Workshop: Decision Checklists in Practice
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Tool and Command Index
  Appendix D: Lesson Catalogue
  Appendix E: Decision Checklists
  Appendix F: Workshop Exercise Answer Key
  Appendix G: Common Mistakes
  Appendix H: Package Index and Reading Paths
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice |
| 1 | 1. How to Use This Anthology |
| 2 | 2. Core Idea: A Lesson Is a Control You Can Adopt |
| 3 | 3. Lessons for Directors, Managers and Auditors |
| 4 | 4. Lessons for PMs and BU Liaisons |
| 5 | 5. Lessons for AI Engineers |
| 6 | 6. Lessons for QA and Evaluation |
| 7 | 7. Lessons for SRE, DevOps and Security |
| 8 | 8. Cross-Package Themes, Tensions and Case Index |
| 9 | 9. Workshop: Decision Checklists in Practice |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Tool and Command Index |
| A4 | Appendix D: Lesson Catalogue |
| A5 | Appendix E: Decision Checklists |
| A6 | Appendix F: Workshop Exercise Answer Key |
| A7 | Appendix G: Common Mistakes |
| A8 | Appendix H: Package Index and Reading Paths |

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
- Tags (only if properties are supported): `OCR`, `Lessons`, `Anthology`, `Controls`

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
4. Mermaid code blocks exist on pages 2, 6 and 7, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 6 and 7), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice

# Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice

> Home page. Sub-pages are listed in the contents table below.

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
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. How to Use This Anthology

# 1. How to Use This Anthology

Navigation: Previous: [[Home]] | [[Home]] | Next: [[2. Core Idea: A Lesson Is a Control You Can Adopt]]

---

**Time:** 4 minutes.
**Say this:** "Eleven packages is a lot to read. This anthology is the short route: forty lessons, each on one card, each with the control that stops the problem and a pointer to the page that proves it. Pick the chapter for your perspective, read the cards, and take the checklist for the moment that scares you. If a card does not tell you what to do on Monday, it is a bad card and we should fix it."

## What this anthology is

It is a map from lessons to controls. The other packages in this series explain one topic each: repository layout, confidence, extraction levers, config releases, triage, agent harness, models, onboarding, contract changes, the ticket workflow and trustworthy evaluation. Each of them has its own case studies and takeaways. This package reads across them and keeps only the lessons that recur, that have a case or a table row behind them, and that can be turned into something a team can adopt.

What it is not: it is not new research, it does not replace the source pages, and it does not rank packages. A lesson is a claim with a pointer. If you doubt the claim, open the pointer.

## Anatomy of a lesson card

Chapters 3 to 7 hold the forty core lessons as cards of 6 to 10 lines. Every card has the same five fields.

| Field | The question it answers | Rule for writing it |
|---|---|---|
| Lesson | What is the one thing to remember? | One sentence, in plain words |
| Why | What goes wrong if we ignore it? | One or two sentences, tied to a failure the series recorded |
| Control | What do we do, and at which layer? | Names a layer: habit, template, script, hook or review (see page 2) |
| Evidence | Where is the proof? | Package, page and takeaway or section, plus the case letter if there is one |
| Perspective | Who needs it most? | One or more codes from the table below |

Each card has an id, L01 to L60. The first forty ids (L01 to L40) are the core cards in chapters 3 to 7. L41 to L60 appear only in [[Appendix D: Lesson Catalogue]], where all sixty lessons are listed in one table.

## Perspective codes

| Code | Who | Typical question |
|---|---|---|
| D | Director or manager | What do we risk, and what do we decide? |
| P | PM or BU liaison | What do I tell the consumer, and what must I not say? |
| E | AI engineer | Which lever, and how do I prove it? |
| Q | QA or evaluator | Can I trust this number? |
| S | SRE or DevOps | What is deployed, and how do I get back? |
| A | Auditor or security reviewer | What is enforced, and what is only advice? |
| N | New engineer | Where do things live, and what do I check first? |

A card names its main perspective first. Some lessons help several readers; they appear once in the chapter of the main reader, with the others tagged.

## How to cite evidence

The other packages are separate Notion pages, so this package does not link to them. A pointer is plain text:

> Package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaway 2

- A package is named by the part of its Home title before the colon. The full Home titles are listed in the map below and in [[Appendix H: Package Index and Reading Paths]].
- A page is named by its exact title. Several packages share titles such as "10. Minimum Version You Can Adopt Tomorrow", so the package name is always part of the pointer.
- Newer packages end each chapter with a "Key takeaways" list; the pointer says "takeaway n". The two oldest packages (BU Bugfix Workflow and Trustworthy Evaluation) have no such list; the pointer names a section instead.
- A case letter (Case AK) is the same story in every package. Page 8 has the case index for this package.
- An evidence class is used where it matters, with the words from the agent harness package: Repo (a file or script shows it), Test (a test pins it), Note (it rests on a written note), Experience (repeated observation).

Counts on cards and pages that change with time are marked "at the time of writing", or left out.

## How to adopt a lesson in a team

A lesson is adopted when a control exists and someone owns it. Use five steps.

1. Pick one lesson from your chapter, the one whose failure you have seen. Write it as a lesson record (Appendix A).
2. Choose the cheapest layer that can enforce it (page 2). Start with a habit or a template; move to a script when the rule has been broken twice.
3. Name the owner and the place where the control lives (a checklist file, a template, a script, a review step).
4. Run it once on a real change and write down what it caught or missed.
5. Review it after a month: keep it, tighten it, or drop it. Record the decision in the control register (Appendix A).

## The map of the series

| Package (Home title) | The idea in one sentence |
|---|---|
| "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" | Every artifact has one owner, one home and one checker, and private values stay out of tracked files |
| "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" | HIGH and LOW are a routing signal that turns one quality number into review workload and silent risk |
| "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" | Pull the cheapest lever first and measure every document, not the reported one |
| "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" | Every change has a source, a gate and a way back |
| "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" | Collect evidence before you form a theory |
| "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" | Put each rule at the cheapest layer that can enforce it, and label the rest as advice |
| "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing" | A model is a role-fit decision measured on four axes against a measured baseline |
| "Form and Country Onboarding: From First Document to a Frozen Baseline" | Ground truth first, then schema, then levers |
| "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message" | Shape at the boundary, record the decision, say only what is proven |
| "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" | One ticket, one folder, and a repeatable path from report to verified fix |
| "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" | A number needs an identity: data version, ground-truth hash, configuration, repeats and denominator |

The one-sentence ideas are condensed from each package's Home page and its core-idea page title; open the package for the full argument.

## Reading the cards honestly

- A lesson with a case letter has a story behind it. A lesson without one rests on a rule or a table row, which is weaker evidence; the card says so.
- Some controls exist as code in the repository. Some are only habits written in a document. A card names the layer so that you can tell which is which.
- If two packages seem to give opposite advice, page 8 says which reading this anthology uses and why.

## Key takeaways

1. The anthology is a map from lessons to controls with pointers, not new evidence.
2. Every card has five fields: lesson, why, control, evidence, perspective. A card without a control is not finished.
3. Cross-package pointers are plain text: package by the Home title before the colon, page by its exact title.
4. Adopt one lesson at a time: record it, choose the cheapest layer, name an owner, run it once, review it in a month.
5. When two packages disagree, read page 8 before you pick a side.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix A: Templates]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[Home]] | [[Home]] | Next: [[2. Core Idea: A Lesson Is a Control You Can Adopt]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: A Lesson Is a Control You Can Adopt

# 2. Core Idea: A Lesson Is a Control You Can Adopt

Navigation: Previous: [[1. How to Use This Anthology]] | [[Home]] | Next: [[3. Lessons for Directors, Managers and Auditors]]

---

**Time:** 5 minutes.
**Say this:** "A lesson that lives only in a note will be learned again. A lesson is finished when there is a control: a habit someone owns, a template with a blank to fill, a script that refuses, a hook that asks, or a review that looks. Put each lesson at the cheapest of these that can actually enforce it. If none can, write the lesson down and call it advice. Then everyone knows what is a wall and what is a sign."

## The idea

Every package in this series ends the same way: a story, a lesson, and a thing we now do or run. The anthology keeps only lessons that have the third part. A lesson without a control is a good sentence. A lesson with a control that nobody owns is a good sentence with a file next to it.

Two questions turn a lesson into a control.
1. What would have stopped the failure the day it happened?
2. What is the cheapest thing that stops it every time, not only when someone remembers?

## The five layers

The agent harness package describes nine layers for controlling an AI agent. This anthology uses five general layers that fit any team and any lesson. Each layer is a way to make the control happen.

| Layer | What it is | It can enforce | It cannot enforce | Example from the series |
|---|---|---|---|---|
| Habit | A person remembers to do a step | Nothing by itself; it works while people are careful | Anything under time pressure or on a new team member's first day | Re-enter the folder at the start of each terminal command (Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 19) |
| Template | A form or record with blanks that must be filled | That the question is asked and the answer is written down | That the answer is true | The one-page push note that answers which commit, what is there now and how to go back (Package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow") |
| Script | A program that checks or refuses | A defined condition: a copy equals its original, a record is consistent, a promotion scores its cells | Anything the script does not read; a pass speaks only about what it compares | The check on mirrored files (Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker", takeaways 3 and 4) |
| Hook | A script that runs automatically at a moment: before a tool call, at the end of a session, at commit time | An ask or a refusal at that moment without anyone remembering | Actions whose text it does not match; anything when the hook is not installed or fails open | Ask-before rules and the commit-time check (Package "AI Agent Harness Governance", page "5. Hooks, Approvals and Privacy Rules", takeaways 1 to 4) |
| Review | A second person looks, or the owner approves | A judgement that no script can make; a decision that belongs to a person | Anything the person is not shown; a review of a file does not prove what a database holds | A pull request reviews a file, not the state of the shared tables (Package "Config and Release Governance", page "1. Why Config Changes Hurt More Than Code Changes", takeaway 2) |

A sixth state is allowed: advice. When no layer can enforce a rule, write it down and label it advice. The agent harness package says an auditor can work with that, while a claim of full enforcement cannot be checked (page "2. Core Idea: Layers of Control and What Each One Can Enforce", takeaway 5).

## The principle: the cheapest layer that can enforce it

"Cheapest" means the least maintenance, the least judgement and the most certain behaviour. Start at the top of the question list; stop at the first yes.

1. Can the step be made impossible or automatic? Use a hook or a script.
2. Can a record refuse an inconsistent state? Use a script that validates the record.
3. Can the question be put in a form? Use a template.
4. Does the call need a person's judgement? Use a review, and say what the reviewer is shown.
5. None of the above? Use a habit, label it advice, and write down who owns it.

```mermaid
flowchart TD
  L["A lesson from a failure"] --> Q1{"Can a script or hook check it?"}
  Q1 -->|yes| S["Script or hook: refuses or asks"]
  Q1 -->|no| Q2{"Can a template force the question?"}
  Q2 -->|yes| T["Template: blank must be filled"]
  Q2 -->|no| Q3{"Does it need a person's judgement?"}
  Q3 -->|yes| R["Review: say what the reviewer sees"]
  Q3 -->|no| H["Habit: label it advice, name an owner"]
  S --> V["Test the control and name what it misses"]
  T --> V
  R --> V
  H --> V
```

Read the diagram from the top. The earlier a layer acts, the less it needs anyone to remember. The last box matters most: every control misses something, and the useful habit is to write down what.

## Three examples, three layers

| Lesson | Cheapest layer that worked | Why not a lower or higher one |
|---|---|---|
| A regression case scored zero fields, so it could never fail (Case C) | Script: the promotion tool refuses a confirmed field that the form's policy skips | A habit can be skipped; a template cannot see the policy |
| Pushing config from a feature branch changed live behaviour (Case AK) | Template first (three questions answered in writing), then a script or wrapper after a month of doing it by hand | The packages recommend starting with the note and automating later; in our reading (guidance), a hook needs a stable procedure first |
| Which commit, what is there now and how do I go back | Template, then review by the person who runs the production write | Production writes belong to the user, which is a review by design |

The pointers for these rows: Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30; Package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow", takeaways 2 and 5, and page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaways 2 and 4.

## Move up a layer when a rule is broken twice

A habit that is broken once is a reminder. A habit that is broken twice is a missing control. The repository architecture package says the same in its minimum version: add tooling when a rule is broken twice (Package "Repository Architecture and Artifact Management", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3). Moving up has a cost: a script has to be maintained, a hook can fail open, and a review costs a person's time. Move up only as far as the failure justifies.

## What this idea does not give you

- It does not make any layer complete. Every layer has a "cannot enforce" column, and the union of the columns is not empty.
- It does not say which layer the repository uses for a given rule today. Cards name the layer that fits; the source page says what is built.
- It is not a security boundary. A hook that matches text can be bypassed; the harness package says so, and keeps every hook rule in the agent text as well.
- For a small team or a one-off task, a written checklist and one reviewer may be all you need. Do not build a hook for a rule you have not yet broken.

## Key takeaways

1. A lesson is finished when a control exists and someone owns it; otherwise it is advice.
2. The five layers are habit, template, script, hook and review. Each has a "can enforce" and a "cannot enforce".
3. Choose the cheapest layer that can enforce the rule: script or hook, then template, then review, then habit.
4. Move up a layer when a rule is broken twice, and write down what each control misses.
5. If no layer can enforce a rule, label it advice. That is honest and auditable.

---

Related: [[1. How to Use This Anthology]] | [[3. Lessons for Directors, Managers and Auditors]] | [[Appendix A: Templates]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[1. How to Use This Anthology]] | [[Home]] | Next: [[3. Lessons for Directors, Managers and Auditors]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. Lessons for Directors, Managers and Auditors

# 3. Lessons for Directors, Managers and Auditors

Navigation: Previous: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[Home]] | Next: [[4. Lessons for PMs and BU Liaisons]]

---

**Time:** 8 minutes.
**Say this:** "You do not need the scripts. You need to know who owns what, where private values live, what a confidence label means, what a push and a rollback really give you, and which rules are enforced and which are advice. Nine cards. For each one, ask your team the control question, and ask to be shown the control."

## How to use this chapter

Each card has a lesson, why it matters, a control with its layer (habit, template, script, hook or review, see page 2), the evidence in the other packages, and the perspectives it serves. Cards L01 and L02 are also the right start for a new engineer. Pointers are plain text; open the named page to check the claim.

| Id | Lesson in a few words | Control layer | Main reader |
|---|---|---|---|
| L01 | One owner, one home, one checker | template, script | A |
| L02 | Privacy is a property of the layout | template, review | A |
| L03 | HIGH and LOW route work; they are not truth | habit, template | D |
| L04 | Confidence creates two bills | template | D |
| L05 | Three questions before any push | template, review | D |
| L06 | Rollback is manual and was not rehearsed | review | D |
| L07 | Put each rule at the cheapest enforcing layer | template | A |
| L08 | Hooks are guard rails; approval is a label | script, review | A |
| L09 | A model is a role-fit decision on four axes | template | D |

## L01. Give every artifact one owner, one home and one checker

- **Lesson:** Every artifact (a config file, a dataset, a note, a mirror) has an owner, a home and a checker. If one of the three is missing, write it down as a known gap.
- **Why:** Past incidents (a sync overwrite, drift between copies, stale pins, a committed key, test contamination) each came from a missing owner, home or checker.
- **Control (template, script):** An owner table with three columns, where "none yet" is an allowed entry. The checker is a script where one exists; where it does not, the table says "manual".
- **Evidence:** Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker", takeaway 1; page "1. Why a Multi-Component Repo Feels Overwhelming", takeaway 3; page "8. Case Studies: Incidents That Shaped the Layout", Incident 1 (Case BJ, a sync client wrote old files over new ones).
- **Perspective:** A, D, N, E.

## L02. Privacy is a property of the layout

- **Lesson:** An ignored path is a private path. Tracked files hold counts, hashes, field names and identifiers; values stay in ignored folders.
- **Why:** A key once committed to a test configuration reached branch history, and removing it from the latest commit does not remove it from history. "Only a development key" was the excuse.
- **Control (template, review):** A layout rule plus a check with `git check-ignore -v` on the folders that must be private; keys come from environment variables with an example file in the repository. The scan of tracked files and history before a first push is manual today.
- **Evidence:** Package "Repository Architecture and Artifact Management", page "7. Privacy by Layout", takeaways 1, 2, 3 and 5; page "8. Case Studies: Incidents That Shaped the Layout", Incident 3 (Case BG); Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 25 (a Note-class lesson).
- **Perspective:** A, S, N, D.

## L03. HIGH and LOW are a routing signal, not a statement of truth

- **Lesson:** HIGH means "straight through" and LOW means "look at it". Agreement between two readers is not truth, and disagreement is not error.
- **Why:** If a manager reads LOW as "wrong" and HIGH as "right", the review budget and the risk are both misjudged; a correct LOW is the system working.
- **Control (habit, template):** When a number is quoted, ask for the field, the denominator with its count, and the ground truth it was measured against. A LOW is a symptom: read both raw values and the match type before choosing a fix.
- **Evidence:** Package "Confidence and Review Economics", page "1. Why Confidence Is a Business Question", takeaways 1, 4 and 5 (Cases S and A); page "2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee", takeaways 1, 4 and 5; page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 5.
- **Perspective:** D, P, E.

## L04. Confidence turns one quality number into two bills

- **Lesson:** Review hours and silent wrong values are two costs. The repository measures the rows; the business supplies the minutes per row and the cost of one wrong value.
- **Why:** The same accuracy can hide a large change in workload, as the validator upgrade showed (Case W). A threshold chosen without those two inputs is a guess.
- **Control (template):** Write each threshold choice as a decision record with an owner, its parameters and a review date. The page's break-even idea is ILLUSTRATIVE and needs your own two inputs.
- **Evidence:** Package "Confidence and Review Economics", page "5. From Metrics to Review Workload and Risk", takeaways 1, 2 and 5; page "1. Why Confidence Is a Business Question", takeaways 2 and 3 (Case W). Weakest card of the set: it depends on figures only the business has.
- **Perspective:** D, P.

## L05. Answer three questions in writing before any push

- **Lesson:** Which commit, what is there now, and how do I go back.
- **Why:** A feature branch pushed to a shared environment before its code changed live behaviour (Case AK). A pull request reviews a file; it does not prove what the shared tables hold.
- **Control (template, review):** A one-page push note with the three answers; the source is a clean checkout of the merged branch, and production writes are run by the user, with the assistant preparing and verifying read-only.
- **Evidence:** Package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaways 2 to 4; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 2; page "1. Why Config Changes Hurt More Than Code Changes", takeaway 2; Case AK.
- **Perspective:** D, S, A.

## L06. Rollback is manual, and nobody has rehearsed it

- **Lesson:** Rollback means restoring a pinned backup (config) or redeploying the previous image (code), by the user. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist.
- **Why:** We do not know whether a restore removes items the push created, and the time to roll back is unknown until measured. A manager who assumes an undo button will promise what the system cannot do.
- **Control (review):** Name the triggers and the person who decides; plan the manual delete for new forms; rehearse once in UAT, including an item the push creates, before you need it.
- **Evidence:** Package "Config and Release Governance", page "7. Rollback and Its Honest Limits", takeaways 1 to 5; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 5. No case letter.
- **Perspective:** D, S, A.

## L07. Put each rule at the cheapest layer that can enforce it, and label the rest advice

- **Lesson:** A rule has two parts: what it says and what stops a breach. Most teams write only the first.
- **Why:** Instruction text rots like code, and a green check can mean nothing: a regression case scored zero fields (Case C) and a test suite ran against a real service because of an exported login (Case AN).
- **Control (template):** A control register: for each rule, the layer that enforces it, what that layer cannot see, and the label "advice" where nothing enforces it. An auditor can work with that; a claim of full enforcement cannot be checked.
- **Evidence:** Package "AI Agent Harness Governance", page "2. Core Idea: Layers of Control and What Each One Can Enforce", takeaways 3 to 5 (Cases C and AN); page "1. Why Instructions Alone Do Not Make an Agent Follow a Workflow", takeaway 4.
- **Perspective:** A, D, E.

## L08. Hooks are guard rails, and "approved" is a label

- **Lesson:** A hook reads command text and fails open, so every hook rule stays in the agent text as well. The checklist's approval flag is advisory, evidence is optional and the deciding label is self-declared: read the record as an attestation log.
- **Why:** Two replays of one ticket by two model classes both skipped routine steps with the same instructions (Case BA); a text matcher misses other spellings and some tools (Case BH).
- **Control (script, review):** Test the scripts with unit tests and the agent with cold-start replays on a fixed scorecard; for audit, pair the record with instruments that verify (a dataset tool, test results, commit messages). The replay sample is small and ranks nothing.
- **Evidence:** Package "AI Agent Harness Governance", page "5. Hooks, Approvals and Privacy Rules", takeaway 3; page "4. The Checklist as a State Machine", takeaways 4 and 5; page "6. Testing the Harness Itself", takeaways 1 and 2; page "7. Lessons from Running Agents on Real Tickets", lessons 8, 9 and 11 (Cases BA and BH).
- **Perspective:** A, E, D.

## L09. A model is a role-fit decision, measured on four axes

- **Lesson:** Choose a model per role (reader, second reader, box drawer, classifier) and measure accuracy, stability, latency and cost against a baseline that was also measured. Every result is "on these forms, this data, at that time", never a ranking.
- **Why:** Accuracy alone shortlists models that retries, wall time or blank-field habits later rule out; the repository records no cost per document and no production latency.
- **Control (template):** A four-axis scorecard in which a missing axis reads "not recorded", the gates and rollback written before the run, and any estimate labelled ILLUSTRATIVE. One failed gate means a written decision, not a quiet ship.
- **Evidence:** Package "Model, Cost and Latency Playbook", page "2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes", takeaways 1 to 5; page "1. Why Model Choice Becomes Guesswork", takeaways 3 to 5.
- **Perspective:** D, E, P.

## Key takeaways

1. Ask for the owner, the home and the checker of anything that matters; "none yet" is an honest answer.
2. Keep private values out of tracked files by layout, and know that the scan before publishing is manual.
3. Do not read HIGH and LOW as true and false, and do not approve a threshold without the business's two inputs.
4. Before a push, expect three written answers; before a rollback is promised, expect a rehearsal.
5. Ask which of your rules are enforced and which are advice, and ask to see the control register.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[4. Lessons for PMs and BU Liaisons]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[Home]] | Next: [[4. Lessons for PMs and BU Liaisons]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. Lessons for PMs and BU Liaisons

# 4. Lessons for PMs and BU Liaisons

Navigation: Previous: [[3. Lessons for Directors, Managers and Auditors]] | [[Home]] | Next: [[5. Lessons for AI Engineers]]

---

**Time:** 8 minutes.
**Say this:** "You stand between the people who report a problem and the people who fix it. Your job is to ask the right first question, to make sure the choices the consumer will feel are written down with a name next to them, and to say only what the evidence proves. Nine cards. The most useful one to remember: a right value can still be the wrong shape."

## How to use this chapter

Each card has a lesson, why it matters, a control with its layer (habit, template, script, hook or review, see page 2), the evidence in the other packages, and the perspectives it serves. Pointers are plain text. The older packages have no takeaway lists; for them the pointer names a step or a section.

| Id | Lesson in a few words | Control layer | Main reader |
|---|---|---|---|
| L10 | A right value can be the wrong shape for the consumer | habit, template | P |
| L11 | Write two or three options with blast radius first | template | P |
| L12 | Consumer-facing choices belong to the owner | template | P |
| L13 | Say only what the evidence proves | template, review | P |
| L14 | Stored jobs keep their stored shape | habit, template | P |
| L15 | The stored original is the evidence; the reporter's copy is a lead | habit, template | P |
| L16 | "Not identified" is an acceptable entry | template, review | P |
| L17 | Stopping is an outcome | script, template | P |
| L18 | Notes age faster than code | habit, review | P |

## L10. A right value can still be wrong for the consumer

- **Lesson:** "Right against the document" is not the same as "right for the consumer". Before touching a model or a prompt, ask which judge is complaining (the source page names four judges who can call the same output wrong).
- **Why:** A field that holds the correct text can still be rejected because the consumer needs a list, or a field that does not exist on the form was asked for (Cases F and P). Treating those as accuracy bugs wastes a fix cycle.
- **Control (habit, template):** Compare the stored value with the stored original first, then choose the track: accuracy, defect or contract. The contract test is "value right, shape or type wrong for the consumer". When the track is unclear, ask one specific question instead of guessing.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "1. Why Right Values Still Get Rejected", takeaways 1 and 2; page "3. Accuracy, Contract or Defect: Choosing the Track", takeaways 1, 2 and 5 (Cases F and P).
- **Perspective:** P, E, N.

## L11. Write two or three options with blast radius before anyone codes

- **Lesson:** A change that affects the consumer gets two or three written options, each with what it touches, and the rejected option stays in the record with its reason.
- **Why:** A first design put list types inside the pipeline (schema, bundle, confidence code, router map). It was rejected before experiments, and the work restarted at the API boundary (Case EN). The written options made that cheap.
- **Control (template):** An options page in the handoff: option, blast radius, price, who must change what. Doing nothing, a profile post-processing rule and a second field are real options.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "4. Design Options and Blast Radius", takeaways 1, 4 and 5; page "8. Case Studies: Contract and Communication Cases", Case EN.
- **Perspective:** P, E, D.

## L12. Consumer-facing choices are the owner's, and they are recorded with a name

- **Lesson:** Four choices belong to the owner: the empty value, a type change, behaviour for stored jobs and which branch continues. Ask with a recommendation, record who decided, and write a default as a default.
- **Why:** A choice nobody wrote down surprises the consumer later. The recorded label of who decided is only as good as the person recording it.
- **Control (template):** A decision record with a stable key per question, a choice in words and a decider (user, default, BU or owner). Count the four keys by hand: the tool only refuses an empty decision list on the contract track.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "6. Decisions to Record and Who Makes Them", takeaways 1 to 5.
- **Perspective:** P, D, A.

## L13. Say only what the evidence proves

- **Lesson:** Name DEV, UAT and PROD separately, put no document value in a message, call local evidence "local, not production approval", and correct a wrong comment with a new comment.
- **Why:** A release report was once drafted with adjectives and with causes asserted without proof (Case BK). A status is a promise to the person who reads it. Exact match unchanged but a few confidence cells flipping in every repeat was reported as open, not as approved (Case ES).
- **Control (template, review):** Four messages for four readers with fixed structure; counts, run identifiers and dates instead of adjectives; a Jira status moves only after the evidence step.
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "7. The Message Set: Jira, PM, BU, Manager", takeaways 1 to 4; page "1. Why Right Values Still Get Rejected", takeaway 5; Package "BU Bugfix Workflow", page "4. Stopping Repeat Bugs and BU Blame", section "6. Honest status in Jira"; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 28 (Cases BK and ES).
- **Perspective:** P, A, D.

## L14. Stored jobs keep their stored shape

- **Lesson:** "Remove the config key to revert" holds for new jobs only. The shape of a stored job follows the marker stored with it.
- **Why:** An audit comment built from the stored job record once showed text where the result endpoint returns a list (Cases EO and BM). A reader who trusted it could have been misled about the result.
- **Control (habit, template):** Say the revert limit in words in the message; for shape-changing tickets read the result through the API, not from the stored record; correct a wrong comment with a new one. Ask the owner the stored-jobs question (Case EQ).
- **Evidence:** Package "Contract Changes and Stakeholder Communication", page "5. Mechanics: How a List Field Reaches the Consumer", takeaway 3; page "8. Case Studies: Contract and Communication Cases", takeaways 3 and 4 (Cases EQ, EO and BM).
- **Perspective:** P, S, E.

## L15. The stored original is the evidence; the reporter's copy is a lead

- **Lesson:** Fetch the stored original and compare it with what the reporter sent. Capture the trace and the job identifier the day the report arrives.
- **Why:** The wrong job identifier from a reporter (Case H), an edited screenshot (Case AW) and an expired job record (Case AX) each changed what the evidence could show: the stored original decided in Case AW, and in Case AX the record had expired and a rerun on UAT was needed. Expiry has no documented period.
- **Control (habit, template):** An intake note with the job identifier, the environment, the trace saved, and the original's name, size and hash. These values stay in local notes, not in chat or tickets.
- **Evidence:** Package "Observability and Incident Triage", page "1. Why Triage Takes Days When It Should Take Minutes", takeaways 4 and 5; Package "BU Bugfix Workflow", page "3. The Ticket Lifecycle", steps 1 and 2 ("Trace first", "Always download the original document"); Cases H, AW and AX.
- **Perspective:** P, S, N.

## L16. "Not identified" is an acceptable entry; an unproven cause is not

- **Lesson:** When the cause is unknown, write "not identified" and list what was checked. Do not write "flaky", "model drift" or "not our fault" without proof.
- **Why:** A closed ticket failed again with the same image, configuration and input and the cause was never found (Case AO). A guess would have hidden the open question.
- **Control (template, review):** A report template with a line for the bucket and its evidence, where "unknown" is allowed beside the list of checks; words such as "flaky" are banned without proof. Keep the parity proof.
- **Evidence:** Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", takeaway 5 (Case AO); Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory", takeaway 5, and page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3; Package "Contract Changes and Stakeholder Communication", page "8. Case Studies: Contract and Communication Cases", takeaway 5; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 28.
- **Perspective:** P, A, D.

## L17. Stopping is an outcome

- **Lesson:** A negative result, written with its numbers and sent to the owner, is a finished piece of work. "Ship nothing" can be right.
- **Why:** Handwriting that no single-field change could beat the human baseline was stopped by decision (Case D). A value that did not reproduce on the current build shipped nothing (Case E). A prepared fix for a misread year shipped nothing when a newer model removed the problem (Case L).
- **Control (script, template):** Stop by rule. The onboarding package reads the rule from the code: the newest exact accuracy strictly above 95 percent, or at least 4 records where the last three each gain strictly under 2 points (a negative delta counts as low) and come from three different approach categories. A stop that depends on the reading needs a written reason. The escalation loop has a separate limit of at most 3 rounds; do not confuse the two.
- **Evidence:** Package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule"; Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 5, page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 5, and page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 5; Package "BU Bugfix Workflow", page "4. Stopping Repeat Bugs and BU Blame", section "Negative results are results"; Cases D, E and L.
- **Perspective:** E, D, P, N.

## L18. Notes age faster than code

- **Lesson:** When a note and the code disagree, the code wins and the note gets fixed. Treat any note that names a "current" model or state as a lead.
- **Why:** Memory notes sit outside the repository checks: they are not versioned with the code, linted or reviewed, and one held a credential that the lessons file says it does not record (Case BQ). Notes disagreed with the code, and the code was right (Case AT).
- **Control (habit, review):** Before relying on an earlier ticket's note or a status page, re-read the current config or code; triage notes into reviewed docs and purge the source. This card leans on Note-class evidence (it rests on written notes), as defined on page 7 of the harness package.
- **Evidence:** Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 23 and 24; Package "Model, Cost and Latency Playbook", page "3. The Model Roles in the Pipeline", takeaway 5; Cases AT and BQ.
- **Perspective:** P, N, A, E, S.

## Key takeaways

1. Ask which judge is complaining before you ask for a fix; the document and the consumer can disagree.
2. Consumer-facing choices get written options, a recorded decision and a name; a default is labelled a default.
3. Every message says DEV, UAT and PROD separately, contains no values and claims no approval it does not have.
4. Capture the job and the stored original the day the report arrives; "not identified" beats a guess.
5. A stopped ticket with its numbers and a note for the owner is finished work.

---

Related: [[3. Lessons for Directors, Managers and Auditors]] | [[5. Lessons for AI Engineers]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[3. Lessons for Directors, Managers and Auditors]] | [[Home]] | Next: [[5. Lessons for AI Engineers]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Lessons for AI Engineers

# 5. Lessons for AI Engineers

Navigation: Previous: [[4. Lessons for PMs and BU Liaisons]] | [[Home]] | Next: [[6. Lessons for QA and Evaluation]]

---

**Time:** 8 minutes.
**Say this:** "Most tuning goes wrong in the same few ways: the wrong lever for the symptom, a pass on one document that hides damage on others, a baseline nobody measured twice, a parameter that was never in effect, and a failure that made no noise. Nine cards, each with the control that stops it. Use them as a pre-flight check for the next prompt edit or model swap, and take the checklists in Appendix E for the full version."

## How to use this chapter

Each card has a lesson, why it matters, a control with its layer (habit, template, script, hook or review, see page 2), the evidence in the other packages, and the perspectives it serves. For the moments that matter most, Appendix E holds checklists for a prompt change and a model change that use these cards.

| Id | Lesson in a few words | Control layer | Main reader |
|---|---|---|---|
| L19 | Cheapest lever first; cheapest is not fastest to type | habit, template | E |
| L20 | A symptom has an owning layer | template | E |
| L21 | Put the plan in a checklist a script validates | script, template | E |
| L22 | A wrong label can leak into configuration | review | E |
| L23 | A pass on the reported document proves nothing about the rest | script, review | E |
| L24 | Measure the noise before you believe a difference | template | E |
| L25 | Spend runs in stages | template | E |
| L26 | Count silent empty output and gate it at zero | script | E |
| L27 | Assert that the primary lane produced fields | script | E |

## L19. Pull the cheapest lever first, and know that "cheapest" is not "fastest to type"

- **Lesson:** The levers, ordered by cost, blast radius and reversibility, are: hint, rule, crop, second lane, model, code. A hint on a shared prompt is cheap to write and wide in effect.
- **Why:** A hint rewrite on a whole-page prompt moves every field and is the least repeatable lever; in one handwritten-digit case it produced a net loss that the owner accepted in writing (Case U). If the right answer can be computed from another field, a rule is cheaper than a hint.
- **Control (habit, template):** Write the lever ladder at the top of the plan (see the ladder on Extraction Pipeline Patterns page 2) and name the lever you chose and why you skipped cheaper ones. In our reading, hint and rule are the two cheapest, and a rule comes first when the answer can be computed from the output.
- **Evidence:** Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaways 1 and 2, and page "6. Post-Processing Rules: The Deterministic Lever", takeaway 3; Package "BU Bugfix Workflow", page "3. The Ticket Lifecycle", step 5 ("Cheapest lever first"); Case U.
- **Perspective:** E, D.

## L20. A symptom has an owning layer; a lever in the wrong layer does nothing or does damage

- **Lesson:** Ask which layer drops or changes the value before choosing a lever: the merge, the crop, the model and a rule have different owners. Empty values that cluster on one layout are the signature of a crop-edge problem.
- **Why:** A crop band that missed the table on one layout variant needed a config change, not a prompt (Case G). A boundary tuned on one layout failed on another (Case Z). A crop ran, the second lane was null and the merge kept the wrong first-lane value (Case AE). A fixed-ratio crop failed on a different page shape (Case AH).
- **Control (template):** Use the symptom table before touching anything. For a crop symptom, change the one edge that misses, then render and check every layout; do not widen every crop. Page 8 says how this fits the pages that advise widening an overlap.
- **Evidence:** Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 3, page "4. Regions, Crops and Resolution", takeaways 1, 3 and 5, and page "8. Case Studies: Levers That Worked, Failed or Shipped Nothing", takeaway 1; Package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 2; Cases G, Z, AE and AH.
- **Perspective:** E, S, Q.

## L21. Instructions alone are advice; put the plan in a checklist that a script validates

- **Lesson:** Plain-language workflow files did not make agents follow the workflow. The plan lives in a record that a script prints and validates, and each boring step has a name so that a skip needs a written reason.
- **Why:** Two model classes replaying one ticket with the same instructions both skipped routine steps (Case BA); a login expired, the trace never ran and no reason was recorded (Case BD). The sample is small, but the direction was enough to change the design.
- **Control (script, template):** A checklist file with about thirty named steps (at the time of writing) printed by a `next` command; the validator refuses runs before a plan, skips without a reason and closing with steps pending. Treat the record as an attestation log, not proof.
- **Evidence:** Package "AI Agent Harness Governance", page "1. Why Instructions Alone Do Not Make an Agent Follow a Workflow", takeaways 1 and 2, page "4. The Checklist as a State Machine", takeaways 1 to 3, and page "7. Lessons from Running Agents on Real Tickets", lessons 1 to 3; Cases BA and BD.
- **Perspective:** E, A, N.

## L22. A wrong label can leak into configuration and create the problem it measures

- **Lesson:** A rule copied from the ground truth can make every document LOW. A post-processing rule cannot see the image: it fixes form, constants, exclusivity and defaults, never a misread character.
- **Why:** A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured (Case A). The pin was a copy of the label, so a search of the rules for that label finds it.
- **Control (review):** After each rule, check the whole set and the blank documents, and search profiles and rules for a copy of any label you doubt. A reviewer asks "where did this constant come from?"
- **Evidence:** Package "Extraction Pipeline Patterns", page "6. Post-Processing Rules: The Deterministic Lever", takeaways 1, 4 and 5; Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (the first of the three, Case A); Package "Confidence and Review Economics", page "1. Why Confidence Is a Business Question", takeaway 4.
- **Perspective:** E, Q.

## L23. A pass on the reported document proves nothing about the others

- **Lesson:** Fixing the reported document is a hypothesis. The proof is every other document staying the same or better, with each regression named.
- **Why:** A fix passed the reported document but made other release documents worse (Case B). One aggregate gain hid a printed-layout regression that the owner accepted in writing (Case AG).
- **Control (script, review):** Run the release set after every lever, and list every document whose target field got worse before writing a verdict; an accepted regression is a recorded decision with its numbers. A ticket's own test does not protect a release.
- **Evidence:** Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 1, and page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; Package "Config and Release Governance", page "1. Why Config Changes Hurt More Than Code Changes", takeaway 4; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 29; Cases B and AG.
- **Perspective:** E, Q, P, D.

## L24. Measure the noise before you believe a difference

- **Lesson:** Take at least three baseline repeats, read the spread, and judge a candidate against the worst baseline run. Run an A/A control before you believe a prompt edit.
- **Why:** In an A/A control, rewording an unrelated row moved the HIGH-wrong count (Case AB). Stability differences between models can be larger than most accuracy gaps.
- **Control (template):** A run plan with the baseline repeats, the A/A control, the spread and the comparison rule written before the runs. The repository documents spreads but no universal threshold.
- **Evidence:** Package "Confidence and Review Economics", page "7. Changing Confidence Safely", takeaways 2 and 3; Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 4; Package "Extraction Pipeline Patterns", page "5. Prompts and Hints: What Works and What Does Not", takeaway 3; Case AB.
- **Perspective:** E, Q.

## L25. Spend runs in stages

- **Lesson:** Run one baseline and one candidate first, audit them, and only then run three and three. A candidate that fails the first pass is a recorded negative result, not a reason to spend the other repeats.
- **Why:** Repeats cost model calls and time. The cited package states the 1 + 1, then 3 + 3 staging as its rule (page 7, takeaway 3). Its own validator case (Case W) compared one baseline run with three candidate runs and says so as a limit.
- **Control (template):** The plan names the stages and the stop condition at each; compare arms back to back in one session.
- **Evidence:** Package "Confidence and Review Economics", page "7. Changing Confidence Safely", takeaway 3; Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaways 1 and 2; Package "BU Bugfix Workflow", page "3. The Ticket Lifecycle", step 6 ("A/B on a frozen dataset, with gates"); Package "Extraction Pipeline Patterns", page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 4 (drift means you compare only within one session).
- **Perspective:** E, Q, D.

## L26. Count silent empty output, and gate it at zero

- **Lesson:** A swallowed failure looks like a reading error or a bad model. Count missing validator output and put it in the gates.
- **Why:** A validator returned null for all fields because the reasoning output was truncated and the error was silent (Case Y). On current code a truncated reasoning answer raises, is not retried and leaves an empty segment, so the count is the only trace.
- **Control (script):** A gate that fails when missing output is above zero; set reasoning effort explicitly rather than relying on a default.
- **Evidence:** Package "Confidence and Review Economics", page "8. Case Studies: Numbers That Moved", takeaway 3; Package "Model, Cost and Latency Playbook", page "4. How Reasoning Models Are Called: Effort, Budgets and Routing", takeaway 3; Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 3; Case Y.
- **Perspective:** E, S, Q.

## L27. A pipeline that degrades without an error makes a failed arm look like a bad model

- **Lesson:** Record the number of primary fields per document and require a minimum, so that a lane that failed silently cannot be covered by the other lane.
- **Why:** A proxy payload guard made primary extraction fail silently; the second lane covered, and the arm looked like a model failure (Case CQ). The arm's "bad model" verdict would have been wrong.
- **Control (script):** An assertion in the harness that the primary lane produced fields for each document, with the count in the run record; read the call events before any measurement counts.
- **Evidence:** Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 3, page "1. Why Model Choice Becomes Guesswork", takeaway 2, and page "8. Case Studies: Model Changes That Paid Off, Failed or Surprised", Case CQ.
- **Perspective:** E, Q, S.

## Key takeaways

1. Match the lever to the owning layer of the symptom, and prefer a rule over a hint when the answer can be computed.
2. Accept a lever only on every document, with each regression named and any accepted one written down.
3. Measure noise first (three baseline repeats, an A/A control), then spend runs in stages against the worst baseline run.
4. Put the plan in a record a script validates, and give each boring step a name so that a skip needs a reason.
5. Count what silently disappears: empty validator output and a failed primary lane look like a model problem when they are not.

---

Related: [[4. Lessons for PMs and BU Liaisons]] | [[6. Lessons for QA and Evaluation]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[4. Lessons for PMs and BU Liaisons]] | [[Home]] | Next: [[6. Lessons for QA and Evaluation]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Lessons for QA and Evaluation

# 6. Lessons for QA and Evaluation

Navigation: Previous: [[5. Lessons for AI Engineers]] | [[Home]] | Next: [[7. Lessons for SRE, DevOps and Security]]

---

**Time:** 5 minutes.
**Say this:** "If you evaluate, your job is to say whether a number can be trusted. Six lessons do most of the work: a number carries its identity, ground truth is versioned and never labelled by the system, a regression test must score something, every rate shows its denominator, the harness must feed the model what production feeds it, and the newest dataset version comes from a chain, never from memory. Each one is a control you can start tomorrow, and each one has a case behind it."

## Who this chapter is for

Main reader: QA and evaluators (perspective Q). Secondary readers: directors and auditors who must decide whether to believe a number, and AI engineers who read the experiment results. The cards follow the five-field format of [[1. How to Use This Anthology]]. Cards L28 to L33 are in this chapter; L34 to L40 are in [[7. Lessons for SRE, DevOps and Security]].

Two evaluation habits that also concern engineers (compare with the worst baseline run, name every document that got worse) are lessons L23 and L24 in [[5. Lessons for AI Engineers]].

## The six cards at a glance

| Id | Lesson in one line | Control layer | Case |
|---|---|---|---|
| L28 | A number carries its identity or it is "unverified" | template, script | none |
| L29 | Ground truth is versioned and frozen; the system never labels itself | script, review | DN, R |
| L30 | A regression test that scores zero fields can never fail | script, habit | C |
| L31 | Every rate shows its denominator and its count | template, habit | DQ, W |
| L32 | The harness input must equal the production input | habit, script | AU |
| L33 | The newest dataset version is a lookup in the chain, not a memory | script, template | AP, BI, DP |

## L28. A number needs an identity

- **Lesson.** An accuracy figure is not evidence until it names its dataset version, ground-truth hash, configuration, repeats and metric with its denominator; otherwise write "unverified".
- **Why.** Two runs differ in many inputs. In the demo of the cited package (SIMULATION) the same predictions score 0.77 on one ground-truth version and 0.9667 on the next, because one title was wrong on every row; without the hash nobody could tell.
- **Control (template, then script).** Write the identity line next to every number (a run record). The first thing to automate is to store the ground-truth hash with every run and to refuse to compare runs whose hashes differ.
- **Evidence.** Package "Trustworthy Evaluation", page "2. Core Idea: A Number Needs an Identity" (identity table); page "9. Minimum Version You Can Adopt Tomorrow", rule 1 and the list "What to automate first".
- **Perspective.** Q (main); D, A.

## L29. Ground truth is versioned; the system never labels itself

- **Lesson.** A frozen ground-truth version is never edited (fix forward with a child version), and the system's own output never becomes ground truth.
- **Why.** If ground truth can change silently, every past number is unverifiable. A ground truth written from the documents by a reviewer is a model of the document: in one form the few mismatches were its own errors (Case DN, from an older note). When frozen and reviewed truth disagree on one document, the owner's truth is recorded and the frozen file stays untouched (Case R).
- **Control (script, review).** A tool rebuilds the file from the parent plus change records with an exact cell count per change; a version can freeze only when every change is confirmed by the business or by an owner rule, never by the pipeline's own answer. Then reopen the source image for every mismatch before deciding which side is wrong.
- **Evidence.** Package "Trustworthy Evaluation", page "4. Ground Truth Governance" (rules the code enforces, key takeaways) and page "9. Minimum Version You Can Adopt Tomorrow", rules 2 and 3; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", Case DN (the page notes it comes from an older note and is not re-verified); the repository lessons file, section on reporting and evaluation semantics (pseudo ground truth needs the same visual check). Case R is in the one-line stories of "7. Case Studies: Three Numbers That Lied" of the same Trustworthy Evaluation package.
- **Perspective.** Q (main); A, E.

## L30. A regression test that scores zero fields can never fail

- **Lesson.** After every promotion of a reported case, the number of scored cells must equal the number of confirmed cells.
- **Why.** In Case C the form's evaluation policy skipped the two fields the business had confirmed, so the case passed on the broken build and on the fix while scoring zero fields. It could never fail, so it protected nobody.
- **Control (script, habit).** The promotion tool refuses a confirmed field that the policy skips; the release procedure checks the number of fields evaluated; and the reviewer reads the scored count in every pass. A regression test needs its own regression test: it must show a miss on the old build.
- **Evidence.** Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (the third case) and page "9. Minimum Version You Can Adopt Tomorrow", rule 7; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30 (evidence class Test); package "Config and Release Governance", page "5. The Release Workflow: Gates from Scope to Close". Case C.
- **Perspective.** Q (main); A, E.

## L31. Every rate shows its denominator and its count

- **Lesson.** State the denominator every time; a rate on a zero denominator is "not defined", and missing ground truth is "unavailable", never zero.
- **Why.** Escaped HIGH-wrong over all rows and over HIGH rows are different numbers. On a small set one document moves a percentage a lot: with 12 marked documents one document is 8 points. In Case W the false-alarm share of the review queue fell from about 70 to about 10 percent while HIGH precision stayed flat, a result that accuracy alone could not show.
- **Control (template, habit).** Keep one metric dictionary with the denominator beside each definition, put the set size next to every percentage, and compute the LOW rate per form-field pair with the LOW count shown. Small strata (Case DQ) make gates coarse: say so.
- **Evidence.** Package "Trustworthy Evaluation", page "5. Metrics and Denominators"; package "Confidence and Review Economics", page "4. The Four Outcomes and the Metrics That Describe Them", takeaways 2, 3, 4 and 5; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", takeaway 5.
- **Perspective.** Q (main); D, P.

## L32. The harness input must equal the production input

- **Lesson.** Before a score from the evaluation harness is believed, compare what the harness fed the model with what production feeds it.
- **Why.** In Case AU a small mark was read as null in the harness and correctly in production. The harness wrapped images as 72-dpi PDF and production passes the raw uploaded bytes, so the harness rendered pages about 1.33 times larger. Scores did not transfer.
- **Control (habit, then code).** Compare the page-size line in both traces first; then fix the harness to send the original bytes at the production page size. List "harness parity" as an audit line when a form is onboarded.
- **Evidence.** Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Case AU; package "Form and Country Onboarding", page "5. Auditing for Hardcodings" (the harness-parity row and the Case AU note); package "Model, Cost and Latency Playbook", pages "5. Evaluating a Model Change" and "7. Latency, Concurrency and the Execution Contract" (rows on image bytes); the repository lessons file, section on the evaluation harness and image input.
- **Perspective.** Q (main); E, S.

## L33. The newest dataset version is a lookup, not a memory

- **Lesson.** Ask the version chain which dataset is newest; never choose it by folder name, date, sort order or recollection, and pin it in the plan with its hash.
- **Why.** After a new frozen version, pins and constants named the older set for weeks (Case DP). A release copy of the ground truth lacked later fields, so correct output scored wrong (Case AP). A swapped pin format blinded the check that should have caught it (Case BI).
- **Control (script, template).** List the chain with the dataset-version tool and run the newer-frozen check before a plan is accepted; record `<dataset>:<version>` and the hash in the plan; after each new frozen version search for the old name. A pinned older version needs a recorded decision.
- **Evidence.** Package "Trustworthy Evaluation", page "3. The Data Layers" (newest version rules); package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 6 and 7; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", Case DP; package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AP; the repository lessons file, section on which dataset version is the newest.
- **Perspective.** Q (main); E, A.

## How the six fit together

```mermaid
flowchart LR
  A["L33 Pick the dataset from the chain"] --> B["L29 Ground truth frozen, confirmed by business"]
  B --> C["L32 Harness input equals production input"]
  C --> D["L28 Run record with identity"]
  D --> E["L31 Rates with denominator and count"]
  E --> F["L30 Regression pack scores what it confirms"]
```

Read it from left to right when you prepare an evaluation, and from right to left when a number surprises you: did the pack score anything, which denominator is this, what is the identity, did the harness differ, is the truth confirmed, was this the newest set.

## What to ask in your next review

| Question | Lesson |
|---|---|
| Which ground-truth version and hash is this? | L28, L33 |
| Who confirmed the expected value: the business, an owner rule, or the system? | L29 |
| How many cells did the regression pack score? | L30 |
| Over which denominator, and how many rows? | L31 |
| Did the harness feed the model what production feeds it? | L32 |

## Key takeaways

1. A number without its identity is "unverified"; store the ground-truth hash with every run and refuse to compare different hashes.
2. Ground truth is versioned, frozen versions are fixed forward, and the system's own output is a probe, not truth.
3. A pass must score what it claims to protect: scored cells equal confirmed cells.
4. Put the denominator and the count next to every rate; small sets need the set size.
5. Harness parity and dataset pins are lookups and comparisons, not memories.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[7. Lessons for SRE, DevOps and Security]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix D: Lesson Catalogue]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[5. Lessons for AI Engineers]] | [[Home]] | Next: [[7. Lessons for SRE, DevOps and Security]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Lessons for SRE, DevOps and Security

# 7. Lessons for SRE, DevOps and Security

Navigation: Previous: [[6. Lessons for QA and Evaluation]] | [[Home]] | Next: [[8. Cross-Package Themes, Tensions and Case Index]]

---

**Time:** 5 minutes.
**Say this:** "If you run what we ship, you need seven controls. Before a push: test the real path, push both config stores, and keep proof that is a diff and a real job (the three questions are in chapter 3). After it: know which model and which build actually ran. When something fails: four artifacts before any theory, and a latency number only with its setup. And always: a key that was committed once leaves a lesson, never a value. All seven are cheap, and most are a habit plus a one-page note."

## Who this chapter is for

Main readers: SRE, DevOps and security reviewers (perspectives S and A). Secondary readers: engineers who push config, directors who approve a release, and new engineers who join an on-call rota. Cards L34 to L40 use the five-field format of [[1. How to Use This Anthology]]. Cards L28 to L33 are in [[6. Lessons for QA and Evaluation]]. The three questions before a push (which commit, what is there now, how do I go back) are lesson L05 in [[3. Lessons for Directors, Managers and Auditors]]; the cards here cover the rest of the release path.

## The seven cards at a glance

| Id | Lesson in one line | Control layer | Case |
|---|---|---|---|
| L34 | Test the real path: local files and a clean shell hide what the database and the real login do | habit, script | AL, AN |
| L35 | A form needs both config stores and a real job before it is called deployed | template, habit | AJ |
| L36 | The proof of a push is a diff and a job, not printed success | habit, script | AK, AJ |
| L37 | A deployed version is not proof of what ran: check the served model and both builds | script, habit | Q, AS |
| L38 | Collect four artifacts before any theory | template, script | Q, AU, AO |
| L39 | A latency number is meaningful only with its setup | template, code | CS |
| L40 | A committed key leaves a lesson, never a value | habit, review | BG |

```mermaid
flowchart LR
  A["Before a push: L05 and L35"] --> B["During the push: L36"]
  B --> C["After the push: L37"]
  C --> D["When it fails: L38, L39"]
  E["Always: L34, L40"] -.-> A
  E -.-> D
```

## L34. Test the real path

- **Lesson.** Numbers, logins and deploy order behave differently on the real database and the real environment than in local files, so test on the real path and run test suites in a clean shell.
- **Why.** In Case AL a post-processing rule crashed only when the profile came from the database, which returns numbers as decimals; local files and hand-built test data hold plain numbers, so every test passed. In Case AN a full test suite run with an exported cloud profile reached the real service and failed only in that shell.
- **Control (habit, script).** Run the local smoke against the database copy at least once before a new form is called tested, and test with a decimal-bearing fake. Unset the cloud login in shells that run tests and set it inline for the commands that need it. At the time of writing the read code of both stores converts decimals; the lessons file still tells the older story, so read the code before you quote it.
- **Evidence.** Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", takeaway 3 and Case AL; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 4; package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 7; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 22. Cases AL, AN.
- **Perspective.** S (main); E, Q.

## L35. A form needs both config stores and a real job

- **Lesson.** The running service reads the database copies of the profile and of the feature config; a form is deployed only when both are pushed and a real job has run.
- **Why.** In Case AJ a new form was pushed with the profile script only. The profile loaded, the first real job failed with a missing feature config, and the form had been reported as ready before any job ran.
- **Control (template, habit).** A checklist line "both scripts run, both read back" and a rule to deploy code first and config second, from a clean checkout of the merged branch. The profile script now prints a reminder, which is a small script control on top of the habit.
- **Evidence.** Package "Config and Release Governance", page "3. The Config Layers and What Each One Needs", takeaways 2 to 4; page "8. Case Studies: Surprises We Met on the Way to Production", Case AJ; the repository lessons file, section on the config push and rollback.
- **Perspective.** S (main); E, N.

## L36. The proof of a push is a diff and a job

- **Lesson.** Take a backup immediately before and after the push; the diff of the two plus a real job on that environment is the proof, and printed success is not.
- **Why.** The init scripts are upserts without backup, read-back, branch check, environment argument or real version; the login and the checkout are the only guards. They have no lock and no atomicity, and a hand edit is not detected. Case AK shows the cost: a feature branch was pushed before its code was live, and a backup before and a diff after would have exposed the changed flag.
- **Control (habit, then script).** Do the backup, dry run and read-back by hand for a month, then wrap them in a script. Push from a clean checkout of the merged branch, one ticket at a time, both stores. In Case AK a feature branch had been pushed before its code was live; a backup immediately before and a diff after would have shown the changed flag.
- **Evidence.** Package "Config and Release Governance", page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back", takeaways 1 to 5; page "10. Minimum Version You Can Adopt Tomorrow", takeaways 3 and 5; page "8. Case Studies: Surprises We Met on the Way to Production", Case AK. Cases AK, AJ.
- **Perspective.** S (main); A.

## L37. A deployed version is not proof of what ran

- **Lesson.** A deployed config version is a permit, not a proof: read the served model from the logs and record the API build and the worker build before you blame code or config.
- **Why.** In Case Q a model change on another service was read once per warm container, so the arm never ran the new model and the differences between arms were as large as the differences between repeats. In Case AS the schema showed a field while the stored data held null, because the API and the worker were separate releases and nothing forces the same image on both.
- **Control (script, habit).** Force cold starts, then run the read-only model check; only a confirmed verdict makes an arm count (the check exits 0 only for the confirmed verdict). Record "code deployed (API and worker)" as a gate and compare both builds.
- **Evidence.** Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Cases Q and AS; package "Model, Cost and Latency Playbook", page "8. Case Studies: Model Changes That Paid Off, Failed or Surprised", takeaway 1 and Case Q; package "Form and Country Onboarding", page "7. A Second Country and Classification: What Changes", takeaway 3; package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AS.
- **Perspective.** S (main); E, Q.

## L38. Collect four artifacts before any theory

- **Lesson.** Before you theorise, collect the trace of one job, the original file with its hash, the deployed config snapshot and the stored result; "the model" is the tempting wrong first theory.
- **Why.** In Cases Q, AU and AO the first theory was the model and the evidence pointed to the arm, the input or an open question. In Case AO the evidence-based answer was "unknown", with a list of what was proven identical.
- **Control (template, script).** A one-page triage note with the four artifacts and the bucket. The workspace has read-only tools for the trace and for the config snapshot; use them, and keep stored values out of notes and chat. If the full method is too much, keep the job id and the hash of the original: they cannot be rebuilt later.
- **Evidence.** Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory", takeaways 1 and 5; page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 2; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 5. Cases Q, AU, AO.
- **Perspective.** S (main); E, N.

## L39. A latency number is meaningful only with its setup

- **Lesson.** Report a latency with its sample size, method, window and execution contract; a missing contract means "not comparable", never "equal".
- **Why.** A p95 on 5 documents is the maximum (nearest-rank), queueing raises the p95 without slowing any call, and concurrency above one measures load rather than a baseline. In Case CS a harness concurrency of 6 hung a focused-crop profile; the owner's cap is 3.
- **Control (template, code).** Write the contract (concurrency, timeout, retries, route) next to every latency figure; the code separates a missing value (unavailable) from a different one (not comparable) and checks missing first. Every latency in the repository is harness-only; production percentiles are not recorded there.
- **Evidence.** Package "Observability and Incident Triage", page "7. Latency and the Execution Contract", takeaways 2 to 5; package "Model, Cost and Latency Playbook", page "7. Latency, Concurrency and the Execution Contract", takeaways 3 to 5 and the row on harness concurrency above 3.
- **Perspective.** S (main); D, E.

## L40. A committed key leaves a lesson, never a value

- **Lesson.** When a key has been committed, record the lesson and the procedure, not the value; keep keys in environment variables.
- **Why.** In Case BG a real development gateway key was found in a test configuration in a service repository's history. It was tracked as a "quick reference" for all environments, it was assumed low risk because it was for development, and no hook caught secrets. The cost was a rotation and notification checklist.
- **Control (habit, review).** Keys come from environment variables; the tracked configuration holds nulls; a committed example file documents the variable names; reviewers flag any key, password or token in configuration. The rotation checklist: revoke, update local environment files, tell the team, check build-pipeline secrets, flag the repository to secret scanners. No scanner is installed at the time of writing, so this stays a manual control. Memory notes sit outside repository checks and can still hold a credential (Case BQ).
- **Evidence.** Package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 3; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 23 and 25; the repository lessons file, section on security and secrets (an optional secret-scanner hook is listed there as hardening). Cases BG, BQ.
- **Perspective.** A (main); S.

## What to ask in your next review

| Question | Lesson |
|---|---|
| Did we test on the real database and in a clean shell? | L34 |
| Are both stores pushed, and did a real job run? | L35, L36 |
| Which model and which API and worker builds served this? | L37 |
| Do we have the four artifacts, or only a theory? | L38 |
| Under which contract was this latency measured? | L39 |
| Where do keys live, and who rotates them? | L40 |

## Key takeaways

1. Test the real path: the database, the real login and a clean shell behave differently from local files.
2. A form needs both stores and a real job; printed success is not evidence.
3. A deployed version does not prove the served model or the build: check logs and record the API and worker builds.
4. Collect the trace, the original with its hash, the config snapshot and the stored result before any theory; "unknown" with a list of checks is a valid answer.
5. Latency needs its contract, and a key committed once teaches a lesson without ever recording the value.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[6. Lessons for QA and Evaluation]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix C: Tool and Command Index]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[6. Lessons for QA and Evaluation]] | [[Home]] | Next: [[8. Cross-Package Themes, Tensions and Case Index]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Cross-Package Themes, Tensions and Case Index

# 8. Cross-Package Themes, Tensions and Case Index

Navigation: Previous: [[7. Lessons for SRE, DevOps and Security]] | [[Home]] | Next: [[9. Workshop: Decision Checklists in Practice]]

---

**Time:** 8 minutes.
**Say this:** "Read across the packages and the same fourteen ideas keep coming back, written in different words. Where two packages seem to say opposite things, this page says which reading we use and why. It also says what the repository lessons file knows that no package has covered yet, and ends with the index of every case letter used in this anthology."

## Fourteen themes that recur across packages

Pointers are plain text: the package is named by the part of its Home title before the colon. Cases are in brackets.

| # | Theme | Where it shows |
|---|---|---|
| T1 | One owner, one home, one checker per artifact | Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker"; package "AI Agent Harness Governance", page "3. The Agent Design: One Agent per Audited Workflow"; package "Trustworthy Evaluation", page "4. Ground Truth Governance" |
| T2 | Measure every document, not the reported one | Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied"; package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 4 (Case B, Case AG) |
| T3 | Evidence before theory | Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory"; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", takeaway 2; package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 1 |
| T4 | Say only what is proven | Package "Contract Changes and Stakeholder Communication", page "2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven", takeaway 4; package "Config and Release Governance", page "5. The Release Workflow: Gates from Scope to Close", takeaway 5; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 28 (Case BK) |
| T5 | Put each rule at the cheapest layer that can enforce it | Package "AI Agent Harness Governance", page "2. Core Idea: Layers of Control and What Each One Can Enforce", takeaway 3; package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document"; package "Contract Changes and Stakeholder Communication", page "2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven", takeaway 1 |
| T6 | Notes age faster than code | Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AT; package "Model, Cost and Latency Playbook", page "3. The Model Roles in the Pipeline", takeaway 5; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 24 |
| T7 | Check what actually ran, not what was set | Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Cases Q and AS; package "Model, Cost and Latency Playbook", page "8. Case Studies: Model Changes That Paid Off, Failed or Surprised", takeaway 1; package "Form and Country Onboarding", page "7. A Second Country and Classification: What Changes", takeaway 3 |
| T8 | A pass can be empty or meaningless | Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (Case C); package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30; package "Form and Country Onboarding", page "2. Core Idea: Ground Truth First, Then Schema, Then Levers", takeaway 5 |
| T9 | Name the stop and write the negative result | Package "Extraction Pipeline Patterns", page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 5; package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule"; package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 2 |
| T10 | Decisions belong to the owner and are recorded with a decider | Package "Contract Changes and Stakeholder Communication", page "6. Decisions to Record and Who Makes Them", takeaways 1 and 2; package "Config and Release Governance", page "5. The Release Workflow: Gates from Scope to Close", takeaway 2; package "Extraction Pipeline Patterns", page "8. Case Studies: Levers That Worked, Failed or Shipped Nothing" (Cases U, AG) |
| T11 | Noise before signal | Package "Confidence and Review Economics", page "7. Changing Confidence Safely", takeaways 2 and 3; package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 4; package "Trustworthy Evaluation", page "6. The Experiment Protocol" |
| T12 | Silent failure paths need a named signal | Package "Observability and Incident Triage", page "5. Reading a Trace: Timelines, Latency and Red Flags", takeaway 4, and page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 3 (Case Y); package "Model, Cost and Latency Playbook", page "1. Why Model Choice Becomes Guesswork", takeaway 2 |
| T13 | Honest limits: what it is not, when it is overkill | Package "AI Agent Harness Governance", page "10. Minimum Version You Can Adopt Tomorrow", takeaways 4 and 5; package "Observability and Incident Triage", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 4; package "Repository Architecture and Artifact Management", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3 |
| T14 | Privacy by layout plus procedure | Package "Repository Architecture and Artifact Management", page "7. Privacy by Layout", takeaways 1 to 3; package "AI Agent Harness Governance", page "5. Hooks, Approvals and Privacy Rules", takeaway 5; package "Trustworthy Evaluation", page "4. Ground Truth Governance", rule 6; package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 3 (Case BG) |

## Tensions between packages and how this anthology resolves them

Each row says which reading this anthology uses. Where a page in another package still words things differently, that page is a documentation item for its owner, and the cited page wins if it is the stricter source.

| # | Tension | Reading used here | Basis |
|---|---|---|---|
| D1 | The stop rule is worded three ways (canonical or exact accuracy; "three different approaches" with or without the minimum record count) | Stop when the newest record's exact accuracy is above 95 percent, or when there are at least 4 records and the last three each gained under 2 points (a drop counts) and come from three different approach categories; the gain is against the previous record. The code governs | The iteration code (decision function) and package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule"; other packages quote a shorter form |
| D2 | Two different "3" rules are easy to conflate | Name the loop: at most 3 rounds of the escalation loop, versus the streak of 3 different approaches in the stop rule | Package "Extraction Pipeline Patterns", page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 1, and D1 |
| D3 | Crop advice reads as opposite: "widen the overlap" and "move one edge, do not widen every crop" | Choose by symptom. Empty reads clustering on one layout variant: find the band edge that cuts the region, adjust that one edge (Case Z, Case AD) and re-check every layout. A uniform margin on every crop adds distractors. Neither page says widen everything | Package "Extraction Pipeline Patterns", page "4. Regions, Crops and Resolution" (Case Z) and page "9. Live Demo: The Lever Simulator Demo Repo", takeaway 3 (SIMULATION); package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy" |
| D4 | The two oldest packages still carry ticket-like identifiers in places | Cite them by case letter or section; never copy an identifier or a title that carries one | Rule of this series; owners to anonymise |
| D5 | The two oldest packages have no Time or Key takeaways blocks, no case index and no perspective table | Cite their sections (for example the six mechanisms or the seven rules), not "takeaway n" | Package "BU Bugfix Workflow", page "4. Stopping Repeat Bugs and BU Blame"; package "Trustworthy Evaluation", page "9. Minimum Version You Can Adopt Tomorrow" |
| D6 | An earlier check found no case index in one case chapter | At the time of writing every case chapter of the newer packages has a Case index heading | The case chapters of those packages |
| D7 | Letters used in some pages were missing from the registry | Use the series registry; at the time of writing it lists the letters of the model, onboarding and contract packages. Letter E is one story: not reproducible on the current build, nothing shipped | The case registry of the series |
| D8 | The validator-null story (Case Y) reads as fixed in one place and unverified in another | Older path swallowed the truncation; current code raises on truncation and the per-segment catch turns it into a FAILED line; the project note still says the fix status is unverified | Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Case Y |
| D9 | The repository lessons file still says decimal numbers crash a rule and the check script | The principle (test the real path) stands. For the current state cite the release package: at the time of writing the read code of both stores converts decimals and the check script has a conversion | Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AL; the config client and the check script (read in the code) |
| D10 | The repository lessons file contains ticket-like identifiers, a commit reference and a home-folder path | Use its principles only and never copy those details | The lessons file itself |
| D11 | Minimum-version pages count their rules differently, and one says "run the baseline more than once" while others say three repeats | Do not quote one count for the series: five habits here, five parts in the harness package, five habits in the model package, six, seven or eight rules elsewhere. Use three baseline repeats; the evaluation protocol calls three a guardrail | Package "Trustworthy Evaluation", page "6. The Experiment Protocol" (the repeats row) and the Minimum Version page of each package |
| D12 | Lever order: prompt wording first or deterministic rule first | Hint and rule are the two cheapest levers; if the answer can be computed from the output, write the rule first | Package "Extraction Pipeline Patterns", page "6. Post-Processing Rules: The Deterministic Lever", takeaway 3; package "Form and Country Onboarding", page "2. Core Idea: Ground Truth First, Then Schema, Then Levers", takeaway 3 |
| D13 | The same story is numbered as an incident in one package and lettered in another | Read them as one event: Incident 3 of the layout package is Case BG; the others match by title (Incident 1 and Case BJ, Incident 2 and Case BE, Incident 5 and Case AR, Incident 7 and Case AN) | Package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout"; the case registry |
| D14 | Counts change over time (tests, rules, set sizes, ten-iteration notes) | Quote a count only with "at the time of writing", and prefer the code over a note when they differ (Case DH, Case DO) | Package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule" |

## Not yet covered

The repository lessons file holds lessons that no package describes (or describes only in part). Keyword search of the packages found no match for the first group; the second group is covered in part. This list is a pointer for the next package, not a set of rules.

| Group | Topic in the lessons file | Section of the lessons file |
|---|---|---|
| Not covered | Moving the workspace folder: copy first, compare with a checksum dry run, what embeds absolute paths | Workspace location, OneDrive and moving the folder |
| Not covered | Editor chat history and agent memory are stored per workspace path | Workspace location, OneDrive and moving the folder |
| Not covered | Lint standard and "run the linter before the PR" detail of the service repository | Evaluation harness and image input |
| Not covered | Local run switches and JSON encoding with Japanese text | Deployment and environment; Terminal and tooling quirks |
| Not covered | Service-will-not-start triage: read the traceback first | Deployment and environment |
| Not covered | Optional secret-scanner hardening and the follow-up steps after an exposure | Security and secrets |
| Not covered | Test-suite practicalities: long runs go to a file, not through a pager | Deployment and environment |
| Not covered | Report generator hygiene: fix the shared generator, edit after the last regeneration | Reporting and evaluation semantics |
| Not covered | Service repositories must not track symlinks or paths that leave the repository | Workspace location, OneDrive and moving the folder |
| Not covered | Local smoke-script gotchas (literal country and feature ids, confidence in the features list) | DynamoDB config push and rollback |
| Not covered | Classification-specific lessons (execution log before any pass claim, label quality of two classes; the vision-capable model allowlist appears only in one appendix of the model package) | Classification |
| In part | The corporate proxy and the cloud CLI: packages say never disable TLS verification, not the cause | Deployment and environment |
| In part | The planned but unbuilt rollback design and its alternatives | DynamoDB config push and rollback |
| In part | Branches by purpose, merged in order, and pull requests created without the CLI | Git and branches |
| In part | Deleting old keys after a rename and pager-free CLI use | DynamoDB config push and rollback; Deployment and environment |

## Case index

Every case letter used on pages 1 to 10 of this anthology. A letter names the same story in every package; page numbers are the pages of this anthology.

| Case | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | 3, 5 |
| B | A fix passed the reported document but made other release documents worse; a model switch fixed one document and failed the gate; shipped nothing | 5, 8 |
| C | A regression case scored zero fields because the policy skipped them; a pass on zero fields proves nothing | 2, 3, 6, 8, 10 |
| D | Handwriting limit; single-field changes could not beat the human baseline; stopped by decision | 4 |
| E | Not reproducible on the current build; nothing shipped; documented negative result | 4 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key (contract track) | 4 |
| G | A crop band missed the table on one layout variant; config-only fix | 5 |
| H | Wrong job id from the reporter; the stored original did not show the field; not reproduced; retest requested | 4 |
| L | Era year misread; a newer model made it vanish; the prepared fix shipped nothing | 4 |
| P | No OCR defect; the form has no such field | 4 |
| Q | A model or settings change on another service was read once per warm container; the arm never ran the new model | 7, 8, 10 |
| R | Frozen ground truth and reviewed truth disagree on one document; owner truth recorded, ground truth not edited | 6 |
| S | Width-only difference already equal after normalisation; the real LOW cause was recognition; no change shipped | 3 |
| U | Handwritten digit boxes; hint rewrite on a whole-page prompt; net loss accepted by the owner | 5, 8 |
| W | Validator model upgrade lowered the LOW rate with gates passed | 3, 5, 6, 10 |
| Y | Validator returned null for all fields: reasoning output truncated, silent error | 5, 8 |
| Z | A region boundary tuned on one layout failed on another | 5, 8 |
| AB | A/A control: rewording an unrelated row moved HIGH-wrong | 5 |
| AD | Crop top edge moved slightly and fixed the target | 8 |
| AE | A crop ran, Lane B was null, and the merge kept the wrong Lane A value | 5 |
| AG | The aggregate gain hid one printed-layout regression; accepted in writing | 5, 8 |
| AH | A fixed-ratio crop failed on a different page shape | 5 |
| AJ | New form pushed with the profile script only; first job failed on a missing feature config | 7, 10 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | 1, 2, 3, 7, 10 |
| AL | Decimal numbers crashed a rule only on the real database path | 7, 8 |
| AN | A full test suite run with an exported cloud profile hit the real service | 3, 7, 8 |
| AO | A closed ticket failed again with identical image, config and input; cause not identified | 4, 7, 10 |
| AP | The release copy of the ground truth lacked later fields; correct output scored wrong | 6 |
| AR | Rebase failed falsely on tracked files with a literal `*` in the name | 8 |
| AS | API and worker on different builds; the schema showed a field, the data held null | 7, 8 |
| AT | Notes disagreed with the code, and the code was right | 4, 8 |
| AU | The evaluation harness rendered images larger than production | 6, 7 |
| AW | An edited screenshot misled analysis; the stored original decided | 4 |
| AX | An expired job record; rerun on UAT with a new job id | 4 |
| BA | Two replays of one ticket by two model classes with the same markdown; both skipped routine steps | 3, 5 |
| BD | A login expired, the trace never ran, no reason recorded | 5 |
| BE | A multi-line commit message through the terminal was garbled into the git object | 8 |
| BF | Checklist text pointed to a retired file; repeat count disagreed with the agent file; a built rule listed as not built | 10 |
| BG | A real gateway key was committed in a test config | 3, 7, 8 |
| BH | A text matcher misses other spellings and non-shell tools; a false ask on edits that mention a command | 3, 10 |
| BI | The "newest dataset" was chosen by name, date or memory; a swapped pin format blinded the check | 6 |
| BJ | A cloud-sync client wrote older files over newer ones | 3, 8 |
| BK | A release report with adjectives and unproven causes | 4, 8, 10 |
| BM | A comment built from a stored record showed the wrong response shape | 4 |
| BQ | A private note still held a credential value that the lessons file says it does not record | 4, 7 |
| CQ | A proxy payload guard made primary extraction fail silently; the second lane covered and the arm looked like a model failure | 5 |
| CS | Harness concurrency 6 hung a focused-crop profile; cap of 3 | 7 |
| DH | Ten iterations took one form from about 65 to about 92.5 percent; the note records the streak rule as met below target | 8 |
| DN | A self-authored ground truth: the mismatches were its own errors (older note) | 6 |
| DO | A model swap lowered a form and was reverted; the next delta was measured against the reverted record | 8 |
| DP | After a new frozen dataset version, pins and constants named the older set for weeks | 6 |
| DQ | A frozen PH set replaced a BU-only set; gates re-based for tiny categories | 6 |
| EN | A first design put list types inside the pipeline (schema, bundle, confidence code, router map); rejected before experiments; work restarted at the API boundary | 4 |
| EO | An audit comment table built from the stored job record showed text where the API returns a list; corrected with a new comment | 4 |
| EQ | "Remove the key to revert" holds for new jobs only; stored jobs keep their stored shape | 4 |
| ES | Exact match unchanged within repeat noise but a few confidence cells flipped in every repeat; reported as open, not approved | 4, 10 |

## Key takeaways

1. The same fourteen themes recur across packages: owners, every document, evidence, proof, cheapest layer, notes versus code, what ran, empty passes, stops, owner decisions, noise, silent failures, honest limits, privacy by layout.
2. Where packages disagree, choose by symptom or by the code: the stop rule is computed in code, and crop advice depends on whether a layout variant or a single edge misses.
3. Quote counts only with "at the time of writing", and cite the code over a note.
4. The repository lessons file holds lessons that no package covers yet; treat the list above as the backlog.
5. A letter is the same story everywhere; use the case index to find where a story is told.

---

Related: [[1. How to Use This Anthology]] | [[7. Lessons for SRE, DevOps and Security]] | [[9. Workshop: Decision Checklists in Practice]] | [[Appendix D: Lesson Catalogue]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[7. Lessons for SRE, DevOps and Security]] | [[Home]] | Next: [[9. Workshop: Decision Checklists in Practice]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Workshop: Decision Checklists in Practice

# 9. Workshop: Decision Checklists in Practice

Navigation: Previous: [[8. Cross-Package Themes, Tensions and Case Index]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 20 minutes.
**Say this:** "You have read forty lessons. Now use them on paper. Five short exercises, all on invented data: pick the controls for a symptom, run a checklist on a change, name the lesson an incident broke, plan how your team adopts three lessons, and settle two pieces of advice that seem to disagree. Nothing runs, nothing is production, and the answers are not on this page: they are in Appendix F. Work in pairs, write your answer before you look."

## How this workshop works

- Everything on this page is SIMULATION: the forms, counts, page fractions and notes are invented. Do not replace them with real documents, values, ticket or job identifiers.
- The times are ILLUSTRATIVE planning estimates for a pair that has read pages 2 to 8; they are not measurements.
- Materials for all exercises: the lesson cards L01 to L40 (chapters 3 to 7, the "at a glance" tables), the five layers of [[2. Core Idea: A Lesson Is a Control You Can Adopt]], the seven checklists of [[Appendix E: Decision Checklists]], and the templates of [[Appendix A: Templates]].
- Answers, with reasoning and pointers to the packages, are in [[Appendix F: Workshop Exercise Answer Key]]. Do not open it until the pair has written its answers.

| Exercise | Skill | Estimate | Core path |
|---|---|---|---|
| 1. Pick the controls for a symptom | Match a symptom to a lesson and the cheapest layer | 5 min | yes: this is the 5-minute slot |
| 2. Run a checklist on a change | Use a decision checklist and reach go or no-go | 4 min | no |
| 3. Spot the violated lesson | Recognise a lesson in a messy incident note | 4 min | no |
| 4. Plan to adopt three lessons | Choose, size and own controls with a small budget | 4 min | no |
| 5. Resolve a tension | Read two pieces of advice by symptom, not by slogan | 3 min | no |

## Exercise 1: Pick the controls for a symptom

- **Goal:** go from what you see to the lesson that explains it and the cheapest control that stops it.
- **Materials:** the symptom table below; the "at a glance" tables of chapters 3 to 7; the layers on page 2.
- **Steps:** (1) For each symptom write the lesson id that applies. (2) Choose the cheapest layer that could enforce the control (habit, template, script, hook or review). (3) Write one thing that control would not catch.
- **Time:** 5 minutes, about one minute per symptom (ILLUSTRATIVE).
- **Think about:** which symptoms point to a lesson you had not expected, and which two symptoms could share one control.

SIMULATION data: five symptoms from an invented team.

| # | What the team observed (SIMULATION) |
|---|---|
| S1 | A new form "Form-Q" was pushed on Friday. On Monday the profile read back equal to the repository file, but the first real job failed because a feature configuration was missing. The push note said "ready". |
| S2 | A hint edit made the reported document correct. On a release set of 20 documents, 17 are unchanged, 1 is better and 2 are worse on the target field. The summary says "fixed". |
| S3 | A regression case was added after a business report. It passes on the broken build and on the fix. The run summary shows 0 fields scored for that case. |
| S4 | A model arm scores 0.84 against a baseline of 0.85; the three baseline repeats range from 0.83 to 0.86. The deployed settings name the new model, but the call events in the logs show the old model name. |
| S5 | A slide reads "new setup p95 2.1 s, old setup p95 3.4 s, n = 5 each". It gives no other detail. |

## Exercise 2: Run a checklist on an invented change

- **Goal:** apply the config-push checklist to a change note and decide go or no-go.
- **Materials:** the change note below; Checklist 2 of Appendix E, "Before pushing config to a shared environment".
- **Steps:** (1) Read the note once. (2) For each of the ten rows mark the matching check PASS, FAIL or UNKNOWN. (3) Write go or no-go and the three things you would fix first. (4) Say who may run the push.
- **Time:** 4 minutes (ILLUSTRATIVE).
- **Think about:** which rows cannot be judged from the note alone, and what you would ask for to judge them.

SIMULATION data: change note for a push of a new profile and a new feature configuration of "Form-Q" to PROD.

| Row | What the note says (SIMULATION) |
|---|---|
| R1 Source | Pushed from the branch `form-q-draft`, last commit yesterday, not yet merged |
| R2 Backup | Taken two days ago; no second backup planned |
| R3 Diff | A list of the new keys only |
| R4 Way back | "Restore the backup if needed"; never rehearsed; nothing said about items the push creates |
| R5 Environment | PROD, typed in the note; the active login is not stated |
| R6 Stores | Dry-run output attached for the profile script; the feature configuration is not mentioned |
| R7 Order | Config goes today; the code release is "next week" |
| R8 Dry run and approval | Dry run for the profile only; approval is "verbal" |
| R9 Proof | "The script prints success" |
| R10 Who and where | The assistant runs the push from a shell where a cloud login from yesterday's test run is still exported |

## Exercise 3: Spot the violated lesson

- **Goal:** recognise which lesson an incident note breaks, even when it is told in other words.
- **Materials:** the four incident notes below; the lesson cards; the case index of page 8 if you want a similar story.
- **Steps:** (1) For each note name the main lesson id and, if there is one, a second. (2) Write the control that would have stopped it, with its layer. (3) Say what the team did right, if anything.
- **Time:** 4 minutes (ILLUSTRATIVE).
- **Think about:** which notes show a lesson broken by an action, and which by something left undone.

SIMULATION data: four incident notes from an invented team.

| # | Incident note (SIMULATION) |
|---|---|
| I1 | A release summary says "the intermittent failure was model drift and the fix is verified". Evidence attached: one local run on the reported document, no repeats. A closed ticket on the same form had failed again earlier with the same image, config and input, and nobody checked the cause. |
| I2 | The scoreboard fell 4 points on Monday. A new frozen ground-truth version had been created last month; the run plan and two constants still name the older version. Someone proposes reverting the model. |
| I3 | A new colleague commits a test configuration that contains a real gateway key, "only for development, the quick way". The reviewer approves because the file is small and no tool objected. |
| I4 | On the evaluation harness a small tick mark reads empty; in production the same document reads correctly. The team rewords the prompt for two days. The harness trace shows a page 1000 pixels wide and the production trace 780; nobody compared them. |

## Exercise 4: Plan to adopt three lessons

- **Goal:** turn lessons into three controls a small team can run, with owners, effort and a review date.
- **Materials:** the team data below; the control register of Appendix A; the "move up a layer when a rule is broken twice" section of page 2.
- **Steps:** (1) Pick three lessons from the incident log. (2) For each fill one register row: lesson id, control, layer, owner role, where it lives, effort estimate in hours (ILLUSTRATIVE), review date, what it does not catch. (3) Mark any control that nothing enforces as advice. (4) State one lesson you left out and why.
- **Time:** 4 minutes (ILLUSTRATIVE).
- **Think about:** whether your three choices fit the capacity, and whether you started at the cheapest layer.

SIMULATION data: an invented team of 6 and its last quarter.

| Event in the last quarter (SIMULATION) | Times |
|---|---|
| Config pushed from an unmerged branch; live behaviour changed | 2 |
| Two runs compared although their ground-truth versions differed; nobody noticed | 3 |
| A report sent with an unproven cause, later contradicted | 2 |
| A key found in a tracked test configuration | 1 |
| A prompt edit accepted on one document; two other documents got worse | 4 |

| Constraint (SIMULATION) | Value |
|---|---|
| Improvement capacity | 3 hours per week for 4 weeks |
| New tooling budget | none; at most one small script, and only for a rule already broken twice |
| Review cadence | monthly team meeting |

## Exercise 5: Resolve a tension between two packages

- **Goal:** read two pieces of advice that seem opposite and decide which one fits the symptom.
- **Materials:** the advice and the table below; page 8, section on tensions, if you need a hint about where to look.
- **Steps:** (1) Say which advice applies to this symptom, or how each applies. (2) Write the one change you would make and the one check you would run afterwards. (3) Write one sentence that reconciles the two.
- **Time:** 3 minutes (ILLUSTRATIVE).
- **Think about:** what the empty reads cluster on, and what a wider band brings in with it.

SIMULATION data: two pieces of advice from two invented packages, and a field "T" read through a crop band whose top edge is at 0.50 of the page height on every layout variant.

| Advice | Wording |
|---|---|
| Advice A | "When empty reads appear on a layout, widen the region overlap generously." |
| Advice B | "Move the one wrong edge. Do not widen every crop." |

| Variant | Documents | Empty reads of T | Table header row starts at | What sits above the table |
|---|---|---|---|---|
| V1 | 20 | 0 | 0.55 | a title block from 0.30 to 0.40 |
| V2 | 18 | 11 | 0.46 | nothing above the header row |
| V3 | 15 | 0 | 0.57 | a stamp from 0.32 to 0.42 |

## Facilitation notes

- **Setup (2 minutes before the clock starts):** pairs, one sheet per pair, the lesson tables and Appendix E open. Say that wrong answers are useful and that the key is read afterwards.
- **Timekeeping:** call time at each estimate. If a pair is stuck, give the layer question ("what is the cheapest thing that stops this every time?") rather than the lesson id.
- **Mixed pairs work best:** an engineer with a manager or a PM, an SRE with a QA reader. The disagreements are the point.
- **Keep the answers off the wall:** read Appendix F aloud only after all pairs have finished an exercise, and ask each pair what it would still not catch.
- **If you have 5 minutes:** run Exercise 1 only. If you have 10: run Exercises 1 and 3.
- **Adapt it:** replace an invented table with an anonymised case from your own team, keeping values, identifiers and customer data out of the sheet.
- **Close:** each person writes one row of the control register for the lesson they would adopt first, and who owns it.

## Key takeaways

1. A symptom maps to a lesson, and the lesson to the cheapest layer that can enforce the control; say what that layer cannot catch.
2. A checklist is used by marking each check PASS, FAIL or UNKNOWN; UNKNOWN is a result and points to what you must ask for.
3. The same lesson shows up in different words; learn the shape of the failure, not the wording of one story.
4. An adoption plan fits the capacity, starts at the cheapest layer and names an owner and a review date.
5. Advice that seems to disagree is usually advice for different symptoms; read the symptom first.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[8. Cross-Package Themes, Tensions and Case Index]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Workshop: Decision Checklists in Practice]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need to adopt forty lessons. Adopt five habits: keep a register of the controls you choose, put an identity on every number, answer three questions before every push, collect evidence before you theorise, and say only what is proven. That is a sheet of paper and a review habit. Everything else in this anthology is what you add when one of the five fails, and the packages it points to show how."

## The principle

A lesson is worth keeping only when it becomes a control someone owns ([[2. Core Idea: A Lesson Is a Control You Can Adopt]]). Start with the cheapest layer, a habit or a template, and add a script or a hook when a rule has been broken twice. The source packages say the same: add tooling when a rule is broken twice, not before; add scripts, hooks and linters when a real failure points to a rule.

## The minimum, in five habits (guidance)

| # | Habit | What to do tomorrow | Why (lesson, case) | Time to set up (ILLUSTRATIVE) |
|---|---|---|---|---|
| 1 | Keep a control register | One table: lesson, control, layer (habit, template, script, hook, review), owner, review date. Label every rule that nothing enforces as advice | Layers differ in what they enforce; an auditor can work with a label (Case BH, Case BF) | 1 hour |
| 2 | Put an identity on every number | Next to each figure: dataset version, ground-truth hash, configuration, repeats, metric with denominator; otherwise "unverified". Different identity means "not comparable" | L28, L31 (Case C, Case W) | 1 hour |
| 3 | Ask three questions before every push | Which commit, what is there now, how do I go back. Backup before and after, a diff and a real job as proof | L05, L36 (Case AK, Case AJ) | 1 to 2 hours |
| 4 | Evidence before theory | Job id, environment, trace, original file with its hash, config snapshot, stored result; "unknown" with a list of checks beats a guess | L38 (Case Q, Case AO) | 1 hour |
| 5 | Say only what is proven | DEV, UAT and PROD stated separately; consumer-facing choices recorded with a decider; "not identified" is allowed; no values in any message | Packages on contract changes and on config releases (Case BK, Case ES) | 30 minutes |

The time column is a planning guess for a small team, not a measurement.

## A one-page starter

Copy this into a sheet (ILLUSTRATIVE entries, not recorded results).

```
control register (one row per adopted lesson)
lesson              control                     layer      owner   review date   enforced?
number identity     run record next to figure   template   <role>  <date>        advice
three push answers  one-page push note         template   <role>  <date>        advice
four artifacts      triage note                 template   <role>  <date>        advice
no keys in config   env vars + example file     habit      <role>  <date>        advice (manual)
```

Review each row after a month: keep, tighten, automate or drop. Write the decision and its owner.

## What to add next, in order

1. A checklist for the moment that hurts most in your team; page 9 and [[Appendix E: Decision Checklists]] have seven.
2. A script for the first rule that was broken twice: for example the refusal to compare runs with different ground-truth hashes.
3. A stop rule written before the first run, so that stopping is an outcome, not an argument.
4. A cold-start replay of your workflow by someone new, to find the steps that live only in memory.
5. A scheduled review of the register: stale rules and stale notes are findings.

## What this approach is not

- **Not new evidence.** The anthology selects and reorders lessons from other packages. If a cited page and this page disagree, the cited page wins.
- **Not a ranking or a benchmark.** Every lesson is "what we found on these forms, in this repository, at that time".
- **Not a security boundary or a compliance claim.** Most controls here are guard rails and habits; some are only advice, and the cards say so.
- **Not approval.** A checklist run, a smoke test or one document is not DEV, UAT or production approval; your release procedure still applies.
- **Not complete.** Page 8 lists lessons of the repository lessons file that no package covers yet.
- **Not a replacement for the source packages.** Counts differ by package (five habits, six, seven or eight rules); take the idea, not the number.

## When this is overkill

| Situation | What to do instead |
|---|---|
| A one-off script on a handful of documents, no consumer | Read the outputs yourself; keep the job id and the hash of the original |
| A solo prototype with no shared environment | Skip the register and the push note; keep the habit of verifying notes against code |
| A change that cannot affect a consumer or a shared store | One line in the commit message is enough |
| A team of one that deploys a few times a year | The three push questions on paper, one rehearsal of the way back |
| Documents with no personal or customer data and no downstream users | Keep the identity line on numbers; skip the privacy controls beyond keeping keys out of files |

The approach pays when several people share a pipeline, when a number or a config can move what others act on, and when someone other than you must trust the result. If none of those holds, keep the three things that cannot be rebuilt later: the identifier of what you ran, the hash of what went in, and the written reason for a decision.

## Key takeaways

1. Five habits are enough to start: a control register, an identity on every number, three questions before a push, evidence before theory, and only proven statements.
2. Choose the cheapest layer; add a script when a rule has been broken twice.
3. Label every rule that nothing enforces as advice; do not claim enforcement you do not have.
4. This is a map to controls, not new evidence, not a ranking and not approval.
5. For one-off work it is overkill: keep the identifier, the hash and the written reason.

---

Related: [[1. How to Use This Anthology]] | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix A: Templates]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[9. Workshop: Decision Checklists in Practice]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write down a lesson as a control, to plan the adoption of lessons in a team, to review an incident or a retro in the series format, or to keep a register of controls with their layers and review dates. Fill every `<placeholder>`. Never invent a value. Tags: `[GUIDANCE]` is advice of this series that a team may change, `[ILLUSTRATIVE]` is an invented example that shows how a field is filled and is never evidence, `[MEASURED]` is a count that a script or a tool printed (copy it with the command), `[HYPOTHESIS]` is a statement not yet verified, with the check that would settle it. All four templates are guidance of this series: the repository has its own case, handoff and release templates, and these are built to sit beside them, not to replace them. Never put document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, bucket, table or log-group names, host names, URLs, secrets or person names into a filled template that leaves your machine. Counts, hashes of files, field names, case letters and role names are fine.

---

## How to use the templates

| # | Template | Use it when | Related page |
|---|---|---|---|
| 1 | Lesson record | A failure taught something and you want it to become a control someone owns | [[1. How to Use This Anthology]], [[2. Core Idea: A Lesson Is a Control You Can Adopt]] |
| 2 | Adoption plan | A team wants to adopt three to five lessons in order, with owners and a review date | [[10. Minimum Version You Can Adopt Tomorrow]], [[9. Workshop: Decision Checklists in Practice]] |
| 3 | Retro or incident review | An incident, a surprise or a finished ticket should leave a lesson, not only a story | [[8. Cross-Package Themes, Tensions and Case Index]] |
| 4 | Control register | You want one table that says which rule is enforced by what, and which is only advice | [[Appendix D: Lesson Catalogue]] |

Order of use: write a lesson record (1) when the failure is fresh, put its control into the register (4), bundle several records into an adoption plan (2) for the team, and run a retro review (3) after each incident or finished ticket so that the next lesson record starts from a short, evidence-based story.

Tag rule for every template: the evidence line names a package and a page (plain text, as on page 1), or a case letter, or "none: advice only". A lesson with no evidence is a suggestion, and the template says so.

## 1. Lesson record

One per lesson. It is the card format of pages 3 to 7 turned into a form. `[GUIDANCE]`

```markdown
# Lesson record: <short title>

Id: <your id, for example T-01>          Written on: <date>          Owner: <role>
Perspective (main first): D | P | E | Q | S | A | N     Source: <failure, review or a package page>

## The five fields
- Lesson (one sentence, plain words): <what to remember>
- Why (one or two sentences, tied to a recorded failure): <what goes wrong if we ignore it>
- Control (name the layer: habit | template | script | hook | review): <what we do, and who owns it>
- Evidence (package and page, or a case letter, or "none: advice only"): <pointer>
- Perspective: <codes>

## Fit check
- Would this control have stopped the failure the day it happened? yes | no | partly: <why>
- Does it work only when someone remembers? yes | no.  If yes: it is a habit, write down who owns it
- What does the control not see? <the class of case it misses>
- Cheapest layer that can enforce it (page 2, questions 1 to 5): <layer>.  Chosen layer: <layer>.  Same? yes | no: <why not>

## Status
- Enforced by: <script, hook, review step> | advice only
- First run on a real change: <date> and what it caught or missed: <counts, no values>
- Review date: <date>     Decision at review: keep | tighten | automate | drop
```

Example `[ILLUSTRATIVE]`:

```markdown
# Lesson record: a regression pack that scores nothing

Id: T-01          Written on: <date>          Owner: <QA owner role>
Perspective: Q (main); A, E     Source: Case C, told on page 6 of this anthology
- Lesson: After a promotion, the number of scored cells must equal the number of confirmed cells.
- Why: A pack that scored zero fields passed on the broken build and on the fix.
- Control (script, habit): the promotion step refuses a confirmed field that the policy skips; the reviewer reads the scored count.
- Evidence: Package "Trustworthy Evaluation", page "9. Minimum Version You Can Adopt Tomorrow", rule 7; Case C
- Fit check: would it have stopped it? yes. Misses: a pack that scores the wrong fields.
- Enforced by: script (partly); review date: <date>
```

Notes:
- The five fields are the same on every card; keep them short so the record fits on one screen.
- "Advice only" is a valid status. The harness package says an auditor can work with an honest label, and cannot check a claim of full enforcement (AI Agent Harness Governance p2, takeaway 5).
- A record without a "what the control misses" line is not finished: every layer has a "cannot enforce" column (page 2).

## 2. Adoption plan

For a team that adopts three to five lessons. One page. `[GUIDANCE]`

```markdown
# Adoption plan: <team or area>

Prepared by: <role>     Date: <date>     Review date: <date, one month later>
Lessons chosen (ids of Appendix D or your own): <L__, L__, L__>
Why these: <the failure each one answers; case letters or "seen in our own work">

| # | Lesson | Control and layer | Owner (role) | Where it lives | First use on | Done when |
|---|---|---|---|---|---|---|
| 1 | <lesson> | <control> (<habit, template, script, hook, review>) | <role> | <file, template, checklist, review step> | <real change> | <observable condition> |
| 2 | | | | | | |
| 3 | | | | | | |

## Order and dependencies
- Start with the cheapest layer; move up only when a rule has been broken twice (page 2): <which>
- Dependency: <lesson A must exist before lesson B because ...>

## What we will not do yet
- <lessons deliberately left out and why, for example "no hook until the procedure is stable">

## Honest limits
- Enforced: <list>.  Advice only: <list>.
- Not verified: <what we did not check>

## Review (fill on the review date)
| # | Kept, tightened, automated or dropped | What it caught | What it missed | Next step |
|---|---|---|---|---|
| 1 | | <count> | <class of case> | |
```

Notes:
- The five-step adoption of page 1 is the procedure: pick, choose the layer, name the owner and place, run once, review in a month.
- Choose the first lesson from your own chapter: the one whose failure you have seen. Do not adopt lessons for failures nobody on the team has had (page 10: "overkill" table).
- Time estimates in a plan are your own guesses; label them ILLUSTRATIVE.

## 3. Retro or incident review

Use after an incident, a surprise or a finished ticket. Told by letter; no values and no identifiers. `[GUIDANCE]`

```markdown
# Review: <case label or letter>, <area>

Date: <date>     Facilitator: <role>     Environment(s): <dev | uat | prod | none>
Facts (counts, names, hashes only; no document values, no job or ticket identifiers):
- What was reported or planned: <one sentence>
- What the evidence showed: <trace, original with hash, config snapshot, stored result: which were collected>
- What was decided and by whom: <decision, role of the decider, "default" if nobody decided>

## Timeline (no values)
| Step | What happened | Evidence | Gap (missing owner, home, checker, record or step) |
|---|---|---|---|
| 1 | <step> | <artifact name> | <gap or "none"> |

## Questions (answer each with yes, no or "not checked")
1. Did we know who owns the artifact, where it lives and what checks it? (lesson L01)
2. Did a number carry its identity, or was it "unverified"? (L28)
3. Did we reproduce from the stored original before choosing a lever? (L15, L10)
4. Was every other document checked, and each regression named? (L23)
5. Did we check what actually ran: served model, builds, parameter in the log? (L37, L48)
6. Did a pass score anything: scored cells equal confirmed cells? (L30)
7. Did anyone say more than the evidence proves? DEV, UAT and PROD separate? (L13, L16)
8. Which decision belonged to the owner, and was it recorded with a decider? (L12)
9. Was a note or an older page trusted over the code? (L18)
10. Did a value, a key or an identifier leave its folder? (L02, L40)

## Lessons
| Lesson (one sentence) | Control (layer) | Owner | Evidence (case letter or page) | Record id |
|---|---|---|---|---|
| <lesson> | <control> | <role> | <pointer> | <T-__> |

## Cause
- Bucket and its evidence, or "not identified" with the list of what was checked: <text>
- Not identified is an acceptable entry; "flaky", "model drift" or "not our fault" are not, without proof (L16).

## Open items
- <what is missing, who owns it, by when>
```

Notes:
- The ten questions are the lessons that recur most often in the case chapters; do not treat them as a complete audit.
- Use one letter per story. If your own organisation keeps a case list, keep the private mapping from letter to ticket out of tracked files (Home, ground rule).
- A review is not an approval of anything. It records what happened and which control would have caught it.

## 4. Control register

One table for the whole team, kept next to the case record or the policy file. It is the template that page 10 starts with. `[GUIDANCE]`

```markdown
# Control register: <team or area>

Owner: <role>     Last reviewed: <date>     Next review: <date>

| # | Lesson | Control | Layer | Enforced by | Cannot see (class of miss) | Owner | Review date | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | <lesson> | <what we do> | habit | person | <miss> | <role> | <date> | advice |
| 2 | <lesson> | <what we do> | template | form with a blank | <miss> | <role> | <date> | advice |
| 3 | <lesson> | <what we do> | script | <script name> | <what it does not read> | <role> | <date> | enforced for <scope> |
| 4 | <lesson> | <what we do> | hook | <hook name> | <spellings or tools it misses> | <role> | <date> | enforced, fails open |
| 5 | <lesson> | <what we do> | review | <reviewer role> | <what they are not shown> | <role> | <date> | enforced by a person |

## Legend
- Layers: habit, template, script, hook, review (page 2). Status values: enforced (say for which scope), advice, retired.
- "Cannot see" is mandatory. Every control misses something; a row that leaves it blank is a claim of completeness.

## Review log
| Date | Row | Kept, tightened, automated or dropped | Reason (counts, no values) |
|---|---|---|---|
```

Example rows `[ILLUSTRATIVE]` (entries, not recorded results):

| Lesson | Control | Layer | Enforced by | Cannot see | Status |
|---|---|---|---|---|---|
| A number needs an identity (L28) | Run record with the identity line beside each figure | template | form with a blank | That the identity is true | advice |
| Three answers before a push (L05) | One-page push note | template | the person who runs the write | That the backup is good | advice |
| No keys in tracked config (L40) | Environment variables, an example file, a rotation checklist | habit, review | reviewer | A key in a note or in history | advice (manual scan) |
| Copies equal originals (L41) | Mirror check after each merge | script | the check script | Pairs the script does not compare | enforced for the compared pairs |

Notes:
- The "Status" column is where honesty lives. The agent harness package lists only a handful of controls enforced by something other than text or a label (AI Agent Harness Governance A4, takeaway 1); your register will look similar.
- Review each row after a month: keep, tighten, automate or drop; write the decision in the log.
- The register is not a compliance claim. It says what you do and what it misses.

## Key takeaways

1. A lesson record has five fields and a fit check; "advice only" is an allowed status and "what it misses" is mandatory.
2. An adoption plan picks three to five lessons, one owner each, and a review date one month later.
3. A retro review is told by letter, without values or identifiers, and ends with lessons that become records.
4. The control register is one table with layer, enforced-by, cannot-see, owner and review date.
5. These templates are guidance of this series; they do not replace the repository's own case and release templates.

---

Related: [[1. How to Use This Anthology]] | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix B: Glossary and FAQ]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Tool and Command Index]]

> AI reader note: use the glossary to define the terms of this anthology (lesson, control, layer, evidence pointer, case letter and the terms it borrows from the other packages) and the FAQ to answer the questions that a director, a PM or BU liaison, an AI engineer, a QA engineer, an SRE, an auditor or a new engineer asks about the lessons. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "guidance" or "not verified", keep that wording: the limit is part of the answer. This anthology adds no evidence of its own: for every term that comes from another package, that package's page wins if it disagrees. Facts were checked against the cited pages of the other packages on 2026-11-27; no repository command was run for this page. Never add document values, ticket or job identifiers, URLs, host names or secrets to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The anthology's own terms

| Term | Meaning |
|---|---|
| Adoption plan | A one-page plan that picks three to five lessons, names the control, the layer, an owner and a place for each, and sets a review date a month later (Appendix A) |
| Card | The compact form of a core lesson on pages 3 to 7: five fields (lesson, why, control, evidence, perspective), 6 to 10 lines |
| Catalogue-only lesson | One of L41 to L60: a lesson that has an id and an evidence pointer in Appendix D but no card |
| Control | What turns a lesson into something a team can run: a habit, a template, a script, a hook or a review, with an owner. A lesson without a control is advice |
| Control register | One table of the team's rules, with the layer, what enforces each, what each cannot see, the owner and a review date (Appendix A) |
| Core path | The 30-minute path of the Home page: pages 1, 2, one lessons chapter, page 8 shortened, page 9 shortened and page 10 |
| Decision checklist | One of the seven lists of 8 to 10 checks in Appendix E, for a moment that hurts: prompt change, config push, model change, telling BU a fix is done, adding an agent step, a ground-truth change, starting a triage |
| Evidence pointer | A plain-text reference of the form: Package "<Home title before the colon>", page "<exact page title>", plus a takeaway, section or case letter. It is plain text because links resolve only inside a package |
| Lesson | One sentence worth remembering, tied to a failure the series recorded and to a control. The anthology has sixty, L01 to L60 |
| Perspective code | A letter for the reader a lesson serves: D director or manager, P PM or BU liaison, E AI engineer, Q QA or evaluator, S SRE or DevOps, A auditor or security, N new engineer |
| Reading path | A short route through the source packages for one perspective, of about ten minutes (Home, Appendix H) |
| Tension | A place where two packages seem to say opposite things. Page 8 lists fourteen (D1 to D14) and the reading this anthology uses for each |
| Theme | An idea that recurs across packages in different words. Page 8 lists fourteen (T1 to T14) |

### Layers of control

| Term | Meaning |
|---|---|
| Advice | The label for a rule that no layer enforces. It is honest and auditable; a claim of full enforcement is not |
| Cheapest layer that can enforce it | The principle of page 2: pick the layer with the least maintenance, the least judgement and the most certain behaviour, and move up a layer only when a rule has been broken twice |
| Fail open | A hook or checker that lets an action through when it does not recognise it or does not run. The reason every hook rule stays in the agent text as well |
| Guard rail | A control that makes a breach unlikely or visible but does not make it impossible. Most hooks are guard rails, not walls |
| Habit | A layer: a person remembers to do a step. It enforces nothing by itself |
| Hook | A layer: a script that runs automatically at a moment (before a tool call, at the end of a session, at commit time) and asks or refuses |
| Review | A layer: a second person looks, or the owner approves. A review of a file does not prove what a shared database holds |
| Script | A layer: a program that checks or refuses a defined condition. A pass speaks only about what the script compares |
| Template | A layer: a form with blanks that must be filled. It makes sure the question is asked and the answer is written, not that the answer is true |

### Measurement and evidence (terms borrowed from the other packages)

| Term | Meaning |
|---|---|
| A/A control | A run in which the candidate equals the baseline, to read the noise before believing a difference. In one case an unrelated rewording moved a count (Case AB) |
| Canonical match | The match type that decides whether a field is right; exact match only diagnoses formatting. Filtering wrong rows on exact alone is a known bug pattern |
| Denominator | The count a rate is divided by. Every rate carries its denominator and its count; zero denominators are "not defined" |
| Execution contract | The setting under which a latency was measured (concurrency, timeout, retries, route). A latency without it is "not comparable" |
| Four first artifacts | The trace of one job, the original file with its hash, the deployed config snapshot and the stored result, collected before any theory |
| Frozen version | A dataset or ground-truth version that is never edited; a change is a new child version with an author, a reason, a count and a hash |
| Identity of a number | The dataset version, ground-truth hash, configuration, repeats and metric with its denominator that make a figure comparable. Without it the figure is "unverified" |
| Stop rule | Computed by code from the iteration journal: stop when the newest exact accuracy is strictly above 95 percent, or with at least 4 records when the last three each gain strictly under 2 points (a drop counts) and come from three different approach categories. The code governs (Form and Country Onboarding p6; tension D1) |
| Worst baseline run | The weakest of the baseline repeats; a candidate is judged against it, not against the best or the mean |

### Failure patterns and operations

| Term | Meaning |
|---|---|
| Blast radius | What a change touches: a hint on a shared prompt moves every field, a crop hint only its crop, a boundary change every consumer |
| Bucket and track | A bucket says where a cause lives (for example the input, the config, the model); a track says which workflow fixes it (accuracy, defect, contract). They are different lists |
| Contract track | The track for "value right, shape or type wrong for the consumer"; the fix sits at the API boundary and starts with options and recorded decisions |
| Escalation loop | The loop of seeing what the model sees, entered only after cheaper levers failed, with at most 3 rounds. Not the same "3" as the stop rule's streak of three approaches (tension D2) |
| Not identified | An acceptable entry for a cause that was not proven, with the list of what was checked. "Flaky" or "model drift" without proof are not acceptable |
| Silent failure | A failure that makes no noise: a swallowed segment error, a lane that failed while the other covered, a parameter never in effect. Each needs a named signal |
| Stored job and marker | A stored job keeps the shape that its stored marker says; removing a config key reverts new jobs only |

### Series conventions

| Term | Meaning |
|---|---|
| At the time of writing | The wording for any count that changes with time (tests, steps, rules, set sizes). A count without it is out of date by default |
| Case letter | An anonymised name for a story (Case AK). The letter is the same story in every package; the mapping to tickets is private and not stored in tracked files |
| Case index | The table on page 8 that lists every case letter used on pages 1 to 10 with a one-line story and the pages |
| ILLUSTRATIVE, SIMULATION | ILLUSTRATIVE marks an invented example or estimate; SIMULATION marks a value inside a demo or a workshop table. Neither is a result |
| Package (Home title) | One of the other presentations of the series, named by the part of its Home title before the colon (Appendix H) |

## FAQ

### About the anthology

**1. Is this new research?**
No. It selects and reorders lessons from the other packages; every lesson points to a page that proves it, and the cited page wins if it disagrees (page 1, page 10).

**2. Why are the pointers plain text and not links?**
Links resolve only inside a package. A pointer names the package by the part of its Home title before the colon and the page by its exact title, because several packages share titles such as "10. Minimum Version You Can Adopt Tomorrow" (page 1).

**3. Are the sixty lessons a ranking?**
No. Forty are cards because they recur, have a case or a table row behind them and can be turned into a control; twenty are catalogue-only. Each is "what we found on these forms, in this repository, at that time", not a universal law.

**4. Why are there no ticket identifiers?**
Case letters replace them (Home, ground rule). The two oldest packages still carry some identifiers; page 8 (tension D4) says to cite them by letter or section and never copy a title that carries one.

**5. Where do I start if I have ten minutes?**
Read page 2 and the cards of your perspective chapter (3 to 7); each card is 6 to 10 lines. For the source packages, Appendix H has a ten-minute path per perspective.

### About controls and layers

**6. What is the difference between a lesson and a control?**
A lesson is a sentence from a failure; a control is the habit, template, script, hook or review that makes it happen, with an owner. A lesson without a control is advice (page 2).

**7. Which layer should I choose?**
The cheapest one that can enforce the rule: a script or hook if the condition can be checked, then a template, then a review, then a habit that is labelled advice. Move up when a rule has been broken twice (page 2).

**8. Does a hook make a rule safe?**
No. A hook reads command text and fails open, so every hook rule also stays in the agent text; the approval label is advisory (L08; AI Agent Harness Governance p5, takeaway 3).

**9. Can I claim that a rule is enforced?**
Only for the scope that a layer actually checks. State what it cannot see. A claim of full enforcement cannot be audited; "advice" can (L07).

### About evidence and numbers

**10. When is a number "unverified"?**
When it does not carry its dataset version, ground-truth hash, configuration, repeats and metric with its denominator (L28). Different identities mean "not comparable".

**11. How many baseline repeats are needed?**
Three, and compare with the worst run. One package says "more than once" and others say three; page 8 (tension D11) uses three, which the evaluation protocol calls a guardrail.

**12. What is the stop rule?**
Strictly above 95 percent exact accuracy, or at least 4 records with the last three each gaining strictly under 2 points from three different approach categories; read it from the code (L17, L57). Do not confuse it with the 3 rounds of the escalation loop (tension D2).

**13. Should I widen a crop when a field is empty?**
Choose by symptom. Empty values clustering on one layout variant point to one band edge that misses: adjust that edge and check every layout. A uniform widening of every crop adds distractors (L20; tension D3).

**14. Does a pass on the reported document prove the fix?**
No. It is a hypothesis; the release documents decide, with every regression named (L23).

**15. Why does a regression test that scores zero fields matter?**
It can never fail, so it protects nobody. After every promotion, scored cells must equal confirmed cells (L30; Case C).

### About releases, models and cost

**16. Can I roll back a config push?**
Rollback is manual: restore a pinned backup, by the user, in production. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist at the time of writing, and the time to roll back is unknown until measured (L06).

**17. Is a successful push script a proof?**
No. The proof is a backup before and after, the diff, and a real job on that environment (L36).

**18. What does a deployed config version prove about the model?**
It is a permit, not a proof. Read the served model from the logs and record the API and worker builds before blaming code or config (L37).

**19. What does a model change cost?**
The repository records no cost per document and no production latency. Count calls per document and label any price figure ILLUSTRATIVE (L60).

### About people and communication

**20. What may I say to BU about a fix?**
Only what the evidence proves: DEV, UAT and PROD separately, no document values, "local, not production approval" for local evidence, and "not identified" for an unproven cause (L13, L16).

**21. Who decides consumer-facing choices?**
The owner. Ask with a recommendation, record who decided, and write a default as a default (L12).

**22. Is "not identified" really acceptable?**
Yes, with the list of what was checked. A guess hides an open question (L16; Case AO).

### About limits

**23. Do all lessons have a control that exists in the repository?**
No. Some controls are code, some are only habits written in a document. The card names the layer; the source page says what is built.

**24. Which lessons are not covered by any package?**
Page 8 lists them (for example moving the workspace folder, the lint standard, service-start triage). It is a pointer for the next package, not a set of rules.

**25. Is a checklist run an approval?**
No. A checklist, a smoke test or one document is not DEV, UAT or production approval (page 10; Appendix E).

**26. When is all this overkill?**
For a one-off script, a solo prototype or a change that cannot affect a consumer or shared store. Keep the identifier, the hash and the written reason (page 10).

## Key takeaways

1. The glossary fixes the anthology's own words (lesson, control, layer, evidence pointer, case letter) and the borrowed ones (identity of a number, execution contract, stop rule).
2. The five layers are habit, template, script, hook and review; "advice" is the honest sixth state.
3. Use the FAQ for quick answers, and open the cited page for the proof: the cited page wins.
4. The stop rule, the three repeats and the crop guidance have one reading each in this anthology (page 8).
5. Every count that changes with time carries "at the time of writing"; every invented number is ILLUSTRATIVE or SIMULATION.

---

Related: [[1. How to Use This Anthology]] | [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix A: Templates]] | [[Appendix D: Lesson Catalogue]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Tool and Command Index]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Tool and Command Index

# Appendix C: Tool and Command Index

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Lesson Catalogue]]

> AI reader note: this page is a pointer table, not a command reference. For each of the eleven other packages of the series it names the main tools and commands and the page that documents them. It adds no command, option or script of its own: every option named here appears in the cited Appendix C of that package, and you must use that page for the full syntax, options, exit codes and outputs. This anthology package has no tool or script. Every path was checked with `test -e` from the workspace root at the time of writing; the release kit scripts of the release package could not be checked (see "Not verified"). Nothing was run to write this page. Never run a command that writes to a cloud store, a git remote, a ticket system or a shared folder "to see what happens": read the effect column first. If a tool is not on this page, say it is not documented here and open the cited package.

---

## How to read this page

Paths are relative to the workspace root. Each package documents its own tools in a page titled "Appendix C: Command Reference"; the pointer names the package and that page. Effects are the effects stated in the cited page.

| Mark | Meaning |
|---|---|
| Read-only | Reads files or the cloud and prints; writes nothing except where the entry says so |
| Writes local | Writes a local folder, a case record, a run folder or tracking data under the runtime folder; no shared system changes |
| Calls models | Sends requests to a model or a deployed service; costs money and time |
| WRITES shared | Changes shared state: a config table, a pull request, a git remote |
| Never run by the agent | The cited package says the user runs it (production writes); the assistant may only prepare and verify read-only |

Commands that read the cloud need a valid login that the user opens; never skip a failed login silently and never switch off certificate checking. Environment names are DEV, UAT and PROD.

## Quick view: the commands that change shared state

| Tool | Path | Effect | Who runs it, per the cited package |
|---|---|---|---|
| Profile push | `OCR_AWS/vision-document-ocr-service/scripts/init_dynamodb.py` | WRITES shared unless run with its dry-run option | The user. Never run by the agent for PROD; for DEV and UAT only after the approvals of the bug-fix procedure |
| Feature-config push | `OCR_AWS/vision-document-ocr-service/scripts/init_feature_config.py` | WRITES shared unless run with its dry-run option | Same as above |
| Release kit push and restore (`04_push_config.sh`, `06_rollback.sh`) | local to each release; not in the workspace | WRITES shared (typed confirmation words) | The user; the release agent's hook denies the agent. Never run by the agent |
| Deployment test | `OCR_AWS/vision-document-ocr-service/scripts/test_deployment.py` | Creates real jobs on the environment | The user; against PROD only for an exact, approved run. Never run by the agent for PROD |
| Pull-request script | `ocr_eval_projects/scripts/bugfix/open_pr.py` | Writes shared only with its confirm option; otherwise a dry run | Ask the user first |
| Ground-truth freeze | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` (freeze) | Writes local ledgers; needs the user's approval | The user approves; the other writing subcommands also ask |
| Git hooks | `ocr_eval_projects/scripts/install_git_hooks.sh` | Writes into the git hooks folder | The user, once per clone |

## 1. Repository Architecture and Artifact Management

Package "Repository Architecture and Artifact Management", page "Appendix C: Command Reference". Method page: "5. One Source of Truth and Drift Checks". Demo: `repo-architecture-artifact-management/artifact_map_demo/tools/run_health_checks.py`.

| Tool | Path | Effect |
|---|---|---|
| Project config copy check | `ocr_eval_projects/scripts/sync_project_config.py` | Read-only; its write option overwrites drifted copies |
| Service config mirror check | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` | Read-only with its check option; a write option exists |
| Workspace map check | `ocr_eval_projects/scripts/check_workspace_map.py` | Read-only |
| Docs freshness check | `ocr_eval_projects/scripts/check_docs.py` | Read-only |
| Case records check | `ocr_eval_projects/scripts/bugfix/case.py` (validate) | Read-only |
| Dataset ledger check | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` (verify) | Read-only |
| Service worktrees | `ocr_eval_projects/scripts/bugfix/service_worktree.py` | Show is read-only; add and remove write git state |
| Commit-time check | `ocr_eval_projects/scripts/install_git_hooks.sh` | Writes the hook |

## 2. Confidence and Review Economics

Package "Confidence and Review Economics", page "Appendix C: Command Reference". Method page: "7. Changing Confidence Safely". Workflow guide: `docs/guide/uat-confidence.md`. Demo: `confidence-and-review-economics/confidence_economics_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Capture a UAT confidence snapshot | `ocr_eval_mlflow/scripts/uat/capture_snapshot.py` | Reads the UAT job table; writes a snapshot folder |
| Validate a snapshot | `ocr_eval_mlflow/scripts/uat/validate_snapshot.py` | Reads the snapshot folder |
| Build a review queue | `ocr_eval_mlflow/scripts/uat/build_review_queue.py` | Writes local |
| Analyse UAT confidence | `ocr_eval_mlflow/scripts/uat/analyze_uat_confidence.py` | Reads the cloud table; writes an output folder (called by the capture script) |
| Repeat a condition | `ocr_eval_mlflow/scripts/run/repeat_condition.py` | Calls models; writes run folders and tracking data |
| Run primary and validator bundles | `ocr_eval_mlflow/scripts/run/run_json_confidence.py` | Calls models; writes local; its dry-run option only writes a plan |
| Measure disagreement between repeats | `ocr_eval_mlflow/scripts/run/run_variance.py` | Writes local |
| Check the absolute gates | `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py` | Writes a summary and a tracking run |

## 3. Extraction Pipeline Patterns

Package "Extraction Pipeline Patterns", page "Appendix C: Command Reference". Method pages: "7. The Escalation Loop: Seeing What the Model Sees" and "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document". Demo: `extraction-pipeline-patterns/lever_simulator_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Field diagnostic probe | `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` | Writes a local folder outside the workspace repository; calls models; its raw file holds document values |
| Smoke matrix | `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` | A dry run writes a plan; a real run calls a model or endpoint |
| Deployed config comparison | `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py` | Read-only |
| Deployed profile check | `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py` | Read-only with its compare-local option |
| Profile structure check | `OCR_AWS/vision-document-ocr-service/scripts/validate_all_profiles.py` | Read-only |
| Bundle audits | `ocr_eval_mlflow/scripts/audit/validate_bundles.py`, `ocr_eval_mlflow/scripts/audit/validate_feature_config_profiles.py` | Read-only audits |

## 4. Config and Release Governance

Package "Config and Release Governance", page "Appendix C: Command Reference". Method pages: "6. Pushing Config Safely: Backup, Dry-Run, Read-Back" and "4. The Three Environments and the Promotion Path". Demo: `config-release-governance/release_gate_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Promotion check, develop to UAT | `ocr_eval_projects/scripts/bugfix/uat_promote_check.py` | Read-only (it fetches from the remote unless told not to) |
| Config backup and diff | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | Backup reads both config tables and writes local files; diff reads local files |
| Profile push | `OCR_AWS/vision-document-ocr-service/scripts/init_dynamodb.py` | WRITES shared; see the quick view |
| Feature-config push | `OCR_AWS/vision-document-ocr-service/scripts/init_feature_config.py` | WRITES shared; see the quick view |
| Deployed profile check | `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py` | Read-only |
| Deployed config comparison | `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py` | Read-only |
| Deployment test | `OCR_AWS/vision-document-ocr-service/scripts/test_deployment.py` | Creates real jobs; the user runs it |
| Pull-request script | `ocr_eval_projects/scripts/bugfix/open_pr.py` | Dry run by default; writes with its confirm option |
| Release kit, steps 02 to 06 | local to each release | Not in the workspace; the page restates the release agent's text. Push and restore: never run by the agent |

## 5. Observability and Incident Triage

Package "Observability and Incident Triage", page "Appendix C: Command Reference". Method page: "4. The Triage Procedure from Job ID to Track". Demo: `observability-incident-triage/trace_triage_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Trace one job | `ocr_eval_projects/scripts/bugfix/trace_job.py` | Reads logs; writes a local events file; with its result option also reads one job record and writes a private scratch file with document values |
| Config snapshot | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | Backup writes local files; diff reads local files |
| App config snapshot | `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | Reads the app config; writes local files |
| Served-model check | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` | Read-only; evidence file only with a ticket option |
| Record the triage | `ocr_eval_projects/scripts/bugfix/case.py` (update, step) | Writes the local case record |

## 6. AI Agent Harness Governance

Package "AI Agent Harness Governance", page "Appendix C: Command Reference". Method pages: "4. The Checklist as a State Machine" and "5. Hooks, Approvals and Privacy Rules". Demo: `ai-agent-harness-governance/mini_harness_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Checklist and record | `ocr_eval_projects/scripts/bugfix/case.py` (next, step, plan, decide, validate) | next and validate are read-only; step, plan and decide write the local case record |
| Agent hook script | `ocr_eval_projects/scripts/hooks/agent_hooks.py` | Asks or denies before a tool call; a guard rail, not a security boundary |
| Commit-time check | `ocr_eval_projects/scripts/install_git_hooks.sh` | Writes the hook; the user runs it once per clone |
| Docs and agent-file check | `ocr_eval_projects/scripts/check_docs.py` | Read-only |
| Workspace map check | `ocr_eval_projects/scripts/check_workspace_map.py` | Read-only |
| Project config copy check | `ocr_eval_projects/scripts/sync_project_config.py` | Read-only |
| The agents themselves | `.github/agents/bu-bugfix.agent.md`, `.github/agents/uat-to-prod-deploy.agent.md`, `.github/agents/workspace-guide.agent.md` | Agent definitions (text), shared rules in `.github/copilot-instructions.md` |

## 7. Model, Cost and Latency Playbook

Package "Model, Cost and Latency Playbook", page "Appendix C: Command Reference". Method page: "5. Evaluating a Model Change". Demo: `model-cost-latency-playbook/model_selection_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| 2x2 model arms | `ocr_eval_mlflow/scripts/run/run_factor_matrix.py` | Its dry-run option writes local plans; its execute option calls models and writes tracking data |
| Matrix runner | `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` | Calls models; writes local files and tracking data |
| Primary plus validator run | `ocr_eval_mlflow/scripts/run/run_json_confidence.py` | Calls models; writes local |
| PH model arm | `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` | Its dry-run option prints a plan; a real run calls the deployed service |
| Served-model check | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` | Read-only |
| Config snapshot | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | Backup writes local files; diff reads local files |
| App config snapshot | `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | Writes local; reads the app config |
| Pair complementarity | `ocr_eval_workbench/scripts/build_pair_complementarity.py` | Writes one local file |

## 8. Form and Country Onboarding

Package "Form and Country Onboarding", page "Appendix C: Command Reference". Method page: "3. The Onboarding Lifecycle and Who Owns Each Step". This package has a workshop, not a demo.

| Tool | Path | Effect |
|---|---|---|
| Ground-truth shape audit | `ocr_eval_workbench/scripts/audit_gt.py` | Read-only; prints no cell values |
| Register a form | `ocr_eval_mlflow/scripts/setup/init_form.py` | Writes local |
| Draft a bundle from a manifest | `ocr_eval_mlflow/scripts/run/onboard_json.py` | Dry run is read-only; otherwise writes the bundle |
| Import an old-repository form | `ocr_eval_mlflow/scripts/util/import_legacy_form.py` | Writes local |
| Convert a PH ground-truth workbook | `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` | Writes local |
| One-document smoke | `ocr_eval_workbench/scripts/run_workflow.py` | Calls a service or model; writes run output |
| Iteration journal | `ocr_eval_mlflow/scripts/run/record_iteration.py`, `ocr_eval_workbench/scripts/read_iteration_journal.py` | Record writes the journal; read is read-only |
| Dataset versions | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` | List, log and verify are read-only; the rest write local ledgers |
| Release validation | `ocr_eval_mlflow/scripts/datasets/validate_release.py` | Read-only |
| Register a release in MLflow | `ocr_eval_mlflow/scripts/datasets/register_mlflow_dataset.py` | Writes a tracking run |
| Classification | `ocr_eval_mlflow/scripts/run/run_classification.py`, `ocr_eval_mlflow/scripts/run/classification_endpoint_check.py` | See the cited page |
| PH release lookup | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/ph_release.py` | Read-only (list, newer, latest) |

## 9. Contract Changes and Stakeholder Communication

Package "Contract Changes and Stakeholder Communication", page "Appendix C: Command Reference". Method pages: "6. Decisions to Record and Who Makes Them" and "5. Mechanics: How a List Field Reaches the Consumer". This package has a workshop, not a demo.

| Tool | Path | Effect |
|---|---|---|
| Case record and decisions | `ocr_eval_projects/scripts/bugfix/case.py` (next, decide, plan, update, step, validate) | next and validate read; the rest write the local case record |
| Response-shape probe | `ocr_eval_mlflow/scripts/run/api_result_shape_probe.py` | Reads an input folder; writes one output file with document values; touches no real job store |
| Baseline against candidate | `ocr_eval_projects/scripts/bugfix/list_contract_compare.py` | Reads inputs; writes two files in its output folder |
| Other scripts named in the agent text | `ocr_eval_projects/scripts/bugfix/trace_job.py`, `ocr_eval_projects/scripts/bugfix/uat_promote_check.py`, `ocr_eval_projects/scripts/bugfix/config_snapshot.py`, `ocr_eval_projects/scripts/bugfix/open_pr.py`, `ocr_eval_projects/scripts/bugfix/service_worktree.py`, `ocr_eval_projects/scripts/bugfix/ticket_runs_summary.py` | The cited page says its options were not re-read; use the packages on triage, release and the bug-fix workflow |

## 10. BU Bugfix Workflow

Package "BU Bugfix Workflow", page "Appendix C: Command Reference". Method page: "3. The Ticket Lifecycle". Its Appendix C documents the demo tool only: `bu-bugfix-jira-workflow/bugfix_workflow_demo/tools/case.py` (changes nothing outside the demo folder). The production counterpart is `ocr_eval_projects/scripts/bugfix/case.py`, documented in the Appendix C of the agent harness package and of the contract package.

## 11. Trustworthy Evaluation

Package "Trustworthy Evaluation", page "Appendix C: Command Reference". Method pages: "4. Ground Truth Governance" and "6. The Experiment Protocol". Demo: `ocr-eval-trust-framework/eval_trust_demo/tools/abgate.py` (with `ledger.py` and `synth.py` in the same folder).

| Tool | Path | Effect |
|---|---|---|
| Ground-truth versions | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` | List, log and verify are read-only; new, add-change, apply and freeze write local ledgers and each asks the user; never edit ground truth by hand |
| Ticket and BU pack | `ocr_eval_projects/scripts/bugfix/case.py` (decide, plan, promote) | Writes the local case record and the regression pack |
| Release validation | `ocr_eval_mlflow/scripts/datasets/validate_release.py` | Read-only |
| Ground-truth shape audit | `ocr_eval_workbench/scripts/audit_gt.py` | Read-only |
| Field diagnostic probe | `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` | See the extraction package entry above |
| Project config copy check | `ocr_eval_projects/scripts/sync_project_config.py` | Read-only |

## Where the series documents its method for each tool group

| You want to | Package and page |
|---|---|
| Keep copies equal and the layout honest | Package "Repository Architecture and Artifact Management", page "5. One Source of Truth and Drift Checks" |
| Backup, dry run and read-back before a push | Package "Config and Release Governance", page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back" |
| Trace a job and collect the four artifacts | Package "Observability and Incident Triage", page "4. The Triage Procedure from Job ID to Track" |
| Keep an agent on the checklist | Package "AI Agent Harness Governance", page "4. The Checklist as a State Machine" |
| Prove a model change | Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change" |
| Version the ground truth | Package "Trustworthy Evaluation", page "4. Ground Truth Governance" |
| Record who decided a contract choice | Package "Contract Changes and Stakeholder Communication", page "6. Decisions to Record and Who Makes Them" |

The lessons these tools serve are in [[Appendix D: Lesson Catalogue]]; the checklists that say when to run them are in [[Appendix E: Decision Checklists]].

## Not verified

- The release kit scripts of the release package are local to each release and are not in the workspace; their names and behaviour are the release agent's description as restated in the cited page.
- No tool on this page was run to write it; the effects are those stated in the cited Appendix C pages and, for the options named here, were found in the scripts' sources (the check was a text search, not a run).
- Demo commands were not re-run here; the demo entry files exist at the paths given.
- Counts, option lists and exit codes are deliberately not repeated: they change, and the cited page is the reference.
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Lesson Catalogue

# Appendix D: Lesson Catalogue

Navigation: Previous: [[Appendix C: Tool and Command Index]] | [[Home]] | Next: [[Appendix E: Decision Checklists]]

> AI reader note: use this page to answer "which control stops this problem", "which lesson covers this symptom", "where is the proof" and "which case tells the story". It lists all sixty lessons of this anthology in one table set. L01 to L40 are the core cards of pages 3 to 7 with the same wording as the cards; L41 to L60 are catalogue-only lessons that have no card. Every evidence pointer is plain text: the package is named by the part of its Home title before the colon, the page by its number in that package, and the key below gives the exact page title (several packages share titles such as "10. Minimum Version You Can Adopt Tomorrow", so the package name is always part of a pointer). Pointers were re-read in the cited pages on 2026-11-27; the cited page wins if it disagrees with this catalogue. Control layers are the five of page 2 (habit, template, script, hook, review), as the card or the source page names them. A lesson with no case letter rests on a rule, a table row or a takeaway, which is weaker evidence than a story. No ticket identifiers, document values, job identifiers, URLs or secrets appear here; cases are told by letter.

---

## How to read the tables

| Column | Meaning |
|---|---|
| Id | L01 to L40: a card on pages 3 to 7. L41 to L60: catalogue only |
| Lesson | One sentence; for L01 to L40 the wording of the card's Lesson field |
| Persp | Perspective codes of page 1: D director or manager, P PM or BU liaison, E AI engineer, Q QA or evaluator, S SRE or DevOps, A auditor or security, N new engineer. The first code is the main reader |
| Layer | The control layer: habit, template, script, hook, review (page 2). "code" means a change in the service or harness code |
| Evidence | Package, then page number (and takeaway, lesson, section or incident where useful). "Lessons file" is the repository lessons file `docs/lessons.md`, cited by section name only |
| Case | Case letters of the series registry; "none" means no case story is attached |

Package short names and page numbers: see the page key at the end of this page. "p2" means page 2 of the named package. "A5" means its Appendix E, "A4" its Appendix D, "A7" its Appendix G.

## Pointer corrections (four wrong or unusable pointers in the research fact sheet)

The fact sheet that fed this anthology had four pointers that did not hold when the cited pages were read again. This catalogue uses the corrected ones.

| # | Fact-sheet pointer | What the page says | Pointer used here |
|---|---|---|---|
| 1 | Case Q is told on page 3 of Config and Release Governance | That page does not mention Case Q | Case Q is told in Observability and Incident Triage p8, in Model, Cost and Latency Playbook p8 and in Form and Country Onboarding p7 (takeaway 3) |
| 2 | Case AU is told on page 8 of Form and Country Onboarding and of Model, Cost and Latency Playbook | It is not on page 8 of either | Observability and Incident Triage p8 (Case AU); Form and Country Onboarding p5; Model, Cost and Latency Playbook p5 and p7 |
| 3 | "Silent failure paths" cite lesson 21 of page 7 of AI Agent Harness Governance | Lesson 21 is about test fakes that must provide every attribute | Observability and Incident Triage p5, takeaway 4 (a job can be done with null fields) |
| 4 | Trustworthy Evaluation, "page 1 table", for the identity of a number | The page was not re-read for this point | Trustworthy Evaluation p2 (identity table) and p9 (rule 1) |

One further disagreement is not a pointer error but a wording difference between packages: Trustworthy Evaluation p9 rule 5 says "run the baseline more than once", while p6 and other packages say three repeats. Page 8 of this anthology (tension D11) says which reading is used: three repeats.

## Core lessons L01 to L09 (page 3: directors, managers and auditors)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L01 | Every artifact (a config file, a dataset, a note, a mirror) has an owner, a home and a checker. If one of the three is missing, write it down as a known gap. | A, D, N, E | template, script | Repository Architecture and Artifact Management p2 (takeaway 1), p1 (takeaway 3), p8 (Incident 1) | BJ |
| L02 | An ignored path is a private path. Tracked files hold counts, hashes, field names and identifiers; values stay in ignored folders. | A, S, N, D | template, review | Repository Architecture and Artifact Management p7 (takeaways 1, 2, 3, 5), p8 (Incident 3); AI Agent Harness Governance p7 (lesson 25, a Note-class lesson) | BG |
| L03 | HIGH means "straight through" and LOW means "look at it". Agreement between two readers is not truth, and disagreement is not error. | D, P, E | habit, template | Confidence and Review Economics p1 (takeaways 1, 4, 5), p2 (takeaways 1, 4, 5), p6 (takeaway 5) | S, A |
| L04 | Review hours and silent wrong values are two costs. The repository measures the rows; the business supplies the minutes per row and the cost of one wrong value. | D, P | template | Confidence and Review Economics p5 (takeaways 1, 2, 5), p1 (takeaways 2, 3) | W |
| L05 | Which commit, what is there now, and how do I go back. | D, S, A | template, review | Config and Release Governance p2 (takeaways 2 to 4), p10 (takeaway 2), p1 (takeaway 2) | AK |
| L06 | Rollback means restoring a pinned backup (config) or redeploying the previous image (code), by the user. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist. | D, S, A | review | Config and Release Governance p7 (takeaways 1 to 5), p10 (takeaway 5) | none |
| L07 | A rule has two parts: what it says and what stops a breach. Most teams write only the first. | A, D, E | template | AI Agent Harness Governance p2 (takeaways 3 to 5), p1 (takeaway 4) | C, AN |
| L08 | A hook reads command text and fails open, so every hook rule stays in the agent text as well. The checklist's approval flag is advisory, evidence is optional and the deciding label is self-declared: read the record as an attestation log. | A, E, D | script, review | AI Agent Harness Governance p5 (takeaway 3), p4 (takeaways 4, 5), p6 (takeaways 1, 2), p7 (lessons 8, 9, 11) | BA, BH |
| L09 | Choose a model per role (reader, second reader, box drawer, classifier) and measure accuracy, stability, latency and cost against a baseline that was also measured. Every result is "on these forms, this data, at that time", never a ranking. | D, E, P | template | Model, Cost and Latency Playbook p2 (takeaways 1 to 5), p1 (takeaways 3 to 5) | none |

## Core lessons L10 to L18 (page 4: PMs and BU liaisons)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L10 | "Right against the document" is not the same as "right for the consumer". Before touching a model or a prompt, ask which judge is complaining. | P, E, N | habit, template | Contract Changes and Stakeholder Communication p1 (takeaways 1, 2), p3 (takeaways 1, 2, 5) | F, P |
| L11 | A change that affects the consumer gets two or three written options, each with what it touches, and the rejected option stays in the record with its reason. | P, E, D | template | Contract Changes and Stakeholder Communication p4 (takeaways 1, 4, 5), p8 (Case EN) | EN |
| L12 | Four choices belong to the owner: the empty value, a type change, behaviour for stored jobs and which branch continues. Ask with a recommendation, record who decided, and write a default as a default. | P, D, A | template | Contract Changes and Stakeholder Communication p6 (takeaways 1 to 5) | none |
| L13 | Name DEV, UAT and PROD separately, put no document value in a message, call local evidence "local, not production approval", and correct a wrong comment with a new comment. | P, A, D | template, review | Contract Changes and Stakeholder Communication p7 (takeaways 1 to 4), p1 (takeaway 5); BU Bugfix Workflow p4 (section "6. Honest status in Jira"); AI Agent Harness Governance p7 (lesson 28) | BK, ES |
| L14 | "Remove the config key to revert" holds for new jobs only. The shape of a stored job follows the marker stored with it. | P, S, E | habit, template | Contract Changes and Stakeholder Communication p5 (takeaway 3), p8 (takeaways 3, 4) | EQ, EO, BM |
| L15 | Fetch the stored original and compare it with what the reporter sent. Capture the trace and the job identifier the day the report arrives. | P, S, N | habit, template | Observability and Incident Triage p1 (takeaways 4, 5); BU Bugfix Workflow p3 (steps 1, 2) | H, AW, AX |
| L16 | When the cause is unknown, write "not identified" and list what was checked. Do not write "flaky", "model drift" or "not our fault" without proof. | P, A, D | template, review | Config and Release Governance p8 (takeaway 5); Observability and Incident Triage p2 (takeaway 5), p10 (takeaway 3); Contract Changes and Stakeholder Communication p8 (takeaway 5); AI Agent Harness Governance p7 (lesson 28) | AO |
| L17 | A negative result, written with its numbers and sent to the owner, is a finished piece of work. "Ship nothing" can be right. | E, D, P, N | script, template | Form and Country Onboarding p6; Extraction Pipeline Patterns p1, p2, p7 (takeaway 5 of each); BU Bugfix Workflow p4 (section "Negative results are results") | D, E, L |
| L18 | When a note and the code disagree, the code wins and the note gets fixed. Treat any note that names a "current" model or state as a lead. | P, N, A, E, S | habit, review | AI Agent Harness Governance p7 (lessons 23, 24); Model, Cost and Latency Playbook p3 (takeaway 5) | AT, BQ |

For L17 the stop rule is stated once, in full, in tension D1 of page 8 and in Form and Country Onboarding p6: the code stops when the newest record's exact accuracy is strictly above 95 percent, or with at least 4 records when the last three each gain strictly under 2 points (a drop counts) and come from three different approach categories. The escalation loop of Extraction Pipeline Patterns p7 has its own, separate limit of at most 3 rounds (tension D2).

## Core lessons L19 to L27 (page 5: AI engineers)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L19 | The levers, ordered by cost, blast radius and reversibility, are: hint, rule, crop, second lane, model, code. A hint on a shared prompt is cheap to write and wide in effect. | E, D | habit, template | Extraction Pipeline Patterns p2 (takeaways 1, 2), p6 (takeaway 3); BU Bugfix Workflow p3 (step 5) | U |
| L20 | Ask which layer drops or changes the value before choosing a lever: the merge, the crop, the model and a rule have different owners. Empty values that cluster on one layout are the signature of a crop-edge problem. | E, S, Q | template | Extraction Pipeline Patterns p1 (takeaway 3), p4 (takeaways 1, 3, 5), p8 (takeaway 1); Confidence and Review Economics p6 (takeaway 2) | G, Z, AE, AH |
| L21 | Plain-language workflow files did not make agents follow the workflow. The plan lives in a record that a script prints and validates, and each boring step has a name so that a skip needs a written reason. | E, A, N | script, template | AI Agent Harness Governance p1 (takeaways 1, 2), p4 (takeaways 1 to 3), p7 (lessons 1 to 3) | BA, BD |
| L22 | A rule copied from the ground truth can make every document LOW. A post-processing rule cannot see the image: it fixes form, constants, exclusivity and defaults, never a misread character. | E, Q | review | Extraction Pipeline Patterns p6 (takeaways 1, 4, 5); Trustworthy Evaluation p7 (first case); Confidence and Review Economics p1 (takeaway 4) | A |
| L23 | Fixing the reported document is a hypothesis. The proof is every other document staying the same or better, with each regression named. | E, Q, P, D | script, review | Extraction Pipeline Patterns p1 (takeaway 1), p2 (takeaway 4); Config and Release Governance p1 (takeaway 4); AI Agent Harness Governance p7 (lesson 29) | B, AG |
| L24 | Take at least three baseline repeats, read the spread, and judge a candidate against the worst baseline run. Run an A/A control before you believe a prompt edit. | E, Q | template | Confidence and Review Economics p7 (takeaways 2, 3); Model, Cost and Latency Playbook p5 (takeaway 4); Extraction Pipeline Patterns p5 (takeaway 3) | AB |
| L25 | Run one baseline and one candidate first, audit them, and only then run three and three. A candidate that fails the first pass is a recorded negative result, not a reason to spend the other repeats. | E, Q, D | template | Confidence and Review Economics p7 (takeaway 3); Model, Cost and Latency Playbook p5 (takeaways 1, 2); BU Bugfix Workflow p3 (step 6); Extraction Pipeline Patterns p7 (takeaway 4) | |
| L26 | A swallowed failure looks like a reading error or a bad model. Count missing validator output and put it in the gates. | E, S, Q | script | Confidence and Review Economics p8 (takeaway 3); Model, Cost and Latency Playbook p4 (takeaway 3); Observability and Incident Triage p8 (takeaway 3) | Y |
| L27 | Record the number of primary fields per document and require a minimum, so that a lane that failed silently cannot be covered by the other lane. | E, Q, S | script | Model, Cost and Latency Playbook p5 (takeaway 3), p1 (takeaway 2), p8 (Case CQ) | CQ |

## Core lessons L28 to L33 (page 6: QA and evaluation)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L28 | An accuracy figure is not evidence until it names its dataset version, ground-truth hash, configuration, repeats and metric with its denominator; otherwise write "unverified". | Q, D, A | template, script | Trustworthy Evaluation p2 (identity table), p9 (rule 1 and "What to automate first") | none |
| L29 | A frozen ground-truth version is never edited (fix forward with a child version), and the system's own output never becomes ground truth. | Q, A, E | script, review | Trustworthy Evaluation p4, p9 (rules 2, 3), p7 (Case R among the one-line stories); Form and Country Onboarding p8 (Case DN); lessons file, section on reporting and evaluation semantics | DN, R |
| L30 | After every promotion of a reported case, the number of scored cells must equal the number of confirmed cells. | Q, A, E | script, habit | Trustworthy Evaluation p7 (third case), p9 (rule 7); AI Agent Harness Governance p7 (lesson 30); Config and Release Governance p5 | C |
| L31 | State the denominator every time; a rate on a zero denominator is "not defined", and missing ground truth is "unavailable", never zero. | Q, D, P | template, habit | Trustworthy Evaluation p5; Confidence and Review Economics p4 (takeaways 2, 3, 4, 5); Form and Country Onboarding p8 (takeaway 5) | DQ, W |
| L32 | Before a score from the evaluation harness is believed, compare what the harness fed the model with what production feeds it. | Q, E, S | habit, code | Observability and Incident Triage p8 (Case AU); Form and Country Onboarding p5; Model, Cost and Latency Playbook p5, p7; lessons file, section on the evaluation harness and image input | AU |
| L33 | Ask the version chain which dataset is newest; never choose it by folder name, date, sort order or recollection, and pin it in the plan with its hash. | Q, E, A | script, template | Trustworthy Evaluation p3; AI Agent Harness Governance p7 (lessons 6, 7); Form and Country Onboarding p8 (Case DP); Config and Release Governance p8 (Case AP); lessons file, section on which dataset version is the newest | AP, BI, DP |

## Core lessons L34 to L40 (page 7: SRE, DevOps and security)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L34 | Numbers, logins and deploy order behave differently on the real database and the real environment than in local files, so test on the real path and run test suites in a clean shell. | S, E, Q | habit, script | Config and Release Governance p8 (takeaway 3, Case AL), p10 (takeaway 4); Repository Architecture and Artifact Management p8 (Incident 7); AI Agent Harness Governance p7 (lesson 22) | AL, AN |
| L35 | The running service reads the database copies of the profile and of the feature config; a form is deployed only when both are pushed and a real job has run. | S, E, N | template, habit | Config and Release Governance p3 (takeaways 2 to 4), p8 (Case AJ); lessons file, section on the config push and rollback | AJ |
| L36 | Take a backup immediately before and after the push; the diff of the two plus a real job on that environment is the proof, and printed success is not. | S, A | habit, script | Config and Release Governance p6 (takeaways 1 to 5), p10 (takeaways 3, 5), p8 (Case AK) | AK, AJ |
| L37 | A deployed config version is a permit, not a proof: read the served model from the logs and record the API build and the worker build before you blame code or config. | S, E, Q | script, habit | Observability and Incident Triage p8 (Cases Q, AS); Model, Cost and Latency Playbook p8 (takeaway 1, Case Q); Form and Country Onboarding p7 (takeaway 3); Config and Release Governance p8 (Case AS) | Q, AS |
| L38 | Before you theorise, collect the trace of one job, the original file with its hash, the deployed config snapshot and the stored result; "the model" is the tempting wrong first theory. | S, E, N | template, script | Observability and Incident Triage p2 (takeaways 1, 5), p8 (takeaway 2), p10 (takeaway 5) | Q, AU, AO |
| L39 | Report a latency with its sample size, method, window and execution contract; a missing contract means "not comparable", never "equal". | S, D, E | template, code | Observability and Incident Triage p7 (takeaways 2 to 5); Model, Cost and Latency Playbook p7 (takeaways 3 to 5) | CS |
| L40 | When a key has been committed, record the lesson and the procedure, not the value; keep keys in environment variables. | A, S | habit, review | Repository Architecture and Artifact Management p8 (Incident 3); AI Agent Harness Governance p7 (lessons 23, 25); lessons file, section on security and secrets | BG, BQ |

## Catalogue-only lessons L41 to L60 (no card)

These twenty lessons were selected out of the card set. Each was re-read in the cited page text; where the evidence is a takeaway, the page says it. They are shorter evidence than a card has: they have no "why" and "control" fields here, so the Layer column carries the cheapest layer that fits and the page named is the one to read before adopting the lesson.

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L41 | A copy is fine, an unchecked copy is not; fix the original and re-sync, never hand-edit a mirror to make a check pass. | E, S, A | script | Repository Architecture and Artifact Management p2 (takeaways 2, 3), p5 (takeaways 1, 5); lessons file, section on the config mirror and project config copies | BO |
| L42 | Know what a checker covers: a PASS speaks only about the pairs the script compares, and a check covers only what it names. Write down what each check does not cover. | Q, A, E | review, template | Repository Architecture and Artifact Management p2 (takeaway 4); Form and Country Onboarding p5 (takeaway 3), p10 (takeaway 4); AI Agent Harness Governance A4 (takeaway 3) | none |
| L43 | Two kinds of repository need two rule sets: the workspace has one branch and milestone commits, service repositories use branches and reviewed pull requests; one worktree per ticket; tag before anything destructive. | S, E | hook, habit | Repository Architecture and Artifact Management p6 (takeaways 1 to 3); lessons file, section on git and branches | BC, AR |
| L44 | Canonical decides, exact only diagnoses; filtering wrong rows on "exact" alone is a known bug pattern. | Q, E | script | Trustworthy Evaluation p5; Confidence and Review Economics A7 (row on calling a field wrong from an exact mismatch alone); lessons file, section on reporting and evaluation semantics | S |
| L45 | If the right answer can be computed from the output, write a rule instead of prompting: "leave empty if" instructions had no effect. | E | script | Extraction Pipeline Patterns p5 (takeaway 4), p6 (takeaway 3); Form and Country Onboarding p2 (takeaway 3) | AI, X, M |
| L46 | For perception problems geometry (a crop, a higher DPI) and a second reader beat wording; one coordinate can beat several hint rounds. | E | template | Extraction Pipeline Patterns p8 (takeaway 2), p4 (takeaway 4) | AC, AD, J |
| L47 | Change one thing at a time; a gain from a bundle of changes cannot be attributed. | E, Q | habit | Confidence and Review Economics p8 (takeaway 4), p7 (takeaway 1); Extraction Pipeline Patterns p7 (takeaway 2) | X |
| L48 | Prove a parameter is in effect (find it in the run log) before reading a zero; a 0.0 delta may be a dead parameter. | E, Q | habit | Form and Country Onboarding p5 (takeaway 4), p8 (Case DC), p6 (takeaway 5); Confidence and Review Economics p7 (takeaway 1), p8 (takeaway 2) | DC |
| L49 | Split LOW by who was right before choosing a lever; improving the weak reader moves the trade-off, loosening the comparator only slides along it. | E, D | template | Confidence and Review Economics p6 (takeaway 1), p5 (takeaway 3), p8 (takeaway 1) | W, S |
| L50 | Production writes belong to the user; the assistant prepares and verifies read-only. | D, A, S | review | Config and Release Governance p2 (takeaway 4), p5 (takeaway 2); AI Agent Harness Governance p7 (lesson 10) | none |
| L51 | A trace is a list of completions, not departures (start is the event time minus its duration); a job can be "done" with null fields after a swallowed segment failure. | S | habit | Observability and Incident Triage p5 (takeaways 1, 4), p9 (takeaway 2) | Y |
| L52 | Do not overwrite evidence: label every output, copy before rerunning, keep scratch files out of the evidence folder. | A, Q, E | habit, template | AI Agent Harness Governance p7 (lesson 31), p8 (Cases BL, BN) | BL, BN |
| L53 | A cloud-sync client can write old file versions over new ones; keep the workspace outside synced folders and commit by explicit path. | S, N, A | habit | Repository Architecture and Artifact Management p8 (Incident 1); AI Agent Harness Governance p7 (lesson 32); lessons file, section on workspace location | BJ |
| L54 | Read the ground truth before writing the schema; a schema derived from the key row cannot hold a field the ground truth lacks. | E, N | habit, script | Form and Country Onboarding p2 (takeaways 1, 2), p4 (takeaway 1) | none |
| L55 | A hardcoding is a default that answers the first project's question: pass every choice explicitly; graduating, renaming or splitting touch many stores, so list the touch points first. | E, N, Q | review, template | Form and Country Onboarding p5 (takeaways 1, 2, 5), p8 (takeaway 4) | DD, DE, DF |
| L56 | Reopen the source image for every mismatch before deciding which side to fix. | E, N, Q | habit | Form and Country Onboarding p8 (takeaways 1, 2), p10 (takeaway 3), p4 (takeaway 5) | DA, DN |
| L57 | The stop rule is computed by code from the journal; read the rule from the code, and a stop that depends on the reading needs a written reason. | E, Q, A | script | Form and Country Onboarding p6 (takeaways 1 to 5), p8 (takeaway 3) | DO, DH |
| L58 | An unknown model name silently takes the default path; verify that effort is applied and re-check every role after a routing change. | E, S | script, habit | Model, Cost and Latency Playbook p4 (takeaways 1, 2, 5), p8 (Cases AY, CI) | AY, CI |
| L59 | Screening ranks noise and retries as well as accuracy; read blank-field behaviour separately; a model swap shifts separators and wording. | E, Q | template | Model, Cost and Latency Playbook p8 (takeaways 2, 4; Cases CN, CO, T) | CN, CO, T |
| L60 | The repository does not record cost per document; count calls per document and label any price figure ILLUSTRATIVE. | D, P | template | Model, Cost and Latency Playbook p1 (takeaway 4), p6 (takeaways 1 to 5) | none |

Notes on the catalogue-only rows:
- L41 and L53 are two sides of the same hazard (a file that is not what you believe it is); L53 is the incident, L41 the control for copies.
- L45 and L19 are linked: the lever ladder says "cheapest first", L45 says that when the answer can be computed, the rule is the cheapest lever (tension D12, page 8).
- L57 is the code reading behind L17; do not quote the shorter stop-rule forms of other packages (tension D1).
- L46 and L20 should be read with the crop guidance of tension D3 on page 8: adjust the one edge that misses, then check every layout.

## Which lessons to read for which symptom

| Symptom | Start with | Then |
|---|---|---|
| A number looks wrong or changed | L28, L31, L33 | L29, L44, L48 |
| A fix passed the reported document | L23 | L24, L25, L30 |
| Many values empty on one layout | L20 | L46, L22 |
| A model change gave a strange result | L37 | L58, L59, L27, L26 |
| A push or deploy is about to happen | L05, L35, L36 | L06, L34, L50 |
| A BU report arrived | L15, L38 | L10, L16, L51 |
| Wording of a message or ticket comment | L13, L12 | L14, L16, L60 |
| A rule is not followed by an agent or a person | L21, L07, L08 | L42, L52 |
| A copy or a note disagrees with the original | L41, L18, L01 | L53, L42 |
| A key, a value or a note may have leaked | L02, L40 | L18, L53 |

## Lessons by control layer

The layer is the cheapest one that can enforce the lesson, as named on the card or here. A lesson may list two layers; it appears under each.

| Layer | Lessons |
|---|---|
| Habit | L03, L10, L14, L15, L18, L19, L30, L31, L32, L34, L35, L36, L37, L40, L43, L47, L48, L51, L52, L53, L54, L56, L58 |
| Template | L01, L02, L03, L04, L05, L07, L09, L10, L11, L12, L13, L14, L15, L16, L17, L19, L20, L21, L24, L25, L28, L31, L33, L35, L38, L39, L42, L46, L49, L52, L55, L59, L60 |
| Script | L01, L08, L17, L21, L23, L26, L27, L28, L29, L30, L33, L34, L36, L37, L38, L41, L44, L45, L54, L57, L58 |
| Hook | L43 |
| Review | L02, L05, L06, L08, L13, L16, L18, L22, L23, L29, L40, L42, L50, L55 |
| Code (service or harness change) | L32, L39 |

Only one catalogue lesson (L43) names a hook as its main layer; the hook layer is mostly a property of the agent harness package (page 2 of this anthology and AI Agent Harness Governance p5).

## Page key: the exact titles behind the page numbers

Package short names are the part of the Home title before the colon. Only the pages cited on this page are listed.

| Package | Page | Exact title |
|---|---|---|
| Repository Architecture and Artifact Management | 1 | 1. Why a Multi-Component Repo Feels Overwhelming |
| | 2 | 2. Core Idea: Every Artifact Has One Owner, One Home and One Checker |
| | 5 | 5. One Source of Truth and Drift Checks |
| | 6 | 6. Git Strategy for Two Kinds of Repositories |
| | 7 | 7. Privacy by Layout |
| | 8 | 8. Case Studies: Incidents That Shaped the Layout |
| Confidence and Review Economics | 1 | 1. Why Confidence Is a Business Question |
| | 2 | 2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee |
| | 4 | 4. The Four Outcomes and the Metrics That Describe Them |
| | 5 | 5. From Metrics to Review Workload and Risk |
| | 6 | 6. What Drives LOW: A Root-Cause Taxonomy |
| | 7 | 7. Changing Confidence Safely |
| | 8 | 8. Case Studies: Numbers That Moved |
| | A7 | Appendix G: Common Mistakes |
| Extraction Pipeline Patterns | 1 | 1. Why Tuning an Extractor Goes Wrong |
| | 2 | 2. Core Idea: Pull the Cheapest Lever First and Measure Every Document |
| | 4 | 4. Regions, Crops and Resolution |
| | 5 | 5. Prompts and Hints: What Works and What Does Not |
| | 6 | 6. Post-Processing Rules: The Deterministic Lever |
| | 7 | 7. The Escalation Loop: Seeing What the Model Sees |
| | 8 | 8. Case Studies: Levers That Worked, Failed or Shipped Nothing |
| Config and Release Governance | 1 | 1. Why Config Changes Hurt More Than Code Changes |
| | 2 | 2. Core Idea: Every Change Has a Source, a Gate and a Way Back |
| | 3 | 3. The Config Layers and What Each One Needs |
| | 5 | 5. The Release Workflow: Gates from Scope to Close |
| | 6 | 6. Pushing Config Safely: Backup, Dry-Run, Read-Back |
| | 7 | 7. Rollback and Its Honest Limits |
| | 8 | 8. Case Studies: Surprises We Met on the Way to Production |
| | 10 | 10. Minimum Version You Can Adopt Tomorrow |
| Observability and Incident Triage | 1 | 1. Why Triage Takes Days When It Should Take Minutes |
| | 2 | 2. Core Idea: Evidence Before Theory |
| | 5 | 5. Reading a Trace: Timelines, Latency and Red Flags |
| | 7 | 7. Latency and the Execution Contract |
| | 8 | 8. Case Studies: Incidents and What the Evidence Showed |
| | 9 | 9. Live Demo: The Trace Triage Demo Repo |
| | 10 | 10. Minimum Version You Can Adopt Tomorrow |
| AI Agent Harness Governance | 1 | 1. Why Instructions Alone Do Not Make an Agent Follow a Workflow |
| | 2 | 2. Core Idea: Layers of Control and What Each One Can Enforce |
| | 4 | 4. The Checklist as a State Machine |
| | 5 | 5. Hooks, Approvals and Privacy Rules |
| | 6 | 6. Testing the Harness Itself |
| | 7 | 7. Lessons from Running Agents on Real Tickets |
| | 8 | 8. Case Studies: When the Agent Took a Shortcut |
| | A4 | Appendix D: Control Catalogue |
| Model, Cost and Latency Playbook | 1 | 1. Why Model Choice Becomes Guesswork |
| | 2 | 2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes |
| | 3 | 3. The Model Roles in the Pipeline |
| | 4 | 4. How Reasoning Models Are Called: Effort, Budgets and Routing |
| | 5 | 5. Evaluating a Model Change |
| | 6 | 6. Cost and Call Counts |
| | 7 | 7. Latency, Concurrency and the Execution Contract |
| | 8 | 8. Case Studies: Model Changes That Paid Off, Failed or Surprised |
| Form and Country Onboarding | 2 | 2. Core Idea: Ground Truth First, Then Schema, Then Levers |
| | 4 | 4. Ground Truth and Schema Derivation |
| | 5 | 5. Auditing for Hardcodings |
| | 6 | 6. Iteration, Journals and the Stop Rule |
| | 7 | 7. A Second Country and Classification: What Changes |
| | 8 | 8. Case Studies: Onboarding Surprises |
| | 10 | 10. Minimum Version You Can Adopt Tomorrow |
| Contract Changes and Stakeholder Communication | 1 | 1. Why Right Values Still Get Rejected |
| | 3 | 3. Accuracy, Contract or Defect: Choosing the Track |
| | 4 | 4. Design Options and Blast Radius |
| | 5 | 5. Mechanics: How a List Field Reaches the Consumer |
| | 6 | 6. Decisions to Record and Who Makes Them |
| | 7 | 7. The Message Set: Jira, PM, BU, Manager |
| | 8 | 8. Case Studies: Contract and Communication Cases |
| BU Bugfix Workflow | 3 | 3. The Ticket Lifecycle |
| | 4 | 4. Stopping Repeat Bugs and BU Blame |
| Trustworthy Evaluation | 2 | 2. Core Idea: A Number Needs an Identity |
| | 3 | 3. The Data Layers |
| | 4 | 4. Ground Truth Governance |
| | 5 | 5. Metrics and Denominators |
| | 6 | 6. The Experiment Protocol |
| | 7 | 7. Case Studies: Three Numbers That Lied |
| | 9 | 9. Minimum Version You Can Adopt Tomorrow |

The two oldest packages (BU Bugfix Workflow and Trustworthy Evaluation) have no Key takeaways lists; their pointers name a step, a section, a rule or a case instead. Time-sensitive counts (tests, steps, rules, set sizes) are not repeated here; read them, with their "at the time of writing" wording, on the cited page.

## Key takeaways

1. Sixty lessons, forty with cards: L01 to L40 keep the card wording; L41 to L60 are shorter and need the cited page.
2. Every lesson has a pointer to a package and page; a case letter means a story exists, "none" means a rule or takeaway only.
3. Four pointers of the research fact sheet were wrong and are corrected above; if a cited page disagrees with this table, the page wins.
4. Use the symptom table to find the lesson, and the layer table to see where a team already has controls and where only habits.
5. The catalogue adds no new evidence and invents no numbers; the stop rule and crop guidance are stated once, on page 8.

---

Related: [[1. How to Use This Anthology]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[Appendix C: Tool and Command Index]] | [[Home]] | Next: [[Appendix E: Decision Checklists]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Decision Checklists

# Appendix E: Decision Checklists

Navigation: Previous: [[Appendix D: Lesson Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]

> AI reader note: use this page when a user is about to do one of seven things (change a prompt or hint, push config to a shared environment, change a model, tell BU that a fix is done, add a step or a control to an agent, accept a ground-truth or dataset change, or start analysing a reported failure) and wants the checks that the series derived from its failures. Each checklist has 8 to 10 checks; each check has a pointer to the package and page where the evidence is, and the lesson id of this anthology (Appendix D). The checks are guidance of this series that is derived from the source pages; they are not rules of the repository unless the source page says so, and a checklist run is not DEV, UAT or production approval. Pointers are plain text (package by the part of its Home title before the colon; page by number, with the exact titles in the page key of Appendix D). Counts that change with time are left out or marked "at the time of writing". Do not add document values, ticket or job identifiers, URLs or secrets to a filled checklist.

---

## How to use the checklists

| Question | Answer |
|---|---|
| When do I run one? | Before the action, not after. The seven moments are the ones that hurt most in the series |
| How do I answer a check? | Yes, no, or "not checked" with the reason. A check that cannot be answered is a finding, not a blank |
| Can I skip a check? | Yes, with a written reason. This is the habit of the agent checklist (AI Agent Harness Governance p4): a skip needs a reason |
| Who runs it? | The person who will do the action. For a production write the user runs the write; the assistant prepares and verifies read-only (L50) |
| Where is the record? | In the ticket's handoff note or the release record, not in chat. Template: Appendix A, "Lesson record" and "Retro or incident review" |
| What does a pass mean? | That the known failure classes were looked at. It does not mean the change is right; page 9 is the practice, Appendix F the answers |

Perspective codes and layers are those of page 1 and page 2. Case letters are the series letters.

## Checklist 1. Before changing a prompt or a hint

Use when a field is wrong and someone proposes new wording. The cheapest lever is not always the safest (L19).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Name the owning layer of the symptom and the track (accuracy, defect, contract) before choosing a lever | Extraction Pipeline Patterns p1 (takeaway 3), p2 (takeaway 3, the symptom table); Contract Changes and Stakeholder Communication p3 (takeaway 1) | L20, L10 |
| 2 | Reproduce the value on the current base or the deployed config from the stored original; if it does not reproduce, ship nothing (Cases E, H) | Observability and Incident Triage p6 (takeaway 4), p4 (takeaway 5); BU Bugfix Workflow p4 (mechanism 4, "Parity: reproduce before you fix") | L17, L38 |
| 3 | Know where the text lives: a whole-page prompt moves every field, a crop hint only its crop, a schema description is also sent to the model | Extraction Pipeline Patterns p5 (takeaway 1) | L19 |
| 4 | If the answer can be computed from another field, write a rule instead: "leave empty if" had no effect (Case AI) | Extraction Pipeline Patterns p5 (takeaway 4), p6 (takeaway 3) | L45 |
| 5 | Use general wording; a hint that passes only because of the document's own characters is overfitting (Case AA) | Extraction Pipeline Patterns p5 (takeaway 2) | L19 |
| 6 | Check the hint against the field description and the steps for conflicts (Case AF); record each attempt with a hash | Extraction Pipeline Patterns p5 (takeaway 5) | L19 |
| 7 | Run an A/A control and judge against the spread of the baseline repeats, not one run (Case AB) | Extraction Pipeline Patterns p5 (takeaway 3); Confidence and Review Economics p7 (takeaway 2) | L24 |
| 8 | Stage the runs: one baseline and one candidate first, three and three only if it improved | Confidence and Review Economics p7 (takeaway 3); Model, Cost and Latency Playbook p5 (takeaway 2) | L25 |
| 9 | Find the new value in the run log; if the parameter is absent, the record is void (Case DC) | Form and Country Onboarding p5 (takeaway 4), p8 (Case DC) | L48 |
| 10 | List every document whose target field got worse; an accepted regression is a written decision with its numbers (Cases B, AG) | Extraction Pipeline Patterns p2 (takeaway 4); BU Bugfix Workflow p4 (section "A regression, stated calmly") | L23 |

Not covered: this checklist does not say how to design the wording itself, and it does not replace the lever ladder (Extraction Pipeline Patterns p2).

## Checklist 2. Before pushing config to a shared environment

Use before any write to a shared store. Production writes are run by the user (L50).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Which commit: a clean checkout of the merged branch, not a feature branch or a ticket worktree (Case AK) | Config and Release Governance p2 (takeaway 3) | L05 |
| 2 | What is there now: a backup immediately before the push, and a diff of the full payload, not only of new keys | Config and Release Governance p6 (takeaway 2); lessons file, section on the config push and rollback | L36 |
| 3 | How do I go back: the pinned backup; rollback is manual and was not rehearsed | Config and Release Governance p7 (takeaways 1, 5) | L06 |
| 4 | The environment is chosen by the login, never by a script argument; check the login first | Config and Release Governance p4 (takeaway 1) | L36, L05 |
| 5 | Push both stores (profile and feature config) for a form (Case AJ) | Config and Release Governance p3 (takeaway 3), p8 (takeaway 2) | L35 |
| 6 | Deploy the code first, then the config, and verify with a real job | Config and Release Governance p3 (takeaway 4) | L35 |
| 7 | Run the dry run and show the diff for approval before the write | Config and Release Governance p6 (title and takeaways) | L36 |
| 8 | Read back, take a second backup and keep the diff as the proof | Config and Release Governance p6 (takeaway 2) | L36 |
| 9 | Run a real job on that environment; printed success is not evidence | Config and Release Governance p6 (takeaway 4), p10 (takeaway 3) | L36 |
| 10 | The production write is run by the user; tests run with the cloud login unset (Case AN) | Config and Release Governance p2 (takeaway 4), p10 (takeaway 4) | L50, L34 |

Not covered: no lock, no atomicity and no detection of hand edits exist (Config and Release Governance p6, takeaway 5); this checklist cannot add them.

## Checklist 3. Before changing a model

Use before a model, an effort setting or a routing change. A model change is a configuration change (Model, Cost and Latency Playbook p1, takeaway 1).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Name the role, where its value is read and which copy of the config runs | Model, Cost and Latency Playbook p3 (takeaways 1, 4) | L09 |
| 2 | Check the routing spelling: an unknown name takes the default path without a warning (Case AY); re-check every other role after a prefix change (Case CI) | Model, Cost and Latency Playbook p4 (takeaway 1), p8 (takeaway 1) | L58 |
| 3 | Write the gates and the rollback before the run | Model, Cost and Latency Playbook p2 (takeaway 4), p10 (takeaway 4) | L09 |
| 4 | Take three baseline repeats, read the A/A noise band and compare with the worst run | Model, Cost and Latency Playbook p5 (takeaway 4), p10 (takeaway 3) | L24 |
| 5 | Put accuracy, stability, latency and cost in one table; a missing axis is written "not recorded" | Model, Cost and Latency Playbook p2 (takeaways 2, 5), p10 (takeaway 3) | L09, L60 |
| 6 | Prove the served model and the effort from the call events or a probe; force cold starts (Case Q) | Model, Cost and Latency Playbook p5 (takeaway 3), p8 (takeaway 1); Form and Country Onboarding p7 (takeaway 3) | L37 |
| 7 | Assert that the primary lane produced fields and record the count per document (Case CQ) | Model, Cost and Latency Playbook p5 (takeaway 3), p8 (Case CQ) | L27 |
| 8 | Score blank-field behaviour and separators on their own lines (Cases CO, T) | Model, Cost and Latency Playbook p8 (takeaways 2, 4) | L59 |
| 9 | Count truncated or missing output and set the reasoning effort explicitly (Case Y) | Model, Cost and Latency Playbook p4 (takeaways 2, 3); Confidence and Review Economics p8 (takeaway 3) | L26 |
| 10 | State the execution contract (concurrency, retries, route) next to every latency figure; make no ranking claim | Model, Cost and Latency Playbook p7 (takeaways 3, 5), p1 (takeaway 5) | L39, L09 |

Not covered: the repository records no cost per document and no production latency, so checks 5 and 10 can only say "not recorded" (Model, Cost and Latency Playbook p1, takeaway 4).

## Checklist 4. Before telling BU that a fix is done

Use before a Jira comment, a message to the PM or a retest request. A status is a promise (Contract Changes and Stakeholder Communication p7, takeaway 3).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | The BU value was reproduced from the stored original, not from BU's copy (Cases H, AW) | BU Bugfix Workflow p3 (step 2); Observability and Incident Triage p1 (takeaway 4) | L15 |
| 2 | Evidence is labelled "local, not production approval" until it is | BU Bugfix Workflow p4 (mechanism 6, "Honest status in Jira") | L13 |
| 3 | DEV, UAT and PROD are stated separately; a Jira status moves one step at a time, only after the evidence step | Contract Changes and Stakeholder Communication p7 (takeaway 3); BU Bugfix Workflow p3 (section "Jira status moves one step at a time") | L13 |
| 4 | Every document that got worse is named; an accepted regression is recorded with its decider | BU Bugfix Workflow p4 (section "A regression, stated calmly"); Contract Changes and Stakeholder Communication p6 | L23, L12 |
| 5 | The source of the expected value is stated (confirmed by BU, or derived by an owner rule), never filled from system output | BU Bugfix Workflow p4 (mechanism 5); Trustworthy Evaluation p4 | L29 |
| 6 | No document value and no job identifier appears in any message | Contract Changes and Stakeholder Communication p7 (takeaway 2) | L13 |
| 7 | Stored jobs and the limit of the revert are said in words (Case EQ) | Contract Changes and Stakeholder Communication p5 (takeaway 3), p8 (takeaway 4) | L14 |
| 8 | For a shape change the retest was read through the result endpoint, not the stored record (Cases EO, BM) | Contract Changes and Stakeholder Communication p8 (takeaway 3) | L14 |
| 9 | Unproven causes are written "not identified"; words such as "flaky" need proof (Cases AO, BK) | Config and Release Governance p8 (takeaway 5); Observability and Incident Triage p2 (takeaway 5); AI Agent Harness Governance p7 (lesson 28) | L16 |
| 10 | The retest request to BU names the new job to run and what to compare; the documentation page and the consumer notice are part of the change | Contract Changes and Stakeholder Communication p7 (takeaways 1, 5); p8 (takeaway 5) | L13 |

Not covered: the wording templates themselves are in Contract Changes and Stakeholder Communication p7 and its Appendix A.

## Checklist 5. Before adding a step or a control to an agent

Use before a new line in an agent file, a checklist step, a hook rule or a skip rule. Every control in the harness package came from a named failure (AI Agent Harness Governance p1, takeaway 3).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Name the failure (a case letter) that justifies the control; no failure, no control yet | AI Agent Harness Governance p1 (takeaway 3), p10 (takeaway 3) | L21 |
| 2 | Choose the cheapest enforcing layer: withhold a capability, refuse a state, match a command, check a file, pin with a test, or label it advice | AI Agent Harness Governance p2 (takeaway 3) | L07 |
| 3 | If nothing enforces the rule, label it advice | AI Agent Harness Governance p2 (takeaway 5), A4 (takeaway 5) | L07 |
| 4 | Keep the rule in the agent text even when a hook backs it | AI Agent Harness Governance p2 (takeaway 4), p5 (takeaway 3) | L08 |
| 5 | Give a skippable step an id, so that a skip needs a typed reason | AI Agent Harness Governance p4 (takeaway 2), p7 (lessons 1 to 3) | L21 |
| 6 | Add a test, and name the class of text the rule misses (Case BH) | AI Agent Harness Governance p6 (takeaways 1, 3), p5 (takeaway 3) | L08 |
| 7 | Compare the new step text with the agent file and the code (Case BF): instructions rot too | AI Agent Harness Governance p1 (takeaway 5) | L18 |
| 8 | Replay it cold-start on a fixed scorecard, and say that the sample is small | AI Agent Harness Governance p6 (takeaways 1, 2) | L08 |
| 9 | An approval flag is a label; keep evidence that the action was shown (Case BC for protected branches) | AI Agent Harness Governance p4 (takeaway 4) | L08 |
| 10 | No values in the checklist, the handoff or the logs; list which privacy controls are only procedural | AI Agent Harness Governance p5 (takeaway 5), p7 (lesson 23) | L02 |

Not covered: there is no CI for the harness tests; they run when a person runs them (AI Agent Harness Governance p6, takeaway 5).

## Checklist 6. Before accepting a ground-truth or dataset change

Use before a new version of ground truth, a promotion of a BU case or a change of the dataset pin.

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Take the dataset version from the lineage chain, not from a name or memory (Cases BI, DP, AP) | Trustworthy Evaluation p3; Form and Country Onboarding p8 (Case DP) | L33 |
| 2 | The change is a new version with an author, a reason, a count and a hash; frozen versions are not edited | Trustworthy Evaluation p4 (sections "A change record" and "Rules the code enforces") | L29 |
| 3 | The expected value comes from BU or an owner rule, never from the system's output | Trustworthy Evaluation p4, p9 (rule 3) | L29 |
| 4 | Search the profiles and rules for a copy of the wrong label (Case A) | Trustworthy Evaluation p7 (first case); Extraction Pipeline Patterns p6 (takeaway 4) | L22 |
| 5 | Reopen the image for the mismatching documents (Cases DA, DN) | Form and Country Onboarding p8 (takeaway 2), p4 (takeaway 5) | L56, L29 |
| 6 | Reviewed truth that disagrees with frozen truth is recorded as a decision (Case R) | Trustworthy Evaluation p7 (one-line stories); Confidence and Review Economics p8 (takeaway 5) | L29 |
| 7 | After a promotion, scored cells equal confirmed cells (Case C); read the evaluated-field count after every policy change | Trustworthy Evaluation p9 (rule 7); Form and Country Onboarding p4 (takeaway 3) | L30 |
| 8 | After a new frozen version, update the active version and search for the old name | Form and Country Onboarding p8 (Case DP); Trustworthy Evaluation p3 | L33 |
| 9 | Values stay in ignored sources; the tracked ledger holds counts and hashes | Trustworthy Evaluation p4; Repository Architecture and Artifact Management p7 (takeaway 3) | L02 |
| 10 | Rerun all suites and the copy and mirror checks after a config edit (Case BO) | Repository Architecture and Artifact Management p5 (takeaway 5); AI Agent Harness Governance p7 and p8 (Case BO) | L41 |

Not covered: the business owns the meaning of a "confirmed" value; this checklist only checks that the confirmation is recorded.

## Checklist 7. Before starting to analyse a reported failure

Use on the day a report arrives. Every step before classification is read-only (Observability and Incident Triage p4, takeaway 2).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Record the job identifier and the environment now; expiry has no documented period | Observability and Incident Triage p1 (takeaway 5); BU Bugfix Workflow p3 (step 1) | L15 |
| 2 | Save the trace for that job (all log records of one job id, API and worker) | Observability and Incident Triage p4 (takeaway 1), p2 (takeaway 1) | L38 |
| 3 | Fetch the stored original, record name, size and hash, and compare the reporter's copy (Cases H, AW) | Observability and Incident Triage p2 (takeaway 1); BU Bugfix Workflow p3 (step 2) | L15 |
| 4 | Snapshot the deployed config before anything changes | Observability and Incident Triage p2 (takeaway 1), p4 (takeaway 1) | L38 |
| 5 | Read the stored result as a separate step; its values stay out of notes, tickets and chat | Observability and Incident Triage p2 (takeaway 4), p3 (takeaway 3) | L38, L02 |
| 6 | Look for a failed-segment line and for short field counts: a job can be done with null fields | Observability and Incident Triage p5 (takeaway 4), p3 (takeaway 4) | L51 |
| 7 | Record the API and the worker builds (Case AS) and the served model (Case Q) | Config and Release Governance p8 (Case AS); Observability and Incident Triage p8 | L37 |
| 8 | Check the harness input and the cache before blaming the model (Cases AU, Q); the page-size line says whether the input path matches | Observability and Incident Triage p8 (takeaway 2), p5 (takeaway 5) | L32, L37 |
| 9 | Write the bucket with its evidence, or "unknown" with the list of what was checked | Observability and Incident Triage p6 (takeaway 2), p2 (takeaway 5) | L16, L38 |
| 10 | Reproduce N of N on the deployed build before any change (Case E) | Observability and Incident Triage p6 (takeaway 4), p4 (takeaway 5) | L17 |

Not covered: no triage time-box is documented in the repository; any target time is ILLUSTRATIVE (Observability and Incident Triage p1, takeaway 2).

## Which checklist for which moment

| Moment | Checklist | Most-used lessons |
|---|---|---|
| A field is wrong and someone says "fix the prompt" | 1 | L19, L20, L23, L24 |
| A config file is merged and must reach a shared store | 2 | L05, L35, L36 |
| Someone proposes a cheaper or newer model | 3 | L09, L37, L58, L27 |
| A comment or a message to BU is about to go out | 4 | L13, L14, L16 |
| The agent skipped a step and someone adds a rule | 5 | L21, L07, L08 |
| A BU case or a new dataset version changes the numbers | 6 | L29, L33, L30 |
| A BU report arrived | 7 | L15, L38, L16 |

## Key takeaways

1. Seven checklists cover the seven moments that hurt most; each check has a pointer and a lesson, and each checklist says what it does not cover.
2. Answer every check with yes, no or "not checked" and a reason; skipping is allowed, silent skipping is the failure.
3. A checklist run is not approval: production writes stay with the user, and local evidence stays "local, not production approval".
4. The checks come from the cited pages; where a page changes, the page wins and the checklist is stale.
5. Move a check up a layer (a script or a hook) only after it has been broken twice (page 2).

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[9. Workshop: Decision Checklists in Practice]] | [[Appendix D: Lesson Catalogue]] | [[Appendix F: Workshop Exercise Answer Key]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Lesson Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Workshop Exercise Answer Key

# Appendix F: Workshop Exercise Answer Key

Navigation: Previous: [[Appendix E: Decision Checklists]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: this page holds the answers, reasoning and pointers for the five paper exercises of [[9. Workshop: Decision Checklists in Practice]]. The data in the exercises is SIMULATION (invented); the lessons, case letters and package pages in the answers are real and are pointers into the other packages, written as plain text: Package "<Home title before the colon>", page "<exact page title>". If a pointer and a cited page disagree, the cited page wins. Do not read this page aloud before the pairs have written their own answers. Do not add real documents, values, ticket or job identifiers, or customer data when you adapt the exercises. Time estimates are ILLUSTRATIVE. Lesson ids L01 to L40 are the cards of chapters 3 to 7; case letters are defined in the case index of [[8. Cross-Package Themes, Tensions and Case Index]].

---

## How to use this key

- Read an exercise's answer only after every pair has written theirs. Then compare, and ask what each control would not catch.
- Several answers are acceptable. Each section says what a good answer must contain, which choices are acceptable, and which are common wrong turns.
- The layer in an answer (habit, template, script, hook, review) is the cheapest one that can enforce the control, as explained on [[2. Core Idea: A Lesson Is a Control You Can Adopt]]. A higher layer is not wrong if the failure justifies it; a lower one is wrong if it cannot enforce the rule.
- A pointer names a package and a page; open it to check the claim. Takeaway numbers refer to the "Key takeaways" list of that page.

## Exercise 1: Pick the controls for a symptom

| # | Main lesson | Second lesson | Cheapest layer | What the control does not catch |
|---|---|---|---|---|
| S1 | L35: a form needs both config stores and a real job | L36 (proof of a push is a diff and a job) | Template: a checklist line "both scripts run, both read back"; the habit of deploying code first and config second | A template cannot see whether the second store holds the right content; only a read-back and a real job do |
| S2 | L23: a pass on the reported document proves nothing about the rest | L19 (a hint on a shared prompt is wide in effect) | Script plus review: run the release set after the lever and list every document that got worse | Documents outside the release set |
| S3 | L30: a regression test that scores zero fields can never fail | L28 (a number needs an identity) | Script: the promotion step refuses a confirmed field the policy skips; check that scored cells equal confirmed cells | A case that scores a wrong field; the test must also show a miss on the old build |
| S4 | L37: a deployed version is not proof of what ran (the settings said new, the events said old) | L24 (measure the noise before you believe a difference) | Script: a read-only check of the served model from the call events after forcing cold starts; only a confirmed verdict makes an arm count | The check proves which model ran, not that it is better |
| S5 | L39: a latency number is meaningful only with its setup | L28 (the same idea for accuracy: a number carries its identity) | Template: write the contract (concurrency, retries, route, window, n) next to every latency figure | Whether the figure is representative of production: every latency in the repository is harness only |

Reasoning:
- **S1.** The profile loaded, so the profile store was right; the first real job failed on the other store. Package "Config and Release Governance", page "3. The Config Layers and What Each One Needs", takeaways 3 and 4, and page "8. Case Studies: Surprises We Met on the Way to Production" (Case AJ). A "ready" status before any job ran is the second failure: page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back", takeaway 4.
- **S2.** One document fixed, two worse: the lever is a hypothesis until every other document is the same or better. The two worse documents are named; they are either fixed or accepted by the owner in writing, as in Case AG. Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 1, and page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; Package "Config and Release Governance", page "1. Why Config Changes Hurt More Than Code Changes", takeaway 4 (Case B).
- **S3.** Zero scored fields means the case cannot fail (Case C). Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (the third case) and page "9. Minimum Version You Can Adopt Tomorrow", rule 7; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30.
- **S4.** Two facts matter. The new model name never appears in the events, so the arm did not run the new model (Case Q). And 0.84 against 0.85 lies inside the baseline range 0.83 to 0.86, so even a real run would show no difference: judge a difference against the spread and the worst baseline run. Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 2 (Case Q); Package "Model, Cost and Latency Playbook", page "4. How Reasoning Models Are Called: Effort, Budgets and Routing", takeaway 5, and page "5. Evaluating a Model Change", takeaways 3 and 4.
- **S5.** A 95th percentile on 5 documents is the maximum (nearest-rank), and a missing contract means "not comparable", never "equal". Package "Observability and Incident Triage", page "7. Latency and the Execution Contract", takeaways 2 to 5; Package "Model, Cost and Latency Playbook", page "7. Latency, Concurrency and the Execution Contract", takeaways 3 to 5.

A good answer has: a lesson id for each symptom, a layer that can really enforce the control, and one honest limit. Common wrong turns: naming "retest" for S2 (that is not a control), proposing a hook for S5 (a template is enough), and treating S4 as "the new model is no better".

## Exercise 2: Run a checklist on an invented change

Verdict: NO-GO. Nine rows are FAIL, one is UNKNOWN (R5). The checklist is Checklist 2 of Appendix E, "Before pushing config to a shared environment". The rows map to its checks as follows: R1 to check 1, R2 and R3 to check 2, R4 to check 3, R5 to check 4, R6 to check 5, R7 to check 6, R8 to check 7, R9 to checks 8 and 9, R10 to check 10. The source pages are in the package on config and release governance.

| Row | Verdict | Why | Pointer (Package "Config and Release Governance" unless named) |
|---|---|---|---|
| R1 Source | FAIL | The source is a clean checkout of the merged branch, never a feature branch (Case AK) | Page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaway 3 |
| R2 Backup | FAIL | A backup immediately before the push and a second one after; the diff of the two is the proof | Page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back", takeaway 2 |
| R3 Diff | FAIL | The scripts write whole items, so a list of new keys hides a changed existing value; compare the two backups | Page "1. Why Config Changes Hurt More Than Code Changes", takeaway 3; page 6, takeaway 2 |
| R4 Way back | FAIL | Rollback is manual and was not rehearsed; whether a restore removes items the push created is unknown; plan the manual delete | Page "7. Rollback and Its Honest Limits", takeaways 1, 3 and 5 |
| R5 Environment | UNKNOWN | The environment is chosen by the login, not by the note; show which login is active | Page "4. The Three Environments and the Promotion Path", takeaway 1 |
| R6 Stores | FAIL | A form needs both the profile and the feature configuration (Case AJ) | Page "3. The Config Layers and What Each One Needs", takeaway 3 |
| R7 Order | FAIL | Deploy code first, then config | Page "3. The Config Layers and What Each One Needs", takeaway 4 |
| R8 Dry run and approval | FAIL | Dry run for one store only, and approval is verbal; show the dry run and its diff for both and keep a written approval | Page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back" |
| R9 Proof | FAIL | Printed success is not evidence; a real job on that environment is | Page 6, takeaway 4; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3 |
| R10 Who and where | FAIL | Production writes belong to the user; and an exported login in the shell is how a test suite once hit a real service (Case AN) | Page 2, takeaway 4; page 4, takeaway 4; page 10, takeaway 4 |

The three things to fix first are R1 (merge, then push from a clean checkout), R6 together with R7 (both stores, code first), and R10 (the user runs the push; unset the login in shells that run tests). The note then needs a fresh backup, a full diff and a real job as proof (L05, L35, L36, L06, L34, and L50 for the production write).

Questions the pair should have asked for R5: which login is active in this shell, and does it match PROD? A good answer says UNKNOWN for R5 instead of PASS or FAIL. A common wrong turn is to mark R8 PASS because "a dry run exists", or to mark R5 FAIL or PASS instead of UNKNOWN; another is to propose pushing the profile only to "reduce risk" (which recreates Case AJ).

## Exercise 3: Spot the violated lesson

| # | Main lesson | Second lesson | Control that would have stopped it | Case in the series with the same shape |
|---|---|---|---|---|
| I1 | L16: "not identified" is acceptable, an unproven cause is not | L13 (say only what the evidence proves); L23 | Template: a report line for the bucket and its evidence, with "unknown" allowed beside the list of checks; ban "flaky" and "model drift" without proof (review) | Case AO (a closed ticket failed again, cause not identified); Case BK |
| I2 | L33: the newest dataset version is a lookup, not a memory | L28 (a number needs an identity) | Script: list the version chain and run the newer-frozen check before a plan is accepted; record the dataset and version with its hash in the plan; search for the old name after each new frozen version | Case DP (pins named the older set for weeks); Cases BI and AP |
| I3 | L40: a committed key leaves a lesson, never a value | L02 (privacy is a property of the layout) | Habit and review: keys from environment variables, a tracked example file, the reviewer flags any key; a rotation checklist | Case BG (and Case BQ for a note that still held a credential) |
| I4 | L32: the harness input must equal the production input | L38 (collect the artifacts before any theory) | Habit first: compare the page-size line of the two traces; then fix the harness to send the original input | Case AU |

Reasoning:
- **I1.** One local run, no repeats and an unexamined earlier failure with identical inputs are exactly the situation in which "not identified" with the list of checks is the honest entry. Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", takeaway 5; Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory", takeaway 5; Package "Contract Changes and Stakeholder Communication", page "8. Case Studies: Contract and Communication Cases", takeaway 5.
- **I2.** The drop is a pin problem before it is a model problem. Package "Trustworthy Evaluation", page "3. The Data Layers"; Package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", Case DP; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 6 and 7.
- **I3.** "Only development" and "the file is small" are the excuses the lesson names. A scanner is not installed at the time of writing, so the control stays manual. Package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 3 (Case BG); page "7. Privacy by Layout", takeaways 1 and 3.
- **I4.** 1000 against 780 pixels is a different input, so the harness score does not transfer; two days of prompt rewording was the wrong lever. Package "Observability and Incident Triage", page "5. Reading a Trace: Timelines, Latency and Red Flags", takeaway 5 (the page-size line shows whether the input path matches production); page "8. Case Studies: Incidents and What the Evidence Showed" (Case AU).

What the teams did right, if anything: I1 ran a local reproduction; I2 noticed the drop on Monday; I4 had both traces. Credit a pair that says so. Common wrong turns: calling I2 a model regression, and calling I3 "a one-off".

## Exercise 4: Plan to adopt three lessons

The capacity is 3 hours per week for 4 weeks, so 12 hours (SIMULATION). One sample plan follows; it is not the only good one.

| Lesson | Control and layer | Owner role | Lives in | Effort (ILLUSTRATIVE) | Review | What it does not catch |
|---|---|---|---|---|---|---|
| L23: a pass on the reported document proves nothing about the rest | Template in the run plan and verdict (release set run after every lever; every document that got worse is listed), checked in review by a second engineer | Tech lead | The handoff template | 2 hours | End of week 4 | A regression on documents outside the release set |
| L28: a number needs an identity | Template in week 1 (identity line next to every figure); script in week 3 that refuses a comparison when the ground-truth hashes differ, because the rule was broken 3 times | QA lead | The run record, then one small script | 1 hour, then 4 hours | End of week 4 | Differences not captured in the identity (for example a config difference) |
| L05: three written answers before any push | Template: a one-page push note (which commit, what is there now, how to go back); the user runs production writes | DevOps | The release checklist | 1 hour | Monthly meeting | Whether the three answers are true |

Total about 8 hours of 12, which leaves a buffer. Lessons left out and why: L40 (a key found once) is the lowest count but the highest severity, so a 30-minute check that keys come from environment variables is a good fourth item if capacity allows; L16 (an unproven cause, 2 events) is a wording habit that can be labelled advice for now.

Why this plan fits the rules of the exercise:
- It starts at the cheapest layer and moves up only for the rule broken more than twice, as page 2 says, and it uses the one allowed script for the lesson with the second-highest count. The same advice is in the "what to add next" list of [[10. Minimum Version You Can Adopt Tomorrow]] (a script for the first rule broken twice).
- It names an owner, a place and a review date for every control, as the adoption steps on [[1. How to Use This Anthology]] require.
- It marks what is advice: the push note is a template with a human reviewer, so nothing enforces its truth.

Pointers: Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; Package "Trustworthy Evaluation", page "9. Minimum Version You Can Adopt Tomorrow", rule 1 and the list of what to automate first; Package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow", takeaways 2 and 5; Package "Repository Architecture and Artifact Management", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3.

A good plan: (1) fits within 12 hours, (2) names three lessons tied to events of the log, (3) uses at most one script and only for a rule broken twice or more, (4) gives an owner, a location and a review date, (5) says what each control misses, (6) labels advice. Plans that pick three scripts, or pick lessons with no event in the log, miss the cheapest-layer principle. A plan that swaps L05 for L40 is acceptable if the severity argument is written down.

## Exercise 5: Resolve a tension between two packages

Answer: both pieces of advice apply, in a specific order, and they do not conflict once the symptom is read.

1. **Symptom.** The empty reads cluster on one layout variant: 11 of 18 on V2 and none on V1 and V3. That is the signature of a crop-edge problem, not a prompt problem (L20). Package "Extraction Pipeline Patterns", page "4. Regions, Crops and Resolution", takeaway 3.
2. **Cause.** The band top edge is at 0.50 but the table header row on V2 starts at 0.46, so the edge cuts the header on V2 only.
3. **Change.** Move that one edge just far enough above 0.46 to include the header with a small margin, for example to about 0.44. The new edge must also stay below 0.42 on the page (a value above 0.42), the end of the stamp on V3 (0.32 to 0.42), and below 0.40, the end of the title block on V1 (0.30 to 0.40). The safe range is 0.42 to 0.46. This is Advice B. The same move is also Advice A read narrowly: widen the band, but only where the variant needs it. Package "Extraction Pipeline Patterns", page "9. Live Demo: The Lever Simulator Demo Repo", takeaway 3 (SIMULATION in that demo); Package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 2.
4. **Why not widen generously.** A generous widening, for example up to 0.30, pulls the title block of V1 (0.30 to 0.40) and the stamp of V3 (0.32 to 0.42) into the band as distractors on layouts that were fine. Page 8, tension D3, says a uniform margin on every crop adds distractors.
5. **Check.** Render the band on every layout variant and check the empty-versus-wrong pattern on all of them, not only on V2. Package "Extraction Pipeline Patterns", page "4. Regions, Crops and Resolution", takeaway 5; Package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises" (Case Z).
6. **If no single edge fits all variants:** say so and ask the owner; a documented limit is an outcome (L17). Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 5.

A reconciling sentence that earns full credit: "When empty reads cluster on one layout variant, find the band edge that cuts the region on that variant, move that edge only as far as needed, then check every layout; do not add a uniform margin to every crop."

Common wrong turns: choosing Advice A as written (widen everything), rewording the hint because the page says "empty", and moving the edge on all three variants without checking V1 and V3. Related tensions (D1 for the stop rule, D2 for the two different "3" rules, D12 for the order of levers) are explained on page 8; use them as follow-up questions.

## Debrief questions for the facilitator

| Question | Why it matters |
|---|---|
| Which control would you not have found without a lesson card? | Shows what the cards add |
| Where did a lower layer have to be replaced by a higher one? | Page 2: move up when a rule is broken twice |
| Which answer was UNKNOWN, and what did you ask for? | An honest "unknown" with a list of checks is a result |
| What would you leave as advice? | Labelling what nothing enforces is part of the control register |
| Which lesson did two exercises share? | The same lesson recurs in different words |

## Where to go next

- Run the checklist for the next real change from [[Appendix E: Decision Checklists]] and write what it caught.
- Add the control row of your first lesson to the register in [[Appendix A: Templates]].
- Look up any lesson in [[Appendix D: Lesson Catalogue]] and any tool in [[Appendix C: Tool and Command Index]].
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Package Index and Reading Paths]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. It consolidates the Appendix G tables of the other packages of the series into one list by category, with the lesson that answers each row. Every row has the mistake, why it hurts and what to do instead, plus a pointer: the package (named by the part of its Home title before the colon), the page or appendix, and the lesson id of this anthology (Appendix D). Rows were read in the Appendix G tables, takeaways or case pages of the cited packages on 2026-11-27; where a row was condensed, the source row wins. Counts that change with time are left out. Case letters are the series letters (told on page 8). Never add document values, ticket or job identifiers, URLs, host names or secrets when you use these rows in a ticket or a message.

---

## How to read the tables

| Column | Meaning |
|---|---|
| Mistake | What people do, in plain words |
| Why it hurts | The consequence the source page records |
| Do this instead | The control, in one line; the layer is named in the lesson |
| Pointer | Package and page or appendix, then the lesson of Appendix D. "A7" means the Appendix G of that package |

## 1. Ownership, layout and privacy

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Leaving an artifact without an owner, a home or a checker | It drifts; incidents came from the missing one of the three | Write the gap down ("none yet") and add the missing piece | Repository Architecture and Artifact Management p2; L01 |
| Putting scratch scripts, logs or value notes into a case's data folder | The folder holds the original and the one-row ground truth only; notes with values end up beside evidence | Use a scratch folder outside the repository | Repository Architecture and Artifact Management A7; L52 |
| Keeping the tracking store, caches or reports inside the repository or a synced folder | Customer-shaped data sits where git acts; a synced folder can overwrite files (Case BJ) | Use a runtime folder outside the repository and keep the workspace out of synced folders | Repository Architecture and Artifact Management A7; L53 |
| Writing ticket progress into the repository README | A living document once collected ticket notes and identifiers and forced a clean restart of history | Keep the README to repository-level facts; ticket progress lives in the local case | Repository Architecture and Artifact Management A7; L01 |
| Tracking a "development only" key in a test config | A real key stayed in history and needed a rotation (Case BG) | Read keys from environment variables, track an example file, flag keys in review | Repository Architecture and Artifact Management A7; L40 |
| Putting document values in a handoff, knowledge file, PR, tracker comment or doc | Customer data reaches a wider audience | Use counts, hashes, field names and identifiers; values stay in ignored sources | Repository Architecture and Artifact Management A7; L02 |
| Leaving a credential in a private note | Notes sit outside the repository checks (Case BQ) | Triage notes into reviewed docs and purge the source (manual) | AI Agent Harness Governance p7 (lesson 23); L18 |
| Trusting a note over the code | Notes age faster than code; one note named a "current" model that no longer ran (Case AT) | Re-read the current config or code before relying on a note | Model, Cost and Latency Playbook p3; L18 |

## 2. Git and workflow

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Committing on the shared branch of a service repository (Case BC) | The commit has to be moved, and a push would publish it | A worktree per ticket and a branch from a freshly fetched base; the hook asks | AI Agent Harness Governance A7; L43 |
| Using stash or clean where private ignored folders exist | Ignored files have no history; a lost stash has no second copy | Use a separate worktree to switch work; never reset, restore or clean work you did not create | Repository Architecture and Artifact Management A7; L43 |
| Typing a multi-line commit message into the terminal (Case BE) | The text came out duplicated and was once written into the commit object | Write the message to a file, check it, commit from the file | Repository Architecture and Artifact Management A7; L43 |
| Bypassing the pre-commit hook without approval | It is the only automatic guard on docs, map and cases | Fix what the hook reports; if a bypass is needed, ask the user | Repository Architecture and Artifact Management A7; L08 |
| Forgetting a tag before a destructive step | There is no named state to return to | Tag first | Repository Architecture and Artifact Management A7; L43 |
| Retrying a rebase that fails falsely on a clean tree (Case AR) | Tracked files with a literal asterisk in the name trip it every time | Use a merge when the diffs do not overlap | Config and Release Governance A7; L43 |
| Syncing a mirror from a branch that is not merged (Case BO) | The mirror holds unmerged config and the failures show up later in unrelated tests | Sync only after the merge, from the integration branch; rerun all suites | Repository Architecture and Artifact Management A7; L41 |

## 3. Numbers, denominators and noise

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Quoting a rate without its denominator and count | Different denominators are quoted as "the error rate"; three rows can show 100 percent | Name the denominator and put the set size beside every number | Confidence and Review Economics A7; Trustworthy Evaluation A7; L31 |
| Quoting a form-wide LOW rate | A field that is LOW on every document disappears in the average | Report LOW per form-field pair | Confidence and Review Economics A7; L31 |
| Treating missing ground truth as zero | The metric punishes the model for a data gap | Missing is "unavailable"; leave it out of denominators | Trustworthy Evaluation A7; Form and Country Onboarding A7; L31 |
| Calling a field wrong from an exact mismatch alone | Exact counts formatting differences as errors | Canonical decides; exact only diagnoses | Confidence and Review Economics A7; L44 |
| Reading a LOW row as an error | A LOW row is not an error until a reviewer or ground truth says so | Split LOW rows by who was right before choosing a lever | Confidence and Review Economics A7; L49, L03 |
| One run per side | Model runs are not deterministic; without an A/A control you cannot call a change signal or noise | Three repeats, an A/A control, compare with the worst baseline run | Confidence and Review Economics A7; Model, Cost and Latency Playbook A7; L24 |
| Running baseline and candidate hours apart | Provider speed and answers vary by time of day | Compare arms back to back in one session | Model, Cost and Latency Playbook A7; BU Bugfix Workflow A7; L25 |
| Judging on the average | An aggregate gain hid one printed-layout document that got worse (Case AG) | List every document that got worse before any PASS | Extraction Pipeline Patterns A7; BU Bugfix Workflow A7; L23 |
| Reading a zero difference as a result | The parameter may not have been in effect (Case DC) | Prove the change in the run log or with a probe first | Confidence and Review Economics A7; Form and Country Onboarding A7; L48 |
| Comparing latency across different execution contracts | The numbers are not comparable | Record the contract or say "not comparable"; concurrency above one is load evidence | Model, Cost and Latency Playbook A7; Form and Country Onboarding A7; L39 |
| Reporting a pass on one document, one run or a smoke as approval | A smoke, one document or a local run is not DEV, UAT or production approval | Say what was verified and where; "local, not production approval" | Confidence and Review Economics A7; Trustworthy Evaluation A7; L13 |

## 4. Ground truth and datasets

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Editing a frozen ground truth, or the ground-truth file by hand | History is lost and past scores become unverifiable | A correction is a new child version with a trigger, a decision and a confirmation | Form and Country Onboarding A7; Trustworthy Evaluation A7; L29 |
| Filling an expected value from the system's own output | You score the system against itself | Use the BU value or an explicit owner rule and say the value is derived | Trustworthy Evaluation A7; BU Bugfix Workflow A7; L29 |
| Using a self-authored ground truth without a visual re-check (Case DN) | The first mismatches may all be errors of the authored file | Record who confirmed it and reopen the image for every mismatch | Form and Country Onboarding A7; L29, L56 |
| Choosing the "newest" dataset by name, date, order or memory (Cases AP, BI, DP) | You may score correct output as wrong, or keep a stale pin for weeks | Read the version chain; pin it with its hash; search for the old name | Trustworthy Evaluation A7; Config and Release Governance A7; L33 |
| Swapping the pin format | The newer-version check goes blind (Case BI) | Pin in the documented order and run the case validation after pinning | Repository Architecture and Artifact Management A7; L33 |
| Promoting a BU case so that confirmed fields are skipped by policy (Case C) | The pack scores zero fields and can never fail | Scored cells must equal confirmed cells; read the count in every pass | Trustworthy Evaluation A7; L30 |
| Writing the schema before opening the ground-truth file | Fields the file lacks, or the reverse, and silent skips | Open the file first; derive the schema from the key row | Form and Country Onboarding A7; L54 |

## 5. Levers, prompts and post-processing

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Choosing a lever before asking which layer owns the symptom | Wording cannot reach a merge (Case AE) | Fill the symptom-to-layer worksheet first | Extraction Pipeline Patterns A7; L20 |
| Editing a whole-page prompt to fix one sparse field | The model regenerates every field; unrelated cells move (Case J) | Give the field its own reader: a second-lane crop | Extraction Pipeline Patterns A7; L19 |
| Prompting for a constant or an exclusivity the output can compute | The prompt is ignored (Case AI) | Set it by rule | Extraction Pipeline Patterns A7; Form and Country Onboarding A7; L45 |
| Copying a pin from ground truth with a typo | The rule writes the wrong value on every document (Case A) | Confirm the value with the owner; prefer removing the pin | Extraction Pipeline Patterns A7; L22 |
| Using a hint for a perception problem | If the model cannot see a stroke, no sentence makes it see | Crop, DPI, second lane or model | Extraction Pipeline Patterns A7; L46 |
| Widening a margin instead of moving the one edge that misses | A taller crop reaches the other layout but brings distractors (Case AD) | Change one edge, margin or DPI at a time, then check every layout | Extraction Pipeline Patterns A7; L20 |
| Changing more than one thing in a variant | You cannot tell which change worked | One change per variant and per round | Extraction Pipeline Patterns A7; BU Bugfix Workflow A7; L47 |
| Switching on a second lane without its own rules and hint review | Unformatted second-lane values replace clean first-lane values | Give the second profile its own rules, and run the validator on the same bundle | Extraction Pipeline Patterns A7; L20 |
| Tuning a hint to the test set | Document-specific wording passes the sample and fails in production (Case AA) | Audit the candidate for document-specific wording before extra repeats | Confidence and Review Economics A7; L19 |

## 6. Models, cost and routing

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Writing "effort low" for a name the service does not route as reasoning | The default path ran; results labelled "low" were really "default" (Case AY) | Run the routing rule on the name and prove effort from the call events | Model, Cost and Latency Playbook A7; L58 |
| Forgetting the other roles after a routing change (Case CI) | A prefix update can switch off an unrelated role | Re-check every role that uses the rule | Model, Cost and Latency Playbook A7; L58 |
| Assuming a parameter was sent | The effort was never sent for a new family (Case W) | Check the routing and the run log | Confidence and Review Economics A7; L48 |
| Editing the runtime model to change the validator | The validator does not read that block; only the primary moves | Edit the confidence feature config | Model, Cost and Latency Playbook A7; L09 |
| Picking a model by headline score or price per token | Forms and scans differ; the validator makes as many calls as its lane | Screen on frozen documents with the canonical comparator; measure retries and time | Model, Cost and Latency Playbook A7; L09 |
| Letting a model fill a blank box (Case CO), or a swap shift separators (Case T) | A default becomes a false LOW; separators change | Read blank-field behaviour and separators on their own | Model, Cost and Latency Playbook A7; L59 |
| Treating a failed arm as a bad model (Case CQ) | A silent primary failure covered by the second lane looks like a model failure | Record the primary field count per document and require a minimum | Model, Cost and Latency Playbook A7; L27 |
| Fixing the symptom of an empty validator and calling it done (Case Y) | The first fix was reverted; the cause was elsewhere | Find why the paths differ; gate missing output at zero | Confidence and Review Economics A7; L26 |
| Putting a cost per document in a slide without a source | The repository records none | Count calls per document; label any price ILLUSTRATIVE | Model, Cost and Latency Playbook p6; L60 |

## 7. Config, releases and environments

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Treating "merged" as "deployed" | The running service reads the database copy and the deployed build | Say merged, deployed and verified separately; verify with a real job | Config and Release Governance A7; L35 |
| Pushing config before the code that reads it | An unknown key or rule type is ignored or fails | Code first, then config; check API and worker are on one build | Config and Release Governance A7; L35, L37 |
| Pushing the profile without the feature-config item (Case AJ) | The first real job fails | Push both stores and test one real job per form | Config and Release Governance A7; L35 |
| Believing "Uploaded" in the output | The scripts print success whatever the target or content | Read back with a second backup and a diff, then run a real job | Config and Release Governance A7; L36 |
| Pushing from a feature branch or a ticket worktree (Case AK) | It overwrites another ticket's item | Push from a clean checkout of the merged branch | Config and Release Governance A7; BU Bugfix Workflow A7; L05 |
| Exporting a cloud login for a whole session, then running tests (Case AN) | Tests reached the real service | Set the login inline for one command; unset before tests | Config and Release Governance A7; Confidence and Review Economics A7; L34 |
| Assuming a setting is picked up instantly (Case Q) | A setting read once per warm container keeps the old value | Say "most likely from the next job" and verify the effective value | Config and Release Governance A7; L37 |
| Assuming the production login is read-only at the cloud level | It was not verified; the rule is procedural | Ask DevOps and record the answer | Config and Release Governance A7; L50 |
| Promising an automatic rollback | Rollback is manual and was not rehearsed | Name triggers and the decider; rehearse once in UAT | Config and Release Governance p7; L06 |

## 8. Evidence and triage

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Analysing the reporter's screenshot instead of the stored original (Case AW) | You test a different document | Fetch the original, record name, size and hash | Observability and Incident Triage A7; BU Bugfix Workflow A7; L15 |
| Not knowing which environment the job ran in | You trace the wrong system and find nothing | Ask; a job missing in one environment is often in another | Observability and Incident Triage A7; BU Bugfix Workflow A7; L15 |
| Saving the trace days later (Case AX) | Records may have expired; no period is documented | Save the trace the day the report arrives; rerun and record a new job if it is gone | Observability and Incident Triage A7; L15 |
| Theorising before collecting the four artifacts | "The model" is the tempting wrong first theory (Cases Q, AU, AO) | Collect trace, original with hash, config snapshot and stored result first | Observability and Incident Triage p2; L38 |
| Writing "flaky" or "model drift" without proof | An unproven cause hides an open question (Case AO) | "Not identified", with the list of what was checked | Config and Release Governance p8; L16 |
| Overwriting evidence by rerunning a tool (Case BN) | The second job replaced the first | Label each output and copy before rerunning | AI Agent Harness Governance p7 (lesson 31); L52 |
| Not comparing what the harness feeds the model (Case AU) | Scores that production does not reproduce | Compare image size and file handling with production | Form and Country Onboarding A7; L32 |

## 9. Contracts and communication

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Starting from "not recognised" and tuning the prompt (Case F) | The stored value may be right and only the shape wrong | Compare the stored value with the original first, then choose the track | Contract Changes and Stakeholder Communication A7; L10 |
| Coding before writing options (Case EN) | The expensive design looks complete in a unit test | Write two or three options with blast radius first; keep the rejected one | Contract Changes and Stakeholder Communication A7; L11 |
| Recording a default as the user's decision | The record claims an answer nobody gave | Write `default`, say why, list the open item | Contract Changes and Stakeholder Communication A7; AI Agent Harness Governance A7; L12 |
| Proving the shape with a local pipeline run, or from the stored record (Cases EO, BM) | The shaping lives in the router and the record may differ | Read the result endpoint | Contract Changes and Stakeholder Communication A7; L14 |
| Switching the key on before the decisions exist | The change is live with unanswered questions | Record the four decisions first | Contract Changes and Stakeholder Communication A7; L12 |
| Writing "approved" or "validated" after a local run | A local run is not approval | "Local, not production approval" | Contract Changes and Stakeholder Communication A7; L13 |
| Writing "no regression" without counts (Case ES) | It cannot be checked | Numbers, the set, and a "not proven" line | Contract Changes and Stakeholder Communication A7; L13 |
| Deleting a wrong comment | History is lost | Post a correction as a new comment | Contract Changes and Stakeholder Communication A7; L13 |

## 10. Agents and controls

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Writing a rule in the agent file and assuming a hook enforces it | The hook may not match the text, or may be absent | Check the control catalogue; label unenforced rules as advice | AI Agent Harness Governance A7; L07 |
| Calling a hook a security boundary | It reads command text and fails open | Say "guard rail"; keep every rule in the agent text; a human runs production writes | AI Agent Harness Governance A7; L08 |
| Marking the approval step done because the work is done | The flag is advisory | Mark it after a person says yes and copy the answer into the record | AI Agent Harness Governance A7; L08 |
| Treating the case file as an audit log | There is no actor and no event log | Call it an attestation log | AI Agent Harness Governance A7; L08 |
| Trusting that a passing lint means the text is true (Case BF) | The linter checks dates, paths and size, not truth | Compare step text with code by hand when either changes | AI Agent Harness Governance A7; L18 |
| Recording runs before writing the plan | Model calls are spent with no variants, gates or approver | Write the plan first; the validator refuses runs without one | AI Agent Harness Governance A7; BU Bugfix Workflow A7; L21 |

## 11. Using this anthology

| Mistake | Why it hurts | Do this instead | Pointer |
|---|---|---|---|
| Quoting a lesson as a universal law | Each is "what we found on these forms, at that time" | Say so, and open the cited page | Page 10; L09 |
| Quoting the short stop-rule form of a source package | Other packages quote a shorter form than the code | Use the full rule once, with the code as the basis, and name the loop | Page 8 (D1, D2); L17, L57 |
| Reading a checklist run as approval | A checklist, a smoke or one document is not DEV, UAT or production approval | Keep the release procedure | Appendix E; page 10 |
| Copying a ticket-like identifier from an older page or the lessons file | It breaks the privacy rule of the series | Use case letters and section names | Page 8 (D4, D10) |
| Adopting forty lessons at once | Nobody owns forty controls | Five habits first; one lesson at a time with an owner | Page 10; L01 |
| Quoting a count without "at the time of writing" | Counts change; the code wins | Add the wording, or leave the count out | Page 8 (D14) |

## Key takeaways

1. The same classes of mistake recur across packages: missing owner, unchecked copy, a number without identity, a pass on one document, a lever in the wrong layer, a setting not in effect and a message that says more than the evidence.
2. Each row names the lesson that answers it; the cheapest control is often a template or a habit, and a script comes after a rule is broken twice.
3. Most rows are about what ran or what was compared, not about how clever the change was.
4. Condensed rows point to the Appendix G of the source package; the source row wins.
5. Add a row here only with a source page; do not invent mistakes, numbers or commands.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix D: Lesson Catalogue]] | [[Appendix E: Decision Checklists]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Package Index and Reading Paths]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Package Index and Reading Paths

# Appendix H: Package Index and Reading Paths

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: this page indexes the twelve packages of the series (this anthology and the eleven it draws on) and gives seven ten-minute reading paths and a plan for reading the whole series in a week. Package names are plain text and are not links, because a link resolves only inside its own package: use the Home title to find a package and the page title to find a page. Home titles, folder names, demo folders and the page titles of the paths were checked against the folders at the time of writing; times are the times stated on each package's Home page and are planning estimates, not measurements. If this page and a package disagree, the package wins. Do not copy identifiers of tickets or jobs into this page; the older packages still contain some in places, and this page names their pages without them.

---

## The packages at a glance

| # | Package (Home title) | Folder | Demo or workshop |
|---|---|---|---|
| 1 | Repository Architecture and Artifact Management: One Owner, One Home, One Checker | `repo-architecture-artifact-management` | Demo: `artifact_map_demo` |
| 2 | Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk | `confidence-and-review-economics` | Demo: `confidence_economics_demo` |
| 3 | Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First | `extraction-pipeline-patterns` | Demo: `lever_simulator_demo` |
| 4 | Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises | `config-release-governance` | Demo: `release_gate_demo` |
| 5 | Observability and Incident Triage: From a Job ID to a Root Cause in Minutes | `observability-incident-triage` | Demo: `trace_triage_demo` |
| 6 | AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit | `ai-agent-harness-governance` | Demo: `mini_harness_demo` |
| 7 | Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing | `model-cost-latency-playbook` | Demo: `model_selection_demo` |
| 8 | Form and Country Onboarding: From First Document to a Frozen Baseline | `form-country-onboarding` | Workshop (paper exercises), no demo |
| 9 | Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message | `contract-change-stakeholder-comms` | Workshop (paper exercises), no demo |
| 10 | BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs | `bu-bugfix-jira-workflow` | Demo: `bugfix_workflow_demo` |
| 11 | Trustworthy Evaluation: Ground Truth Governance and A/B Gates | `ocr-eval-trust-framework` | Demo: `eval_trust_demo` |
| 12 | Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice (this anthology) | `field-notes-lessons-anthology` | Workshop on page 9 and answer key in Appendix F, no demo |

## The idea, the audience and the time

Times are those of each Home page: the core path is 30 minutes unless stated. The extended time includes the demo or workshop and the exercises where the Home says so.

| Package (short name) | Idea in one sentence | Audience | Time |
|---|---|---|---|
| Repository Architecture and Artifact Management | Every artifact has one owner, one home and one checker, and private values stay out of tracked files | AI engineers in the multi-component workspace, their director, anyone who must find, change or audit a file | Core 30 min; extended up to 2 hours |
| Confidence and Review Economics | HIGH and LOW are a routing signal that turns one quality number into review workload and silent risk | AI engineers, PMs and BU liaisons, reviewer managers, QA, the director who owns the review budget | Core 30 min; extended up to 2 hours |
| Extraction Pipeline Patterns | Pull the cheapest lever first and measure every document, not the reported one | AI engineers who tune extraction, PMs and BU liaisons, QA, reviewer managers, the director who owns the tuning budget | Core 30 min; extended up to 2 hours |
| Config and Release Governance | Every change has a source, a gate and a way back | AI engineers who change config, DevOps who push it, PMs, QA, auditors, the director who approves a production release | Core 30 min; extended up to 2 hours |
| Observability and Incident Triage | Collect evidence before you form a theory | AI engineers who triage reports, SRE and DevOps, PMs and BU liaisons, QA, auditors, the director | Core 30 min; extended about 61 min of talking plus a 75-minute exercise |
| AI Agent Harness Governance | Put each rule at the cheapest layer that can enforce it, and label the rest as advice | AI engineers who write agents, engineering managers, the director, QA, auditors, security reviewers, new engineers | Core 30 min; extended about 61 min plus the Appendix F exercise (planned, ILLUSTRATIVE) |
| Model, Cost and Latency Playbook | A model is a role-fit decision measured on four axes against a measured baseline | AI engineers, product managers and BU liaisons, the director, QA and auditors, SRE or DevOps, new engineers | Core 30 min; extended about 63 min plus the Appendix F exercise (planned, ILLUSTRATIVE) |
| Form and Country Onboarding | Ground truth first, then schema, then levers | AI engineers and tech leads who add a form or country, PMs, QA and auditors, the director | Core 30 min; extended about 70 min including the workshop |
| Contract Changes and Stakeholder Communication | Shape at the boundary, record the decision, say only what is proven | AI engineers who fix API-output tickets, PMs and BU liaisons, the director, QA and auditors, new engineers | Core 30 min; extended about 69 min including the 20-minute workshop |
| BU Bugfix Workflow | One ticket, one folder, and a repeatable path from report to verified fix | AI engineers who fix production bugs reported by a business unit | 15 to 30 minutes |
| Trustworthy Evaluation | A number needs an identity: data version, ground-truth hash, configuration, repeats and denominator | AI engineers and data scientists who build, evaluate and ship extraction pipelines | Core 30 min; extended up to 2 hours |
| Field Notes (this anthology) | A lesson is worth keeping only when it becomes a control you can adopt | Everyone who attends the series: director, PMs, engineers, QA, SRE, auditors, newcomers | Core 30 min; extended about 74 min plus the Appendix F exercises |

## Key pages of each package

Page titles are exact. Where a page title is shared by several packages (for example "10. Minimum Version You Can Adopt Tomorrow"), always name the package.

| Package (short name) | Key pages |
|---|---|
| Repository Architecture and Artifact Management | "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker"; "5. One Source of Truth and Drift Checks"; "7. Privacy by Layout"; "8. Case Studies: Incidents That Shaped the Layout" |
| Confidence and Review Economics | "1. Why Confidence Is a Business Question"; "6. What Drives LOW: A Root-Cause Taxonomy"; "7. Changing Confidence Safely"; "8. Case Studies: Numbers That Moved" |
| Extraction Pipeline Patterns | "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document"; "4. Regions, Crops and Resolution"; "6. Post-Processing Rules: The Deterministic Lever"; "7. The Escalation Loop: Seeing What the Model Sees" |
| Config and Release Governance | "2. Core Idea: Every Change Has a Source, a Gate and a Way Back"; "6. Pushing Config Safely: Backup, Dry-Run, Read-Back"; "7. Rollback and Its Honest Limits"; "8. Case Studies: Surprises We Met on the Way to Production" |
| Observability and Incident Triage | "2. Core Idea: Evidence Before Theory"; "4. The Triage Procedure from Job ID to Track"; "5. Reading a Trace: Timelines, Latency and Red Flags"; "8. Case Studies: Incidents and What the Evidence Showed" |
| AI Agent Harness Governance | "2. Core Idea: Layers of Control and What Each One Can Enforce"; "4. The Checklist as a State Machine"; "5. Hooks, Approvals and Privacy Rules"; "7. Lessons from Running Agents on Real Tickets" |
| Model, Cost and Latency Playbook | "2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes"; "5. Evaluating a Model Change"; "7. Latency, Concurrency and the Execution Contract"; "8. Case Studies: Model Changes That Paid Off, Failed or Surprised" |
| Form and Country Onboarding | "2. Core Idea: Ground Truth First, Then Schema, Then Levers"; "6. Iteration, Journals and the Stop Rule"; "8. Case Studies: Onboarding Surprises"; "9. Workshop: Paper Exercises" |
| Contract Changes and Stakeholder Communication | "1. Why Right Values Still Get Rejected"; "3. Accuracy, Contract or Defect: Choosing the Track"; "6. Decisions to Record and Who Makes Them"; "7. The Message Set: Jira, PM, BU, Manager" |
| BU Bugfix Workflow | "2. Core Idea: One Ticket, One Folder"; "3. The Ticket Lifecycle"; "4. Stopping Repeat Bugs and BU Blame"; "6. Minimum Version You Can Adopt Tomorrow" (its demo page is page 7) |
| Trustworthy Evaluation | "2. Core Idea: A Number Needs an Identity"; "4. Ground Truth Governance"; "6. The Experiment Protocol"; "9. Minimum Version You Can Adopt Tomorrow" |
| Field Notes (this anthology) | [[2. Core Idea: A Lesson Is a Control You Can Adopt]]; [[8. Cross-Package Themes, Tensions and Case Index]]; [[9. Workshop: Decision Checklists in Practice]]; [[Appendix E: Decision Checklists]] |

## Seven reading paths of about ten minutes

Each path lists the anthology chapter that holds the lessons for that reader and the pages of the source packages. The two oldest packages have no Time lines or takeaway lists, so pointers to them name sections, and the Trustworthy Evaluation times are estimates. The source paths are the ones on the Home page of this anthology; times are page times from each package's Home page. For the lessons, open the cards named in the last column.

| Perspective | Source pages (minutes) | About | Anthology chapter and cards |
|---|---|---|---|
| Director or manager | Package "Confidence and Review Economics", page "1. Why Confidence Is a Business Question" (3); package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back" (4); package "Model, Cost and Latency Playbook", page "10. Minimum Version You Can Adopt Tomorrow" (3) | 10 min | [[3. Lessons for Directors, Managers and Auditors]]: L03, L04, L05, L06, L08, L09 |
| PM or BU liaison | Package "Contract Changes and Stakeholder Communication", page "1. Why Right Values Still Get Rejected" (3) and page "7. The Message Set: Jira, PM, BU, Manager" (8) | 11 min | [[4. Lessons for PMs and BU Liaisons]]: L10, L12, L13, L14, L15, L16 |
| AI engineer | Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document" (5); package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory" (4) | 9 min | [[5. Lessons for AI Engineers]]: L19, L20, L23, L24, L25, L17 |
| QA or evaluator | Package "Trustworthy Evaluation", page "1. Why Our Numbers Cannot Be Trusted" (about 3 min, estimate) and page "9. Minimum Version You Can Adopt Tomorrow" (about 3 min, estimate); package "Extraction Pipeline Patterns", page "10. Minimum Version You Can Adopt Tomorrow" (3) | 9 min | [[6. Lessons for QA and Evaluation]]: L28, L30, L31, L32, L33, L24 |
| SRE, DevOps or security | Package "Config and Release Governance", page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back" (4); package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory" (4); package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow" (3) | 11 min | [[7. Lessons for SRE, DevOps and Security]]: L35, L36, L37, L38, L39, L05 |
| Auditor | Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker" (5); package "AI Agent Harness Governance", page "2. Core Idea: Layers of Control and What Each One Can Enforce" (4) | 9 min | [[3. Lessons for Directors, Managers and Auditors]]: L01, L02, L07, L08, then L29 and L40 in the later chapters |
| New engineer | Package "Repository Architecture and Artifact Management", page "1. Why a Multi-Component Repo Feels Overwhelming" (3) and page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker" (5); package "Observability and Incident Triage", page "10. Minimum Version You Can Adopt Tomorrow" (3) | 11 min | [[3. Lessons for Directors, Managers and Auditors]]: L01, L02; then [[5. Lessons for AI Engineers]] and L15, L18, L38 |

How to use a path: read the source pages in the order given, then the cards, then run the checklist from [[Appendix E: Decision Checklists]] that matches the moment you worry about most. If a path takes you well over ten minutes, stop after the first page and come back; the cards are shorter than the packages.

## The whole series in a week

A plan for a team that wants every package once. Each block is the core path of one Home page (30 minutes each; the Home of BU Bugfix Workflow says 15 to 30 minutes). The day totals are planning estimates (ILLUSTRATIVE).

| Day | Blocks | Estimate | Why in this order |
|---|---|---|---|
| Monday | Repository Architecture and Artifact Management; Trustworthy Evaluation | 60 min | Where things live, and what makes a number trustworthy |
| Tuesday | BU Bugfix Workflow; Observability and Incident Triage | 60 min | The ticket path, then the evidence before any theory |
| Wednesday | Extraction Pipeline Patterns; Confidence and Review Economics; Model, Cost and Latency Playbook | 90 min | The levers, what confidence means for workload, and how a model change is proven |
| Thursday | Config and Release Governance; AI Agent Harness Governance | 60 min | Moving changes safely, and making an agent follow the same rules |
| Friday | Form and Country Onboarding; Contract Changes and Stakeholder Communication; this anthology (pages 1, 2, 8, 9 shortened, 10) | 90 min | The two workshop packages, then the lessons and the five exercises |

Notes:
- Run the demo of a package only if you have time left that day; the demos are in the extended path of each Home page, not in the core path.
- On Friday the workshop of this anthology (page 9) takes 20 minutes; the two workshop packages have their own paper exercises on their page 9.
- After the week, each person fills one row of the control register ([[Appendix A: Templates]]) for the lesson they will adopt first, and says who owns it.

## What no package covers yet

Lessons of the repository lessons file that no package describes (moving the workspace folder, local run switches, start-up triage and others) are listed in [[8. Cross-Package Themes, Tensions and Case Index]], section "Not yet covered". Treat that list as the backlog for the next package, not as a set of rules.

## How this page was checked

- The folder names, the Home titles (the full first line of each Home page) and the demo folders were read from the folders of the series at the time of writing.
- The page titles in the key-page table and in the reading paths were compared with the first line of the page files of each package.
- The times and audiences are condensed from the Length and Audience lines of each Home page; the extended times of several packages are planned estimates, as those pages say.
- This page does not repeat counts that change with time (tests, rules, cases); open the package for them.
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 6 and 7 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
