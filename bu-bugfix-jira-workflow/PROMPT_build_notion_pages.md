# PROMPT: Build the "BU Bugfix Workflow" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs". The presentation is for AI engineers who fix production bugs reported by a business unit (BU), managers and the director who need to know what "fixed" means, PMs and BU liaisons who talk to the reporter, QA engineers and auditors who read what a ticket leaves behind, SRE and DevOps engineers who deploy the result, and new engineers. It explains the one-ticket-one-folder idea, the ticket lifecycle, evidence first (trace, original document, parity), planning and experiments (levers, gates, staged repeats), how fixed bugs become permanent regression cases, the four-box architecture, case studies told by letter, and a minimum version a team can adopt tomorrow. It includes a live demo of a synthetic bugfix workflow demo repo; every ticket, value and number in the demo is invented and labelled SIMULATION.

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
Home: BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs
  1. The Pain Points
  2. Core Idea: One Ticket, One Folder
  3. The Ticket Lifecycle
  4. Evidence First: Intake, Trace, Original and Parity
  5. Planning and Experiments: Levers, Gates and Staged Repeats
  6. Stopping Repeat Bugs and BU Blame
  7. Architecture in Four Boxes
  8. Case Studies: Tickets That Went Right, Wrong or Nowhere
  9. Live Demo: The Bugfix Workflow Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Reference Example, the 30-Step Workflow
  Appendix E: Decision and Approval Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs |
| 1 | 1. The Pain Points |
| 2 | 2. Core Idea: One Ticket, One Folder |
| 3 | 3. The Ticket Lifecycle |
| 4 | 4. Evidence First: Intake, Trace, Original and Parity |
| 5 | 5. Planning and Experiments: Levers, Gates and Staged Repeats |
| 6 | 6. Stopping Repeat Bugs and BU Blame |
| 7 | 7. Architecture in Four Boxes |
| 8 | 8. Case Studies: Tickets That Went Right, Wrong or Nowhere |
| 9 | 9. Live Demo: The Bugfix Workflow Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Reference Example, the 30-Step Workflow |
| A5 | Appendix E: Decision and Approval Rules |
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
- Tags (only if properties are supported): `OCR`, `Bugfix`, `Jira`, `Workflow`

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
4. Mermaid code blocks exist on pages 2, 3, 5, 6, 7, 9 and A4, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 5, 6, 7, 9 and A4), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs

# BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs

> Home page. Sub-pages are listed in the contents table below.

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
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. The Pain Points

# 1. The Pain Points

Navigation: Home: [[Home]] | Next: [[2. Core Idea: One Ticket, One Folder]]

---

**Time:** 3 minutes.
**Say this:** "Every bug ticket starts the same way: someone says a value is wrong. What goes wrong afterwards is rarely the fix. It is that we cannot say what we did, we tested the wrong thing, we shipped something that hurt another document, or we said 'fixed' and BU found it still wrong. Five pains, five root causes. The rest of the series is the answer to them."

## What goes wrong without a workflow

| # | Pain | Root cause | Solved on |
|---|---|---|---|
| 1 | "I cannot trace what we did for this ticket." | State lives in chat, memory and scattered files | page 2 |
| 2 | BU says "still wrong" after we said "fixed" | We tested an edited image, the wrong environment, or never reproduced the bug on the original | pages 3 and 4 |
| 3 | A fix helps the reported document and hurts others | The aggregate number hid a per-document regression, or nobody ran the earlier cases | pages 5 and 6 |
| 4 | The same bug comes back | The fix was never turned into a permanent regression case | page 6 |
| 5 | Everyone works differently, and an assistant skips routine steps | The process is prose, so nothing checks it | pages 2 and 10 |

## Pain 1: no trace of what was done

A ticket is picked up on a Monday, worked in a chat session, and put aside. Three weeks later a manager asks what was tried. The chat is gone, the run ids are in somebody's terminal history, and the notes with values are in a scratch file that nobody remembers. In Case BL the scratch scripts and the notes that held document values were left in the folder that is meant to hold evidence, so the folder could not be shared and could not be trusted either.

The cost is not only time. Without a record you cannot tell a negative result ("we tried the hint and it did not help") from "nobody tried", so the next person repeats the attempt.

## Pain 2: "fixed" on the wrong thing

Three versions of this pain appear again and again.

| Version | What happened | Case |
|---|---|---|
| Edited copy | BU attached a cropped screenshot; our analysis used it; the stored original behaved differently | Case AW |
| Wrong job | The reporter gave a job id whose stored original did not show the field at all; the right job was found later; not reproduced on the right one; a retest was requested | Case H |
| Expired record | The job record had expired by the time anyone looked; the document was rerun on UAT and a new job id replaced the old one | Case AX |

A typical sequence, told generically:
1. BU reports a wrong value and attaches a screenshot.
2. We test the screenshot. It looks fine, so we say "fixed".
3. BU re-tests the real production document and it is still wrong.

The screenshot had been cropped, and nobody downloaded the original document that the job stored. A fix that was never reproduced on the original is a guess.

## Pain 3: the fix that hurts somewhere else

In Case B a change passed the reported document, and the same change made other documents of the release set worse. A model switch fixed one document and then failed the gate. Nothing was shipped, and that was the right outcome, but only because the full set was run before the pull request. Without that run the fix would have gone live, and BU would have found the regression through the next ticket.

The older tickets are the second blind spot. A new change can make an earlier BU-reported document wrong again. If nobody reruns the earlier cases, the earlier bug returns under a new ticket number (pain 4).

## Pain 4: the bug that comes back

A fix lives in a hint, a rule or a crop. A later change to the same form moves that hint or rule. The earlier bug is back, and the earlier reporter feels ignored. The root cause is simple: the fix was never turned into a permanent test. Case AO shows the other direction: a closed ticket failed again with the identical image, config and input, and the cause could not be identified. The honest record says "not identified" and holds the proof that the controlled inputs were the same. Page 6 explains how both situations are handled.

## Pain 5: everyone works differently

Even a well-written procedure in a markdown file is advice. In Case BA the same ticket was replayed by two different model classes with the same markdown, and both skipped routine steps: the trace, a written plan before spending model calls, recorded decisions, and the lint run. That is a sample of two, not a statistic, but it was enough to change the design: a checklist that a script prints and validates, hooks, and a commit-time check. The series "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" covers that side. This series covers the workflow itself.

## What a workflow must give us

| Need | What the workflow provides |
|---|---|
| Traceability | One folder per ticket with a record that a command can print |
| Reproduction | The original document and the trace are captured on day one |
| Honest testing | A written plan, the same frozen data for both arms, gates, a per-document check |
| Memory | Each fixed bug becomes a regression case; each form has a knowledge file |
| Communication | Drafts for Jira and BU, a fixed status sequence, and no customer values in shared places |
| Control | Approval before every push, deploy, database write, Jira change and email |

## Where each pain is solved

- Tracing: [[2. Core Idea: One Ticket, One Folder]].
- Reproducing on the original and the approval flow: [[3. The Ticket Lifecycle]] and [[4. Evidence First: Intake, Trace, Original and Parity]].
- Tested on what, against which gates: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]].
- Repeat bugs and BU blame: [[6. Stopping Repeat Bugs and BU Blame]].

## Key takeaways

1. Most "bad fixes" are bad evidence: an edited image, a wrong job, an expired record or an unreproduced bug.
2. A fix that passes the reported document is only a hypothesis until the rest of the release set and the earlier cases agree (Case B).
3. A record that nobody can read, or that holds values, is the same as no record (Case BL).
4. A fix that is not turned into a permanent case will come back; a case that cannot be reproduced must say so plainly (Case AO).
5. Prose procedures get skipped; the answer is a checklist a script can read (Case BA).

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[4. Evidence First: Intake, Trace, Original and Parity]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: One Ticket, One Folder]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: One Ticket, One Folder

# 2. Core Idea: One Ticket, One Folder

Navigation: Previous: [[1. The Pain Points]] | [[Home]] | Next: [[3. The Ticket Lifecycle]]

---

**Time:** 5 minutes.
**Say this:** "The core idea is small. A ticket gets one folder. In that folder a record holds a checklist, and a command tells you the next mandatory step. Every step ends as done, skipped or not applicable, and skipped or not applicable needs a reason. A second file, the handoff, lets someone else, or a new AI session, continue without reading the chat. That is all. Everything else in this series hangs on those two files."

## The folder layout

Everything about a ticket lives under one project folder. The generic name is on the left; our exact name is in the second column.

```
projects/<project>/
  bugfix_profile.json     project settings: accounts, log groups, config tables, PR target, gates
  knowledge/              project.md and forms/<form>.md: lessons per form
  cases/<TICKET>/
    case.json             state and phase checklist (the machine-readable source of truth)
    handoff.md            the human story for the next session
    data/                 the S3 original (with its extension) and ground_truth_partial.csv ONLY
    evidence/             traces, config backups, PR and Jira drafts, experiment summaries
  releases/  deployments/ release records and deploy records (other workflows)
```

The whole `cases/` tree is git-ignored; only the guide and the templates (`cases/_templates/`) are tracked. Two projects use the same layout: `vision_document_ocr` (the default) and `ekyc_id_card_ph`, each with its own Jira project key.

## What each part is for

| Part | Purpose | In git? |
|---|---|---|
| `case.json` | The plan and the state: status, root cause, track, decisions, plan, phases, runs | No (local only) |
| `handoff.md` | Lets anyone continue without chat history; front matter with `last_reviewed` and `owner`; no customer values | No |
| `data/` | Only the original document and a one-row ground truth. Never notes, scripts or logs | No |
| `evidence/` | Proof: traces, config backups, drafts, probe rounds, experiment summaries | No |
| `knowledge/forms/<form>.md` | One file per form: bug faced, what was tried, the gotcha; written after every ticket | No (local only) |
| `bugfix_profile.json` | Accounts, log groups, tables, gates; read at the start of every ticket | No (only an example file is tracked) |

Scratch scripts, run logs and value dumps do not belong in the case: they go to a temporary folder named after the ticket (`/tmp/<ticket>_scratch/`). This rule exists because of Case BL.

## What the case record holds

The record is created by `case.py new`. These are the fields of the default record (checked in `cases.py`).

| Group | Fields |
|---|---|
| Identity | `ticket`, `project_id`, `jira_project`, `created`, `updated` |
| Where | `environment`, `job_uuid`, `form`, `field` |
| Diagnosis | `root_cause`, `track`, `expected_value_status` |
| Plan and decisions | `plan` (variants, documents, repeats, gates, approver, approved_by, dataset_version), `decisions` |
| Evidence pointers | `artifacts` (each with a SHA-256), `runs`, `prs`, `deployments`, `config_versions`, `notes` |
| Dataset | `regression_pack`, `dataset_feeding`, `gt_updates` |
| Progress | `status`, `retest`, `phases` (the checklist) |

Allowed values (all from `cases.py` and `case_workflow.py`):

| Field | Values |
|---|---|
| `status` | intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix |
| `root_cause` | unknown, config, prompt, postprocess, crop_region, model, code, data_gt, infra, not_reproducible |
| `track` | accuracy, contract, defect |
| `expected_value_status` | unknown, pending_bu, bu_confirmed, owner_confirmed |
| step status | pending, done, skipped, n_a |
| decision `decided_by` | user, default, bu, owner |

The record never holds extracted values. It holds hashes, ids, counts and references.

## The checklist is the plan

At the time of writing the checklist has nine phases and thirty steps (Appendix D lists them). `case.py next <TICKET>` prints the checklist and the first step that is still pending. Steps that need a human yes are marked `[approval]`, and the agent stops there.

```
case.py next <TICKET>                  # checklist, Jira status gate, NEXT step
case.py step <TICKET> p0_trace done --evidence "<what proves it>"
case.py step <TICKET> p0_trace skipped --reason "<why>"
case.py decide <TICKET> <key> --question ... --choice ... --decided-by user
```

Consumer-facing choices (an empty value as `null` or `[]`, a type change, what happens to stored jobs) are asked and recorded with `decide`. If the user is not available the safer default is taken, recorded with `--decided-by default` and listed as an open item.

## The status moves with the work

```mermaid
flowchart LR
  I[intake] --> T[triaged]
  T --> E[experimenting]
  E --> P[pr_open]
  P --> D[deployed_dev]
  D --> U[deployed_uat]
  U --> W[waiting_bu_retest]
  W --> C[closed]
  I -.-> X[wont_fix]
  E -.-> X
```

The diagram shows the usual order. The code validates that `status` is one of the nine values; it does not enforce the order. It does enforce some consistency (next section).

## What `validate` refuses

`case.py validate` checks every case. At class level it refuses:

| Class | Example of what is refused |
|---|---|
| Missing or wrong fields | Unknown value in an enumeration; the ticket does not start with the Jira project key |
| Missing reasons | A step marked skipped or n_a without a reason |
| Out-of-order work | MLflow runs recorded but no plan; plan approved but no `approved_by`; a PR recorded while the draft step is pending |
| Out-of-order deploys | DEV test done without DEV deploy; UAT test done without UAT deploy; Dev Done before the UAT test |
| Unsafe closure | A closed case with pending steps; a late status while early intake or plan steps are pending |
| Data rules | A dataset candidate or regression case without confirmed ground truth; an artifact without SHA-256 or tracked in git; an unresolved newer frozen dataset version |

What it cannot check: that a step was really done, that evidence text is true, or that a person really approved. Those stay with the reviewer. The agent hooks run `validate` when a session ends and block once if it fails.

## Three rules that make it work

1. **The checklist is the plan.** Nothing is skipped silently.
2. **The handoff makes it resumable.** `handoff.md` records the goal, design, evidence, the fix branch name and head, and open items.
3. **No customer data in git, Jira or chat.** Only counts, hashes, field names and case ids.

## Key takeaways

1. One ticket, one folder; the record in it is the plan and the memory.
2. `case.py next` prints the next mandatory step; every step ends as done, skipped or n_a, with a reason when it is not done.
3. Consumer-facing choices are asked and recorded, never guessed; a default is labelled as a default.
4. `validate` checks consistency, not truth; evidence is still text a person has to read.
5. `data/` holds the original and one ground-truth row only; scratch goes to a temporary folder (Case BL).

---

Related: [[Appendix A: Templates]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]]

Navigation: Previous: [[1. The Pain Points]] | [[Home]] | Next: [[3. The Ticket Lifecycle]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Ticket Lifecycle

# 3. The Ticket Lifecycle

Navigation: Previous: [[2. Core Idea: One Ticket, One Folder]] | [[Home]] | Next: [[4. Evidence First: Intake, Trace, Original and Parity]]

---

**Time:** 6 minutes.
**Say this:** "A ticket runs through nine phases. Evidence first, then a plan that someone approves, then an experiment on frozen data, then a pull request, then DEV, then drafts, then wrap-up with the regression case, then UAT, last and batched, then the Jira status and the notice. The order is fixed on purpose. Code goes before config, DEV before UAT, and nothing is pushed, deployed or posted without a human yes."

## The flow

```mermaid
flowchart LR
  A[0 Intake: git, context, Jira, trace, original, config, classify] --> B[1 Plan and approval]
  B --> C[2 Experiment on frozen data and gates]
  C --> D[3 Fix branch, tests, PR]
  D --> E[4 DEV deploy and real job]
  E --> F[5 Drafts: Jira, comms, field names]
  F --> G[6 Wrap-up: sync, knowledge, regression case]
  G --> H[7 UAT, batched, and own retest]
  H --> I[8 Dev Done and PM notice]
  I -.-> J[9 UAT audit comment for BU]
```

In Notion, paste the block above into a code block and set the language to Mermaid.

## The nine phases and thirty steps

At the time of writing the checklist has 30 steps (Appendix D has the full list with the meaning of each). A step marked `[approval]` stops the agent until the user says yes.

| Phase | Purpose | Step ids | Approval steps |
|---|---|---|---|
| 0 Intake and triage | Evidence before opinion | p0_git, p0_context, p0_jira, p0_trace, p0_document, p0_config, p0_classify | none |
| 1 Plan | Decisions and plan before spending model calls | p1_decisions, p1_plan, p1_approval | p1_approval |
| 2 Experiment | Baseline and candidate on one dataset version; gates | p2_baseline, p2_candidate, p2_gates | none |
| 3 Implement | Fix branch, tests, PR draft, PR | p3_branch, p3_tests, p3_pr_draft, p3_pr_open | p3_pr_open |
| 4 DEV | Code and config live in DEV; one real job | p4_dev, p4_dev_test | p4_dev |
| 5 Drafts | Field-name page, Jira comment, manager and BU drafts | p5_confluence, p5_jira, p5_comms | p5_confluence, p5_jira |
| 6 Wrap-up | Sync copies, knowledge, regression case, ground-truth version | p6_sync, p6_knowledge, p6_dataset, p6_gt_update | p6_gt_update |
| 7 UAT, last | Promote develop to uat, push config, own retest | p7_uat, p7_uat_test | p7_uat |
| 8 Dev Done | Jira status and PM notice | p8_dev_done, p8_notify | both |

Phase 9 has no checklist step: after the UAT retest, the UAT response is shown to BU in a Jira comment (see "After UAT" below).

## Step 0 is git

Before anything is read or changed, the workspace and the service repo are put in order (step `p0_git`).

| Repository | Rule |
|---|---|
| Service repo (the deployed code) | Each ticket gets its own git worktree under `OCR_AWS/_worktrees/<ticket-lower>`, on a branch `fix/<ticket>` made from the fetched base (`origin/develop` unless a `base_branch` decision says otherwise). The main checkout stays on `develop`. Parallel sessions never switch each other's branch. |
| Workspace repo | `git status --short` must be empty first; stay on `main`; cases, knowledge and evidence are git-ignored, so only tooling and config copies are committed, with the message `<TICKET>: <what and why>` |

The tool is `service_worktree.py` with `add`, `remove` and `show`. If it refuses because the worktree exists or the branch is checked out elsewhere, another session owns it: stop and ask. The PH service repo asks the owner before any branch is created. Case BC is why: a commit once landed on the shared branch and had to be moved afterwards.

## Three tracks

The root cause and the track are set at the end of phase 0 (`case.py update <TICKET> --root-cause <bucket> --track ...`).

| Track | When | What is different |
|---|---|---|
| accuracy | A value is wrong or blank and a prompt, hint, postprocess rule, crop or profile can fix it | Staged A/B on the official release set, with gates |
| contract | The value is right but the shape or type is wrong for the consumer | Two or three design options with blast radius first; shape at the API boundary behind a per-form config key; consumer decisions are asked |
| defect | Code logic, crash or wrong type | Reproduce first with a failing unit test on the base branch; one end-to-end run on the BU document; a small regression sample |

Pages 4 and 5 go through the differences in detail.

## The order that never changes

1. **PR first.** Code and tests on the fix branch, a PR description of at most 4000 characters, a dry run, then push and PR only after approval.
2. **Merge, then config.** After the merge, the DynamoDB config is pushed one ticket at a time from a clean checkout of the merged branch, never from a fix branch or a ticket worktree, because the items are shared by every session. Back up the items first; dry-run; push; read back and diff.
3. **DEV before UAT.** A real job on DEV needs code and config both live. Only then may the Jira status be proposed as Dev Test.
4. **UAT is last and batched.** Several tickets go together, some time later. See below.

The series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" covers the push order and rollback in depth. Case AK is why the order matters: a feature branch pushed to the shared DEV config before its code changed live behaviour.

## The Jira status sequence

Jira enforces a fixed sequence and it cannot be skipped: REQUIREMENT DONE, then In Progress, then Dev Test, then Dev Done. The agent moves one step at a time, each with its own confirmation. Only Dev Test and Dev Done are gated by the tool; In Progress is proposed by the agent's own text after `p0_jira`.

| Situation | Checklist state | Proposed status |
|---|---|---|
| Work starts and Jira shows REQUIREMENT DONE | p0_jira done | In Progress (ask first) |
| Code and config live in DEV, a real job passed, the comment is posted | p4_dev, p4_dev_test, p5_jira done | Dev Test (ask first) |
| Our own UAT retest passed and phase 8 is reached | p7_uat_test, p8_dev_done done | Dev Done (ask first) |
| Only code or only config deployed, or a test failed | the step is not done | no change |

`case.py next` prints the status the case allows; for the first step it prints none, because `jira_gate` returns nothing for In Progress. The code (`jira_gate`) allows Dev Test only when all three of p4_dev, p4_dev_test and p5_jira are done, and Dev Done only when p8_dev_done and p7_uat_test are done. Jira labels are never used. The BU retest is not part of this workflow: the PM handles BU and closes the ticket.

## UAT, last and batched

Step 7a asks the user whether to push now or to batch. If the user says go, a read-only check runs: `uat_promote_check.py`. It fetches origin, counts commits that exist only on uat and prints a verdict.

| Verdict | Meaning | Action |
|---|---|---|
| SAFE | uat is an ancestor of develop and every commit belongs to the listed tickets | Offer a PR from develop to uat; complete with Rebase and fast-forward |
| REVIEW | Still fast-forwardable, but commits of other tickets would go along | List them; the user accepts or waits |
| BLOCKED | uat has commits that develop lacks | No fast-forward; the owner reviews the diff |
| NOTHING | uat already contains develop | Go to step 7b |

Freeze rule: while a develop-to-uat PR waits, no other PR may complete into develop or uat. After the PR completes, develop and uat must point to the same commit. Step 7b then pushes config ticket by ticket, verifies a real job and runs our own retest.

## After UAT

Phase 8 proposes Dev Done and posts a comment for the PM. Phase 9 is a user-approved exception: BU can only see Jira, so the UAT response for the fields BU reported is shown in a Jira comment. That is the single place where real values may appear. Page 6 and Appendix E describe it at class level.

## Key takeaways

1. Nine phases and about thirty steps, in a fixed order; the checklist and `case.py next` keep the order.
2. Git comes first: a worktree per ticket on `fix/<ticket>`, the main checkout stays on develop (Case BC).
3. PR before config; config pushed from a clean checkout of the merged branch; DEV before UAT (Case AK).
4. Jira moves one status at a time, and each move needs a confirmation; the checklist says which move is allowed.
5. UAT is last and batched; a read-only promote check gives SAFE, REVIEW, BLOCKED or NOTHING.

---

Related: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Appendix E: Decision and Approval Rules]]

Navigation: Previous: [[2. Core Idea: One Ticket, One Folder]] | [[Home]] | Next: [[4. Evidence First: Intake, Trace, Original and Parity]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. Evidence First: Intake, Trace, Original and Parity

# 4. Evidence First: Intake, Trace, Original and Parity

Navigation: Previous: [[3. The Ticket Lifecycle]] | [[Home]] | Next: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]]

---

**Time:** 7 minutes.
**Say this:** "Before we touch a hint, a rule or a model, we collect evidence, and we collect it on day one, because logs and job records expire. We read the trace. We download the original document that the job stored, not the screenshot in the ticket. We reproduce the wrong value on the deployed config. Only then do we name a cause. If we cannot reproduce it, the correct result is a written 'not reproduced', not a fix."

## Why evidence comes first

Phase 0 has seven steps and none of them changes anything. They exist so that every later claim ("the cause is the crop", "it is fixed") rests on something a second person can look at.

| Step | What it proves | Output in the case |
|---|---|---|
| p0_git | Work happens in an isolated worktree on `fix/<ticket>`; the workspace repo is clean | Worktree path, branch and base commit in the evidence text |
| p0_context | The profile, the project knowledge and the form's knowledge file were read | A done mark |
| p0_jira | The ticket and all its comments were read | A done mark; the current Jira status |
| p0_trace | What the service did for the job | A trace file and the stored result in `evidence/` |
| p0_document | The original document and its hash | File name, size, SHA-256, extension |
| p0_config | The deployed config before any change | A "before" backup in `evidence/` |
| p0_classify | Root cause and track | `root_cause` and `track` in the record |

## The trace

Put the job id (a UUID) in the case at once. DEV and UAT logs and job records expire, so the trace is run on the day the ticket arrives (Case AX is what happens otherwise: the record had expired and the document had to be rerun on UAT, with a new job id).

Tool: `trace_job.py`. Options (verified in the script): `--env dev|uat|prod` and `--job` and `--ticket` are required; `--days` (default 30) sets how far back to look; `--label` names the events file; `--result` also reads the complete stored result from the job table and saves it to a scratch folder; `--project` selects the project. It is read-only against the cloud: it writes the raw events to `evidence/job_events_<env>[_<label>].txt`, prints only marker counts, and exits with code 2 when no events are found (try the other environment).

Why `--result`: the service log truncates the final "Task succeeded" line, so the trace never holds the full field list. The stored result holds all `fields` and the `confidenceResults`. Read values and confidence from that file, not from the log line. Copy it into `evidence/` (git-ignored). Never quote the values in chat, Jira or knowledge.

For a ticket with more than one job, add `--label <name>` per job. Without it the events file has one fixed name per ticket and the second run replaces the first (Case BN).

What to write down (without values): which features and channel ran, the profile ids, the page size the segmenter saw and the crops, per-crop timings, how many fields the lane merge returned, and what the final value looked like in kind (empty, wrong format, wrong content). For the PH project the DEV logs are provider events without a job id, so `trace_job.py` does not apply; two other scripts (`ekyc_model_check.py`, `appconfig_snapshot.py`) are used instead.

If the login to the cloud service has expired, the agent asks the user to log in and waits. By the agent's rule the step may be skipped only if the user says so; the machine only checks that a reason exists. Record it: `case.py step <TICKET> p0_trace skipped --reason ...`. A login that expired and a trace that was never run, with no reason recorded, is Case BD.

The series "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" goes deep on reading the trace.

## The original document is the golden source

BU often crops or edits the image they attach. The job, however, stored the file that was uploaded. That stored file is the evidence (Case AW: an edited screenshot misled the analysis; the stored original decided).

The step `p0_document` is mandatory even when Jira or the user already supplied an image.

1. List and copy the original from the UAT storage with read-only commands, using the job UUID as the folder name. Classification tickets and extraction tickets use two different prefixes; if one is empty, try the other, then ask. Never turn off certificate checks.
2. The stored object usually has no file extension. Run `file` on it and rename it with the extension of its real format (rename only, never convert or re-encode). The hash does not change by renaming.
3. Record the file name, size, SHA-256 and extension in the case. Do not quote the contents anywhere.
4. If a Jira or user copy exists, keep it as `<name>_bu_copy`, compare hash and dimensions with the original, and note any difference (cropped, resized, re-encoded).
5. All analysis, smokes and experiments use the original. For a PROD ticket the PROD storage is used instead.

Layout rule from page 2: `data/` holds only the original and `ground_truth_partial.csv`. Write that one-row ground truth (two header rows, confirmed cells filled, everything else empty) as soon as the expected value is confirmed.

## Parity: reproduce before you fix

Parity means: send the original uploaded bytes, at the production page size, through the deployed config, and see the BU value. Only then is a change a fix and not a guess.

| Parity item | Why |
|---|---|
| The original bytes, not an edited copy | The BU copy may hide or create the problem (Case AW) |
| Production page size | The evaluation harness once rendered images larger than production did (Case AU) |
| The deployed config, snapshotted read-only | You need the "before" for the diff and the rollback |
| The same environment | A job id that is not in DEV is often in UAT; ask if unknown |

Config snapshot: `config_snapshot.py backup --env <env> --ticket <TICKET> --filter <country>#<form> --label before` (read-only).

## Classify the root cause and set the track

| Bucket | Typical evidence | The fix lives in | Track |
|---|---|---|---|
| config | misread, crop misses the field, hint wording | profile or feature config JSON | accuracy |
| postprocess | formatting only | postprocess rules | accuracy |
| code | merge or lane logic, decoding, crash, wrong type | Python plus a unit test | defect (or accuracy) |
| data_gt | ground truth wrong, illegible, wrong document type | ground truth or BU decision | none |
| model, infra | timeouts, provider change | operations, not this workflow | none |
| code (contract) | value right, shape or type wrong for the consumer | API boundary plus a feature-config switch | contract |

Config is not always enough. In Case AE a crop ran, the second lane returned null, and the old merge kept the first lane's wrong value: the fix was code.

Two tracks start differently:
- **Contract track.** Write two or three design options with their blast radius before any code. Prefer shaping at the API boundary behind a per-form config key, because the confidence step compares text and non-text values inside the pipeline break HIGH and LOW. Ask the consumer-facing decisions. The series "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message" has the detail.
- **Defect track.** Reproduce first: write a failing unit test on the base branch and, if possible, run the BU document through the local service. Record the failure before any fix.

## When the bug does not reproduce

If the original on the deployed or current config gives the right value, the outcome is a negative result with evidence, not a change. In Case E nothing was shipped and the note was written down. In Case H the reporter's job id showed a different document; the right job did not reproduce, and a retest was requested. The scenario list (S04, S16) has the matching closing states: closed with our own UAT job id as proof.

The harder version is a pass that later fails again with identical code, config and input (Case AO, scenario S25). The workflow answer is to take a fingerprint at every UAT pass (build, config backup hashes, document hash, job id, repeat counts), and, when it fails later, capture the same items again, diff them and repeat the document. All controlled inputs equal means the cause is outside our change; any difference is drift. The wording stays factual and never blames.

## Key takeaways

1. Phase 0 changes nothing and proves everything: trace, original, config before, root cause, track.
2. Run the trace on the day the ticket arrives; use `--result` for the full field list and `--label` for more than one job (Cases AX, BN).
3. The stored original, not the attached screenshot, is the evidence; record hash and extension, compare any BU copy (Case AW).
4. Parity first: same bytes, production page size, deployed config; if it does not reproduce, write "not reproduced" (Cases E, H).
5. Set the track now: contract needs options and consumer decisions first; defect needs a failing test first.

---

Related: [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Appendix C: Command Reference]] | [[Appendix D: Reference Example, the 30-Step Workflow]]

Navigation: Previous: [[3. The Ticket Lifecycle]] | [[Home]] | Next: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Planning and Experiments: Levers, Gates and Staged Repeats

# 5. Planning and Experiments: Levers, Gates and Staged Repeats

Navigation: Previous: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[Home]] | Next: [[6. Stopping Repeat Bugs and BU Blame]]

---

**Time:** 7 minutes.
**Say this:** "Once we know the cause, we write the plan before we spend a single model call, and a person approves it. We pull the cheapest lever first. We test on a frozen dataset, the same version for both arms. We run one baseline and one candidate first, and only if that first pass improves do we pay for the full repeats. Then ten gates decide, measured against the worst baseline run, and we name every document that got worse even when the average went up."

## Phase 1: decisions, plan, approval

| Step | What it does |
|---|---|
| p1_decisions | Record every consumer-facing or BU-facing choice with `case.py decide` (empty value, type change, stored jobs, which branch continues) |
| p1_plan | Write the plan: `case.py plan <TICKET> --variants ... --documents ... --repeats <n> --gates ... --approver <name>` |
| p1_approval | The user approves: `case.py plan <TICKET> --approved-by <name>`, then `case.py step <TICKET> p1_approval done` (an `[approval]` step) |

The validator reports a problem when MLflow runs are recorded while the plan step is pending and the plan is empty; a separate rule refuses `p1_plan` marked done with an empty plan, and a third refuses an approval step marked done without `approved_by`. The plan states, before any run: documents run (n of N), how many ground-truth rows have a value for the target field (k), which promoted BU cases of the same form exist, repeats, gates and the pinned dataset version.

## Lever order: cheapest first

| Order | Lever | Typical cost of being wrong (series guidance) |
|---|---|---|
| 1 | Prompt or hint wording | Low, but whole-page wording can move other fields |
| 2 | Postprocess rule | Low and deterministic |
| 3 | Crop, region, DPI | Config only, but a band can fail on another layout |
| 4 | Second lane | More latency |
| 5 | Model or effort | Largest blast radius and cost |
| 6 | Code | Needs unit tests and a defect-style review |

Free checks come first (logs, config diff), then a one-document smoke, then the full set. Tickets on the same form are bundled into one experiment. Code changes never ride in a config PR. The series "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers.

## The escalation loop (accuracy track)

Trigger: the field still fails after the second lane, a higher DPI and two hint attempts. Stop guessing at wording. The loop runs at most 3 rounds and the user is told at the start of each round.

| Step | What happens |
|---|---|
| View | Run a control arm and a diagnostic arm, at least 8 runs per arm, on the BU document; read the failure class and then the raw listing: where the model's own listing differs from the control answer. Write one hypothesis without values. |
| Adjust | Change one thing in the hint, in general wording only (a hint that names this document is overfitting). Keep the hint in a file and record its hash. |
| Predict, one pass | Run each candidate once, a single batch of 8 runs on the BU document, no replication yet. A result that is not clearly better than the same-session baseline is dropped. |
| Audit, then extras | Only an improved candidate gets this: read the improved runs, check the wording for document-specific text, write down what you expect to regress; then extra repeats and the same arm on 5 release documents of the form, 8 runs each. |
| Repeat or stop | Still failing or regressing: another round. After 3 rounds, or when the cause is outside wording, stop and record a negative result. |

The tool is `field_diagnostic_probe.py` (its minimum repeats per arm is 8, verified in the code). The diagnostic field is a viewing aid: it is injected in memory, never shipped, never part of a prediction or a profile. A probe pass is a hypothesis, not a fix: any shipped change still needs the normal plan, the A/B, the gates and the BU pack.

Three lessons are recorded in the agent file, with counts:
- Case GA: the same hint scored 15 of 16 in one session and 6 of 16 in a later one. A candidate and its baseline are only comparable in the same session, back to back.
- Case GB: appending one sentence to a winning hint removed the win. Change one thing at a time and keep every hint file.
- Case GC: a hint reached 15 of 16 on the BU document while a release document fell from 8 of 8 to 0 of 8 on a whitespace-only difference. A BU pass with a regressing release document is not effective.

## Dataset identity

The plan names a dataset version; it never says "latest".

1. `dataset_version.py list --dataset-dir <dataset>` shows versions, status, parent and tickets.
2. If a newer version exists than the one the plan or the official release pins, ask the user: the pinned one, the newest frozen one, or a draft for a probe only. A draft is never gate evidence.
3. Baseline and candidate use the same version. Pin it with `case.py plan <T> --dataset-version <dataset>:<version>`; the plan is saved, and if a newer frozen version exists the command prints a warning (it does not refuse). `case.py validate` then fails until the choice is recorded with `case.py decide <T> dataset_version ...`, and it fails again if a newer frozen version appears later and no decision exists.
4. A single BU image is a separate case study, not the benchmark.

Case BI is why: the "newest dataset" had been chosen by name, date or memory, and a changed pin format blinded the check. The series "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" covers frozen data.

Two counts go into every plan: documents with ground-truth rows (run only those, not the whole input folder) and rows with a non-empty target value. If that count is 0, the run proves only no regression on blanks and says nothing about recall, and the plan says so.

## Staged repeats

```mermaid
flowchart TD
  A[Plan approved] --> B["Run 1 baseline and 1 candidate, same session, interleaved"]
  B --> C{"First pass improves and no obvious gate failure?"}
  C -->|no| D["Stop: negative result, next lever"]
  C -->|yes| E["Audit: outputs real, no document-specific wording, expected regressions written down"]
  E --> F["2 extra repeats each: 3 and 3 in total"]
  F --> G["Gates against the worst baseline run, per-document check, BU pack pass"]
  G -->|pass| H[Fix branch and PR]
  G -->|fail or inconclusive| I["Next lever, owner-accepted trade-off in writing, or measure more"]
```

The rule applies to all tracks, probe and A/B. Never launch the 3 and 3 automatically. At the time of writing the checklist step titles p2_baseline and p2_candidate still say "3 repeats"; the agent file is the procedure and the titles are older text (the same drift as Case BF).

ILLUSTRATIVE: a candidate that fails an obvious gate in the first pass saves four further runs; one that improves target recall is audited before the other four are bought.

## Running the experiment

| Rule | Why |
|---|---|
| Set the project id, `OCR_EVAL_TICKET=<ticket>` and `OCR_EVAL_CASE_ROLE=baseline` or `candidate` for every run; leave the cloud profile unset | Runs are found by ticket later; a set profile once let a test suite reach the real service (Case AN) |
| Add run ids with `case.py update <T> --run <id>` | The record points to the runs |
| Name the dataset-version label of every new run | The arm can be found later |
| Look in MLflow before rerunning an earlier arm; never in scratch folders | Scratch folders are cleaned; rerun only if the arm is missing or its dataset, code or config differs |
| Send the original bytes at production page size | The harness once rendered larger images than production (Case AU) |
| Service A/B: develop against the fix in a throwaway worktree, through the matrix runner | The same code path as the service |

## The ten gate clauses

Gates are measured against the worst baseline run, so normal noise is not mistaken for improvement. At the time of writing the agent file lists these clauses:

| # | Clause |
|---|---|
| 1 | Target recall not lost |
| 2 | Blank false positives not higher |
| 3 | Accuracy and HIGH precision not lower |
| 4 | HIGH coverage drop at most 2 points |
| 5 | Overall delta at least -0.2 points |
| 6 | Escaped HIGH-wrong not higher |
| 7 | Regressions within noise (the spread of the baseline repeats, an A/A check) |
| 8 | Latency p95 at most 25 percent higher |
| 9 | Retries at most 5 percent |
| 10 | No failed documents |

The values are the team's choices. The PH project keeps its own `gates` in its profile. Record the outcome with `case.py step <T> p2_gates done --reason "<verdict, named regressions>"`. A failed gate means the next lever or an owner-accepted trade-off in writing; inconclusive means measure more.

## Read in this order

1. The target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips.
2. The whole form: canonical accuracy and escaped HIGH-wrong.
3. Collateral against the baseline spread (the A/A check, Case AB: rewording an unrelated row moved a count by itself).
4. Latency mean and p95, retries, failures.
5. The per-document list: name every document whose target field got worse, even when the aggregate improved (Case AG). An accepted regression becomes a recorded decision and is written into the PR description and the BU message in calm, factual wording.
6. The BU-case pass, read separately: no promoted case may get worse on its confirmed fields (page 6).

## The other tracks

Defect track: failing then passing tests, one end-to-end run on the BU document, a small regression sample (5 documents per affected form); repeats only for the model-dependent parts. Contract track: the design options and consumer decisions from page 4, then the A/B on the official release plus a response-shape check against the real result endpoint.

## Key takeaways

1. Decisions and the plan are written and approved before any model call; the validator refuses runs without a plan.
2. Cheapest lever first; free checks, then one document, then the full set.
3. One dataset version for both arms, named in the plan, never "latest" (Case BI).
4. One baseline and one candidate first; the three-and-three only after an audited improvement (Cases GA, GB, GC).
5. Ten gate clauses against the worst baseline run, plus a per-document list and a separate BU-case pass (Case AG).

---

Related: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Appendix E: Decision and Approval Rules]]

Navigation: Previous: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[Home]] | Next: [[6. Stopping Repeat Bugs and BU Blame]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Stopping Repeat Bugs and BU Blame

# 6. Stopping Repeat Bugs and BU Blame

Navigation: Previous: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Home]] | Next: [[7. Architecture in Four Boxes]]

---

**Time:** 6 minutes.
**Say this:** "A fix is not finished when the BU document reads right. It is finished when that document is a permanent test, when the next change has to pass it, and when we can show BU, in plain facts, what we tested. Blame has no place in that: we write down what we proved and what we did not."

Facts on this page come from the agent file, the case tool and the dataset tool at the time of writing. The repository wins over this page if they differ.

## The goal

Once a BU-reported bug is fixed, it must stay fixed, and we must be able to prove what we tested. There are two audiences: the next engineer, who must not break an old ticket, and BU, who must get a factual answer instead of an argument.

## Eight mechanisms at a glance

| # | Mechanism | What it prevents | Where it lives |
|---|---|---|---|
| 1 | Dataset promotion | A fixed bug that nothing tests again | `case.py promote`, step `p6_dataset` |
| 2 | BU snapshots | An old test list that changes under a run | `case.py snapshot`, `case.py materialize` |
| 3 | Regression pack rerun | A new fix that breaks an old ticket | the matrix runner, `--bu-cases auto` |
| 4 | Gates against the worst baseline run | Noise read as improvement | Phase 2 of the agent file, step `p2_gates` |
| 5 | Parity before blame | Fixing or blaming without proof | Phase 0 and 2, scenario S25 |
| 6 | Expected-value provenance | A "confirmed" value nobody confirmed | `expected_value_status` in `case.json` |
| 7 | Ground-truth versions | A wrong main-set label copied into rules | `dataset_version.py`, step `p6_gt_update` |
| 8 | UAT promote check and freeze rule | A promotion that carries unlisted commits | `uat_promote_check.py`, step `p7_uat` |

```mermaid
flowchart LR
  A[Fix verified on DEV] --> B[Expected value confirmed]
  B --> C[promote: one case, confirmed fields only]
  C --> D[snapshot: frozen list with hashes]
  D --> E[Every later experiment reruns the pack]
  E --> F{Any promoted case worse?}
  F -- yes --> G[Gate fails: name the case]
  F -- no --> H[Pack pass recorded in the verdict]
```

## 1. Dataset promotion

Every BU bug that has a confirmed value becomes a permanent case in a separate set, `bu_reported_cases`, next to the frozen benchmark. The frozen benchmark is never edited. Only the fields BU confirmed are scored, so a one-document case with one confirmed field scores that field and nothing else.

The procedure, once per ticket after the fix is verified (step `p6_dataset`):

1. Settle the expected value and its status (mechanism 6 below).
2. Build a one-row ground-truth file in the case's `data/` folder with the form's two header rows: confirmed cells filled, every other cell empty. An expected blank is a valid confirmed value.
3. `case.py promote <ticket> --input <original> --ground-truth <csv> --fields <confirmed,fields> [--tuned-on]`. Use `--tuned-on` because the case drove a fix. Without `--fields` the whole row would count as confirmed.
4. Two tickets on one document are allowed: the image is stored once and the confirmed fields are merged per document. A field confirmed twice, a missing `--fields` or a whole-row owner is refused (Case O tells a related split).
5. Record a `dataset_feeding` decision and mark `p6_dataset` done. Only the small tracked records (the case reference and the snapshot) are committed; inputs and ground truth stay out of git.

A wrong-document-class ticket has no field ground truth. It goes into the single classification dataset through `case.py cls-promote` instead and reruns with the classification runner (scenario S11 in the repository).

### The scoring trap: a pass on zero fields

A promoted case can be silently useless. The form's evaluation policy may skip a column, so a confirmed field is never scored. In Case C the regression case scored zero fields on the base build and on the fix: a pass that proved nothing.

Two controls now exist. First, `case.py promote --fields` refuses a confirmed field that the form policy skips. Second, after the first promotion read `fields_evaluated` in the BU run's summary: it must equal the number of confirmed fields. If it does not, the case is not added: record it as blocked in the `dataset_feeding` decision, and ask before removing the column from the policy, because that also changes the frozen release's scores.

## 2. BU snapshots

`case.py snapshot <form>` freezes the current list of promoted cases as a manifest with references and hashes, no data. An unchanged case set reuses the newest snapshot and writes nothing. A run records the snapshot id and its hash as tags. A snapshot that a run used is never edited or deleted: a changed expected value is a new promotion in a new snapshot. `case.py materialize` rebuilds a runner input folder from a snapshot and verifies every hash first.

## 3. The regression pack rerun

The matrix runner reruns the newest snapshot after the frozen dataset (`--bu-cases auto`, the default). The pass is scored separately, on confirmed fields only, in its own output folder. Before the first run of a new ticket the plan states which earlier tickets this change can affect (same form or shared field), because the pack shows how they behave on the baseline. The verdict then reports the pack separately: no promoted case worse on its confirmed fields.

Limits to say out loud: a ticket that was not promoted is not in the pack; an empty pack or a skipped pass is reported as such, not as a pass. If the project id is not set, the pass is skipped with an informational line.

## 4. Gates against the worst baseline run

The agent file lists ten gates at the time of writing: target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least minus 0.2 points; escaped HIGH-wrong not higher; regressions within noise; p95 latency at most 25 percent worse; retries at most 5 percent; no failed documents. The eKYC project reads its own `gates` from its profile, so check the project before quoting a number. Comparing with the worst baseline repeat means normal run-to-run noise does not look like improvement. The method is on page 5 and in the package "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

A per-document list comes before any PASS: name every document whose target field got worse, even when the aggregate improved (Case AG). An accepted regression is a recorded decision and is written into the PR description and the BU message in factual wording, as out of scope.

## 5. Parity: reproduce before you fix

Before changing anything, reproduce the BU value on the deployed config using the stored original, not the copy attached to the ticket. If you cannot reproduce it, you cannot claim a fix. Case H shows why: the job id quoted by the reporter belonged to a document that did not show the field.

## 6. Say where the expected value came from

`expected_value_status` has four values in the code: `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed`. Only the last two let a case join the pack.

| Status | Meaning | Joins the pack? |
|---|---|---|
| `unknown` | nobody stated the value | no |
| `pending_bu` | a value derived by an explicit owner rule, waiting for BU | no |
| `bu_confirmed` | BU stated the value in the ticket | yes |
| `owner_confirmed` | the workspace owner stated or confirmed it; BU confirmation not needed | yes, and every report says "owner-confirmed" |

Never fill a cell from system output on your own. If no one gave a value, derive it only by an explicit owner rule, record that rule as a decision, and say in every report that the value is derived.

## 7. Ground-truth versions (step `p6_gt_update`)

Use this only when a ticket shows that the main set's ground truth is wrong or stale on many documents. One document of one ticket stays in `bu_reported_cases` (Case R: owner truth recorded, frozen ground truth not edited).

- A version is its parent's ground truth plus ordered change records. It is built by `dataset_version.py` (`new`, `add-change`, `apply`, `verify`, `freeze`, `list`, `log`) and never edited by hand; a hook denies direct writes to those files.
- States: `draft` (changes allowed, probe use only) and `frozen` (hashes pinned). Freezing needs every confirmation to be `bu` or `owner_rule`: a pipeline probe alone cannot freeze. A draft is never gate evidence.
- `new`, `add-change`, `apply` and `freeze` each ask the user. Reports carry counts and value classes only.
- A mistake in a frozen version is fixed by a child version.
- Never compare two arms across versions. Pin the version in the plan (`case.py plan --dataset-version`); a newer frozen version prints a warning (the plan is still saved), and `case.py validate` fails until the user's choice is recorded, also when the newer version appears after the plan was written. Case AP is the cost of choosing a dataset by name or memory.
- The step is `n_a` with a reason unless the ground truth is the problem. Governance in depth: "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

## 8. UAT promote check and the freeze rule

UAT is the last, batched step (Phase 7). Before anything is pushed, the agent asks whether to promote develop to uat now and runs the read-only check `uat_promote_check.py --repo <service> --tickets <list>`. It fetches origin, counts commits only on uat, lists what would be carried and prints a verdict (exit code 0 for SAFE and REVIEW, 1 otherwise):

| Verdict | Meaning | What the agent does |
|---|---|---|
| `SAFE` | uat is an ancestor of develop; every commit belongs to the listed tickets | proposes the PR with **Rebase and fast-forward** |
| `REVIEW` | still fast-forwardable, but commits of other tickets would go too | lists them; the user accepts or waits |
| `BLOCKED` | uat has commits that develop lacks | no fast-forward offer; review the diff with the owner |
| `NOTHING` | uat already contains develop | go to the DynamoDB step |

Freeze rule: while a promotion PR or a back-merge PR waits for approval, no other PR may complete into develop or uat, or the fast-forward breaks. After completion, both branch heads must show the same hash. The release side is told in "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises".

## The BU blame protocol

BU says "still wrong". The protocol keeps the answer factual.

| Step | Action | Wording rule |
|---|---|---|
| 1 | Check the stored original against the BU copy (hash, size, dimensions) | "The stored document shows..." |
| 2 | Reproduce on the deployed build with the original, repeated | state repeat counts, not opinions |
| 3 | Compare with the earlier pass: build, config backups, input hash | list what is identical |
| 4 | If all controlled inputs match, repeat on UAT and on a pinned local run and ask the platform side (scenario S25) | "not identified" is allowed |
| 5 | If anything differs, it is drift: say which item differs | no guessing about intent |
| 6 | Post the result; for a retest, the audit table (Phase 9) shows value, confidence and validator value for the reported fields only | no timings, no other fields |

What it never says: "flaky", "user error", "BU edited it" without a hash difference. Cases: H (wrong job id), E (not reproducible, nothing shipped), AO (failed again, cause not identified). The Phase 9 audit comment is the one approved place where real values appear, only in that Jira comment, never in git or notes. The trace side is covered in "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes"; the wording of contract changes in "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message".

## What this does not do

It does not prove recall from one document. It cannot find a bug no one reported. A pack that grows without review gets slower; at the time of writing no pruning rule exists in the code.

## Key takeaways

1. Promote every confirmed BU case, with only the confirmed fields, and check that those fields are actually scored (Case C).
2. Snapshots are immutable; every later experiment reruns the newest one and reports it separately.
3. Record where the expected value came from: BU, owner, or derived; only the first two join the pack.
4. A ground-truth change is a new version with a recorded confirmation, never a silent edit (Cases AP, R).
5. Blame is replaced by a protocol: stored original, repeats, parity, and "not identified" when that is the truth (Cases H, E, AO).

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Appendix E: Decision and Approval Rules]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Home]] | Next: [[7. Architecture in Four Boxes]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Architecture in Four Boxes

# 7. Architecture in Four Boxes

Navigation: Previous: [[6. Stopping Repeat Bugs and BU Blame]] | [[Home]] | Next: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]]

---

**Time:** 5 minutes.
**Say this:** "For a bug fix you only need to know four boxes and who owns each. The rule that matters most: the deployed service is touched by pull request only, every ticket works in its own worktree, and customer data never enters git. The full picture lives in another presentation; here is the map."

Everything about repository layout, owners, the workspace map and the folder checker is told in depth in the package "Repository Architecture and Artifact Management: One Owner, One Home, One Checker". This page keeps only what a ticket needs.

## Four boxes

```mermaid
flowchart LR
  A[Service repo: deployed code and config] --- B[Experiment repo: runs, form and policy config]
  B --- C[Case repo: tickets, cases, knowledge, tooling]
  C --- D[Report repo: snapshots, comparisons, reports]
```

The first column below is the generic name; the second is the exact folder name in our team, for team reference.

| Box | Our exact name | Role in a ticket | Rule |
|---|---|---|---|
| Service repo | `OCR_AWS` (independent repos inside) | Deployed pipeline code and JSON config | Changes by pull request only; no experiments there; never commit on `develop` or `main` |
| Experiment repo | `ocr_eval_mlflow` | Runs experiments, holds form, policy and bundle config and the datasets tool | Runs are tagged by ticket; config copies follow the service after a merge |
| Case repo | `ocr_eval_projects` | Cases, knowledge, releases, bug-fix tooling | This is the topic of this presentation; ticket data is local only |
| Report repo | `ocr_eval_workbench` | Snapshots, comparisons, reports | No config of its own |

The workspace repo that holds the last three boxes has one branch, `main`, and no remote. Each service repo inside `OCR_AWS` is a separate git repo with its own remote.

## Where a ticket's things live

| Thing | Home | In git? |
|---|---|---|
| `case.json`, `handoff.md`, `data/`, `evidence/` | the case folder in the case repo | no (local only; templates are tracked) |
| Lessons per form | the project's `knowledge/` folder | no (local only) |
| Fix branch and commits | the service repo, in the ticket's worktree | yes, on `fix/<ticket>` |
| Promotion records (`case_ref.json`, snapshots) | next to the frozen dataset | yes (hashes only) |
| Inputs, ground truth, predictions | git-ignored dataset folders | never |
| Scratch scripts, logs, value dumps | a temporary folder outside the workspace, named after the ticket | never |

## The ticket worktree rule (step `p0_git`)

A git worktree per ticket is mandatory in the current agent file. The service helper `service_worktree.py add` creates `OCR_AWS/_worktrees/<ticket>` on a `fix/<ticket>` branch from the fetched base, so the main service checkout stays on `develop` and parallel sessions never switch each other's branch. Never switch, commit in or reset the main checkout for ticket work. If the helper refuses because the worktree or branch exists, another session owns it: stop and ask. DynamoDB scripts never run from a ticket worktree; they run after the merge from a clean checkout of the merged branch (Case BC tells what happens without a worktree; the release side is page 6 of the config and release package).

## Artifact rules

- Customer data (inputs, ground truth, predictions, evidence) stays out of git.
- Frozen datasets and BU snapshots are immutable. New BU cases go into the BU reported set.
- One machine-readable map lists every folder and its owner. Markdown can go stale; the map is the source of truth, and a checker compares it with the disk.
- Config copies in the experiment and case repos are synced from the service only after the merge (Case BO: a feature branch's config entered the copy early and added silent failures).
- The workspace repo is committed at milestones with the ticket in the message; nothing is pushed, amended or rewritten without the user.

## What goes wrong when the boxes are mixed

| Mix-up | Consequence | Control |
|---|---|---|
| Experiment files created in the service repo | The deployed repo carries history it does not need | Experiments live in the experiment repo only |
| Ticket work in the main service checkout | Another session's branch is switched or its work lost | One worktree per ticket; the hook asks before removing one |
| Config from a feature branch copied into the experiment repo | Failures that appear in unrelated suites | Sync after merge, then run all three suites |
| Customer values pasted into a case note, Jira or a PR | A privacy incident that cannot be unpublished | Counts, hashes and field names only; one approved audit exception (page 6) |
| A folder with no owner in the map | Nobody knows whether it may be deleted | Add it to the map when it is created |

## Honest limits

- The map says who owns a folder; it does not stop anyone from editing it. Hooks ask before risky commands and deny a few writes, but they are a seat belt, not a lock (see "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit").
- Local-only means one machine: there is no backup in this design for case folders at the time of writing.
- A cloud-sync client once overwrote newer files with older ones (Case BJ): keep the workspace outside a synced folder.

## Key takeaways

1. Four boxes, four owners: service, experiments, cases, reports.
2. The deployed service changes by pull request only, from a ticket worktree on a fix branch.
3. Ticket records and customer data are local only; git holds hashes and code.
4. Config copies sync after the merge, never from a feature branch (Case BO).
5. For layout, owners and the checker, read the architecture package; do not re-derive it here.

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[3. The Ticket Lifecycle]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[6. Stopping Repeat Bugs and BU Blame]] | [[Home]] | Next: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Tickets That Went Right, Wrong or Nowhere

# 8. Case Studies: Tickets That Went Right, Wrong or Nowhere

Navigation: Previous: [[7. Architecture in Four Boxes]] | [[Home]] | Next: [[9. Live Demo: The Bugfix Workflow Demo Repo]]

---

**Time:** 10 minutes. Tell four or five cases in full (F, H, J, GN and AO make a good set) and point to the index for the rest.
**Say this:** "Every ticket ends in one of three places: a fix that shipped, a fix that was rejected, or no change at all. All three are legitimate outcomes if the evidence is on file. The cases here show how the workflow turned each ticket into a recorded outcome instead of an argument."

Cases are told by letter, without tickets, job ids or values. Facts come from the repository, the project notes and the sister presentations at the time of writing; numbers are copied from those records, belong to that one case, and are not a promise for the next. Where a story rests on a note and not on code, it says so. The "closest scenario" column is our reading of the scenario table in the repository, not a label stored in a case.

## Overview

| Case | Outcome | Track or lever | Closest scenario |
|---|---|---|---|
| F | Shipped (contract) | Shape at the API boundary behind a config key | S02 |
| G | Shipped (config only) | Crop band edge | S01 |
| J | Shipped (second-lane crop) | Second reader beat prompt edits | S01 |
| W | Shipped (validator model) | Staged repeats, gates passed | S17 |
| V | Shipped (crop scope and hint) | Lane B scope | S01 |
| GN | Not shipped (probe rounds rejected) | Escalation loop, three rounds max | S06 |
| D | Stopped by decision | Handwriting limit | S06 |
| E | Nothing shipped | Not reproducible on current build | S04 |
| H | Not reproduced; retest requested | Wrong job id | S04 |
| P | Contract change request | No defect | S12 |
| AO | Cause not identified | Parity proof | S25 |
| N, O | Ticket split (N); ledger columns (O) | Owner decision, dataset ledger | S09 |

## Case F: right value, wrong shape

- **Report.** A consumer said a list-like field was wrong.
- **First look.** The stored value matched the document: the value was one text with items separated by line breaks; the consumer needed one list element per item.
- **Track.** Contract (page 3). Two or three design options were written down with their blast radius before any code. A first design put list types inside the pipeline (schema, bundle, confidence code) and was rejected; the chosen one shapes the value at the API boundary behind a per-form feature-config key and keeps the pipeline in text.
- **Evidence.** According to the extraction package, on 44 documents the field was a list in 44 of 44 outputs against 0 of 44 before, in 3 of 3 interleaved repeats, with exact match to ground truth unchanged within noise.
- **Decisions asked.** Empty value as `[]` or null; a type change; stored jobs; a transition field. Each was recorded with the decision command.
- **Rule.** Compare the stored value with the document first, then choose the track. Consumer-facing choices belong to the owner.
- **What would have caught it.** The first question of the track decision: is the value right?

## Case G: config was enough

- **Report.** Three table fields came back empty at HIGH confidence in one production job.
- **First look.** The empty fields carried HIGH confidence, and the second lane's crop showed only other sections of the page: the band missed a layout variant where the table sits higher, and the second lane's null replaced a correct whole-page value.
- **Lever.** Cheapest lever first (page 5): moving the band's top edge in the profile. No build was needed; the profile comes from the database.
- **Evidence.** In the experiment the table cells improved slightly and no other cell got worse; the reported document read correctly. A parity test now asserts that both known layouts fall inside the band.
- **Rule.** A crop calibrated on one layout is a latent bug. Empty with HIGH plus a crop that shows other sections: look at the crop first.

## Case J: edits were contagious, the second reader was the lever

- **Report.** A hand-drawn ring mark came back null although the ring was visible.
- **Ladder.** Every edit to the shared whole-page prompt was either ineffective or contagious: a schema-description change fixed the document and added blank false positives; a literal-mark row fixed it and worsened four other fields.
- **Lever.** A second-lane crop for the mark. The reported image read right in 3 of 3 with HIGH confidence, accuracy stayed within the baseline range and p95 rose by about 18 percent, which the owner accepted.
- **Rule.** When edits to a shared prompt move other fields, stop editing it and give the field its own reader.

## Case V: the second reader that invented a name

- **Report.** A name field was filled although the form showed an erased name.
- **Cause.** The second lane read leftover ink of the erased name; its crop also covered form art.
- **Lever.** Crop scope and a hint, checked on both layouts.
- **Rule.** A new reader needs its own blank and erased-ink checks, not only the reported document.

## Case W: the lever at the validator

- **Report.** Many LOW flags were false alarms: the validator was wrong where the primary read was right.
- **Lever.** A change of the validator model only, with staged repeats (1 plus 1, then 3 plus 3) and the gates of page 5.
- **Evidence.** In the confidence package the LOW rate fell from about 9.7 to about 3.5 percent with HIGH precision not lower and all gates passing.
- **Rule.** A lever at the validator changes the review queue without touching extraction. Say which metric moved.

## Case GN: three rounds of probing, nothing shipped

- **Report.** A field still failed after the second lane, a higher DPI and two hint attempts.
- **Method.** The escalation loop (page 5): view with a diagnostic arm, adjust one hint, predict without the diagnostic field in one pass, audit, extra runs on release documents, then repeat or stop. Three rounds at most.
- **Evidence (agent file examples).** One candidate hint scored 15 of 16 in one session and later 6 of 16: results drift between sessions, so a candidate and its baseline are comparable only in the same session. Another candidate passed 15 of 16 on the reported document while one release document fell from 8 of 8 to 0 of 8 on a whitespace-only difference.
- **Outcome.** Recorded as a negative result with the hint hashes, repeat counts and the named regression; the field stays LOW and goes to review unless the owner decides otherwise.
- **Rule.** A probe pass is a hypothesis, not a fix. A pass on the reported document with a regressing release document is not effective.

## Case D: stopped by decision

- **Report.** A handwritten field stayed wrong across attempts.
- **Evidence.** Single-field changes could not beat the human baseline.
- **Outcome.** The owner decided to stop; LOW routes the cell to review; a verifier idea was deferred. Scenario S06 in the repository covers this outcome.
- **Rule.** "The model cannot read it" is a recorded result with the attempts listed, not a failure to be reopened silently.

## Case E: not reproducible on the current build

- **Report.** A field was wrong in a reported job.
- **First look.** The deployed config and the stored original run repeatedly on the current build.
- **Evidence.** Every repeat returned the expected value; the field stayed LOW as before because the validator reads one character differently, but the value was correct.
- **Outcome.** No change shipped; a documented negative result, closed with our own job id on UAT.
- **Rule.** The proof is the repeat count on the deployed build, not an opinion.

## Case H: the wrong job id

- **Report.** A sender said a field was wrong and quoted a job id.
- **First look.** The trace existed, but the stored original for that id did not show the field the report described. The sender's own image, run repeatedly on the deployed build, read correctly in every run.
- **Outcome.** `not_reproducible`; a retest requested; nothing shipped.
- **Rule.** Check that the original shows the reported field before any analysis; ask for the file or a correct id.

## Case P: no OCR defect

- **Report.** A report looked like an extraction defect.
- **Cause.** The form has no such field; the request was a new requirement.
- **Outcome.** Handled as a contract change request; the owner was asked whether a new output is wanted.
- **Rule.** Read the form before opening an experiment.

## Case AO: passed UAT, failed again, cause not identified

- **Report.** A ticket that passed UAT failed again later with identical image, config and input.
- **Method.** The parity proof matrix (scenario S25): the pass fingerprint taken at every UAT pass, then a read-only capture of the same items now, repeats on UAT and on a pinned local run, a question to the platform side.
- **Evidence.** Everything controlled matched; the determinism row failed. The cause was not identified at the time of writing.
- **Outcome.** The record says "not identified", with the list of what was proven identical. Repeating BU cases three times as separate runs became a rule.
- **Rule.** An evidence-based "unknown" is a valid outcome; "not our change" needs a complete matrix.

## Short cases

| Case | Story | Told on |
|---|---|---|
| N | One ticket with two bugs; the owner split it | here |
| O | Ground-truth columns were added through a ledger and a new frozen version | here, page 6 |
| C | A regression case scored zero fields because the policy skipped them | 6, 10 |
| AG | The aggregate gain hid one printed-layout regression; accepted in writing | 6 |
| AP | The release copy of the ground truth lacked later fields | 6 |
| R | Frozen and reviewed truth disagree on one document; owner truth recorded | 6 |
| BC | A commit landed on the shared branch and was moved afterwards | 7 |
| BO | Feature-branch config entered the mirror before the merge | 7 |
| BJ | A cloud-sync client wrote older files over newer ones | 7 |
| BA | Two replays by two model classes skipped routine steps | 10 |
| BH | A text matcher misses other spellings and non-shell tools | 10 |

## What the cases share

| Pattern | Cases |
|---|---|
| Reproduce on the deployed build first | E, H |
| The layer, not the wording, decided it | F, G, J, V |
| Stopped by evidence, not by tiredness | D, GN, E |
| A decision recorded in writing | F, P, D, AO |
| Blame replaced by a proof matrix | H, E, AO |

## Case index

| Case | One-line story | Lesson | Pages |
|---|---|---|---|
| AB | A/A control: rewording an unrelated row moved a count by itself | Read collateral against the baseline spread | 5 |
| AE | A crop ran, Lane B was null, and the merge kept the wrong Lane A value | Config is not always enough: a merge code change | 4 |
| AG | Aggregate gain hid one printed-layout regression; accepted in writing | Per-document list before any PASS | 5, 6, 8 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | Push only from a clean checkout of the merged branch | 3 |
| AN | A test suite run with an exported cloud profile reached the real service | Leave the cloud profile unset for runs and suites | 5 |
| AO | Closed ticket failed again with identical image, config and input; cause not identified | Parity proof; write "not identified" | 1, 4, 6, 8 |
| AP | Release copy of the ground truth lacked later fields; correct output scored wrong | Pin the newest frozen version with its hash | 6, 8 |
| AU | The evaluation harness rendered images larger than production | Harness input parity | 4, 5 |
| AW | An edited screenshot misled analysis; the stored original decided | Evidence: the stored original | Home, 1, 4 |
| AX | An expired job record; rerun on UAT with a new job id | Evidence: rerun | 1, 4 |
| B | A fix passed the reported document but made other release documents worse | The gate is the full set, not the reported document | 1 |
| BA | Two replays of one ticket by two model classes both skipped routine steps | Checklist, validator, hooks, commit-time check | 1, 8, 10 |
| BC | A commit landed on the shared branch and was moved afterwards | Worktree per ticket; hook asks | 3, 7, 8 |
| BD | A login expired, the trace never ran, no reason recorded | A skipped step needs a reason | 4 |
| BF | Checklist text older than the agent file (retired file, repeat count) | Compare text with the agent file and the code | 5 |
| BH | A text matcher misses other spellings and non-shell tools | Hooks are a seat belt, not a lock | 8, 10 |
| BI | The "newest dataset" was chosen by name, date or memory; a changed pin format blinded the check | Pin the version in the plan; the validator checks it | 5 |
| BJ | A cloud-sync client wrote older files over newer ones | Keep the workspace outside synced folders | 7, 8 |
| BL | Scratch scripts and value notes left in the evidence folder | Layout rule; scratch in a temporary folder | 1, 2 |
| BN | A trace tool wrote one fixed file name per ticket; the second job replaced the first | Label each output; copy before rerunning | 4 |
| BO | Feature-branch config entered the mirror before the merge and added silent failures | Sync after merge; rerun all suites | 7, 8 |
| C | A regression case scored zero fields because the policy skipped them | A pass on zero fields proves nothing | 6, 8, 10 |
| D | Handwriting limit; single-field changes could not beat the human baseline; stopped by decision | Record a stop with the attempts | 8 |
| E | Not reproducible on the current build; nothing shipped | Repeat counts are the proof | 4, 6, 8, 10 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key | Contract track; owner decisions recorded | 8 |
| G | A crop band missed the table on one layout variant; config-only fix | Look at the crop first | 8 |
| GA | The same hint scored 15 of 16 in one session and 6 of 16 in a later one | Compare only same-session, back-to-back arms | 5 |
| GB | Appending one sentence to a winning hint removed the win | Change one thing at a time; keep every hint file | 5 |
| GC | A hint reached 15 of 16 on the BU document while a release document fell from 8 of 8 to 0 of 8 | A BU pass with a regressing release document is not effective | 5 |
| GN | Diagnostic-probe rounds drifted between sessions and a release document regressed; nothing shipped | A probe pass is a hypothesis, not a fix | 8 |
| H | Wrong job id from the reporter; the stored original did not show the field | Check the original before any analysis | 1, 4, 6, 8, 10 |
| J | Hand-drawn ring mark read as null; shared-prompt edits ineffective or contagious; second-lane crop fixed it | Give the field its own reader | 8 |
| N | One ticket with two bugs; split by owner | Split by owner | 8 |
| O | Ground-truth columns added through a ledger | Dataset governance | 6, 8 |
| P | No OCR defect; the form has no such field | Contract change request | 8 |
| R | Frozen ground truth and reviewed truth disagree on one document; owner truth recorded | Record a decision; do not edit the frozen set | 6, 8 |
| V | Lane B invented a name from leftover ink of an erased name; crop covered form art | Crop scope and hint | 8 |
| W | Validator model upgrade lowered the LOW rate with gates passed | Staged repeats at the validator | 8 |

## Key takeaways

1. A ticket can end in a fix, a rejected fix or no change; all three are outcomes when the evidence is on file (Cases F, GN, E).
2. Reproduce on the stored original before anything else (Cases H, E).
3. The layer decides the lever: crop, second reader, validator or API boundary beat wording edits (Cases G, J, W, F).
4. Probe results drift; compare only within one session and name every regressing document (Case GN).
5. When the cause is unknown, write "not identified" with the proof matrix, never "flaky" (Case AO).

---

Related: [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Architecture in Four Boxes]] | [[Home]] | Next: [[9. Live Demo: The Bugfix Workflow Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Bugfix Workflow Demo Repo

# 9. Live Demo: The Bugfix Workflow Demo Repo

Navigation: Previous: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Everything on the slides is one idea: a ticket is a folder, and a checklist inside it names the next step and refuses to save a contradiction. Here is that idea as a small folder of Python, with no network and no tracker. I will create a ticket, ask what comes next, then do four things a tired person does: skip a step with no reason, test on DEV before deploying to DEV, approve a plan nobody wrote, and close a ticket with open steps. The save refuses each one and writes nothing. Then I will show you what it still cannot refuse: a name typed as an approver, and a reason that says n/a. Every ticket and value is invented. The lesson is the refusal and the exit code, not the data."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every ticket (`TKT-n`), reference, dataset ledger and value is invented, nothing talks to a tracker, a cloud account, git or a model, and the dates written into a case are a fixed toy date (2000-01-01).** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, in a temporary work folder. `python3 -B tools/capture_expected.py --check` printed `EXPECTED_OUTPUT.md is up to date`, the 115 tests passed (`Ran 115 tests ... OK`), and `python3 -B tools/check_parity.py` printed `PARITY: all agree`. Where this page trims an output it says so with a "[... trimmed: N ... ]" line; no word of a result is changed. The checklist lines that `step`, `plan` and `decide` print again after a change are trimmed to the changed rows (the pending rows are counted, not repeated); `next` prints all 30 once. Nothing here is a real ticket, a real job id or a real document value. Layout and the mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from the checklist code that we read: the 30 step ids in 9 phases and their order, which steps are flagged for approval, the tracker sequence (REQUIREMENT DONE, In Progress, Dev Test, Dev Done) and the two steps that the tool gates (`Dev Test` and `Dev Done`), the three tracks, the case statuses, the root causes, the four confirmation levels including `owner_confirmed`, the classes of message a save refuses, and the rule that pinning an older frozen dataset version is refused until a decision names why.
- **Series guidance**: the order in which this page tells the story and what to say about each refusal.
- **Demo choice**: the ticket ids, the fixed date, the five dataset ledgers (`form_alpha`, `form_beta`), the generic step titles and `how` texts, the word `REFUSED` and the exit codes of the demo tool. These are labelled "SIMULATION" or "demo" in the tool output or in the code.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages). It re-implements the case workflow of chapters 2, 3 and 5 on synthetic tickets: a case record (`case.json`), a checklist of 30 steps, a plan with an approval, recorded decisions, a dataset pin, and a save that validates the whole record before it writes.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/case.py` | The command line: `new`, `update`, `show`, `list`, `validate`, `next`, `checklist`, `step`, `plan`, `decide` | [[2. Core Idea: One Ticket, One Folder]], [[3. The Ticket Lifecycle]] |
| `tools/run_demo.py` | Tours: `workflow`, `rules`, `scenarios`, `datasets`, `legacy`, `walkthrough` | this page |
| `tools/scenarios.py` | 46 one-change scenarios, each with the rule classes that must fire | [[3. The Ticket Lifecycle]], [[6. Stopping Repeat Bugs and BU Blame]] |
| `tools/case_tool/` | The engine: `case_workflow.py` (checklist and rules), `cases.py` (the record), `dataset_pin.py`, `rule_classes.py`, `paths.py` | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| `tools/check_parity.py` | Optional: compares the demo with the real checklist code, read-only | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| `tools/capture_expected.py` | Regenerates or checks `EXPECTED_OUTPUT.md` | this page |
| `workflow.json`, `workflows/generic_10_steps.json` | The default 30-step workflow and a small generic one | [[Appendix D: Reference Example, the 30-Step Workflow]] |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
bugfix_workflow_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of the commands, with exit codes
  .gitignore                __pycache__/, *.pyc, projects/*/cases/, work/
  workflow.json             the default workflow: 9 phases, 30 steps, rules, tracker gates
  workflows/
    generic_10_steps.json   a small generic workflow; use it with --workflow
  projects/demo_project/
    project.json            tracker key TKT
    cases/                  your tickets appear here, one folder each (git-ignored)
  datasets/                 five synthetic ledger files for the dataset pin
  tools/
    case.py  run_demo.py  scenarios.py
    case_tool/              case_workflow.py  cases.py  dataset_pin.py  rule_classes.py  paths.py
    check_parity.py         optional: demo against the REAL checklist code, read-only
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        115 unittest tests
```

```mermaid
flowchart LR
  C[case.py command] --> M[change the record in memory]
  M --> V{validate the whole record}
  V -->|a problem| R[REFUSED, exit 1, nothing written]
  V -->|none| W[write case.json]
  W --> N[print checklist, NEXT and the tracker gate]
```

The idea behind the design: a save never writes an invalid record, and a person who is not sure what to do next runs `next`. The same engine runs the 30-step default and the 10-step generic file, because the process is data.

## Setup (1 minute, before the audience arrives)

Open a terminal in the `bugfix_workflow_demo/` folder and run:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
export DEMO_WORK=$(mktemp -d)
```

Expected: `Ran 115 tests ... OK` (exit 0), then `EXPECTED_OUTPUT.md is up to date` (exit 0). `-B` stops Python from writing `__pycache__` folders into the demo. `DEMO_WORK` sends every case to a temporary folder, so the demo leaves no case behind. Without it, cases go to `projects/demo_project/cases/` (git-ignored) and stay there. Set it in the same terminal that you use on stage; a new terminal does not have it. Do not edit the demo folder.

```
$ python3 -B -m unittest discover -s tests
----------------------------------------------------------------------
Ran 115 tests in 4.023s

OK
[exit 0]
```

```
$ python3 -B tools/capture_expected.py --check
EXPECTED_OUTPUT.md is up to date
[exit 0]
```

The seconds of the unit-test run vary; nothing else on this page does.

## Moment 1: the whole story in one command (1 minute 30 seconds)

`walkthrough` replays one contract ticket from intake to a refused close, in its own temporary folder (so it does not touch your `DEMO_WORK`). Checklist lines are hidden; refusals, `NEXT` lines, tracker lines and `WARNING` lines are shown. Read the `#` comments aloud: each one names what to notice. Look for five things: a refusal always says `nothing was written`; a skip needs a reason; a plan that pins an older frozen dataset version is refused, then accepted with a warning once a decision exists; the approval step needs a name, and any name works; the tracker status line says `none yet` until the right steps are done.

```
$ python3 -B tools/run_demo.py walkthrough
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
One ticket, in a temporary folder. Checklist lines are hidden; refusals, NEXT and tracker lines are shown.

# A new contract-ticket gets a case folder and a checklist of pending steps.
$ python3 -B tools/case.py new TKT-1 --environment prod --component invoice --item totalAmount
TKT-1/case.json created
[exit 0]

# next names the first mandatory step: git first.
$ python3 -B tools/case.py next TKT-1
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# A skip without a reason is refused; nothing is written.
$ python3 -B tools/case.py step TKT-1 p0_trace skipped
REFUSED: nothing was written
  - p0_trace: skipped needs a reason
[exit 1]

# A skip with a reason is accepted (the machine checks that a reason exists, not what it says).
$ python3 -B tools/case.py step TKT-1 p0_trace skipped --reason 'no trace exists for this job type'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# Classify, then try to close the decisions step on the contract track with no decision recorded.
$ python3 -B tools/case.py update TKT-1 --root-cause config --track contract
TKT-1/case.json updated
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_decisions done
REFUSED: nothing was written
  - contract track: p1_decisions done but no decisions recorded
[exit 1]

# Record the decision (who decided is a label, not proof), then the step is accepted.
$ python3 -B tools/case.py decide TKT-1 empty_value --question 'Empty value: null or []?' --choice null --decided-by user
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_decisions done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# Pin an older frozen dataset version in the plan: refused, a newer frozen version exists and no decision names it.
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
REFUSED: nothing was written
  - plan pins form_alpha:v1 but newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...
[exit 1]

# Record the decision to keep the older version; the plan is saved and the warning still names the newer one.
$ python3 -B tools/case.py decide TKT-1 dataset_version --question 'Pin v1 or the newer frozen v2?' --choice 'keep v1: the ground truth of v2 is under review' --decided-by user
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
WARNING: newer frozen version(s) of form_alpha: v2; show them to the user and record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_plan done --evidence 'plan written before any run'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# The approval step cannot be marked done before an approver is named; then it can (a string is not an approval).
$ python3 -B tools/case.py step TKT-1 p1_approval done
REFUSED: nothing was written
  - p1_approval done but plan.approved_by is missing
[exit 1]
$ python3 -B tools/case.py plan TKT-1 --approved-by owner
plan approved; also run: case.py step <T> p1_approval done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]
$ python3 -B tools/case.py step TKT-1 p1_approval done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[exit 0]

# Order of work: a DEV test cannot be done before the DEV deploy; a late status needs the early steps.
$ python3 -B tools/case.py step TKT-1 p4_dev_test done
REFUSED: nothing was written
  - p4_dev_test done but p4_dev is not done
[exit 1]
$ python3 -B tools/case.py update TKT-1 --status pr_open
REFUSED: nothing was written
  - status pr_open but intake/plan steps still pending: p0_git, p0_context, p0_jira, p0_config, p0_classify
[exit 1]

# Resolve the early steps; the late status is accepted.
$ python3 -B tools/case.py step TKT-1 p0_git done --evidence 'ticket worktree created'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_context done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_jira - Read the tracker ticket and all comments
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_jira done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_config done --evidence 'config backup before'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p0_classify done
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py update TKT-1 --status pr_open
TKT-1/case.json updated
[exit 0]

# A dataset candidate needs confirmed ground truth; the workspace owner can confirm it (owner_confirmed).
$ python3 -B tools/case.py update TKT-1 --feeding-status candidate
REFUSED: nothing was written
  - only BU-confirmed or owner-confirmed ground truth can become a dataset candidate
[exit 1]
$ python3 -B tools/case.py update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate
TKT-1/case.json updated
[exit 0]

# The tracker gate only proposes a status; it needs DEV deploy, DEV test and the posted comment.
$ python3 -B tools/case.py step TKT-1 p4_dev done --evidence 'build and config live, read-back clean'
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p4_dev_test done --evidence JOB-A
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]
$ python3 -B tools/case.py step TKT-1 p5_jira done
JIRA: status gate 'Dev Test' (propose only; changing the tracker needs the user's approval)
NEXT: p0_document - Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[exit 0]

# Closing with pending steps is refused.
$ python3 -B tools/case.py update TKT-1 --status closed
REFUSED: nothing was written
  - closed case with pending steps: p0_document, p2_baseline, p2_candidate, p2_gates, p3_branch, p3_tests, p3_pr_draft, p3_pr_open, p5_confluence, p5_comms, p6_sync, p6_knowledge, p6_dataset, p6_gt_update, p7_uat, p7_uat_test, p8_dev_done, p8_notify
[exit 1]

# validate sees every case on disk: this one is consistent.
$ python3 -B tools/case.py validate
PASS
[exit 0]
[exit 0]
```

## Moment 2: the checklist and the next step (1 minute 15 seconds)

The workflow is a table: 9 phases, 30 steps, 9 flagged for approval, 5 marked "later" (steps that were added after cases already existed, so older records stay valid). The two tracker gates are the only status changes the tool proposes by itself; the first status of the sequence, `In Progress`, is proposed by the agent's text after the tracker ticket is read, not by this tool.

```
$ python3 -B tools/run_demo.py workflow
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
9 phases, 30 steps, 9 flagged for approval. Added-later steps: p4_dev_test, p6_gt_update, p7_uat_test, p8_dev_done, p8_notify.
step           phase  flag      added
-------------  -----  --------  -----
p0_git         p0
p0_context     p0
p0_jira        p0
p0_trace       p0
p0_document    p0
p0_config      p0
p0_classify    p0
p1_decisions   p1
p1_plan        p1
p1_approval    p1     approval
p2_baseline    p2
p2_candidate   p2
p2_gates       p2
p3_branch      p3
p3_tests       p3
p3_pr_draft    p3
p3_pr_open     p3     approval
p4_dev         p4     approval
p4_dev_test    p4               later
p5_confluence  p5     approval
p5_jira        p5     approval
p5_comms       p5
p6_sync        p6
p6_knowledge   p6
p6_dataset     p6
p6_gt_update   p6     approval  later
p7_uat         p7     approval
p7_uat_test    p7               later
p8_dev_done    p8     approval  later
p8_notify      p8     approval  later
tracks: accuracy, contract, defect
case statuses: intake, triaged, experimenting, pr_open, deployed_dev, deployed_uat, waiting_bu_retest, closed, wont_fix
root causes: unknown, config, prompt, postprocess, crop_region, model, code, data_gt, infra, not_reproducible
tracker sequence: REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
tracker gate 'Dev Test' needs done: p4_dev, p4_dev_test, p5_jira
tracker gate 'Dev Done' needs done: p7_uat_test, p8_dev_done
[exit 0]
```

Now a ticket. `new` makes the folder and 30 pending steps. `next` prints the checklist (`[ ]` pending, `[x]` done, `[-]` skipped, `[~]` not applicable, `[approval]` a human must say yes) and names the first step that is still pending. The first step is git: the worktree.

```
$ python3 -B tools/case.py new TKT-1 --environment prod --component invoice --item totalAmount
TKT-1/case.json created
[exit 0]
```

```
$ python3 -B tools/case.py next TKT-1
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[ ] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[ ] p0_context    Read the project profile, the project notes and the notes for the form
[ ] p0_jira       Read the tracker ticket and all comments
[ ] p0_trace      Read the log trace of the job
[ ] p0_document   Download the original document by job id (golden source; copies from the tracker or the requester may be cropped) and compare with any copy provided
[ ] p0_config     Back up and diff the deployed config (read-only)
[ ] p0_classify   Classify the root cause and the track (accuracy, contract or defect)
[ ] p1_decisions  Record every consumer-facing or requester-facing decision (empty value, type change, stored jobs)
[ ] p1_plan       Write the plan before spending any model calls (variants, documents, repeats, gates, approver, pinned dataset version)
[ ] p1_approval   A human approves the plan and the decisions [approval]
[ ] p2_baseline   Baseline runs of the current behaviour on the frozen dataset (staged: 1 run first, 3 only if the candidate improves); tracking tags ticket and role=baseline
[ ] p2_candidate  Candidate runs of the changed behaviour, same dataset version; tracking tag role=candidate
[ ] p2_gates      Gates evaluated against the worst baseline run; every regressing document is named
[ ] p3_branch     Commits are on the fix branch only (code with tests, then config); nothing on the base branch
[ ] p3_tests      Targeted tests, the full test suite and the linter pass
[ ] p3_pr_draft   The pull request description (length-limited) is drafted and shown to the user
[ ] p3_pr_open    Push the branch and open the pull request [approval]
[ ] p4_dev        DEV deploy: code (build pipeline) and config (config store) are both live in DEV and the read-back diff is clean [approval]
[ ] p4_dev_test   DEV test: a real job is verified on DEV with code and config both live
[ ] p5_confluence Update the form's field-name page when a schema field or an output type changed (otherwise n_a with a reason) [approval]
[ ] p5_jira       Tracker 'Implementation update' comment drafted once the fix is developed and DEV-verified, posted after approval [approval]
[ ] p5_comms      Manager email and requester message drafts saved in evidence/ (drafts only, never sent by the agent)
[ ] p6_sync       Mirror and project config copies synced from the base branch after the merge
[ ] p6_knowledge  Knowledge note, docs state and handoff.md updated
[ ] p6_dataset    Regression pack and dataset feeding decided (needs confirmed ground truth; otherwise record 'not now' and why)
[ ] p6_gt_update  Ground-truth version update decided (n_a with a reason unless the frozen ground truth is shown to be wrong) [approval]
[ ] p7_uat        UAT deploy, last and batched with other tickets: promotion check, develop-to-UAT PR, config push after the merge [approval]
[ ] p7_uat_test   UAT test: we retest the ticket ourselves in UAT with a real job
[ ] p8_dev_done   Tracker status 'Dev Done' set (only after p7_uat_test; proposed, needs approval) [approval]
[ ] p8_notify     Tracker comment after 'Dev Done' informing the PM (outcome, environments, what to expect) [approval]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_git - Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
  how: git status; create a ticket worktree and branch from the fetched base (never commit on the base branch)
[exit 0]
```

A step is marked with its evidence. Evidence is an id, a count or a path, never a document value.

```
$ python3 -B tools/case.py step TKT-1 p0_git done --evidence 'ticket worktree created'
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 29 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

## Moment 3: the save refuses a contradiction (1 minute)

Four things a tired person does. Each exits with code 1 and prints `nothing was written`. Say the sentence and run `echo $?` once so that the audience sees the code.

| Command | One sentence |
|---|---|
| `step ... p0_trace skipped` | "A skip needs a reason." |
| `step ... p4_dev_test done` | "You cannot test on DEV before the DEV deploy." |
| `step ... p1_approval done` | "You cannot mark an approval done when no plan names an approver." |
| `update ... --status closed` | "You cannot close a ticket that has open steps." |

```
$ python3 -B tools/case.py step TKT-1 p0_trace skipped
REFUSED: nothing was written
  - p0_trace: skipped needs a reason
[exit 1]
```

```
$ python3 -B tools/case.py step TKT-1 p4_dev_test done
REFUSED: nothing was written
  - p4_dev_test done but p4_dev is not done
[exit 1]
```

```
$ python3 -B tools/case.py step TKT-1 p1_approval done
REFUSED: nothing was written
  - p1_approval done but plan.approved_by is missing
[exit 1]
```

```
$ python3 -B tools/case.py update TKT-1 --status closed
REFUSED: nothing was written
  - status closed but intake/plan steps still pending: p0_context, p0_jira, p0_trace, p0_config, p0_classify, p1_decisions, p1_plan, p1_approval
  - closed case with pending steps: p0_context, p0_jira, p0_trace, p0_document, p0_config, p0_classify, p1_decisions, p1_plan, p1_approval, p2_baseline, p2_candidate, p2_gates, p3_branch, p3_tests, p3_pr_draft, p3_pr_open, p4_dev, p4_dev_test, p5_confluence, p5_jira, p5_comms, p6_sync, p6_knowledge, p6_dataset, p6_gt_update, p7_uat, p7_uat_test, p8_dev_done, p8_notify
[exit 1]
```

The last message appears twice because two rules fire: a late status needs the early steps resolved, and a closed case needs every step resolved. A save reports every problem it finds, not only the first.

## Moment 4: the same machine accepts a label (1 minute)

Now write a plan, name any approver, mark the approval step done. The machine accepts. Nothing shows that a person approved. Then skip a step with the reason `n/a`: accepted, because the machine checks that a reason exists, not what it says.

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 29 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py plan TKT-1 --approved-by anyone
plan approved; also run: case.py step <T> p1_approval done
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 29 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p1_approval done
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 8 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p0_trace skipped --reason n/a
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

This is the honest limit of any checklist: it can force a human to type something; it cannot force it to be true. The things a reviewer must still read are the evidence, the decider and the reason (Appendix E).

## Moment 5: every rule class, one change at a time (1 minute 15 seconds)

`rules` lists the 26 classes of message a save can refuse (the last class stands for one rule per pair of steps in `done_requires`), and ends with the advisory gaps: what no rule checks. `scenarios` changes a clean record in memory in 46 ways and shows the classes that fire. Rows that say "passes" are the gaps, kept on purpose.

```
$ python3 -B tools/run_demo.py rules
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
26 classes of validate message (the last one stands for one class per pair of steps):
class                   level      what it refuses
----------------------  ---------  -------------------------------------------------------------------------------
pin_malformed           plan       the pinned dataset version is not <dataset>:<version>
pin_newer_exists        plan       an older frozen version is pinned and no decision names why
schema                  record     wrong record schema
missing_field           record     ticket, project, tracker key or created date missing
ticket_prefix           record     ticket id does not start with the project's tracker key
expected_status         record     unknown confirmation level
feeding_status          record     unknown dataset-feeding status
root_cause              record     root cause not in the workflow list
case_status             record     case status not in the workflow list
feeding_unconfirmed     record     a dataset candidate needs confirmed ground truth
regression_unconfirmed  record     a regression-pack case needs confirmed ground truth
artifact_in_git         record     evidence files must stay out of git
artifact_hash           record     every artifact carries a SHA-256
track                   checklist  track not in the workflow list
decision                checklist  a decision needs a choice and a valid decider
unknown_step            checklist  a step id that is not in the workflow
step_status             checklist  step status not pending, done, skipped or n_a
needs_reason            checklist  a skipped or n_a step needs a reason
runs_no_plan            checklist  runs recorded before any plan
plan_empty              checklist  the plan step is done and the plan is empty
approval_no_approver    checklist  the approval step is done and nobody is named
contract_no_decisions   checklist  the contract track needs recorded decisions
late_early_pending      checklist  a late status needs the early steps resolved
pr_no_draft             checklist  a PR is recorded but its draft step is pending
closed_pending          checklist  a closed case has pending steps
requires:<a>><b>        checklist  step a cannot be done before step b (one class per pair in rules.done_requires)
pairs in this workflow: p4_dev_test>p4_dev, p7_uat_test>p7_uat, p8_dev_done>p7_uat_test, p8_notify>p8_dev_done
Advisory, NOT enforced by any rule: that a human really approved (a name string passes), that a decision's decided_by is true, that evidence text is real, that owner_confirmed has a recorded decision behind it.
[exit 0]
```

```
$ python3 -B tools/run_demo.py scenarios
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
    change to a clean record                                                           classes that fire
--  ---------------------------------------------------------------------------------  --------------------------------
ok  clean new case                                                                     -
ok  unknown step id                                                                    unknown_step
ok  invalid step status                                                                step_status
ok  invalid track                                                                      track
ok  decision with an invalid decider                                                   decision
ok  decision without a choice                                                          decision
ok  skip without a reason                                                              needs_reason
ok  n_a without a reason                                                               needs_reason
ok  skip with a placeholder reason (passes: presence is checked, meaning is not)       -
ok  runs recorded before a plan                                                        runs_no_plan
ok  plan step done, plan empty                                                         plan_empty
ok  approval done without an approver                                                  approval_no_approver
ok  approval done with any approver label (passes: a string is not an approval)        -
ok  contract track, decisions step done, none recorded                                 contract_no_decisions
ok  contract track, decisions step done, one recorded (passes)                         -
ok  late status, early steps pending                                                   late_early_pending
ok  PR recorded before its draft step                                                  pr_no_draft
ok  DEV test without DEV deploy                                                        requires:p4_dev_test>p4_dev
ok  UAT test without UAT deploy                                                        requires:p7_uat_test>p7_uat
ok  tracker close-out without UAT test                                                 requires:p8_dev_done>p7_uat_test
ok  notify without close-out                                                           requires:p8_notify>p8_dev_done
ok  closed with one step pending                                                       closed_pending
ok  closed with every step resolved (passes)                                           -
ok  closed, record lacks the added-later steps (passes: older cases are not blocked)   -
ok  legacy record without a checklist, status closed (passes: rules need a checklist)  -
ok  pin is not <dataset>:<version>                                                     pin_malformed
ok  pin an older frozen version, no decision                                           pin_newer_exists
ok  pin an older frozen version, decision recorded (passes)                            -
ok  pin the newest frozen version (passes: a draft successor is ignored)               -
ok  pin a version whose only successor is a draft (passes)                             -
ok  pin a dataset with no ledger (passes: nothing to compare)                          -
ok  wrong schema                                                                       schema
ok  created date missing                                                               missing_field
ok  ticket does not start with the tracker key                                         ticket_prefix
ok  invalid case status                                                                case_status
ok  invalid root cause                                                                 root_cause
ok  invalid confirmation level                                                         expected_status
ok  invalid feeding status                                                             feeding_status
ok  dataset candidate, level unknown                                                   feeding_unconfirmed
ok  dataset candidate, level pending_bu                                                feeding_unconfirmed
ok  dataset candidate, level bu_confirmed (passes)                                     -
ok  dataset candidate, level owner_confirmed (passes)                                  -
ok  regression pack, level unknown                                                     regression_unconfirmed
ok  regression pack, level owner_confirmed (passes)                                    -
ok  artifact without a SHA-256                                                         artifact_hash
ok  artifact tracked in git                                                            artifact_in_git
46 scenarios, 0 not as expected
[exit 0]
```

The tool prints `46 scenarios, 0 not as expected`; the exit code is 0 when every row behaves as the story says and 1 when a row differs. The check against the real code (Moment 8) runs the same 46 records through both.

## Moment 6: the dataset pin and the confirmation levels (1 minute 15 seconds)

A plan may pin a dataset version (chapter 5: baseline and candidate must use the same one). Here the demo has five synthetic ledgers. Pinning an older frozen version is refused, unless a decision named `dataset_version` is recorded. A draft successor does not count: `form_beta:v1` has only a draft `v2`, so it is accepted. The refusal comes from the save, so nothing is written; after the decision, the same plan is saved and a `WARNING` still names the newer version, because the user must see it.

```
$ python3 -B tools/run_demo.py datasets
SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker.
dataset     version  parent  status
----------  -------  ------  ------
form_alpha  v1       -       frozen
form_alpha  v2       v1      frozen
form_alpha  v3       v2      draft
form_beta   v1       -       frozen
form_beta   v2       v1      draft
Pinning a version (plan --dataset-version), with no dataset_version decision recorded:
  form_alpha:v1  -> REFUSED: plan pins form_alpha:v1 but newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...
  form_alpha:v2  -> accepted
  form_beta:v1   -> accepted
  form_gamma:v1  -> accepted
  form_alpha     -> REFUSED: dataset_version must look like <dataset>:<version>, for example form_alpha:v1
[exit 0]
```

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
REFUSED: nothing was written
  - plan pins form_alpha:v1 but newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...
[exit 1]
```

```
$ python3 -B tools/case.py decide TKT-1 dataset_version --question 'Pin v1 or v2?' --choice 'keep v1' --decided-by user
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
decision dataset_version: keep v1 (by user)
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

```
$ python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
WARNING: newer frozen version(s) of form_alpha: v2; show them to the user and record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 20 pending checklist line(s), same layout as the `next` output ...]
decision dataset_version: keep v1 (by user)
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

Then the confirmation levels (chapter 6). A dataset candidate needs confirmed ground truth: either BU-confirmed or owner-confirmed. The level is a label on the record. The demo accepts `owner_confirmed` with no decision behind it; whether a decision exists is checked by a person.

```
$ python3 -B tools/case.py update TKT-1 --feeding-status candidate
REFUSED: nothing was written
  - only BU-confirmed or owner-confirmed ground truth can become a dataset candidate
[exit 1]
```

```
$ python3 -B tools/case.py update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate
TKT-1/case.json updated
[exit 0]
```

## Moment 7: a hand-edited record (45 seconds)

`case.json` is a plain file. Anyone can edit it. The tool does not watch the file; it checks the whole record whenever it saves, and when you run `validate`. Mark `p4_dev_test` done by hand (the one-line edit below changes the record the same way an editor would), then run `validate`: it finds the contradiction. From then on every save of that case is refused until the record is consistent again, even a save of an unrelated step. `list` still works, because it only reads.

```
python3 -B -c "import json,os; p=os.environ['DEMO_WORK']+'/demo_project/cases/TKT-1/case.json'; d=json.load(open(p)); d['phases']['p4_dev_test']={'status':'done'}; json.dump(d,open(p,'w'),indent=2)"
```

```
$ python3 -B tools/case.py validate
[TKT-1] p4_dev_test done but p4_dev is not done
FAIL
[exit 1]
```

```
$ python3 -B tools/case.py step TKT-1 p0_context done
REFUSED: nothing was written
  - p4_dev_test done but p4_dev is not done
[exit 1]
```

```
$ python3 -B tools/case.py list
TKT-1      intake             prod     unknown          component=invoice item=totalAmount prs=0 regression=False
[exit 0]
```

```
$ python3 -B tools/case.py step TKT-1 p4_dev done --evidence x
TKT-1  status=intake  track=accuracy  component=invoice  item=totalAmount
[x] p0_git        Git first: the service repository and the workspace repository are clean; the ticket has its own worktree and branch from the fetched base
[... trimmed: 2 pending checklist line(s), same layout as the `next` output ...]
[-] p0_trace      Read the log trace of the job (n/a)
[... trimmed: 5 pending checklist line(s), same layout as the `next` output ...]
[x] p1_approval   A human approves the plan and the decisions [approval]
[... trimmed: 7 pending checklist line(s), same layout as the `next` output ...]
[x] p4_dev        DEV deploy: code (build pipeline) and config (config store) are both live in DEV and the read-back diff is clean [approval]
[x] p4_dev_test   DEV test: a real job is verified on DEV with code and config both live
[... trimmed: 11 pending checklist line(s), same layout as the `next` output ...]
decision dataset_version: keep v1 (by user)
JIRA: status gate none yet (propose only; changing the tracker needs the user's approval)
JIRA sequence (no skipping, one step at a time): REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done
NEXT: p0_context - Read the project profile, the project notes and the notes for the form
  how: read the project settings file and the knowledge notes
[exit 0]
```

The fix is to do the missing step (or to put the file back by hand). A hand edit is therefore caught late and loudly, not silently. In the real workspace the git pre-commit hook and the agent's end-of-session check repeat `validate`, so a commit or a session end is the point where it is caught (Appendix E).

## Moment 8: is the demo the real checklist? (optional, 30 seconds)

`check_parity.py` loads the real `case_workflow.py`, `cases.py` and `dataset_pin.py` from the workspace, read-only and in process, builds records in memory, and compares step ids and order, approval flags, statuses, deciders, tracks, root causes, the tracker sequence and gates, checklist markers, the next-step answers, the dataset pin functions, and the rule classes that fire for the 46 scenarios. It writes nothing next to the real files. The output below shows the first rows and the last block; the middle rows are the same shape (`OK` plus what was compared).

```
$ python3 -B tools/check_parity.py
Parity: demo vs the real checklist code (read-only, in process; SIMULATION records)
Real files: ocr_eval_projects/src/ocr_eval_projects/{case_workflow,cases,dataset_pin}.py
Structure (real: 30 steps; demo: 30 steps)
  OK   step ids and their order
  OK   phase order (9 phases)
  OK   approval flags (9 flagged in the real list)
  OK   step statuses
  OK   deciders
  OK   tracks  real=('accuracy', 'contract', 'defect') demo=('accuracy', 'contract', 'defect')
  OK   case statuses
  OK   root causes
  OK   confirmation levels (incl. owner_confirmed)
  OK   dataset-feeding statuses
  OK   tracker status sequence
  OK   late statuses
  OK   early steps that a late status needs
  OK   added-later steps
  OK   legacy step ids
  OK   legacy ids migrated on load
Checklist behaviour (markers, next step, tracker gate)
  OK   markers [x] [-] [~] [ ] and [approval]: new case
  OK   next step: new case  real=p0_git demo=p0_git
[... trimmed: 69 line(s) ...]
  OK   dataset candidate, level owner_confirmed (passes)  demo=- real=-
  OK   regression pack, level unknown  demo=['regression_unconfirmed'] real=['regression_unconfirmed']
  OK   regression pack, level owner_confirmed (passes)  demo=- real=-
  OK   artifact without a SHA-256  demo=['artifact_hash'] real=['artifact_hash']
  OK   artifact tracked in git  demo=['artifact_in_git'] real=['artifact_in_git']
Commands of the real case.py
  mirrored by the demo:   checklist, decide, list, new, next, plan, show, step, update, validate
  not mirrored (listed):  cls-adopt, cls-promote, cls-verify, gt-update, materialize, promote, snapshot
Not compared, by design
  - titles and `how` texts of the steps (the demo's are generic and name no real script, account or profile)
  - record field names job_uuid, form, field (the demo uses reference_id, component, item) and the schema name
  - the ground-truth update ledger and the gt-update command (the step p6_gt_update exists, the ledger does not)
  - the git worktree itself: the step p0_git exists; no git command is run
  - promote, snapshot, materialize and the classification-dataset commands
  - real dates (the demo writes a fixed toy date), and config_versions, deployments, retest, tuned_on fields
  - anything that talks to a tracker, a cloud account, git or a model (the demo has none; it only prints the tracker status it would propose)
PARITY: all agree
[exit 0]
```

PASS means everything that is compared agrees at the time of writing. It also prints, by design, what is not compared: the step titles, the record field names, the ground-truth ledger, the git worktree itself, the promote, snapshot and materialize commands, the dates, and anything that talks to a tracker or the cloud. Exit 0 means all agree, 1 a difference, 3 the real files were not found (the demo stands alone). With no checkout it prints `SKIPPED` and exits 3.

## Moment 9: the advisory gaps (30 seconds, no command)

Point back at the last line of `rules`. It names four things that no rule enforces: that a human really approved (a name passes), that a decision's `decided_by` is true, that evidence text is real, and that `owner_confirmed` has a recorded decision behind it. Then say the sentence of the page: "A checklist moves the failure from forgetting to lying. Forgetting is silent; lying leaves a name, a date and a reason in the record, and that is something a reviewer can read."

## The three-command version (core path, 3 minutes)

If you have only three minutes, create the ticket before the talk (`python3 -B tools/case.py new TKT-1 --environment prod --component invoice --item totalAmount`) and run these three.

```
python3 -B tools/case.py next TKT-1
python3 -B tools/case.py step TKT-1 p1_approval done
python3 -B tools/case.py plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates 'no regression' --approver owner --dataset-version form_alpha:v1
```

| Command | One sentence | Exit |
|---|---|---|
| `next` | "One command names the next mandatory step and the tracker status the case allows." | 0 |
| `step ... p1_approval done` | "A step cannot be marked done on a contradiction; nothing is written." | 1 |
| `plan ... --dataset-version form_alpha:v1` | "An older frozen dataset version needs a recorded decision." | 1 |

## How to run it live in 10 minutes

The times are guidance for the presenter, not a measurement.

| Minutes | What | Command (from the demo folder) |
|---|---|---|
| 0:00 | Setup done before the talk | `unittest`, `capture_expected.py --check`, `export DEMO_WORK=$(mktemp -d)` |
| 0:00 | Moment 1: the whole story | `run_demo.py walkthrough` |
| 1:30 | Moment 2: the checklist and the next step | `run_demo.py workflow`, `case.py new`, `next`, `step ... p0_git done` |
| 2:45 | Moment 3: the refusals | four commands exiting 1 |
| 3:45 | Moment 4: a label is accepted | `plan`, `plan --approved-by`, `step ... p1_approval done`, `step ... skipped --reason` |
| 4:45 | Moment 5: rule classes | `run_demo.py rules`, `scenarios` |
| 6:00 | Moment 6: dataset pin, confirmation levels | `run_demo.py datasets`, `plan --dataset-version`, `decide`, `update --feeding-status` |
| 7:15 | Moment 7: a hand-edited record | the one-line edit, `validate`, `step`, `list` |
| 8:00 | Moment 8: parity with the real code | `check_parity.py` |
| 8:30 | Moment 9: the advisory gaps | none |
| 9:00 | Wrap-up: what the demo does not model | none |

If you run late, drop Moments 1, 5 and 8 and keep the three-command version.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| `no case for TKT-1 in demo_project; create it first: ...` and exit code 2 | The case was not created, or this terminal does not have `DEMO_WORK` set (each terminal and each walkthrough has its own work folder) | Run `export DEMO_WORK=...` again in this terminal, then `case.py new` |
| `REFUSED: nothing was written` and exit code 1 | That is the lesson: a rule refused the change | Run `echo $?`, read the `-` lines, say which rule it is |
| `REFUSED: ... case already exists: case.json for TKT-1` | You ran `new` twice in the same work folder | Use another ticket number, for example `TKT-2` |
| `usage: ... invalid choice: ...` and exit code 2 | A mistyped step id, status or option; the message lists the valid choices | Copy a step id from `next` |
| `EXPECTED_OUTPUT.md is out of date` and exit code 1 | Someone edited a tool, or the Python minor version differs (tested on 3.12 only) | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` as the reference |
| `validate` prints `FAIL` after a hand edit | Moment 7, or an edit you did not intend | Do the missing step, or restore the file by hand |
| `check_parity.py` prints `SKIPPED: the real ocr_eval_projects files were not found ...` and exits 3 | The demo is not inside the workspace | Skip it; pass `--real-root <workspace root>` if you have the workspace |
| `workflow error: ...` and exit code 2 | A `--workflow` file that is not a workflow (duplicate step ids, a rule naming an unknown step, not JSON) | Use `workflow.json` or `workflows/generic_10_steps.json` |
| Old tickets are in the board | You ran without `DEMO_WORK`; cases stayed in `projects/demo_project/cases/` | They are git-ignored; remove the case folders you created |
| The audience asks "is this our real tool?" | The demo is a mini re-implementation | Say: "It shares the step ids, the flags and the rule classes with the real checklist; it does not share the step texts, git, the ground-truth ledger or any system. Appendix H lists what is and is not mirrored." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| The git worktree itself | The demo has the step `p0_git` but runs no git command and creates no worktree; the real rule (one worktree and branch per ticket, the main checkout stays on the base branch) is enforced by a script and by people | [[3. The Ticket Lifecycle]], [[7. Architecture in Four Boxes]] |
| The ground-truth update ledger and `gt-update` | The step `p6_gt_update` exists; the lineage ledger, the link between a ticket and a change, and the freeze do not | [[6. Stopping Repeat Bugs and BU Blame]] |
| `promote`, `snapshot`, `materialize`, the classification commands | Turning a BU case into the permanent regression set is not simulated | [[6. Stopping Repeat Bugs and BU Blame]] |
| The text of the steps | Titles and `how` lines are generic on purpose: they name no real script, account or profile. The step ids, order and approval flags are the real ones | [[Appendix D: Reference Example, the 30-Step Workflow]] |
| Experiments, gates and staged repeats | The plan stores text (variants, documents, repeats, gates); nothing runs and no gate number is evaluated | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] |
| The trace, the original document and the config backup | The demo records that the step is done and an evidence string; it reads no log and no document | [[4. Evidence First: Intake, Trace, Original and Parity]] |
| The agent hooks | The real workspace asks or denies risky commands and refuses to end a session when checks fail; the demo has no hook | [[Appendix E: Decision and Approval Rules]] |
| The tracker, a pull request, a deploy, a UAT promotion check | The demo prints the tracker status it would propose and never sets one | [[3. The Ticket Lifecycle]], [[Appendix C: Command Reference]] |
| Real record fields and error output | The real record has `job_uuid`, `form`, `field`; the demo has `reference_id`, `component`, `item`. The real script lets a refused save surface as an error; the demo prints `REFUSED` and exits 1 | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| Approval | A done approval step is a label with a name. It is not an approval | [[Appendix E: Decision and Approval Rules]] |
| Real tickets, documents and customers | Every value is a placeholder: **SIMULATION** | [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] |

## Where "SIMULATION" appears

The tools print the label themselves, so a screenshot is never mistaken for a record.

| Where | The label |
|---|---|
| Every tour of `run_demo.py`, second line | "SIMULATION: toy ticket workflow, invented tickets and values, no network, no tracker." |
| `check_parity.py` | "SIMULATION records" in its first line |
| `EXPECTED_OUTPUT.md` | Intro line: SIMULATION, invented tickets (TKT-n), no network, no tracker |
| `case.json` dates | A fixed toy date (2000-01-01); `DEMO_TODAY` overrides it |
| Ticket ids | Always `TKT-n`; evidence strings are placeholders |

## Key takeaways

1. The checklist is a machine: one command names the next step, and a save that contradicts the record is refused with exit code 1 and nothing written. A person who is unsure runs `next`.
2. The order of work is data: a DEV test needs the DEV deploy, a tracker close-out needs the UAT test, a late status needs the early steps. A refusal lists every rule that fired, not only the first.
3. The machine checks shape, not truth: an approver name, a reason that says `n/a`, a `decided_by` label and an `owner_confirmed` level pass if they exist. Reviewers carry the rest; that is why the evidence is an id, a count or a path.
4. A dataset pin is a decision, not a default: an older frozen version is refused until a decision names why, and a hand-edited record is caught by `validate` and blocks later saves until it is fixed.
5. The demo shares step ids, approval flags, statuses and rule classes with the real checklist (the parity check agrees at the time of writing), and does not share the step texts, git, the ground-truth ledger, the hooks or any system.

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need the agent, the hooks or the dashboard to start. You need one folder per ticket, the original document, a reproduction, a permanent test for every confirmed bug, and a rule that anything shared needs a yes. Everything else is enforcement of those habits."

Three kinds of statement are mixed on this page. RULES are what our repository enforces today. GUIDANCE is what this series suggests for a team that starts smaller. DEMO CHOICES are what the demo repo does for teaching. Each section says which it is.

## The six habits (guidance)

Copy this list into your own tracker as to-do items.

- [ ] **One folder per ticket.** Put a status file and a `handoff.md` in it. Templates: [[Appendix A: Templates]].
- [ ] **Download the original document** from storage, not from the ticket. Record file name, size and SHA-256, and compare with the BU copy.
- [ ] **Reproduce before fixing.** If you cannot reproduce the BU value on the original, do not claim a fix. "Not reproducible" with repeat counts is a valid outcome (Case E).
- [ ] **Promote every confirmed bug into a regression set**, with only the confirmed fields, and rerun the whole set on every change. Check that the fields are actually scored (Case C).
- [ ] **Add approval gates** for anything shared: deploy, Jira status, database write, email, push.
- [ ] **Write a knowledge note per form** after every ticket: bug faced, what you tried, the gotcha.

Add two cheap rules once the habits stick: one working copy (worktree or clone) per ticket, so parallel tickets do not switch each other's branch; and only counts, hashes and field names in anything shared.

## What each habit protects against

| Habit | Protects against | Real case |
|---|---|---|
| Folder per ticket | "What did we do three weeks ago?" | page 2 |
| Original document | Analysing an edited screenshot or the wrong job (Case H) | page 4 |
| Reproduce first | Fixing something already fixed, or shipping nothing and not saying so (Case E) | page 4 |
| Regression set | The same bug returning; a new fix breaking an old ticket | page 6 |
| Approval gates | A push or a status change nobody agreed to | Appendix E |
| Knowledge note | Re-learning the same gotcha on the next ticket | page 2 |

## What the tooling adds (rule)

At the time of writing our repository adds four layers on top of the habits: a case tool with a checklist of nine phases and 30 steps that prints the next step; a validator that fails on a skipped step without a reason; hooks that ask before risky commands, deny a few writes and refuse to end a session while checks fail; and a commit-time check. They exist because markdown instructions alone were not followed: two replays of one ticket by two model classes with the same text both skipped routine steps (Case BA; told in the package "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit"). A human team can start with the template and discipline.

## Suggested rollout (guidance, not a rule)

| When | Step |
|---|---|
| Week 1 | Use the folder and handoff template on new tickets only |
| Week 2 | Start the regression set with the next fixed ticket; keep the original and a hash for every ticket |
| Week 3 | Add the approval list and the knowledge notes |
| Later | Add a checklist file and a validator; then, if you use an AI coding agent, hooks |

The weeks are an example, not a measured schedule.

## What this approach is not

- It is not a guarantee that a fix is right: it shows what was tested and what was not.
- It is not a Jira replacement. Jira holds the conversation and the status; the case folder holds evidence and decisions.
- It is not an approval system. A label such as "approved by" in a case is self-declared; the real approval is a person saying yes.
- It does not find bugs no one reported, and one document does not prove recall.
- It is not automatic: much of the agent's discipline is text plus a few hooks, and the hooks match text patterns, so they miss other spellings and non-shell tools (Case BH).
- It does not replace the owner's decisions about consumer-facing behaviour; it only records them.

## When this is overkill

| Situation | Better |
|---|---|
| One engineer, a few tickets a quarter | A note file per ticket and a list of confirmed cases |
| A throwaway prototype with no consumers | Skip the regression set; keep the reproduction |
| Tickets that are requirements changes, not defects | Decide with the owner; record the decision, skip experiments |
| No ground truth and no way to get a confirmed value | Keep the evidence and the "pending" status; do not build a set from system output |
| A team that will not read the output of a validator | Fix the habit first; a stricter tool will only be bypassed |

## Key takeaways

1. Six habits carry most of the value: folder, original, reproduction, regression set, approvals, knowledge notes.
2. Start on new tickets only; do not retrofit old ones.
3. The tooling enforces the habits; it does not replace them (Case BA).
4. Be clear about what this is not: no proof of correctness, no approval system, no bug finder.
5. If the team is small and the volume low, a folder and a checklist are enough.

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix A: Templates]] | [[Appendix E: Decision and Approval Rules]]

Navigation: Previous: [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: these are placeholder templates. Sections A to E match the demo repo described in [[Appendix H: Demo Repo Location and Mapping to Production]]; sections F to P are record and message skeletons that follow the agent file `.github/agents/bu-bugfix.agent.md`. Angle brackets are placeholders to replace. Content marked SIMULATION is invented to show the shape and is not real. Do not paste real document values, ticket identifiers or job identifiers into shared copies of these templates.

---

## A. Ticket folder skeleton

```
cases/<TICKET>/
  case.json
  handoff.md
  data/        (the stored original + a one-row expected result only; keep out of git)
  evidence/    (traces, config backups, drafts, PR and tracker drafts; keep out of git)
```

Scratch scripts, run logs and value dumps do not belong in the folder. Put them in a scratch folder outside the repository (for example `/tmp/<ticket>_scratch/`) and keep document values out of every file except the one-row ground-truth file.

## B. case.json (the demo repo's real structure)

These are the keys the demo tool writes. Values are placeholders.

```json
{
  "schema": "ticket-case/v1",
  "ticket": "<TICKET>",
  "project_id": "<project>",
  "jira_project": "<tracker key>",
  "status": "intake",
  "created": "<date>",
  "updated": "<date>",
  "environment": "<dev|uat|prod|unknown>",
  "reference_id": null,
  "component": "<free label, for example the product or document type>",
  "item": "<free label, for example the field or feature affected>",
  "root_cause": "unknown",
  "expected_value_status": "unknown",
  "artifacts": [],
  "prs": [],
  "runs": [],
  "regression_pack": false,
  "dataset_feeding": {"status": "not_candidate"},
  "notes": [],
  "track": "accuracy",
  "decisions": [
    {
      "key": "<decision key>",
      "question": "<what was asked>",
      "choice": "<what was chosen>",
      "decided_by": "<user|default|bu|owner>",
      "date": "<date>"
    }
  ],
  "plan": {
    "variants": "<text>",
    "documents": "<text>",
    "repeats": 1,
    "gates": "<text>",
    "approver": "<name>",
    "approved_by": "<name>",
    "approved_on": "<date>",
    "dataset_version": "<dataset>:<version>"
  },
  "phases": {
    "<step id>": {
      "status": "<pending|done|skipped|n_a>",
      "date": "<date>",
      "reason": "<required for skipped and n_a>",
      "evidence": "<optional>"
    }
  }
}
```

### Extra keys of the production case record

The production tool carries more keys than the demo. At the time of writing they include the following; the demo does not mirror all of them.

```json
{
  "job_uuid": "<job id, local file only>",
  "form": "<form name>",
  "field": "<field name>",
  "config_versions": {"before": null, "after": null},
  "deployments": [],
  "retest": {"status": "not_requested", "notes": null},
  "dataset_feeding": {"status": "not_candidate", "target_version": null, "tuned_on": false},
  "gt_updates": [{"dataset": "<dataset>", "version": "<version>", "change_id": "<id>"}]
}
```

Never put extracted values in the case record: use hashes and references. An artifact entry needs a hash and must not be tracked in git.

### Allowed values

| Key | Allowed values |
|---|---|
| `status` | from `workflow.json`. In the real workflow: `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix` |
| `root_cause` | from `workflow.json`. In the real workflow: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` |
| `track` | from `workflow.json`. In the real workflow: `accuracy`, `contract`, `defect` |
| `expected_value_status` | `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed` (fixed in the tool) |
| `dataset_feeding.status` | `not_candidate`, `candidate`, `added`, `rejected` (fixed in the tool) |
| `decisions[].decided_by` | `user`, `default`, `bu`, `owner` (fixed in the tool) |
| `phases[].status` | `pending`, `done`, `skipped`, `n_a` (fixed in the tool) |
| step ids | the `id` values of the steps in `workflow.json` |

The allowed values for status, root cause and track belong to your team. Change them in `workflow.json`, not in the code.

## C. workflow.json (the file you adapt to your team)

```json
{
  "name": "<name of your workflow>",
  "description": "<what it is for>",
  "statuses": ["intake", "in_progress", "closed"],
  "root_causes": ["unknown", "config", "code", "not_reproducible"],
  "tracks": ["accuracy", "contract", "defect"],
  "jira_status_sequence": ["To Do", "In Progress", "Done"],
  "jira_gates": [
    {"status": "Done", "requires": ["<step id>", "<step id>"]}
  ],
  "rules": {
    "plan_step": "<step id where the plan is written>",
    "approval_step": "<step id where a human approves the plan>",
    "done_requires": {"<step id>": ["<step that must be done first>"]},
    "late_statuses": ["closed"],
    "late_requires_resolved": ["<steps that must not be pending in a late status>"],
    "contract_track": {"track": "contract", "decisions_step": "<step id>"},
    "pr_step": "<step id of the PR draft>",
    "added_later": ["<step ids older cases may lack>"],
    "legacy_step_ids": {"<old id>": "<new id>"}
  },
  "steps": [
    {
      "id": "<short id>",
      "title": "<what must be true when this step is done>",
      "how": "<command or instruction for the person or AI doing it>",
      "needs_approval": false
    }
  ]
}
```

Rules for a valid file: at least one step, unique step ids, every step has `id`, `title`, `how` and a true or false `needs_approval`, and every step id used in `rules` and `jira_gates` must exist. The tool rejects an invalid file with a clear message.

Two ready-made examples ship with the demo repo: `workflows/generic_10_steps.json` (a small start) and `workflow.json` (30 steps in 9 phases, explained in [[Appendix D: Reference Example, the 30-Step Workflow]]).

## D. handoff.md template

```
---
last_reviewed: <date>
owner: <name>
---

# <TICKET> handoff: <component> <item> (<environment> case)

Ticket state lives in case.json next to this file.

## 1. Goal and decisions
- Bug: <one or two sentences, no document values>
- Decisions (who decided): <list>

## 2. Evidence (no document values)
- Original input: <file name>, <size>, sha256 <first 8 characters>
- Reproduction on the deployed system: <result as counts>
- Experiment results: <counts, run references>
- Real job verified: <environment, date>

## 3. Open items
- <what is still unconfirmed or blocked, and what is needed>

## 4. Git
- Service worktree: <path>, branch: <name>, base: <ref and short commit>, pushed: <yes|no>
- Workspace repo: branch <name>, last commit <short>
```

## E. Knowledge note per component (one row per ticket)

| Ticket | Bug faced | What we tried | Gotcha |
|---|---|---|---|
| <TICKET> | <short description> | <levers and results> | <what to remember> |

## F. Plan record (written before any model call)

Command shape (placeholders): `case.py plan <TICKET> --variants "<text>" --documents "<text>" --repeats <n> --gates "<text>" --approver <name> --dataset-version <dataset>:<version>`; after approval `case.py plan <TICKET> --approved-by <name>` and `case.py step <TICKET> p1_approval done`.

```
Plan for <TICKET> (track: <accuracy|contract|defect>)
- Lever order tried so far: <free checks, smoke, ...>
- Variants: baseline = <current behaviour>; candidate = <ONE change>
- Dataset: <dataset>:<version> (pinned; newer frozen version? <none | decision key>)
- Documents run: <n> of <N> with ground truth; ground-truth rows with a target value: <k>
- What this can and cannot prove: <for example "k = 0: only no-regression on blanks">
- BU pack: promoted cases of this form <count>; matrix reruns them automatically (--bu-cases auto)
- Repeats: 1 baseline + 1 candidate first; 3 + 3 only after an audited improvement
- Gates (ten clauses in the agent file, worst baseline run): <list or "as in the agent file">
- Approver: <name>
```

## G. Decision record

Command shape: `case.py decide <TICKET> <key> --question "<text>" --choice "<text>" --decided-by <user|default|bu|owner>`.

```
Decision <key>
- Question: <what was asked>
- Options considered: <A, B, C with one-line consequences>
- Choice: <what was chosen>
- Decided by: <user|default|bu|owner>   (default means: the user was unavailable; list as an open item)
- Consequence for the consumer or BU: <one line>
```

## H. Worktree record (the evidence of step p0_git)

```
Service repo: <service repo name>   main checkout left on: <develop, untouched>
Worktree: <service repo parent>/_worktrees/<ticket-lower>
Branch: fix/<ticket-lower>[-<topic>]   created from <fetched base ref> @ <short commit>
Reused or new: <new | reused existing fix/<ticket>* branch>
Status check: git status --short --branch -> <clean | list of modified tracked files, then ASK>
Workspace repo: <branch main> @ <short commit>, git status --short empty: <yes|no>
Evidence line: "<worktree path> fix/<...> from <base>@<sha>; workspace main@<sha>"
```

If the worktree exists or the branch is checked out elsewhere, another session owns it: stop and ask. Never force, remove or reset it.

## I. Escalation-round log (accuracy track, at most three rounds)

```
Round <1|2|3>   told to the user at the start: <yes>
1. View: control arm n=<>, diagnostic arm n=<> (at least 8 each); failure class <>; control stability <>
   Hypothesis (no document values): <where to look>
2. Adjust: ONE change to the target hint; file <name>; sha256 <first 8 characters>
3. Predict without the diagnostic field, ONE pass: n=<8>, exact <x>/<n>; baseline same session <y>/<n>
   Clearly better? <yes|no>  (no: write the round down and go to the next hint)
4. Audit (only if yes): outputs real, no document-specific wording, conflicts with other sentences <none|list>,
   expected regressions <list>; extra repeats <results>; release documents <n> x <runs>: regressions <list + failure class>
5. Repeat or stop: <next round | negative result and question to the user>
```

Failure classes used in the agent file: whitespace, dropped, substituted, extra, empty.

## J. Hint record (one per candidate hint)

```
Target: <form>.<field>    Hint file: <name>    sha256: <first 8 characters>
Change from the previous hint: <one sentence, general wording>
Same-session baseline: <exact rate>   Candidate: <exact rate>   n per arm: <>
Documents that got worse: <labels and failure class | none>
Verdict: <dropped | audited | accepted by decision <key>>
```

## K. Ground-truth change record

Tool shape (the version tool asks the user before `new`, `add-change`, `apply` and `freeze`): `new --from <frozen> --to <next>`, `add-change --ticket <> --trigger <bu_rule|gt_error|schema_change|policy_change> --decision-key <> --field <> --op <set_if_blank|replace_exact|drop_column|add_column|fill_from_file|replace_from_file|keep_documents> --expect-changed <count> --confirmation-kind <bu|owner_rule|pipeline_probe> --confirmation-ref <> --reason <>`, `apply`, `verify`, `freeze --approved-by <name>`.

```
Change <change_id> in <dataset> <version> (state: <draft|frozen>)
- Ticket (case letter in shared text): <>    Trigger: <>    Decision key: <>
- Field: <>    Operation: <>    Cells changed (counts only): <n>
- Confirmation: <bu | owner_rule | pipeline_probe>   Reference: <where the confirmation is recorded>
- Reason: <one sentence, no values>
- Linked in the case: case.py gt-update <TICKET> --dataset <> --version <> --change-id <>
- Step p6_gt_update evidence: "<dataset> <version> <change_id> <draft|frozen>"
```

A probe confirmation never freezes a version.

## L. PR description (at most 4000 characters, saved in evidence/)

```
## Objective
<one or two sentences>
## Root cause
<bucket and one-line explanation, no values>
## Change
<code | config | both; files by role; what is off by default>
## Related PRs and merge order
<none | list by reference>
## Results
| Arm | Target field | Whole form | HIGH-wrong | p95 latency | Failed |
|---|---|---|---|---|---|
| baseline (worst of n) | <> | <> | <> | <> | <> |
| candidate | <> | <> | <> | <> | <> |
Regressing documents: <labels or none>   BU pack: <no promoted case worse | list>
## Trade-offs
<accepted regressions, each with its decision key>
## Tests
<targeted, full suite counts, linter clean>
## Deployment and rollback
<order: PR merge, config push after the merge; rollback: restore backed-up items or revert and redeploy>
```

## M. Tracker comment skeleton (SIMULATION content)

The agent's headings are fixed; the content below is INVENTED and labelled SIMULATION.

```
## Implementation update
SIMULATION: The fix is developed and verified on DEV. UAT: pending batched deploy.

### Root cause
SIMULATION: the crop band missed the table on one layout variant of FormA, so fieldA was read as empty.

### Fix
SIMULATION: config-only change to the crop band of FormA; no code change.

### Evidence
Local, not production approval. SIMULATION: baseline 1 run, candidate 1 run, fieldA recall 0 of 1 -> 1 of 1; no other document of the set got worse.

### DEV status
SIMULATION: one real job verified on DEV after code and config were live.

### Validation
SIMULATION: ten gate clauses applied against the worst baseline run; all passed on this sample.

### Next steps
SIMULATION: promote to UAT with the next batch, retest in UAT, then notify the PM.

No status transition was made.
```

## N. BU message skeleton (draft only, SIMULATION content)

The agent saves the draft and never sends it. Dates and contacts stay placeholders.

```
Case: <TICKET>
What was fixed: SIMULATION: fieldA on FormA is now returned when the table sits in the lower band.
Document to re-test: <the document BU reported>
Expected result: SIMULATION: fieldA present with the value BU stated.
Environment: <UAT | production>
Deadline: <date placeholder>     Contact: <contact placeholder>
Note: SIMULATION: one unrelated field on another layout is still LOW; it is out of scope of this change.
```

## O. Manager email (six short lines, draft only)

```
1. What was wrong: <one line>
2. What changed: <one line>
3. Numbers: <two numbers> and the regression: <document count or none>
4. Risk: <one line>
5. Decision needed: <one line or none>
6. Dates: <placeholders>
```

## P. Closing comment to the PM (after Dev Done)

```
## Fix delivered
Outcome: <fixed | not reproduced | negative result>   Environments: <DEV, UAT>
What to expect: <one or two lines, no document values>
No status transition was made.
```

---

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: this page defines the terms used in the bugfix series and answers the questions people ask most. A definition marked (repo) comes from the code or the agent file `.github/agents/bu-bugfix.agent.md`; one marked (guidance) is the series' own wording. Terms that belong to other presentations are defined briefly here and in depth in those presentations (plain-text pointers, not links). Use the glossary to keep a user's words consistent; use the FAQ before inventing an answer.

---

## Glossary

| Term | Meaning |
|---|---|
| BU | The business unit that reports bugs and consumes the output. In this workflow the PM talks to BU; the engineer does not chase BU for a retest. |
| Ticket | One tracker item reported by BU. One ticket gets one case. |
| Case | The local folder for one ticket: the case record, the handoff note, a `data/` folder and an `evidence/` folder. Git-ignored; only templates are tracked. |
| Case record | `case.json`: status, root cause, track, decisions, plan, run references and the phase checklist. It never holds document values. |
| Checklist | The ordered list of steps stored in the case record. `case.py next` prints it and the next mandatory step. At the time of writing: 30 steps in 9 phases. |
| Step | One checklist item with an id such as `p4_dev`. Its status is `pending`, `done`, `skipped` or `n_a`; the last two need a reason. |
| Phase | A group of steps (`p0` intake to `p8` close). The agent file also describes a "Phase 9" that has no checklist step. |
| Approval flag | `[approval]` on a step: the agent must stop and ask the user. Advisory: the validator does not check that an approval happened (except for the plan). |
| Track | The kind of ticket: `accuracy` (wrong or blank value), `contract` (value right, shape or type wrong for consumers), `defect` (a deterministic code bug). |
| Root cause | The bucket the investigation ends in: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra` or `not_reproducible`. |
| Decision | A recorded choice with a question, a choice, a decider and a date. Deciders: `user`, `default`, `bu`, `owner`. |
| Plan | What will be run and judged, written and approved before any model call: variants, documents, repeats, gates, approver, dataset version. |
| Lever | The thing you change to fix a value, cheapest first: hint, postprocess, crop or region or DPI, second lane, model or effort, code. |
| Baseline and candidate | The two arms of a comparison: current behaviour and the changed behaviour, on the same data and in the same session. |
| Staged repeats | Run one baseline and one candidate first; run the extra repeats (3 + 3 in total) only after the first pass improved and was audited. |
| Gate | A pass or fail clause a change must meet before it ships (at the time of writing the agent file lists ten clauses, measured against the worst baseline run). |
| A/A check | The spread between repeats of the same arm; a change must stay within it to count as "no regression by noise". |
| Frozen dataset | A versioned dataset that is never edited, so results stay comparable. |
| Dataset pin | The plan names one dataset version, never "latest"; a newer frozen version needs a recorded user choice. |
| Ground truth | The correct value of each field of a document, used for scoring. |
| Expected-value status | `unknown`, `pending_bu`, `bu_confirmed` or `owner_confirmed`. Only the last two may feed the regression set. |
| Owner-confirmed | The workspace owner stated or confirmed the value, so BU confirmation is not needed; reports say so. |
| Derived value | A value obtained by an explicit owner rule (for example the same output in three of three local runs); it stays `pending_bu` until confirmed. |
| Dataset promotion | Turning a fixed BU bug into a permanent regression case without touching the frozen benchmark. |
| BU pack | The set of promoted BU cases of a form (`bu_reported_cases`). The matrix reruns the newest snapshot automatically; only confirmed fields are scored. |
| Snapshot | A manifest of promoted cases (references and hashes, no data), frozen once per batch and never edited after a run used it. |
| Scope | The list of fields confirmed for a promoted case; only those cells are scored. |
| Ground-truth version | A new frozen or draft version of the main dataset after a wrong or stale value is corrected; changes go through the version tool and a ledger. |
| Parity | Reproducing the BU value on the deployed config with the original document and production page size, before changing anything. |
| Original document | The file in storage under the job id. It is the golden source, not the BU copy. |
| Lane | One extraction path in the pipeline. The second lane re-reads selected fields (see "Extraction Pipeline Patterns"). |
| Validator | A second model call that checks the extracted value and sets confidence. |
| HIGH and LOW | Whether the pipeline trusts a value enough to skip human review (see "Confidence and Review Economics"). |
| Escaped HIGH-wrong | A wrong value that carried HIGH confidence, so no human would have reviewed it. A gate clause says it must not rise. |
| Escalation loop | A bounded diagnostic procedure (at most three rounds) for a field that stays wrong after the usual levers: view, adjust, predict without the field, audit, repeat or stop. |
| Diagnostic probe | A viewing aid that injects a field in memory to see what the model reads. Never shipped, never part of a prediction or a profile. |
| Negative result | An investigation or experiment showing no change is needed or a lever does not help. Recorded, not discarded. |
| Worktree | A separate checkout of the service repo for one ticket on its own fix branch; the main checkout stays on `develop`. |
| Fix branch | The ticket's branch in the service repo, created from the fetched base; never committed on the base. |
| Mirror | The experiment repo's copy of the deployed config, kept byte for byte equal and synced only after a merge. |
| Promotion check | A read-only pre-check before a develop-to-UAT promotion with verdicts `SAFE`, `REVIEW`, `BLOCKED` or `NOTHING`. |
| Freeze rule | While a promotion or back-merge PR waits, no other PR completes into `develop` or `uat`. |
| Hook | A script the editor runs before a tool call, at session start and at the end of a turn. It asks, denies or blocks; it never decides for the user. |
| Handoff | `handoff.md` next to the case record: design, evidence, branch and head, open items. No customer values. |
| Knowledge note | One file per form with one row per ticket: bug faced, what was tried, gotcha. |
| Scenario | A numbered situation (S01 to S25) with a template for what to do, such as "cannot reproduce" or "reopened ticket". |
| Phase 9 exception | The one approved place where real values may appear: a tracker comment of the UAT retest for the fields BU reported. See [[Appendix E: Decision and Approval Rules]]. |
| Advisory | Said of a step or flag the code does not check: the record says done, and nothing proves it. |

## FAQ

**1. Can I use this without the agent?**
Yes. Use the folder, the templates, the original-document habit and the regression set. The agent and hooks only enforce the habit.

**2. Where does customer data go?**
Into git-ignored folders only: the stored original and the one-row ground-truth file. Never into tracker comments, chat, pull requests, knowledge notes or these pages. One approved exception: see question 22.

**3. What if I cannot reproduce the bug?**
Record the evidence, state that it did not reproduce, and propose a decision: close with no change, or ask BU for a fresh example. Do not change code to chase it. A retest by our own UAT job is the usual closing evidence.

**4. What if BU never confirms the expected value?**
Derive it only by an explicit owner rule and record that rule as a decision, or ask the owner to confirm it (`owner_confirmed`). Say in every report which one it is.

**5. Why one tracker status at a time?**
The tracker enforces `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done` and does not allow skipping. Each move is confirmed so no status is claimed before the evidence exists.

**6. Why is the original document so important?**
BU may crop or edit the image they attach. The stored original is the only golden source; the BU copy is compared with it and noted, not used.

**7. Why a worktree per ticket?**
Parallel sessions would otherwise switch each other's branch in the one main checkout. The main checkout stays on `develop`; a worktree holds the fix branch and is removed after the merge, after asking.

**8. Why run 1 and 1 before 3 and 3?**
A candidate that fails the first pass does not deserve the remaining repeats. The extra repeats are for a candidate that improved and passed an audit of its outputs.

**9. What does a gate failure mean?**
Move to the next lever, or record an owner-accepted trade-off in writing. "Inconclusive" means measure more, not ship.

**10. Does a defect ticket need the A/B experiment?**
No. Write a failing test on the base first, make it pass, run the reported document end to end, and run a small regression sample; repeats only for the model-dependent parts.

**11. Why is the config push only after the PR is merged?**
The runtime config store is shared by every ticket. A push from a feature branch can overwrite another ticket's profile. Push from a clean checkout of the merged branch, one ticket at a time, with a backup and a read-back diff.

**12. Who closes the ticket?**
The PM, after BU. We set `Dev Done` after our own UAT retest and post the notification comment; we do not ask BU to retest for us.

**13. What if SSO has expired mid-ticket?**
Ask the user to log in and wait. Do not skip the trace silently, and never disable certificate checks.

**14. What does the stop hook do?**
At the end of a turn it runs the case validation, the docs check and the dataset-version verification; if one fails it blocks the stop once and shows the failures. It is a safety net, not a replacement for running them yourself.

**15. Is a ticked checklist proof the work was done?**
No. It proves the record is consistent. Evidence is optional text, the approval flag is advisory and "decided by" is self-declared. Read the evidence behind each `done`.

**16. What if UAT passed and later fails again with identical inputs?**
Use the parity-proof scenario (S25): capture the same fingerprint now, read-only, diff it against the one from the pass, repeat the document on UAT and on a pinned local run, and fill the proof matrix. All controlled inputs equal means the cause is outside our change; any difference means drift. Wording stays factual.

**17. What if two tickets touch the same field?**
Stop and ask. For ground truth, the later ticket is promoted with its own confirmed fields and a collision is refused; for config, merge the base into the branch, re-test and check the other ticket's field is unchanged.

**18. When do I use the escalation loop?**
When an accuracy-track field still fails after the second lane, a higher-resolution crop and two hint attempts. At most three rounds, the user told at the start of each; after that, record a negative result and ask.

**19. Where do lessons go?**
In the form's knowledge note (one row per ticket) and the case handoff. A repository-level fact goes in the repository state block. Never in a new file in the docs folder.

**20. Can several tickets share one experiment?**
Yes, tickets on the same form can be bundled into one experiment. Code changes never ride in a config PR.

**21. What if the user is not available for a decision?**
Take the safer default, record it with `--decided-by default`, and list it as an open item.

**22. What is the one exception to "no document values anywhere"?**
After our own UAT retest, the response for the fields BU reported may appear in one tracker comment so BU can audit it. It is approved in advance, recorded per ticket, and never copied to git, notes, docs, chat summaries or the PM comment.

**23. Does the workflow cover the PH project?**
It uses the same case templates with documented differences. The job-id trace tool does not apply there (use the model-check and app-config tools), and the owner is asked before any branch is created in that service repo.

**24. Can I reuse these gate numbers for my team?**
Treat them as that team's choices written in the agent file. Pick your own, write them down before the first run, and label them.

**25. When is this overkill?**
For a one-off fix with no consumer risk and no repeat risk. Chapter 10 lists the minimum version and when to stay with it.

**26. Does the demo run git or talk to the tracker?**
No. The demo models only the case folder, the checklist, the rules and the tracker gates, with invented tickets (SIMULATION). The real workflow adds the integrations.

---

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Reference Example, the 30-Step Workflow]]

> AI reader note: this page lists (1) the production commands that matter for one BU bug-fix ticket (the case tool, the worktree script, the trace, the config backup, the pull-request scripts, the UAT promotion check, the dataset version tool and the field diagnostic probe) and (2) every command of the bugfix workflow demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings (and, for the case tool and the UAT check, the modules behind them); none was run for this page, because they need cloud credentials, a git remote or the private case folders. The demo commands were all run on 2026-11-27 with Python 3.12.4 (SIMULATION data). Placeholders such as `<TICKET>`, `<job-id>`, `<sso-profile>` are deliberate: real values live in the project's `bugfix_profile.json` and in local case files, and are not repeated in this series. Never paste document values, job ids, ticket ids, bucket, table or log-group names or host names from a command's output into chat, tickets or documents.

---

## Conventions

- Paths of production scripts are relative to the workspace root. The ticket scripts live in `ocr_eval_projects/scripts/bugfix/` and run with the project Python, `ocr_eval_mlflow/.venv/bin/python` (`PY` below). Each reads `ocr_eval_projects/projects/<project>/bugfix_profile.json` (environments, single sign-on profile, region, log group, tables, git paths). The default `--project` of the scripts is the main OCR project folder, `vision_document_ocr`.
- Exit codes: `0` success. An uncaught exception ends with a traceback and exit `1`. `argparse` errors (a wrong option or an invalid choice) exit `2`. `SystemExit("text")` exits `1`. Where a script uses another convention, its entry says so.
- Marks that decide whether to run a command:
  - **Read-only**: reads files, git or the cloud and prints. Nothing is written except where the entry says so.
  - **Writes local files**: writes the case folder (`cases/<TICKET>/...`, local only, git-ignored) or a scratch folder under `/tmp`. Scratch files can hold document values; treat them as private.
  - **Writes local git state**: creates or removes a worktree or a branch on this machine. Nothing is pushed.
  - **Writes shared state**: creates or changes something other people see (a pull request). These need the user's approval first and have a dry-run or an explicit confirm.
  - **Calls a model**: spends model budget. The plan comes first.
- Ask before: push, PR create or update, DynamoDB write, deploy, delete, Jira comment or status change, email (Appendix E). No command on this page pushes by itself.
- Commands that read AWS need a valid single sign-on session: `aws sso login --profile <sso-profile> --no-browser`; the user opens the URL. If the session has expired, ask the user to log in and wait; never skip the step silently and never disable certificate verification.
- Do not run the production commands from this series folder or from the demo folder. The demo has its own tools (second half of this page) and never calls a production script.

### Which command, when

| You want to | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Create the case folder and record | `case.py new <TICKET> ...` | Writes local files | Assistant |
| Know the next mandatory step and the tracker status the case allows | `case.py next <TICKET>` | Read-only | Assistant, at the start of every session |
| Mark a step, write the plan, record a decision | `case.py step`, `plan`, `decide` | Writes the local case record | Assistant |
| Check every case | `case.py validate` | Read-only | Assistant, before ending a session; the hooks repeat it |
| Give the ticket its own branch and checkout | `service_worktree.py add --ticket <TICKET>` | Writes local git state | Assistant, step 1 |
| Read one job's trace | `trace_job.py --env E --job ID --ticket T` | Writes local files; reads logs | Assistant, after the user logs in |
| Back up and compare the deployed config | `config_snapshot.py backup`, `diff` | Writes local files; reads the config tables | Assistant |
| Diagnose which reading of a field is wrong | `field_diagnostic_probe.py ...` | Calls a model; writes local files | Assistant, with an approved plan |
| Freeze or version the ground truth | `case.py promote`, `snapshot`, `materialize`; `dataset_version.py ...` | Writes local files | Assistant; `new`, `add-change`, `apply` and `freeze` ask the user |
| Draft or open a pull request | `open_pr.py`, `update_pr.py` | Dry-run by default; `--confirm` writes shared state | Assistant drafts; the user approves |
| Check a develop-to-UAT promotion | `uat_promote_check.py --repo ... --tickets ...` | Read-only (fetches origin) | Assistant |
| Practise all of the above on invented data | `tools/case.py`, `tools/run_demo.py` (demo) | Nothing outside the demo work folder | Anyone |

## Production commands

### A. `ocr_eval_projects/scripts/bugfix/case.py`: the case record and its checklist

Purpose: create, update and validate `cases/<TICKET>/case.json`, drive the 30-step checklist, record the plan and decisions, and promote a confirmed BU case into the regression set. Method: [[2. Core Idea: One Ticket, One Folder]], [[3. The Ticket Lifecycle]], [[6. Stopping Repeat Bugs and BU Blame]]. The step ids are in [[Appendix D: Reference Example, the 30-Step Workflow]].

```
PY ocr_eval_projects/scripts/bugfix/case.py [--project <project_id>] <command> [arguments]
```

Every save validates the whole record first. If validation fails, the script raises `CaseError` with the problems joined by `; `, ends with a traceback and exit `1`, and writes nothing. (The demo prints a clean `REFUSED` instead.) Commands that need a case and find none print how to create it and exit `2`.

| Command | What it does | Key options | Changes anything? |
|---|---|---|---|
| `new <TICKET>` | Create the case; prints the path of `case.json`. Refuses an existing case | `--environment` (default `unknown`), `--job-uuid`, `--form`, `--field` | Writes local files |
| `update <TICKET>` | Change fields; `--pr`, `--run`, `--note` append, the rest replace | `--status`, `--root-cause`, `--track`, `--expected-value-status`, `--regression-pack yes\|no`, `--feeding-status`, `--tuned-on yes\|no`, `--environment`, `--job-uuid`, `--form`, `--field`, `--pr`, `--run`, `--note`, `--config-before`, `--config-after`, `--retest-status` | Writes local files |
| `show <TICKET>` | Print the whole `case.json` | none | Read-only |
| `list` | One line per case: ticket, status, environment, root cause, form, field, PR count, regression pack | none | Read-only |
| `validate` | Check every case and the links between cases and ground-truth ledgers; prints `[<TICKET>] <problem>` lines, then `PASS` or `FAIL` | none | Read-only |
| `next <TICKET>` | Print the checklist, recorded decisions, the Jira line and `NEXT: <step>` with a `how:` line | none | Read-only |
| `checklist <TICKET>` | Same output; `--init` adds a checklist to a legacy case | `--init` | `--init` writes local files |
| `step <TICKET> <step_id> <pending\|done\|skipped\|n_a>` | Mark a step; the date is recorded | `--reason` (needed for `skipped` and `n_a`), `--evidence` (run id, job id, commit or path; never a document value) | Writes local files |
| `plan <TICKET>` | Write or approve the plan; fields are merged | `--variants`, `--documents`, `--repeats N`, `--gates`, `--approver`, `--approved-by`, `--dataset-version <dataset>:<version>` | Writes local files |
| `decide <TICKET> <key>` | Record a decision; the same key replaces the earlier one | `--question`, `--choice`, `--decided-by user\|default\|bu\|owner` (all required) | Writes local files |
| `gt-update <TICKET>` | Link a case to a change in a dataset ledger (checked against the ledger) | `--dataset`, `--version`, `--change-id` (all required) | Writes local files |
| `promote <TICKET>` | Copy a BU-confirmed or owner-confirmed case (document and one-row ground truth) into the BU regression folder next to the frozen dataset and record it on the case | `--input`, `--ground-truth` (both required), `--tuned-on`, `--fields a,b`, `--additional-document` | Writes local files (private data) |
| `snapshot <form>` | Freeze the promoted cases of a form into a manifest `snapshots/<YYYYMMDD>.json` (references and hashes, no data); an unchanged case set reuses the newest snapshot and writes nothing | none | Writes local files |
| `materialize <snapshot>` | Build a runner input root from a snapshot, hash-verified; prints a JSON summary | `--out` (required), `--exclude-tuned-on` | Writes local files |
| `cls-promote`, `cls-adopt`, `cls-verify` | The same idea for the classification dataset: add a confirmed document, tag one already there, or check every label has its file and hash | `cls-promote`: `--input`, `--class-code`, `--internal-code`, `--tuned-on`, `--additional-document`; `cls-adopt`: `--file`, `--internal-code`, `--tuned-on` | `cls-verify` is read-only; the others write local files |

Allowed values (read from the code at the time of writing): statuses `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`; root causes `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`; tracks `accuracy`, `contract`, `defect`; confirmation levels `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed`; feeding statuses `not_candidate`, `candidate`, `added`, `rejected`; step statuses `pending`, `done`, `skipped`, `n_a`; deciders `user`, `default`, `bu`, `owner`.

Behaviour worth knowing:
- `next` and every command that prints the checklist end with `JIRA: status gate ...` and the allowed order `REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done`. The tool proposes only two statuses itself: `Dev Test` (after `p4_dev`, `p4_dev_test` and `p5_jira`) and `Dev Done` (after `p7_uat_test` and `p8_dev_done`). `In Progress` is proposed by the agent's text after `p0_jira`. Changing Jira needs the user's approval.
- `plan --dataset-version`: pinning an older frozen version with no recorded `dataset_version` decision is refused by the save. Once a decision exists the plan is saved and a `WARNING` names the newer version.
- `plan --approved-by` prints `plan approved; also run: case.py step <T> p1_approval done`. The approval step is marked separately.
- `promote`, `cls-promote` and `cls-adopt` refuse a case whose confirmation level is not `bu_confirmed` or `owner_confirmed`. `promote` also refuses a case with no form, a duplicate document and an already confirmed field.
- Exit codes: `0` ok or `PASS`; `1` `validate` found problems, `gt-update` rejected the link (prints `[ERROR] ...`), or an uncaught `CaseError` or `ValueError`; `2` the case does not exist, or an argparse error.

### B. `ocr_eval_projects/scripts/bugfix/service_worktree.py`: one worktree per ticket

Purpose: give each ticket its own checkout of the service repository so that the main checkout stays on the base branch and parallel sessions never switch each other's branch. This is step `p0_git`. Method: [[3. The Ticket Lifecycle]], [[7. Architecture in Four Boxes]].

```
PY ocr_eval_projects/scripts/bugfix/service_worktree.py <add|remove|show> --ticket <TICKET> [--topic <word>] [--base origin/develop] [--project <project_id>]
```

| Command | What it does |
|---|---|
| `add` | Fetch origin (`--prune`), then create the worktree `OCR_AWS/_worktrees/<ticket-lowercase>` on branch `fix/<ticket-lowercase>[-<topic>]` from the freshly fetched base (never from a local branch); reuse an existing branch of that ticket if one exists; link the main checkout's `.venv` and `.env` into the worktree; print a JSON summary (`worktree`, `branch`, `base`, `base_sha`) |
| `remove` | Unlink those two links, then `git worktree remove` (no force) |
| `show` | `git worktree list` |

Changes anything? Writes local git state (a worktree and a branch, never pushed). Never uses `--force`. If the worktree folder already exists it stops with a message to reuse it or ask before removing. A git failure stops with `SystemExit` and exit `1`. A branch can be checked out in one worktree only, which also blocks two sessions on one ticket. The service repository itself must be clean first (the agent checks it, then `fetch`, `switch develop`, `pull --ff-only`).

### C. `ocr_eval_projects/scripts/bugfix/trace_job.py`: one job's trace

Purpose: read the log events that contain one job id, save them into the case evidence folder and print counts of six markers; with `--result` also read the stored result from the job table. Detail and reading guide: package "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" (plain text, a separate presentation).

```
PY ocr_eval_projects/scripts/bugfix/trace_job.py --env <dev|uat|prod> --job <job-id> --ticket <TICKET> [--result] [--label <name>] [--days N] [--project <project_id>]
```

- Options: `--env`, `--job`, `--ticket` are required; `--days` is a search window, default `30`; `--label` suffixes the events file; `--result` also saves the full stored result to a scratch folder under `/tmp` (outside git; holds document values; only counts are printed).
- Changes anything? Writes local files; reads logs (and one job-table item with `--result`). Never writes to the cloud.
- Exit codes: `0` events found; `2` none found (it prints a `[NOT FOUND]` line and suggests another environment); an expired session or an unknown profile ends with a traceback and exit `1`.

### D. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff of the deployed config

Purpose: take a read-only backup of the deployed profile and feature-config items that match a filter, and compare two backups by item key (added, removed and changed keys, never values). Used before and after a config push (steps `p0_config`, `p4_dev`, `p7_uat`). Detail: package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" (plain text).

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env <dev|uat|prod> --ticket <TICKET> --filter <text> [--label before]
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left-folder> <right-folder>
```

- `backup` scans both config tables, keeps items whose JSON contains `--filter`, writes `config_<label>_<env>_<timestamp>/` into the case evidence folder and prints one line per table. Default `--label` is `before`. Changes anything? Writes local files; reads the config tables.
- `diff` reads two local folders and prints a JSON summary. Read-only. Exit `0` when nothing differs, `1` when something does.

### E. `open_pr.py` and `update_pr.py`: pull requests (dry-run by default)

Purpose: create or update an Azure DevOps pull request. Both print a `[DRY-RUN]` line (the target, the description length against the 4000-character limit) and stop unless `--confirm` is given. Creating or updating needs the user's explicit approval first (Appendix E). The credential comes from the stored git credential and is never printed.

```
PY ocr_eval_projects/scripts/bugfix/open_pr.py --repo <local clone> --source <branch> [--target <branch>] --title "<text>" --description-file <file> [--confirm] [--project <project_id>]
PY ocr_eval_projects/scripts/bugfix/update_pr.py --repo <local clone> --pr-id <n> [--title "<text>"] [--description-file <file>] [--comment-file <file>] [--close-thread <n> ... --close-note "<text>"] [--confirm]
```

| Option | Meaning |
|---|---|
| `--repo` | Local clone whose `origin` is the pull-request host (required) |
| `--source`, `--target` | Branches; `--target` defaults to the project's configured target branch (`open_pr.py` only) |
| `--description-file` | The description, kept to 4000 characters; `update_pr.py` also refuses a description that fails its checks |
| `--comment-file`, `--close-thread`, `--close-note` | `update_pr.py` only: post a comment thread, or reply to and close a thread (`--close-thread` repeats and needs `--close-note`) |
| `--confirm` | Really create or update. Without it nothing is sent |

Changes anything? Dry-run: nothing. With `--confirm`: writes shared state (a pull request). `open_pr.py` prints `created PR <id>` after a confirmed create. `update_pr.py` needs at least one of `--title`, `--description-file`, `--comment-file`, `--close-thread` (otherwise exit `2`).

### F. `ocr_eval_projects/scripts/bugfix/uat_promote_check.py`: can develop be promoted to UAT?

Purpose: before the develop-to-UAT pull request (step `p7_uat`, "step 7a"), report whether UAT can be fast-forwarded to develop without rewriting any commit, which tickets the promotion would carry, and a verdict. It fetches origin and never pushes or calls the pull-request host. Method: [[3. The Ticket Lifecycle]]; release side: package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" (plain text).

```
PY ocr_eval_projects/scripts/bugfix/uat_promote_check.py --repo OCR_AWS/vision-document-ocr-service --tickets <TICKET[,TICKET...]> [--source origin/develop] [--target origin/uat] [--no-fetch] [--write-description <file>]
```

Prints the two commits, the number of commits only on the target (must be 0), the commits promoted (commits of tickets you did not list are flagged `[other ticket]`), the content difference and a verdict line.

| Verdict | Meaning | What to do | Exit |
|---|---|---|---|
| `SAFE` | The target is an ancestor of the source and every promoted commit belongs to the listed tickets | The pull request can be completed with Rebase and fast-forward: no commit is rewritten, no merge commit is added | 0 |
| `REVIEW` | Still fast-forwardable, but commits of other tickets would go to UAT too | List them and ask the user to accept or wait; do not create the pull request before the answer | 0 |
| `BLOCKED` | The target has commits the source lacks | Do not offer Rebase and fast-forward; the owner of those commits and the user review the diff, or a merge without fast-forward is chosen knowingly | 1 |
| `NOTHING` | The target already contains the source | Go on to the config push step | 1 |

`--write-description` writes a pull-request description (kept under 4000 characters) with the check result, to be passed to `open_pr.py`. Freeze rule (from the agent text): while a develop-to-UAT pull request or a back-merge pull request waits for approval, no other pull request may complete into `develop` or `uat`; afterwards `origin/develop` and `origin/uat` must show the same hash. Changes anything? Read-only (it fetches origin; it writes a file only with `--write-description`).

### G. `ocr_eval_mlflow/scripts/datasets/dataset_version.py`: versioned ground truth

Purpose: change a frozen ground-truth dataset only through a new draft version with a ledger (`lineage.json`), then verify and freeze it. Method: [[6. Stopping Repeat Bugs and BU Blame]]; ground-truth governance in depth: package "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" (plain text).

```
PY ocr_eval_mlflow/scripts/datasets/dataset_version.py <command> --dataset-dir <datasets>/<family>/<country>/<dataset> [options]
```

| Command | What it does | Options |
|---|---|---|
| `new` | Create a draft child version | `--from <parent>`, `--to <new>` |
| `add-change` | Record one change; the decision is read from the ticket's case (it must be decided by the user) | `--version`, `--ticket`, `--trigger bu_rule\|gt_error\|schema_change\|policy_change`, `--decision-key`, `--field`, `--op set_if_blank\|replace_exact\|drop_column\|add_column\|fill_from_file\|replace_from_file\|keep_documents`, `--expect-changed N`, `--confirmation-kind bu\|owner_rule\|pipeline_probe`, `--confirmation-ref`, `--reason`; and, depending on the op, `--value`, `--from-value`, `--to-value`, `--label`, `--source` |
| `apply` | Rebuild ground truth and manifest from the parent plus the changes | `--version` |
| `verify` | Check one version or all | `--version` or `--all` |
| `freeze` | Make a version final | `--version`, `--approved-by <name>` |
| `list`, `log` | Versions with status, parent and tickets; or the changelog rendered from the ledgers | none |

All commands also take `--cases-root` (default: the projects folder of the case tool). Changes anything? `new`, `add-change`, `apply` and `freeze` write local files and each asks the user first; `freeze` only when every record is confirmed by BU or by an owner rule, otherwise the version stays a draft. `verify`, `list` and `log` are read-only. Exit codes: `0` ok; `1` a ledger error (printed as `[ERROR] ...`) or `verify` found a `[FAIL]`; `2` `verify` without `--version` or `--all`.

### H. `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`: which reading of a field is wrong?

Purpose: the diagnostic of the escalation loop (chapter 5). It adds a diagnostic text field to an in-memory copy of the bundled profile (the profile file is never edited), calls the segmented extraction service many times per image in two interleaved arms (control and diagnostic), and reports masked results. Method and audit notes: `ocr_eval_mlflow/docs/field-diagnostic-probe.md`.

```
cd OCR_AWS/_worktrees/<ticket-lowercase>
./.venv/bin/python ../../../ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py --tag <tag> --profile-id <profile_id> --target <field> --image <doc> [--image <doc> ...] [--gt-csv <csv> ...] [--repeats 8] [--arms both|control|diagnostic] [--hint-file <file>] [--segment-id <id> ...] [--out-dir <dir>] [--country jp] [--channel batch] [--allow-small-n]
```

- Run it with the service's own virtual environment and the working folder set to the service checkout under test (the ticket worktree).
- `--tag`, `--profile-id`, `--target` and at least one `--image` are required. `--repeats` defaults to the minimum of 8 per arm; fewer needs `--allow-small-n`, which is for a wiring check only (do not quote the result).
- Raw values and the model's explanations go to `raw.txt` in `--out-dir` (default under the runtime folder in the home directory, outside the workspace repository). The terminal and `summary.json` hold no document values.
- Changes anything? Calls a model (cost) and writes local files. Plan the run (documents, repeats, budget) and get the plan approved first. The escalation loop runs at most three rounds per field, with the user told at the start of each round (agent text).

### I. Other scripts of the bug-fix folder (verified by reading their parsers)

| Script | Purpose | Options | Changes anything? |
|---|---|---|---|
| `ekyc_model_check.py` | Which model did the PH service use in a time window | `--env dev\|uat`, `--expected-model` (required), `--since-minutes`, `--start-ms`, `--end-ms`, `--ticket`, `--label` | Read-only (evidence files only with `--ticket`) |
| `appconfig_snapshot.py` | Snapshot of the deployed PH app configuration | `--env dev`, `--ticket` and `--label` (required), `--version` | Writes local files |
| `ticket_runs_summary.py` | Aggregates of the experiment-tracking runs tagged with one ticket, through the tracking client (never open the tracking database file directly) | `--ticket` (has a default: always pass yours), `--tracking-uri`, `--out` (required) | Writes the file named by `--out` |
| `list_contract_compare.py` | Compare a list-valued API field between a baseline and a candidate checkout; aggregates only | `--runs-dir`, `--gt`, `--out-dir` (required), `--field` | Writes local files |

### J. The checks that run before a commit or the end of a session

The pre-commit hook (installed by `ocr_eval_projects/scripts/install_git_hooks.sh`) and the Stop hook of the agent run `case.py validate`; the Stop hook also runs the documentation check, and the commands of the other health checks (`check_docs.py`, `check_workspace_map.py`, `sync_project_config.py`) are listed in `docs/maintenance.md`. Never bypass the hook without the user's approval. The hook categories are in [[Appendix E: Decision and Approval Rules]].

## Demo commands (SIMULATION)

The demo folder `bugfix_workflow_demo/` (Appendix H) has its own tools. Everything below was run on 2026-11-27 with Python 3.12.4. All data is invented. Run from the demo folder.

```
python3 -B tools/case.py [--project <project_id>] [--workflow <file>] <command> [arguments]
python3 -B tools/run_demo.py [--workflow <file>] <tour>
python3 -B tools/capture_expected.py [--check]
python3 -B tools/check_parity.py [--real-root <workspace root>]
python3 -B -m unittest discover -s tests
```

Environment variables (all optional): `DEMO_WORK` (a folder; cases go to `<DEMO_WORK>/<project>/cases/` instead of `projects/<project>/cases/`; the tests and the capture tool use it so they leave no case behind), `CASE_WORKFLOW` (a workflow file; `--workflow` sets it), `DEMO_TODAY` (a date instead of the fixed toy date 2000-01-01), `DEMO_LEDGER_ROOT` (where the dataset ledgers are read from). Put `--workflow` before the command.

### Where it reads and writes

| Item | Location |
|---|---|
| Workflow definition | `workflow.json` (30 steps, 9 phases) or the file chosen with `--workflow` (for example `workflows/generic_10_steps.json`, 10 steps) |
| Project settings | `projects/<project>/project.json` (must hold the tracker key, here `TKT`) |
| A case | `projects/<project>/cases/<TICKET>/case.json` (git-ignored), or under `DEMO_WORK` |
| Dataset ledgers | `datasets/<dataset>/versions/<version>/lineage.json` (five synthetic files) |

### Exit codes (all demo tools)

| Code | Meaning |
|---|---|
| 0 | Success; `validate` printed `PASS`; `scenarios` all as expected |
| 1 | A rule refused the change and nothing was written (`REFUSED`), or `validate` found problems (`FAIL`), or `scenarios` had a row that differs, or `check_parity.py` found a difference, or `capture_expected.py --check` found the file out of date |
| 2 | Bad usage (an invalid choice, no command), an unknown case or project, or a broken workflow file (`workflow error: ...`) |
| 3 | `check_parity.py` only: the real files were not found, so the check was skipped |

### `case.py` commands

| Command | Arguments and options | What it prints | Writes |
|---|---|---|---|
| `new <TICKET>` | `--environment` (default `unknown`), `--reference-id`, `--component`, `--item` | `<TICKET>/case.json created`; refuses an existing case and a ticket that does not start with the tracker key | the case |
| `update <TICKET>` | `--status`, `--root-cause`, `--track`, `--expected-value-status`, `--regression-pack yes\|no`, `--feeding-status`, `--environment`, `--reference-id`, `--component`, `--item`, `--pr`, `--run`, `--note` (the last three append) | `<TICKET>/case.json updated` | the case |
| `show <TICKET>` | none | The whole `case.json` | nothing |
| `list` | none | One line per case: ticket, status, environment, root cause, labels, PR count, regression flag. It does not validate | nothing |
| `validate` | none | `[<TICKET>] <problem>` lines, then `PASS` or `FAIL` | nothing |
| `next <TICKET>` | none | The header, one line per step, recorded decisions, the tracker gate line, the allowed tracker sequence and `NEXT: <step> - <title>` with a `how:` line (and `STOP: ask the user for approval first` when the step needs approval) | nothing |
| `checklist <TICKET>` | `--init` | The same output; for a legacy case without a checklist it says so, and `--init` adds one | with `--init` |
| `step <TICKET> <step_id> <pending\|done\|skipped\|n_a>` | `--reason` (needed for `skipped`, `n_a`), `--evidence` | The checklist again, or `REFUSED` | the case |
| `plan <TICKET>` | `--variants`, `--documents`, `--repeats N`, `--gates`, `--approver`, `--approved-by`, `--dataset-version <dataset>:<version>` | The checklist again; with `--approved-by` first a line `plan approved; also run: case.py step <T> <approval step> done`; with a pin that has a newer frozen version and a recorded decision, a `WARNING` line | the case |
| `decide <TICKET> <key>` | `--question`, `--choice`, `--decided-by user\|default\|bu\|owner` (all required) | The checklist again, with `decision <key>: <choice> (by <who>)` | the case |

Allowed values (from the active workflow): statuses `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`; tracks `accuracy`, `contract`, `defect` (the generic workflow has `bug`, `change`); the 10 root causes; confirmation levels `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed`; feeding statuses `not_candidate`, `candidate`, `added`, `rejected`. The 30 step ids are in Appendix D; `case.py step --help` lists them.

### `run_demo.py` tours

| Tour | What it shows | Exit |
|---|---|---|
| `workflow` | The loaded workflow: phases, steps, approval flags, the steps marked "later", tracks, statuses, root causes, the tracker sequence and gates | 0 |
| `rules` | The 26 classes of message a save can refuse (the last stands for one class per pair in `done_requires`), and the advisory gaps | 0 |
| `scenarios` | 46 one-change scenarios and the classes that fire; ends with `46 scenarios, 0 not as expected` | 0, or 1 when a row differs |
| `datasets` | The five synthetic dataset ledgers and what pinning each version does with no decision recorded | 0 |
| `legacy [<TICKET>] [--project <id>]` | Writes a legacy case (no checklist) into the work folder, to try `case.py checklist --init` | 0 |
| `walkthrough` | One contract ticket from intake to a refused close, in a temporary folder (nothing is left behind) | 0 |

### Other demo commands

| Command | What it does | Exit |
|---|---|---|
| `capture_expected.py` | Runs every documented command against a fresh temporary work folder and rewrites `EXPECTED_OUTPUT.md` (prints `wrote EXPECTED_OUTPUT.md (N commands)`) | 0 |
| `capture_expected.py --check` | Writes nothing; prints `EXPECTED_OUTPUT.md is up to date` or `... is out of date; run: ...` | 0, or 1 when out of date |
| `check_parity.py [--real-root <root>]` | Loads the real checklist modules read-only and in process, compares them with the demo on synthetic records (Appendix H), prints `PARITY: all agree` or the differences | 0, 1 or 3 |
| `python3 -B -m unittest discover -s tests` | The suite of 115 tests (deterministic; it uses a temporary work folder) | 0 |

### What the demo checks on every save

Each class has a name that the scenarios use. Messages are the demo's own words.

| Level | Class | Message idea |
|---|---|---|
| plan | `pin_malformed`, `pin_newer_exists` | `dataset_version must look like <dataset>:<version>`; `plan pins ... but newer frozen version(s) exist: ...` |
| record | `schema`, `missing_field`, `ticket_prefix` | wrong schema; a required field missing; `ticket does not start with jira_project key` |
| record | `expected_status`, `feeding_status`, `root_cause`, `case_status` | a value outside the allowed list |
| record | `feeding_unconfirmed`, `regression_unconfirmed` | `only BU-confirmed or owner-confirmed ground truth can become a dataset candidate`; the same for the regression pack |
| record | `artifact_in_git`, `artifact_hash` | evidence files must stay out of git; every artifact carries a SHA-256 |
| checklist | `track`, `decision`, `unknown_step`, `step_status`, `needs_reason` | invalid value; `decision <key> needs a choice ...`; `<step>: skipped needs a reason` |
| checklist | `runs_no_plan`, `plan_empty`, `approval_no_approver` | runs before any plan; `p1_plan done but plan is empty`; `p1_approval done but plan.approved_by is missing` |
| checklist | `contract_no_decisions` | `contract track: p1_decisions done but no decisions recorded` |
| checklist | `late_early_pending`, `pr_no_draft`, `closed_pending` | `status <s> but intake/plan steps still pending: ...`; `PR recorded but p3_pr_draft is pending`; `closed case with pending steps: ...` |
| checklist | `requires:<a>><b>` | `p4_dev_test done but p4_dev is not done`; the same for `p7_uat_test` after `p7_uat`, `p8_dev_done` after `p7_uat_test`, `p8_notify` after `p8_dev_done` |

The last block of rules is configured by the `rules` section of the workflow file (Appendix H, "Change the workflow").

### Small oddities of the demo

- `update --help` says `owner_confirmed` "needs a recorded decision", but the tool does not enforce it: `rules` lists it among the advisory gaps and the scenario "dataset candidate, level owner_confirmed (passes)" shows it passing. Treat the help text as advice.
- The docstring of `run_demo.py` says exit `1` when a scripted step does not behave as the story says; the `walkthrough` tour returns `0` whatever the steps do (read in the code, not tested with a failing step).
- `new` prints a short `<TICKET>/case.json created`; the real script prints the full path.
- A refused save prints `REFUSED: nothing was written` and exits `1`; the real script ends with a `CaseError` traceback and exit `1`.
- `list` and `show` do not validate. A hand-edited record is found only by `validate` or by the next save of that case.
- The demo has no `promote`, `snapshot`, `materialize`, `gt-update` or `cls-*` command (Appendix H lists what is mirrored).
- The dates written into a case are the fixed toy date, so two runs write the same bytes.

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Appendix E: Decision and Approval Rules]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Reference Example, the 30-Step Workflow]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Reference Example, the 30-Step Workflow

# Appendix D: Reference Example, the 30-Step Workflow

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Decision and Approval Rules]]

> AI reader note: this page lists the CURRENT checklist of one team's bugfix workflow, step by step, as read from the code at the time of writing (the step table in the case-workflow module and the checks in the case-validation code). It is an example to learn from, not a template to copy. Other teams have other systems. The demo repo ships the same shape as `workflow.json` (30 steps, 9 phases) and a smaller `workflows/generic_10_steps.json`. Where this page and the agent file `.github/agents/bu-bugfix.agent.md` disagree, the agent file wins; the differences are listed in "Known gaps between the checklist text and the agent file".

---

## Why this example exists

One production ticket touches many systems: the tracker, logs, object storage, an experiment tracker, a database of runtime config, git, pull requests, a wiki and several environments. The checklist keeps them in one traceable order inside the case record. Your team will have different systems. The useful part is the shape: intake, plan with approval, experiment with gates, change, deploy and verify in stages, communicate honestly, wrap up, promote, close.

At the time of writing the checklist has 30 steps in 9 phases (`p0` to `p8`): 7, 3, 3, 4, 2, 3, 4, 2 and 2 steps. "Phase 9" in the agent file (the UAT audit evidence for BU) has no checklist step; see [[Appendix E: Decision and Approval Rules]].

## How the systems are merged into one flow

```mermaid
sequenceDiagram
  participant E as Engineer or AI
  participant J as Tracker
  participant L as Logs
  participant S as Storage
  participant M as Experiment tracker
  participant G as Git and PR
  participant D as Config database
  participant C as Wiki
  E->>G: worktree on a fix branch (git first)
  E->>J: read ticket and comments
  E->>L: read the job trace
  E->>S: download the original input
  E->>D: back up deployed config (read-only)
  E->>E: classify, record decisions, write plan
  E->>E: human approves the plan
  E->>M: baseline and candidate runs, tagged by ticket
  E->>G: commits, tests, pull request after approval
  E->>D: push config to DEV after the merge
  E->>L: verify one real job on DEV
  E->>C: update field documentation if the schema changed
  E->>J: post the update comment, status Dev Test
  E->>G: promote develop to UAT (batched, pre-check first)
  E->>D: push config to UAT after the merge
  E->>J: status Dev Done and notify the PM
```

## How to read the tables

- **Approval = yes** means the code flags the step with `[approval]` in `case.py next` and in the checklist view; the agent must stop and ask. The flag is advisory: the validator does not refuse a step marked done without a recorded approval (the exceptions are `p1_approval` and the order rules below).
- **Evidence** is what goes into `--evidence` or `--reason`: ids, counts, hashes, file names, never document values. The code accepts any text, or none.
- **Machine check** is what `case.py validate` can refuse, at the time of writing. A step with no check of its own is **advisory**: the record says done, and nothing in the code can tell whether it really was.
- The "late-status intake rule" says that a case in a late status (PR open, deployed to DEV or UAT, waiting for BU, closed) must not still have an intake or plan step pending. The "closing rule" says that a closed case has no pending step.

## Phase 0: Intake (7 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p0_git` | Git first: the workspace repo is clean on its main branch, and the service repo has a worktree for this ticket on a fix branch, created from the freshly fetched base (the default base, or a recorded `base_branch` decision). The main service checkout is left alone. | worktree path, branch, base and short commit; workspace branch and short commit | no | late-status intake rule; closing rule |
| `p0_context` | Read the project profile (accounts, log groups, PR target, gates), the project knowledge note and the form's knowledge note. | "read project and form notes" | no | late-status intake rule; closing rule |
| `p0_jira` | Read the tracker ticket with every comment; note the tracker status. | status at the time | no | late-status intake rule; closing rule |
| `p0_trace` | Read the job trace and the complete stored result. Capture it on day one: DEV and UAT logs and job records expire. May be skipped only with a reason. | trace file name, marker counts, one label per job | no | late-status intake rule; closing rule |
| `p0_document` | Download the original document from storage by job id. It is the golden source; compare it with any BU copy by hash and size. | file name, size, SHA-256, "matches BU copy yes/no/none" | no | closing rule only (left out of the late-status rule so that cases opened before the step existed are not blocked) |
| `p0_config` | Back up and diff the deployed config, read-only. | backup folder, item counts | no | late-status intake rule; closing rule |
| `p0_classify` | Classify the root cause and set the track. | root cause and track | no | late-status intake rule; closing rule. Separately, `root_cause` and `track` must come from the fixed lists |

Root causes (from the code): `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`. Tracks: `accuracy` (quality of values), `contract` (shape or type of the output for consumers), `defect` (a deterministic bug). Case status values: `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`.

## Phase 1: Plan (3 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p1_decisions` | Record every consumer-facing or BU-facing decision (empty value, type change, behaviour for stored jobs, base branch, dataset version). | decision keys | no | late-status intake rule; on the contract track, done with no decision recorded is refused |
| `p1_plan` | Write the plan before any model call: variants, documents (n of N), ground-truth rows with a target value, the BU-pack cases of the form, repeats, gates, approver, pinned dataset version. | the plan fields; counts only | no | done with an empty plan is refused; recorded runs with this step pending and no plan are refused; a pinned dataset version with a newer frozen version needs a recorded decision |
| `p1_approval` | The user approves the plan and the decisions. | approver name | **yes** | done without an approver in the plan is refused |

## Phase 2: Experiment (3 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p2_baseline` | Run the current behaviour on the pinned frozen dataset, tagged as the baseline. Staged: one run first, three in total only after an audited improvement (see the known gaps). | experiment-tracker run ids (added with `case.py update --run`) | no | closing rule |
| `p2_candidate` | Run the changed behaviour the same way: same dataset version, same session, interleaved. | run ids | no | closing rule |
| `p2_gates` | Compare against the worst baseline run, apply the gate clauses and name every regressing document. | verdict and named regressions, as counts and document labels | no | closing rule. **Advisory**: the verdict is free text |

## Phase 3: Implement (4 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p3_branch` | Commits are on the fix branch only (code with tests first, then config that switches it on); rebased on the latest base while unpushed; nothing committed on the base. | branch name, base and head short commits | no | closing rule. **Advisory** (a pre-tool hook asks before a commit on a protected service branch) |
| `p3_tests` | Targeted tests, the full service suite and the linter pass on the worktree. | test counts | no | closing rule. **Advisory** |
| `p3_pr_draft` | The PR description (4000 characters at most) is drafted, run through the dry-run and shown to the user. | draft file name | no | a case with a PR recorded and this step pending is refused |
| `p3_pr_open` | Push and open the PR, target `develop`, squash merge. | PR reference kept in the case | **yes** | closing rule. **Advisory** (hooks ask before a push and before the confirmed PR creation) |

## Phase 4: DEV (2 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p4_dev` | Code and config are both live in DEV and the read-back diff is clean. Order: PR merged first, then the config push from a clean checkout of merged `develop`, one ticket at a time. | build result, diff result | **yes** | required before `p4_dev_test`; part of the Jira gate for `Dev Test` |
| `p4_dev_test` | A real job verified on DEV with code and config both live. | job reference kept in the case | no | done without `p4_dev` is refused; part of the Jira gate for `Dev Test` |

## Phase 5: Communicate (3 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p5_confluence` | Update the form's field-name wiki page when a schema field or an output type changed; otherwise `n_a` with a reason. | page version before the change | **yes** | closing rule. **Advisory** |
| `p5_jira` | The "Implementation update" comment is drafted once the fix is DEV-verified and posted after approval. | draft file name; posted yes or no | **yes** | part of the Jira gate for `Dev Test` |
| `p5_comms` | Manager email and BU message drafts are saved in `evidence/`. The agent never sends them and does not ask for confirmation. | draft file names | no | closing rule. **Advisory** (optional use) |

## Phase 6: Wrap up (4 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p6_sync` | Mirror and project config copies are synced from `develop` after the merge, then the test suites run. | commit label, counts | no | closing rule. **Advisory** |
| `p6_knowledge` | Knowledge note, repository docs state (only for a repository-level fact) and `handoff.md` are updated. | file names | no | closing rule. **Advisory** |
| `p6_dataset` | Decide whether the case becomes a regression case, or record "not now" and what is needed. A confirmed value comes from BU or from the owner (`bu_confirmed` or `owner_confirmed`); a derived value stays `pending_bu`. | decision key, snapshot name, confirmed field count | no | the step itself: closing rule. Separately: a regression pack flag, or a dataset status of candidate or added, needs a confirmed expected-value status |
| `p6_gt_update` | Ground-truth version update. `n_a` with a reason unless the ticket shows the frozen set's ground truth is wrong or stale. | dataset, version, change id, draft or frozen | **yes** | an entry in the case needs dataset, version and change id, and `case.py validate` checks it against the dataset ledger |

## Phase 7: UAT, last and batched (2 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p7_uat` | Promote `develop` to `uat` together with other tickets: ask the user, run the read-only pre-check (verdict `SAFE`, `REVIEW`, `BLOCKED` or `NOTHING`), open the promotion PR after approval, then push config after the merge and verify a real job. | pre-check verdict, number of commits only on the target branch, UAT job reference | **yes** | required before `p7_uat_test` |
| `p7_uat_test` | We retest the ticket ourselves in UAT with a real job. The BU retest is the PM's, not ours. | UAT job reference kept in the case | no | done without `p7_uat` is refused; required before `p8_dev_done`; part of the Jira gate for `Dev Done` |

## Phase 8: Close (2 steps)

| Step | Meaning | Evidence expected | Approval | Machine check |
|---|---|---|---|---|
| `p8_dev_done` | Tracker status `Dev Done`, proposed and set only after the user confirms. | status change confirmed | **yes** | done without `p7_uat_test` is refused; part of the Jira gate for `Dev Done` |
| `p8_notify` | A tracker comment informs the PM (outcome, environments, what to expect; no document values). Then the case status becomes `closed`. | comment posted yes or no | **yes** | done without `p8_dev_done` is refused |

## Steps that are older or newer than the rest

Five steps were added after the first version of the checklist: `p6_gt_update`, `p4_dev_test`, `p7_uat_test`, `p8_dev_done` and `p8_notify`. A case that does not carry them yet is not blocked by them: `case.py next` skips them and the closing rule ignores them. Two ids were renamed when UAT became the last, batched step: `p4_uat` is now `p7_uat` and `p6_close` is now `p6_dataset`; old case files are migrated on load. A legacy case with no checklist at all stays unvalidated until `case.py checklist <TICKET> --init`.

## Steps marked `[approval]`

At the time of writing nine steps carry the flag: `p1_approval`, `p3_pr_open`, `p4_dev`, `p5_confluence`, `p5_jira`, `p6_gt_update`, `p7_uat`, `p8_dev_done` and `p8_notify`. `case.py next` prints "STOP: ask the user for approval first" when the next step is one of them. Some actions that need approval are not a step of their own, for example a Jira status change proposed by the gate below, or a push of the fix branch. They rely on the agent file and on the hooks; see [[Appendix E: Decision and Approval Rules]].

## The rules `case.py validate` enforces

| Rule | Message idea |
|---|---|
| Skipped or `n_a` needs a reason | `<step>: skipped needs a reason` |
| The status of every step is `pending`, `done`, `skipped` or `n_a` | status must be one of ... |
| A decision needs a choice and a decider from `user`, `default`, `bu`, `owner` | decision needs a choice and decided_by |
| The track is `accuracy`, `contract` or `defect` | track must be one of ... |
| Runs recorded, plan step pending, no plan | write the plan before spending LLM calls |
| `p1_plan` done but the plan is empty | plan is empty |
| `p1_approval` done but no approver | `plan.approved_by` is missing |
| Contract track, `p1_decisions` done, no decisions | no decisions recorded |
| Late status with an intake or plan step pending | intake rule |
| PR recorded but `p3_pr_draft` pending | PR rule |
| `p4_dev_test` done but `p4_dev` not done | order rule |
| `p7_uat_test` done but `p7_uat` not done | order rule |
| `p8_dev_done` done but `p7_uat_test` not done | Jira status rule |
| `p8_notify` done but `p8_dev_done` not done | order rule |
| Closed case with a pending step | closing rule |
| Pinned dataset version with a newer frozen version and no recorded decision | pin rule |
| Regression pack or dataset candidate without a confirmed expected value | confirmation rule |
| An artifact tracked in git, or without a hash | artifact rule |

## The Jira status gate

`case.py next` prints the status the case currently allows. It is a proposal only; changing Jira needs the user's approval, and the tracker enforces its own order.

| Situation | Status the case allows |
|---|---|
| `p4_dev`, `p4_dev_test` and `p5_jira` all done | `Dev Test` |
| `p7_uat_test` and `p8_dev_done` both done | `Dev Done` |
| otherwise | none yet |

The tracker's own order is `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`. Move one step at a time, each with its own confirmation from the user. `In Progress` is proposed when the work starts (at `p0_jira`); the case does not compute it.

## Known gaps between the checklist text and the agent file

These are text differences at the time of writing. The agent file wins.

| Where | What the checklist text says | What the agent file says |
|---|---|---|
| `p2_baseline` and `p2_candidate` titles | "3 repeats" | one baseline and one candidate first; the 3 + 3 only after an audited improvement; never started automatically |
| `p1_plan` hint | `--repeats 3` in the example command | the same staged rule; the plan states the repeats that will be run first |
| "how" hints of `p4_dev`, `p4_dev_test`, `p5_jira`, `p5_comms`, `p7_uat`, `p7_uat_test`, `p8_dev_done` and `p8_notify` | point to a reference file for the phase | that reference file no longer exists; the phase text lives in the agent file |
| `p6_dataset` hint | "BU-confirmed GT only" | BU-confirmed or owner-confirmed ground truth |

## How to adapt this to your team

1. Start from the 10-step `workflows/generic_10_steps.json` in the demo, not from this page.
2. Add a step only when a real problem needs it, and write the problem next to the step.
3. For each system your team uses, ask: where is it first touched, and what must be recorded?
4. Mark `needs_approval` on every step that changes a shared system, and say in writing that the flag is advisory.
5. Write the order rules (`done_requires`) for steps that must never run out of order.
6. Run the demo's unit tests after editing, and add a test for each new rule.

---

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Decision and Approval Rules]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Decision and Approval Rules

# Appendix E: Decision and Approval Rules

Navigation: Previous: [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to decide whether to act, ask or stop. It separates three kinds of statement: REPOSITORY RULES (written in the shared rules file `.github/copilot-instructions.md`, the agent file `.github/agents/bu-bugfix.agent.md`, or the hook script; quoted or paraphrased here), SERIES GUIDANCE (our advice, labelled "guidance") and DEMO CHOICES (labelled SIMULATION). When a rule says "ask", do not proceed on your own. When the user is unavailable, take the safer default, record it as a default and list it as an open item. This page describes hook behaviour at the level of classes only, on purpose.

---

## Principle

Engineers and AI assistants prepare, draft and test freely. Anything that is hard to reverse, affects a shared system, or changes what a consumer or BU sees needs a human decision, and that decision is recorded in the case.

## The ask-before list (repository rule, quoted)

The shared rules file says, word for word:

> **Ask before** push, PR create/abandon, DynamoDB write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers. Draft first, act after confirmation.

The same file adds: "**Decisions are the user's.** Consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is unavailable, take the safer default, record it as a default and list it as an open item." And: "**No approval claims.** A smoke, one document or a local run is not DEV/UAT/production approval."

The same list as a table, with the reason (guidance):

| Action | Why it needs a human |
|---|---|
| Push a branch | Shared remote |
| Create, update or abandon a pull request | Visible to others, and the target is shared |
| Write to the runtime config store | Shared by every ticket and every session |
| Deploy code or config | Changes an environment |
| Delete files, branches or data | Hard to reverse |
| Post a tracker comment or change a tracker status | Visible to BU and the PM, and the tracker enforces an order |
| Update a wiki page | Shared documentation |
| Send an email or message | Cannot be unsent |
| Load or unload a scheduler | Changes what runs on the machine |
| Promote `develop` to `uat` | Changes the UAT environment, and the pre-check can say `REVIEW` or `BLOCKED` |
| Widen the document set | It means more labelling work |
| Create a branch in the PH service repo | The owner is asked before any branch there (agent file) |

## Do freely (local and reversible)

- Read files, logs, tickets and configs (read-only).
- Edit files in the ticket's own worktree or case folder.
- Run local tests and local experiments.
- Draft PR descriptions, tracker comments, emails and BU messages as files.
- Record steps, plans and decisions in the case record.
- Run `case.py next`, `validate` and the health checks.

## What the hooks do (classes only)

The agent runs three hooks from one script (repository rule: wired in the agent file's front matter). The hook never decides for the user; it asks, denies or blocks. Anything it does not recognise is allowed, and an internal error means "no decision", so the hook can never break a session. That also means the hook is a safety net, not a proof of compliance.

| Event | Class of behaviour | Examples of the class (no patterns) |
|---|---|---|
| Session start | Adds context | The list of open cases and the start rule: first command is `case.py next` |
| Before a tool runs: **ask** | Hard-to-reverse git and file actions | pushing, bypassing git hooks, hard reset, force-deleting a branch, cleaning untracked files, stashing, discarding changes, amending a commit, removing a worktree, recursive forced delete |
| Before a tool runs: **ask** | Shared-system writes | creating a pull request, a database write from the command line, a deployment command, a config push without a dry run, a tracker or wiki write through the tool interface |
| Before a tool runs: **ask** | Dataset ground-truth version changes | creating, changing, applying or freezing a version through the version tool |
| Before a tool runs: **ask** | Protected places | committing on a protected service branch, editing the agent file or the hook scripts, sending documents to production without a read-only flag |
| Before a tool runs: **deny** | Writing dataset version files by any route except the version tool | ground truth, lineage record, manifest and input of a dataset version |
| Before a tool runs: **deny** | Running the production config push, rollback or run-all scripts of a release kit | the user runs those in their own terminal, never the agent |
| Stop | Block once at the end of the turn | when the case validation, the repository docs check or the dataset-version verification fails; the block is not repeated in the same turn (guidance: so a loop cannot form) |

Honest limits of the hooks (guidance): they match on command text, so a command spelled in an unfamiliar way can pass; they apply only to the agents that wire them; and a human typing in a terminal is outside them. The pre-commit hook repeats the repository checks at commit time, and must not be bypassed without the user's approval.

## Decisions that belong to the user

Ask with the question tool and record each with `case.py decide <TICKET> <key> --question ... --choice ... --decided-by <who>`. Deciders in the code: `user`, `default`, `bu`, `owner`.

| Decision | Typical key | Who decides | If the user is unavailable |
|---|---|---|---|
| What an empty value looks like (`null` or `[]`) | free key | user | the safer default, recorded as `default`, open item |
| A type change of an output field | free key | user | same |
| Behaviour for jobs already stored | free key | user | same |
| Which branch the fix starts from | `base_branch` | user | the default base is the shared integration branch, recorded as `default` |
| Which dataset version the plan uses, when a newer frozen one exists | `dataset_version` | user | validation fails until it is recorded |
| The expected value of a BU-reported field | `bu_expected_value` | BU states it, or the owner confirms; either is recorded | stays `pending_bu` |
| Whether the case feeds the regression set, or "not now" | `dataset_feeding` | user | record "not now" and what is needed |
| Whether to accept a known regression of one document | free key | user | do not ship; list as open |
| Whether to widen the document set | free key | user | do not widen |
| Whether a derived expected value is acceptable | free key | user | it stays derived and every report says so |
| Whether the UAT response may be shown to BU in the tracker (Phase 9 below) | `bu_audit_sensitive_in_jira` | user, once per ticket | do not post values |

A decision with no choice or an unknown decider fails `case.py validate`. The decider is self-declared: the validator cannot tell whether the user really said it.

## Stop and ask when (repository rule)

The agent file lists these as "Stop and ask when":
- hashes differ from the manifest;
- a variant changes more than one thing;
- a gate is unverified;
- the fix needs shared pipeline code;
- a result rests on one or two documents;
- the job is in no environment;
- a colleague's branch would be touched;
- a consumer-facing decision is unrecorded;
- `case.py next` shows `[approval]`;
- anything would write to the config store, a shared branch, the tracker or email;
- a newer dataset version exists than the one the plan names;
- the dataset-version verification fails;
- two arms would use different dataset versions;
- a ground-truth change collides with another ticket's change on the same field.

## The tracker status gates

Repository rule, verified in the code and the agent file. The tracker enforces a fixed order that cannot be skipped: `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`. Move one step at a time, each with its own confirmation. Never use `To Do`, `Done`, `Cancel` or any other transition for this workflow, and never go backwards without the user's explicit instruction.

| Move | The case must show | Notes |
|---|---|---|
| to `In Progress` | `p0_jira` done | proposed together with the four-line start reply; the case does not compute it |
| to `Dev Test` | `p4_dev`, `p4_dev_test` and `p5_jira` all done, and the ticket already `In Progress` | the comment must be posted first |
| to `Dev Done` | `p7_uat_test` and `p8_dev_done` done, and the ticket already `Dev Test` | never for DEV alone |
| any other status | not part of this workflow | the PM handles BU and closes the ticket |

If the user is unavailable, list each status change as an open item. Only the status is changed; no tracker labels are used.

## The Phase 9 exception, described generically

Repository rule: after our own UAT retest, BU can only view the tracker, so the UAT response for the fields they reported is shown in a tracker comment as proof. This is the one place in the workflow where real document values may be published, by explicit prior approval of the user, and only under these limits:

- only in that one tracker comment, never in git, the knowledge notes, the repository docs, a chat summary, or the PM comment of the closing phase;
- only the fields BU reported, each with the extracted value, the confidence class and the validator value; no timings, no other fields, no internal data;
- the job shown is our own retest, not BU's original job; the response is read in the format the consumer sees;
- the decision is recorded once per ticket, and the case is local only;
- the tool call still shows an approval prompt, because the hook asks before every tracker write.

Guidance: this series never reproduces such a comment. Where a page needs an example it uses a synthetic field and a SIMULATION value.

## The privacy rule

| Place | What may appear | Source |
|---|---|---|
| Chat, tracker comments, pull requests, knowledge notes, repository docs, git history | field names, counts, hashes, run references, format classes; never document values, patient or customer data, tokens, credentials or images of real documents | repository rule ("Never publish ...") |
| Tracked docs and agent files | no cloud account ids, no internal host names, no job ids | repository rule |
| Local case files (git-ignored) | job ids, run ids, hashes and file names; document values only in the one-row ground-truth file and the stored original | repository rule and the case layout |
| This series and its demo | **only counts, hashes, field names and case letters.** No ticket ids, job ids, PR numbers, commit hashes, account ids, bucket or table names, host names, URLs, profile names, secrets or person names. Cases are told by letter | series rule (guidance) |
| Phase 9 tracker comment | the exception above, and nowhere else | repository rule, user-approved |

If a value leaks into a place it does not belong, stop, tell the user, and do not try to hide it by editing history without approval.

## Claims you may not make

| Do not say | Say instead |
|---|---|
| "Approved for production" after one document or a local run | "Verified locally, not production approval" |
| "Fixed" before reproducing on the original document | "Not yet reproduced on the original" |
| "Fixed in UAT" before our own UAT retest | "UAT: pending batched deploy" |
| "BU confirmed" when the owner confirmed or the value was derived | "Owner-confirmed, not BU-confirmed" or "Derived by owner rule, not BU-confirmed" |
| "No regression" from the average | name every document whose target field got worse |
| "Rolled back" before reading the store back | "Restored from the backup; read-back diff clean" |

## Key takeaways

1. Ask before anything shared, hard to reverse or visible to BU; draft first, act after confirmation.
2. Hooks ask, deny and block at class level; they are a safety net and the agent file stays the rule.
3. Consumer-facing choices belong to the user and are recorded with a decider.
4. Jira statuses move one step at a time, each with its own confirmation.
5. Real values appear in exactly one place, by prior approval; everywhere else only counts, hashes and field names.

---

Navigation: Previous: [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Decision and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the bugfix workflow demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every ticket (`TKT-n`), dataset ledger and value in the demo is invented (SIMULATION); the lesson is the refusal and the exit code, not the data. Do not give the answer before the user has tried. If a user's output differs, check the Python version, whether a tool or the workflow file was edited, and whether `DEMO_WORK` was set in this terminal, then run `python3 -B tools/capture_expected.py --check`. The demo has no network, tracker, git or cloud access and holds no customer data.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `bugfix_workflow_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 75 minutes for all five exercises, 10 to 20 minutes each (ILLUSTRATIVE planning figure, not a measurement).

Work in the `bugfix_workflow_demo/` folder. Do not edit the tools. Run the checks first:

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 115 tests ... OK`, then `EXPECTED_OUTPUT.md is up to date` (exit 0 for both). Start every exercise with a fresh work folder, so that the answer key matches and nothing stays behind:

```
export DEMO_WORK=$(mktemp -d)
C="python3 -B tools/case.py"
```

To see an exit code, run `echo $?` right after a command; it is half of every answer here. Page references: the method is chapters 2, 3, 5 and 6, the demo is chapter 9, the options are in [[Appendix C: Command Reference]], the step list is [[Appendix D: Reference Example, the 30-Step Workflow]].

## Exercise 1: one ticket from intake to an approved plan

**Goal.** Practice chapters 2 and 3: the checklist names the next step, a skip needs a reason, the contract track needs a decision, and an approval needs a name.

**Steps.**

1. Create a ticket and read the checklist:

```
$C new TKT-1 --environment prod --component invoice --item totalAmount
$C next TKT-1
```

   - a. How many steps are there, and how many are flagged `[approval]`?
   - b. Which step is `NEXT`, and what does the `JIRA:` line say about the tracker status?

2. Mark the first step done, with evidence, then ask again:

```
$C step TKT-1 p0_git done --evidence "ticket worktree created"
```

   - c. Which step is `NEXT` now?

3. Try to skip the trace step without a reason, then with one:

```
$C step TKT-1 p0_trace skipped
$C step TKT-1 p0_trace skipped --reason "no trace exists for this job type"
```

   - d. What is the exit code of the first command, and was anything written?
   - e. How does the second command show the skip, and which step is `NEXT` afterwards? Why?

4. Classify the ticket as a contract change and try to close the decisions step:

```
$C update TKT-1 --root-cause config --track contract
$C step TKT-1 p1_decisions done
$C decide TKT-1 empty_value --question "Empty value: null or []?" --choice null --decided-by user
$C step TKT-1 p1_decisions done
```

   - f. What does the first `p1_decisions done` say, and what changed for the second?

5. Write the plan, then approve it:

```
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner
$C step TKT-1 p1_plan done --evidence "plan written before any run"
$C step TKT-1 p1_approval done
$C plan TKT-1 --approved-by owner
$C step TKT-1 p1_approval done
$C validate
```

   - g. What does the first `p1_approval done` say? What does `--approved-by` print?
   - h. After the approval, which step is `NEXT`? What does that tell you about how `next` chooses?

## Exercise 2: break the order on purpose

**Goal.** Practice chapter 3's order of work. Predict the message and the exit code first, then run.

**Steps.**

1. Create a clean ticket and predict the result of each attempt (write the exit code and the idea of the message):

```
$C new TKT-1 --environment prod
$C step TKT-1 p4_dev_test done
$C step TKT-1 p7_uat_test done
$C step TKT-1 p8_dev_done done
$C step TKT-1 p8_notify done
$C step TKT-1 p1_plan done
$C update TKT-1 --status pr_open
$C update TKT-1 --status closed
$C update TKT-1 --status launched
$C update TKT-1 --run run-1
$C update TKT-1 --pr pr-1
$C new BAD-1
$C new TKT-1
$C step TKT-9 p0_git done
```

2. Run them and compare. Then check that nothing changed:

```
$C show TKT-1
$C validate
```

   - a. Which two of the thirteen attempts exit with `2`, and what separates them from the ones that exit with `1`?
   - b. Why does the `closed` attempt print two `-` lines?
   - c. Which messages name the pair of steps (a step and its prerequisite)?
   - d. After all of this, what does `validate` print?

## Exercise 3: the dataset pin and the confirmation levels

**Goal.** Practice chapters 5 and 6: baseline and candidate must use the same dataset version, an older frozen version needs a decision, and only confirmed ground truth can feed a dataset.

**Steps.**

1. Look at the five synthetic ledgers and what pinning each does:

```
python3 -B tools/run_demo.py datasets
$C new TKT-1 --environment prod
```

   - a. Which versions are frozen and which are drafts? Which pins does the table refuse, and why?

2. Try four pins in a plan (the same plan options each time; add `--dataset-version`):

```
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v1
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v2
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_beta:v1
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha
```

   - b. Which are accepted, which refused, and what is the exit code of a refusal?
   - c. Why is `form_beta:v1` accepted although `form_beta:v2` exists?

3. Pin the older version with a recorded decision:

```
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v1
$C decide TKT-1 dataset_version --question "Pin v1 or v2?" --choice "keep v1" --decided-by user
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner --dataset-version form_alpha:v1
```

   - d. What changes between the first and the third command? What does the third print before the checklist?

4. Try to make the case a dataset candidate and a regression-pack case:

```
$C update TKT-1 --feeding-status candidate
$C update TKT-1 --regression-pack yes
$C update TKT-1 --expected-value-status pending_bu --feeding-status candidate
$C update TKT-1 --expected-value-status owner_confirmed --regression-pack yes --feeding-status candidate
```

   - e. Which are refused, with what message, and which is accepted?
   - f. What did the accepted command require in the record, and what did it not require?

## Exercise 4: what the machine cannot prove, and a hand-edited record

**Goal.** Practice chapter 6's honest limits and the demo's one hidden trap: the file can be edited by hand.

**Steps.**

1. Fill the record with labels and see what the machine accepts:

```
$C new TKT-1 --environment prod
$C plan TKT-1 --variants baseline,candidate --documents 5 --repeats 3 --gates "no regression" --approver owner
$C plan TKT-1 --approved-by anyone
$C step TKT-1 p1_approval done
$C step TKT-1 p0_trace skipped --reason "n/a"
$C update TKT-1 --expected-value-status owner_confirmed --feeding-status candidate
$C show TKT-1 | grep -E 'expected_value_status|decisions|approved_by|candidate'
```

   - a. Which of these did the machine accept, and which facts did it not check? Read the last output: is there a decision behind `owner_confirmed`?

2. Edit the record by hand: mark `p4_dev_test` done while `p4_dev` is pending, then see what happens:

```
python3 -B -c "import json,os; p=os.environ['DEMO_WORK']+'/demo_project/cases/TKT-1/case.json'; d=json.load(open(p)); d['phases']['p4_dev_test']={'status':'done'}; json.dump(d,open(p,'w'),indent=2)"
$C validate
$C step TKT-1 p0_context done
$C step TKT-1 p4_dev done --evidence "build and config live"
$C validate
$C new TKT-2 --environment prod
$C step TKT-2 p0_git done
$C list
```

   - b. Who noticed the edit, and when? Did the save of an unrelated step succeed?
   - c. What fixed it? Did the second ticket suffer?

3. Add the checklist to an older record:

```
python3 -B tools/run_demo.py legacy TKT-9
$C checklist TKT-9
$C checklist TKT-9 --init
$C validate
```

   - d. What does the middle command say, and why does `validate` not complain about the legacy case before `--init`?

## Exercise 5: change the workflow, then break the file

**Goal.** Practice the idea that the process is data (chapter 2 and Appendix H): add a step and a rule, see the engine follow, then see it reject a broken file.

This is the only exercise that writes inside the demo folder: it creates `workflows/my_workflow.json`. Delete the file when you are done.

**Steps.**

1. Copy the generic workflow:

```
cp workflows/generic_10_steps.json workflows/my_workflow.json
```

2. In `workflows/my_workflow.json`, add this object to `steps`, right after the step `verify`, and change the rule `"ship": ["verify"]` in `done_requires` to `"ship": ["verify", "security_review"]`:

```
    {
      "id": "security_review",
      "title": "Security review of the change",
      "how": "ask the security reviewer; record the outcome as an id or a count",
      "needs_approval": true
    },
```

3. Run it (note that `--workflow` comes before the command):

```
$C --workflow workflows/my_workflow.json new TKT-3
$C --workflow workflows/my_workflow.json next TKT-3
$C --workflow workflows/my_workflow.json step TKT-3 verify done
$C --workflow workflows/my_workflow.json step TKT-3 ship done
python3 -B tools/run_demo.py --workflow workflows/my_workflow.json rules
```

   - a. How many steps does `next` print, and where is `security_review`?
   - b. After `verify done`, what does the `JIRA:` line say? Is the new step part of that gate?
   - c. What does `ship done` say? Which pairs does `rules` list for this workflow?

4. Break the file on purpose. Give two steps the same id, then (in a fresh copy) make a rule name a step that does not exist:

```
$C --workflow workflows/my_workflow.json list
```

   - d. What is the message and the exit code in each case?

5. Run the generic workflow as it is, and (inside the workspace) the parity check:

```
$C --workflow workflows/generic_10_steps.json new TKT-4
$C --workflow workflows/generic_10_steps.json next TKT-4
python3 -B tools/check_parity.py
rm workflows/my_workflow.json
```

   - e. What is the tracker sequence of the generic workflow? What does the parity check say, and why does it not care about your workflow file?

## Answer key (SIMULATION)

All values were produced by running the commands on 2026-11-27 with Python 3.12.4. They are invented.

### Exercise 1 (SIMULATION)

- a. 30 steps; 9 are flagged `[approval]` (`p1_approval`, `p3_pr_open`, `p4_dev`, `p5_confluence`, `p5_jira`, `p6_gt_update`, `p7_uat`, `p8_dev_done`, `p8_notify`).
- b. `NEXT: p0_git` (git first: the worktree). The `JIRA:` line says `status gate none yet (propose only; changing the tracker needs the user's approval)` and the allowed order `REQUIREMENT DONE -> In Progress -> Dev Test -> Dev Done`. The gate stays empty until `p4_dev`, `p4_dev_test` and `p5_jira` are done.
- c. `NEXT: p0_context`.
- d. Exit `1`. The output is `REFUSED: nothing was written` and `- p0_trace: skipped needs a reason`. Nothing was written: the step stays pending.
- e. The row becomes `[-] p0_trace      Read the log trace of the job (no trace exists for this job type)`, exit `0`. `NEXT` is still `p0_context`: `next` names the first step that is still pending in the workflow order, and `p0_context` was never done.
- f. The first says `REFUSED: nothing was written` and `- contract track: p1_decisions done but no decisions recorded` (exit `1`). After `decide` the checklist prints `decision empty_value: null (by user)` and the second `p1_decisions done` is accepted. The `decided_by` value is a label from a fixed list; the tool does not check who really decided.
- g. `- p1_approval done but plan.approved_by is missing` (exit `1`). `plan --approved-by owner` prints `plan approved; also run: case.py step <T> p1_approval done`, then the checklist. The approval is a label with a name: any name works.
- h. `NEXT: p0_context` again, and `validate` prints `PASS`. The approval step is only the tenth in the order; `next` still points to the first pending step, so a late step can be done while earlier ones are pending (a late status is what is guarded, Exercise 2).

### Exercise 2 (SIMULATION)

| Attempt | Exit | Message idea |
|---|---|---|
| `step ... p4_dev_test done` | 1 | `p4_dev_test done but p4_dev is not done` |
| `step ... p7_uat_test done` | 1 | `p7_uat_test done but p7_uat is not done` |
| `step ... p8_dev_done done` | 1 | `p8_dev_done done but p7_uat_test is not done` |
| `step ... p8_notify done` | 1 | `p8_notify done but p8_dev_done is not done` |
| `step ... p1_plan done` | 1 | `p1_plan done but plan is empty` |
| `update ... --status pr_open` | 1 | `status pr_open but intake/plan steps still pending: p0_git, p0_context, p0_jira, p0_trace, p0_config, p0_classify, p1_decisions, p1_plan, p1_approval` |
| `update ... --status closed` | 1 | the same message with `closed`, and `closed case with pending steps: ...` listing all 30 steps (two lines) |
| `update ... --status launched` | 2 | `invalid choice: 'launched'` with the list of statuses (an argparse usage error; nothing reached the engine) |
| `update ... --run run-1` | 1 | `runs recorded but no plan (p1_plan): write the plan before spending effort` |
| `update ... --pr pr-1` | 1 | `PR recorded but p3_pr_draft is pending` |
| `new BAD-1` | 1 | `ticket does not start with jira_project key` |
| `new TKT-1` (again) | 1 | `case already exists: case.json for TKT-1` |
| `step TKT-9 p0_git done` | 2 | `no case for TKT-9 in demo_project; create it first: ...` |

- a. `update --status launched` and `step TKT-9 ...` exit `2`: a usage error and an unknown case, so no rule was evaluated. Exit `1` means a rule looked at a well-formed request and refused it, and nothing was written.
- b. Two rules fire for a closed status: a late status needs the early steps resolved (the first line, listing the nine early steps) and a closed case needs every step resolved (the second, listing all 30). A save reports every problem, not only the first.
- c. The four `requires` messages: `p4_dev_test` after `p4_dev`, `p7_uat_test` after `p7_uat`, `p8_dev_done` after `p7_uat_test`, `p8_notify` after `p8_dev_done`. They come from the `done_requires` rule of the workflow file.
- d. `PASS`: every refused change left the record untouched (`show` prints the same 30 pending steps).

### Exercise 3 (SIMULATION)

- a. `form_alpha` `v1` and `v2` are frozen, `v3` is a draft; `form_beta` `v1` is frozen, `v2` is a draft. The table refuses `form_alpha:v1` (`newer frozen version(s) exist: v2; show them to the user and record the decision with: case.py decide <T> dataset_version ...`) and `form_alpha` (`dataset_version must look like <dataset>:<version>, for example form_alpha:v1`). It accepts `form_alpha:v2`, `form_beta:v1` and `form_gamma:v1`.
- b. `form_alpha:v1` is refused (exit `1`, `nothing was written`, with the message of a. above). `form_alpha:v2` and `form_beta:v1` are accepted (exit `0`, the checklist is printed). `form_alpha` is refused with the `must look like` message.
- c. A draft successor is ignored: only a newer frozen version counts, and `form_beta:v2` is still a draft. `form_gamma:v1` is accepted too, because there is no ledger to compare with.
- d. The first is refused; the third is saved because a decision named `dataset_version` now exists (it prints the checklist with `decision dataset_version: keep v1 (by user)`). Before the checklist it prints `WARNING: newer frozen version(s) of form_alpha: v2; show them to the user and record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user`. The warning stays so that the user still sees the newer version.
- e. `update --feeding-status candidate` is refused: `only BU-confirmed or owner-confirmed ground truth can become a dataset candidate`. `--regression-pack yes` is refused: `regression_pack requires expected_value_status bu_confirmed or owner_confirmed`. `--expected-value-status pending_bu --feeding-status candidate` is refused with the first message. `--expected-value-status owner_confirmed --regression-pack yes --feeding-status candidate` is accepted (`TKT-1/case.json updated`).
- f. It required a confirmation level in `bu_confirmed` or `owner_confirmed`. It did not require a recorded decision behind `owner_confirmed`: the demo's help text says it should, and the rule list names it as an advisory gap.

### Exercise 4 (SIMULATION)

- a. All six commands exit `0`. The machine accepted: an approver called `anyone` and the approval step done; a skip with the reason `n/a`; the level `owner_confirmed` with a candidate status. It checked that each field exists, not that it is true. The filtered `show` prints `"expected_value_status": "owner_confirmed"`, `"status": "candidate"`, `"decisions": []` and `"approved_by": "anyone"`: there is no decision behind `owner_confirmed`.
- b. `validate` noticed it, when you ran it: `[TKT-1] p4_dev_test done but p4_dev is not done` and `FAIL` (exit `1`). The save of an unrelated step was refused with the same message (`REFUSED: nothing was written`, exit `1`): one invalid record blocks every later save of that case until it is fixed. `list` and `show` still work because they only read.
- c. Doing the missing step (`step TKT-1 p4_dev done --evidence "build and config live"`), after which `validate` prints `PASS`. (Putting the file back by hand would do too.) The second ticket was not affected: `TKT-2` saved normally, and `list` shows both.
- d. `TKT-9 has no phase checklist (legacy case); run: case.py checklist TKT-9 --init`, exit `0`. The checklist rules only apply to cases that carry a checklist, so a legacy case passes `validate`; `--init` adds the 30 pending steps and the rules apply from then on. Older records are not blocked by newer steps.

### Exercise 5 (SIMULATION)

- a. 11 lines, one per step; `security_review` is the ninth, between `verify` and `ship`, flagged `[approval]`. The tracker sequence line says `To Do -> In Progress -> In Review -> Done`.
- b. `JIRA: status gate 'In Review' (propose only; changing the tracker needs the user's approval)`. The gate in the file is `{"status": "In Review", "requires": ["verify"]}`: the new step is not part of it, because you did not add it to `jira_gates`. A rule and a gate are two separate settings.
- c. `REFUSED: nothing was written` and `- ship done but security_review is not done` (exit `1`). `rules` lists the pairs `ship>verify, ship>security_review, wrap_up>ship`.
- d. A duplicate id: `workflow error: workflows/<file>: step ids must be unique`, exit `2`. A rule that names an unknown step: `workflow error: workflows/<file>: rules refer to unknown step ids: no_such_step`, exit `2`. Both are clean messages, not tracebacks, and no case is touched.
- e. `To Do -> In Progress -> In Review -> Done`; `next` starts with `NEXT: context`. `check_parity.py` prints `PARITY: all agree` (exit `0`) inside the workspace; when the real files are not found it prints a `SKIPPED` line and exits `3` (read in the code, not run here). It compares the demo's default 30-step workflow with the real checklist code; your workflow file is not part of that comparison.

---

Related: [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[3. The Ticket Lifecycle]] | [[6. Stopping Repeat Bugs and BU Blame]]

Navigation: Previous: [[Appendix E: Decision and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake, and to diagnose a problem they describe. Each row has what went wrong, why it hurts, and what to do instead. Rows are grouped by category. A row marked (repo) restates a repository rule written in the agent file, a script or the shared rules; a row marked (guidance) is our advice in this series. Every example is generic: no ticket, job or document identifiers appear here on purpose.

---

## Intake and evidence

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 1 | Analysing the screenshot BU attached (repo) | BU may have cropped or edited it. You test something different from production. | Download the original from storage. Record file name, size and SHA-256. Compare with the BU copy; keep the BU copy under its own name. |
| 2 | Skipping the original download because the ticket already has an image (repo) | The step `p0_document` is mandatory; the BU image is never the golden source. | Always download the stored original, even when an image is supplied. |
| 3 | Converting or re-encoding the downloaded original (repo) | The bytes you test are no longer the bytes production saw. | Rename only: give the file the extension that matches its real format; the hash does not change. Record the extension. |
| 4 | Waiting days before reading the trace (repo) | DEV and UAT logs and job records expire. | Capture the trace and the stored result on the day the ticket arrives. |
| 5 | Not knowing which environment the job ran in (repo) | You trace the wrong system and find nothing. | Ask. A job missing in DEV is often in UAT. |
| 6 | Overwriting one trace file when a ticket has several jobs (repo) | The first job's evidence is lost. | Save each job under its own label. |
| 7 | Reading field values from the last log line of a job (repo) | The service log truncates the final success line, so the field list is incomplete. | Read the complete stored result with the trace tool's result option and keep it in `evidence/`. |
| 8 | Using the job-id trace tool on the PH project (repo) | PH DEV logs carry no job id, so there is nothing to join on. | Use the PH model-check and app-config snapshot tools instead. |
| 9 | Skipping the trace silently when SSO has expired (repo) | The step is marked done with nothing behind it. | Ask the user to log in and wait; skip only with a reason, and say so. |

## Planning and decisions

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 10 | Running experiments before writing a plan (repo) | You cannot justify the cost or the conclusion afterwards. | Write and approve the plan first. Validation refuses recorded runs with no plan. |
| 11 | Using "latest" dataset (repo) | Baseline and candidate may use different data. | Pin the dataset version in the plan and use the same version for both arms. |
| 12 | Running every document in the input folder (repo) | Some have no ground truth, so they prove nothing. | Run only documents that have ground-truth rows; state n of N and how many have a target value. |
| 13 | Not counting ground-truth rows with a target value (repo) | With zero such rows the run proves only "no regression on blanks", not recall. | State the count and what it can and cannot prove; rely on the reported document for the fix. |
| 14 | Omitting the BU-pack coverage statement (repo) | You do not know which earlier tickets your change can affect. | List the promoted cases of the form, counts only, and say the matrix reruns them automatically. |
| 15 | Starting with the expensive lever (repo) | Model or code changes cost more and carry more risk than a hint. | Cheapest lever first: hint, postprocess, crop or DPI, second lane, model or effort, code. |
| 16 | Choosing what an empty value looks like yourself (repo) | Downstream systems may break. | Ask the user and record the decision. |
| 17 | Putting code changes in a config PR (repo) | A config rollback would drag the code with it. | Code and config are separate commits; code is off by default and config switches it on. |
| 18 | Skipping the two to three design options on a contract change (repo) | You pick the first shape and its blast radius is unknown. | Write 2 or 3 options with blast radius; prefer the API boundary behind a per-form switch. |

## Experiments and gates

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 19 | Trusting a pass on one or two documents (repo) | It could be chance. | Run staged repeats and check every document whose target field got worse. |
| 20 | Launching the 3 + 3 repeats automatically (repo) | Wasted cost on a candidate that already failed. | Run one baseline and one candidate first; spend the extra repeats only after an audited improvement. |
| 21 | Believing a result from a different session (repo) | Results drift between sessions; the same wording scored very differently on different days. | Compare a candidate and its baseline in the same session, back to back. |
| 22 | Changing more than one thing in a variant (repo) | You cannot tell which change caused the effect. | One change per variant, one change per probe round. |
| 23 | Document-specific wording in a hint (repo) | It overfits to this document and is contagious on others. | General wording only; keep the hint in a file and record its hash. |
| 24 | Adding "one more sentence" to a winning hint (repo) | One appended sentence can remove the win. | Change one thing at a time and keep every hint file. |
| 25 | Treating a diagnostic-probe pass as a fix (repo) | The probe changes behaviour (observer effect) and is only a hypothesis. | Run the normal plan, the frozen A/B, the gates and the BU pack before shipping anything. |
| 26 | Waiting for a stuck probe run (repo) | A run with no result after about three times the normal time is stuck. | Kill it and note it; do not wait. |
| 27 | A regression hidden by an improved average (repo) | One document gets worse unnoticed. | List every document whose target field got worse; record the decision if it is accepted and write it into the PR and the BU message. |
| 28 | Comparing against the best baseline run (repo) | Noise looks like improvement. | The gates use the worst baseline run, and the regressions are judged against the baseline spread. |
| 29 | Rerunning an old arm without looking in the tracker first (repo) | Scratch folders are cleaned; the arm may already exist with its artifacts. | Look it up in the experiment tracker by ticket tag; rerun only when the dataset version, code or config differs, and say why. |
| 30 | Assuming an arm runs the setting you changed (guidance) | A cached or warm container can keep the old model, so the arm never ran what you think. | Check the effective value in the runtime log before reading any result. |

## Dataset and ground truth

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 31 | Filling the expected value from the system's own output (repo) | You score the system against itself. | Use the BU value, or the owner's confirmation; otherwise an explicit owner rule, recorded as derived. |
| 32 | Calling a derived value "BU-confirmed" (repo) | The claim is false and a later reader trusts it. | A derived value stays `pending_bu`; reports say "derived". An owner-confirmed value is labelled owner-confirmed. |
| 33 | Promoting a case without `--fields` (repo) | The whole row counts as confirmed, including cells nobody checked. | List only the fields BU or the owner confirmed. |
| 34 | Promoting a field the form policy skips (repo) | The case scores zero fields and can never catch its own bug. | Check `fields_evaluated` on the BU pass; remove a field from the skip list only after asking the user, because it also changes the frozen release scoring. |
| 35 | Editing ground truth, lineage or manifests by hand (repo) | The ledger and the files disagree; the hook denies the write. | Use the version tool: new, add-change, apply, verify, freeze. |
| 36 | Freezing a version with an unconfirmed change (repo) | A probe or guess becomes permanent truth. | Freeze only when every record is BU or owner-rule confirmed and the user says so; otherwise it stays a draft and is an open item. |
| 37 | Using a draft version as gate evidence (repo) | A draft can still change. | Draft is for a probe only; gates use a frozen version. |
| 38 | Editing or deleting a snapshot a run used (repo) | The run can no longer be reproduced. | A changed expected value is a new promotion in a new snapshot. |
| 39 | Freezing a snapshot after every promote (repo) | Many near-identical snapshots. | Freeze once per batch; an unchanged case set reuses the newest snapshot. |
| 40 | Sending a classification ticket down the field path (repo) | There is no field ground truth for a wrong document class. | Use the classification promote and verify commands and the classification run source. |

## Git and worktrees

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 41 | Working in the main service checkout (repo) | Parallel sessions switch each other's branch. | One worktree per ticket; the main checkout stays on `develop`. |
| 42 | Using `--force`, removing or resetting a worktree another session owns (repo) | You destroy someone's work. | Stop and ask. Never stash, restore, reset or clean what you did not create. |
| 43 | Committing on `develop`, the base or a protected branch (repo) | Bypasses review; the hook asks. | Commit on the fix branch only. |
| 44 | Rebasing or force-pushing a pushed branch (repo) | You rewrite what others may have pulled. | Rebase only while unpushed; afterwards merge the base in and re-test. |
| 45 | Touching a colleague's branch (repo) | You change work you do not own. | Stop and ask. |
| 46 | Mixing tooling changes with ticket changes in one workspace commit (repo) | The history cannot be read or reverted per purpose. | Tooling in separate commits from ticket milestones; never amend. |
| 47 | Bypassing the pre-commit checks (repo) | A broken state gets committed. | Fix the failure; never bypass without approval. |
| 48 | Writing a feature branch's config into the mirror (repo) | The mirror now disagrees with `develop` and tests fail later. | Sync the mirror and project copies only after the merge, from `develop`. |

## Deployment and tracker status

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 49 | Pushing config to the shared store from a fix branch (repo) | Overwrites another ticket's profile or feature config. | Push only after the PR is merged, from a clean checkout of the merged branch, one ticket at a time. |
| 50 | Pushing without a backup and a dry run (repo) | No way back and no preview. | Back up the items to `evidence/`, dry-run, push, read back and diff. |
| 51 | Verifying on DEV when only the code or only the config is live (repo) | The test proves nothing about the change. | Both live and the read-back diff clean, then one real job. |
| 52 | Moving the tracker status two steps at once (repo) | The tracker refuses, and the record is wrong. | One step at a time: `In Progress`, `Dev Test`, `Dev Done`, each confirmed. |
| 53 | Setting `Dev Done` for DEV alone (repo) | It claims UAT evidence that does not exist. | Only after our own UAT retest and `p8_dev_done`. |
| 54 | Skipping the promotion pre-check or offering fast-forward on `BLOCKED` (repo) | Commits that exist only on `uat` can be lost. | Run the read-only check; `SAFE` allows rebase-and-fast-forward, `REVIEW` needs an answer, `BLOCKED` needs the owner. |
| 55 | Completing another PR during the promotion freeze (repo) | It changes the source or the target and breaks the fast-forward. | Hold other merges into `develop` and `uat` until the promotion and back-merge are done; then check both heads match. |
| 56 | Asking BU to retest for us (repo) | The BU retest belongs to the PM. | We retest in UAT ourselves with a real job. |

## Communication and privacy

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 57 | Putting document values in tracker comments, chat, notes or commits (repo) | Data leak. | Field names, counts, hashes and format classes. The Phase 9 comment is the single approved exception. |
| 58 | Copying the Phase 9 values anywhere else (repo) | The exception becomes a leak. | They stay in that one comment; the closing PM comment has no values. |
| 59 | Building the audit table from the stored record for a reshaped field (repo) | The record shows text where the API returns a list, so BU sees the wrong shape. | Read the job through the API in the format the consumer sees. |
| 60 | Saying "fixed" after a local test (repo) | BU tests UAT or production. | Say what was verified and where; say "not production approval". |
| 61 | Blaming wording in a BU message or PR (guidance) | It starts an argument and hides the facts. | Calm, factual wording: what was reported, what we found, what changed, what is out of scope. |
| 62 | Sending the manager email or BU message from the agent (repo) | The step is draft-only. | Save the drafts in `evidence/`; the user sends them only for an official escalation. |
| 63 | Writing ticket or job identifiers into shared or series text (guidance) | Identifiers can be traced back to real tickets and customers. | Case letters only; counts, hashes and field names. |

## Process and records

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 64 | Skipping a step silently (repo) | Nobody knows it was skipped. | Mark it `skipped` or `n_a` with a reason. |
| 65 | Ignoring a step marked `[approval]` (repo) | You act on a shared system without a yes. | Stop and ask; a hook may also ask, but do not rely on it. |
| 66 | Ending a session while `validate` or the docs check fails (repo) | Inconsistent records survive; the stop hook blocks once. | Fix the failure, then finish. |
| 67 | Fixing something that does not reproduce (repo) | Unneeded change and risk. | Record the evidence and close as "no change needed" or ask BU for a fresh example. |
| 68 | Treating the checklist as proof (guidance) | Evidence is optional text and "decided by" is self-declared. | Read the evidence behind `done`; the checklist shows consistency, not truth. |
| 69 | Putting notes, scripts or logs in `data/` (repo) | `data/` holds only the original and the one-row ground truth. | Scratch goes outside the repo; evidence goes in `evidence/`. |
| 70 | Creating ticket or session files in the docs folder (repo) | They get lost and clutter the repository state. | Ticket state lives in the case folder; lessons go in the knowledge note. |
| 71 | Closing the loop only in chat (guidance) | The next person cannot find it. | Update the case, `handoff.md` and the knowledge note. |

---

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the bugfix workflow demo lives, which demo module mirrors which production module, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real workflow?" The answer is almost always no: the demo shows how a checklist names the next step and refuses a contradictory save, on invented tickets (SIMULATION); nothing in it ran against a real ticket, tracker, git repository or cloud account. The step ids and their order, the approval flags, the statuses, the tracker sequence and gates, the checklist markers, the dataset-pin rule and the classes of validate message are mirrored from real code and compared by `tools/check_parity.py`. Everything else (the step texts, the record field names, the dates, the ground-truth ledger, the worktree, the hooks, the promote and snapshot commands, the error output) is not mirrored. Never put a real ticket id, job id, document value or customer record into the demo folder, the demo's tests or this series.

---

## Where it is

The demo is the folder `bugfix_workflow_demo/` inside the folder of this series (`notion/bu-bugfix-jira-workflow/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except two things you ask for: the work folder named by `DEMO_WORK` (cases go there instead of `projects/demo_project/cases/`), and `tools/check_parity.py`, which reads (never writes) three modules and one command line file of `ocr_eval_projects/` in the workspace. The tools never import a production script and never contact a network.

If the folder is not next to the pages, ask the owner (see the Owner line on the Home page). Do not recreate the repo from the Notion pages: the pages are a specification, not the code.

## What you need

- Python 3 (tested on 3.12.4). Standard library only; no `pip install`, no network, no credentials.
- For the optional parity check: the workspace root that holds `ocr_eval_projects/`. The tool looks in the parent folders of the demo or at `--real-root <root>`. Without it, the check prints `SKIPPED` and exits `3`; everything else works.

## Layout

| Path | What it holds | Lines at the time of writing |
|---|---|---|
| `README.md` | Quick start, the ideas shown, how to change the workflow, mirrored and not mirrored, design decisions and limits | 185 |
| `EXPECTED_OUTPUT.md` | Real captured output of the documented commands, with exit codes; regenerated by `tools/capture_expected.py` | 699 |
| `workflow.json` | The default workflow: 9 phases, 30 steps, statuses, root causes, tracks, tracker sequence and gates, rules | 60 |
| `workflows/generic_10_steps.json` | A small generic 10-step workflow with no real names | 84 |
| `projects/demo_project/project.json` | Project settings (the tracker key `TKT`); `cases/` is created by the tool and git-ignored | small |
| `datasets/` | Five synthetic ledger files (`form_alpha` `v1` to `v3`, `form_beta` `v1`, `v2`) for the dataset pin | five files |
| `tools/case.py` | The command line: `new`, `update`, `show`, `list`, `validate`, `next`, `checklist`, `step`, `plan`, `decide` | 209 |
| `tools/run_demo.py` | The tours: `workflow`, `rules`, `scenarios`, `datasets`, `legacy`, `walkthrough` | 223 |
| `tools/scenarios.py` | The 46 one-change scenarios and the classes that must fire | 141 |
| `tools/case_tool/case_workflow.py` | Loads and checks the workflow file, the checklist logic (`set_step`, `next_step`, `checklist_lines`), the plan and decisions, the tracker gate, the rule checks | 295 |
| `tools/case_tool/cases.py` | The case record: create, load, save (validated first), update, list | 156 |
| `tools/case_tool/dataset_pin.py` | Newer frozen versions of a pinned dataset version, read from the synthetic ledgers | 64 |
| `tools/case_tool/rule_classes.py` | Names for the classes of validate message, by pattern | 63 |
| `tools/case_tool/paths.py` | Repo root, exit codes, the toy clock, `DEMO_WORK` | 66 |
| `tools/check_parity.py` | Optional: compare the demo with the real checklist code, read-only | 294 |
| `tools/capture_expected.py` | Regenerate or `--check` `EXPECTED_OUTPUT.md` | 146 |
| `tests/test_demo.py` | 115 unittest tests, deterministic | 870 |
| `.gitignore` | `__pycache__/`, `*.pyc`, `projects/*/cases/`, `work/` | 4 |

Dates written into a case are a fixed toy date (`2000-01-01`; `DEMO_TODAY` overrides it) and nothing reads a real clock or a random source, so output is the same on any day.

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
python3 -B tools/check_parity.py
```

Expected: `Ran 115 tests ... OK`; `EXPECTED_OUTPUT.md is up to date`; and `PARITY: all agree`. `--check` compares what the commands print now with the stored `EXPECTED_OUTPUT.md`; it prints `... is out of date` and exits `1` when someone changed a tool or the Python version prints differently. The parity check lists, by design, what it does not compare (below). The tests include one that runs the parity check on a deliberately altered copy to show that a difference is reported, tests that the stored expected output carries the SIMULATION label and the exit codes and holds no absolute path and no timestamp, and a privacy class that scans the demo for ticket-like ids, URLs and UUIDs.

## How the demo maps to production

| Demo element | Production counterpart (path in the workspace) | How faithful |
|---|---|---|
| `tools/case.py` commands `new`, `update`, `show`, `list`, `validate`, `next`, `checklist`, `step`, `plan`, `decide` | `ocr_eval_projects/scripts/bugfix/case.py` has the same ten commands | Same names and the same meaning; option lists differ where the record differs (`--reference-id`, `--component`, `--item` against `--job-uuid`, `--form`, `--field`; the demo has no `--tuned-on`, `--config-before`, `--config-after`, `--retest-status`). The commands of the real script that the demo lacks are listed by `check_parity.py` |
| `workflow.json` steps (ids, order, `needs_approval`) | `PHASE_STEPS` in `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (the real list lives in code, the demo's in JSON) | Step ids, their order, the 9 phases and the 9 approval flags are compared and agree at the time of writing; titles and `how` texts are NOT copied (see gaps) |
| Statuses, root causes, tracks, step statuses, deciders, confirmation levels, feeding statuses | `STATUSES`, `ROOT_CAUSES`, `EXPECTED_VALUE_STATUS`, `FEEDING_STATUS` in `cases.py`; `TRACKS`, `STEP_STATUSES`, `DECIDERS` in `case_workflow.py` | Compared by `check_parity.py`; includes `owner_confirmed` |
| The `next` answer, the markers `[ ]`, `[x]`, `[-]`, `[~]` and `[approval]` | `next_step`, `checklist_lines` in `case_workflow.py` | Compared on seven synthetic records |
| The tracker sequence and the two tracker gates (`Dev Test` after `p4_dev`, `p4_dev_test`, `p5_jira`; `Dev Done` after `p7_uat_test`, `p8_dev_done`) | `JIRA_STATUS_SEQUENCE` and `jira_gate` in `case_workflow.py`; the agent text in `.github/agents/bu-bugfix.agent.md` proposes `In Progress` after `p0_jira` | The two gates and the sequence are compared; `In Progress` is the agent's proposal, not a gate of the tool, so the demo has no gate for it |
| Rule classes: the classes of validate message (`runs_no_plan`, `plan_empty`, `approval_no_approver`, `contract_no_decisions`, `late_early_pending`, `pr_no_draft`, `closed_pending` and the `requires:<a>><b>` pairs, the record-level classes) | `validate_workflow` and `validate_case` in `case_workflow.py` and `cases.py` | The 46 scenarios run through demo and real code and the classes that fire are compared. The demo maps messages to classes by pattern; the wording of a message can differ |
| `dataset_pin.py` and `plan --dataset-version` | `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py`, called from `validate_workflow` | The functions are compared on five synthetic ledgers copied into a temporary folder in the real layout; the real ledgers are never read |
| `step p0_git` | `service_worktree.py add` (`ocr_eval_projects/scripts/bugfix/`): one worktree and branch per ticket | The step id and order only; no git command exists in the demo |
| `step p6_gt_update` | `case.py gt-update` and `ocr_eval_mlflow/scripts/datasets/dataset_version.py` (ledger, freeze) | The step id only; no ledger, no link check |
| `step p6_dataset`, `update --regression-pack`, `--feeding-status` | `case.py promote`, `snapshot`, `materialize`, `cls-*` | The rule that a candidate or regression-pack case needs confirmed ground truth is mirrored; nothing is promoted or frozen |
| `run_demo.py scenarios` (46 rows) | `case.py validate` rules; the scenario matrix of the real guide (`docs/guide/tickets-and-cases.md`, symptom to scenario) is a different list | The 46 demo scenarios are about validate rules, not about the situations of the real matrix |
| `run_demo.py walkthrough`, `rules`, `workflow`, `datasets`, `legacy` | None: series constructions that show the engine | Tours written for this presentation |
| `case.py validate` | The git pre-commit hook and the Stop hook of the agent call the real `case.py validate` (`ocr_eval_projects/scripts/hooks/`) | Same command idea; the demo has no hook |

## Honest gaps: read before quoting the demo

These are the things the demo does not mirror, plus a few places where the demo's own text is inconsistent. `check_parity.py` prints the first block of this table itself, so the list cannot be forgotten.

| Gap | What it means |
|---|---|
| Step titles and `how` texts | Generic on purpose: no real script, account or profile name. Read the real texts in `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` and in [[Appendix D: Reference Example, the 30-Step Workflow]] |
| Record fields | The real record has `job_uuid`, `form`, `field` and its own schema name; the demo has `reference_id`, `component`, `item` and the schema `ticket-case/v1`. Real fields `config_versions`, `deployments`, `retest`, `tuned_on` and `gt_updates` are not modelled |
| Ground-truth ledger and `gt-update` | The step exists; the ledger, the two-way link check between a case and a change, and the freeze do not |
| `promote`, `snapshot`, `materialize`, `cls-promote`, `cls-adopt`, `cls-verify` | Not in the demo. Chapter 6 describes them; Appendix C lists their options |
| The git worktree | The demo never runs git. The real rule (own worktree and branch per ticket, the main checkout stays on the base branch, fix branches only from a freshly fetched base) is enforced by `service_worktree.py` and by people |
| Hooks | The real workspace has hooks that ask or deny risky commands and refuse to end a session when `validate` fails. The demo has none. Class-level description: [[Appendix E: Decision and Approval Rules]] |
| Experiments, gates and staged repeats | The plan stores text; no run is made, no gate number is evaluated, nothing is compared against a baseline |
| Trace, original document, config backup, PR, deploy, UAT promotion check | None of these is simulated. The step is marked done with an evidence string; the demo reads nothing |
| Real dates | A fixed toy date in every record. The real script writes today's date |
| Error output | The demo prints `REFUSED: nothing was written` and exits `1`. The real script lets the `CaseError` surface as a traceback (exit `1`) |
| Plan approval hint | The demo prints the approval step of the loaded workflow; the real script prints a fixed `p1_approval` |
| `owner_confirmed` | `update --help` says it needs a recorded decision; the tool does not enforce that, and the rule list calls it an advisory gap. In the real workflow the decision is required by the agent's procedure, not by a rule of the tool at the time of writing |
| `run_demo.py` exit code | The docstring says exit `1` if a scripted step does not behave as the story says; the `walkthrough` tour returns `0` regardless (read in the code) |
| The parity check compares only pure functions | It does not compare message wording, the command-line texts, or anything that touches a file other than the three modules it loads |
| Counts | 30 steps, 9 phases, 26 classes, 46 scenarios and 115 tests are the demo's own at the time of writing; they can drift, which is what the parity check and the tests are for |
| Approval | A done approval step is a label with a name. A green parity check is not approval of the real workflow |

## Differences and limits of the demo

- **No tracker, no cloud, no git, no model.** The tracker status is only printed as a proposal. Single sign-on, search windows, retention, permissions and every real error path are not exercised.
- **Shape, not truth.** The machine checks that a reason, an approver, a decider and evidence exist. It does not check that they are true. The scenarios marked "passes" keep that visible.
- **One invalid record blocks later saves of that case.** The save validates the whole record. A hand edit is found only by `validate` or by the next save of that case.
- **The default workflow is production-shaped; the generic one is a teaching file.** The first version of this demo defaulted to a 10-step file; that is now `workflows/generic_10_steps.json`.
- **Not a security boundary.** `case.json` is a plain file that anyone can edit.

## Change the workflow without changing code

Edit a copy of `workflow.json` (or `workflows/generic_10_steps.json`) and pass it with `--workflow` (before the command) or the `CASE_WORKFLOW` environment variable.

| Key | Meaning |
|---|---|
| `steps` | The checklist, in order: `id`, `title`, `how`, `needs_approval` |
| `statuses`, `root_causes`, `tracks` | Allowed values |
| `jira_status_sequence`, `jira_gates` | The tracker statuses in order, and which steps must be done before each is proposed |
| `rules.plan_step`, `rules.approval_step` | The plan must exist when its step is done; the approval step needs `plan.approved_by` |
| `rules.done_requires` | Step X cannot be done before step Y is done |
| `rules.late_statuses`, `rules.late_requires_resolved` | A late case status needs these steps resolved |
| `rules.contract_track` | The named track needs a recorded decision before the decisions step is done |
| `rules.pr_step` | A recorded PR needs this step (the PR draft) resolved |
| `rules.added_later`, `rules.legacy_step_ids` | Steps added after cases existed, and old step ids migrated on load |

The dataset-pin rule is built in. A broken file (duplicate step ids, a rule naming an unknown step, not JSON) is rejected with a `workflow error:` message and exit `2`. Appendix F, exercise 5, walks through this.

## How to change the code safely (for AI assistants)

1. Read `tools/case_tool/case_workflow.py` and `cases.py` before changing behaviour. All rules live there.
2. After any change, run the three commands under "Run the checks". A failing test means the change broke behaviour that the pages describe: fix the code, or update the pages and the test. If the output of a documented command changed, regenerate `EXPECTED_OUTPUT.md` with `python3 -B tools/capture_expected.py` and re-paste the output on [[9. Live Demo: The Bugfix Workflow Demo Repo]] and in [[Appendix F: Demo Repo Exercise]].
3. Update [[Appendix C: Command Reference]], [[Appendix F: Demo Repo Exercise]] and this page when commands, options, step ids or rules change. Update the numbers (30 steps, 26 classes, 46 scenarios, 115 tests, line counts) everywhere they appear.
4. When the real checklist changes (a step is added, an approval flag moves, a rule is added), run `tools/check_parity.py`, treat a difference as a reason to update the demo, not as a reason to trust the demo over the code.
5. Never add customer data, real tickets, account ids, bucket names or credentials to the repo. Do not add network calls.

## How to adapt it to your own process

1. Copy the folder to a scratch location. Never run it against real tickets inside this series folder.
2. Replace the steps, statuses, root causes and tracks in a copy of `workflow.json` with your own. Keep step ids short and stable: the case record stores them.
3. Add `done_requires` pairs for the order that matters to you (a test after a deploy, a close-out after a retest). Each pair becomes one rule class.
4. Add the tracker sequence and the gates only if your tracker enforces an order; otherwise leave them out.
5. Decide what must be a decision (a recorded choice with a decider) and set `rules.contract_track` to the track that needs one before its decisions step is done.
6. Write a parity check against your own checklist code if you have one, as `check_parity.py` does, so the demo cannot drift; keep the tests and the expected output captured from real runs.
7. Keep the privacy rule: evidence is an id, a count, a hash or a path. A test that no document value survives in any output is cheap.

## Prompts a developer can give an AI assistant

- "Read the demo repo and explain what happens when I run `case.py step` with `skipped` and no reason."
- "Create a workflow file for my team with these steps: ... and these statuses: ... Then run the tests and the capture check."
- "Add a rule so step `ship` cannot be done before `security_review`, and add a test."
- "Run Appendix F and tell me which expected outputs no longer match."
- "Compare my `my_workflow.json` with `workflow.json` and suggest which steps I am missing."
- "Run `tools/check_parity.py` and explain each line it prints under 'Not compared, by design'."

## Never load real data

The demo, its expected output and the pages of this series hold only invented values. Do not paste a real ticket id, job id, document value, bucket, table or log-group name, host name or customer record into the demo, into a test or into this series. If you need a case from your own environment, describe its shape and re-create it with a synthetic ticket. Customer data, inputs, ground truth and ticket cases stay out of git.

## Data note

The ticket ids (`TKT-n`), the dataset ledgers, the evidence strings and every count in the demo are invented. The step ids, flags, statuses and rule classes mirror the real checklist as read on 2026-11-27 and may change when it changes; re-run `tools/check_parity.py` after a change and treat a difference as a reason to update the demo.

---

Related: [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[3. The Ticket Lifecycle]] | [[7. Architecture in Four Boxes]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 5, 6, 7, 9 and A4 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
