# PROMPT: Build the "Observability and Incident Triage" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes". The presentation is for AI engineers who triage BU reports, SRE and DevOps engineers who own the telemetry, PMs and BU liaisons who write the first message to a reporter, QA engineers who decide between reproduce and report, auditors who read the evidence trail, and the director who asks when the answer will be known. It explains why triage is slow, the four artifacts collected before any theory, what the logs and job records can and cannot show, the triage procedure from job id to track, how to read a trace, the root-cause buckets and the evidence each needs, how to measure latency honestly under an execution contract, and a minimum version a team can adopt tomorrow. It includes a live demo of a synthetic trace triage demo repo; every id, value, trace and number in the demo is invented and labelled SIMULATION.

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
Home: Observability and Incident Triage: From a Job ID to a Root Cause in Minutes
  1. Why Triage Takes Days When It Should Take Minutes
  2. Core Idea: Evidence Before Theory
  3. What We Can See: Telemetry and Job Records
  4. The Triage Procedure from Job ID to Track
  5. Reading a Trace: Timelines, Latency and Red Flags
  6. Root-Cause Buckets and the Evidence Each Needs
  7. Latency and the Execution Contract
  8. Case Studies: Incidents and What the Evidence Showed
  9. Live Demo: The Trace Triage Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Event and Field Catalogue
  Appendix E: Triage Decision Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Observability and Incident Triage: From a Job ID to a Root Cause in Minutes |
| 1 | 1. Why Triage Takes Days When It Should Take Minutes |
| 2 | 2. Core Idea: Evidence Before Theory |
| 3 | 3. What We Can See: Telemetry and Job Records |
| 4 | 4. The Triage Procedure from Job ID to Track |
| 5 | 5. Reading a Trace: Timelines, Latency and Red Flags |
| 6 | 6. Root-Cause Buckets and the Evidence Each Needs |
| 7 | 7. Latency and the Execution Contract |
| 8 | 8. Case Studies: Incidents and What the Evidence Showed |
| 9 | 9. Live Demo: The Trace Triage Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Event and Field Catalogue |
| A5 | Appendix E: Triage Decision Rules |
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
- Tags (only if properties are supported): `OCR`, `Observability`, `Incident triage`, `Latency`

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
4. Mermaid code blocks exist on pages 2, 4, 5, 6, 7, 9 and A5, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 4, 5, 6, 7, 9 and A5), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Observability and Incident Triage: From a Job ID to a Root Cause in Minutes

# Observability and Incident Triage: From a Job ID to a Root Cause in Minutes

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who triage BU reports, SRE and DevOps who own the telemetry, PMs and BU liaisons who write the first message, QA who decide reproduce or report, auditors who read the evidence trail, and the director who asks "when will we know"
**Length:** 30 minutes (core path) or about 61 minutes of talking plus the 75-minute exercise (about 2 hours 15)

---

## The idea in one sentence

A BU report becomes an answer quickly only when the first hour collects the same four artifacts every time (the trace of one job id, the original file with its hash, the deployed config, the stored result), and only then lets anyone name a root-cause bucket; "in minutes" is the aspiration of the title, not a documented target.

## Who this is for

You may recognise these problems:
- A report arrives as a screenshot and a sentence ("it failed again") with no job id, or with a job id that belongs to another document.
- Nobody is sure whether the job ran in DEV, UAT or production, and the search starts in the wrong place.
- The image in the ticket was cropped by the sender; the analysis ran on the copy, not on the file the service received.
- The logs or the job record expired before anyone looked.
- Three people hold three theories (the model, the config, the code) and nobody has opened the trace.
- A job ends "done" with empty fields, and no error appears anywhere the reporter can see.
- Two latency numbers are compared and they came from different concurrency, a different provider route or a different reasoning effort.
- A closed ticket passes in UAT and fails again, and nobody can say what changed.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | about 61 minutes of talking plus the 75-minute exercise (about 2 hours 15) |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (5 min), page 4 (6 min), page 5 (6 min), page 9 shortened to the three key commands (3 min), page 10 (3 min). That is 30 minutes. The extended path adds page 6 (6 min), page 7 (8 min), page 8 (10 min) and the rest of page 9 (7 min), which is 31 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | How fast can we answer a BU report, and who decides when the evidence is not enough? | [[2. Core Idea: Evidence Before Theory]] | [[1. Why Triage Takes Days When It Should Take Minutes]], [[8. Case Studies: Incidents and What the Evidence Showed]] |
| PM or BU liaison | What do we need from the reporter so the first hour is not wasted? | [[1. Why Triage Takes Days When It Should Take Minutes]] | [[Appendix A: Templates]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | How do I read a trace and decide between config, code, data and model? | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]], [[Appendix D: Event and Field Catalogue]] |
| SRE or DevOps | Which events exist, which are missing, and what can the logs not tell me? | [[3. What We Can See: Telemetry and Job Records]] | [[Appendix D: Event and Field Catalogue]], [[7. Latency and the Execution Contract]] |
| QA | When is a report reproduced, and when is it proven not reproducible? | [[4. The Triage Procedure from Job ID to Track]] | [[Appendix E: Triage Decision Rules]], [[Appendix F: Demo Repo Exercise]] |
| Auditor | Which evidence exists for a triage verdict, and does it contain document values? | [[2. Core Idea: Evidence Before Theory]] | [[Appendix E: Triage Decision Rules]], [[Appendix G: Common Mistakes]] |
| New joiner | What is one job id good for and in which order do I use it? | [[3. What We Can See: Telemetry and Job Records]] | [[4. The Triage Procedure from Job ID to Track]], [[9. Live Demo: The Trace Triage Demo Repo]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Triage Takes Days When It Should Take Minutes]] | Five slowdowns (no usable job id, wrong environment, edited image, expired evidence, theory before evidence) with vignettes | 3 min |
| 2 | [[2. Core Idea: Evidence Before Theory]] | The four first artifacts, the funnel from symptom to bucket to track | 4 min |
| 3 | [[3. What We Can See: Telemetry and Job Records]] | Logs, latency events by family, the job record, what is missing, retention, access, a "question to where to look" table | 5 min |
| 4 | [[4. The Triage Procedure from Job ID to Track]] | The ordered Phase-0 steps with tools and outputs, what to ask the reporter, reproduce before fix | 6 min |
| 5 | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | Anatomy of a synthetic trace, what each number means, red flags, the "done with null fields" trap | 6 min |
| 6 | [[6. Root-Cause Buckets and the Evidence Each Needs]] | The case tool's root-cause values, the evidence each needs, misclassifications, the three tracks, proof of non-reproduction | 6 min |
| 7 | [[7. Latency and the Execution Contract]] | Stage times, nearest-rank p95, the contract, NOT_COMPARABLE, the n=5 trap, harness versus production | 8 min |
| 8 | [[8. Case Studies: Incidents and What the Evidence Showed]] | Incidents told by letter, each with the evidence that decided it, and the case index | 10 min |
| 9 | [[9. Live Demo: The Trace Triage Demo Repo]] | A runnable synthetic demo: generate logs, trace, detect, compare latency, report | 10 min (3 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set and a checklist that needs no tooling | 3 min |
| A | [[Appendix A: Templates]] | Reporter intake form, triage log, evidence checklist, root-cause note, latency comparison record, non-reproduction note | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real commands, marked read-only or writing, and the demo commands | reference |
| D | [[Appendix D: Event and Field Catalogue]] | Every emitted latency event with its fields, and the log line families | reference |
| E | [[Appendix E: Triage Decision Rules]] | Decision flow, stop-and-ask rules, what to record, the proof matrix | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how teams end up believing a habit is a rule.
- **Repository rule**: written in an agent file, a script or a document of the workspace, and checkable there. Pages say "the bug-fix agent's Phase 0" or name the script.
- **Series guidance**: our advice in this series. It is labelled "guidance". No triage time-box is documented in the repository; any target in this series is labelled ILLUSTRATIVE.
- **Demo choice**: a decision made only for the synthetic demo. It is labelled "SIMULATION".

## Ground rule for this document

This document contains no customer data. Only folder names, script names, event names, field names, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, pull request numbers, commit hashes, account IDs, log group, table or bucket names, host names, profile names of the cloud login, or secrets when you edit it. Every trace shown is SYNTHETIC: built from the real event names and field names, with invented values. Cases are told as letters (Case H and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository.

## Companion presentations

- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket-level path from a BU report to a merged fix. Its Phase 0 is the triage this document explains in depth; this document does not repeat the later phases.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains how config and code reach each environment. Page 4 of this document asks "which environment" and "which build"; that document explains how to know.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains the HIGH and LOW counts that appear in the trace.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the lanes, crops and validator that the events in page 5 describe.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains the nearest-rank p95 and the latency gate used on page 7.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the case folders, evidence folders and scratch folders live and why.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the table "question to where to look" in page 3. If a report is on your desk now, read page 4 and fill in Appendix A, section "Reporter intake form".

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about an event or a field, prefer [[Appendix D: Event and Field Catalogue]]; for a decision, [[Appendix E: Triage Decision Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `.github/agents/bu-bugfix.agent.md` (Phase 0), `ocr_eval_projects/scripts/bugfix/trace_job.py` and `ocr_eval_projects/src/ocr_eval_projects/bugfix.py` (trace markers), the project's `bugfix_profile.json` (environments and access), and, in the service repository, `app/core/latency_logging.py`, `app/pipeline/llm_service.py`, `app/pipeline/executor.py`, `app/worker/tasks.py`, `app/core/job_store.py` and `app/routers/ocr.py`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent events, fields, thresholds, retention periods or time-boxes: none is documented for retention or triage time. Never write document values, job IDs, account IDs, log group names or secrets into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Triage Takes Days When It Should Take Minutes

# 1. Why Triage Takes Days When It Should Take Minutes

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Evidence Before Theory]]

---

**Time:** 3 minutes.
**Say this:** "Most of the days in a triage are not spent finding the bug. They are spent waiting for a job id, searching the wrong environment, analysing a cropped copy, discovering that the logs have gone, or arguing about a theory before anybody opened the trace. Each of these is a process failure, not a technical one, and each has a cheap fix."

## The situation in one picture

A BU report arrives. It is short: a screenshot, a sentence such as "it failed again", sometimes a job id. The pipeline behind it has an API, a queue, a worker, two model lanes, a validator and a job table. Every one of those leaves traces, but only for a limited time, only in the environment where the job ran, and only if someone asks for the right job.

The repository documents no time-box for this first step. The title of this series says "in minutes" as an aspiration. Where this series gives a target, it is labelled ILLUSTRATIVE guidance.

## Five slowdowns

| # | Slowdown | What it looks like | What it costs |
|---|---|---|---|
| 1 | No usable job id | A screenshot only, or an id that belongs to another document | Hours of waiting for a reply, then a trace of the wrong job |
| 2 | Wrong environment | The search runs in DEV; the job ran in UAT or production | A false "not found" and a wrong theory about expiry |
| 3 | Edited image | The sender cropped or resized the picture before attaching it | Analysis of a different input than the service received |
| 4 | Expired evidence | Logs and the stored result are gone when someone looks | The original run can never be re-read; only a new run can be |
| 5 | Theory before evidence | "It must be the model" before the trace is open | A fix for something that was not broken, or an arm that never ran the intended model |

### Slowdown 1: no usable job id

ILLUSTRATIVE vignette. A reviewer writes that a date on a form "came out wrong again" and attaches a photo. There is no job id. The engineer asks for one; the answer takes a day; the id that arrives belongs to a different form. In Case H the sender quoted a wrong job id: the document stored for that id did not show the field the report described. The trace was found, but it described another document; the sender's own image was read correctly in all ten repeated runs, and the report was closed as not reproduced pending a retest with a real id.

The repository rule: put the job id in the case record at once, because DEV and UAT logs and job records expire. Check that the stored original shows the field the sender described before any analysis.

### Slowdown 2: wrong environment

ILLUSTRATIVE vignette. An engineer searches DEV for a job id and gets "no events". The conclusion "the logs expired" is wrong: the job ran in UAT. The bug-fix agent states the hint plainly: "a UUID not in DEV is often UAT". The trace tool also prints "try another environment: dev, uat or prod; DEV logs expire" and exits with code 2 when it finds nothing. Absence of events in one environment proves nothing about the others.

### Slowdown 3: the edited image

ILLUSTRATIVE vignette. A sender crops a form to show "the problem area" and attaches the crop. The engineer opens the crop and sees a clear value. The service received the full page, where the same value sits in a small box near a stamp. The agent's rule is that the S3 original is the golden source, because the sender may crop or edit the image and mislead the analysis. Compare the sender's copy with the original by hash and by dimensions, and write down any difference.

### Slowdown 4: expired evidence

ILLUSTRATIVE vignette. A report arrives on a Monday about a job from the previous week. The trace tool finds nothing and the stored-result read prints "job record not found (records expire in DEV)". No retention period for DEV or UAT logs and job records is documented in the repository; the only statement is that they expire. The agent's remedy for an expired UAT record is to rerun the sender's document through the UAT API and record the new job id; it is never skipped.

### Slowdown 5: theory before evidence

Case Q is the cleanest example. A model change for a PH ID-card flow was deployed as a configuration version and read back correctly. Two arms of a comparison were run. The differences between the arms were the size of the differences between repeats of the same arm. The cause was in the logs all along: the configuration is read once per warm container, and the containers that served the whole candidate window had started before the new version existed. The new model name never appeared in any log line. About six configuration loads were logged in four hours. The first hypothesis ("the new model is no better") was wrong because the arm had never run the new model.

## The same report, before and after

ILLUSTRATIVE. The table shows the first message of a report as it often arrives, and the same report when the first hour follows the series.

| | Often arrives as | After the first hour |
|---|---|---|
| Identity | "The date was wrong again" | One job id, one environment, one time of call |
| Input | A photo of the form | The stored original, with file name, size and SHA-256, compared with the photo |
| Evidence | A theory ("the new model") | A saved trace, a stored result, a config snapshot |
| Status | Open, owner unclear | A bucket and track proposed, or one specific question sent to the reporter |
| Record | A chat thread | A case record that an auditor can read without seeing a document value |

The difference is not effort. It is that every item in the right column can be produced by a read-only step, in the same order, by anyone on the team.

## Who feels each slowdown

| Slowdown | Felt first by |
|---|---|
| No usable job id | The PM or BU liaison, who owns the reply |
| Wrong environment | The engineer, who sees a false "not found" |
| Edited image | QA, who cannot reproduce what the engineer saw |
| Expired evidence | The auditor and the director, who cannot be shown the original run |
| Theory before evidence | Everyone, because the wrong fix is shipped or an experiment arm is wasted |

## What the five have in common

None of them needs a clever tool. Each needs one recorded check at the start: a job id in the case, an environment named, a hash of the original, a trace saved the same day, a model name read from the log before an arm counts.

```text
Slow triage  = waiting + searching + analysing the wrong thing + arguing
Fast triage  = the same four artifacts, collected in the same order, every time
```

## Key takeaways

1. A triage is slow mostly because of process gaps (id, environment, input, expiry, theory), not because the bug is hard.
2. No time-box for triage is documented; "in minutes" is an aspiration, and targets in this series are ILLUSTRATIVE.
3. Absence of events in one environment proves nothing about the others.
4. The sender's copy of an image is a lead; the stored original is the evidence.
5. Expiry has no documented period: capture the trace the day the report arrives.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[4. The Triage Procedure from Job ID to Track]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Evidence Before Theory]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Evidence Before Theory

# 2. Core Idea: Evidence Before Theory

Navigation: Previous: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[Home]] | Next: [[3. What We Can See: Telemetry and Job Records]]

---

**Time:** 4 minutes.
**Say this:** "Do not ask what is wrong yet. Ask what we have. Four artifacts come first, always in the same order: the trace of one job id, the original file with its hash, the config that was deployed, and the stored result. A theory is allowed only after those four exist. The triage is a funnel: symptom, then evidence, then a root-cause bucket, then a track. Each step narrows the question and each step leaves something you can show an auditor."

## The idea

A theory is cheap and an artifact is not, so teams spend their first hour on theories. The idea of this series is to reverse the order. The first hour produces artifacts. The theory that survives the artifacts is the root cause.

## The four first artifacts

| # | Artifact | What it answers | How it is collected (read-only) | Where it is kept |
|---|---|---|---|---|
| 1 | The trace of one job id | Did the job run, in which environment, on which path, how long did each stage take, did anything fail or retry | `trace_job.py --env <dev\|uat\|prod> --job <id> --ticket <T>` | The case's evidence folder (git-ignored) |
| 2 | The original file with its hash | Is this the document the reporter means, and is the reporter's copy the same file | Read-only listing and copy from the original-document store, then a SHA-256 | The case's data folder, hash recorded in the case |
| 3 | The deployed config snapshot | What the service was configured to do at the moment of the report | `config_snapshot.py backup --env <env> --ticket <T> --filter <country>#<form> --label before` | The case's evidence folder |
| 4 | The stored result | What the service actually returned for that job, field by field, with confidence | `trace_job.py ... --result` (a read of the job record) | A scratch folder outside git, because it holds document values |

ILLUSTRATIVE example of the four on one report. A reviewer says a handwritten date field "came out wrong" on a claim form. The engineer records the job id and environment (artifact 1 starts), saves the trace and the stored result, fetches the original and notes its size and hash, and snapshots the config for that country and form. After these four steps, which are read-only, the questions are concrete: does the original show the field the reviewer means, did the lane that reads that crop run, what was the page size, and what does the stored result hold for that field. No theory was needed to get here.

Artifact 4 exists because the trace cannot hold the answer. The service log truncates the final worker success line, so the full field list is never in the logs. The stored result is a separate read. The tool prints only counts of fields and non-null fields, never values.

## The funnel

```mermaid
flowchart TD
  A["Symptom: a report with a screenshot or a sentence"] --> B["Collect the four artifacts"]
  B --> C{"Job found and original matches the report?"}
  C -->|no| D["Ask the reporter: wrong id, wrong environment or edited image"]
  C -->|yes| E{"Reproduced on the deployed build and config?"}
  E -->|no| F["Bucket: not_reproducible or data_gt, with repeat counts as proof"]
  E -->|yes| G["Name the bucket: config, postprocess, code, data_gt, model, infra"]
  G --> H{"Track"}
  H --> I["accuracy: change config or rules"]
  H --> J["contract: shape the value at the API boundary"]
  H --> K["defect: failing test first, then code"]
```

The diagram is the whole method. Page 4 fills in the steps, page 5 teaches the trace, page 6 lists the evidence each bucket needs.

## Buckets and tracks are different things

The case tool accepts a root cause from this list: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`. It accepts a track from this list: `accuracy`, `contract`, `defect`. The bug-fix agent's table groups prompt and crop under config and treats a contract problem as root cause `code` with track `contract`. The bucket says where the cause lives; the track says which workflow fixes it. A model or infra finding has no track in this workflow: it goes to the owner of the model or the platform.

## Evidence is not a verdict

The funnel allows a stop that is not a fix. If the evidence does not support any bucket, the honest output is "unknown" with a list of what was checked. Case AO is the example. A closed ticket that had passed UAT failed again in repeated runs. The image, the config and the input all matched the earlier pass, and the cause stayed unknown. The record says what was proven (the inputs were identical) and what was not (why the output changed). That record is more useful than a guess, and it is exactly what the funnel is built to produce.

## One example where the order mattered

Case AS. A response schema showed a field, but the data for that field was null. The tempting theories are a code bug or a config gap. The evidence order from the workspace lessons is different: first the job's log lines (did the step run and succeed), then the stored result (which keys are actually present), then the image build history (which branch was built; feature branches can be built and deployed by hand). The API release and the worker release are two separate deployments, and nothing enforces the same image tag on both. The working explanation was a skew between the two, not a defect in the field. Nobody can read the live pod image tag from the sandbox, so the cause could only be inferred from the three artifacts, and the case says so.

## Who decides what

| Decision | Who | Evidence they need |
|---|---|---|
| The environment and the job are the right ones | The engineer with the reporter | Trace found, original matches the report |
| A bucket and a track | The engineer, recorded in the case | The four artifacts and, for a change, a reproduction |
| A consumer-facing choice (empty value, type change, stored jobs) | The user, asked and recorded | Options with their reach; never decided by the assistant alone |
| "Not reproducible, no change shipped" | The user | Repeat counts on the deployed build |
| Anything that writes (push, deploy, table write, ticket comment) | The user, after an explicit approval | Not part of triage; the ask-before list of the workspace rules applies |

Triage itself writes nothing outside the case folder. That is why the first hour can start before anyone approves anything.

## What this model does not give you

It does not make the telemetry complete. Some facts are never logged: document values, per-field timing, provider-side queueing. It does not give you a time-box either; the repository documents none. It gives a repeatable order and a record of what was and was not seen. Page 3 lists the gaps.

## Key takeaways

1. Collect four artifacts before any theory: the trace, the original with its hash, the deployed config, the stored result.
2. The funnel is symptom, evidence, bucket, track; each step can end with "ask the reporter" or "unknown".
3. A bucket says where the cause lives; a track says which workflow fixes it. They are different lists.
4. The trace cannot hold the final result; the stored result is a separate read, and its values stay out of chat, tickets and notes.
5. An evidence-based "unknown" is a valid outcome; a guess is not.

---

Related: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[3. What We Can See: Telemetry and Job Records]] | [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]]

Navigation: Previous: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[Home]] | Next: [[3. What We Can See: Telemetry and Job Records]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. What We Can See: Telemetry and Job Records

# 3. What We Can See: Telemetry and Job Records

Navigation: Previous: [[2. Core Idea: Evidence Before Theory]] | [[Home]] | Next: [[4. The Triage Procedure from Job ID to Track]]

---

**Time:** 5 minutes.
**Say this:** "There are two sources of truth about one job: the log lines, which tell you what the service did and how long it took, and the job record, which tells you what the service stored. Neither holds the document. The logs never hold the final field list; the record does. And both expire. Know which question each source can answer, and which questions neither can."

## The log source

The API pods and the Celery worker pods write Python logging to CloudWatch as JSON records. There is one log group per environment and, according to the deployment values at the time of writing, two streams: one for the API release and one for the worker release. This series names no group or stream; the project's environment profile holds them.

Each JSON record has `timestamp` (second resolution), `level`, `logger`, `message` and `job_id`. A latency record also carries an `event` object, with the same keys flattened to the top level.

The key design fact: `job_id` is bound to a context variable at submit time in the API and at the start of each worker task, and a logging filter injects it into every record. One text filter on a job id therefore returns the API, worker, pipeline and model-call lines of that job, from both streams. A record emitted before the id is bound carries `job_id` of "-", so a missing id is visible as a dash, not as an error.

Two content rules protect the data. The latency event module states that events carry only bounded operational dimensions and never document contents, extracted values, keys, tokens or credential-bearing URLs. The free-text lines (`[Confidence]`, `[V3]`) also log counts, sizes and seconds. This is checked by reading call sites, not by a test that scans all logs; do not assume it is machine-enforced.

## Latency events by family

Every event has these common fields: `latency_event_version` (1), `event_name`, `component`, `stage`, `status` (default "success"; also "error" and "retry"), `job_id` and an optional `duration_s`. Most events are emitted when the work completes, with `duration_s` measured from a start time inside the code. Three are emitted at the start or at scheduling and carry no duration: `api_submit_received`, `background_task_scheduled` (used instead of `celery_dispatch` when no broker is set) and `worker_started` (which carries `queue_wait_s` instead). `llm_retry` also has no `duration_s`; it carries `retry_delay_s`. Page 5 shows how start times are reconstructed.

| Family | Events (as emitted in the code) | What they tell you |
|---|---|---|
| API | `api_submit_received`, `input_document_upload`, `celery_dispatch`, `background_task_scheduled`, `api_submit_completed`, `api_result_lookup`, `api_result_completed` | Submit cost, upload and dispatch, polling and result state |
| Job store | `dynamodb_job_create`, `dynamodb_job_read`, `dynamodb_job_started`, `dynamodb_job_done`, `dynamodb_job_error`, `dynamodb_job_acquire` | State changes of the job record and their cost |
| Worker | `worker_started`, `worker_completed`, `worker_failed` | Queue wait, worker wall time, overhead, Celery retry number |
| Pipeline | `pipeline_completed`, `feature_completed`, `feature_prefetch_completed` | Total, per-feature and validator look-ahead times, failed step count |
| Segmentation | `pdf_segment_completed` (extraction path, `streaming=True`); `pdf_render_completed` (only where the whole PDF is rendered at once) | Page count, segments, split-page fallback. In extraction the pages are rendered lazily inside each lane, so the streaming event fires after that lane's model calls and its duration is about the lane's wall time, not a render cost. It repeats per lane, validator and review pass, as do the `[Segmenter]` lines |
| Model calls | `llm_call_completed`, `llm_retry` | Per-call time, waits, model and family, retries |
| Lanes and confidence | `lane_extraction_completed`, `lane_validator_completed`, `lane_merge_completed`, `lane_confidence_compare_completed`, `bbox_detection_completed`, `review_images_completed` | Lane A and B work, merge counts, HIGH and LOW counts, review images |
| Storage and config | `object_upload`, `object_download`, `dynamodb_config_read`, `dynamodb_feature_config_read`, `redis_connection_check` | Object store, config reads, broker check |

The code's own `EVENT_CATALOG` in the baseline-generating script is incomplete. Six events are emitted but absent from it: `input_document_upload`, `background_task_scheduled`, `dynamodb_job_acquire`, `dynamodb_config_read`, `dynamodb_feature_config_read` and `bbox_detection_completed`. If you build a dashboard from the catalog, you miss them. Appendix D lists every emitted event with its fields.

Besides events, plain log lines carry facts that events do not: the page size after rendering, the segment layout, per-segment times and failures, token usage of reasoning calls, memory snapshots. They are described on page 5.

## The job record

The job record lives in a job table keyed by the job id. It holds `status` (pending, started, done, error), `doc_type`, file size and type, country, channel, features, `created_at`, `started_at`, `completed_at`, a `result` stored as a JSON string, an `error` text only on error, and a recovery counter.

The stored `result` holds the fields, `confidenceResults` (per field: value, HIGH or LOW, match type, fuzzy score, validator value), `pipelineTimings`, review-image references, and a `pipelineErrors` list only if a pipeline step failed. The API result endpoint returns the fields, confidence and `pipelineTimings`; on the develop code read for this series it does not return `pipelineErrors`. A step failure is therefore visible in the stored record and in the logs, not in the API response. Treat any older note that says otherwise as stale until checked.

Result shaping for list-valued fields happens only when the API builds the response. The stored record is in pipeline format. A table built from the stored record can show text where the API returns a list.

## What is not there

| Missing | Consequence | Where to look instead |
|---|---|---|
| The final field list in the logs | The success line is truncated, so values must come from the stored result | `trace_job.py --result` |
| Per-field timing and per-field model attribution | The smallest timed unit is a segment or a model call | Segment lines and `llm_call_completed` |
| A segment failure as a job error | A failed segment is caught, logged, and returns an empty field set; the job can end `done` with null fields | `[V3] ... FAILED` line, `llm_call_completed` with `status=error`, stored result |
| Provider-side facts (proxy queueing, the real route, HTTP status detail) | Only the exception class name and durations are logged | The execution contract, page 7 |
| Document values | By design | The stored result, outside git |
| Platform metrics (broker, cluster, autoscaling) | Not application events | The platform team's telemetry |
| A log shipping failure | A pod can start with no log shipping; the code logs "continuing without it" | Check that any events exist at all |

## Retention and access

No numeric retention period for DEV or UAT logs or job records is documented. The environment profile says only that DEV logs and job records expire and that the trace must be captured the day the ticket arrives. The agent says the same for UAT. The trace tool's `--days` option (default 30) is a search window, not a retention period. The task result in the Celery result backend lasts 6 hours, but the job table is the durable copy. For production, the repository documents no retention statement.

Access: DEV and UAT use single sign-on profiles; the user logs in, the assistant never bypasses certificate checks. Production access is a read-only role by procedure: logs, object reads and table reads only, never a write. This series does not claim that the role is read-only at the cloud level; the profile text states the rule, not the policy.

## Question to where to look

| Question | Where to look |
|---|---|
| Did the job run, and where? | Trace in each environment, by job id |
| How long was it queued? | `worker_started.queue_wait_s` |
| Which model and effort answered? | `llm_call_completed.model`, `model_family`, `reasoning_effort` |
| Was anything retried? | `llm_retry` events, `retry_count` on model-call events |
| Did a segment fail silently? | `[V3] ... FAILED` line; empty fields in the stored result |
| Which crop and page size? | `[Segmenter]` line |
| Did Lane B contribute? | `lane_merge_completed.overlay_non_null_count` |
| What did the service return? | Stored result |
| What config was live? | Config snapshot, read-only |
| Is this the document the reporter means? | Original file and its hash |

A cautionary case, Case AV: a timer added to the job store for a latency event referenced a settings object that the module had not imported. Every submit raised a name error and returned HTTP 500 before any job was queued. Observability code is production code and needs its own regression test.

## Key takeaways

1. One job id returns the whole job across API and worker, because the id is injected into every log record.
2. Events are emitted at completion (except `api_submit_received`, `background_task_scheduled` and `worker_started`, which fire at the start or at scheduling, and `llm_retry`, which has no duration); the code's event catalog is incomplete (six emitted events are missing from it).
3. The logs never hold the final result; the stored result does, and its values stay out of notes and tickets.
4. A failed segment can leave a job `done` with null fields; only the log line and the model-call event show it.
5. No retention period is documented; the production role is read-only by procedure.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[4. The Triage Procedure from Job ID to Track]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Appendix D: Event and Field Catalogue]]

Navigation: Previous: [[2. Core Idea: Evidence Before Theory]] | [[Home]] | Next: [[4. The Triage Procedure from Job ID to Track]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. The Triage Procedure from Job ID to Track

# 4. The Triage Procedure from Job ID to Track

Navigation: Previous: [[3. What We Can See: Telemetry and Job Records]] | [[Home]] | Next: [[5. Reading a Trace: Timelines, Latency and Red Flags]]

---

**Time:** 6 minutes.
**Say this:** "This is the order, and the order is the point. Record the job id. Name the environment. Save the trace. Fetch the original and hash it. Snapshot the config. Only then classify. The repository documents no time-box for any of it, so I will not invent one; I will show you an illustrative budget that is clearly labelled as ours. And I will show what we ask the reporter, because half the delay is in that message."

## Where the procedure lives

The ordered steps are Phase 0 of the BU Bugfix agent (`.github/agents/bu-bugfix.agent.md`). Each step is a checklist item in the ticket's case record (`p0_git`, `p0_context`, `p0_jira`, `p0_trace`, `p0_document`, `p0_config`, `p0_classify`), and the case tool refuses to finish a session while the record is invalid. This page explains the steps that matter for triage; later phases (plan, experiment, deploy) belong to the companion presentation on the bug-fix workflow.

## The steps

| Step | Action | Tool or source | What you record | Read-only |
|---|---|---|---|---|
| 1 | Put the job id in the case record at once | `case.py` | The id, in the private case folder only | yes |
| 2 | Find the environment; ask if unknown | The reporter, then the trace tool | Environment name; "a UUID not in DEV is often UAT" | yes |
| 3 | Save the trace | `trace_job.py --env <env> --job <id> --ticket <T> --result [--label <name>]` | Events file in the evidence folder; marker counts; counts of fields and non-null fields | yes |
| 4 | Read the trace | The events file | Features and channel, profile ids, page size and crops, per-crop times, lane-merge counts, HIGH and LOW totals, errors and retries | yes |
| 5 | Fetch the original (mandatory) | Read-only list and copy from the original-document store | File name, size, SHA-256, extension; hash and size compared with the reporter's copy | yes |
| 6 | Snapshot the deployed config | `config_snapshot.py backup --env <env> --ticket <T> --filter <country>#<form> --label before` | A canonical copy in the evidence folder; later `diff` shows key names only | yes |
| 7 | Classify the root cause and set the track | `case.py update <T> --root-cause <bucket> --track accuracy\|contract\|defect` | Bucket and track | no (writes the case record only) |
| 8 | Reproduce before any change | Accuracy and contract: the reporter's value on the deployed config. Defect: a failing unit test on the base branch | Repeat counts, test name | yes for the reproduction |

Notes on the steps:
- Step 3: use one `--label` per job when a ticket has several jobs; otherwise the second run overwrites the first events file. The `--days` option is a search window (default 30), not a retention period.
- Step 3: `--result` saves the full stored result to `/tmp/<ticket>_scratch/job_result_<id>.json` (ticket lower-cased, dash removed); copy it into `evidence/`. If the trace finds nothing, the tool prints `[NOT FOUND]` with the hint to try another environment and exits with code 2. If the stored result is missing, it prints "job record not found (records expire in DEV)".
- Step 3: if the single sign-on session has expired, ask the user to log in and wait. The step may be skipped only if the user says so, with a recorded reason.
- Step 4: the tool's marker summary counts six patterns only: the segmenter page line, `lane_merge_completed`, the validation line, the pipeline completed line, the secondary-lane segment lines and error words (`ERROR`, `Traceback`, `Exception`). The `[V3] ... FAILED` line is logged at ERROR level, so the generic error count includes it, but the summary never names it: a count of 1 does not say which segment failed or why. It does not count retries, waits or truncation as such. Read the events file for those.
- Step 5: if the original-store prefix is empty, try the other prefix, then ask. Rename an extension-less object by its real format (rename only, never convert or re-encode); the SHA-256 is unchanged by a rename. All analysis uses the original; the reporter's copy is kept as `<name>_bu_copy`.
- PH is different: its DEV logs carry provider events and one configuration-load line per cold start, with no job id, so the trace tool does not apply; the model-check and app-config snapshot scripts replace it.
- Case folder layout: the case folder holds the record, the handoff, the data folder (original and a one-row ground-truth file only) and the evidence folder. Scratch scripts and any file holding document values go to a scratch folder under `/tmp`.

```mermaid
flowchart TD
  S["Report arrives"] --> J["Record job id and environment"]
  J --> T["Save trace and stored result"]
  T --> F{"Events found?"}
  F -->|no| X["Try another environment, else rerun the document on UAT and use the new id"]
  X --> T
  F -->|yes| O["Fetch original and hash it"]
  O --> M{"Original shows the reported field and matches the reporter's copy?"}
  M -->|no| Q["Ask the reporter for the file or a correct id"]
  M -->|yes| C["Snapshot deployed config"]
  C --> B["Classify bucket and track"]
  B --> R["Reproduce on deployed config or write a failing test"]
```

## What to ask the reporter

This is series guidance, built from the steps above; it is not a form in the repository.

1. The job id, copied from the response of the call, not retyped.
2. The environment and the time of the call.
3. The field that looks wrong, as a name, and what was expected (the value goes into a private record, not the ticket thread).
4. The original file, not a screenshot, if they hold it.
5. Whether the same file fails again, and how often.
6. Whether anything changed on their side since the last good run.

Appendix A holds the intake form.

## Time-boxes: none documented

The repository documents no time-box for Phase 0. The only time-like rules are to trace the day the ticket arrives, to cap the field-diagnostic loop at three rounds, and to kill a probe run that takes about three times the normal time. The table below is series guidance, ILLUSTRATIVE, and has not been measured.

| Stage | ILLUSTRATIVE target |
|---|---|
| Job id and environment recorded | 5 minutes |
| Trace and stored result saved | 10 minutes |
| Original fetched and hashed | 10 minutes |
| Config snapshot saved | 5 minutes |
| First bucket proposed, or a specific question sent to the reporter | 10 minutes |

If a stage cannot meet its target, the right move is to record why and ask, not to skip the stage.

## Reproduce before fix

An accuracy or contract report is reproduced on the deployed config before anything changes: the reporter's value is produced again from the original bytes at the production page size. A defect is reproduced by a failing unit test on the base branch. A fix that never saw the failure is a guess. Case E is the negative example: the report did not reproduce on the current build, nothing was shipped, and the result was recorded as a documented negative result. The proof was the repeat count on the deployed build, not an opinion.

## Key takeaways

1. The order is: job id, environment, trace, original and hash, config snapshot, classification, reproduction.
2. Every step before classification is read-only; the original, not the reporter's copy, is the input.
3. The trace tool counts only six markers; retries, waits and truncation need reading, and a failed segment shows up only as an unnamed error count.
4. No time-box is documented; targets in this series are ILLUSTRATIVE and unmeasured.
5. Reproduce on the deployed config (or with a failing test) before any change.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Appendix C: Command Reference]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[3. What We Can See: Telemetry and Job Records]] | [[Home]] | Next: [[5. Reading a Trace: Timelines, Latency and Red Flags]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Reading a Trace: Timelines, Latency and Red Flags

# 5. Reading a Trace: Timelines, Latency and Red Flags

Navigation: Previous: [[4. The Triage Procedure from Job ID to Track]] | [[Home]] | Next: [[6. Root-Cause Buckets and the Evidence Each Needs]]

---

**Time:** 6 minutes.
**Say this:** "A trace is a list of landings, not departures. Every event is written when the work finishes, with how long it took. To see the timeline you subtract. Once you can subtract, three questions answer themselves: where did the time go, what was waiting, and what failed without telling the job. The trace below is synthetic: real event and field names, invented values."

## Anatomy of a trace (SYNTHETIC)

This trace is SYNTHETIC. The event names and field names are the real ones from the service code; every value is invented. `t` is seconds since the submit call began, taken as the event time. Some events are omitted. The job alias is `job-0001`.

Two things about segmentation in this trace. First, there is no `pdf_render_completed`: on the extraction path pages are rendered one at a time inside each lane's iterator, and that event belongs to the path that renders a whole PDF at once. Second, `pdf_segment_completed` (with `streaming=True`) is emitted only when the iterator is exhausted, that is after the lane's segment model calls finished, so its `duration_s` is about the lane's wall time, not a render time. It repeats for each lane, for the validator and for the review pass, and so do the `[Segmenter]` lines (the review-pass lines here are a simplified reading of the code). This is read from the code, not observed on a live job.

```text
t=0.02   dynamodb_job_create         duration_s=0.02
t=0.22   input_document_upload       duration_s=0.20
t=0.24   celery_dispatch             duration_s=0.02
t=0.25   api_submit_completed        duration_s=0.25 execution_mode=celery
t=4.80   worker_started              queue_wait_s=4.80 retry_number=0 task_type=ocr
t=5.02   [Segmenter] page=0  grid=2x3  overlap=10%  -> 6 segments  (page: 1654x2339, seg avg: 600x1000)   [primary lane]
t=5.04   [Segmenter] page=0  grid=2x3  overlap=10%  -> 6 segments  (page: 1654x2339, seg avg: 600x1000)   [secondary lane]
t=5.06   [Segmenter] page=0  grid=2x3  overlap=10%  -> 6 segments  (page: 1654x2339, seg avg: 600x1000)   [validator]
t=17.10  llm_call_completed           status=error feature_role=primary model_family=gpt4 error_type=RateLimitError duration_s=3.10 retry_count=0
t=17.10  llm_retry                   attempt=1 max_retries=3 retry_delay_s=2.40 error_type=RateLimitError
t=21.00  llm_call_completed           feature_role=primary_validator model_family=reasoning reasoning_effort=low duration_s=11.50 semaphore_wait_s=0.40 retry_count=0
t=21.95  pdf_segment_completed       duration_s=16.95 segment_count=1 dpi=200 streaming=True   [secondary lane]
t=22.00  lane_extraction_completed   lane=secondary duration_s=17.00 field_count=3 segment_count=1 retry_count=0
t=25.95  pdf_segment_completed       duration_s=21.05 segment_count=6 dpi=200 streaming=True   [validator]
t=26.00  lane_validator_completed    lane=primary duration_s=21.10 field_count=48 retry_count=0
t=26.01  feature_prefetch_completed  feature_id=general_genai_confidence_validation duration_s=21.15
t=28.60  llm_call_completed           feature_role=primary duration_s=9.10 rate_limiter_wait_s=0.00 semaphore_wait_s=3.80 retry_count=1
t=28.95  pdf_segment_completed       duration_s=24.05 segment_count=6 dpi=200 streaming=True   [primary lane]
t=29.00  lane_extraction_completed   lane=primary duration_s=24.10 field_count=48 segment_count=6 retry_count=1
t=29.01  lane_merge_completed        lane=secondary override_field_count=3 overlay_non_null_count=3
t=29.02  feature_completed           feature_id=general_genai_extraction duration_s=24.17
t=29.17  lane_confidence_compare_completed lane=secondary field_count=3 high_count=3 low_count=0
t=29.40  [Confidence] Validation complete: HIGH=44 LOW=4 total=48
t=29.45  [Segmenter] page=0  grid=2x1  overlap=10%  -> 2 segments  (page: 1654x2339, seg avg: 900x2339)   [review pass]
t=31.55  pdf_segment_completed       duration_s=2.10 dpi=200 streaming=True   [review pass]
t=31.60  bbox_detection_completed    duration_s=2.20 segment_count=2 detected_count=4 missed_count=4
t=32.30  review_images_completed      duration_s=0.70 image_count=4 low_confidence_field_count=4
t=32.35  feature_completed           feature_id=general_genai_confidence_validation duration_s=3.33
t=32.36  pipeline_completed          duration_s=27.51 primary_elapsed_s=24.17 validator_elapsed_s=21.15 failed_step_count=0
t=32.45  dynamodb_job_done           duration_s=0.09
t=32.46  worker_completed            duration_s=27.66 pipeline_elapsed_s=27.51 worker_overhead_s=0.15
```

## Reconstructing the timeline

Start = event time minus `duration_s`. Most events are emitted after the work, with `duration_s` measured from a start time taken inside the code. Three events fire at the start or at scheduling and carry no duration: `api_submit_received`, `background_task_scheduled` (used instead of `celery_dispatch` when no broker is set) and `worker_started` (which carries `queue_wait_s`). `llm_retry` also has no `duration_s`; it carries `retry_delay_s`. The `[Segmenter]` page size for the review pass depends on the review config (by default 2 columns by 1 row, so 2 segments), so it differs from the extraction lanes.

| Stage | Event | Start | End | Reading |
|---|---|---|---|---|
| Queue | `worker_started.queue_wait_s` | about 0.00 | 4.80 | The job waited before any worker took it |
| Segmentation, primary lane | `pdf_segment_completed` (streaming) | 4.90 | 28.95 | Not a render cost: it spans the lane's model calls and ends just before the lane event. Do not add it to the lane time |
| Segmentation, secondary lane and validator | `pdf_segment_completed` (streaming) | 5.00 and 4.90 | 21.95 and 25.95 | Same reading, one per lane |
| Lane A (primary) | `lane_extraction_completed` primary | 4.90 | 29.00 | The long pole |
| Lane B (secondary) | `lane_extraction_completed` secondary | 5.00 | 22.00 | Shorter than Lane A, so it adds little wall time |
| Validator look-ahead | `feature_prefetch_completed` | 4.86 | 26.01 | Runs during extraction |
| Confidence step | `feature_completed` (confidence) | 29.02 | 32.35 | Compare, boxes and review images |
| Whole pipeline | `pipeline_completed` | 4.85 | 32.36 | 27.51 s |

The critical path here is the extraction feature (24.17 s) plus the confidence feature (3.33 s), which is the pipeline total within rounding. The validator ran in parallel and finished before extraction did, so it cost no extra wall time. If the validator had been the slower one, `pipeline_completed.validator_elapsed_s` would have exceeded `primary_elapsed_s`.

```mermaid
flowchart LR
  Q["Queue wait"] --> A["Lane A extraction (renders and segments its own pages)"]
  Q --> B["Lane B extraction"]
  Q --> V["Validator look-ahead"]
  A --> M["Merge Lane B into Lane A"]
  B --> M
  M --> C["Compare with validator"]
  V --> C
  C --> X["Boxes and review images"]
  X --> D["Job stored as done"]
```

## What each number means

| Number | Meaning | A large value points to |
|---|---|---|
| `queue_wait_s` | Job creation to worker pick-up | A backlog or too few workers, not the model |
| `api_submit_completed.duration_s` | Upload, record creation, dispatch | Storage, table or broker |
| `llm_call_completed.duration_s` | One attempt, including rate-limiter wait, semaphore wait and the provider call | See the two wait fields |
| `rate_limiter_wait_s`, `semaphore_wait_s` | Time spent waiting for the per-process request limits | A saturated process; latency is queueing, not model speed |
| `retry_count` on a model-call event | Cumulative for that lane's service object, not per call | Do not read it as "this call retried n times" |
| `worker_overhead_s` | Worker wall time minus pipeline time | Result serialisation and the table write |
| `overlay_non_null_count` against `override_field_count` | How many scoped fields Lane B delivered | 0 of n: Lane B returned nothing for the scope |
| `missed_count` | Requested boxes (every eligible field in every segment) not detected | A non-zero value alone does not mean a field was lost; compare with `image_count` (here 4 fields x 2 segments - 4 detected = 4, yet `image_count=4`) |

A model call's `duration_s` covers only its final attempt, because the timer starts inside the function that the retry wrapper calls again. In the example, the primary call took 9.10 s on its final attempt; add the failed attempt (3.10 s) and the retry delay (2.40 s) to get the wall time that call cost the lane. Each failed attempt also writes its own `llm_call_completed` with `status=error`, so an error event is not by itself a job failure.

## Red flags

| Red flag | Where it shows | What it points to |
|---|---|---|
| `llm_retry` events, many jobs at once | Events, same time window | Provider or proxy rate limiting, not the document |
| `semaphore_wait_s` large against `duration_s` (3.80 of 9.10 in the example) | Model-call events | Process saturation; latency is queueing |
| `[V3] ... FAILED` line (ERROR level) | Free-text log | A segment failed; its fields are empty |
| `Reasoning model output was TRUNCATED` inside the `[V3] ... FAILED` line | Exception text in that line, not a separate log line | Hidden reasoning used the output budget (budgets: low 8,000, medium 20,000, high 40,000 completion tokens) |
| `reasoning usage` line with `output=0` or `finish=length` | Free-text log | Same, from the usage side |
| `lane_validator_completed.field_count` = 0 or far below the lane's field count | Event | Validator returned nothing usable (only in profiles without contract-model normalisation; otherwise the count stays full with null values) |
| `model_family` not the expected one, or no `reasoning_effort` on a reasoning model | Model-call event | A routing mismatch: the family is chosen by model-name prefix |
| `overlay_non_null_count=0` with `override_field_count` above 0 | Merge event | Lane B returned nothing; the merge kept Lane A |
| `worker_started` with `retry_number` above 0, "recovery" warnings, `api_result_completed.result_status` of `stale` | Events and log | A worker died mid-job |
| Page size in the `[Segmenter]` line different from the expected size | Free-text log | An input-path or DPI difference; a "would render ... retry at dpi/2" warning means the DPI was halved |
| A "FALLBACK: 2-page A4-portrait" line | Free-text log | The split-page stitching path |
| `review_images_completed` with `status=error` | Event | Review images missing; values fine |
| `pipeline_completed` with `status=error`, `failed_step_count` above 0 | Event | A step failed; the stored result carries `pipelineErrors` |

## The "done with null fields" trap

A segment's model call can fail and be caught per segment. The code logs `[V3] ... FAILED`, returns an empty field set for that segment, and the step carries on. Nothing in the extraction or confidence feature files reads the per-segment error, as far as a search at the time of writing shows, so the job can end `done` with null fields and `failed_step_count` of 0. The signals are the FAILED line, a `llm_call_completed` with `status=error`, and, in some profiles, fewer fields in the lane event. That last signal depends on the profile: without `normalise_with_contract_model` the lane's `field_count` drops when a segment fails; with it (the default) the count stays full and the missing values are null, so the count alone says nothing. Null fields concentrated in one crop region are the typical pattern.

Case Y is the validator version. A validator on a whole form returned null for every field. The cause was a reasoning-family model whose hidden reasoning consumed the output budget. In the older code path the truncation was swallowed into an empty result; the fix attempts were revised, and the note itself records that the final fix status is unverified. On current develop the reasoning call raises on truncation and the per-segment catch turns it into a FAILED line, so the symptom, null validator values with a normal primary result, is still reachable. Case AU is the input-path version: a small mark was read as null by an evaluation harness and correctly by production, because the harness wrapped images as a 72-dpi PDF and production passes the raw bytes (96 dpi), a render about 1.33 times larger. The `[Segmenter]` page size showed it in one glance.

## Key takeaways

1. Events are written at completion: start = event time minus `duration_s`; only `api_submit_received`, `background_task_scheduled` and `worker_started` fire at the start or at scheduling, without a duration (`llm_retry` has none either; it carries `retry_delay_s`).
2. Pipeline time is roughly the extraction feature plus the confidence feature; the validator runs in parallel and only costs time if it is the slower one.
3. A model call's duration is its final attempt only; each failed attempt writes its own error event; `retry_count` is cumulative.
4. A job can be `done` with null fields: look for the FAILED line, and for short field counts only in profiles without contract-model normalisation.
5. Waits (`semaphore_wait_s`, `rate_limiter_wait_s`, `queue_wait_s`) say saturation, not model speed; the page size line says whether the input path matches production.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix D: Event and Field Catalogue]]

Navigation: Previous: [[4. The Triage Procedure from Job ID to Track]] | [[Home]] | Next: [[6. Root-Cause Buckets and the Evidence Each Needs]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Root-Cause Buckets and the Evidence Each Needs

# 6. Root-Cause Buckets and the Evidence Each Needs

Navigation: Previous: [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Home]] | Next: [[7. Latency and the Execution Contract]]

---

**Time:** 6 minutes.
**Say this:** "A bucket is a claim about where the cause lives, so it needs evidence before it is written down. The case tool knows ten bucket values; the agent's table groups them into six rows. 'Contract' is not a bucket at all. It is a track, and I will show you the difference in one slide. For each bucket I will tell you what proof it needs and which look-alike it is most often mistaken for."

## Two lists, not one

The case tool (`ocr_eval_projects/scripts/bugfix/case.py`, with the lists in `ocr_eval_projects/src/ocr_eval_projects/cases.py` and `case_workflow.py`) validates two separate fields:

| Field | Allowed values (as coded) | Question it answers |
|---|---|---|
| `root_cause` (the bucket) | `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` | Where does the cause live? |
| `track` | `accuracy`, `contract`, `defect` (a missing track is read as `accuracy`) | Which workflow fixes it? |

The tool checks each value against its own list. It does not check that a bucket fits a track: that judgement stays with the engineer and is recorded in the case. The only track-specific check at the time of writing is that a contract case with the decisions step marked done must hold at least one recorded decision.

## How the two lists relate to the agent's bucket table

The BU Bugfix agent (`.github/agents/bu-bugfix.agent.md`, Phase 0) shows a shorter table of six rows. Both are correct; they are different views of the same thing.

| Agent table row | Tool values it covers | Track in the agent table |
|---|---|---|
| config | `config`, plus `prompt` and `crop_region` (hint wording and crop bands are config items) | accuracy |
| postprocess | `postprocess` | accuracy |
| code | `code` | defect (deterministic) or accuracy |
| data_gt | `data_gt` | none |
| model, infra | `model`, `infra` | none (ops, not this workflow) |
| code (contract) | `code` | contract |
| not in the table | `unknown`, `not_reproducible` | decided case by case |

Two consequences. First, `prompt` and `crop_region` give a more exact label when the evidence supports it; use `config` when the lever is a general profile or feature-config item. Second, a contract problem is recorded as root cause `code` and track `contract`; there is no `contract` bucket.

```mermaid
flowchart TD
  E["Evidence in hand: trace, original with hash, config snapshot, stored result"] --> Q1{"Original shows the reported field and matches the reporter's copy?"}
  Q1 -->|no| D["data_gt: ask for the file or a correct id"]
  Q1 -->|yes| Q2{"Reproduces on the deployed config, original bytes, production page size?"}
  Q2 -->|"no, N of N pass"| N["not_reproducible: close with our own job id"]
  Q2 -->|yes| Q3{"Raw lane output right, only the format wrong?"}
  Q3 -->|yes| P["postprocess (track accuracy)"]
  Q3 -->|no| Q4{"Value right, but shape or type wrong for the consumer?"}
  Q4 -->|yes| C["code with track contract"]
  Q4 -->|no| Q5{"Step ran, result wrong, a failing unit test is possible?"}
  Q5 -->|yes| K["code with track defect"]
  Q5 -->|no| Q6{"Wording, crop or DPI change fixes it in a controlled A/B?"}
  Q6 -->|yes| G["config, prompt or crop_region (track accuracy)"]
  Q6 -->|no| Q7{"Timeouts, provider, cached config, build skew?"}
  Q7 -->|yes| I["infra: platform owner"]
  Q7 -->|no| M["model, or unknown with the checked list"]
```

The diagram is series guidance built from the agent's table and the scenario templates. It is a reading order for the evidence, not an algorithm: several questions can be answered by the same trace.

## The evidence each bucket needs

| Bucket | Evidence that must exist before the label is written | Fix lives in |
|---|---|---|
| `config`, `prompt`, `crop_region` | Reproduces on the deployed config; the trace shows the crop and page size; a controlled A/B on a frozen set improves the field without regressions | Bundled profile or feature-config JSON |
| `postprocess` | The raw lane output is right and only the format differs; a deterministic rule fixes it on every document checked | `postprocess_rules` |
| `code` | The trace shows the step ran and the result is wrong (for example a crop ran and Lane B returned null, `overlay_non_null_count` 0 of n), plus a failing unit test on the base branch | Python plus a unit test |
| `code` with track `contract` | The value is right; the consumer needs another shape or type; the stored record and the API response are compared | API boundary behind a per-form feature-config key |
| `data_gt` | The original differs from the reporter's copy (hash), or does not show the reported field, or the ground truth is wrong or illegible | Ground truth, or a BU decision |
| `model` | The same document fails with identical inputs both on the deployed build and in a pinned local run, or a diagnostic probe shows the model cannot read the field | An ops or model ticket, not this workflow |
| `infra` | A change in timeouts, provider, proxy, cached config or build skew, shown by events or by the proof matrix | The platform owner |
| `not_reproducible` | N of N repeats on the deployed build return the expected value; the original job is gone or came from an older build | Nothing; close with our own job id |
| `unknown` | A written list of what was checked and what was proven | A human decision |

A failed pipeline step is a code or infra clue, not a verdict. On the current develop branch the stored result carries `pipelineErrors` when a step failed, but the API response does not expose it; the evidence is in the job table, not in what the reporter sees. A failed segment does not even reach `pipelineErrors` (page 5).

## Common misclassifications

| It looked like | It was | What gave it away |
|---|---|---|
| A config bug | Code: a crop ran, Lane B returned null, the old merge kept Lane A (Case AE) | The merge counts in the trace; no profile change could fix it |
| A model failure | A harness input difference: the evaluation wrapped the image at 72 dpi, production passes raw bytes (Case AU) | The `[Segmenter]` page size |
| A worse candidate model | An arm that never ran the new model: config read once per warm container (Case Q) | No log line carried the new model name |
| A comparator problem (null validator values) | Reasoning output truncated, validator segments failed (Case Y) | The TRUNCATED text inside the `[V3] ... FAILED` line, `finish=length`, a short validator field count |
| An accuracy bug | A wrong job id: the original does not show the field (Case H) | The stored original |
| An extraction error | A wrong ground-truth label copied into a pin rule (Case A) | The label itself, not the model output |
| A value problem | A type problem: right value, list needed (Case F) | The stored record against the API response |
| A hard bug | A model limit on handwriting, fix abandoned by decision (Case D) | Probe negative, no lever left |
| A reportable defect | Not reproducible on the current build (Case E) | Repeat counts on the deployed build |
| "Nothing changed, so the model changed" | Cause unknown: image, config and input identical, outcome different (Case AO) | The proof matrix was complete and still silent |

Cases G and X are the clean positives. Case G: a crop band missed the table on one layout variant, and a config-only change fixed it (`crop_region`). Case X: full-width and half-width characters were normalised by a deterministic postprocess rule, not by wording (`postprocess`). In both the evidence order held: reproduce, name the lever, test it on a frozen set.

## Tracks

| Track | What the report is | First proof | Then |
|---|---|---|---|
| `accuracy` | A value is wrong and a config or postprocess change might fix it | Reproduce on the deployed config with the original bytes at the production page size | Levers cheapest first: prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code |
| `contract` | The value is right; the consumer needs another shape or type | Compare the stored record with the API response | Two or three design options with blast radius; shape at the API boundary; consumer-facing choices are asked and recorded |
| `defect` | A deterministic code fault | A failing unit test on the base branch | Fix, one end-to-end run, a small regression sample |

Model and infra findings leave this workflow: the output is a record and a hand-off, not a fix.

## Proof of non-reproduction

"I could not reproduce it" is a finding only with numbers. The not-reproducible template asks for N of N repeats of the reporter's document on the deployed build (for example 5 of 5 or 10 of 10) and a UAT job id of our own, recorded in the case. When a closed ticket fails again with identical inputs, the parity-proof template compares ten dimensions between the earlier pass (T0) and the failure (T1): code build, bundled profile, feature configs, app config, input document, request shape, models actually called, execution health, determinism and provider or platform.

| Rows 1 to 7 | UAT repeats now | Local pinned run | Verdict | Bucket |
|---|---|---|---|---|
| All identical | fail | pass | Path differs from local | `infra` |
| All identical | fail | fail | Model-side behaviour unstable | `model` |
| All identical | pass | pass | Intermittent, not reproduced | `not_reproducible` |
| All identical | pass | not run | Recovered transient outage | `infra` |
| Any row differs | any | any | Something changed on our side | `config` or `code` |
| Input hash differs | any | any | A different file was sent | `data_gt` |

The template requires at least 10 UAT repeats and at least 5 pinned local runs for the determinism row, and allows the sentence "it is not our change" only when the matrix is complete. Wording rule: never write "the model is wrong" or "the provider is at fault" unless confirmed.

## Key takeaways

1. The case tool has ten bucket values and three tracks; the agent's table groups the buckets into six rows. `contract` is a track.
2. A bucket is a claim; write it only with its evidence (the table above), or write `unknown` with the list of what was checked.
3. Most misclassifications swap a harness, a cache, a wrong file or a swallowed failure for "the model".
4. Reproduce before fix: N of N repeats on the deployed build for accuracy and contract, a failing test for a defect.
5. "Not our change" needs the full proof matrix; one passing run proves little because model output is not deterministic.

---

Related: [[4. The Triage Procedure from Job ID to Track]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[7. Latency and the Execution Contract]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Home]] | Next: [[7. Latency and the Execution Contract]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Latency and the Execution Contract

# 7. Latency and the Execution Contract

Navigation: Previous: [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Home]] | Next: [[8. Case Studies: Incidents and What the Evidence Showed]]

---

**Time:** 8 minutes.
**Say this:** "A latency number is the answer to a question that includes its setup: how many documents ran at once, which provider route, which reasoning effort, how many retries were allowed. Leave the setup out and two numbers look comparable when they are not. The repository's rule is blunt: if the setup is missing, the answer is 'not comparable', not a number. I will show where each stage time comes from, how the p95 is computed, why five documents give a maximum and not a percentile, and what differs between the evaluation harness and production."

## Where each stage time comes from

All of these are written at completion (page 5). Production timings come from the service events; evaluation timings come from the harness.

| Question | Source | Note |
|---|---|---|
| Waiting for a worker | `worker_started.queue_wait_s` | Job creation to pick-up; a backlog, not the model |
| Submit call | `api_submit_completed.duration_s` | Upload, record, dispatch |
| Render and split | `pdf_segment_completed` (`streaming=True`), once per lane, validator and review pass | In extraction its duration spans that lane's model calls (about the lane's wall time), so it is not a render cost and must not be added to the lane time; `pdf_render_completed` appears only where a whole PDF is rendered at once |
| One model attempt | `llm_call_completed.duration_s` | Includes `rate_limiter_wait_s` and `semaphore_wait_s`; covers only the final attempt |
| Whole lane | `lane_extraction_completed`, `lane_validator_completed` | `retry_count` is cumulative per lane |
| Whole pipeline | `pipeline_completed.duration_s`, with `primary_elapsed_s`, `validator_elapsed_s`, `parallel_extract_wall_s`, `failed_step_count` | Also copied into the stored result as `pipelineTimings` |
| Worker wall time | `worker_completed.duration_s`, `worker_overhead_s` | Overhead is worker minus pipeline |
| What the caller waited | Not logged by the service | Derived from the client's own polling record |

Series arithmetic (guidance, not a service field): provider time of one attempt is about `duration_s` minus `rate_limiter_wait_s` minus `semaphore_wait_s`. The provider time itself is not logged. A retried call costs its failed attempts and `retry_delay_s` on top of the final `duration_s`.

```mermaid
flowchart LR
  A["Client-visible total"] --> B["Queue wait"]
  A --> C["Worker wall time"]
  A --> P["Client polling"]
  C --> D["Pipeline time"]
  C --> O["Worker overhead"]
  D --> E["Extraction feature"]
  D --> F["Confidence feature"]
  E --> G["Lane A, Lane B, validator in parallel"]
  G --> H["Segments: semaphore wait, rate-limit wait, provider time, retries"]
```

## The per-process limits that create queueing

The service reads its model-call limits from the environment. At the time of writing the code documents these defaults: up to 5 in-flight model requests per process (`LLM_MAX_CONCURRENT`), a per-process request budget of 60 per minute (`LLM_RATE_LIMIT_RPM`), 3 attempts per call (`LLM_MAX_RETRIES`), a base retry delay of 2.0 seconds and a maximum of 60.0 (`LLM_BASE_DELAY`, `LLM_MAX_DELAY`). Deployed values can differ; the defaults are the code's, not proof of what runs. Only rate-limit, timeout, connection and server errors are retried.

Consequence: a lane with many segments, plus validator calls, can have more calls ready than the semaphore allows. The extra calls wait, `semaphore_wait_s` grows, and `duration_s` grows with it, though the provider was not slow. That is queueing, and a comparison of two runs that differ in concurrency compares queueing, not models.

## Nearest-rank p95

The evaluation code computes a percentile as the value at index `max(0, ceil(p/100 * n) - 1)` of the sorted per-document values (`nearest_rank` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py`). The timing family is `<prefix>.documents`, `.mean_s`, `.median_s`, `.p90_s`, `.p95_s`, `.p99_s`, `.max_s` and `.std_s`; the headline pair in the metric contract is `latency.total.mean_s` and `latency.total.p95_s`, over timed documents. Retries are counted separately: `reliability.retry_total` and `reliability.docs_with_retry`.

ILLUSTRATIVE values, to show the formula only:

| n | `ceil(0.95 * n)` | Index | Which value is p95 |
|---|---|---|---|
| 5 | 5 | 4 | The largest: p95 equals the maximum |
| 10 | 10 | 9 | The largest |
| 20 | 19 | 18 | The second largest |
| 100 | 95 | 94 | The 95th smallest |

With five documents, one slow document is both the p95 and the max. The workspace documents say so: "Five documents per form is directional". A p95 from five documents is a worst-case marker, not a tail estimate.

ILLUSTRATIVE example, five documents in seconds: 18.2, 19.5, 21.0, 22.4, 41.0. The p95 is 41.0 and the mean is 24.4. Re-run the same set and swap the 41.0 for 22.9: the p95 falls to 22.9 with no change in code. A gate on that number is noise.

## The execution contract

The guide defines the execution contract as the settings that shape wall time without changing the code: primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort (`docs/guide/experiments.md` and `docs/guide/metrics-and-privacy.md`). Matrix runs record four of them at the time of writing: `parallel`, `document_concurrency`, `request_timeout_s` and `max_retries` (`ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py`). The rest are named in the rule but not in that record, so a reader has to carry them in the run notes.

| Rule as written | Meaning in practice |
|---|---|
| Latency is comparable only with an identical execution contract; otherwise report "not comparable" | Do not print a delta across different setups |
| If any execution-contract value is missing in the baseline, latency is not comparable | A missing value is never read as equal |
| Concurrency above one is load evidence, not a baseline | A run with parallel documents measures how the system behaves under load |
| Latency evidence needs the execution contract beside it | The number and the setup travel together |

The workbench applies the same idea in code (`ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py`). It compares six identity items between two runs: form, dataset release, evaluation hash, document-set hash, field-policy hash and execution-contract hash. A missing item is `UNAVAILABLE`; a different item is `FAIL` for that item and `NOT_COMPARABLE` overall; all equal is `PASS`. The unavailable status wins if both occur. The code also computes a seventh, derived entry, `identity_scope`: `PASS` only when both the form and the dataset release check passed, otherwise `FAIL`. It is not one of the six compared items and adds no line to the mismatch list; it records that the two runs are about the same form and the same dataset release.

| Verdict | Meaning | What to write |
|---|---|---|
| `PASS` | All six items present and equal | A delta, with the contract beside it |
| `NOT_COMPARABLE` | At least one item differs | "Not comparable", and name the differing item |
| `UNAVAILABLE` | At least one item missing | "Cannot compare: the contract was not recorded" |

## Gates that use latency

The workspace gate text asks, among other checks: p95 at most +25 percent against the worst baseline run, retry rate at most 5 percent, no failed documents. Baseline and candidate are meant to be run in the same session, interleaved, because results drift between sessions. Both numbers inherit the n=5 problem above; they are a screen, not a proof.

## Harness versus production

| Aspect | Evaluation harness | Production service |
|---|---|---|
| Documents in flight | Chosen by the run (`document_concurrency`) | Whatever arrives; per-process semaphore and request budget |
| Retries | `max_retries` recorded for matrix runs | Up to 3 attempts per call by default; not recorded per job |
| Provider route | A named run setting, not in the record | Not an emitted dimension |
| Input | Must be the original bytes at production page size (Case AU) | Raw uploaded bytes at the production page size |
| Model family and effort | As configured; check the family in the events | Chosen by model-name prefix; a model outside the prefix list takes the non-reasoning path (Case AY) |
| Network path | A laptop through a development gateway is not production | The deployed path |
| What is measured | End-to-end elapsed per document | Events per stage; the caller's wait is not logged |

A local latency is therefore a local number. It is evidence about relative cost under the recorded setup, never a production figure.

## A worked comparison (ILLUSTRATIVE)

Two runs of the same five documents. Baseline: document concurrency 1, 3 attempts. Candidate: document concurrency 4, 3 attempts. Baseline p95 22.0 s, candidate p95 31.0 s, so the candidate is 41 percent slower. Verdict: the document concurrency differs, so the result is `NOT_COMPARABLE`; the extra 9 s may be semaphore wait. The honest next step is to rerun the candidate at concurrency 1 in the same session, and to report the 31.0 s as load evidence.

## Key takeaways

1. A model-call `duration_s` includes the two waits and only the final attempt; a retried call costs more than its event says.
2. The p95 is nearest-rank: with 5 documents it is the maximum; treat it as directional.
3. Missing contract values mean "not comparable" or "unavailable", never "equal".
4. Concurrency above one measures load, not a baseline; local latency is not production latency.
5. Queueing (`queue_wait_s`, `semaphore_wait_s`, `rate_limiter_wait_s`) is not model speed; read it before blaming a model.

---

Related: [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix D: Event and Field Catalogue]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Home]] | Next: [[8. Case Studies: Incidents and What the Evidence Showed]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Incidents and What the Evidence Showed

# 8. Case Studies: Incidents and What the Evidence Showed

Navigation: Previous: [[7. Latency and the Execution Contract]] | [[Home]] | Next: [[9. Live Demo: The Trace Triage Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Eight incidents, each told the same way: what was reported, what we looked at first, what the evidence showed, and which bucket and track it ended in. Watch for the moment where evidence replaced a theory. In several of them the first theory was 'the model'; the evidence pointed elsewhere or stayed open. Letters, not ticket ids; no document values."

Every case below is told from the repository's notes and records, in generic words. Counts and dates are given only when the note holds them. Traces are SYNTHETIC. Where a case is a pattern recorded in the workflow rules rather than a single dated incident, it says so.

## How to read a case

| Line | Meaning |
|---|---|
| Report | What arrived |
| First look | The first artifact opened |
| Evidence | What it showed, in event and field names |
| Bucket and track | The outcome in the case tool's terms (page 6) |
| Rule | What the team now does |

## Case H: the wrong job id

- **Report:** A sender said a field on a request form was wrong and quoted a job id.
- **First look:** The trace for that id and the stored original (page 4, steps 3 and 5).
- **Evidence:** The trace existed, but the document stored for that id did not show the field the report described. The sender's own image, run repeatedly on the deployed build, was read correctly in all ten runs.
- **Bucket and track:** `not_reproducible`, with a retest requested; no change shipped.
- **Rule:** Check that the original shows the reported field before any analysis; ask for the file or a correct id.

## Case E: not reproducible on the current build

- **Report:** A field on a form was wrong in a reported job.
- **First look:** The deployed config and a rerun of the original on the current develop build.
- **Evidence:** The repeats returned the expected value; nothing on the current build matched the report. The field stayed LOW as before because the validator reads one character differently; the value itself was correct.
- **Bucket and track:** `not_reproducible`; no change shipped, a documented negative result.
- **Rule:** The proof is the repeat count on the deployed build, not an opinion. Close with our own job id.

## Case Q: the model switch that never ran

- **Report:** A model change for an ID-card flow (the PH eKYC Lambda stack) looked no better than the old one.
- **First look:** The deployed config version, read back correctly; two comparison arms run.
- **Evidence:** The arm-to-arm differences were as large as the differences between repeats of one arm (the repeat noise was about 80.1 to 80.2 percent overall accuracy on the same model). Provider events with `primary_model` in the logs never showed the new model. The configuration is read once per warm container: about six configuration loads in four hours, and the containers that served the whole candidate window had started before the new version existed.
- **Bucket and track:** `infra` (series reading: a process fault): the arm never ran the intended model.
- **Rule:** A deployed version proves nothing. Force cold starts, then run the model check (`ekyc_model_check.py`, verdict `MODEL_CONFIRMED`) before an arm counts. This stack has no job id in its DEV lines, so the trace tool does not apply.

## Case Y: the validator that returned nothing

- **Report:** A claims form came back with every validator value null, though the primary result looked normal.
- **First look:** `lane_validator_completed.field_count`, the `[LLM] reasoning usage` line and the stored `confidenceResults`.
- **Evidence (SYNTHETIC):**

```text
[LLM] reasoning usage - effort=low total_budget=8000 completion=8000 reasoning=8000 output=0 finish=length
[V3] job-0002[validator]/full: FAILED - RuntimeError (6.4s)
lane_validator_completed lane=primary field_count=0 retry_count=0
```

  The hidden reasoning of a reasoning-family model used the whole output budget, so no output remained. In the older code path the truncation was swallowed into an empty result. The fix attempts were revised, and the project note records the final fix status as unverified. On current develop the reasoning call raises on truncation and the per-segment catch turns it into a FAILED line, so the symptom is still reachable (page 5).
- **Bucket and track:** `config` (effort and budget) or `code` (swallowed failure); the note does not settle which, so the case is recorded with that caveat.
- **Rule:** Never read null validator values as a comparator problem before the TRUNCATED text in the FAILED line and the field counts are checked.

## Case AS: the schema showed the field, the data was null

- **Report:** The response schema showed a field, but its data was null.
- **First look:** In order: the job's log lines (did the step run), the stored result (which keys exist), the image build history (which branch was built).
- **Evidence:** The API release and the worker release are separate deployments, and nothing enforces the same image tag on both; feature branches can be built and deployed by hand. The working explanation was a skew between the two. The live pod image tag cannot be read from the sandbox, so the cause was inferred from the three artifacts, and the case says so.
- **Bucket and track:** `infra` (series reading); no change to the field.
- **Rule:** Check build skew before blaming code or config; state what could not be read.

## Case AU: a harness that fed a different image

- **Report:** A small mark on a form was read as null in an evaluation harness and correctly by production.
- **First look:** The `[Segmenter]` line in both traces.
- **Evidence (SYNTHETIC):**

```text
harness      [Segmenter] page=0 grid=2x3 -> 6 segments (page: 2480x3508, seg avg: 900x1300)
production   [Segmenter] page=0 grid=2x3 -> 6 segments (page: 1860x2631, seg avg: 700x1000)
```

  The ratio of the two page sizes is about 1.33. The harness wrapped images as 72-dpi PDF; production passes the raw uploaded bytes, which open at 96 dpi, so the harness rendered about 1.33 times larger. With raw bytes the mark was read correctly in repeated runs (the note records 3 of 3 against null 3 of 3).
- **Bucket and track:** Neither model nor config: a harness fault, fixed in the harness (original bytes, production page size).
- **Rule:** Compare the page size line before concluding anything about a model.

## Case AV: the timer that broke submit

- **Report:** Submits failed with HTTP 500 and no job was queued.
- **First look:** The submit path in the job store, where a latency timer had just been added.
- **Evidence:** The timer referenced a settings object the module had not imported; every submit raised a name error before a job existed. Instrumentation had been added without a test that exercised the real job store.
- **Bucket and track:** `code`, defect track; the note records a regression test that exercises the real job store.
- **Rule:** Observability code is production code and needs its own regression test.

## Case AO: the closed ticket that failed again

- **Report:** A ticket that had passed UAT failed again in repeated runs.
- **First look:** The parity proof matrix (page 6): code build, profile, feature configs, input hash, request shape and models called, T0 against T1.
- **Evidence:** Image, config and input all matched the earlier pass. The determinism row failed. Nothing in the matrix differed.
- **Bucket and track:** `unknown`, with the list of what was proven identical and what was not explained.
- **Rule:** An evidence-based "unknown" is a valid outcome; "not our change" needs a complete matrix and a provider or platform answer.

## Short cases

| Case | Told as | Story | What decided it |
|---|---|---|---|
| AW | A pattern recorded in the workflow rules | A sender crops a form and attaches the crop; the crop shows a clear value, the service received the full page | The stored original, compared with the copy by hash and dimensions |
| AX | A pattern recorded in the workflow rules | A report arrives after the job record expired; no documented retention period | A rerun of the sender's document through the UAT API and the new job id recorded |
| AY | A project note on a model change | A model whose name was not on the reasoning-prefix list took the non-reasoning path and ran at default effort, until the prefix was added with a unit test | `llm_call_completed.model_family` and a missing `reasoning_effort` |
| AN | A project note | A full test suite run with an exported cloud profile reached the real service and showed 69 failures only in that shell | The same suite with the profile unset; contamination, not a regression |

## What the eight have in common

| Pattern | Cases |
|---|---|
| The first theory was "the model" and the evidence pointed elsewhere or stayed open | Q, AU, AO |
| The input was not the one the service received | H, AU (and AW) |
| A silent path hid the cause | Y, AS, AV |
| The honest result was a no-ship record | H, E, AO |

## Case index

Every case letter used on pages 1 to 10. A letter always names the same story in every presentation of this series.

| Case | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label copied into a pin rule produced the very LOW it was measuring | 6 |
| D | A model limit on handwriting; the fix was abandoned by decision | 6 |
| E | Not reproducible on the current build; nothing shipped; a documented negative result | 4, 6, 8 |
| F | Contract track: the value was right, the consumer needed a list type; shaped at the API boundary | 6 |
| G | A crop band missed the table on one layout variant; a config-only fix | 6 |
| H | The reporter quoted a wrong job id; not reproduced; a retest was requested | 1, 6, 8, 10 |
| Q | A model switch never ran: config read once per warm container | 1, 6, 8 |
| X | Full-width against half-width characters fixed by a postprocess rule, not by wording | 6 |
| Y | The validator returned null for every field after reasoning output was truncated | 5, 6, 8 |
| AE | A crop ran and Lane B was null; the merge kept the wrong Lane A value, fixed in code | 6 |
| AN | A full test run with an exported cloud profile hit the real service | 8, 10 |
| AO | A closed ticket failed again with identical image, config and input; cause unknown | 2, 6, 8 |
| AS | API and worker builds differed; a field the schema showed was null | 2, 8 |
| AU | The evaluation harness rendered images 1.33 times larger than production | 5, 6, 7, 8 |
| AV | A latency timer without its import caused HTTP 500 at submit | 3, 8, 10 |
| AW | An edited screenshot misled analysis; the stored original decided | 8, 10 |
| AX | An expired job record; rerun on UAT with a new job id | 8, 10 |
| AY | A model outside the reasoning-prefix list ran at default effort | 7, 8 |

## Key takeaways

1. In every case the decisive artifact was one of the four first artifacts or a single trace field: the stored original, the config, the `[Segmenter]` line, the model name in the events.
2. "The model" was a tempting first theory in several cases (Q, AU, AO); the evidence moved the cause to the arm, the input or an open question.
3. Silent paths (swallowed failures, skewed builds, untested timers) need a named signal to look for; page 5 lists them.
4. A no-ship result with repeat counts and a job id is a finished triage, not a failed one.
5. Case letters are shared across the series: the same letter is the same story everywhere.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[9. Live Demo: The Trace Triage Demo Repo]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Latency and the Execution Contract]] | [[Home]] | Next: [[9. Live Demo: The Trace Triage Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Trace Triage Demo Repo

# 9. Live Demo: The Trace Triage Demo Repo

Navigation: Previous: [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and some invented logs. I will take one job id, rebuild its timeline from the events, ask the tool what the evidence supports, and watch it refuse to name a cause when it has only half the evidence. Then I will compare two latency runs and watch it refuse to print a difference when the setups differ. Nothing here is real data and every number is invented. The lesson is in the shape of each answer and in the exit code, not in the numbers."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every job id, value, timing and container name is invented; the event and field names mirror the service.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, and `python3 -B tools/capture_expected.py --check` printed PASS, so the shipped `EXPECTED_OUTPUT.md` equals what the commands print. The 110 tests passed (`Ran 110 tests ... OK`). Where this page trims an output, it says so with a "[... trimmed: N line(s) ...]" line; no number is changed. Nothing in the demo is a real log line, a real job id, a real stream or table name or a real document value. The case letters in this page are the ones of page 8; the stories behind them are not reproduced here. Layout and the mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from code that we read: the event names and their fields, the six trace markers, the text of the `[NOT FOUND]` line, the nearest-rank formula, the comparability rule, the documented limit defaults (5 requests in flight, 60 per minute, 3 attempts), the model-family prefix rule and the reasoning budgets, the list of `root_cause` values and tracks.
- **Series guidance**: the order of the triage of page 4 and the evidence each bucket needs on page 6.
- **Demo choice**: the log generator, every id, value and timing, the 14 detection rules and every threshold marked `[demo]` in `tools/detect.py` (for example a waiting share of 25 percent). They are labelled "SIMULATION" or "demo" in the tool output or in the code.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no cloud login, no packages). A seeded generator writes CloudWatch-style log events around the real JSON record shape for 12 injected situations. The tools then read those logs the way a triage does: filter by job id, rebuild the timeline, ask what the evidence supports, compare latency runs, write a masked report.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/gen_logs.py` | Seeded generator: one job simulated end to end (API submit, queue, worker, segmentation, four lanes, retries, validator look-ahead, confidence, review images, job-store write, client polls); 12 scenarios; 9 simulated latency runs | this page |
| `tools/logio.py` | Parse, sort by the millisecond timestamp, filter by job id as a text match (as the real tool does), count the dash records | [[3. What We Can See: Telemetry and Job Records]] |
| `tools/trace.py` | Timeline from completion events, stage, lane and model-call tables, failed segments, final status, stored-result counts, `--markers` (the six patterns of the real tool) | [[5. Reading a Trace: Timelines, Latency and Red Flags]] |
| `tools/detect.py` | 14 rules turn evidence into hypotheses with candidate `root_cause` values, "still needed" and "next checks"; never a verdict | [[6. Root-Cause Buckets and the Evidence Each Needs]] |
| `tools/latency.py` | Nearest-rank p95, stage tables, execution-contract tag, comparability verdict, two gates, the n < 20 warning | [[7. Latency and the Execution Contract]] |
| `tools/report.py` | Masked triage report: aliases for ids, counts only, a checklist of what was not done | [[4. The Triage Procedure from Job ID to Track]] |
| `tools/run_demo.py` | The single entry point: `scenarios`, `gen`, `trace`, `detect`, `report`, `latency`, `matrix`, `triage` | this page |
| `tools/check_parity.py` | Optional: compares the demo's tables with a real checkout by parsing its source, read-only | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| `tools/schema.py`, `tools/common.py`, `tools/sources.py`, `tools/capture_expected.py` | The event table, shared helpers, source choice, regeneration of `EXPECTED_OUTPUT.md` | [[Appendix D: Event and Field Catalogue]] |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
trace_triage_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 29 commands (1051 lines), with exit codes
  .gitignore                work/ and __pycache__/
  tools/
    run_demo.py             entry: scenarios | gen | trace | detect | report | latency | matrix | triage
    common.py  schema.py  logio.py  sources.py
    gen_logs.py             the seeded generator (12 scenarios, 9 simulated latency runs)
    trace.py  detect.py  latency.py  report.py
    check_parity.py         optional: demo tables against the REAL code, read-only
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        110 unittest tests
  work/                     created by `gen` when you do not pass --out (git-ignored)
```

```mermaid
flowchart LR
  G[gen_logs: 12 scenarios, seed 11] --> L[(events and job records)]
  L --> T[trace: timeline and tables]
  T --> D{detect: 14 rules}
  D -->|SUPPORTED| H[hypothesis + evidence + still needed]
  D -->|PARTIAL or none| N[not enough evidence: exit 3]
  T --> R[report: masked]
  H --> R
  L --> LT[latency: p95, contract, verdict]
```

The idea behind the design: the generator knows which situation it injected, the tools do not. A scenario is only "solved" when the tool reaches the right candidate from the logs alone, and a clean trace stays "not cleared".

## Setup (1 minute)

Open a wide terminal (200 columns or more; many lines in this page are long and wrap otherwise). From the `trace_triage_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Do not edit the demo folder. Every tool takes `--scenario NAME` (generated in memory with seed 11) or `--logs FOLDER` (a folder written by `gen`), so the same command works on both.

```
$ python3 -B tools/capture_expected.py --check
PASS
[exit 0]
```

Start the talk with the list of situations. The generator, not the tools, knows which one you are looking at.

```
$ python3 -B tools/run_demo.py scenarios
SCENARIOS
SIMULATION: ids, values and timings are invented; event and field names mirror the service
scenario                title                               what the generator injects                                                             a job id is reported
----------------------  ----------------------------------  -------------------------------------------------------------------------------------  --------------------
healthy                 A healthy job                       nothing; a reporter's complaint with no red flag in the logs                           yes
truncated_validator     Truncated validator output          reasoning validator runs out of output budget on every segment of the primary lane     yes
retry_storm             Retry storm                         rate-limit errors across several jobs in one window; two calls use all three attempts  yes
queue_backlog           Queue backlog                       jobs created faster than a single worker finishes them; pipeline time is normal        yes
build_skew              Build skew                          jobs before a deployment run an older build that lacks the lane events                 yes
silent_segment_failure  Silent segment failure              one segment of the primary lane fails with a non-retryable error; the job ends done    yes
cold_start_model_cache  Cold start and cached model config  containers keep the old model after a config switch (PH shape, no job id)              no
expired_logs            Expired logs                        the reported job id exists in no environment's logs                                    no
wrong_environment       Wrong environment                   the job exists in UAT only; the reporter named DEV                                     yes
wrong_job_id            Wrong job id                        the job exists but belongs to another form than the one described                      yes
high_semaphore_wait     High semaphore wait                 model calls queue on the per-process limits                                            yes
harness_pdf_wrap        Harness PDF wrap                    an evaluation harness renders the page 4/3 larger than production                      yes

simulated latency runs (python3 -B tools/run_demo.py latency runs): base5, cand5_same, cand5_conc4, base5_nocontract, cand5_otherset, base30, cand30_same, cand30_slow, cand30_retries
[exit 0]
```

## Moment 1: a healthy trace is rebuilt, and it is still not cleared (1 minute)

Events are written at completion with `duration_s`; there are no start events. The table subtracts the duration from the event time to rebuild each start. Look for four things: the dash records that carry no job id and are excluded; the validator look-ahead that ended before extraction and so cost no wall time; the lane table; and the stored result, which is a separate read because the final worker line is truncated in the log (page 3).

```
$ python3 -B tools/run_demo.py trace --scenario healthy --result
TRACE of one job, rebuilt from completion events
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   source: healthy
records for this job: 141 (sim-api-release 18, sim-worker-release 123); records with job_id '-': 2 (written before the id is bound; not attributable, excluded)
doc_type: sim_form_a   first record: 2000-01-01T00:01:30Z   span: 18.0 s
Events are written at COMPLETION with duration_s: start = end - duration_s. There are no start events. Times are seconds from the first record.

STAGES (reconstructed, sorted by start)
stage                                    start    end    dur  reading
---------------------------------------  -----  -----  -----  -------------------------------------------
queue wait (worker_started)               0.00   0.73   0.73  job created to worker pick-up
worker wall time (worker_completed)       0.73  17.26  16.53  overhead 0.21 s
validator look-ahead (feature_prefetch)   0.83  12.66  11.84  runs during extraction
pipeline (pipeline_completed)             0.83  17.15  16.32
feature: extraction                       0.84  14.10  13.26
segmentation pass: extraction:secondary   0.85  11.69  10.84  streaming: includes the segment model calls
segmentation pass: extraction:primary     0.85  14.09  13.24  streaming: includes the segment model calls
extraction lane: primary                  0.85  14.10  13.25  longest extraction lane
extraction lane: secondary                0.85  11.70  10.85
validator lane: primary                   0.85  12.66  11.81
validator lane: secondary                 0.85  11.34  10.49
segmentation pass: validator:primary      0.86  12.66  11.80  streaming: includes the segment model calls
segmentation pass: validator:secondary    0.86  11.34  10.48  streaming: includes the segment model calls
feature: confidence_validation           14.11  17.15   3.04
segmentation pass: review pass           16.59  17.14   0.55  streaming: includes the segment model calls
validator look-ahead ended 1.4 s before extraction: it ran in parallel and cost no extra wall time
no pdf_render_completed event: the extraction path renders pages inside the segmentation generator (by reading the code; that event comes from the whole-list path only)

LANES (the lane event carries retry_count, cumulative per lane)
lane                    dur  fields  segments  retry_count  status   failed segments (V3 lines)
--------------------  -----  ------  --------  -----------  -------  --------------------------
extraction:primary    13.25      48         6            0  success  -
extraction:secondary  10.85       3         1            0  success  -
validator:primary     11.81      48         -            0  success  -
validator:secondary   10.49       3         -            0  success  -
lane merge: Lane B delivered 3 non-null of 3 fields in its scope

MODEL CALLS by feature_role (llm_call_completed; duration_s covers the FINAL attempt only)
role                 family     ok  err  retry  delay  dur sum  sem max  rate max  rc max
-------------------  ---------  --  ---  -----  -----  -------  -------  --------  ------
primary              gemini      6    0      0    0.0     38.0     1.58      0.34       0
secondary            gemini      1    0      0    0.0     10.0     0.01      0.00       0
secondary_validator  reasoning   1    0      0    0.0      9.3     2.43      0.00       0
validator            reasoning   6    0      0    0.0     32.4     0.68      0.00       0
waiting share of summed call time (semaphore + rate limiter): 6%
err = failed attempts (status=error events); retry = llm_retry events; delay = sum of retry_delay_s; rc max = highest retry_count seen
note: retry_count on a call event is cumulative for that lane's service object, not 'this call retried n times'
[... trimmed: 20 line(s) ...]
FINAL STATUS (from events)
pipeline_completed: status=success failed_step_count=0   worker_failed events: 0   dynamodb_job_error events: 0   dynamodb_job_done events: 1
client polls (api_result_completed result_status): pending x3, completed
The final worker success line is truncated in the log, so the stored result is NOT in the trace.

STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)
status=done  fields=48  non_null=48  null=0  confidence HIGH=44 LOW=4  validator_value null=0  pipelineErrors=0
[exit 0]
```

Note on the model-calls table above: the demo labels the validator roles `validator` and `secondary_validator`; the service writes `primary_validator` and `secondary_validator`.

The detection step for the same job: no rule fires. The tool says so and refuses to turn it into an answer.

```
$ python3 -B tools/run_demo.py detect --scenario healthy
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

rules with no evidence for this job: 13 of 13

CONCLUSION: NO RED FLAGS in the logs. This does not clear the report: a wrong value with a clean trace needs the original, the config snapshot and a reproduction
[exit 0]
```

Point at the last line. A wrong value with a clean trace needs the original document, the config snapshot and a reproduction (pages 2 and 4). The demo cannot see those, so it says "NOT DONE" in the report and never "no problem".

## Moment 2: the truncated validator, where every segment failed and the lane says success (1 minute 30 seconds)

Pattern of Case Y on page 8, rebuilt with invented values. The trace, trimmed to the lines that matter:

```
$ python3 -B tools/run_demo.py trace --scenario truncated_validator --result
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   source: truncated_validator
records for this job: 144 (sim-api-release 21, sim-worker-release 123); records with job_id '-': 2 (written before the id is bound; not attributable, excluded)
doc_type: sim_form_a   first record: 2000-01-01T00:01:30Z   span: 23.0 s
[... trimmed: 20 line(s) ...]
validator look-ahead ended 3.0 s after extraction: it cost wall time
[... trimmed: 2 line(s) ...]
LANES (the lane event carries retry_count, cumulative per lane)
lane                    dur  fields  segments  retry_count  status   failed segments (V3 lines)
--------------------  -----  ------  --------  -----------  -------  -----------------------------
extraction:primary    13.25      48         6            0  success  -
extraction:secondary  10.85       3         1            0  success  -
validator:primary     16.27       0         -            0  success  r0c0,r0c1,r1c0,r1c1,r2c0,r2c1
validator:secondary    8.36       3         -            0  success  -
lane merge: Lane B delivered 3 non-null of 3 fields in its scope
[... trimmed: 12 line(s) ...]
SEGMENTS (the [V3] lines; a failed segment is caught, logged, and returns no fields)
role                  segments ok  failed  failed ids                     failure category (text withheld)
--------------------  -----------  ------  -----------------------------  --------------------------------
extraction                      6       0  -                              -
extraction_secondary            1       0  -                              -
validator                       0       6  r0c0,r0c1,r1c0,r1c1,r2c0,r2c1  truncated_output:6
validator_secondary             1       0  -                              -
reasoning usage lines: effort=low budget=8000 reasoning=1353 output=2082 finish=stop; effort=low budget=8000 reasoning=8000 output=0 finish=length
[... trimmed: 8 line(s) ...]
confidence: HIGH=3 LOW=45 total=48
[... trimmed: 7 line(s) ...]
STORED RESULT (job-table read, counts only; the real tool writes the full result outside git)
status=done  fields=48  non_null=48  null=0  confidence HIGH=3 LOW=45  validator_value null=45  pipelineErrors=0
[exit 0]
```

Read it in this order. The `validator:primary` lane has `fields 0` and `status success`; the six segment ids sit in the last column; the segment table names the category `truncated_output:6` and withholds the exception text; the reasoning usage line shows `reasoning=8000 output=0 finish=length`; confidence is HIGH=3, LOW=45; the stored result has `validator_value null=45`; and the job is `done` with `pipelineErrors=0`. Nothing in the job status reports any of it.

Now the hypotheses:

```
$ python3 -B tools/run_demo.py detect --scenario truncated_validator
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R03  SUPPORTED  the reasoning validator ran out of output budget, so its values are empty and confidence is LOW
    candidates (root_cause): config, code, model   track: accuracy or defect
    evidence:
      - 6 of 6 segments of 'validator' failed with a truncated-output error (the [V3] FAILED line)
      - [LLM] reasoning usage line: effort=low total_budget=8000 reasoning=8000 output=0 finish=length: hidden reasoning used the whole completion budget
      - lane_validator_completed (primary) field_count=0; the lane event ended with status=success although its segments failed
      - confidence: HIGH=3 LOW=45 of 48
      - stored result: validator_value is null for 45 of 48 fields; primary fields non-null: 48
      - pipeline_completed status=success failed_step_count=0: the job did not fail
    still needed before a bucket is written:
      - config: reproduces on the deployed config; crop and page size seen in the trace; a controlled A/B improves the field
      - code: the step ran and the result is wrong; a failing unit test on the base branch
      - not the comparator: a null validator value is the symptom, not the cause
    next checks:
      - read the deployed feature config (read-only snapshot): validator model and reasoning effort for this form
      - compare effort and budget with the number of fields in the validator call (low 8000, medium 20000, high 40000 completion tokens)
      - reproduce on the deployed config with the original bytes; an effort or model change is accuracy, a budget constant is code with a failing test

rules with no evidence for this job: 12 of 13

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
[exit 0]
```

Three candidates, not one: `config`, `code`, `model`. Each still needs its proof (reproduce on the deployed config, a failing unit test, a controlled A/B), and the tool lists "not the comparator" because a null validator value is the symptom of this failure, not its cause. The conclusion line says what to write in the case: the candidates as a hypothesis and "bucket not yet written".

## Moment 3: the silent segment failure and what the real tool counts (45 seconds)

One segment of the primary lane fails with a non-retryable error. The job ends `done` and eight fields are null. First, what the production trace tool would print for this job: six patterns and nothing else.

```
$ python3 -B tools/run_demo.py trace --scenario silent_segment_failure --markers
{
  "environment": "dev",
  "events": 141,
  "first_event_utc8": "2000-01-01T08:01:30+08:00",
  "markers": {
    "segmenter_page": {
      "count": 5,
      "first": "[Segmenter] page=0  grid=2x3  overlap=10%  \u2192 6 segments  (page:"
    },
    "lane_merge_completed": {
      "count": 2,
      "first": "lane_merge_completed"
    },
    "validation_complete": {
      "count": 1,
      "first": "Validation complete: HIGH=37 LOW=11 total=48"
    },
    "pipeline_completed": {
      "count": 1,
      "first": "Pipeline completed: job=sim-job-0002 elapsed=15.8s"
    },
    "extraction_secondary": {
      "count": 1,
      "first": "[extraction_secondary]/crop_b1: 3 fields in 11.1s"
    },
    "error": {
      "count": 1,
      "first": "ERROR"
    }
  }
}
[exit 0]
```

The generic `error` marker counts one match, the ERROR-level `[V3] ... FAILED` line, and prints only the word `ERROR`. It does not say which segment, what category, or that the job nevertheless ended `done`. Retries, waits and truncation are not counted by any of the six patterns. Now the same job through the detection rules:

```
$ python3 -B tools/run_demo.py detect --scenario silent_segment_failure
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R04  SUPPORTED  a segment failed, was swallowed, and the job ended done with empty fields
    candidates (root_cause): code, infra   track: defect or none
    evidence:
      - 'extraction': segment(s) r1c1 failed (bad_request x1); a failed segment returns no fields
      - llm_call_completed status=error for 'primary': BadRequestError x1
      - pipeline_completed status=success failed_step_count=0; api result statuses end with 'completed': the job does not report the failure
      - stored result: 8 of 48 fields are null (counts only)
      - lane field_count=48: this count depends on the profile (with contract-model normalisation it stays full, without it it drops); use it as a hint only, not as proof either way
    still needed before a bucket is written:
      - code: the step ran and the result is wrong; a failing unit test on the base branch
      - infra: a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix
[... trimmed: 7 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
[exit 0]
```

The lane `field_count=48` line is marked "a hint only": with contract-model normalisation the lane count stays full when a segment fails; without it the count drops. This is the "done with null fields" trap of page 5.

## Moment 4: a retry storm, and the case where the answer is "not enough evidence" (1 minute)

Ten jobs in one window, six with retries. Two hypotheses are supported and they are not exclusive.

```
$ python3 -B tools/run_demo.py detect --scenario retry_storm
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0005   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[1] R04  SUPPORTED  a segment failed, was swallowed, and the job ended done with empty fields
    candidates (root_cause): infra   track: none
[... trimmed: 15 line(s) ...]
[2] R05  SUPPORTED  retries across several jobs at once: a rate-limit or provider window, not the document
    candidates (root_cause): infra   track: none
    evidence:
      - 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      - retries fall between 153 s and 543 s from the first record of the file
      - 2 segment(s) used all 3 attempts and failed
      - this job: 9 retry events, retry_count max 4 (cumulative per lane)
[... trimmed: 8 line(s) ...]
rules with no evidence for this job: 11 of 13

CONCLUSION: 2 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
Record in the case: the candidates as a hypothesis, the evidence lines, and 'bucket not yet written' until the proof exists.
[exit 0]
```

Note `retry_count max 4 (cumulative per lane)`: the counter on the call event is cumulative for that lane's service object, not "this call retried four times". The window is a fact about ten documents; it says nothing about one document yet. Now ask about a job outside the window:

```
$ python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-0001
[... trimmed: 2 line(s) ...]
job: sim-job-0001   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R05  PARTIAL  retries across several jobs at once: a rate-limit or provider window, not the document
    candidates (root_cause): infra   track: none
    evidence:
      - 6 of 10 jobs in this file have llm_retry events (60%); 55 retry events: APITimeoutError x15, RateLimitError x40
      - retries fall between 153 s and 543 s from the first record of the file
      - 2 segment(s) used all 3 attempts and failed
      - this job: no retries
      - the window exists in this file, but this job has no retry: the window does not explain this job
[... trimmed: 8 line(s) ...]
rules with no evidence for this job: 12 of 13

CONCLUSION: NOT ENOUGH EVIDENCE: only PARTIAL hypotheses; no bucket
[exit 3]
```

Exit code 3 and the words NOT ENOUGH EVIDENCE. This is the moment to say: the same file, two different jobs, two different answers. A fleet pattern explains a job only if the job shows it.

## Moment 5: queueing is not model speed, twice (45 seconds)

Two latency complaints that look the same from outside. First the job that waited for a worker:

```
$ python3 -B tools/run_demo.py detect --scenario queue_backlog
[... trimmed: 2 line(s) ...]
job: sim-job-0008   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R06  SUPPORTED  the job waited for a worker: capacity, not the model
    candidates (root_cause): infra   track: none
    evidence:
      - queue_wait_s=41.6 against pipeline_s=18.9 for this job
      - fleet in this file: 10 jobs, median queue wait 29.6 s, max 54.7 s
      - 7 of 10 jobs waited longer than they ran
      - queue wait rises from job to job in 9 of 9 steps (by creation order)
[... trimmed: 3 line(s) ...]
    next checks:
      - ask the platform owner for worker count and queue depth in the window
      - confirm the pipeline time itself is normal (compare with other jobs)
      - do not tune prompts or models for a queueing symptom

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

`queue_wait_s=41.6` against `pipeline_s=18.9`: the job waited longer than it ran, and the pipeline time is normal. Capacity (worker count, broker depth) is platform telemetry, not an application event, so the tool asks the platform owner. The stage table over the ten jobs of the file confirms it, and carries the warning that p95 of ten documents is the maximum:

```
$ python3 -B tools/run_demo.py latency stages --scenario queue_backlog
[... trimmed: 2 line(s) ...]
execution contract: UNAVAILABLE (production logs carry no execution contract per job)
stage                                              n   mean  median    p90    p95    p99    max
-----------------------------------------------  ---  -----  ------  -----  -----  -----  -----
queue wait (worker_started.queue_wait_s)          10  28.14   27.69  48.69  54.74  54.74  54.74
API submit call                                   10   0.25    0.25   0.25   0.25   0.25   0.25
pipeline (pipeline_completed.duration_s)          10  17.89   18.08  18.86  19.29  19.29  19.29
[... trimmed: 9 line(s) ...]
WARNING n=10 < 20: ceil(0.95 * 10) - 1 = 9 is the last index, so p95 equals the maximum; directional only
[... trimmed: 1 line(s) ...]
[exit 0]
```

Then the job that is slow inside the process:

```
$ python3 -B tools/run_demo.py detect --scenario high_semaphore_wait
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R07  SUPPORTED  model calls queued on the per-process limits: the latency is queueing, not model speed
    candidates (root_cause): infra, config   track: none
    evidence:
      - waiting (semaphore + rate limiter) is 56% of the summed duration of 14 calls [demo threshold 25%]
      - semaphore wait total 105.7 s, largest 21.1 s; rate-limiter wait total 1.4 s
      - the code's documented defaults: 5 in-flight requests and 60 per minute per process, 4 segments at once per lane; deployed values can differ
[... trimmed: 2 line(s) ...]
    next checks:
      - read the deployed limits (environment variables of the worker release) before comparing latency
      - compare with a quiet period of the same form; provider time is about duration_s minus both waits (derived, not logged)
      - never compare this run with a run at another concurrency (page 7)

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

Waiting on the per-process semaphore and the rate limiter is 56 percent of the summed call time. The deployed limits can differ from the documented defaults, so the first next check is to read them. The threshold of 25 percent is a demo choice.

## Moment 6: build skew and a cached model config (45 seconds)

Build skew: eight jobs in one file fall into two shapes of events with one change point. The logs show the shape of the output, not the image that ran.

```
$ python3 -B tools/run_demo.py detect --scenario build_skew
[... trimmed: 2 line(s) ...]
job: sim-job-0003   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R08  SUPPORTED  jobs in one file were run by different builds (build skew or a deployment in the window)
    candidates (root_cause): infra   track: none
    evidence:
      - 8 jobs in this file fall into 2 shapes of events
      - shape 1: 4 jobs (no lane_* events; pipeline_completed has 16 fields)
      - shape 2: 4 jobs (with lane_* events; pipeline_completed has 22 fields)
      - pipeline_completed fields only in the newer shape: dual_lane_extraction_wall_s, secondary_confidence_compare_s, secondary_extraction_elapsed_s, secondary_retry_count, secondary_validator_elapsed_s, secondary_validator_retry_count
      - the shape changes 1 time(s) over the jobs in creation order: one change point
      - this job is in shape 1
[... trimmed: 3 line(s) ...]
    next checks:
      - list the image tags of the API and the worker release and the time each was deployed (no live pod access in the sandbox)
      - compare the change point with the deployment times; the stored result keys decide what the API can return
      - redeploying both releases from one image needs access and approval: ask, do not do

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The tool asks for image tags and deployment times and says "ask, do not do" for the redeploy. This is the shape of Case AS. Next the PH shape, where no job id exists in the lines (Case Q):

```
$ python3 -B tools/run_demo.py detect --scenario cold_start_model_cache
[... trimmed: 2 line(s) ...]
PH-shaped logs (no job id), environment dev, 41 events, expected model 'sim-model-new'
[... trimmed: 2 line(s) ...]
[1] R09  SUPPORTED  the expected model did not serve every request: config is read once per warm container
    candidates (root_cause): infra   track: none
    evidence:
      - verdict MIXED: primary_model events {'sim-model-new': 13, 'sim-model-old': 22} (expected 'sim-model-new')
      - 6 config-load lines for 6 containers that served events
      - 3 container(s) loaded a config without the expected model and still served 22 event(s): a1b2c3d4, b2c3d4e5, c3d4e5f6
      - 3 container(s) loaded a config that names the expected model
[... trimmed: 3 line(s) ...]
    next checks:
      - force cold starts or wait for them, then run the model check again until the verdict is MODEL_CONFIRMED
      - do not count an arm whose events never name the intended model: the outputs differ by noise only
      - record the container ids (8-character stream suffix) and first/last event times

CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The verdict `MIXED` is a port of the real model check: some containers loaded the old config and kept serving it. A deployed config version proves nothing about the model a container used.

## Moment 7: three lookup problems, none of them a cause (45 seconds)

Expired logs. The trace prints the real tool's `[NOT FOUND]` text and exits 2; the detection step searches every environment file and lists what could explain it:

```
$ python3 -B tools/run_demo.py trace --scenario expired_logs --result
[NOT FOUND] no events for sim-job-0003 in dev (try another environment: dev, uat or prod; DEV logs expire)
job record not found (records expire in DEV)
[exit 2]
```

```
$ python3 -B tools/run_demo.py detect --scenario expired_logs
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0003   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[NOT FOUND] no events for sim-job-0003 in dev (try another environment: dev, uat or prod; DEV logs expire)
searched dev, prod, uat: no record of this id in any of them
'dev' holds 2 other job id(s), so log shipping worked; the id is old, mistyped or from elsewhere
stored job record: job record not found (records expire in DEV)
possible explanations (none can be shown from here): logs expired (no documented period), job record expired, wrong id, another account or region
next: ask the reporter to copy the id from the response of the call and to name the environment and the time;
      if the document is still available, run it again on UAT and record the NEW job id as the evidence

CONCLUSION: NO TRACE: nothing to classify
[exit 3]
```

No retention period is documented for DEV or UAT logs or job records, so the list says "no documented period" and the next step is a rerun with a new job id (Case AX). A wrong environment is a different lookup problem:

```
$ python3 -B tools/run_demo.py detect --scenario wrong_environment
DETECT: hypotheses from the evidence in the logs (candidates, never verdicts)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
job: sim-job-0022   environment: dev   claim: doc_type=sim_form_a
Not visible to this tool: the stored original and its hash, the deployed config snapshot, the provider side.

[NOT FOUND] no events for sim-job-0022 in dev (try another environment: dev, uat or prod; DEV logs expire)
FOUND in 'uat' (144 records): the report named 'dev'; this is a lookup problem, not a cause
next: rerun the trace with --env uat; record the real environment in the case

CONCLUSION: NO TRACE in 'dev' but found in 'uat': a wrong environment is a lookup problem, not a cause; trace again there
[exit 3]
```

And a wrong job id can only be suspected from metadata (Case H):

```
$ python3 -B tools/run_demo.py detect --scenario wrong_job_id
[... trimmed: 2 line(s) ...]
job: sim-job-0002   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R02  SUPPORTED  the job id may belong to another document than the one reported
    candidates (root_cause): data_gt   track: none
    evidence:
      - logged doc_type is 'sim_form_b', the report describes 'sim_form_a'
      - the log cannot show the document itself, so this is a mismatch of metadata only
[... trimmed: 2 line(s) ...]
    next checks:
      - fetch the original from the original-document store by job id; hash it; check that it shows the reported field
      - ask the reporter for the file and for the id copied from the response of the call (not retyped)

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The log says the job was `sim_form_b`; the reporter described `sim_form_a`. The tool names `data_gt` as a candidate and states that only the stored original and its hash can confirm it.

## Moment 8: the harness wrap and the masked report (45 seconds)

A harness job and a production job on the same document. The `[Segmenter]` page size differs by 4/3, so the two runs did not see the same pixels (Case AU):

```
$ python3 -B tools/run_demo.py detect --scenario harness_pdf_wrap
[... trimmed: 2 line(s) ...]
job: sim-job-0031   environment: dev   claim: doc_type=sim_form_a
[... trimmed: 2 line(s) ...]
[1] R10  SUPPORTED  the two runs did not see the same pixels: an input-path difference, not (yet) a model difference
    candidates (root_cause): unknown   track: none
    evidence:
      - [Segmenter] page size: this job 1654x2339, the other job 2206x3119 (width ratio 1.334)
      - the ratio matches 96/72 = 1.333: consistent with a 72 dpi wrap of an image that production opens at 96 dpi
      - stored results: null fields 0 here, 1 in the other job (counts only)
[... trimmed: 2 line(s) ...]
    next checks:
      - rerun the harness with the original bytes at the production page size (page size in the [Segmenter] line is the check)
      - compare small-mark reads only after the page sizes match

[... trimmed: 2 line(s) ...]
CONCLUSION: 1 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
[... trimmed: 1 line(s) ...]
[exit 0]
```

The candidate is `unknown`, not `model`: until a production-faithful rerun exists, "model" is not supported. The ratio 1.334 matches 96/72 = 1.333. Finally the report that is safe to paste into a ticket:

```
$ python3 -B tools/run_demo.py report --scenario retry_storm
[... trimmed: 2 line(s) ...]
Privacy: no field value, no real id, no stream or table name. Counts, step names, failure categories and aliases only.

reported id: job-A   environment named: dev   symptom as reported: it failed again; slow; one region is empty

1. EVIDENCE CHECKLIST (the four first artifacts)
artifact                     state
---------------------------  ----------------------------------------------------------
job id recorded              yes
trace found                  yes
stored result (counts)       48 fields, 40 non-null, 8 null; confidence HIGH 40 / LOW 8
original fetched and hashed  NOT DONE (outside this tool)
deployed config snapshot     NOT DONE (outside this tool)

2. TRACE SUMMARY
  doc_type sim_form_a; queue wait 0.4 s; pipeline 28.8 s; worker 29.0 s
  lanes: extraction:primary 22.7 s, validator:primary 25.8 s, extraction:secondary 14.4 s, validator:secondary 21.5 s
  model calls: 13 ok, 10 failed attempts, 9 retries; waiting share of call time 3%
  segments failed (caught per segment): 1; pipeline status success, failed_step_count 0
  page size lines: 1654x2339, 2481x3508
[... trimmed: 20 line(s) ...]
4. CONCLUSION: 2 SUPPORTED hypothesis(es): they are not exclusive; a bucket is written only with its evidence
   case record: root_cause stays 'unknown' until the proof listed under 'still needed' exists

5. WHAT TO ASK THE REPORTER
  - the id copied from the response of the call, not retyped
  - the environment and the time of the call
  - the original file, not a screenshot, if they hold it
  - whether the same file fails again, and how often
[exit 0]
```

The report gives the job an alias (`job-A`), prints counts, step names and failure categories, and lists the two artifacts it could not touch. The "what to ask the reporter" block is the core of the reporter intake form (Appendix A). The trimmed lines are the hypotheses block of Moment 4 in report form.

## Moment 9: the p95 trap and the latency verdicts (1 minute 45 seconds)

With five documents the nearest-rank p95 is the maximum, so one swapped value halves it with no change in code:

```
$ python3 -B tools/run_demo.py latency p95 --values 18.2 19.5 21.0 22.4 41.0 --swap 41.0 22.9
NEAREST-RANK p95 (the repository's formula)
SIMULATION: ids, values and timings are invented; event and field names mirror the service
values as given (ILLUSTRATIVE seconds):
  sorted: 18.2, 19.5, 21, 22.4, 41
  n=5  ceil(0.95 * n)=5  index=4  p95=41  max=41  mean=24.4
  WARNING n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only

same documents, 41 replaced by 22.9 (no change in code):
  sorted: 18.2, 19.5, 21, 22.4, 22.9
  n=5  ceil(0.95 * n)=5  index=4  p95=22.9  max=22.9  mean=20.8
  WARNING n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
p95 moved from 41 to 22.9: a gate on this number is noise

which value is p95, by n:
  n  ceil(0.95 * n)  index  which value
---  --------------  -----  -------------------
  5               5      4  the largest
 10              10      9  the largest
 19              19     18  the largest
 20              19     18  1 below the largest
100              95     94  5 below the largest
[exit 0]
```

The values are ILLUSTRATIVE seconds. Now two runs of the same documents, different concurrency. The verdict comes first and no delta is printed:

```
$ python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
LATENCY COMPARISON
SIMULATION: ids, values and timings are invented; event and field names mirror the service
baseline : base5 (5 documents, concurrency 1); n=5; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand5_conc4 (4 documents at once: more queueing); n=5; contract: parallel=True, document_concurrency=4, request_timeout_s=300.0, max_retries=3; contract hash ab60626ca8d7

comparability (six identity items, then the scope check):
item                     result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  FAIL
identity_scope           PASS

per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run          n   mean  median    p95    max  docs with retry
-----------  -  -----  ------  -----  -----  ---------------
base5        5  17.72   17.55  19.12  19.12              0/5
cand5_conc4  5  23.49   23.42  24.47  24.47              0/5

VERDICT: NOT_COMPARABLE (execution_contract_hash mismatch). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.
The honest next step is to rerun the candidate under the baseline's setup in the same session; read this run as load evidence.
WARNING base5: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
WARNING cand5_conc4: n=5 < 20: ceil(0.95 * 5) - 1 = 4 is the last index, so p95 equals the maximum; directional only
[exit 3]
```

Exit code 3. If the execution contract was not recorded the answer is different: a missing value is never read as equal.

```
$ python3 -B tools/run_demo.py latency compare --base base5 --cand base5_nocontract
[... trimmed: 2 line(s) ...]
baseline : base5 (5 documents, concurrency 1); n=5; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: base5_nocontract (contract not recorded); n=5; contract: not recorded; contract hash none
comparability (six identity items, then the scope check):
item                     result
-----------------------  -----------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  UNAVAILABLE
identity_scope           PASS
[... trimmed: 7 line(s) ...]
VERDICT: UNAVAILABLE (execution_contract_hash unavailable). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.
[... trimmed: 2 line(s) ...]
[exit 3]
```

Same setup, 30 documents: a delta may be printed, with the contract beside it, and two gates are evaluated.

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_same
[... trimmed: 2 line(s) ...]
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_same (30 documents, a little slower); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
[... trimmed: 12 line(s) ...]
per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run           n   mean  median    p95    max  docs with retry
-----------  --  -----  ------  -----  -----  ---------------
base30       30  17.94   17.70  19.69  21.67             0/30
cand30_same  30  18.91   18.91  20.62  21.52             0/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 20.62 s (+5%); mean: 17.94 -> 18.91 s
gate p95 at most +25% against the baseline: PASS
gate retry rate (documents with a retry) at most 5%: PASS (0%)
[exit 0]
```

And when the setups are identical but the candidate is much slower, the gate fails and the exit code is 1:

```
$ python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_slow
[... trimmed: 2 line(s) ...]
baseline : base30 (30 documents, concurrency 1); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
candidate: cand30_slow (30 documents, much slower model); n=30; contract: parallel=True, document_concurrency=1, request_timeout_s=300.0, max_retries=3; contract hash da3cc1c52e1f
[... trimmed: 12 line(s) ...]
per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):
run           n   mean  median    p95    max  docs with retry
-----------  --  -----  ------  -----  -----  ---------------
base30       30  17.94   17.70  19.69  21.67             0/30
cand30_slow  30  30.20   30.44  32.22  32.57             0/30

VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.
p95: 19.69 -> 32.22 s (+64%); mean: 17.94 -> 30.20 s
gate p95 at most +25% against the baseline: FAIL
gate retry rate (documents with a retry) at most 5%: PASS (0%)
[exit 1]
```

Read the word `VERDICT: PASS` correctly: it is the comparability verdict (the setups are identical), not the gate. The gate lines come after it, and one of them says FAIL. The exit code (1) is the gate.

## Moment 10: is the demo's schema the real one? (optional, 15 seconds)

The demo can compare its own tables with a real checkout by parsing the service source with the standard `ast` module. It imports nothing and runs nothing.

```
$ python3 -B tools/check_parity.py
PARITY with the checkout
SIMULATION: ids, values and timings are invented; event and field names mirror the service
info: events emitted by the service that the demo does not generate (5): dynamodb_config_read, dynamodb_feature_config_read, object_download, object_upload, redis_connection_check
PASS
[exit 0]
```

PASS means the event names, components, stages and dimensions the demo generates exist in the service code, the reasoning prefixes and budgets match, and the six trace markers, the `root_cause` values and the tracks match the workspace code. The `info:` line lists five emitted events that the demo does not generate. With no checkout the tool says so and exits 2 (see Appendix C).

## The three-command version (core path, 3 minutes)

If you have only three minutes, run these three and say one sentence each.

```
python3 -B tools/run_demo.py detect --scenario truncated_validator
python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-0001
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
```

| Command | One sentence | Exit |
|---|---|---|
| `detect ... truncated_validator` | "The job is done, the lane says success, and the tool still finds six failed segments and three candidates, with the proof each one needs." | 0 |
| `detect ... retry_storm --job sim-job-0001` | "A fleet pattern does not explain a job that shows none of it: not enough evidence." | 3 |
| `latency compare ... cand5_conc4` | "A different setup gets a verdict, not a number." | 3 |

## How to run it live in 10 minutes

The times are guidance for the presenter, not a measurement.

| Minutes | What | Command (from the demo folder) |
|---|---|---|
| 0:00 | Setup done before the talk; show the list of situations | `run_demo.py scenarios` |
| 0:30 | Moment 1: healthy, still not cleared | `trace --scenario healthy --result`, `detect --scenario healthy` |
| 1:30 | Moment 2: truncated validator | `trace ... truncated_validator --result`, `detect ...` |
| 3:00 | Moment 3: silent segment failure | `trace ... --markers`, `detect ...` |
| 3:45 | Moment 4: retry storm, not enough evidence | `detect --scenario retry_storm`, `--job sim-job-0001` |
| 4:45 | Moment 5: queue and semaphore | `detect --scenario queue_backlog`, `high_semaphore_wait` |
| 5:30 | Moment 6: build skew, cached model | `detect ... build_skew`, `cold_start_model_cache` |
| 6:15 | Moment 7: three lookup problems | `trace ... expired_logs --result`, `detect ... wrong_environment` |
| 7:00 | Moment 8: harness wrap, masked report | `detect ... harness_pdf_wrap`, `report --scenario retry_storm` |
| 7:45 | Moment 9: p95 trap, verdicts | `latency p95 ...`, `latency compare ...` (three pairs) |
| 9:30 | Wrap-up: what the demo does not model | none |

If you run late, drop Moments 5 to 7 and keep the three-command version.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers or ids differ from this page | Someone edited a tool, or the Python minor version differs (tested on 3.12 only) | Run `python3 -B tools/capture_expected.py --check`; use `EXPECTED_OUTPUT.md` as the reference |
| `capture_expected.py --check` prints FAIL and exits 1 | The shipped `EXPECTED_OUTPUT.md` differs from what the commands print now | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` |
| `error: unknown scenario ...` and exit code 2 | A mistyped scenario or run name; the message lists the valid choices | Read the message; exit code 2 means usage or "not found", never a verdict |
| `detect` exits 3 and looks like a failure | It is the lesson: 3 means inconclusive (no trace, or only PARTIAL evidence) | Run `echo $?` and say what the code means |
| `latency compare` exits 1 although the line says `VERDICT: PASS` | `PASS` is the comparability verdict; a gate line below it says FAIL | Read the two gate lines; exit 1 is the gate |
| `run_demo.py matrix --help` or `scenarios --help` prints the table instead of help | These two subcommands take no options and ignore `--help` | Ignore it; the table is what the command is for |
| `check_parity.py` prints "no service checkout" and exits 2 | The real service folder is not where the demo expects it (the workspace root is found three levels above the demo folder) | Skip it on stage; it is optional; pass `--workspace <root>` if you have the checkout |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show how the tools read a trace, not how our services behave. Page 8 has the cases." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| Real CloudWatch, S3, the job table or any cloud call | The demo reads local files. Access, SSO expiry, search windows and retention are not exercised | [[3. What We Can See: Telemetry and Job Records]] |
| The original document, its hash and the config snapshot | Two of the four first artifacts are always "NOT DONE" in the report; no hypothesis can reach a bucket without them | [[2. Core Idea: Evidence Before Theory]] |
| The provider side (route, proxy queueing, status detail) | The logs show only the error class name; the demo cannot tell a provider window from a local problem | [[6. Root-Cause Buckets and the Evidence Each Needs]] |
| The real PH log layout | The code that emits provider events was not located; the PH shape in the demo is a guess built from the two markers the real check reads | [[Appendix H: Demo Repo Location and Mapping to Production]] |
| Exception text | A real error text can echo input; the demo reduces each failure to a category and never prints a text | [[Appendix G: Common Mistakes]] |
| Real thresholds | Every threshold marked `[demo]` (waiting share, jobs per storm, jobs per build shape) is the demo's choice; the repository documents none of them | [[Appendix E: Triage Decision Rules]] |
| Events not generated | Object-store events, config-read events and the broker check are emitted by the service but not generated; the classification task and the Celery retry of a whole task are not simulated | [[Appendix D: Event and Field Catalogue]] |
| Real production latency | `latency.total` in a run is `pipeline_completed.duration_s` per document, a simplification; the caller's own wait is not logged | [[7. Latency and the Execution Contract]] |
| Approval | A SUPPORTED hypothesis is a reading order for the evidence. A PASS verdict is not a release decision | [[Appendix E: Triage Decision Rules]] |
| Real documents and real forms | Every value is a placeholder: **SIMULATION** | [[8. Case Studies: Incidents and What the Evidence Showed]] |

## Where "SIMULATION" appears

The tools print the label themselves, so a screenshot is never mistaken for a measurement.

| Where | The label |
|---|---|
| Every tool, second line | "SIMULATION: ids, values and timings are invented; event and field names mirror the service" |
| `latency p95` | "values as given (ILLUSTRATIVE seconds)" |
| `latency stages --scenario` | "execution contract: UNAVAILABLE (production logs carry no execution contract per job)" |
| `check_parity.py` | The same notice, then PASS or the differences |
| `EXPECTED_OUTPUT.md` | Intro line: all data is synthetic |
| Job ids | Always `sim-job-NNNN`; report aliases are `job-A` |

## Key takeaways

1. One folder, one entry point, invented data: every claim of pages 3 to 7 is a command you can run, and the exit code is part of the answer (0 supported or clean, 1 a gate failed, 2 usage or not found, 3 inconclusive or not comparable).
2. A trace is rebuilt from completion events; a failed segment, a swallowed error and a lane that says success are visible only when the tables are read, and the job status never shows them.
3. The detection step returns candidates with the proof each still needs; "not enough evidence" and "no red flags, not cleared" are valid answers.
4. A fleet pattern (retries, queueing, build skew) explains a job only if the job itself shows it; lookup problems (expired logs, wrong environment, wrong id) are not causes.
5. A latency delta needs an identical contract and identity; a different or missing contract gets a verdict, not a number, and with five documents p95 is the maximum.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Trace Triage Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our tooling to start. You need seven habits and one page of notes per report. Tomorrow morning, when the next report arrives, do these things in this order. The tools in this series make the habits faster; they do not make them possible. I will also tell you what this approach is not, and when it is more than you need."

## The seven rules

| # | Rule | What it costs | What it prevents |
|---|---|---|---|
| 1 | Ask for the job id, the environment and the time of the call, copied from the response | One message | Hours lost on a wrong id or the wrong environment (Case H) |
| 2 | Write the id and the environment into the case note at once | One line | Expiry: DEV and UAT records expire, with no documented period (Case AX) |
| 3 | Save the trace of that job the same day, in every environment where it might live | A filter on the job id | A false "not found"; a theory built on nothing |
| 4 | Fetch the stored original, record its hash and size, and compare with the reporter's copy | A download and a hash | Analysis of an edited screenshot (Case AW) |
| 5 | Snapshot the deployed config before anything changes | One read-only copy | "It worked yesterday" with nothing to compare |
| 6 | Write the bucket and the track only with the evidence next to it, or write "unknown" with what was checked | A table row | Fixes for what was not broken (page 6) |
| 7 | Reproduce on the deployed config with the original bytes before changing anything; for a defect, write a failing test first | Repeats | A shipped fix that never saw the failure |

If your service has no job id in every log line, rule 3 becomes your first engineering task: inject the id into every record once, at request start and at worker start.

## The one-page note

Copy this into any ticket or document. Keep values out of it: field names, counts, hashes and ids only.

```text
Report:        <date, who, which field, what was expected (name, not value)>
Environment:   <dev | uat | prod>, job id <id>, time of call <time>
Trace saved:   <yes/no, where, events found, retries, waits, failed segments>
Original:      <file name, size, SHA-256, matches reporter's copy yes/no>
Config:        <snapshot taken yes/no, which build>
Bucket/track:  <bucket, track, or "unknown" and what was checked>
Repro:         <N of N repeats on the deployed config, or the failing test>
Decision:      <who, when, what; no-ship counts as a decision>
```

Appendix A holds the longer templates.

## A first week

| Day | Do |
|---|---|
| 1 | Start the one-page note for every report; add the job id question to the first reply |
| 2 | Agree where traces and originals are stored, and who may read them |
| 3 | Pick one recent report and rebuild its timeline from the logs using page 5 |
| 4 | Agree the first-hour targets as a team (page 4 shows ILLUSTRATIVE ones; none is documented in the repository) |
| 5 | Review three notes: is every bucket backed by evidence, and is every "unknown" explained? |

## Two checks that cost almost nothing

- Add one regression test for every observability change that touches a request path (Case AV: a latency timer without its import returned HTTP 500 at submit).
- Run the test suite in a shell without a cloud profile exported (Case AN: with a profile exported, the suite reached the real service).

## What this approach is not

| It is not | Because |
|---|---|
| A guarantee of a fast answer | No time-box is documented; "in minutes" is an aspiration. It guarantees the same first hour every time |
| A monitoring or alerting system | It starts from a report with a job id; it does not detect incidents |
| A replacement for platform telemetry | Broker, cluster and autoscaling metrics are not application events |
| A way to read document values | By design the logs hold none; the stored result does, and its values stay out of notes and tickets |
| A statistical latency method | A p95 from five documents is the maximum; use it as a screen |
| An approval | A trace, a smoke or one repeat is not a DEV, UAT or production approval |
| A reason to blame a model or a provider | Wording follows the evidence: "not caused by a change in our code or configuration", nothing stronger |

## When this is overkill

- A single developer who owns the service and the document, and can read the log in one sitting; a short note is enough.
- A reproducible local bug with a failing test; the trace and the original add nothing to it.
- A prototype with no deployed environment, no reporters and no expiring evidence.
- A one-off question ("how long did this run take?") that is answered by one event.

Even then, keep rules 2 and 4: the id in the note and the original with its hash cost a minute and are the two things that cannot be recovered later.

## Key takeaways

1. Seven rules, one page of notes: job id, environment, trace, original with hash, config snapshot, bucket with evidence, reproduction.
2. The order is the method; the tooling only speeds it up.
3. "Unknown" with a list of what was checked beats a guess.
4. This is a triage method, not monitoring, not an approval and not a time guarantee.
5. If it is overkill for your case, keep the job id and the original's hash; they cannot be rebuilt afterwards.

---

Related: [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix A: Templates]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[9. Live Demo: The Trace Triage Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write the first message to a reporter, keep a triage log, check that the four first artifacts exist, write down a root-cause claim, compare two latency numbers, close a report as not reproducible or write a triage report. Fill every `<placeholder>`. Never invent a value: a count that a script printed is marked `[MEASURED]`, a rule that comes from the BU Bugfix agent, the shared instructions or a scenario template is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a statement we could not verify is `[HYPOTHESIS]`, and an invented example is `[ILLUSTRATIVE]`. All seven templates are guidance of this series, except where a line carries the repository tag: the repository has its own case record, hand-off note and scenario templates in the project's case templates folder, and these templates are built to sit beside them, not to replace them. Never put document values, job ids, ticket ids, account ids, log group, table or bucket names, or host names into a filled template that leaves your machine. Counts, hashes, field names, event names and aliases such as `job-A` are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count, a size or a hash that a script or a tool printed, copied with the command that printed it | The person who ran the command |
| `[REPOSITORY RULE]` | A rule written in the agent file, the shared instructions or a scenario template; copy it, do not edit it | Copy from [[Appendix E: Triage Decision Rules]] |
| `[GUIDANCE]` | Our advice in this series; a team may change it | The owner of the report |
| `[HYPOTHESIS]` | A statement we did not verify, with the check that would settle it | Leave the marker until the check is done |
| `[ILLUSTRATIVE]` | An invented value that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one report: the reporter intake form (1) is sent first, the triage log (2) is opened when the first reply arrives, the evidence checklist (3) is worked through before any classification, the root-cause note (4) is written when a bucket is proposed, the latency comparison record (5) is used only if the report is about speed, the non-reproduction note (6) closes a report that does not reproduce, and the triage report skeleton (7) is the one document an auditor or a director reads.

Keep filled templates next to the case record, which is local and git-ignored. Do not paste them into a shared prompt or a public page.

## 1. Reporter intake form

What BU sends with a report. It is a message, not a ticket field: short enough to answer in one reply. `[GUIDANCE]` (page 4 lists the same six questions). Send it as the first reply whenever one of these items is missing.

```markdown
Subject: Report intake for <short description, no values>

Please answer each line. If you do not know, write "unknown"; do not guess.

1. Job id: <copied from the response of the call, not retyped>
   (In the response of the submit call the id is the "uuid" inside "data". If you have
   several jobs, list each with a short label: <label>: <id>)
2. Environment: dev | uat | prod | unknown
3. Time of the call, with the time zone: <date, time, zone>
4. Document type you sent (the documentType value): <text>
5. What the API answered when you asked for the result: pending | completed | error | "job not found" | not asked
6. Which field looks wrong: <field name only>
7. What you expected: <sent through the private channel agreed with the engineer, not in this thread>
8. The original file, as you sent it: <attached | cannot attach, only a screenshot>
   Please do not crop, resize or re-save it. If you only have a screenshot, say so.
9. Does the same file fail again? yes | no | not tried     How often: <n of m>
10. One document or many? <one | several | a whole batch>
11. Has anything changed on your side since the last good run (file source, scanner, channel, country, document type)? yes | no | unknown. If yes: <what>
12. Is something waiting for this answer? <what and by when, or "no">
```

Reply when the job id is missing `[GUIDANCE]`:

```markdown
Thank you. We cannot start without the job id of the call that gave the wrong result.
Please copy it from the response of that call, and tell us the environment and the time.
If you no longer have it, please send the original file and tell us when you sent it:
we will run it again and use the new job. A screenshot alone is not enough, because the
service may have received a different image.
```

Notes:
- Line 7 exists because values do not belong in the thread; the engineer opens a private record.
- Line 8 exists because the stored original, not the reporter's copy, is the input (Case AW).
- Lines 1 to 3 are the three that decide whether a trace can be found (Cases H, AX).
- The form asks for no screenshot of the result; a screenshot carries values.

## 2. Triage log

One per report, started when the first reply arrives, kept in the case's evidence or hand-off note. It answers "what did we do, in which order, and what came out" without any value. `[GUIDANCE]`

```markdown
# Triage log: <case label>, <form or area>

Opened by: <name>     Opened: <date, time, zone>     Environment: <dev | uat | prod | unknown>
Job id(s) in the case record: yes | no     Reporter's copy kept as <file name>_bu_copy: yes | no | none

| Time (zone) | Action | Command or source | Result (counts, names, hashes only) | Artifact (file name) | Next |
|---|---|---|---|---|---|
| <t> | Job id and environment recorded | case record | <environment> | | trace |
| <t> | Trace saved | `trace_job.py --env <e> --job <id> --ticket <T> --result [--label <l>]` | events <n> [MEASURED]; markers: segmenter page <n>, merge <n>, validation <n>, pipeline <n>, secondary <n>, errors <n>; fields <n>, non-null <n> | <events file> | original |
| <t> | Trace not found | the same | exit code 2, "[NOT FOUND]" | | other environment |
| <t> | Original fetched | read-only list and copy | file <name>, size <n> bytes, SHA-256 <hash>, extension <ext> | <file in the data folder> | compare |
| <t> | Compared with the reporter's copy | hash and dimensions | same, or different: <size, dimensions, re-encoded?> | | classify |
| <t> | Config snapshot | `config_snapshot.py backup --env <e> --ticket <T> --filter <country>#<form> --label before` | items <n> per table [MEASURED] | <backup folder> | classify |
| <t> | Trace read | the events file | page size <w>x<h>, crops <n>, retries <n>, waits <values in s>, failed segments <n> | | bucket |
| <t> | Reproduced | <how> | <n> of <n> repeats [MEASURED] | <file> | |
| <t> | Bucket and track | `case.py update <T> --root-cause <b> --track <t>` | <bucket>, <track> | | decision |

## Questions sent to the reporter
| Time | Question (no values) | Answer received |
|---|---|---|
| <t> | <question> | <yes/no, when> |

## Open items
- <what is missing, who owns it>
```

Notes:
- One row per action, in time order, with the zone written. The object time and the job time are different clocks `[REPOSITORY RULE]` (parity proof template).
- Use `--label` per job when a ticket has several jobs, or the second events file overwrites the first `[REPOSITORY RULE]`.
- "Trace not found" is a row, not a conclusion: try the other environments before writing anything about expiry.

## 3. Evidence checklist

Work through it before any bucket is written. Every line is a read-only step except the last block. `[GUIDANCE]` built on the four first artifacts (page 2) and the Phase 0 steps `[REPOSITORY RULE]`.

```markdown
# Evidence checklist: <case label>

## The four first artifacts
- [ ] 1 Trace of one job id saved: <events file>, events <n>, environment <e>, saved on <date> (the day the report arrived: yes | no)
- [ ] 2 Original saved and hashed: <file>, size <n>, SHA-256 <hash>, extension <ext>
      matches the reporter's copy by hash: yes | no | no copy;  by dimensions: yes | no | no copy
      shows the reported field: yes | no | not checked
- [ ] 3 Deployed config snapshot: <folder>, items <n> per table, build compared: <commit or image tag> | not known
- [ ] 4 Stored result read: counts only, fields <n>, non-null <n>, HIGH <n>, LOW <n>, step errors present: yes | no

## Read the trace (tick when read, write the count)
- [ ] Environment and features: <environment>, <features>, channel <c>, profile ids <ids>
- [ ] Queue wait: <seconds>     Worker wall time: <seconds>     Pipeline time: <seconds>
- [ ] Segmenter page size: <w>x<h> (expected <w>x<h>)     Fallback or dpi-halving line present: yes | no
- [ ] Segments failed (`[V3] ... FAILED` lines): <n>     Model-call events with status error: <n>
- [ ] Retry events: <n>     Largest semaphore wait: <seconds>     Largest rate-limit wait: <seconds>
- [ ] Merge: scoped fields <n>, delivered by Lane B <n>
- [ ] Validator: lane field count <n>, expected about <n>; truncation text seen: yes | no
- [ ] Review images: expected <n>, made <n>
- [ ] Pipeline completed with failed steps: <n>
- [ ] Worker retry number above 0, recovery lines, or a stale result status: yes | no

## Not done (write why)
- [ ] <artifact or step> not done because <reason>

## Writes (none are part of triage)
- [ ] No push, deploy, database write, ticket comment, status change or mail was made during this triage
```

Notes:
- An unticked line is an honest answer; a missing line is not.
- A segment can fail while the job ends `done` with null fields; the lane field count is only a hint, because it stays full when contract-model normalisation is on (page 5).
- The stored result holds values: the checklist records counts, never the file.

## 4. Root-cause note

One per claim. A bucket is a claim; this is where it meets its evidence. `[GUIDANCE]` with the lists `[REPOSITORY RULE]` (`root_cause`: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`; `track`: `accuracy`, `contract`, `defect`).

```markdown
# Root-cause note: <case label>

Written by: <name>     Date: <date>     Status: HYPOTHESIS | SUPPORTED | PROVEN | UNKNOWN

## Claim
- Bucket: <one of the ten values>     Track: <accuracy | contract | defect | none (model or infra: hand off)>
- One sentence, no values: <where the cause lives>

## Evidence for (artifact and what it shows, counts only)
1. <artifact: what it shows>
2. <artifact: what it shows>

## Evidence against, and what else it could be
| Alternative bucket | Why it is not ruled out or is ruled out | Evidence |
|---|---|---|
| <bucket> | <reason> | <artifact> |

## Proof still needed before the label is final
- <for config, prompt, crop_region: a controlled A/B on a frozen set>
- <for postprocess: raw lane output right, a deterministic rule fixes every document checked>
- <for code: a failing unit test on the base branch>
- <for data_gt: the original differs, does not show the field, or the ground truth is wrong>
- <for model or infra: identical inputs on the deployed build and on a pinned local run, or the proof matrix>
- <for not_reproducible: N of N repeats on the deployed build and our own job id>

## Reproduction
- Original bytes at the production page size on the deployed config: <n> of <n> repeats show the reported value [MEASURED]
- Failing unit test (defect only): <test name>

## Not checked
- <list>

## Decision (the user decides consumer- or BU-facing choices)
- <decision, who, when, decided_by user | default>
```

Notes:
- If no bucket survives, write `unknown` and the full "Not checked" list; that is a valid outcome (Case AO).
- A contract problem is root cause `code` with track `contract`; there is no contract bucket (page 6).
- Wording: never write "the model is wrong" or "the provider is at fault" unless confirmed `[REPOSITORY RULE]`.

## 5. Latency comparison record

Use it before any sentence that compares two durations. `[GUIDANCE]`; the identity items and the verdict words come from the workbench's comparability check `[REPOSITORY RULE]` (page 7).

```markdown
# Latency comparison: <label>

Prepared by: <name>     Date: <date>     Question: <what is claimed, e.g. "candidate is faster">

## Identity (six items, from both runs)
| Item | Baseline | Candidate | Equal? |
|---|---|---|---|
| Form | <name> | <name> | yes, no or missing |
| Dataset release | <id> | <id> | |
| Evaluation hash | <hash> | <hash> | |
| Document-set hash | <hash> | <hash> | |
| Field-policy hash | <hash> | <hash> | |
| Execution-contract hash | <hash> | <hash> | |

## Execution contract (write every value; a missing value is "missing", never "equal")
| Setting | Baseline | Candidate |
|---|---|---|
| Documents in flight (document concurrency) | <n> | <n> |
| Primary and validator parallelism | <value> | <value> |
| Request timeout, seconds | <n> | <n> |
| Maximum retries | <n> | <n> |
| Provider route | <value> | <value> |
| Reasoning effort | <value> | <value> |
| Image detail, temperature | <value> | <value> |
| Same session, interleaved | yes or no | yes or no |

## Numbers
| | Baseline | Candidate |
|---|---|---|
| Documents timed (n) | <n> | <n> |
| Mean seconds (`latency.total.mean_s`) | <s> | <s> |
| p95 seconds, nearest rank (`latency.total.p95_s`) | <s> | <s> |
| Retried documents and retry total | <n>, <n> | <n>, <n> |
| Failed documents | <n> | <n> |

Warning if n is below 20: the p95 is the maximum or close to it. With n = 5 it is the maximum.

## Verdict
- PASS | NOT_COMPARABLE (differing item: <item>) | UNAVAILABLE (missing: <item>)
- Delta (only for PASS): <percent> against the gate of +25 percent on p95 and 5 percent retry rate
- What may be written: <delta with the contract beside it | "not comparable" and the differing item | "cannot compare: the contract was not recorded">
- Load evidence only (concurrency above one): yes | no
- Local or production: <a local number is a local number>

## Next step
- <rerun at equal concurrency in the same session | record the contract | accept as load evidence>
```

Notes:
- The gates and the n = 5 trap are explained on page 7; the repository documents the p95 and retry gates in the workspace gate text.
- A production latency from events is per stage; the time the caller waited is not logged by the service.

## 6. Non-reproduction note

Closes a report that does not reproduce. The proof is the count, not the opinion. `[REPOSITORY RULE]` for the repeats, the build and our own job id (scenario template for a not-reproducible case); the layout is `[GUIDANCE]`.

```markdown
# Non-reproduction note: <case label>

Written by: <name>     Date: <date, zone>     Environment: <dev | uat | prod>

## What was reported
- Field: <name>     Expected: <kept in the private record>     Original job: found | not found | expired

## What was run
- Input: the stored original, bytes unchanged, SHA-256 <hash>, matches the reporter's copy: yes | no | no copy
- Build and config: <commit or image tag>, config snapshot <folder>, compared with the earlier pass: identical | different: <what>
- Page size in the trace: <w>x<h>
- Repeats: <n> of <n> return the expected value [MEASURED]. Counts: exact <n>, wrong <n>, blank <n>, HIGH <n>, LOW <n>
- Our own job id on the UAT API: <id> (private record only)

## The proof matrix (only if an earlier pass exists)
| # | Dimension | Earlier pass | Now | Identical? |
|---|---|---|---|---|
| 1 | Code build | | | |
| 2 | Bundled profile | | | |
| 3 | Feature configs | | | |
| 4 | App config | | | |
| 5 | Input document | | | |
| 6 | Request shape | | | |
| 7 | Models actually called | | | |
| 8 | Execution health | | | |
| 9 | Determinism: UAT repeats <n>, pinned local runs <n> | | | |
| 10 | Provider or platform | <answer, link or ticket, or "not answered"> | | |

Verdict row (Appendix E): <row> => bucket <not_reproducible | infra | model | config or code | data_gt>

## What this does and does not say
- Says: <what was compared and the result>
- Does not say: <what was not checked, what is outside our controlled inputs>
- Wording used: "not caused by a change in our code or configuration" | "cannot reproduce on <build>: n of n". Not used: "the model is wrong", "the provider is at fault".

## If it may come back
- <flaky behaviour: say so, keep the fingerprint of this pass: build, config backup names, input hash, our job id, repeat counts, date>

## Open items
- <asked of the platform or provider side, reporter retest requested, etc.>
```

Notes:
- The minimums for the determinism row are at least 10 UAT repeats and at least 5 pinned local runs `[REPOSITORY RULE]`; for a plain not-reproducible report the scenario template gives 5 of 5 or 10 of 10 as examples.
- Taking the fingerprint at every UAT pass is what makes the matrix possible later; without it the claim is weaker and the note says so.
- No push, restore or deploy during the proof: it destroys the evidence `[REPOSITORY RULE]`.

## 7. Triage report skeleton

The one document an auditor or a director reads. It holds no value, no real id and no real log line. Use aliases (`job-A`). The demo's masked report prints the same shape (page 9). `[GUIDANCE]`

```markdown
# Triage report: <alias of the case>

Date: <date>     Written by: <name>     Status: DRAFT | FINAL
One-line answer: <bucket and track, or "unknown", or "not reproducible", or "waiting for the reporter">

## 1. The report
- Reported: <date, who by role, field name, what was expected (named, not valued)>
- Environment: <e>     Aliases: job-A (<label>), job-B (<label>)

## 2. The four first artifacts
| Artifact | Done (yes or no) | Where (file name) | Counts or hash |
|---|---|---|---|
| Trace | <yes or no> | <events file> | events <n> |
| Original with hash | <yes or no> | <file> | SHA-256 <hash>, size <n> |
| Deployed config snapshot | <yes or no> | <folder> | items <n> |
| Stored result | <yes or no> | <scratch file name, not attached> | fields <n>, non-null <n> |

## 3. What the trace showed (counts and names)
| Question | Answer |
|---|---|
| Did the job run, and where? | <yes, environment> |
| Queue wait, worker time, pipeline time | <s>, <s>, <s> |
| Page size against expected | <w>x<h> against <w>x<h> |
| Failed segments, model-call errors, retries | <n>, <n>, <n> |
| Merge: scoped, delivered | <n>, <n> |
| HIGH and LOW totals | <n>, <n> |
| Anything that fired outside the normal pattern | <event names or "none"> |

## 4. Hypotheses and their evidence
| Hypothesis | Bucket if true | Evidence | Still needed |
|---|---|---|---|
| <statement> | <bucket> | <artifact: count> | <proof> |

## 5. Conclusion
- Bucket: <b>     Track: <t>     Confidence in the label: HYPOTHESIS | SUPPORTED | PROVEN
- Reproduction: <n> of <n> on the deployed build | failing test <name> | not done: <why>

## 6. What was not done, and what we ask
- Not done: <artifact, reason>
- Asked of the reporter: <questions, no values>
- Asked of the platform or provider side: <questions, reference>

## 7. Decision and next step
- Decision: <who, when, what; a no-ship result is a decision>
- Next step: <owner, action>
- Writes made during triage: none

## 8. Statement of limits
- No document value, real job id or real log line is in this report.
- This report is not an approval of any environment.
```

Notes:
- The report is complete when section 6 says what is missing; an empty section 6 is a claim that nothing is missing.
- Write the conclusion last. Everything above it can be written before anyone has a theory.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, an SRE, a PM or BU liaison, a QA engineer, an auditor or a director asks about triaging a BU report from a job id to a root cause. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "as read from the code", "hypothesis" or "not verified", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27: the service code was read, not run, and no live log was read for this page, so statements about what a deployed environment emits are statements about the code. Never add document values, job ids, ticket ids, table, bucket or log-group names, or host names to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Evidence and records

| Term | Meaning |
|---|---|
| Case record | The ticket's local record: environment, job id, bucket, track, status, step checklist, notes. Local and git-ignored. The place where a triage is written down |
| Config snapshot | A read-only copy of the profile and feature-config items that the service used for one country and form at the time of the report. Taken before anything changes; a later diff shows key names only |
| Evidence folder | The case's folder for the trace, config backups and drafts. Git-ignored |
| Four first artifacts | The trace of one job id, the original file with its hash, the deployed config snapshot and the stored result. Collected, in this order, before any theory |
| Golden source | The stored original document of the job. The reporter's copy is a lead, because it may be cropped, resized or re-encoded |
| Hash | A SHA-256 of the original file's bytes, recorded in the case. A rename does not change it |
| ILLUSTRATIVE, SIMULATION | Marks of this series: ILLUSTRATIVE for an invented example number, SIMULATION for any value inside the demo |
| Job id | The unique id of one submitted document, created by the API at submit and returned in the response. The key of the job record and the thing every log line of the job carries |
| Job record | The item in the job table, keyed by the job id: status (pending, started, done, error), document type, sizes, country, channel, features, times, the stored result, an error text only on error, and a recovery counter |
| Scratch folder | A folder under `/tmp` for scripts, logs and any file that holds document values. Never in git and never in the case's data folder |
| Stored result | The result as the service saved it in the job record: fields, per-field confidence, timings, review-image references, and step errors only if a step failed. The only complete answer to "what did the service return". It holds values |
| Time-box | A time limit for a step. None is documented for triage in the repository; the targets in this series are ILLUSTRATIVE |
| Trace | All log records of one job id, from the API and the worker, sorted by time |

### Telemetry

| Term | Meaning |
|---|---|
| Completion event | A latency event written when the work finishes, with its duration. Almost all events are completion events; there are no start events, only three events written at the start with no duration |
| Event catalogue (the code's) | A list of 28 events in the latency-baseline script of the service. Six emitted events are missing from it (Appendix D) |
| Latency event | A structured log record with an event name, a component, a stage, a status, a job id and optional dimensions, written by the service's emitter. By design it never holds document values |
| Log family | A group of free-text lines with a common prefix, such as the segmenter, segment, model-call and confidence lines |
| Marker | One of the six patterns the trace tool counts: the segmenter page line, the lane-merge event, the validation total line, the pipeline-completed line, the secondary-lane segment lines and the error words. Retries, waits and truncation are not markers |
| Queue wait | Seconds between the job record's creation and a worker taking the task, from the worker-started event. Computed from two processes' clocks |
| Segmenter page size | The rendered page width and height printed by the segmenter line. The quickest check that two runs saw the same pixels |
| Streaming segmentation event | The segmentation event of the extraction path. It is written when the page generator is exhausted, after the lane's model calls, so its duration is about the lane's wall time and not a render cost |
| Worker overhead | Worker wall time minus pipeline time: result serialisation and the table write |

### Lanes, calls and failures

| Term | Meaning |
|---|---|
| Done with null fields | A job that ended `done` while a segment failed and returned no fields. The failure is caught per segment, logged at ERROR level, and the step goes on. The job-level error count stays 0 |
| Lane A, Lane B | The first and the second extraction pass of a dual-lane configuration. Lane B reads a scoped set of fields; its values replace the first lane's for those fields after the merge |
| Model family | `gpt4`, `reasoning` or `gemini`, chosen from the model name prefix. A model outside the prefix list takes the non-reasoning path |
| `pipelineErrors` | A list inside the stored result, present only if a pipeline step failed. On the develop code read for this series the result endpoint does not return it |
| `pipelineTimings` | A dictionary of stage times inside the stored result; the result endpoint returns it |
| Rate-limiter wait, semaphore wait | Seconds a model call waited for the per-process request budget and for a free in-flight slot. They are part of the call's duration and mean queueing, not a slow model |
| Reasoning budget, truncation | The completion-token budget of a reasoning-family call (8,000, 20,000 and 40,000 for low, medium and high effort). Hidden reasoning shares it with the output; when it runs out the call ends with `finish=length` and no output, and the call raises |
| Retry count (cumulative) | The model-call retries counted on one service object (one lane in one job). Not the retries of one call |
| Segment | One crop of a page sent in one model call. The smallest timed unit; a segment covers several fields |
| Validator (look-ahead) | The second, independent reading of the document that the confidence step compares with the first. It starts during extraction, so it costs wall time only if it is the slower one |

### Triage and decisions

| Term | Meaning |
|---|---|
| Bucket | The `root_cause` value: where the cause lives. Ten values: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` |
| Build skew | The API release and the worker release running different builds. Nothing enforces the same tag on both |
| Hypothesis (SUPPORTED, PARTIAL) | The demo's vocabulary: SUPPORTED when the evidence lines carry the claim, PARTIAL when only some do. Not a repository term |
| Not reproducible | The reporter's value could not be produced again: N of N repeats on the deployed build return the expected value. A finding only with the counts |
| Parity proof (T0, T1) | The comparison of ten dimensions between an earlier UAT pass and a later failure: build, profile, feature configs, app config, input, request shape, models called, execution health, determinism, provider or platform |
| Stale job | A result status for a job still pending or started after 900 seconds. A separate worker mechanism re-claims a started job after 280 seconds without progress, up to 2 recovery attempts, at the time of writing |
| Track | The workflow that fixes a report: `accuracy`, `contract` or `defect`. A different list from the buckets; `contract` is not a bucket |
| Warm container, cold start | A service container that already loaded its app config, against one that starts and loads it. The PH service reads its app config once per warm container, so a deployed version does not prove which model served a request (Case Q) |
| Wrong environment | A job searched for in DEV that ran in UAT or production; absence in one environment proves nothing about the others |

### Latency

| Term | Meaning |
|---|---|
| Execution contract | The settings that shape wall time without changing code: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort |
| Harness | The evaluation runner. Its input path, concurrency and network can differ from production (Case AU) |
| Load evidence | A latency measured with more than one document in flight. It shows how the system behaves under load; it is not a baseline |
| Nearest-rank p95 | The value at index `max(0, ceil(0.95 * n) - 1)` of the sorted per-document values. With five documents it is the maximum |
| PASS, NOT_COMPARABLE, UNAVAILABLE | The three verdicts of the comparability check: all six identity items present and equal, at least one different, at least one missing. Unavailable wins over not comparable |

## FAQ

### Concepts

**1. What is the first thing to do with a BU report?**
Record the job id and the environment in the case, then save the trace the same day. The order is on page 4. Everything before the bucket is read-only.

**2. Is there a time limit for a triage?**
None is documented in the repository. The title of this series says "in minutes" as an aspiration; the targets on page 4 are ILLUSTRATIVE and unmeasured. If a stage misses its target, record why and ask; do not skip it.

**3. What is the difference between a bucket and a track?**
A bucket says where the cause lives; a track says which workflow fixes it. They are two lists, validated separately. A contract problem is bucket `code` with track `contract`. Page 6 has the table.

**4. Is "unknown" an acceptable result?**
Yes, with the written list of what was checked and what was proven. It is more useful than a guess (Case AO).

**5. Who decides the bucket?**
The engineer proposes it, with its evidence, in the case. Consumer- or BU-facing choices, and the decision to ship nothing, are the user's, asked and recorded.

### Evidence and access

**6. Where do I find the job id?**
In the response of the submit call: the id is the `uuid` inside `data`. Ask the reporter to copy it, not retype it. A screenshot of the result usually does not show it.

**7. What if the reporter only has a screenshot?**
Ask for the id, the environment and the time. If they do not exist, ask for the original file and run it again on UAT; the new job is then the one you trace.

**8. Why fetch the original if the reporter attached the image?**
The reporter may have cropped, resized or re-encoded it. The stored original is the golden source; compare it with the copy by hash and dimensions and write any difference (Case AW).

**9. How long do the logs and job records last?**
Expire; no documented period for DEV or UAT, and no retention statement for production in the repository. The trace tool's `--days` value is a search window, not a retention period. Save the trace the day the report arrives.

**10. The trace tool says "not found". Do the logs have to be gone?**
No. Try the other environments first: a job id not in DEV is often in UAT. If none has it, rerun the document on UAT and use the new job id (Case AX).

**11. Can I use the trace to read the returned values?**
No. The logs never hold the field list: the worker's success line is truncated and values are kept out of events by design. The stored result, read with the `--result` option, holds them, and its values stay out of notes and tickets.

**12. Is the stored result the same as the API response?**
No. The API shapes list-valued fields only when it builds the response, returns review images inline, and on the code read does not return `pipelineErrors`. A table built from the stored record can show text where the API shows a list.

**13. May an assistant read production?**
By procedure, read-only: logs, object reads and table reads, never a write. This series did not verify that the production login is read-only at the cloud level. The trace and snapshot scripts accept the production environment; they were not run for this series.

**14. May I paste log lines into a ticket?**
Counts, event names, field names and hashes: yes. Real lines, values, job ids in tracked documents, and anything that names a bucket, table, log group or address: no. Some lines do carry bucket, key or address text (Appendix D, section 6).

### Reading a trace

**15. What does the "start = end minus duration" rule mean?**
Events are written when the work finishes. To place a stage on a timeline, subtract `duration_s` from the event time. The three events written at the start have no duration.

**16. Is `retry_count` the number of retries of this call?**
No. It is the cumulative retry total of one lane's service object. The retries of one call are the `llm_retry` events and `attempt` on them, at most two per call with the default of three attempts.

**17. Does an error model-call event mean the job failed?**
No. Every failed attempt writes its own error event, including attempts that are retried and then succeed. The job record ends in `error` only when the worker's last attempt fails, the recovery cap is reached or the input upload fails. A failed pipeline step does not do that either: the job ends `done` and the stored result carries `pipelineErrors` (page 3).

**18. Can a job be `done` with null fields and no error?**
Yes. A failed segment is caught, logged at ERROR level and returns no fields; the job ends `done`. Look for the `FAILED` line, error model-call events and, only in some profiles, a short lane field count.

**19. Why is an event I expect not in the trace?**
Many events are conditional: dual-lane events need a second lane, review events need LOW fields, storage events depend on settings, and two events (the render and the whole-PDF segment event) are not called by any application path as read. Appendix D lists the conditions.

**20. How do I tell build skew from a config problem?**
Compare the shape of events across jobs in one window: two shapes with one change point suggest two builds. The logs show the shape, not the image tag, and the live image tag could not be read from the sandbox (Case AS), so the claim stays a hypothesis.

**21. What does a large queue wait mean?**
The job waited for a worker: a backlog or too few workers, not a slow model. Capacity itself is platform telemetry, not an application event. The value uses two processes' clocks; clock skew was not checked.

### Latency

**22. Why is the p95 of five documents the maximum?**
The nearest-rank index is `ceil(0.95 * 5) - 1 = 4`, the last of five sorted values. One slow document is both the p95 and the maximum. Treat it as a screen, not a tail estimate.

**23. Can I compare a local latency with production?**
No. A local number is evidence about relative cost under the recorded setup; the network, concurrency and route differ.

**24. What does NOT_COMPARABLE mean?**
At least one of six identity items differs between two runs (form, dataset release, evaluation hash, document-set hash, field-policy hash, execution-contract hash). Write "not comparable" and name the item; print no delta. A missing item gives UNAVAILABLE, never "equal".

### Limits and governance

**25. Does a trace prove a fix is good?**
No. A trace, a smoke or one repeat is not a DEV, UAT or production approval.

**26. When may I write "it is not our change"?**
Only when the proof matrix of Appendix E is complete and every controlled input is identical between the pass and the failure. Even then the sentence is "not caused by a change in our code or configuration". Never write that the model or the provider is at fault without confirmation.

**27. How does PH differ from the JP service?**
The PH eKYC stack is a different service: no job id in its DEV lines, so the trace tool does not apply. Two scripts (the model check and the app-config snapshot) replace it. A deployed config version does not prove which model served a run.

**28. What does the demo prove?**
Nothing about any real job. It is SIMULATION built on the real event and field names, to practise reading a trace and keeping a latency number honest. Its thresholds are the demo's choices.

**29. Where do triage notes go?**
In the case record and the hand-off note beside it, and lessons in the project's knowledge files: all local and git-ignored. Never in the shared documents folder, and never as progress notes in the repository-level state.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[3. What We Can See: Telemetry and Job Records]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Appendix D: Event and Field Catalogue]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Event and Field Catalogue]]

> AI reader note: this page lists the real commands that matter for triaging one job (the job trace, the config backup and diff, the PH model check, the PH app-config snapshot, the case tool steps that record a triage), a generic read-only pattern for the original-document store and for a log search, and every command of the trace triage demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings; none was run for this page, because they need cloud credentials and some write local evidence files or a scratch file that holds document values. Demo commands were all run. Placeholders such as `<job-id>`, `<sso-profile>`, `<log-group>` and `<bucket>` are deliberate: the real values live in the project's `bugfix_profile.json` and are not repeated in this series. Never paste document values, job ids, bucket, table or log-group names or host names from a command's output into chat, tickets or documents.

---

## Conventions

- Paths of production scripts are relative to the workspace root. The triage scripts live in `ocr_eval_projects/scripts/bugfix/` and run with the project Python, `ocr_eval_mlflow/.venv/bin/python` (`PY` below). Each script reads `ocr_eval_projects/projects/<project>/bugfix_profile.json` for the environments (single sign-on profile, region, log group, job table, config tables).
- Exit codes: `0` success. A script that ends with an uncaught exception (an expired sign-on session, an unknown profile) exits `1` with a traceback. `argparse` errors exit `2`. `SystemExit("text")` exits `1`. Where a script uses another convention, the entry says so.
- Two columns decide whether to run a command: **Changes anything?** and **Who runs it**. The marks:
  - **Read-only**: reads files or the cloud and prints. Nothing is written except where the entry says so.
  - **Writes local files**: reads the cloud, writes a local folder: the case evidence folder (git-ignored) or a scratch folder under `/tmp`. A scratch file can hold document values; treat it as private.
  - **WRITES to the cloud**: changes shared state. No command of the triage procedure does this. Config pushes belong to the release procedure of the config series and are not listed here.
- Commands that read AWS need a valid single sign-on session: `aws sso login --profile <sso-profile> --no-browser`; the user opens the URL. If the session has expired, ask the user to log in and wait; never skip the step silently and never disable certificate verification.
- Production access is read-only by procedure: the agent text calls the production profile a read-only role, and this series did not verify what the role permits in the cloud. The rule is "read-only commands only; no production write of any kind".
- The environment is chosen by `--env` (`dev`, `uat`, `prod` for the OCR scripts; `dev`, `uat` for the PH model check; `dev` only for the PH app-config snapshot) and, for the generic commands below, by the profile you pass. Check which profile is active before any command.

### Which command, when

| You want to know | Run | Changes anything? | Who runs it |
|---|---|---|---|
| What did one job do, stage by stage? | `trace_job.py --env E --job ID --ticket T` | Writes local files (events file); reads logs | Assistant, after the user logs in |
| What is the full stored result of that job? | `trace_job.py ... --result` | Writes a scratch file under `/tmp` with document values; reads one job-table item | Assistant; keep the file private |
| What does the original document look like, and what is its hash? | `aws s3 ls`, `aws s3 cp`, then a hash tool (generic pattern below) | Writes the downloaded file into the case `data/` folder | Assistant, read-only on the store |
| What was deployed at the time of the report? | `config_snapshot.py backup --env E --ticket T --filter F` | Writes local files; scans both config tables | Assistant |
| What changed between two snapshots? | `config_snapshot.py diff LEFT RIGHT` | Reads local files only | Assistant |
| Which model did the PH service really use in a window? | `ekyc_model_check.py --expected-model M --since-minutes N` | Read-only (writes evidence only with `--ticket`) | Assistant, after the user logs in |
| Which PH config version is deployed, and what does it name? | `appconfig_snapshot.py --ticket T --label L` | Writes local files; reads AppConfig | Assistant |
| Search the logs by something other than a job id | `aws logs filter-log-events ...` (generic pattern below) | Read-only (prints) | Assistant; do not paste the output |
| Record the triage | `case.py update`, `case.py step` | Writes the local case record | Assistant |
| Practice all of the above on invented data | `run_demo.py ...` (demo) | Nothing outside the demo folder | Anyone |

## Production commands

### A. `ocr_eval_projects/scripts/bugfix/trace_job.py`: one job's trace

Purpose: read the log events that contain one job id, save them to the case evidence folder and print counts of six markers. With `--result` also read the complete stored result from the job table (the log line with the result is truncated). Method: [[4. The Triage Procedure from Job ID to Track]], [[3. What We Can See: Telemetry and Job Records]].

```
PY ocr_eval_projects/scripts/bugfix/trace_job.py --env <dev|uat|prod> --job <job-id> --ticket <TICKET> [--result] [--label <name>] [--days N]
```

| Option | Meaning | Default |
|---|---|---|
| `--env` | `dev`, `uat` or `prod` (required) | none |
| `--job` | Job id; used as a quoted text filter, so every record that contains the id matches (required) | none |
| `--ticket` | Case key; names the evidence folder (required) | none |
| `--project` | Project folder under `ocr_eval_projects/projects/` | `vision_document_ocr` |
| `--days` | Search window in days. A window, not a retention period | `30` |
| `--label` | Suffix of the events file, so two jobs of one ticket do not overwrite each other | none |
| `--result` | Also read the stored result from the job table and save it under `/tmp/<ticket>_scratch/` | off |

What it does: queries the environment's log group with the single sign-on profile and region of the project profile, pages through all matches, sorts by time and writes the message texts, one per line, to `cases/<TICKET>/evidence/job_events_<env>[_<label>].txt`. It prints a JSON summary: `environment`, `events`, `first_event_utc8` (the first event shown at UTC+8), and `markers`: for each of six patterns a `count` and the `first` match. The six patterns are the `[Segmenter]` line with `page:`, `lane_merge_completed`, the `Validation complete: HIGH=.. LOW=.. total=..` line, the `Pipeline completed: job=.. elapsed=..s` line, the `[extraction_secondary]/<crop>: N fields in Xs` line and the words `ERROR`, `Traceback` or `Exception`. Retries, waits, failed segments by name and truncation are not counted: read the events file for them (page 5).

With `--result` it reads one item of the job table by key (a read), saves the full result to `/tmp/<ticket>_scratch/job_result_<job-id>.json` and prints only `saved`, `path`, `fields` and `non_null`. If the record is gone it prints `saved: false` with the reason "job record not found (records expire in DEV)".

Changes anything? Writes local files; reads logs (and one job-table item with `--result`). It never writes to the cloud. Who runs it: the assistant, after the user has logged in. A second run with the same environment and label overwrites the events file.

Exit codes: `0` events found and summarised. `2` no events: it prints `[NOT FOUND] no events for <job-id> in <env> (try another environment: dev, uat or prod; DEV logs expire)`. An expired sign-on session or an unknown profile ends with a traceback and exit `1`. The PH eKYC service has no job id in its lines: use the two PH scripts below instead.

### B. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff of the deployed config

Purpose: keep a dated copy of the deployed profile and feature-config items that match a filter, and compare two copies by key. It stores configuration only, never customer data. Method: [[2. Core Idea: Evidence Before Theory]].

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env <dev|uat|prod> --ticket <TICKET> --filter <substring> [--label before]
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left-folder> <right-folder>
```

| Command and option | Meaning | Default |
|---|---|---|
| `--project` (before the subcommand) | Project folder | `vision_document_ocr` |
| `backup --env` | `dev`, `uat` or `prod` (required) | none |
| `backup --ticket` | Case key (required) | none |
| `backup --filter` | A substring that must appear in the item's JSON, for example a country-and-form key (required) | none |
| `backup --label` | Part of the folder name | `before` |
| `diff LEFT RIGHT` | Two backup folders (each holds `*.json` files) | none |

`backup` scans each config table named in the project profile (a full paged scan, read-only), keeps the items whose canonical JSON contains the filter, writes one JSON file per table into `cases/<TICKET>/evidence/config_<label>_<env>_<timestamp>/` and prints one line per table with the item count. `diff` prints JSON with three key lists, `only_left`, `only_right` and `changed`: key names only, never values.

Changes anything? `backup` writes local files and reads the cloud; `diff` reads local files only. Exit codes: `backup` `0`; `diff` `0` when nothing differs, `1` when any list is non-empty. A table scan can take a while; its length was not measured.

### C. `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`: which model did the PH service use

Purpose: for the PH eKYC service, count the `primary_model` events and the configuration-load lines in a time window and print a value-free verdict. Run it before trusting an experiment arm and again after the runs: the service reads its app config once per warm container, so a deployed version proves nothing. Method: case Q on [[8. Case Studies: Incidents and What the Evidence Showed]].

```
PY ocr_eval_projects/scripts/bugfix/ekyc_model_check.py --expected-model <model-name> (--since-minutes N | --start-ms MS [--end-ms MS]) [--env dev|uat] [--ticket <TICKET> --label <name>]
```

| Option | Meaning | Default |
|---|---|---|
| `--expected-model` | The model the arm should have used (required) | none |
| `--since-minutes` | Window ending now | `0` |
| `--start-ms`, `--end-ms` | Window as epoch milliseconds; one of `--since-minutes` or `--start-ms` is required | `0` |
| `--env` | `dev` or `uat` | `dev` |
| `--ticket`, `--label` | With a ticket, also write `evidence/model_check_<label>.json` | none, `check` |

It calls the AWS command line (`aws logs filter-log-events`, so the `aws` program must be on the path) for the PH project's log group with two filters, `primary_model` and `"getAppConfig resp content"`, and prints a JSON summary: `verdict`, `expected_model`, `primary_model_events` (counts per model name), `events_total`, `config_loads` (time, container suffix, whether the load names the expected model), `containers` (first and last time and event count per 8-character stream suffix) and `window`. Verdicts: `MODEL_CONFIRMED` (events exist and all name the expected model), `MIXED` (the expected model and others both appear), `OTHER_MODEL` (the expected model never appears), `NO_EVENTS`.

Changes anything? Read-only; with `--ticket` it writes one local file. Exit codes: `0` only for `MODEL_CONFIRMED`; `2` for every other verdict; a failed read prints "[BLOCKED] CloudWatch read failed (is the SSO session valid?)" and exits `1`; missing window options exit `1` with a message.

### D. `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py`: the PH app config as deployed

Purpose: back up the hosted app-config version the DEV PH service reads, with a small record (version, SHA-256, the configured model and reasoning effort, the recent deployments). It never writes to AWS. A deployed version does not prove which model served a run: use script C for that.

```
PY ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py --ticket <TICKET> --label <name> [--version N]
```

| Option | Meaning | Default |
|---|---|---|
| `--ticket` | Case key (required) | none |
| `--label` | Part of the file name (required) | none |
| `--version` | A hosted version number | the version of the newest deployment |
| `--env` | Only `dev` is accepted | `dev` |

It lists the latest deployments (the first five are kept), downloads the chosen hosted version through the AWS command line, writes `evidence/appconfig_dev_<label>.json` (the hosted JSON) and `appconfig_dev_<label>.record.json`, and prints the record. Changes anything? Writes local files; read-only in AWS. Exit `0`; a failed read prints "[BLOCKED] AWS read failed (is the SSO session valid?)" and exits `1`.

### E. `ocr_eval_projects/scripts/bugfix/case.py`: the steps that record a triage

The case record (`cases/<TICKET>/case.json`, local and git-ignored) is where a triage is written down. Only the subcommands a triage uses are listed. Every one of them writes only the case record, never the cloud.

```
PY ocr_eval_projects/scripts/bugfix/case.py [--project <project>] new <TICKET> --environment <env> --job-uuid <job-id> --form <form> --field <field>
PY ocr_eval_projects/scripts/bugfix/case.py update <TICKET> [--root-cause <bucket>] [--track accuracy|contract|defect] [--status <status>] [--environment <env>] [--job-uuid <job-id>] [--note "<text>"]
PY ocr_eval_projects/scripts/bugfix/case.py step <TICKET> <step-id> <pending|done|skipped|n_a> [--reason "<text>"] [--evidence "<text>"]
PY ocr_eval_projects/scripts/bugfix/case.py next <TICKET>
PY ocr_eval_projects/scripts/bugfix/case.py show <TICKET>
```

| Subcommand | What it does |
|---|---|
| `new` | Creates the case (environment defaults to `unknown`); prints the path |
| `update` | Sets fields; `--note`, `--pr` and `--run` are appended; prints the path |
| `step` | Marks one checklist step; `--evidence` takes a job id, file name or hash, never a document value |
| `next` | Prints the phase checklist and the next mandatory step; says when a step needs the user's approval |
| `show` | Prints the whole case as JSON |
| `list`, `validate` | Board of all cases; validation of every case (prints PASS or FAIL) |

Values accepted as built: `--root-cause` one of `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`; `--track` one of `accuracy`, `contract`, `defect`; `--status` one of `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`. The steps of the triage phase are `p0_git`, `p0_context`, `p0_jira`, `p0_trace`, `p0_document`, `p0_config` and `p0_classify`; `p1_decisions` records the consumer-facing decisions that follow. The `how` text of the checklist names the command for each (`trace_job.py` for `p0_trace`, the object-store commands for `p0_document`, `config_snapshot.py backup` for `p0_config`, `case.py update --root-cause --track` for `p0_classify`). The classification step is a hypothesis until its proof exists (page 6): record `unknown` and the list of what was checked until then.

Exit codes: `0`; `2` when a command that needs a case runs for a ticket that has none (it prints how to create one). Decisions, plans and the later phases are outside this appendix.

### F. Read the original document: generic read-only pattern (placeholders)

The stored original is the golden source: a reporter may crop or edit the image they attach. The agent text prescribes read-only list and copy commands against the original-document store of the UAT account; the bucket and the sign-on profile come from `bugfix_profile.json` (`environments.<env>.s3_bucket`, `sso_profile`).

```
aws s3 ls s3://<bucket>/<prefix><job-id>/ --profile <sso-profile> --region <region>
aws s3 cp s3://<bucket>/<prefix><job-id>/<file> <case-folder>/data/ --profile <sso-profile> --region <region>
file <downloaded-file>
shasum -a 256 <downloaded-file>
```

| Placeholder | Meaning |
|---|---|
| `<prefix>` | One prefix per bug type: the extraction input prefix for OCR extraction bugs, the classification input prefix for classification bugs; if one is empty, try the other, then ask |
| `<job-id>` | The folder name is the job id; it holds one image file |
| `<case-folder>` | `ocr_eval_projects/projects/<project>/cases/<TICKET>` (private, git-ignored) |

Notes. The object usually has no file extension: run `file` and rename the downloaded copy to the matching extension (rename only, never convert or re-encode). The hash command is the series' suggestion (any SHA-256 tool works; the agent text only says to record the SHA-256). Record file name, size and SHA-256 in the case, never the content. If a reporter's copy exists, keep it beside the original and compare hash and dimensions. Never use `--no-verify-ssl`. For a production ticket the same commands run with the production bucket and profile, read-only. All four commands are read-only on the store; `aws s3 cp` writes the one local file.

### G. Search the logs by something other than a job id: generic read-only pattern (placeholders)

The trace script filters by a quoted job id. For anything else (a window, an error class, a model name) the same call can be made with the AWS command line, as script C does.

```
aws logs filter-log-events --log-group-name <log-group> --start-time <epoch-ms> [--end-time <epoch-ms>] --filter-pattern '"<text>"' --profile <sso-profile> --region <region> --output json
```

Results are paged (`nextToken`); the script follows up to 200 pages. A filter pattern with quotes matches the exact text. The output contains log messages and can contain values: filter it, count it, and do not paste it. This pattern was derived from the calls in scripts A and C; it was not run for this page.

### What this page could not verify

- None of the production commands was run: they need credentials, and some write local files that hold document values. Their behaviour comes from reading the code and the agent text.
- Whether the scripts work against the production profile was not tested: `trace_job.py` and `config_snapshot.py` accept `--env prod`.
- How long a table scan or a log search takes, and what the production role permits in the cloud, was not measured or checked.
- The retention of DEV and UAT logs and job records has no documented numeric value: they expire.
- The exact `aws` options of F and G beyond those in the agent text and the scripts (for example `--output`) are standard AWS command line options, not repository facts.

## Demo commands

All demo commands run from the `trace_triage_demo/` folder with the standard library only, and change nothing outside the demo folder (the optional `gen` writes into the folder you name, `work/demo` by default). Use `python3 -B` so that no `__pycache__` folders are written. The entry point is `python3 -B tools/run_demo.py <subcommand>`; each tool also runs directly (`python3 -B tools/trace.py ...`) with the same options. Output is deterministic. **SIMULATION: every id, value and timing is invented.**

Exit codes of the demo: `0` ok, supported hypothesis, clean trace, comparable and gates pass; `1` a latency gate failed (or `check_parity.py` found a difference, or `capture_expected.py --check` found the file out of date); `2` bad usage (unknown name, missing option, `--scenario` and `--logs` both or neither, `run_demo.py` with no subcommand) or a trace that was not found; `3` inconclusive (`detect` with no trace or only PARTIAL evidence; `latency compare` NOT_COMPARABLE or UNAVAILABLE).

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The twelve situations | `run_demo.py scenarios` | 0 |
| A timeline rebuilt from completion events | `run_demo.py trace --scenario NAME [--result]` | 0, 2 |
| What the real trace tool prints | `run_demo.py trace --scenario NAME --markers` | 0, 2 |
| Hypotheses from the evidence | `run_demo.py detect --scenario NAME` | 0, 3, 2 |
| A masked report | `run_demo.py report --scenario NAME` | 0, 2 |
| Detection on every scenario | `run_demo.py matrix` | 0 |
| Trace, then detect | `run_demo.py triage --scenario NAME` | 0, 2, 3 |
| Nearest-rank p95 and the n=5 trap | `run_demo.py latency p95 --values ...` | 0, 2 |
| Per-stage latency | `run_demo.py latency stages --scenario NAME` or `--run NAME` | 0, 2 |
| Two runs compared | `run_demo.py latency compare --base A --cand B` | 0, 1, 3, 2 |
| Log files you can open | `run_demo.py gen --scenario NAME --out FOLDER` | 0, 2 |
| Demo tables against the real code | `check_parity.py` | 0, 1, 2 |

### Data-source options (trace, detect, report, latency stages)

| Option | Meaning | Default |
|---|---|---|
| `--scenario NAME` | Generate the situation in memory | none |
| `--logs FOLDER` | Read a folder written by `gen` (it holds `<env>.jsonl`, `jobs_<env>.json` and `intake.json`) | none |
| `--seed N` | Seed for `--scenario` | `11` |
| `--job ID` | The job to read | The id in the data set's `intake.json` |
| `--env NAME` | The environment file: `dev`, `uat`, `prod` or `harness`, depending on the data set | The intake's environment, else `dev` |

Exactly one of `--scenario` and `--logs` is required; otherwise `error: choose exactly one of --scenario or --logs` and exit `2`. A folder that does not exist prints `error: --logs: <path> is not a folder` and exits `2`. Another seed changes the numbers and the ids but not the shape of the situation.

### `run_demo.py scenarios`, `matrix`, `gen`

`scenarios` takes no options and prints the twelve situations, whether a job id is reported for each, and the nine simulated latency runs. `matrix` takes no options and runs `detect` on every scenario (see the table below). Both ignore `--help` and run. `gen --scenario NAME [--out FOLDER] [--seed N]` writes `<env>.jsonl` (one CloudWatch-style event per line with `timestamp`, `logStreamName` and `message`), `jobs_<env>.json` (the simulated job records) and `intake.json` (the job to read and the reporter's claim) and prints how many events and files it wrote; `--out` defaults to `work/demo` inside the demo folder (git-ignored). An unknown scenario prints the valid names and exits `2`.

The twelve scenarios: `healthy`, `truncated_validator`, `retry_storm`, `queue_backlog`, `build_skew`, `silent_segment_failure`, `cold_start_model_cache`, `expired_logs`, `wrong_environment`, `wrong_job_id`, `high_semaphore_wait`, `harness_pdf_wrap`. Two details: the harness job of `harness_pdf_wrap` is in a second environment file named `harness` (`--env harness`); `wrong_environment` holds the job in `uat` only.

### `run_demo.py trace`

Reads one job and rebuilds the timeline: start = end minus `duration_s`; there are no start events.

| Option | Meaning | Default |
|---|---|---|
| data-source options | see above | |
| `--result` | Also read the stored job record and print counts only (fields, non-null, null, confidence HIGH and LOW, validator values null, pipeline errors) | off |
| `--markers` | Print what the real tool prints instead: a JSON summary with the six marker counts | off |
| `--full` | Add the list of every event (end time, name, duration, status) | off |
| `--events-out FILE` | Write the job's records, one per line, like the real tool's events file | none |

Default output sections: stages (reconstructed), lanes, model calls by role, segments, segmenter lines, confidence, bbox detection, final status. Exit `0` found; `2` not found (prints the real `[NOT FOUND]` text) or bad usage.

### `run_demo.py detect`

| Option | Meaning | Default |
|---|---|---|
| data-source options | see above | |
| `--claim-doc-type NAME` | The form the reporter describes; rule R02 compares it with the logged `doc_type` | the intake's claim |
| `--expect-model NAME` | PH-shaped logs: the model the arm should have used (rule R09) | the intake's expected model |
| `--expect-family gpt4\|reasoning\|gemini` | The family the validator should run in (rule R11) | none (rule R11 does not run) |
| `--against ID` | A second job whose `[Segmenter]` page size is compared (rule R10) | the intake's `compare` job, when it has one |
| `--against-env NAME` | The environment of that second job | the job's environment |

Exit `0`: at least one SUPPORTED hypothesis, or a found trace with no red flag. `3`: inconclusive (no trace, or only PARTIAL hypotheses). `2`: bad usage. The 14 rules (R01 is the "trace found" check; R02 to R15 are hypotheses) are in the next table. A hypothesis cannot be built without evidence lines.

| Rule | Hypothesis | Candidate `root_cause` | Fires in scenario |
|---|---|---|---|
| R02 | The job id may belong to another document than the one reported (logged `doc_type` differs from the claim) | `data_gt` | `wrong_job_id` |
| R03 | The reasoning validator ran out of output budget | `config`, `code`, `model` | `truncated_validator` |
| R04 | A segment failed, was swallowed, and the job ended done with empty fields | `code`, `infra` (by error category) | `silent_segment_failure`, `retry_storm` |
| R05 | Retries across several jobs: a rate-limit or provider window | `infra` | `retry_storm` (PARTIAL for a job without a retry) |
| R06 | The job waited for a worker | `infra` | `queue_backlog` |
| R07 | Model calls queued on the per-process limits | `infra`, `config` | `high_semaphore_wait` |
| R08 | Jobs in one file were run by different builds | `infra` | `build_skew` |
| R09 | The expected model did not serve every request (PH-shaped logs) | `infra` | `cold_start_model_cache` |
| R10 | The two runs did not see the same pixels | `unknown` | `harness_pdf_wrap` |
| R11 | A model is routed to another family than intended | `code` | none (tests only; needs `--expect-family`) |
| R12 | A worker died mid-job and the job was re-run or marked (a retry number on `worker_started`, recovery lines, or result status `stale`); PARTIAL with one sign, SUPPORTED with two | `infra` | none (tests only) |
| R13 | A pipeline step failed | `code`, `infra` | none (tests only) |
| R14 | Lane B returned nothing for its fields | `code`, `config`, `crop_region` | none (tests only) |
| R15 | A degraded step that does not fail the job (PARTIAL only) | `unknown` | none (tests only) |

The thresholds marked `[demo]` are the demo's choices: R07 needs both a waiting share of the summed call time of at least 25 percent and a largest single semaphore wait of at least 1.0 second; R05 needs at least 3 jobs and 30 percent of the file with retries; R08 needs at least 2 jobs per shape. The page-size ratio of R10 is 4/3 with a tolerance of 0.02.

### `run_demo.py report`

Options: the data-source options, `--claim-doc-type`, `--expect-model`. Prints the masked report: aliases for ids (`job-A`), the four-artifact checklist with "NOT DONE (outside this tool)" for the original and the config snapshot, the trace summary as counts, the hypotheses with at most four evidence lines each, the conclusion, and what to ask the reporter. A `Masker` is applied to the whole text. Exit `0` always (also when no trace was found: the checklist then says so); `2` for bad usage.

### `run_demo.py triage`

Runs the trace with `--result` and then `detect` with the same options. Output is "STEP 1: the trace" and "STEP 2: hypotheses". Exit: the exit code of `detect` when the trace was found; `2` when it was not (the second step still runs and prints what exists).

### `run_demo.py latency`

| Subcommand | Options | What it does |
|---|---|---|
| `runs` | none | Lists the nine simulated runs with their execution contract: `base5`, `cand5_same`, `cand5_conc4`, `base5_nocontract`, `cand5_otherset`, `base30`, `cand30_same`, `cand30_slow`, `cand30_retries` |
| `stages` | the data-source options or `--run NAME` | Table per stage: n, mean, median, p90, p95, p99, max. With `--scenario` the contract is "UNAVAILABLE (production logs carry no execution contract per job)"; with `--run` the contract is shown. `--run` wins when both are given |
| `compare` | `--base NAME`, `--cand NAME` (both required) | Identity items, per-run table, then the verdict; the delta and two gates only when comparable |
| `p95` | `--values N N ...` (required), `--swap OLD NEW` | Nearest-rank p95: `index = ceil(0.95 * n) - 1` of the sorted values; with `--swap` the same documents with one value replaced; the table of which value is p95 by n |

`compare` verdicts: `PASS` (all six identity items equal: a delta is printed with the contract), `NOT_COMPARABLE` (at least one differs: no delta), `UNAVAILABLE` (at least one is missing: no delta; a missing value is never read as equal). Gates, evaluated only for a comparable pair: p95 of the candidate at most +25 percent against the baseline, and at most 5 percent of documents with a retry. A run with n below 20 carries the warning that p95 equals the maximum. Exit codes: `0` comparable and both gates pass; `1` comparable and a gate fails; `3` NOT_COMPARABLE or UNAVAILABLE; `2` bad usage (unknown run name, which lists the valid names). `runs`, `stages` and `p95` exit `0`.

### Helpers

| Command | What it does | Exit |
|---|---|---|
| `python3 -B tools/capture_expected.py` | Re-runs every command of `EXPECTED_OUTPUT.md` and rewrites the file (the only demo command that writes outside `work/`) | 0 |
| `python3 -B tools/capture_expected.py --check` | Prints PASS or FAIL without writing | 0 PASS, 1 out of date |
| `python3 -B tools/check_parity.py [--workspace ROOT]` | Parses the real service and workspace source with `ast` and compares event names, components, stages and dimensions, reasoning prefixes and budgets, the six trace markers, the `root_cause` list and the tracks. Prints `info:` lines for emitted events the demo does not generate, then PASS or the differences | 0 parity, 1 a difference, 2 no checkout found |

`check_parity.py` finds the workspace root three levels above the demo folder by default. It imports nothing and runs nothing from the real code.

### The tests

```
python3 -B -m unittest discover -s tests
```

110 tests, about 7 seconds, exit `0` when all pass.

### Small oddities of the demo

- `scenarios` and `matrix` ignore `--help` and run; `triage --help` prints the help of `trace`.
- `latency compare` prints `VERDICT: PASS` even when a gate line below it says FAIL: the verdict is about comparability, the exit code (`1`) is the gate.
- `report` exits `0` even when no trace was found; `detect` exits `3` and `trace` exits `2` in that case.
- `latency stages` takes `--run` over `--scenario` without a warning when both are given.
- `detect --scenario cold_start_model_cache` exits `0` for the verdict `MIXED`; the real `ekyc_model_check.py` exits `2` for every verdict except `MODEL_CONFIRMED`. The demo's exit code means "a hypothesis is supported", not "the model was confirmed".
- `detect --job <unknown id>` on a scenario that has other jobs reports "no trace" (exit `3`), the same as an expired job.
- To compare a harness job, give its environment: `trace --scenario harness_pdf_wrap --env harness --job sim-job-0032`; `detect --scenario harness_pdf_wrap` finds the second job through the intake note.
- Exception texts are never printed: each failure is reduced to a category (`truncated_output`, `rate_limit`, `timeout`, `connection`, `server_error`, `bad_request`, `other`).

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[4. The Triage Procedure from Job ID to Track]] | [[9. Live Demo: The Trace Triage Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Event and Field Catalogue]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Event and Field Catalogue

# Appendix D: Event and Field Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Triage Decision Rules]]

> AI reader note: this is the list of every structured latency event that the service code emits, with its component, stage, fields, the moment it fires, and the places where it is conditional or missing; plus the families of free-text log lines that a triage reads next to the events. Use it to answer "does this event exist", "which fields does it carry", "does it fire at the start or at the end", "why is it absent from this trace". It was built on 2026-11-27 by scanning every call of the event emitter and of the timer helper in the service code under `app/` (develop branch; 52 call sites, 34 distinct event names) and by reading each emit site and the code around it. Live logs were not read for this page, a deployed build can differ from develop, and a field that is absent from an event may simply have a value of `None` (dimensions with no value are dropped). The code's own event catalog has 28 entries and does not list six of the emitted events; section 4 names them. Do not invent an event, a field or a value that is not on this page. Never write real job ids, table names, bucket names, endpoints or log lines taken from a live trace into a document: every example here is a pattern with placeholders.

---

## 1. What is one event

A latency event is one log record from the logger named `ocr.latency` at level INFO, whose message text is always `latency_event`. The structured content is in the record's `event` object. The JSON record written to the log store has these top-level keys:

| Key | Meaning |
|---|---|
| `timestamp` | Second resolution (the log store adds its own millisecond time) |
| `level`, `logger`, `message` | INFO, `ocr.latency`, `latency_event` |
| `job_id` | Injected by a logging filter from the job context, or `-` when none is bound |
| `event` | The object with all event keys |
| the event keys again, flattened | Copied to the top level unless a key with that name is already there (so `job_id` of the envelope wins) |
| `exception` | A formatted traceback list, only for records that carry exception info; never on a latency event |

The keys of every event, as built by the emitter:

| Field | Meaning | Notes |
|---|---|---|
| `latency_event_version` | The schema version, 1 | A constant in the code |
| `event_name` | The event | Section 3 |
| `component` | Which part emitted it | For three events it is not what the code's catalog says (section 4) |
| `stage` | The phase | |
| `status` | `success` by default; `error` for a failed timed block or a failed attempt; `retry` for `llm_retry` | Only these three values appear in the emit sites |
| `job_id` | The job, or `-` | Section 6 lists events that may carry no job id |
| `duration_s` | Seconds, rounded to milliseconds, never below 0 | Optional: absent on the events that fire at the start, and on `llm_retry` (which carries `retry_delay_s`) |
| other keys | The event's own dimensions (section 3) | A dimension whose value is `None` is not written |

Two ways an event is emitted. A direct call writes the event where the code decides to. A timer wraps a block of code and writes one event when the block exits, with `duration_s` from the block's start and `status=error` plus `error_type` (the exception class name, never its text) if the block raised. For timer events the start is therefore the event time minus `duration_s`; for direct calls the same rule holds where the code measured a duration from its own start. No event states its own start time.

## 2. The reading rules in one table

| Rule | Consequence |
|---|---|
| An event is written at completion | There are no start events; the exceptions are `api_submit_received`, `background_task_scheduled` and `worker_started`, which are written when the thing begins or is scheduled and carry no duration (`worker_started` carries `queue_wait_s`; `llm_retry` also has no `duration_s` and carries `retry_delay_s`) |
| A failed attempt writes its own event | A model-call error event is one attempt, not the job |
| `retry_count` is the retry total of one service object (one lane in one job), not of one call | Never read it as "this call retried n times" |
| Several events repeat per job | `dynamodb_job_read`, `llm_call_completed`, `pdf_segment_completed`, `object_upload` and the config reads occur many times |
| Not every job emits every event | Dual-lane events need a second lane; review events need LOW fields; storage events depend on the storage settings |

## 3. The catalogue

Column "In code catalog" says whether the event is in the code's own event catalog (a tuple in the latency-baseline script). Fields listed are the ones beyond the common ones of section 1.

### 3.1 API events (`fastapi` and friends)

| Event | Component / stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `api_submit_received` | `fastapi` / `request` | `doc_type`, `file_size_bytes`, `feature_count` | At the start: after the form and token fields were checked and the body was read, before the job record is created | yes | No duration. A request rejected before this point (missing form field, missing token fields, empty file) emits nothing |
| `input_document_upload` | `s3` / `input_storage` | `operation` (`put_object`), `file_size_bytes` | At completion of the original-document upload | **NO** | Only when an object-store bucket is configured. On failure `status=error`, the job is marked error and the API answers HTTP 500. It wraps an `object_upload` event, so one upload writes two events |
| `celery_dispatch` | `redis_celery` / `queue` | `operation` (`apply_async`), `doc_type`, `feature_count`, `payload_bytes` | At completion of the hand-over to the broker | yes | Only when a broker is configured; the task id equals the job id |
| `background_task_scheduled` | `fastapi_background_tasks` / `queue` | `doc_type` | After the work was scheduled in-process | **NO** | Used instead of `celery_dispatch` when no broker is configured; no duration |
| `api_submit_completed` | `fastapi` / `request` | `doc_type`, `file_size_bytes`, `feature_count`, `execution_mode` (`celery` or `background_tasks`) | At the end of the submit handler, before the response is returned | yes | `duration_s` is the whole submit call |
| `api_result_lookup` | `fastapi` / `result` | `operation` (`get_job`), `found` (true or false), `result_status` (the stored status, or `missing`) | After the job record read of a result poll | yes | One per poll. A missing job gives `found=false` and a 404; no completion event follows |
| `api_result_completed` | `fastapi` / `result` | `result_status`, `doc_type`, `low_confidence_image_count` | At the end of a result poll | yes | `result_status` values in the OCR path: `pending`, `stale`, `error`, `completed`. `stale` means pending or started for more than 900 seconds since the later of start and creation. For classification jobs the mapped status in lower case |

### 3.2 Job-store events (`dynamodb` / `job_store`)

All are timer events. All carry `operation` and `table` (the name of the job table; this series never prints it).

| Event | `operation` | Extra fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `dynamodb_job_create` | `put_item` | `doc_type`, `file_size_bytes` | After the record is written at submit | yes | Status `pending` is written here |
| `dynamodb_job_read` | `get_item` | none | After each read of the record | yes | Written by result polls and by the worker (a duplicate check and a read for the creation time), so one job has many |
| `dynamodb_job_started` | `update_item` | none | After the status is set to started | yes | |
| `dynamodb_job_acquire` | `update_item` | none | After a conditional claim of a job that looks abandoned | **NO** | Only when a started job is older than the stale threshold (280 seconds in the code). As read, a failed condition is caught inside the timed block, so the event does not show whether the claim was granted |
| `dynamodb_job_done` | `update_item` | `result_bytes`, `pipeline_elapsed_s` | After the result is stored | yes | Fires before `worker_completed` |
| `dynamodb_job_error` | `update_item` | `error_present` | After the error text is stored | yes | On the final attempt only, or after the recovery cap, or after an upload failure |

### 3.3 Worker events (`celery_worker` / `worker`)

| Event | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|
| `worker_started` | `task_type` (`ocr` or `classification`), `doc_type` (OCR) or `profile_id` (classification), `retry_number`, `queue_wait_s`, `worker_pid` (OCR only) | At the start, before the job is marked started | yes | No duration. `queue_wait_s` is the current time minus the stored creation time, floored at 0; it uses the clocks of two processes, and this series did not check clock skew. A duplicate delivery that exits at the duplicate check writes no `worker_started` |
| `worker_completed` | `task_type`, `doc_type`, `pipeline_elapsed_s`, `worker_overhead_s`, `field_count`, `segment_count`, `retry_number` (OCR); `profile_id` and `pipeline_elapsed_s` (classification) | After the result is stored | yes | `duration_s` is the worker's wall time from task start. `worker_overhead_s` is that minus the pipeline time, floored at 0 |
| `worker_failed` | `task_type`, `doc_type` or `profile_id`, `retry_number`, `error_type`; `status=error` | In the handler of an exception | yes | The task is retried (up to 3 retries with back-off); the job is marked error only on the last attempt, so a failed event does not mean the job ended in error |

### 3.4 Pipeline events (`ocr_pipeline`)

| Event | Stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `feature_completed` | `feature` | `feature_id`; `status`; `error_type` on error | At the end of a step | yes | Not written when a step cannot be resolved (config or feature class not found): that step is a failed step with no event |
| `feature_prefetch_completed` | `feature_prefetch` | `feature_id`; `error_type` on error | At the end of the look-ahead run of the next step | yes | The validator look-ahead. A failed look-ahead is logged and the step runs inline |
| `pipeline_completed` | `pipeline` | `doc_type`, `country`, `channel`, `feature_count`, `features`, `segment_count`, `field_count`, `confidence_enabled`, `primary_elapsed_s`, `secondary_extraction_elapsed_s`, `dual_lane_extraction_wall_s`, `validator_elapsed_s`, `secondary_validator_elapsed_s`, `parallel_extract_wall_s`, `confidence_compare_s`, `secondary_confidence_compare_s`, `review_images_total_s`, `primary_retry_count`, `secondary_retry_count`, `validator_retry_count`, `secondary_validator_retry_count`, `failed_step_count` | At the end of the run, also after an aborted step | yes | `status=error` when any step failed. The loop stops at the first failed step. The timing fields are copied from the timings dictionary; those not set for a profile are absent |
| `lane_extraction_completed` | `lane_extraction` | `lane` (`primary` or `secondary`), `profile_id`, `pipeline_group`, `field_count`, `segment_count`, `retry_count`; error variant: no counts, `error_type` | At the end of one extraction lane | yes | `duration_s` is the lane's wall time; the secondary lane exists only in dual-lane configurations |
| `lane_validator_completed` | `lane_validator` | `lane`, `profile_id`, `pipeline_group`, `field_count`, `retry_count`; error variant: no `field_count`, `error_type` | At the end of one validator run | yes | A failed look-ahead is re-run inline, so a job can hold an error event and a success event for the same lane |
| `lane_merge_completed` | `lane_merge` | `lane` (`secondary`), `profile_id`, `pipeline_group`, `field_count`, `override_field_count`, `overlay_non_null_count` | After the second lane was merged into the first | yes | Dual-lane only. `field_count` and `override_field_count` carry the same number (the size of the override scope). No error variant |
| `lane_confidence_compare_completed` | `lane_confidence_compare` | `lane` (`secondary`), `profile_id`, `pipeline_group`, `field_count`, `high_count`, `low_count`, `retry_count` | After the second lane's fields were compared with its validator | yes | Dual-lane only; counts are over the override scope |
| `bbox_detection_completed` | `bbox_detection` | `model`, `segment_count`, `detected_count`, `missed_count` | After the review-box detection | **NO** | Only when box detection is enabled, LOW fields exist and the box model is not a reasoning family. `missed_count` is requested minus detected, and the code requests every eligible field in every segment, so a non-zero value alone does not mean a field was never found. A failure is logged, not evented |
| `review_images_completed` | `confidence_review_storage` | `image_count`, `low_confidence_field_count`; error variant: no `image_count`, `error_type` (always `review_storage_error`) | After the review images were stored | yes | `component` is the storage backend (`local`, `s3` or `azure`), not a fixed text. Not written when no image was annotated (early return) |

### 3.5 Segmentation events (`ocr_pipeline` / `segmentation` or `pdf_render`)

The generic text "segment" hides six emit sites. Which one fires depends on the method that was called.

| Variant | Event and fields | `status` | What it is |
|---|---|---|---|
| Streaming | `pdf_segment_completed`: `dpi`, `layout`, `page_count`, `segment_count`, `segment_bytes`, `input_bytes`, `streaming` (true) | success | The generator that renders pages lazily was exhausted. Used by extraction, by the validator and by the review pass. Its duration covers the consumer's work between pages (the model calls), so it is about the lane's wall time and not a render cost |
| Streaming, split A4 | the same, plus `split_a4_fallback` (true) | success | A two-page A4 pair was stitched into one wide page |
| Streaming, error | the same without `streaming` and without `error_type` | error | An exception inside the generator |
| Multi-page streaming | `pdf_segment_completed` with `streaming` (true) | success or error | The per-form-page mode with custom regions; the error variant has no `error_type` |
| Whole PDF | `pdf_segment_completed`: `split_a4_fallback` (true or false), no `streaming` | success | The whole document at once. As read, no application path calls this method |
| Render | `pdf_render_completed`: `dpi`, `input_bytes`, `page_count`; error variant has `error_type` | success or error | Whole-PDF page rendering. As read, no application path calls it; the event exists in the code but is not expected in a normal job trace |

In the code's catalog both events are listed. An empty search for `pdf_render_completed` on a normal extraction job is therefore not an anomaly.

### 3.6 Model-call events (`llm_proxy`)

| Event | Stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `llm_call_completed` (success) | `llm_call` | `model`, `feature_role`, `model_family` (`gpt4`, `reasoning` or `gemini`), `reasoning_effort` (reasoning family only), `response_format`, `structured_output`, `message_count`, `image_payload`, `rate_limiter_wait_s`, `semaphore_wait_s`, `retry_count` | After one successful attempt | yes | `duration_s` covers the waits and the provider call of this attempt only |
| `llm_call_completed` (error) | `llm_call` | `model`, `feature_role`, `model_family`, `reasoning_effort`, `response_format`, `structured_output`, `error_type`, `retry_count`; `status=error` | After one failed attempt | yes | No wait fields, no `message_count`, no `image_payload`. The event is written for every failed attempt, retried or not |
| `llm_retry` | `llm_retry` | `model`, `feature_role`, `model_family`, `attempt`, `max_retries`, `retry_delay_s`, `error_type`; `status=retry` | After a failed attempt that will be retried, before the wait | yes | No duration. `max_retries` is the number of attempts (3 by default), so at most 2 of these per call. Only rate-limit, timeout, connection and server errors are retried. The delay honours a retry-after header when the provider sends one, and includes random jitter |

Values of `feature_role` found in the code: `primary`, `secondary`, `primary_validator`, `secondary_validator`, `classification`, `bbox_detection`, and `unknown` as the default. The order inside one retried attempt is: the error `llm_call_completed`, then `llm_retry`, then the wait, then the next attempt.

### 3.7 Storage, config and startup events

| Event | Component / stage | Fields | Fires | In code catalog | Notes |
|---|---|---|---|---|---|
| `object_upload` | `s3` or `azure_blob` / `storage` | `operation` (`put_object` or `upload_blob`), `object_bytes`, `bucket` (S3 only) | After an upload | yes | Written for review images and for the input document |
| `object_download` | `s3` or `azure_blob` / `storage` | `operation` (`get_object` or `download_blob`), `bucket` (S3 only) | After a download | yes | Written when a result poll fetches review images; section 6 on its job id |
| `dynamodb_config_read` | `dynamodb` / `config_store` | `operation` (`get_item`), `table`, `config_type`, `config_key` | After a profile or policy read | **NO** | The key is a configuration identifier |
| `dynamodb_feature_config_read` | `dynamodb` / `feature_config` | `operation`, `table`, `partition_key`, `sort_key` | After a feature-config read | **NO** | The keys name country, form, channel and feature; an exact-channel miss followed by a wildcard read gives two events |
| `redis_connection_check` | `redis` / `startup` | `operation` (`ping`), `endpoint` (the masked address, without credentials), `ssl_verify` | At service start | yes | Carries no job id; it is not part of a job trace |

## 4. What the code's own catalog gets wrong

The catalog is a tuple in the latency-baseline script of the service repository. It lists 28 events. Compared with the emit sites:

| Gap | Detail |
|---|---|
| Emitted but not listed (6) | `input_document_upload`, `background_task_scheduled`, `dynamodb_job_acquire`, `dynamodb_config_read`, `dynamodb_feature_config_read`, `bbox_detection_completed` |
| Listed but never emitted | none |
| Component differs | The catalog says `object_storage` for `object_upload` and `object_download`; the code writes `s3` or `azure_blob`. The catalog says `confidence_review_storage` as the component of `review_images_completed`; that text is the stage, and the component is the storage backend |

Consequence: a dashboard or an alert built from the catalog misses six events and can filter on components that no record has. The demo's parity checker compares its own event table with the code and prints the emitted events it does not generate.

## 5. One normal job, event by event (pattern)

ILLUSTRATIVE order for one extraction job through the queue, one dual-lane configuration, polling twice. Times are not shown; this is the order of writing.

| # | Event | Side |
|---|---|---|
| 1 | `api_submit_received` | API |
| 2 | `dynamodb_job_create` | API |
| 3 | `object_upload`, then `input_document_upload` | API |
| 4 | `celery_dispatch` | API |
| 5 | `api_submit_completed` | API |
| 6 | `dynamodb_job_read` (once or twice), `worker_started`, `dynamodb_job_started` | Worker |
| 7 | `dynamodb_feature_config_read`, `dynamodb_config_read` (resolution of the first step) | Worker |
| 8 | `llm_call_completed` per segment, `llm_retry` where needed | Worker |
| 9 | `pdf_segment_completed` (streaming) per lane, per validator and per review pass; `lane_validator_completed`; `feature_prefetch_completed` | Worker |
| 10 | `lane_extraction_completed` (two), `lane_merge_completed`, `feature_completed` | Worker |
| 11 | `lane_confidence_compare_completed`, `bbox_detection_completed`, `object_upload` per review image, `review_images_completed`, `feature_completed` | Worker |
| 12 | `pipeline_completed`, `dynamodb_job_done`, `worker_completed` | Worker |
| 13 | per poll: `api_result_lookup`, `dynamodb_job_read`, `api_result_completed` (and `object_download` per review image on the last poll) | API |

## 6. Free-text log families that a triage reads

Events never replace these lines: the page size, the segment layout, the failure of a segment and the token budget exist only here. Patterns below use placeholders; they are not real lines. The worker logs at level INFO by default, so lines the code writes at debug level (for example the rate-limit wait text and the retry-after note) are not in the logs.

| Family | Level | What it carries | Use in a triage |
|---|---|---|---|
| `[Segmenter] page=<n> grid=<cols>x<rows> overlap=<p>% -> <k> segments (page: <w>x<h>, seg avg: <w>x<h>)` | INFO | Page index, grid, overlap, segment count, rendered page size, average segment size | Input parity: the page size says whether two runs saw the same pixels. It repeats per lane, validator and review pass |
| `[Segmenter] page=<n> custom=<k> regions dpi=<d> (page: <w>x<h>)` | INFO | The same for custom-region layouts | Same use |
| `[Segmenter] Page <n> (...) would render to <px> px (> <limit> limit); retry <r> at dpi/2=<d>` | WARNING | A page too large for the render budget; the DPI is halved and the render retried | The DPI differs from the configured one |
| `[Segmenter] FALLBACK: 2-page A4-portrait PDF detected (pages: ...)` | WARNING | The stitching path for a two-page A4 pair | Explains a changed page size; three emit sites |
| `[Segmenter/multipage] ...` | INFO and WARNING | Per-form-page mode summary; a region whose page index is out of range is skipped | Fewer segments than expected |
| `[V3] <job>[<doc>]/<segment>: <n> fields, <w>x<h> px, image_bytes=<b>, memory=<m>` and the following `building prompt` and `prompt_ready` lines | INFO | One segment's start, prompt size and process memory | Which segment, how big, how much memory |
| `[V3] <job>[<doc>]/<segment>: <n> fields in <s>s` | INFO | A segment finished | Per-segment wall time |
| `[V3] <job>[<doc>]/<segment>: FAILED - <exception text> (<s>s)` | **ERROR** | A segment failed and was swallowed: its fields are empty and the step goes on | The silent-failure signal; the exception text can contain model messages, so never paste it. Whole-document variants carry `whole-doc` in the text |
| `[V3] Pydantic validation failed (...), returning raw` and `normalise_with_contract_model=True but no schema class` | WARNING | The contract-model normalisation could not run | Values returned as raw strings |
| `[LLM] Client initialised - base_url=... model=... family=... timeout(...)` | INFO | The address and model of a client | Names an address: never paste |
| `[LLM_TRACE] about to call model=... family=... payload_bytes=... image_blocks=... memory=...`, then `entering request call after wait: rate_limit_wait_s=... semaphore_wait_s=...`, then `completed in <s>s result_type=...` | INFO | One model call's size, waits and result type | Waits in text form; process memory for out-of-memory suspects |
| `[LLM] reasoning usage - effort=<e> total_budget=<n> completion=<n> reasoning=<n> output=<n> finish=<r>` | INFO | The token use of a reasoning-family call | `output=0` or `finish=length` means the budget was consumed by hidden reasoning |
| `[LLM] Reasoning model output was TRUNCATED (finish_reason='length') ...` | exception text | Raised, then caught by the segment catch | Appears inside the `[V3] ... FAILED` line, not as its own line |
| `[LLM] Attempt <a>/<n> failed (<ErrorClass>: ...) - retrying in <s>s` | WARNING | The text twin of `llm_retry` | Same facts; the error text may be long |
| `[Extraction] Starting`, `[Extraction] Completed: <n> fields`, `[Extraction] Lane B crop error: null Lane B results will not clear Lane A for <field names>` | INFO, WARNING | Step boundaries; the protected-field rule after a failed second-lane crop | The warning shows a Lane B crop failed; it names fields, not values |
| `[Confidence] Starting`, `Prefetch: ...`, `Validation complete: HIGH=<h> LOW=<l> total=<t>`, `LLM bbox detection complete: ... segments=<s> requested=<r> detected=<d> missed=<m>` | INFO | Confidence step progress and totals | The HIGH and LOW totals; the box counts |
| `[Confidence] bbox_model=<m> is a reasoning model; skipping review images` and `[Confidence] Parallel bbox detection failed ...; skipping review images` | WARNING, ERROR with traceback | Review images were skipped | Missing review images with good values |
| `[Confidence] Uploaded review image to S3: ...` and `S3 upload: ...` | INFO | A storage address with bucket and key | Names resources: never paste |
| `Pipeline started: job=... features=...`, `Executing feature ...`, `Feature ... completed in <s>s`, `Pipeline aborted at step ...`, `Look-ahead prefetch for ... failed - will run inline`, `Pipeline completed: job=<id> elapsed=<s>s steps=<n> fields=<n>` | INFO, WARNING, ERROR | Executor boundaries | `Pipeline completed` is one of the six trace-tool markers |
| `Task received: job=... pdf_size=... retry=<n>/<max> memory=...` and `Job <id> completed in <s>s - <n> fields (celery task)` | INFO | Worker boundaries | Size and memory; the retry number |
| Duplicate and recovery lines: `treating as duplicate`, `previous worker presumed dead, re-executing (recovery <n>/<max>)`, `exhausted <max> recovery attempts - marked error` | INFO, WARNING, ERROR | Redelivery handling | A worker died mid-job, or a duplicate delivery was blocked |
| `Dispatching job to Celery worker: ...` and `Input document uploaded to S3: job=... bucket=... key=...` | INFO | Submit boundaries; the second names bucket and key | Never paste |
| The task-queue library's own success line, which would hold the result | INFO | The return value, truncated | The reason the stored result needs a separate read (page 3) |

## 7. Fields by meaning

| Meaning | Fields | Caution |
|---|---|---|
| Time spent | `duration_s`; `queue_wait_s`; `pipeline_elapsed_s`; `worker_overhead_s`; `primary_elapsed_s`, `validator_elapsed_s`, `parallel_extract_wall_s`, `dual_lane_extraction_wall_s`; `retry_delay_s` | Mixed clocks: `queue_wait_s` compares two processes' wall clocks, the others are measured inside one process |
| Waiting inside a call | `rate_limiter_wait_s`, `semaphore_wait_s` | Success events only; they are part of `duration_s` |
| Retries | `retry_count`, `primary_retry_count`, `secondary_retry_count`, `validator_retry_count`, `secondary_validator_retry_count`, `attempt`, `max_retries`, `retry_number` | `retry_number` is the task-queue retry of the whole task; `retry_count` is the cumulative model-call retries of one lane object; `attempt` and `max_retries` belong to one call |
| Size | `file_size_bytes`, `payload_bytes`, `object_bytes`, `result_bytes`, `input_bytes`, `segment_bytes`, `message_count` | Bytes, not pixels |
| Count of work | `feature_count`, `segment_count`, `page_count`, `field_count`, `image_count`, `detected_count`, `missed_count`, `low_confidence_field_count`, `low_confidence_image_count`, `failed_step_count` | `field_count` means different things per event (a lane, a validator, the pipeline) |
| Confidence | `high_count`, `low_count`, `confidence_enabled` | Counts over the override scope on the lane compare event; the whole-job totals are in the `[Confidence]` text line |
| Merge | `override_field_count`, `overlay_non_null_count` | 0 of n means the second lane returned nothing for its scope |
| Model | `model`, `model_family`, `reasoning_effort`, `feature_role`, `response_format`, `structured_output`, `image_payload` | The family is chosen by the model name prefix; a model outside the prefix list takes the non-reasoning path (Case AY) |
| Layout | `dpi`, `layout`, `split_a4_fallback`, `streaming` | `layout` is the segment configuration name |
| Identity of config | `profile_id`, `pipeline_group`, `config_type`, `config_key`, `partition_key`, `sort_key` | Identifiers, not values; they can name a country or a form |
| Outcome | `status`, `error_type`, `error_present`, `result_status`, `found`, `execution_mode` | `error_type` is a class name only |
| Resource names | `table`, `bucket`, `endpoint` | Real resource names; they stay in the private evidence folder |

## 8. Gaps to remember

- A result poll writes its events with the job id inside the event object, but the job context is bound only at submit and at worker start, so the envelope `job_id` of a poll record is `-` as read from the code. A text search on the id still matches them; a search on the top-level key may not. An `object_download` written during a poll carries no id at all, as read, so it cannot be found by id. This was read from the code, not observed on a live job.
- The retention check, the broker and platform metrics, the provider's own queueing and the real route of a call are not application events (page 3).
- The classification worker writes `worker_started`, `worker_completed` and `worker_failed`, but no pipeline events.
- The PH eKYC service is a different stack with no job id in its lines; its provider events and configuration-load line are described on page 3 and in Appendix C.
- The demo generates most of these events and none of the object-store events, the config reads, the broker check or the classification events (page 9).

## 9. What this page could not verify

- No live log was read. Whether a deployed environment emits every event, and whether the deployed build equals develop, is not known from the repository.
- The behaviour of the task-queue library's truncation of its success line was not read.
- Clock skew between the API and the worker was not checked, so the exactness of `queue_wait_s` is unknown.
- Which paths call the whole-PDF render and segment methods was checked in the application code only; tests and evaluation code can call them.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | [[9. Live Demo: The Trace Triage Demo Repo]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Triage Decision Rules]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Triage Decision Rules

# Appendix E: Triage Decision Rules

Navigation: Previous: [[Appendix D: Event and Field Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "what do I do next with this report", "may I write this bucket", "when must I stop and ask", "what must I record", "how do I prove that a failure is not reproducible" and "which bucket goes with which track". It separates three kinds of statement: rules written in the repository (the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md`, the shared instructions file `.github/copilot-instructions.md`, the project's bug-fix profile and the scenario templates of the project's case templates folder), guidance of this series, and choices made only for the demo. All were read on 2026-11-27. The decision flow below is a reading order built by this series from those sources; it is not an algorithm in the repository and several of its questions are answered by the same trace. The repository documents no triage time-box; any time in this series is ILLUSTRATIVE. Never add document values, job ids, ticket ids, account ids, log group, table or bucket names, or host names when you use these rules in a note.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in an agent file, the shared instructions, a script or a scenario template, and checkable there | `[RULE]`, "the agent says" |
| Series guidance | Our advice; a team may change it | `[GUIDANCE]` |
| Demo choice | Made only for the synthetic demo; the repository documents none of them | `[DEMO]`, SIMULATION |

## 2. The decision flow

```mermaid
flowchart TD
  R["Report arrives"] --> I{"Job id and environment known?"}
  I -->|no| Q1["Ask the reporter and record what is missing"]
  I -->|yes| T["Save the trace and the stored result"]
  T --> F{"Events found?"}
  F -->|no| E{"All three environments tried?"}
  E -->|no| T
  E -->|yes| X["Rerun the document on UAT and use the new job id"]
  X --> T
  F -->|yes| O["Fetch the original and hash it"]
  O --> M{"Original shows the reported field and matches the reporter's copy?"}
  M -->|no| Q2["data_gt: ask for the file or a correct id"]
  M -->|yes| C["Snapshot the deployed config"]
  C --> P{"Reproduced on the deployed build with the original bytes?"}
  P -->|"no, N of N pass"| N["not_reproducible: close with the proof and our own job id"]
  P -->|yes| B["Name a bucket with its evidence, or unknown with the list of what was checked"]
  B --> K{"Which workflow?"}
  K -->|"model or infra"| H["Record and hand off to the owner"]
  K -->|"value wrong"| A["accuracy track"]
  K -->|"shape or type wrong"| CT["contract track"]
  K -->|"deterministic fault"| D["defect track"]
```

How to read it:
- Every box before "Name a bucket" is read-only. Nothing in the flow writes outside the case folder.
- A loop is allowed only on the "events found" question: another environment, then a rerun. A rerun creates a new job; the old one is not recovered.
- The flow ends in a record, not in a fix. "Unknown with the list of what was checked", "not reproducible with the counts" and "hand off" are finished triages.

## 3. The rules

### 3.1 Repository rules `[RULE]`

| # | Rule | Source |
|---|---|---|
| 1 | Put the job id in the case at once, because DEV and UAT logs and job records expire | BU Bugfix agent, Phase 0 |
| 2 | Find the environment; ask if unknown; a UUID not found in DEV is often a UAT job | The same |
| 3 | Save the trace with the stored result, the day the ticket arrives; use `--label` per job when a ticket has several, or the second run overwrites the first | The same |
| 4 | If the single sign-on session has expired, ask the user to log in and wait; skip the trace only if the user says so, with a recorded reason; never disable certificate verification | The same; shared instructions |
| 5 | Fetch the original document from the object store, always, even when the ticket or the user already supplied an image; keep the bytes unchanged; rename an extension-less object by its real format (rename only, never convert); record file name, size and SHA-256; keep the reporter's copy as a separate file and compare hash and dimensions | The same (step `p0_document`) |
| 6 | Never quote document contents or values in chat, tickets or knowledge notes | The same; shared instructions |
| 7 | Case folder layout: the record, the hand-off note, a data folder (the original and a one-row ground-truth file only) and an evidence folder; scratch scripts, logs and value dumps go to a scratch folder under `/tmp` | The same |
| 8 | Snapshot the deployed config read-only before any change | The same (step `p0_config`) |
| 9 | Classify with `case.py update --root-cause <bucket> --track accuracy\|contract\|defect`; the tool checks each value against its own list and does not check that a bucket fits a track | The same; `case.py`, `cases.py`, `case_workflow.py` |
| 10 | Reproduce on the deployed config with the original uploaded bytes and the production page size before changing anything; a defect needs a failing unit test on the base branch first | The same (parity, defect track) |
| 11 | A report that cannot be reproduced and has no changed input is closed with our own job id on the UAT API, after N of N repeats | Scenario template for a not-reproducible case |
| 12 | If the stored record has expired, rerun the reporter's document through the UAT API, use the new job and record its id; never skip | The agent, UAT retest step |
| 13 | Consumer- or BU-facing choices (empty value, type change, behaviour for stored jobs) are asked and recorded; if the user is unavailable, take the safer default, mark it `default` and list it as an open item | Shared instructions; agent, start procedure |
| 14 | Ask before push, pull request, database write, deploy, delete, Jira comment or status change, email, scheduler load | Shared instructions |
| 15 | Never publish document values, customer data, tokens or credentials; job ids stay out of tracked documents and agent files | Shared instructions |
| 16 | No approval claim from a smoke, one document or a local run | Shared instructions |
| 17 | Production access is read-only: logs, object reads and table reads; never a write from this workflow | The project's bug-fix profile (text of the production entry) |
| 18 | The field-diagnostic loop on the accuracy track stops after 3 rounds, with a negative result recorded and the user asked | The agent, plan phase |
| 19 | "Not our change" is allowed only when the proof matrix of section 6 is complete; never write "the model is wrong" or "the provider is at fault" without confirmation | Scenario template for a repeated UAT failure |
| 20 | Do not push or restore config to "fix" a failure during a proof; it destroys the evidence | The same |

### 3.2 Series guidance `[GUIDANCE]`

| # | Guidance | Where it is explained |
|---|---|---|
| 1 | Ask the reporter for the id copied from the response, the environment and time, the field name, the original file, the repeat behaviour and what changed | Page 4; Appendix A |
| 2 | First-hour targets (5, 10, 10, 5 and 10 minutes for id, trace, original, config snapshot and first bucket or question) are ILLUSTRATIVE and unmeasured; if a stage misses its target, record why and ask, do not skip | Page 4 |
| 3 | A bucket is a claim; write it only with its evidence, or write `unknown` with the checked list | Page 6 |
| 4 | Wording: "not caused by a change in our code or configuration" is the strongest allowed sentence when the matrix is complete | Page 6 |
| 5 | Read the page-size line of the segmenter before concluding anything about a model | Pages 5 and 8 |
| 6 | Print counts, hashes, field names and event names; never values | Page 3 |
| 7 | Compare latency only with an identical execution contract; otherwise write "not comparable" | Page 7 |

### 3.3 Demo choices `[DEMO]` (SIMULATION)

| Choice | Value | Where it lives |
|---|---|---|
| Queueing share that makes the "model calls queued" hypothesis SUPPORTED | at least 25 percent of summed call time and a largest single wait of at least 1.0 second | Demo detection rule |
| What counts as a retry storm | at least 3 jobs and 30 percent of the file with retries | Demo detection rule |
| What counts as two build shapes | at least 2 jobs per shape | Demo detection rule |
| Same pixels or not | page-size ratio of 4/3 with a tolerance of 0.02 | Demo detection rule |
| Verdict names SUPPORTED and PARTIAL | A hypothesis needs evidence lines; PARTIAL gives exit code 3 | Demo; not a repository term |

The repository documents none of these numbers. Do not carry them into a real triage.

## 4. Stop and ask

| Situation | Stop, and ask whom | Basis |
|---|---|---|
| No job id and no way to find one | The reporter, with the intake form | Agent: ask if missing |
| Environment unknown | The reporter | Agent |
| Single sign-on expired | The user: log in and wait | Agent; shared instructions |
| Original-store prefix empty for the job | Try the other prefix, then the user | Agent |
| The original does not show the reported field, or its hash differs from the reporter's copy | The reporter, for the file or a correct id | Scenario template for a waiting case; for a not-reproducible case |
| The expected value is missing or contradictory | The reporter (the case waits; no bucket yet) | Scenario template for a waiting case |
| A consumer- or BU-facing choice | The user, with options and your recommendation | Shared instructions |
| Any write, deploy, push, ticket or mail action | The user, one action at a time | Shared instructions |
| Another session owns the branch or worktree | The user; never force, reset or clean it | Agent, git step |
| Three diagnostic rounds without a result | The user: keep as known failure, change lever, or ask the model owner | Agent, plan phase |
| The evidence points to the model or the platform | The owner of that area; this workflow ends in a record | Agent bucket table |
| The proof matrix has an empty row | Nobody yet: write `unknown` or a recheck, not "not our change" | Scenario template |
| The user is unavailable for a decision | Nobody: take the safer default, mark it `default`, list it as an open item | Agent, start procedure |

## 5. What to record at each step

| Step | Record | Where | Never record |
|---|---|---|---|
| Job id and environment | The id and the environment name | The case record, private | The id in tracked documents |
| Trace | Events file name, event count, the six marker counts, field and non-null counts, features and channel, profile ids, page size, per-segment times, merge counts, HIGH and LOW totals, retries, waits, failed segments | The case's evidence folder | Any real log line copied into a ticket or chat |
| Stored result | The scratch file name and the counts | Scratch folder under `/tmp` | Values; the file itself in git |
| Original | File name, size, SHA-256, extension, match with the reporter's copy | The case record | The image content |
| Config snapshot | The backup folder name and the item counts | The case's evidence folder | Values of config in a ticket |
| Classification | Bucket, track, the evidence for it, what was ruled out, what was not checked | The case record | A bucket without its evidence |
| Reproduction | N of N repeats, the build, the date, our own job id | The case record | One passing run as proof |
| Decision | Who, when, what, with the counts; a no-ship result is a decision | The case record | An approval claimed from a smoke |
| Open items | Defaults taken, missing artifacts, blocked steps | The hand-off note | |

## 6. Proof matrix for "not reproducible" and "not our change"

Source: the scenario templates for a case that passed UAT and fails again (S25) and for a not-reproducible case (S04), read on 2026-11-27. The matrix has two layers: ten dimensions compared between the pass (T0) and the failure (T1), and a determinism test.

| # | Dimension | How it is captured | Identical? |
|---|---|---|---|
| 1 | Code build | The deployed commit, build id or image tag | |
| 2 | Bundled profile: prompts, hints, crops, postprocess rules | Profile item and its hash; `config_snapshot.py` backup then diff | |
| 3 | Feature configs: models, validator, reasoning effort, thresholds, override scope | The feature-config items of the country and form | |
| 4 | App config and environment switches | App-config snapshot (PH), or the tables above (JP) | |
| 5 | Input document | The original object's size and SHA-256 against the hash recorded at T0 | |
| 6 | Request shape | Channel, document type, features, page size and crops in the two traces | |
| 7 | Models actually called | Model names and per-call timings in the trace events | |
| 8 | Execution health | Retries, timeouts, 429 or 5xx, latency, failed documents, side by side | |
| 9 | Determinism | The same document and config, N repeats on UAT now and on a pinned local run | |
| 10 | Provider or platform | Provider status, proxy, quota, identity, network: the answer of the platform or provider side, with a link or ticket; never a guess | |

Verdict (rows 1 to 7 first, then the repeat results):

| Rows 1 to 7 | UAT repeats now | Local pinned run | Verdict | Bucket | Next action |
|---|---|---|---|---|---|
| All identical | fail | pass | The path differs from local | `infra` | Ask the platform and proxy teams |
| All identical | fail | fail | Model-side behaviour is unstable for this document | `model` | Record the rate; a new ticket for a model or prompt lever |
| All identical | pass | pass | Intermittent; the failure was not reproduced | `not_reproducible` | Report the rate; close with a UAT job id; keep watching |
| All identical | pass | not run | Recovered; a transient outage | `infra` | Record the incident window |
| Any row differs | any | any | Something changed on our side: drift | `config` or `code` | Treat the difference as the finding |
| Input hash differs | any | any | A different file was sent | `data_gt` | Ask which file; keep the original as golden source |

Rules around the matrix `[RULE]`:
- Minimum counts for the determinism row: at least 10 UAT repeats on the reporter's document and at least 5 pinned local runs; report counts (exact, wrong, blank, HIGH, LOW), not values.
- Normalise volatile keys (update times, version counters) before comparing item hashes, and say which keys were ignored.
- Without a T0 record, say "no T0 snapshot; compared with the recorded expectation" and lower the claim.
- Another ticket's push to the shared UAT items is the most common hidden change: read every config backup between T0 and T1 before claiming "no change".
- One passing run proves little because model output is not deterministic; use rates for both T0 and T1.
- Write all times with their zone; the object timestamp and the job time are different clocks.

For a plain not-reproducible report (no earlier pass), the proof is the N of N repeat counts on the deployed build (for example 5 of 5 or 10 of 10), the build compared, and our own UAT job id, recorded in the case.

The allowed and the forbidden sentences:

| Allowed | Not allowed |
|---|---|
| "The build, profile, feature configs and input are identical between T0 and T1; the repeat counts are ...; the remaining differences are outside our controlled inputs" | "It is not our change" with an empty row |
| "Not caused by a change in our code or configuration" | "The model is wrong" or "the provider is at fault" without confirmation |
| "Cannot reproduce on this build: N of N repeats return the expected value" | "Cannot reproduce" with one run |

## 7. Buckets and tracks mapped

The case tool validates two lists separately. Ten bucket values and three tracks:

| Tool value (`root_cause`) | Agent table row | Track it normally goes with | Evidence that must exist first | Fix lives in |
|---|---|---|---|---|
| `config` | config | `accuracy` | Reproduced on the deployed config; crop and page size seen in the trace; a controlled A/B improves the field | Bundled profile or feature config |
| `prompt` | config (hint wording) | `accuracy` | The same, with wording as the lever | The profile's hints or prompt |
| `crop_region` | config (crop bands) | `accuracy` | The same, with a crop or DPI as the lever | The profile's regions |
| `postprocess` | postprocess | `accuracy` | Raw lane output right, only the format differs; a deterministic rule fixes every document checked | `postprocess_rules` |
| `code` | code | `defect` or `accuracy` | The step ran and the result is wrong; a failing unit test on the base branch | Python plus a unit test |
| `code` with contract track | code (contract) | `contract` | Value right, shape or type wrong for the consumer; stored record and API response compared | API boundary behind a per-form feature-config key |
| `data_gt` | data_gt | none (a ground-truth or BU decision) | The original differs from the reporter's copy, does not show the field, or the ground truth is wrong | Ground truth, or a BU decision |
| `model` | model, infra | none (not this workflow) | Fails on identical inputs on the deployed build and on a pinned local run, or a probe shows the model cannot read it | An owner ticket |
| `infra` | model, infra | none (not this workflow) | A change in timeouts, provider, cached config or build skew, shown by events or the proof matrix | The platform owner |
| `not_reproducible` | not in the table | decided case by case | N of N repeats on the deployed build return the expected value | Nothing; close with our own job id |
| `unknown` | not in the table | decided case by case | A written list of what was checked and what was proven | A human decision |

Tracks:

| Track | What the report is | First proof | After the proof |
|---|---|---|---|
| `accuracy` | A value is wrong and config or rules might fix it | Reproduce on the deployed config with the original bytes at the production page size | Levers cheapest first: hint, postprocess, crop or DPI, second lane, model or effort, code |
| `contract` | The value is right; the consumer needs another shape or type | Compare the stored record with the API response | Two or three design options with blast radius; shape at the API boundary; consumer-facing choices asked and recorded |
| `defect` | A deterministic code fault | A failing unit test on the base branch | Fix, one end-to-end run, a small regression sample |

Notes:
- There is no `contract` bucket: a contract problem is root cause `code` with track `contract`.
- A missing track is read as `accuracy`.
- The only track-specific check of the case tool is that a contract case with the decisions step marked done must hold at least one recorded decision.
- Model and infra findings leave the workflow: the output is a record and a hand-off.
- `prompt` and `crop_region` are more exact labels than `config`; use `config` when the lever is a general profile or feature-config item.

## 8. Quick decision table

| Question | Answer |
|---|---|
| The report has no job id. What now? | Ask with the intake form; do not start analysing a guess |
| The trace tool prints "not found" in DEV | Try UAT and production; if none, rerun the document on UAT and use the new id |
| The reporter's screenshot looks clear but the service's value is wrong | Compare the original with the screenshot by hash and size first |
| May I write a bucket after reading the trace only? | Only as a hypothesis; the label needs its evidence |
| One repeat passes. Can I close as not reproducible? | No; N of N repeats, the build, and our own job id |
| The job is `done` with null fields and no error | Look for the `[V3] ... FAILED` line and error model-call events; then the stored result |
| Two latency numbers differ by 40 percent | Compare the execution contract first; write "not comparable" if it differs |
| The cause is the model or the provider | Record it and hand it off; do not write that they are at fault without confirmation |
| May I paste a log excerpt into a ticket? | Counts, event names, field names; no real lines, no values |
| May I move the Jira status after a good trace? | No; a trace is not an approval, and a status change needs the user's confirmation |
| The user is away and a consumer-facing choice is open | Take the safer default, mark it `default`, list it |

## 9. What this page could not verify

- The decision flow is series guidance. The repository has the Phase 0 steps and the scenario templates, not this diagram.
- Whether the production login is read-only at the cloud level was not verified; the profile text states the rule.
- No triage time-box exists in the repository; none is given here except the ILLUSTRATIVE targets of page 4.
- The scenario templates are local and git-ignored in the project; a team that does not have them cannot check section 6 against its own copy.

---

Related: [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[7. Latency and the Execution Contract]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Event and Field Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Triage Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the trace triage demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number and every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every job id, value and timing in the demo is invented (SIMULATION); the lesson is the shape of each answer and the exit code, not the numbers. Do not give the answer before the user has tried. If a user's output differs, check the seed (default 11), the Python version and whether a tool was edited, then run `python3 -B tools/capture_expected.py --check`.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `trace_triage_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 75 minutes for all five exercises, 10 to 20 minutes each.

Work in the `trace_triage_demo/` folder. The tools read invented logs generated in memory; they write nothing unless you ask (`gen`, `--events-out`). Do not edit the tools. If you want to change a number, copy the folder to `/tmp` first.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). To see an exit code, run `echo $?` right after a command; it is half of every answer here. All numbers are SIMULATION. Page references: the method is pages 4 to 7, the demo is page 9, the options are in [[Appendix C: Command Reference]].

## Exercise 1: rebuild a timeline from completion events

**Goal.** Practice page 5: events are written at completion with `duration_s`, there are no start events, and a timeline is a reconstruction.

**Steps.**

1. Read the trace of a healthy job, including the stored result:

```
python3 -B tools/run_demo.py trace --scenario healthy --result
```

2. Answer, from the output only:
   - a. Which job id was read, how many records belong to it, and how many records with `job_id` `-` were excluded?
   - b. How long did the job wait for a worker?
   - c. Which extraction lane ended last, at what time (seconds from the first record) and after how long?
   - d. Did the validator look-ahead cost wall time? How do you know?
   - e. What is the difference between "worker wall time" and "pipeline", and what does the table call it?
   - f. Why is there no `pdf_render_completed` row?
   - g. How many fields does the stored result hold, how many are non-null?

3. Write the events file the way the real tool does and count its lines:

```
python3 -B tools/run_demo.py trace --scenario healthy --events-out /tmp/ex1_events.txt
python3 -c "print(len(open('/tmp/ex1_events.txt').read().splitlines()))"
```

   - h. What does the number equal, and why does `wc -l` print one less?

4. Read the same situation with another seed and compare:

```
python3 -B tools/run_demo.py trace --scenario healthy --seed 12
```

   - i. Which lines differ, and what does that say about the numbers on this page?

## Exercise 2: "done" with empty fields, two ways

**Goal.** Practice the trap of page 5: a failed segment is caught per segment, logged, and returns no fields; the job can end `done` and the lane event can say `success`.

**Steps.**

1. See what the real trace tool would print for a job with a failed segment:

```
python3 -B tools/run_demo.py trace --scenario silent_segment_failure --markers
```

   - a. How many matches does the `error` marker have, and what does it show as its first match? Which segment failed and why? Can you tell from this output?

2. Read the full trace and the hypotheses:

```
python3 -B tools/run_demo.py trace --scenario silent_segment_failure --result
python3 -B tools/run_demo.py detect --scenario silent_segment_failure
```

   - b. Which segment failed, in which role, and in which failure category?
   - c. What are the lane's `status` and `fields` for `extraction:primary`, and why does the detect output call `field_count` "a hint only"?
   - d. How many stored fields are null? What is the `pipeline_completed` status and `failed_step_count`?
   - e. Which `root_cause` candidates does the tool offer, and what does each still need?

3. Now the other failure of this kind:

```
python3 -B tools/run_demo.py trace --scenario truncated_validator --result
python3 -B tools/run_demo.py detect --scenario truncated_validator
```

   - f. How many segments failed, which role, and what category? Which line in the output shows that the model spent its whole budget on hidden reasoning?
   - g. How many validator values are null in the stored result, and how many fields are null in the primary result? Which confidence counts follow?
   - h. Why does the tool write "not the comparator" under "still needed"?

## Exercise 3: a window explains a job only if the job shows it

**Goal.** Practice page 6: a fleet pattern (retries, build skew) is evidence about a job only when the job itself carries it.

**Steps.**

1. Run the retry-storm detection for the default job, then for every one of the ten jobs and note the exit code and the rules:

```
python3 -B tools/run_demo.py detect --scenario retry_storm
for n in 01 02 03 04 05 06 07 08 09 10; do python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-00$n > /dev/null; echo "sim-job-00$n exit $?"; done
```

   - a. Which jobs exit `3`, and what does the conclusion say for them?
   - b. For the default job, which two rules are supported, and what is the difference between R04 and R05 as evidence?
   - c. The default job shows `retry_count max 4`. Does that mean one call was retried four times? Which two jobs show a higher maximum?
   - d. The tool lists "the provider side is not logged". What would you ask for, and what wording does the tool suggest instead of "the provider is at fault"?

2. Build skew, in the same way:

```
python3 -B tools/run_demo.py detect --scenario build_skew
python3 -B tools/run_demo.py detect --scenario build_skew --job sim-job-0008
python3 -B tools/run_demo.py trace --scenario build_skew
```

   - e. How many shapes of events are in the file and which jobs are in each? What is different in the trace of a shape-1 job (look at the lanes and the segment rows)?
   - f. What does the logged shape prove about the images that ran, and what is the next check?

3. Capacity against model speed:

```
python3 -B tools/run_demo.py detect --scenario queue_backlog
python3 -B tools/run_demo.py detect --scenario queue_backlog --job sim-job-0001
python3 -B tools/run_demo.py detect --scenario high_semaphore_wait
```

   - g. For the default `queue_backlog` job, what is `queue_wait_s` against `pipeline_s`? What does the first job (`sim-job-0001`) get?
   - h. What does the waiting share of 56 percent in `high_semaphore_wait` mean for a latency comparison with another run?

## Exercise 4: three lookup problems and a safe report

**Goal.** Practice pages 1 and 4: a missing trace, a wrong environment and a wrong job id are lookup problems, not causes; the report that leaves the folder carries no value and no real id.

**Steps.**

1. Expired logs:

```
python3 -B tools/run_demo.py trace --scenario expired_logs --result
python3 -B tools/run_demo.py detect --scenario expired_logs
python3 -B tools/run_demo.py trace --scenario expired_logs --job sim-job-0011
```

   - a. What are the exit codes of the three commands? What does the detect output say about the other jobs in `dev` and about the retention period?
   - b. What is the tool's next step, and why must the new job id become the evidence?

2. A wrong environment:

```
python3 -B tools/run_demo.py trace --scenario wrong_environment
python3 -B tools/run_demo.py detect --scenario wrong_environment
python3 -B tools/run_demo.py detect --scenario wrong_environment --env uat
```

   - c. In which environment is the job, and what are the exit codes? Once found, is there a red flag? What does that say about "found" against "explained"?

3. A wrong job id, and the claim:

```
python3 -B tools/run_demo.py detect --scenario wrong_job_id
python3 -B tools/run_demo.py detect --scenario wrong_job_id --claim-doc-type sim_form_b
```

   - d. Which rule fires for the first command and which candidate does it name? Why does the second command report no red flag, and what does that show about what the tool can know?

4. Print the masked report for the retry storm and one with no trace:

```
python3 -B tools/run_demo.py report --scenario retry_storm
python3 -B tools/run_demo.py report --scenario expired_logs
```

   - e. How is the job named? Which two artifacts are "NOT DONE", and why can the tool never do them? What is the exit code of the report with no trace?

## Exercise 5: latency the honest way

**Goal.** Practice page 7: nearest-rank p95, the n=5 trap, and a verdict before any delta.

**Steps.**

1. By hand: the nearest-rank p95 of the five ILLUSTRATIVE values 18.2, 19.5, 21.0, 22.4, 41.0, and then with 41.0 replaced by 22.9. Write down `ceil(0.95 * n) - 1`. Then check:

```
python3 -B tools/run_demo.py latency p95 --values 18.2 19.5 21.0 22.4 41.0 --swap 41.0 22.9
```

   - a. What are the two p95 values and the index used? What does the warning say?

2. Twenty ILLUSTRATIVE values, one outlier:

```
python3 -B tools/run_demo.py latency p95 --values 17.1 17.4 17.6 17.8 18.0 18.1 18.3 18.5 18.6 18.8 19.0 19.1 19.3 19.5 19.8 20.0 20.4 20.9 21.5 38.0
```

   - b. Which value is p95, what is the maximum, and why is there no warning now?

3. Predict the verdict and exit code, then run each pair:

```
python3 -B tools/run_demo.py latency runs
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_same
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
python3 -B tools/run_demo.py latency compare --base base5 --cand base5_nocontract
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_otherset
python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_slow
python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_retries
```

   - c. For each pair: verdict, the identity item that decided it (if any), the exit code, and whether a delta is printed.
   - d. In the last two pairs the verdict line says `PASS` and the exit code is `1`. Explain.

4. Where does the time go when the contract differs?

```
python3 -B tools/run_demo.py latency stages --run base5
python3 -B tools/run_demo.py latency stages --run cand5_conc4
```

   - e. Compare the mean pipeline time and the summed semaphore wait per job. What does the extra time look like, and which sentence of page 7 does this support?

## Answer key (SIMULATION)

All values were produced by running the commands on 2026-11-27 with Python 3.12.4 and the default seed 11. They are invented.

### Exercise 1 (SIMULATION)

- a. Job `sim-job-0002` in `dev`; 141 records (18 from `sim-api-release`, 123 from `sim-worker-release`); 2 records with `job_id` `-`, written before the id is bound, not attributable and excluded.
- b. 0.73 s ("queue wait (worker_started)", from 0.00 to 0.73).
- c. `extraction lane: primary`, ending at 14.10 s after 13.25 s ("longest extraction lane").
- d. No: "validator look-ahead ended 1.4 s before extraction: it ran in parallel and cost no extra wall time". The look-ahead ends at 12.66 s, extraction at 14.10 s.
- e. Worker wall time is 16.53 s and the pipeline is 16.32 s; the table calls the difference "overhead 0.21 s" (16.53 minus 16.32).
- f. The extraction path renders pages inside the segmentation generator; that event comes from the whole-list path only (the tool says it read this from the code, not observed live). The streaming segmentation pass durations include the segment model calls.
- g. 48 fields, 48 non-null, 0 null; confidence HIGH=44, LOW=4; `pipelineErrors=0`.
- h. 141: one line per record of the job. The file has no trailing newline, so `wc -l` prints 140.
- i. With `--seed 12` the records are 144 (21 and 123) and the span is 23.0 s instead of 141 records and 18.0 s; the structure is identical. Ids, durations and counts depend on the seed; the shape of the answer does not. Quote the shape, not the numbers.

### Exercise 2 (SIMULATION)

- a. The `error` marker counts 1 and shows only `ERROR`. The failed segment, its category and the fact that the job nevertheless ended `done` are not visible; retries, waits and truncation are not counted by any of the six patterns. The other markers count: `segmenter_page` 5, `lane_merge_completed` 2, `validation_complete` 1, `pipeline_completed` 1, `extraction_secondary` 1.
- b. Role `extraction`, segment `r1c1`, category `bad_request` (one failure; the event class `BadRequestError`). The text of the exception is never printed.
- c. `status success`, `fields 48` for `extraction:primary`, with the failed segment `r1c1` in the last column. The detect output says the count depends on the profile: with contract-model normalisation it stays full when a segment fails, without it it drops. Use it as a hint, not as proof either way.
- d. 8 of 48 fields are null (non-null 40); `pipeline_completed status=success failed_step_count=0`; the API result statuses end with `completed`. The job does not report the failure.
- e. `code` and `infra`, track "defect or none". Still needed: for `code`, the step ran and the result is wrong, with a failing unit test on the base branch; for `infra`, a change in timeouts, provider, proxy, cached config or build skew, shown by events or the proof matrix.
- f. 6 of 6 segments of the `validator` role (`r0c0` to `r2c1`), category `truncated_output:6`. The reasoning usage line `effort=low budget=8000 reasoning=8000 output=0 finish=length` shows that hidden reasoning used the whole completion budget.
- g. `validator_value null=45` in the stored result and `null=0` among the 48 primary fields (non-null 48); confidence HIGH=3, LOW=45. The job is `done` with `pipelineErrors=0`.
- h. A null validator value is the symptom, not the cause: the comparator received nothing to compare. The candidates are `config`, `code` and `model`, each with its own proof.

### Exercise 3 (SIMULATION)

- a. `sim-job-0001`, `sim-job-0002`, `sim-job-0009` and `sim-job-0010` exit `3`: "NOT ENOUGH EVIDENCE: only PARTIAL hypotheses; no bucket", because R05 is PARTIAL ("this job: no retries"). Jobs 0003 to 0008 exit `0`.
- b. R04 (a segment failed, was swallowed, the job ended done with empty fields: segment `r2c1`, `rate_limit`) and R05 (retries across several jobs: 6 of 10 jobs, 55 retry events). R04 is evidence about this job; R05 is evidence about the file, supported for this job only because the job itself has 9 retry events.
- c. No: `retry_count` on a call event is cumulative for that lane's service object. Job 0003 shows `retry_count max 6` and job 0007 shows `retry_count max 8`.
- d. Ask for the provider side: route, proxy queueing and status detail, which the logs do not hold (only the class name). The tool suggests the wording "not caused by a change in our code or configuration" and warns against "the provider is at fault" unless confirmed; the proof is N of N repeats of the reporter's document later.
- e. Two shapes, 4 jobs each: jobs 0001 to 0004 are shape 1 (no `lane_*` events; `pipeline_completed` has 16 fields), jobs 0005 to 0008 are shape 2 (with `lane_*` events; 22 fields). The change point is one. In the trace of job 0003 the lanes section says "no lane_* events in this job (an older build, or a profile without lanes)" and the segmentation rows are labelled "unmatched".
- f. The logs show the shape of the output, not which image ran. The next check is the image tags of the API and the worker release and the time each was deployed; a redeploy needs access and approval: "ask, do not do".
- g. `queue_wait_s=41.6` against `pipeline_s=18.9` for `sim-job-0008` (7 of 10 jobs waited longer than they ran, queue wait rises in 9 of 9 steps). `sim-job-0001` gets no red flag (exit `0`, "NO RED FLAGS ... does not clear the report"): its own wait is short.
- h. Waiting on the semaphore and the rate limiter is 56 percent of the summed call time, so latency is queueing, not model speed. Never compare this run with a run at another concurrency (page 7); read the deployed limits first.

### Exercise 4 (SIMULATION)

- a. `trace --result` exits `2` (`[NOT FOUND] ...`, then "job record not found (records expire in DEV)"); `detect` exits `3` ("NO TRACE: nothing to classify"); `trace --job sim-job-0011` exits `0` (the job exists: 144 records). `dev` holds 2 other job ids (so log shipping worked); the explanations listed are "logs expired (no documented period), job record expired, wrong id, another account or region". No retention number is given because none is documented.
- b. Ask the reporter to copy the id from the response of the call and to name the environment and the time; if the document is still available, run it again on UAT and record the NEW job id as the evidence, because the old id can never be read again.
- c. The job `sim-job-0022` is in `uat` (144 records), not `dev`. `trace` exits `2`, `detect` exits `3` with "a wrong environment is a lookup problem, not a cause". With `--env uat` the detect exits `0` and reports no red flag: found is not explained, and a clean trace is not cleared.
- d. R02 (`data_gt`): the logged `doc_type` is `sim_form_b` while the report describes `sim_form_a`; only the stored original and its hash can confirm it. With `--claim-doc-type sim_form_b` the claim equals the log, so no rule fires: the tool knows metadata, not the document.
- e. The job is `job-A`. "original fetched and hashed" and "deployed config snapshot" are NOT DONE (outside this tool): the demo reads no document and no deployed config. The report with no trace still exits `0`; it lists "(the trace is missing) whether the document can be run again now; a new job id is then the evidence".

### Exercise 5 (SIMULATION)

- a. With five values `ceil(0.95 * 5) - 1 = 4`, the last index: p95 41, then 22.9. "n=5 < 20 ... p95 equals the maximum; directional only". Moving one slow document moved p95 from 41 to 22.9 with no change in code: a gate on this number is noise.
- b. n = 20, `ceil(0.95 * 20) = 19`, index 18: p95 = 21.5 (the second largest); the maximum is 38 and the mean 19.9. At n = 20 the warning disappears, but one outlier at the top is simply ignored: p95 is not the worst case.
- c. `base5` against `cand5_same`: `PASS`, no differing item, exit `0`, a delta (p95 19.12 to 20.05 s, +5%). `cand5_conc4`: `NOT_COMPARABLE`, `execution_contract_hash` (document concurrency 4), exit `3`, no delta. `base5_nocontract`: `UNAVAILABLE`, `execution_contract_hash`, exit `3`, no delta (a missing value is never read as equal). `cand5_otherset`: `NOT_COMPARABLE`, `document_set_hash`, exit `3`. `base30` against `cand30_slow`: `PASS`, p95 19.69 to 32.22 s (+64%), p95 gate FAIL, retry gate PASS (0%), exit `1`. `cand30_retries`: `PASS`, p95 19.69 to 27.48 s (+40%), p95 gate FAIL, retry gate FAIL (80%), exit `1`.
- d. `VERDICT: PASS` is the comparability verdict: the six identity items are equal, so a delta is allowed. The gates come after it; one or both say FAIL, and the exit code `1` is the gate.
- e. Mean pipeline time 17.72 s for `base5` against 23.49 s for `cand5_conc4`; summed semaphore wait per job 4.12 s against 39.31 s (rate-limiter wait 1.37 s against 3.10 s). The extra time sits in waiting, not in model calls: the candidate's contract (document concurrency 4) differs, so the run is load evidence, not a speed comparison. This supports the rule that a latency number is comparable only under an identical execution contract.

---

Related: [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[9. Live Demo: The Trace Triage Demo Repo]] | [[7. Latency and the Execution Contract]]

Navigation: Previous: [[Appendix E: Triage Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket ids, job ids or values), from the BU Bugfix agent, the shared instructions and the scenario templates, from reading the service code that emits the events (Appendix D) and the trace, snapshot and case scripts (Appendix C), and from the demo's scenarios (page 9). A row that rests on a statement we did not verify says so. Marks: Case letters refer to [[8. Case Studies: Incidents and What the Evidence Showed]]; "demo" means the synthetic demo, where every value is SIMULATION. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, or host names when you use these rows in a ticket or a message.

---

## Report intake

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Starting an analysis from a screenshot and no job id | The trace of the wrong job, or no trace at all; hours lost waiting | Send the intake form; if no id exists, rerun the original on UAT and use the new id (Appendix A) |
| Accepting an id the reporter retyped | One wrong character gives "not found", or another document's trace (Case H) | Ask for the id copied from the response of the call |
| Not writing the id and environment into the case at once | The record expires and nobody remembers which job it was | Put both into the case before any other step; the rule is in the agent's Phase 0 |
| Assuming the job ran in DEV | A false "not found" and a wrong theory about expiry | Ask the environment; a job id not in DEV is often UAT; search the others before any claim |
| Reading "it failed again" as a rate | One failure and ten look the same in a sentence | Ask "how often, n of m" and whether anything changed on their side |
| Letting expected values go into the ticket thread | Document values spread into chat and tickets | Ask for the field name in the thread and the value through the private channel |
| Asking for a screenshot of the result | The screenshot carries values and shows neither the id nor the input | Ask for the id, the time and the original file |

## Evidence collection

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Analysing the reporter's copy instead of the stored original | The sender may have cropped or resized it, so the analysis is of another input (Case AW) | Fetch the stored original, hash it and compare size and dimensions with the copy |
| Skipping the original because the ticket already has an image | The step `p0_document` is mandatory in the agent | Do it every time; keep the copy as `<name>_bu_copy` |
| Converting or re-encoding the downloaded object to give it an extension | The bytes change, the hash changes, parity is lost | Rename only, after checking the real format |
| Not recording the hash | "Same file?" cannot be answered later | Record name, size and SHA-256 in the case |
| Saving the trace days later | The record or logs may have expired; no retention period is documented | Save the trace the day the report arrives, in every environment where it might live |
| Concluding "the logs expired" from one environment | The job ran in another (Case AX shows the right remedy: rerun) | Try the other environments; if none has it, rerun on UAT and record the new id |
| Treating the trace tool's `--days` as the retention period | It is only a search window | Say "expire; no documented period" |
| Running the trace tool twice for two jobs without a label | The second events file overwrites the first | Use `--label` per job |
| Reading the final values from the trace | The success line is truncated; the logs never hold the field list | Read the stored result with the `--result` option; keep its values out of notes |
| Putting the stored-result file or scratch scripts into the case's data folder | The data folder holds the original and the one-row ground truth only | Use a scratch folder under `/tmp` |
| Taking a config snapshot after the config was changed | There is nothing to compare with what ran at the time | Snapshot first, read-only, with a label such as `before` |
| Searching only by the job id when the stack has none | The PH eKYC lines carry no job id, so the search finds nothing | Use the model check and the app-config snapshot scripts for PH |

## Reading a trace

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Reading event time as the start time | Events are written at completion; the timeline is wrong | Start = event time minus `duration_s`; only three events are written at the start (Appendix D) |
| Adding the segmentation event's duration to the lane time | In extraction it spans the lane's model calls, so it counts the same time twice | Read it as about the lane's wall time; a render cost is not what it measures |
| Expecting a render event on a normal extraction job | The render and whole-PDF events are not called by any application path, as read | Do not treat their absence as an anomaly |
| Reading `retry_count` as "this call retried n times" | It is cumulative for one lane's service object | Count `llm_retry` events and read `attempt` for one call |
| Reading an error model-call event as the job's failure | Each failed attempt writes its own event, retried or not | Look at the final attempt, the worker events and the job status |
| Reading `done` as "all fields were extracted" | A failed segment is caught, logged and returns no fields; the job ends `done` (Case Y) | Look for the `[V3] ... FAILED` line, error model-call events and the stored result |
| Using the lane field count to find a failed segment | With contract-model normalisation the count stays full and the missing values are null | Treat the count as a hint; the FAILED line and the stored result decide |
| Reading the trace tool's error count as the name of the failure | The summary counts error words; a count of 1 does not say which segment or why | Open the events file and read the line |
| Blaming the model for a large call duration | The duration includes the rate-limit and semaphore waits (queueing) | Subtract the two waits; compare with the other calls of the window |
| Adding the duration of a retried call as its whole cost | The duration covers the final attempt only | Add the failed attempts and the `retry_delay_s` values |
| Ignoring the segmenter page size | An input-path or DPI difference changes what the model sees (Case AU) | Compare the page-size line of the two traces before any model theory |
| Expecting dual-lane events in a single-lane job | The merge and second-lane compare events exist only with a second lane | Check the feature config for a secondary profile before reading absence as a failure |
| Trusting the code's own event catalogue as complete | Six emitted events are missing from it; two components differ | Use Appendix D, and re-scan the code before building a dashboard |
| Reading `missed_count` as fields never found | The code requests every eligible field in every segment, so the count can be above 0 when every field was found somewhere | Read it as "requested minus detected", with the segment count beside it |
| Expecting a step failure in the API response | On the code read the result endpoint does not return `pipelineErrors` | Read the stored result; the logs show the failed step count |
| Searching a poll's events by the top-level job id | The context is bound at submit and worker start, not at the result route, as read | Use a text search on the id; expect some download events to carry no id |
| Trusting a number in a code comment | A comment in the worker code quotes a broker timeout that differs from the setting in the worker's configuration | Read the setting; the comment is a lead |

## Classification and proof

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calling a code problem a config bug | A crop ran, the second lane returned null and the merge kept the wrong value; no profile change can fix it (Case AE) | Read the merge counts first; a failing unit test makes it `code` |
| Calling a harness difference a model failure | The harness rendered a larger image than production (Case AU) | The page-size line; send the original bytes at the production page size |
| Counting an arm as a test of a new model | The config is read once per warm container; the arm never ran the new model (Case Q) | Run the model check before an arm counts; a deployed version proves nothing |
| Reading null validator values as a comparator problem | Reasoning output was truncated and the validator segments failed (Case Y) | The TRUNCATED text inside the FAILED line, `finish=length`, the lane field count |
| Calling an extraction error what is a wrong ground-truth label | The fix chases the model and keeps the wrong label (Case A) | Check the label against the original before changing anything |
| Writing "contract" as a bucket | The case tool has no such value; the track is `contract` and the bucket is `code` | Record `code` and track `contract`, with the decisions |
| Writing a bucket with no evidence | A label without proof sends the fix to the wrong place | Write `unknown` and the list of what was checked |
| Assuming a model outside the reasoning-prefix list behaves as a reasoning model | It takes the non-reasoning path at default effort (Case AY) | Check `model_family` and `reasoning_effort` in the events |
| Closing as not reproducible after one passing run | Model output is not deterministic | N of N repeats on the deployed build and our own job id (Case E) |
| Writing "it is not our change" with an empty row in the matrix | The claim has no proof and may blame the wrong side (Case AO) | Complete the ten rows and the repeat counts; otherwise `unknown` |
| Writing "the model is wrong" or "the provider is at fault" | The provider side was not examined | "Not caused by a change in our code or configuration", nothing stronger |
| Changing config before reproducing | A fix that never saw the failure is a guess | Reproduce on the deployed config, or write a failing test first |
| Pushing or restoring config during the proof | It destroys the evidence | Read-only until the proof is written |
| Looping wording changes on a handwriting limit | The cause is not wording; the loop wastes rounds (Case D) | Stop after three rounds, record a negative result and ask |
| Forgetting that a closed ticket can fail again with identical inputs | Responsibility is assigned without proof (Case AO) | Take the fingerprint at every UAT pass so that the proof exists later |

## Latency

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Comparing two latencies from different setups | The difference may be concurrency, route or effort, not the code or the model | Fill the latency comparison record; if the contract differs, write "not comparable" |
| Reading a p95 of five documents as a tail | With n = 5 it is the maximum; swapping one value changes it by half | Treat it as a screen; use n of 20 or more for a percentile |
| Reading a missing contract value as equal | A missing value hides a difference | "Cannot compare: the contract was not recorded" |
| Using a run with more than one document in flight as a baseline | It measures load, not the system | Label it load evidence |
| Comparing a laptop number with production | Network, concurrency and route differ | A local latency is a local number |
| Adding the stage times that overlap | The validator runs in parallel with extraction | Use the pipeline time and the critical path |
| Taking the caller's wait from the service events | The service does not log it | Use the client's own polling record |
| Printing a delta for a run that is not comparable | It invites a wrong decision | Print the verdict and the differing item only |
| Running the baseline and the candidate on different days | Results drift between sessions | The same session, interleaved |

## Privacy and records

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Pasting real log lines or exception texts into a ticket | Some lines name buckets, keys or addresses, and an exception text can echo input | Counts, event names and field names only |
| Writing document values, job ids or resource names into a tracked document | Privacy and security | Aliases such as `job-A`; the real ids stay in the private case record |
| Keeping triage notes in the shared documents folder | They go stale and leak | The case record, the hand-off note and the knowledge files, all local |
| Claiming approval from a trace, a smoke or one document | The claim has no evidence | The approval is the user's, on the gates of the release workflow |
| Shipping instrumentation without a test | A latency timer without its import caused HTTP 500 at submit (Case AV) | A regression test that exercises the real path |
| Running the test suite with a cloud login exported in the shell | The suite reached the real service and failed (Case AN) | Unset the login first; set it inline per command |
| Skipping the sign-on step silently, or disabling certificate checks | The evidence is missing or the connection is unsafe | Ask the user to log in and wait; skip only if the user says so, with a reason |

## Process and governance

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Deciding a consumer-facing choice for the user | The value for null, a type change or the behaviour for stored jobs is theirs | Ask with options; if absent, take the safer default and mark it `default` |
| Moving the Jira status after a good trace | A trace is not an approval and the statuses move one step at a time | Ask; confirm each step |
| Treating the demo's thresholds as repository rules | The repository documents none of them | Mark them `[DEMO]`; carry none into a real triage |
| Treating the ILLUSTRATIVE targets as commitments, or inventing a time-box | No triage time-box is documented | Record why a stage was late and ask; do not skip it |
| Claiming the production login is read-only at the cloud level | It was not verified; the rule is procedural | Say "read-only by procedure"; ask the platform team |
| Using the job-id trace tool for the PH service | The service has no job id in its lines; the tool finds nothing | The model check and the app-config snapshot |
| Blaming a person or a team in the report | The report becomes a dispute | State what was compared and the result; calm and factual |

---

Related: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix A: Templates]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the trace triage demo lives, which demo tool mirrors which production code or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real services?" The answer is almost always no: the demo shows how a triage reads a trace and how a latency number is made honest, on invented data; nothing in it was measured on a real service (SIMULATION). The event and field names, the six trace markers, the nearest-rank formula, the comparability rule and the `root_cause` and track lists are mirrored from real code and can be checked with `tools/check_parity.py`. Everything else (ids, values, timings, thresholds, the PH layout, the exception texts) is invented. Never put a real log line, job id, document value or table name into the demo folder or into this series.

---

## Where it is

The demo is the folder `trace_triage_demo/` inside the folder of this series (`notion/observability-incident-triage/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except two things you ask for. `tools/check_parity.py` reads (by parsing, never importing) the service source under `OCR_AWS/vision-document-ocr-service/app/` and three files of `ocr_eval_projects/src/ocr_eval_projects/`. `tools/run_demo.py gen` writes the folder you name (default `work/demo` inside the demo, git-ignored).

## What you need

- Python 3 (tested on 3.12.4). Only the standard library; no `pip install`, no network, no cloud login, no credentials.
- A wide terminal (200 columns or more); many output lines are long.
- For the optional parity check: the workspace root with the service and `ocr_eval_projects` folders. The tool looks three levels above the demo folder or at `--workspace ROOT`.

## Layout

| Path | What it holds | Lines at the time of writing |
|---|---|---|
| `README.md` | Quick start, the key moments with commands, design decisions and limits | 115 |
| `EXPECTED_OUTPUT.md` | Real captured output of 29 commands, with exit codes | 1051 |
| `tools/run_demo.py` | The entry point: `scenarios`, `gen`, `trace`, `detect`, `report`, `latency`, `matrix`, `triage` | 99 |
| `tools/schema.py` | The event table (name, component, stage, dimensions), the model-family prefixes and reasoning budgets, documented limit defaults, the six trace markers, the `root_cause` and track lists, the evidence each bucket needs, the comparability items and gate numbers | 163 |
| `tools/gen_logs.py` | The seeded generator: 12 scenarios, 9 simulated latency runs | 803 |
| `tools/logio.py`, `tools/sources.py`, `tools/common.py` | Parse and filter, source choice, exit codes and tables | 89, 31, 65 |
| `tools/trace.py` | Timeline reconstruction and the tables; `--markers` | 473 |
| `tools/detect.py` | 14 rules returning hypotheses with evidence, "still needed" and "next checks" | 571 |
| `tools/latency.py` | Nearest-rank, stage tables, contract hash, comparability, gates | 312 |
| `tools/report.py` | The masked report and the `Masker` | 144 |
| `tools/capture_expected.py`, `tools/check_parity.py` | Regenerate or check `EXPECTED_OUTPUT.md`; compare with the real code | 122, 132 |
| `tests/test_demo.py` | 110 unittest tests | 752 |
| `.gitignore` | `work/` and `__pycache__/` | 2 |

Seeds are fixed (default 11) and nothing depends on the date, so output is the same on any day.

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
python3 -B tools/check_parity.py
```

Expected: `Ran 110 tests ... OK`; `PASS`; and `PASS` with an `info:` line that lists five events the service emits and the demo does not generate. `--check` compares what the commands print now with the stored `EXPECTED_OUTPUT.md`; it prints FAIL and exits 1 when someone changed a tool or the Python version prints differently. The tests include one that checks `EXPECTED_OUTPUT.md` holds no document value and no real-looking id, one that compares the demo's `nearest_rank` with the repository function when it is present, and one that runs the parity check when a checkout exists.

## How the demo maps to production

| Demo element | Production counterpart (path in the workspace) | How faithful |
|---|---|---|
| Event records written as CloudWatch-style lines (`timestamp` in milliseconds, `logStreamName`, `message`) | The real trace tool reads events with those three keys (`ocr_eval_projects/scripts/bugfix/trace_job.py`); the JSON record inside the message is built by `_JsonFormatter` in `OCR_AWS/vision-document-ocr-service/app/clients/cloudwatch.py` | The three keys and the millisecond order are real; the record keys (`timestamp` with second resolution, `level`, `logger`, `message`, `job_id` with `-` when unbound, `event`, then the event keys copied up unless already present) follow the formatter; the formatter's `exception` key (a traceback) is never generated; ids and stream names are invented |
| `schema.py` event table (name, component, stage, dimensions) | Call sites of `emit_latency_event` and `LatencyTimer` in `app/core/latency_logging.py` and the modules `app/routers/ocr.py`, `app/worker/tasks.py`, `app/pipeline/executor.py`, `app/pipeline/llm_service.py`, `app/pipeline/pdf_segmenter.py`, `app/pipeline/features/extraction.py`, `app/pipeline/features/confidence.py` (under `OCR_AWS/vision-document-ocr-service/`) | Names, components, stages and dimensions are checked by `check_parity.py`; five emitted events are not generated (object download and upload, the two config-read events, the broker check) |
| Text lines `[Segmenter]`, `[V3]`, `[LLM]`, `[LLM_TRACE]`, `[Confidence]`, `Pipeline completed`, `Validation complete` | `app/pipeline/pdf_segmenter.py`, `app/pipeline/service.py`, `app/pipeline/llm_service.py`, `app/pipeline/features/confidence.py`, `app/pipeline/executor.py` | Wording copied from the code; the numbers in them are invented. Not covered by `check_parity.py` (only the six trace markers are) |
| `trace.py --markers`; the six patterns | `TRACE_MARKERS` and `summarize_trace` in `ocr_eval_projects/src/ocr_eval_projects/bugfix.py` | Identical patterns, compared by `check_parity.py`; the JSON layout (`environment`, `events`, `first_event_utc8`, `markers`) follows `trace_job.py` |
| `[NOT FOUND]` text and "job record not found (records expire in DEV)" | `trace_job.py` | Verbatim; exit code 2 as in the real tool |
| `trace.py` stage, lane and model-call tables, the timeline reconstruction | None: the real tools print marker counts only; a person reads the events file | A series construction on page 5; the real service has no start events and the demo's reconstruction subtracts `duration_s` from the end time |
| Stored-result counts (`--result`) | `save_result` in `trace_job.py` (a job-table read by key) | The real tool prints only `saved`, `path`, `fields` and `non_null` and writes the full result to a scratch file; the demo prints more counts (null, confidence HIGH and LOW, validator values null, pipeline errors) and never writes a result file |
| `detect.py` rules and the candidate values | `ROOT_CAUSES` in `ocr_eval_projects/src/ocr_eval_projects/cases.py` and `TRACKS` in `case_workflow.py`; the proof each bucket needs is page 6 | Lists compared by `check_parity.py`; the rules themselves are the series' reading of the evidence, not a production feature |
| R09 and the PH-shaped logs | `summarize_model_events` in `ocr_eval_projects/src/ocr_eval_projects/ekyc_checks.py` and `scripts/bugfix/ekyc_model_check.py` | Verdict words and the two markers (`primary_model`, `getAppConfig resp content`) are real; the PH log layout and the container names are guessed; the demo's exit code for `MIXED` is 0, the real script's is 2 |
| `llm_call_completed`, `llm_retry` events; retry attempts, delays | `app/pipeline/llm_service.py` | Event names and dimensions checked; the documented defaults (3 attempts, delays of 2.0 and 60.0 seconds, jitter 1.0, 5 requests in flight, 60 per minute) are in that file's docstring |
| Reasoning-model prefixes and budgets (8000, 20000, 40000) | `_REASONING_PREFIXES` and `_REASONING_MAX_COMPLETION_TOKENS` in `app/pipeline/llm_service.py` | Compared by `check_parity.py` |
| Four segments at once | `max_concurrent_segments` default in `app/core/config.py` (its comment says "per job") | The demo's text says "per lane, per job"; the code comment says per job. Whether lanes share the cap was not traced |
| Worker recovery constants (280 s, 900 s, 2 attempts) in `schema.py` | `app/worker/tasks.py` (`STALE_STARTED_THRESHOLD_S`, `MAX_RECOVERY_ATTEMPTS`) and `app/routers/ocr.py` (`_STALE_JOB_THRESHOLD_SECONDS`) | Same values at the time of writing; rule R12 is exercised only by tests on a constructed summary |
| `latency.py` `nearest_rank` | `nearest_rank` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py` | Same formula (`ceil(p/100 * n) - 1`, floor at 0); a test compares the two when the file exists |
| `latency.py` comparability: six identity items, `UNAVAILABLE` over `NOT_COMPARABLE` over `PASS` | `compare_pair_context` in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py` | A port of the rule, not of the data: the demo's runs carry invented identity hashes and a four-key contract |
| Gates: p95 at most +25 percent, retries at most 5 percent | The gate text of the bug-fix agent (`.github/agents/bu-bugfix.agent.md`) | The numbers are the agent's; the agent compares against the worst baseline run, the demo against the single baseline you name |
| `report.py` masked report | None: a series construction for what may leave the case folder | The case record and handoff are where the real triage is written (`case.py`, Appendix C) |

## Honest gaps: read before quoting the demo

| Gap | What it means |
|---|---|
| The PH log layout was guessed | The code that emits the PH provider events was not located. Only the two markers the real model check reads are mirrored; container ids, timing and counts are invented |
| Every threshold marked `[demo]` is the demo's | Waiting share 25 percent and largest wait 1.0 second (R07), 3 jobs and 30 percent for a storm (R05), 2 jobs per shape (R08), page-size tolerance 0.02 (R10). The repository documents none of them. Do not quote them as rules |
| Exception text is never printed | A real error text can echo input, so each failure is reduced to a category, and the formatter's `exception` key is not generated. A real triage needs more than a category: read the events file in your own environment and keep the text out of tickets |
| The "older build" shape is invented | The demo says the older build lacks the lane events and has 16 `pipeline_completed` fields against 22. Real older builds may differ in other ways |
| The numbers of segments, fields and the HIGH and LOW arithmetic are invented | 6 segments per grid, 48 fields, HIGH 44 and LOW 4 are chosen to look plausible |
| `field_count` depends on the profile | The demo models both behaviours (page 5) without knowing which profile you have |
| The streaming segmentation event | The statement that its duration includes the segment model calls and that there is no `pdf_render_completed` row on the extraction path was read from the code, not observed in a live run |
| Retention | No numeric retention for DEV or UAT logs and job records is documented; the demo's `expired_logs` is a situation, not a measurement |
| Rules R11 to R15 | No scenario triggers them; they are covered by unit tests on constructed summaries only |
| Single baseline | The demo's gates compare two runs; the workspace gate uses the worst of the baseline repeats |
| One-lane-set world | The generator models one profile shape (two lanes for extraction and validation, a lane merge). Profiles without lanes appear only as the "older build" shape |
| Contract in production logs | Production logs carry no execution contract; the demo says UNAVAILABLE for scenario logs and shows a contract only for the simulated runs, as a matrix run record would |
| Validator role labels | The demo labels the validator roles `validator` and `secondary_validator`; the service writes `primary_validator` and `secondary_validator` |
| Approval | A SUPPORTED hypothesis is a reading order for the evidence. It is not a root cause, not a decision and not an approval |

## Differences and limits of the demo

- **No cloud.** The demo reads local files. Single sign-on expiry, search windows, paging and the permissions of a read-only role are not exercised. The role of the production profile was not verified for this series: production access is read-only by procedure.
- **Completion events only.** The generator writes events at completion and no start events, like the service. A start time in the output is a reconstruction.
- **One job at a time, plus the file.** `detect` reads one job and some fleet facts from the same file (retries, queue waits, build shapes). A real fleet read is a query you would write against your log store.
- **Candidates, not verdicts.** The demo never writes a bucket. It lists what is still needed; the proofs (a reproduction on the deployed config, a failing unit test, a hash of the original) happen outside it.
- **Identifiers.** Job ids are `sim-job-NNNN`, containers have invented 8-character suffixes, the report alias is `job-A`. None of it resembles a real identifier by design.

## How to adapt it to your own process

1. Copy the folder to a scratch location. Never run the generator or the tools against real logs inside this series folder and never commit real logs.
2. Replace the event table in `tools/schema.py` with the events your own service emits: name, component, stage, dimensions. Keep "completion with a duration" if that is what your events are; if you have start events, change the reconstruction in `tools/trace.py`.
3. Replace the text markers in `schema.py` with your own log lines and the patterns of your trace tool.
4. Rewrite the generator scenarios for the failures you have seen (one per case of page 8). A scenario is useful only when the tool can reach the right candidate from the logs alone.
5. Keep the rule shape: evidence lines, "still needed", "next checks", candidate values from your own bucket list. A hypothesis with no evidence must be impossible to build (a test).
6. Set the thresholds from your own data, mark them `[demo]` or equivalent, and say where each came from.
7. Write a parity check against your own code, as `check_parity.py` does, so the demo cannot drift from the service; keep the tests and the expected output captured from real runs (`capture_expected.py --check`).
8. Keep the masking: a test that no field value, real id or exception text survives in any output.

## Never load real data

The demo, its expected output and the pages of this series hold only invented values. Do not paste a real log line, a real job id, a real document value, a stream, table, bucket or log-group name, a host name or a customer record into the demo, into a scenario, into a test or into this series. If you need a case from your own environment, describe its shape and re-create it with the generator. Customer data, inputs, ground truth and ticket cases stay out of git.

## Data note

The seed, the ids, the document values (`SYNVAL-...` placeholders in the simulated job records), the container ids, the timings and every count in the demo are invented. The event and field names mirror the service as read on 2026-11-27 and may change when the service changes; re-run `tools/check_parity.py` after a service change and treat a difference as a reason to update the demo, not as a reason to trust the demo over the code.

---

Related: [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[9. Live Demo: The Trace Triage Demo Repo]] | [[3. What We Can See: Telemetry and Job Records]] | [[7. Latency and the Execution Contract]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 4, 5, 6, 7, 9 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
