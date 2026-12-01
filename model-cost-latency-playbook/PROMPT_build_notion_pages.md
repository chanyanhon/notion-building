# PROMPT: Build the "Model, Cost and Latency Playbook" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing". The presentation is for AI engineers who choose or change models, product managers and BU liaisons who ask what a change does to the consumer, the director who owns the budget and the risk, QA engineers and auditors who read the evidence of a change, SRE and DevOps engineers who watch latency and rollbacks, and new engineers who touch a model setting for the first time. It explains why model choice becomes guesswork, the idea that a model is a role-fit decision measured on four axes (accuracy, stability, latency and cost), the model roles in the pipeline and where each is configured, how reasoning models are called (family routing, effort, budgets, retries and silent failures), how to evaluate a model change, what cost and call counts the repository does and does not record, latency, concurrency and the execution contract, a set of anonymised case studies, and a minimum version a team can adopt tomorrow. It includes a live demo of a synthetic model selection demo repo; the models M1 to M6, and every value, in the demo are invented and labelled SIMULATION.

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
Home: Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing
  1. Why Model Choice Becomes Guesswork
  2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes
  3. The Model Roles in the Pipeline
  4. How Reasoning Models Are Called: Effort, Budgets and Routing
  5. Evaluating a Model Change
  6. Cost and Call Counts
  7. Latency, Concurrency and the Execution Contract
  8. Case Studies: Model Changes That Paid Off, Failed or Surprised
  9. Live Demo: The Model Selection Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Model Role and Setting Catalogue
  Appendix E: Model Decision and Gate Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing |
| 1 | 1. Why Model Choice Becomes Guesswork |
| 2 | 2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes |
| 3 | 3. The Model Roles in the Pipeline |
| 4 | 4. How Reasoning Models Are Called: Effort, Budgets and Routing |
| 5 | 5. Evaluating a Model Change |
| 6 | 6. Cost and Call Counts |
| 7 | 7. Latency, Concurrency and the Execution Contract |
| 8 | 8. Case Studies: Model Changes That Paid Off, Failed or Surprised |
| 9 | 9. Live Demo: The Model Selection Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Model Role and Setting Catalogue |
| A5 | Appendix E: Model Decision and Gate Rules |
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
- Tags (only if properties are supported): `OCR`, `Models`, `Cost`, `Latency`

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
4. Mermaid code blocks exist on pages 2, 3, 5, 6, 7, 9 and A5, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 5, 6, 7, 9 and A5), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing

# Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who choose or change models, product managers and BU liaisons who ask what a change costs the consumer, the director who owns the budget and the risk, QA and auditors who read the evidence of a change, SRE or DevOps who watch latency and rollbacks, and new engineers who touch a model setting for the first time
**Length:** 30 minutes (core path) or about 63 minutes of talking plus the Appendix F exercise (planned at about 60 minutes, ILLUSTRATIVE)

---

## The idea in one sentence

A model is a role-fit decision, not a leaderboard entry: choose and change it per role (reader, second reader, box drawer, classifier), measure it on four axes (accuracy, stability, latency, cost) against a baseline that was also measured, prove which model actually ran, write the gates and the rollback before the run, and say plainly which axes the repository does not measure.

## Who this is for

You may recognise these problems:
- A model was picked because of a headline score, then turned out slow, unstable or full of retries on our forms.
- Someone wrote "effort low" in a config and the model ran at its default depth, because its name did not match the routing rule.
- A candidate model "never ran": the deployed configuration was read once per warm container, so the experiment arm served the old model.
- A run showed no errors, yet one lane had silently covered for a failed primary call.
- Two latency numbers were compared that came from different concurrency, timeouts or proxy load.
- Nobody can say what a document costs, because no cost per document is recorded anywhere.
- A model change was proposed with no rollback written down.
- A note in the repository names the "current" model and is two role swaps old.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 5, a short 7, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | about 63 minutes of talking plus the Appendix F exercise (planned about 60 minutes, ILLUSTRATIVE) |

Core path timing: page 1 (3 min), page 2 (5 min), page 3 (5 min), page 5 (7 min), page 7 shortened to the latency stages and the verdict words (4 min), page 9 shortened to the scenario walk-through (3 min), page 10 (3 min). That is 30 minutes. The extended path adds page 4 (6 min), page 6 (6 min), the rest of page 7 (4 min), page 8 (10 min) and the rest of page 9 (7 min), which is 33 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | What can a model change do to quality, speed and spend, and what is our evidence? | [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[1. Why Model Choice Becomes Guesswork]], [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] |
| PM or BU liaison | Will a model change alter what the consumer sees, and who decides? | [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]], [[10. Minimum Version You Can Adopt Tomorrow]] |
| AI engineer | How do I change a model without guessing, and how do I know it ran? | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[5. Evaluating a Model Change]], [[Appendix A: Templates]], [[Appendix D: Model Role and Setting Catalogue]] |
| QA or auditor | What evidence does a model change leave, and which claims are not measured? | [[5. Evaluating a Model Change]] | [[Appendix E: Model Decision and Gate Rules]], [[7. Latency, Concurrency and the Execution Contract]] |
| SRE or DevOps | What drives latency and retries, and how do we roll a model back? | [[7. Latency, Concurrency and the Execution Contract]] | [[6. Cost and Call Counts]], [[Appendix C: Command Reference]] |
| New engineer | Where is each model set, and what do I check before I touch it? | [[3. The Model Roles in the Pipeline]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]], [[9. Live Demo: The Model Selection Demo Repo]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Model Choice Becomes Guesswork]] | Five vignettes of silent failure and what the repository does not record | 3 min |
| 2 | [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | Role-fit, the four axes, a decision picture, an ILLUSTRATIVE scorecard, one recorded pass | 5 min |
| 3 | [[3. The Model Roles in the Pipeline]] | The six roles, where each model is set, the state at the time of writing, code versus config | 5 min |
| 4 | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | Family routing by name, effort and budgets, retries, limiter, timeouts, silent-failure classes | 6 min |
| 5 | [[5. Evaluating a Model Change]] | The evaluation ladder, staged repeats, gates, proving the served model, noise, committed tools versus scratch | 7 min |
| 6 | [[6. Cost and Call Counts]] | The call-count formula, an ILLUSTRATIVE cost example, what is and is not recorded | 6 min |
| 7 | [[7. Latency, Concurrency and the Execution Contract]] | Latency stages, overlap, p95, concurrency, the execution contract and its verdict words | 8 min (4 min on the core path) |
| 8 | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | Model-change stories told by letter, each with the control it produced, and the case index | 10 min |
| 9 | [[9. Live Demo: The Model Selection Demo Repo]] | A runnable simulator on invented models M1 to M6: screening, pairing, gates, noise, contract, failures | 10 min (3 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set that needs no tooling, what this approach is not, when it is overkill | 3 min |
| A | [[Appendix A: Templates]] | Model change plan, screening record, four-axis scorecard, decision record, rollback note | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real commands, marked read-only or writing, and the demo commands | reference |
| D | [[Appendix D: Model Role and Setting Catalogue]] | Roles by config key, current model class and effort; the only place with real model names | reference |
| E | [[Appendix E: Model Decision and Gate Rules]] | Repository gates, series guidance and demo choices kept apart | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how each part maps to the real service and harness | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how a habit turns into a "rule" nobody can find.
- **Repository rule**: written in code, a config file, a script, an agent file or a document of the workspace, and checkable there. Pages name the file or the script.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Demo choice**: a decision made only for the demo. It is labelled "SIMULATION". The demo calls no model; its models M1 to M6 are invented.

## Honest limits, up front

- No cost per document, per form or per month is recorded in the repository. Prices per million tokens exist for ten candidates in one knowledge file. Any cost figure in this series is ILLUSTRATIVE and built from call counts.
- No production latency percentiles are recorded. Latency numbers come from a local harness over a shared proxy ("harness only").
- Findings are "on these forms, this data, at that time". Frozen sets are small (a handful to a few dozen documents per form), so a gap of a point or two is inside the noise unless repeated. No page ranks models.
- The validator-only screening scripts and the LOW/HIGH simulation of the validator study were scratch files outside the repository. The method is described; it is not reproducible from committed code.
- Model labels are classes (Model class A, B, D, J). Real names appear only in Appendix D, "at the time of writing"; re-read the config before you quote it.
- The approach is a measurement discipline. It is not a performance guarantee and not a production approval.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, event names, rule classes, counts and synthetic values appear. Do not add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, host names, URLs, profile names or secrets when you edit it. Cases are told as letters (Case AY and so on) with generic descriptions. Counts that change with time are marked "at the time of writing" or rounded. Every number in a worked example is ILLUSTRATIVE unless the page says it is recorded; demo values are SIMULATION.

## Companion presentations

- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the push order, the backup and the rollback that a model change must follow; this series says what to measure before that procedure starts.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains what HIGH and LOW cost the reviewer; this series explains how a model change moves them.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the lever order; the model is one of the later levers there.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains the frozen datasets, the pins and the gates that this series applies to models.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" explains how to read the call events that prove which model ran.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket workflow in which a model change is one possible fix.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains how an agent is kept to the staged-repeat and gate rules.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the silent-failure table in page 4. If you are about to change a model, read page 3 (where it is set), page 4 (what the service sends) and fill in Appendix A, section "Model change plan". If you audit a change, read page 5, "Prove the model that ran".

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about where a model is set, prefer [[Appendix D: Model Role and Setting Catalogue]]; for gates and decisions, [[Appendix E: Model Decision and Gate Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `app/pipeline/llm_service.py`, `app/pipeline/features/extraction.py`, `app/pipeline/features/confidence.py`, `app/pipeline/confidence/bbox_detection.py`, `app/pipeline/classification/service.py` and `app/core/config.py` in the service repository, the bundled profiles and feature configs under `app/pipeline/resources/`, `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py` and `ekyc_matrix.py`, `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` and `catalog/comparability.py`, `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`, `docs/guide/metrics-and-privacy.md`, `docs/guide/experiments.md` and `.github/agents/bu-bugfix.agent.md`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent model rankings, prices, costs, thresholds, commands or option names. Never write a real model name outside Appendix D, and never write a secret, a document value, an identifier of a ticket or job, or a URL into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Model Choice Becomes Guesswork

# 1. Why Model Choice Becomes Guesswork

Navigation: Home: [[Home]] | Next: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]]

---

**Time:** 3 minutes.
**Say this:** "Nobody here picks a model by throwing a dart. We pick it from a headline, a colleague's remark or a quick test on a few documents. Then one of four things goes wrong, and each one is quiet: the setting we think we changed was never applied, the new model never ran, a failure was swallowed, or the numbers were measured under different conditions. This series is about making those four things visible before we decide."

## The situation

The extraction service calls language models in six different jobs: reading the form, reading a focused crop, double-checking the first reading, double-checking the crop, drawing boxes on review images, and classifying the file. Each job can use a different model, a different effort setting and a different timeout. A model change is a configuration change, so it is cheap to make and easy to make without proof.

What a change moves is not one number. It moves accuracy, how stable the answers are from run to run, how long a document takes, and what the calls cost. A headline benchmark speaks to the first of these at best, and not for our forms.

Model labels in this series are classes (Model class A, B, D, J and so on). They follow the research notes of this package and are mapped to real names only in [[Appendix D: Model Role and Setting Catalogue]], "at the time of writing". Every recorded figure below is "on these forms, this data, at that time". None of it is a ranking.

## Five vignettes

### Vignette 1: the label says low, the run says default (Case AY)

A study compared ten candidate validator models. The plan said "effort low". The newest family of candidates was not listed in the service's table of reasoning families, so the service treated them as ordinary models: it sent no effort at all and the provider used its own default. The study labelled those runs "low". A small probe of the reasoning-token counts (a single probe, so indicative) showed the difference: about 67 tokens at the provider default against about 33 at low. The routing table was fixed in code and covered by a unit test. The lesson: an unknown model name does not fail; it silently takes the default path. Page 4 shows the routing rule.

### Vignette 2: the model that never ran (Case Q)

A candidate model for the eKYC service was deployed through the remote configuration, and an experiment arm was started. The service reads that configuration once per warm container. Containers that were already warm kept the old model for the whole arm. The arm-to-arm differences were the size of the repeat noise, which is what two runs of the same model look like. The fix was to force fresh containers and to confirm the served model in the logs before an arm counts. A repository script (`ekyc_model_check.py`) now gives a verdict from the log events: MODEL_CONFIRMED, MIXED, OTHER_MODEL or NO_EVENTS. A deployed configuration version is a permit; the log line is the licence plate.

### Vignette 3: fast on paper, slow in practice (Case CN)

In the validator study two candidates scored well on accuracy. In the recorded runs they also had many retries (39 and 85 retries in their runs) and took roughly 87 and 137 seconds per document with six documents in parallel on a shared proxy. Those timings are rough and say as much about the proxy that day as about the models. The point is that accuracy alone would have shortlisted both, and a retry count and a time per document removed them. The model that won also had no retries in the same setup.

### Vignette 4: the quiet fallback (Case CQ)

During an experiment with a different primary model, a proxy-side payload guard rejected large inputs. The primary extraction call failed, the service retried, and then the segment came back with empty fields and an error string rather than an exception. The other lane's fields carried the document, and the error count of the run showed nothing wrong. For one form a large share of the documents went this way, as recorded in a project note. The arm looked like "the model extracts fewer fields". The repair is a check, not a model change: count the fields the primary actually produced, and block the arm when the count is too low.

### Vignette 5: the default that fills blanks (Case CO)

A cheap candidate validator wrote a default into blank checkboxes. The frozen ground truth leaves those boxes blank, so every filled default was a disagreement and became a LOW confidence cell. On one such field, as recorded, the candidate scored about 30 percent against about 95 percent for another candidate. Its overall accuracy would not have shown this clearly. The lesson: look at blank-field behaviour on its own, because a model's habits can create work for reviewers.

## What the vignettes have in common

| Vignette | What looked true | What was true | What would have shown it |
|---|---|---|---|
| 1 (Case AY) | Effort was low | The provider default ran | Call event for the model and a reasoning-token probe |
| 2 (Case Q) | The new model was deployed | Warm containers served the old one | Model events in the logs for the arm's window |
| 3 (Case CN) | The candidate was accurate | It was also slow and retried a lot | Retries and time per document beside accuracy |
| 4 (Case CQ) | The run had no errors | The primary had failed and another lane covered | Primary field count per document |
| 5 (Case CO) | The candidate scored well overall | It created false LOW on blank boxes | Blank-field accuracy scored on its own |

In every row the number that misled was easy to read and the number that would have corrected it was one more column to record. That is the whole case for the scorecard on page 2.

## Where guesswork enters

| Axis | Typical guess | What goes wrong | Where this series answers |
|---|---|---|---|
| Accuracy | "It scores higher on a public test" | Different forms, handwriting, scans; no frozen reference | Page 5 |
| Stability | "We ran it once and it was fine" | Repeats of one setup differ cell by cell; a single run ranks noise | Pages 2 and 5 |
| Latency | "It felt fast" | Different concurrency, proxy load and timeouts; no execution contract | Page 7 |
| Cost | "It is the cheap one" | No cost per document is recorded; call counts per document were never written down | Page 6 |
| Setting | "We set effort low" | The setting reached the model or it did not; unknown names take the default path | Page 4 |
| Identity | "We deployed the new model" | The runtime may still serve the old one | Pages 4 and 5 |

## What is not in the repository

The honest list is part of the problem, and the series does not hide it.
- No cost per document, per form or per month is recorded anywhere. Prices per million tokens exist for ten candidates in one knowledge file and not for the other models. Page 6 builds an ILLUSTRATIVE estimate from call counts.
- No production latency percentiles are recorded. Latency numbers in the repository come from a local harness over a shared proxy.
- The screening and simulation scripts used in the validator study were scratch files outside the repository. The method is documented; it is not reproducible from committed code.
- The older notes still present earlier roles as current (a stale-document example, page 3) and one note says a model family is not routed as reasoning (it is now, and a unit test covers it). Code wins over notes.

## What this series does about it

It treats a model as a role-fit decision (page 2), shows the roles and where each is configured (page 3), shows the mechanics that decide what the model actually receives (page 4), and gives a ladder from cheap screening to gated arms to rollback (page 5). Pages 6 and 7 cover cost and latency honestly, including what is not measured. Page 8 tells the cases. The demo (page 9) lets you break each of the five vignettes on invented models labelled SIMULATION.

## Key takeaways

1. A model change is a configuration change: cheap to make, easy to make without evidence, and capable of moving four things at once (accuracy, stability, latency, cost).
2. Four failure patterns are silent: a setting not applied, a model that never ran, a failure that was swallowed, and numbers from different conditions.
3. Accuracy alone shortlists models that retries, wall time or blank-field habits then rule out.
4. The repository does not record cost per document or production latency; say so, and label any estimate ILLUSTRATIVE.
5. Every recorded result is "on these forms, this data, at that time", never a ranking.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes

# 2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes

Navigation: Previous: [[1. Why Model Choice Becomes Guesswork]] | [[Home]] | Next: [[3. The Model Roles in the Pipeline]]

---

**Time:** 5 minutes.
**Say this:** "There is no best model. There is the best model for one role, on our forms, measured on four things at once: how often it is right, how stable it is, how long it takes, and what it costs. A candidate has to pass all four against a baseline we also measured, and it has to be easy to take back. If we cannot measure an axis, we say so and we do not pretend."

## The idea

Two sentences carry the whole series.
1. A model is chosen for a **role** (reader, second reader, box drawer, classifier), not for a leaderboard.
2. A change is judged on **four axes** against a measured baseline, with gates written before the run and a rollback written before the deploy.

## Why role-fit

The same model can be good in one role and poor in another. The confidence step in this service is a binary agreement of two readers. When a field's two values agree (match type exact, canonical or normalized) the cell is HIGH; fuzzy or no match gives LOW. So a validator is judged by how well it reads, but also by how its mistakes relate to the primary's mistakes, and by habits such as filling a default into a blank box (Case CO).

| Role | What it needs from a model | What a poor fit looks like |
|---|---|---|
| Primary extraction | Best reading of the whole form or its regions, consistent output conventions | Format drift (separators, widths), dropped characters, many blank false positives |
| Second lane (focused crops) | Good reading of small, dense regions | Inventing text from leftover ink; a boundary tuned on one layout failing on another |
| Validator | Independent, accurate second reading; no invented defaults | False alarms (primary right, validator wrong); correlated mistakes that hide errors as HIGH |
| Box drawing for review images | Reliable boxes from a strict schema | Silent empty result, so no review image |
| Classification | Decisive layout cues; honest confidence | A wrong call with high confidence; a rare look-alike class lost |

In the recorded validator study, about two thirds of LOW cells in the old setup were "primary right, validator wrong". The lever was the validator model, not the comparison rules. Format-only comparison fixes covered about 10 of 573 disagreeing pairs.

## The four axes

| Axis | What you measure | Repository key or evidence | Noise and trap |
|---|---|---|---|
| Accuracy | Canonical accuracy against frozen ground truth; HIGH coverage and precision; escaped HIGH-wrong; LOW rate with its LOW count | `quality.primary_canonical_micro`, `quality.validator_canonical_micro`, `confidence.*` keys | Small frozen sets: with 12 marked documents one document is 8 points |
| Stability | Cells whose value changes across repeats of the same setup; A/A spread | Repeat runs; per-cell majority | Cheap models flip many cells; one run ranks noise (Case CN) |
| Latency | Mean and p95 per document, retries, failed documents | `latency.total.mean_s`, `latency.total.p95_s`, `reliability.retry_total` | Only comparable with the same execution contract (page 7) |
| Cost | Calls per document times price per call | No committed producer; derived by hand (page 6) | No cost per document is recorded; any figure is ILLUSTRATIVE |

Stability is the axis teams forget. In the recorded study the most stable model changed 17 of about 2662 cells between repeats; a cheap fast model changed 228 (Case CN). A difference of a point or two between two models is inside that noise unless you repeat and take a per-cell majority.

## The decision picture

```mermaid
flowchart TD
  R["Name the role and the problem"] --> S["Screen cheaply: validator-only run on frozen documents"]
  S --> P["Pair offline: predict LOW and HIGH-wrong"]
  P --> G["Full arm: baseline vs candidate, gates written first"]
  G --> Q{"First pass improves and an audit says it is real?"}
  Q -->|no| N["Record a negative result"]
  Q -->|yes| T["Staged repeats, A/A noise band, per-document list"]
  T --> V["Deploy: prove the served model from logs"]
  V --> B["Rollback note ready: config revert, backup restore"]
```

Read it from the top: each step is more expensive than the one before, so a weak candidate should die early. Page 5 gives the ladder in detail and says which steps are committed tools and which were scratch work.

## A model change is rarely the first lever

The bug-fix procedure orders levers cheapest first: prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, then code. A model change sits near the end because it moves everything at once. It is the right lever when the cause is reader quality (Case W) and the wrong one when it is a format or scoring artefact.

## Worked example (ILLUSTRATIVE)

Invented numbers for a candidate validator, compared with the worst baseline run.

| Axis | Baseline (worst repeat) | Candidate | Gate (repository text) | Verdict |
|---|---|---|---|---|
| Canonical accuracy | 94.0% | 95.5% | not lower | pass |
| LOW rate | 9.5% | 4.0% | lower (series guidance) | pass |
| Escaped HIGH-wrong | 55 cells | 52 cells | not higher | pass |
| p95 per document | 20 s | 29 s | at most +25 percent | FAIL (+45 percent) |
| Cost per document | 1.0 (index) | 1.6 (index) | none recorded | owner decision |

One failed gate means the next lever or a written trade-off accepted by the owner. It does not mean "ship, because accuracy went up". An earlier recorded arm between two validators failed exactly this gate (the slower one was about +45 percent on p95) while lowering escaped HIGH-wrong slightly.

## A recorded pass and a recorded fail

- Case W (recorded, three runs of the candidate against one baseline run, on pinned frozen data): the LOW rate went from 9.73 percent to 3.45 percent, HIGH precision stayed equal or rose (97.62 to about 98.0 percent), escaped HIGH-wrong did not rise, there were no failed documents, and all gates passed. The baseline was a single run, which the record lists as a limit.
- Case B (told in the earlier series): a model switch fixed one reported document and failed the gate on the others. Nothing shipped.

## What this idea is not

It is not a model ranking and it does not say that the strong model should be primary everywhere. It does not replace a human judgement on trade-offs: consumer-facing choices stay with the owner. It is overkill for a throwaway experiment with no consumer; the minimum version is on page 10.

## Key takeaways

1. Choose a model for a role, and test the role's habits (blank boxes, separators, boxes drawn), not just overall accuracy.
2. Measure four axes: accuracy, stability, latency and cost, against a baseline that was also measured.
3. Repeat before you compare: stability differences between models are larger than most accuracy gaps.
4. Write the gates and the rollback before the run; one failed gate means a written decision, not a quiet ship.
5. Where an axis is not measured (cost, production latency), say so and label estimates ILLUSTRATIVE.

---

Related: [[1. Why Model Choice Becomes Guesswork]] | [[5. Evaluating a Model Change]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[1. Why Model Choice Becomes Guesswork]] | [[Home]] | Next: [[3. The Model Roles in the Pipeline]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Model Roles in the Pipeline

# 3. The Model Roles in the Pipeline

Navigation: Previous: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[Home]] | Next: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]]

---

**Time:** 5 minutes.
**Say this:** "One document touches up to six model jobs, and each job has its own model setting in its own place with its own order of precedence. Before you change a model, you must be able to say which role you are changing, where its value is read from, which copy of the config is the one that runs, and whether the change needs code or only configuration. And you must re-read the config, because the notes in the repository are older than the code."

## The six roles

Each role is a separate `LLMService` instance, and every call carries a `feature_role` label that appears in the call event. Sources: `app/pipeline/features/extraction.py`, `features/confidence.py`, `confidence/bbox_detection.py` and `classification/service.py` in the service repository.

| Role | `feature_role` | What it does | Calls per document |
|---|---|---|---|
| Primary extraction (Lane A) | `primary` | Reads the whole form or its regions | One per page, or one per active region (derived; page 6) |
| Secondary extraction (Lane B) | `secondary` | Reads focused crops of hard fields on forms that have a second lane | One per active crop region |
| Validator of Lane A | `primary_validator` | Reads the same bundle again, independently | Same count as the Lane A extraction |
| Secondary validator | `secondary_validator` | Reads the Lane B bundle again | Same count as Lane B |
| Bbox detection | `bbox_detection` | Draws boxes for review images | One per review segment |
| Classification | `classification` | Chooses the form type, one call per file | One |

Confidence is binary agreement: exact, canonical or normalized match gives HIGH, fuzzy or none gives LOW. For fields that Lane B owns, the comparison is Lane B's value against the secondary validator's value, and it replaces the Lane A comparison for those fields.

```mermaid
flowchart LR
  D["Document"] --> A["Primary extraction (Lane A)"]
  D --> VA["Validator of Lane A"]
  D --> B["Secondary extraction (Lane B, optional)"]
  D --> VB["Secondary validator (optional)"]
  A --> C{"Compare: HIGH or LOW"}
  VA --> C
  B --> C2{"Compare for Lane B fields"}
  VB --> C2
  C --> M["Merge"]
  C2 --> M
  M --> X["LOW cells exist?"]
  X -->|yes| R["Review image with boxes from bbox detection"]
  D --> BB["Bbox detection starts speculatively"]
  BB --> R
```

Two timing facts matter later. The validators start as a look-ahead while extraction is still running, so validator time overlaps with extraction time. And bbox detection starts before anyone knows whether a LOW cell exists, so the call is made (and cancelled or discarded) even for a clean document.

## Where each model is set

Highest precedence first. All of this is read in the code; none of it is a doc claim.

| Role | Model | Effort | Notes |
|---|---|---|---|
| Primary | call config, then the extraction feature-config item, then the profile's embedded feature block, then the profile `runtime.model`, then `settings.primary_model`, then a code constant | same chain with `runtime.reasoning_effort`, then settings, then constant `low` | The remote overlay (AppConfig) only fills `settings`, so it is the last fallback |
| Secondary (Lane B) | only the Lane B bundle's own `runtime` block, then settings, then constant | same | Does not read the primary feature config |
| Validator | call config, then profile `features.<confidence>.validator_model`, then `settings.validator_model`, then constant | call config, feature block, settings, `low`; the profile `runtime` block is not consulted | A model change in `runtime` does not touch the validator |
| Secondary validator | the Lane B bundle's own confidence feature block, then settings, then constant | same | |
| Bbox | call config, feature block, `settings.bbox_model`, constant | n/a | No JP profile or feature config checked sets `bbox_model`, so the constant applies |
| Classification | classification profile `llm.model`; fallback environment `LLM_MODEL` | profile `llm.reasoning_effort` | Own profile table; read per job (as recorded in the project notes) |

Consequences you can use: a change of `runtime.model` moves the primary and not the validator; a change to a validator needs the feature-config key or the profile's feature block; a change to the bbox model is possible only by adding the key, and a reasoning-family name there silently turns box drawing off (Case CI).

## The state at the time of writing

Class labels used in this series: Model class A is a fast, cheap reader on the `gemini` code path (no effort is sent to it); class B is a small reasoning model; class D is a mid-size reasoning model; class J is the strong reasoning model. Re-read the config before you quote any of this. On the develop checkout, on the three forms that have a second lane (a medical certificate, a medical treatment report and a request form), the primary and the Lane B primary use Model class J at effort `low`, temperature 0, and the validators use Model class A (a fast reader that takes the `gemini` code path and receives no effort). One form, the contracted physician declaration, still has the older roles: Model class A as primary and Model class B at effort `low` as validator. The classification default profile uses Model class D at effort `low`; a second classification profile uses Model class B at effort `low`. Appendix D maps the classes to names.

This arrangement came from a deliberate role swap (Case T): the stronger reasoning model became primary, the cheap reader became validator, and the gains showed up in LOW cells while HIGH precision stayed equal. Some follow-up regressions were format-level (a list separator and a zero-day wording) and were fixed by a per-field character map and a hint rewording, not by another model.

## Code change or config change

| You want to change | Kind | What it needs |
|---|---|---|
| Model id, effort, temperature, image detail | Config only | Git file and the deployed item; no image build |
| Validator or bbox model | Config only | Feature-config key or profile feature block |
| Classification model | Config only | Classification profile item; read per job |
| A new model family that must be routed as reasoning | Code | Prefix list in `llm_service.py` plus a unit test |
| Token budget per effort, retry policy, limiter | Code | `llm_service.py` constants |
| A new response shaping rule | Code | Service change |

Two copies exist: the git copy of the profiles and feature configs, and the deployed copy in the configuration tables. The deployed copy runs. A combined change goes in the order code, then profile, then feature configs, with the current deployed items saved first, as recorded in the release notes of the project. Page 10 and the companion series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" cover the procedure.

## Stale-document examples

- The main knowledge file for the service still presents the older roles as current and the strong model as a candidate. The profiles show the swap. Code wins.
- The same file records a correction saying the newest family is not routed as reasoning. The code has the prefix and a unit test, so the correction is outdated.
- Two configuration docstrings in the classification code say reasoning models are rejected at start-up. The service only logs an informational message and passes the effort on; the default classification profile uses a reasoning-family model (Case CT is a related symptom: a malformed model id returned the fallback class in about 0.3 seconds with no error).
- `is_reasoning()` and `supports_vision()` exist on the service but nothing in the application calls them; the class docstring about a proxy 504 with images does not describe the production path.

## Other services

The eKYC service is a separate TypeScript service. It reads its model from a remote configuration once per warm container (Case Q), so a configuration change takes effect only after a cold start. The service tree in this checkout holds configuration for more than one country; this series reads the JP forms with a second lane and does not cover the others.

## Key takeaways

1. There are six roles, each with its own model setting and its own precedence chain; change the one you mean to change.
2. The validator does not read the profile `runtime` block, and Lane B reads only its own bundle: a single edit never moves all roles.
3. Most model changes are config-only, but a new family prefix, a budget or a retry rule is a code change.
4. The deployed copy of the config runs; the git copy is only the source. Re-read both before you quote the current state.
5. Notes age faster than code. Treat any note that names a current model as a lead.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Appendix D: Model Role and Setting Catalogue]]

Navigation: Previous: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[Home]] | Next: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. How Reasoning Models Are Called: Effort, Budgets and Routing

# 4. How Reasoning Models Are Called: Effort, Budgets and Routing

Navigation: Previous: [[3. The Model Roles in the Pipeline]] | [[Home]] | Next: [[5. Evaluating a Model Change]]

---

**Time:** 6 minutes.
**Say this:** "A model name goes into one door, and the service decides by the spelling of that name which of three paths the call takes. On the reasoning path it sends an effort and a token budget and no temperature. On the others it does not. A name the service does not recognise goes down the default path without a warning. So 'we set effort low' is a claim about the service, not about the config file, and you check it in the logs."

## Routing by family

The service lower-cases the model name, keeps the part after the last `/` (so a provider prefix is dropped), and decides in this order (`_model_family` in `app/pipeline/llm_service.py`):

| Step | Test on the name | Family label |
|---|---|---|
| 1 | Starts with `gemini` | `gemini` |
| 2 | Starts with any entry of the reasoning prefix tuple | `reasoning` |
| 3 | Anything else | `gpt4` (the default path) |

At the time of writing the prefix tuple has eleven strings in five commented groups: two dash-notation small models, a dot-notation versioned family, an un-versioned chat entry, the newest generation family, and the o-series. Matching is `startswith`. The newest family was added after the validator study found it on the default path (Case AY); a unit test (`tests/test_llm_reasoning_effort.py`) checks that three names of that family (one with a provider prefix) route as `reasoning`, that a `gpt4`-class name stays `gpt4` and that a `gemini` name stays `gemini`. An older note that says the newest family is not routed as reasoning is stale.

The consequence is a class of silent failure: a model whose name does not match any prefix does not fail. It takes the `gpt4` path, gets a temperature and no effort, and uses the provider's own default depth.

## What each path sends

| | `gpt4` | `reasoning` | `gemini` |
|---|---|---|---|
| Call | SDK `beta.chat.completions.parse` with the Pydantic class | `chat.completions.create` with strict `json_schema` | `chat.completions.create` with `json_object` |
| Structured output | Enforced by the SDK | Enforced by the schema (every object `additionalProperties false`, all properties required, defaults removed) | A schema hint is appended as text to the last user message; not enforced by the provider |
| Effort | Not sent | Sent (`low`, `medium` or `high`) | Not sent |
| Temperature | Sent | Omitted | Sent |
| Token cap | Not set | `max_completion_tokens` by effort | Not set |
| Special | | Truncation raises an error | A one-element list result is unwrapped; `enforce_schema=True` switches to strict `json_schema`, and only bbox detection passes it |

Effort values are checked at construction: anything other than low, medium or high (any case) raises a `ValueError`. The effective effort of a call is the call argument or the instance default; it is ignored outside the `reasoning` path. The constructor default chain is the argument, then settings, then the constant `low`.

## Effort budgets and truncation

The budget covers hidden reasoning tokens plus the answer.

| Effort | `max_completion_tokens` |
|---|---|
| low | 8000 |
| medium | 20000 |
| high | 40000 |

An unknown effort key falls back to 8000. If the provider stops with `finish_reason` equal to `length`, the service raises a `RuntimeError`; it never returns an empty result. Empty content with a schema also raises. `RuntimeError` is not in the retry list, so a truncation is not retried, and the segment comes back with empty fields and an error string (the whole-document segment path catches the exception and records its message). This is the mechanism behind Case Y: a reasoning validator returned nothing for a whole form after its output was cut. The current code is schema-constrained and raises; an older note still lists the status as unverified. Usage lines (effort, budget, completion, reasoning and output tokens, finish reason) go to the application log; no metric stores them.

## Retries, limiter, concurrency and timeouts

| Mechanism | Rule (read in code) | Trap |
|---|---|---|
| Retry count | `LLM_MAX_RETRIES` default 3 is the number of total attempts (a loop of 1 to 3), so at most 2 retries | The module docstring calls it "max retry attempts" |
| Retryable errors | Rate limit, timeout, connection, internal server (5xx) | 400, 401, 422 and `RuntimeError` fail at once |
| Delay | `min(2 * 2^(attempt-1), 60)` plus a random 0 to 1 second; a rate-limit `Retry-After` replaces the backoff term (plus jitter) | Env overrides exist for base, max and jitter |
| Rate limit | One process-wide token bucket, capacity `llm_rate_limit_rpm` (default 60), refill rpm/60 per second, starts full; it sleeps, it does not reject | Per process, not per fleet |
| Concurrency | One process-wide semaphore, default `llm_max_concurrent` = 5; connection pool = concurrency + 2 | |
| Order per attempt | Limiter, then semaphore, then the call; re-acquired on every retry | A retry costs a new token |
| Per-job segments | A per-job cap on concurrent segment calls (setting default 4; the service class falls back to 3 when none is passed) | |
| Timeouts | connect 10 s, read 300 s, write 30 s, pool 5 s; the first three are env-overridable | The harness uses a 120 s request timeout |

Defaults are not deployed values: production overrides were not found in the deploy files of this checkout, so read the deployed environment before you reason about throughput. TLS verification is on by default; the workspace rule is never to turn it off. An illustration of the worst case for one call is three read timeouts plus about 8 seconds of backoff, which is a bound, not an expectation.

## Silent-failure classes

| Class | What happens | How to see it | Case |
|---|---|---|---|
| Unknown family | Default path, no effort, temperature sent | The `llm_call_completed` event has no effort for that model; a reasoning-token probe differs by effort | AY |
| Truncation | Error, empty segment, not retried | Error string in the segment result; count of missing outputs | Y |
| Payload rejection by a proxy | Failed segment, empty fields, the other lane's fields remain | Primary field count of the run | CQ |
| Images dropped by a proxy | The model answers without the image | Direct call through the exact production path; the experiment docs mark such a condition BLOCKED | |
| Bbox model in the reasoning family | Box drawing is skipped; a warning is logged; no review image | Missing review images for LOW cells | CI |
| Effort not settable | The eKYC remote config has no effort key in the handler type on this checkout; the default applies | Probe of reasoning tokens; service version check | CP |
| Config not reloaded | Warm containers keep the first load | Model events in the logs, verdict MODEL_CONFIRMED | Q |

About images: the service sends segment images as base64 PNG with the `detail` value from the profile. It has no allowlist and no image-stripping code; `supports_vision()` exists but nothing calls it. A recorded direct-call study found that ten models returned valid image extractions through the production path with 0 errors; that says nothing about other models or other proxies. On some proxies and models, image stripping has been seen; the test is a direct call, not a belief.

## Gemini-path notes

Effort is never sent on this path, and temperature 0 is sent. A recorded probe by effort setting showed that some models of this kind think by default and others do not, which makes "effort low" mean different things on different models (a single probe, so indicative). Because the schema is only a prompt hint by default, a format mistake from this path shows up as a parse error or a wrong field, not as a provider rejection.

## What to do before a model or effort change

1. Say which family the new name routes to (run the routing rule on the name, or read the unit test).
2. Check the effort path for that family: sent, ignored or not settable.
3. Pick the budget for the effort and check for `length` finishes in a small run.
4. Prove the served model and effort from the call events, not from the config.
5. Record the retry and timeout values of the environment you measured in (page 7).

## Key takeaways

1. The spelling of a model name picks one of three call paths; an unknown name takes the default path without a warning.
2. Effort, temperature and token budget are sent or omitted by family; "effort low" is true only where the service sends it.
3. A truncated reasoning answer raises, is not retried and leaves an empty segment: count missing outputs.
4. `LLM_MAX_RETRIES=3` means three attempts; the rate limit and concurrency defaults (60 per minute, 5 in flight) are per process and may differ in production.
5. Verify the served model, family and effort in the call events before any measurement counts.

---

Related: [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix D: Model Role and Setting Catalogue]]

Navigation: Previous: [[3. The Model Roles in the Pipeline]] | [[Home]] | Next: [[5. Evaluating a Model Change]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Evaluating a Model Change

# 5. Evaluating a Model Change

Navigation: Previous: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Home]] | Next: [[6. Cost and Call Counts]]

---

**Time:** 7 minutes.
**Say this:** "We evaluate a model change on a ladder, cheapest rung first. A weak candidate should die on the cheap rungs, and a strong one has to survive the expensive ones. Every rung has the same three questions: did the model we meant actually run, is the difference bigger than the noise of the same setup, and did anything else get worse? And we are honest about which rungs have a committed tool and which were scratch work."

## The ladder

The ladder below is the recorded practice of the validator study, the bug-fix procedure and the experiment guide. Rungs 1 and 2 are what made the study cheap; rungs 3 and 4 are the gate.

| Rung | What it answers | Cost | Tool status |
|---|---|---|---|
| 1. Validator-only screening | Which candidates read the fields well, how stable they are, how long they take | Low: one role, frozen documents, no primary, no confidence step | Method documented; the scripts were scratch files outside the repository |
| 2. Offline pairing | What the LOW rate and escaped HIGH-wrong would be if this validator ran next to the saved primary outputs | Very low: no model calls | The 2x2 correctness analysis is committed; the LOW/HIGH simulation script was scratch |
| 3. Full arms with gates | Does the whole pipeline improve, and what else moves | Medium: baseline and candidate on the pinned frozen set plus the bug-report cases | Committed matrix runner and MLflow tracking |
| 4. Staged repeats | Is the gain real and larger than the noise | Medium to high | Rule in the bug-fix procedure; not machine-enforced |
| 5. Real DEV jobs | Does the deployed config behave like the harness | Low | Procedure |
| 6. UAT repeats | Same documents, deployed UAT | Medium | Procedure |
| 7. Production post-check | Does production match UAT within the UAT noise | Low | Release procedure (see the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises") |

### Rung 1: validator-only screening

The production validator call is run on its own: same bundle, same service class, no primary extraction and no confidence step. Documents are frozen ones, scored against frozen ground truth with the canonical comparator. In the recorded study, about 2662 cells per repeat over 71 documents; three repeats, and two expensive candidates got two. Metrics: accuracy, cells that change across repeats, pairwise "A right and B wrong" counts, time per document and retries. Two recorded insights are worth keeping. The study found the lever in the validator model, not the comparison rules (Case W). And the first screening was run at the wrong effort for the newest family because of the routing gap (Case AY): screening is only as true as the call path.

### Rung 2: offline pairing

Pair the saved primary outputs with the saved validator outputs and recompute HIGH and LOW. In the recorded study the simulation predicted a LOW rate of 3.7 percent where the real full arm gave 3.45 percent, and it reproduced two older real arms within noise. The committed part is `OutcomeCounts` in `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py`: four cells (both correct, primary only correct, validator only correct, both wrong) and derived rates (validator rescue rate, primary rescue rate, shared-error Jaccard, phi correlation). The analysis refuses evidence that is not comparable. It is a correctness analysis; it does not by itself compute HIGH or LOW.

### Rung 3 and 4: full arms and staged repeats

```mermaid
flowchart TD
  A["Plan: pinned frozen set, gates, variants, repeats"] --> B["Run 1 baseline and 1 candidate, same session, interleaved"]
  B --> C{"Improvement and no obvious gate failure?"}
  C -->|no| D["Negative result: stop, next lever"]
  C -->|yes| E["Audit the raw outputs: gain real, no overfit wording"]
  E --> F["Run the 2 extra repeats of each: 3 + 3"]
  F --> G["Gates against the WORST baseline run"]
  G --> H["Per-document list: every document that got worse"]
  H --> I{"All gates pass?"}
  I -->|yes| J["PASS with named regressions, if any"]
  I -->|no| K["Next lever, or a trade-off accepted by the owner in writing"]
```

The staged rule (bug-fix procedure, Phase 2): run one baseline and one candidate first; read the first pass; if it shows no improvement or an obvious gate failure, stop and record a negative result; only after an audited improvement run the other two repeats of each. Never start 3 + 3 automatically.

The gates, versus the worst baseline run (`docs/guide/metrics-and-privacy.md`): target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents. The text does not say whether "retry rate" is per call or per document: write your definition into the plan. The eKYC gates in its bug-fix profile are a proposed baseline until a human tunes them.

Further rules from the procedure: use the dataset version the plan names, never "latest"; rerun the bug-report cases automatically with the matrix (`--bu-cases auto`) and require that no promoted case gets worse on its confirmed fields; before "PASS", list every document whose target field got worse, even when the aggregate improved (Case AG is the earlier example); stop iterating when accuracy exceeds 95 percent or three different approaches in a row each gain under 2 points.

## Prove the model that ran

| Service | Evidence | Verdicts |
|---|---|---|
| JP service | The `llm_call_completed` event carries model, role, family and (reasoning only) effort; the client-init line shows the default model and family | Read the events for the arm's time window |
| eKYC service | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` reads the model events and the config-load marker in a window; read-only; writes value-free evidence | MODEL_CONFIRMED (events exist and all name the expected model), MIXED, OTHER_MODEL, NO_EVENTS; exit code 0 only for MODEL_CONFIRMED |
| eKYC matrix | `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` requires `--expected-model` and `--model-verification` (`cloudwatch` or `asserted`); `--expected-effort` is optional | Refuses to run without them |

Also assert that the primary produced fields: record the primary field count of each document and block an arm with too few (Case CQ). Case Q is the reason for this section: a deployed configuration is a permit, not a licence plate.

## Noise: A/A and stability

- Repeats of the identical setup differ cell by cell. The spread of the baseline repeats is the noise band for "regressions within noise". One recorded form had roughly 440 of 4576 confidence cells flip between repeats of the same variant; another pair of develop repeats differed on 5 fields.
- Compare models with at least three repeats and a per-cell majority; in the recorded study the other candidates changed between 43 and 303 of 2662 cells between repeats, the most stable changed 17 (Case CN).
- Interleave baseline and candidate in the same time window. Provider speed varies by time of day; two baselines hours apart differed on about 30 unrelated cells. Do not edit a profile while a run reads it.
- Prompt wording is noisy even at temperature 0. Judge a wording on a repeated probe (for example 15 documents times 6 repeats), not on one run. Three wordings of one hint gave very different counts of unwanted zero-wording cells on a repeated probe (the project notes record the figures in different forms, so none is quoted here).
- With small sets, a handful of documents per form is directional only.

## Pitfalls on the ladder

| Pitfall | Example | Control |
|---|---|---|
| Harness input differs from production | An old evaluation runner rendered images about 1.33 times larger than production (Case AU) | Send the original uploaded bytes and the production page size |
| A model fills blanks | Default filled into blank boxes created false LOW (Case CO) | Score blank-field behaviour on its own |
| LOW goes down but HIGH-wrong goes up | A third read on disagreeing cells roughly halved the modelled LOW rate but raised escaped HIGH-wrong by about 9 to 18 cells; not adopted (Case CV) | Gate on escaped HIGH-wrong, not on LOW alone |
| A pass on a subset | One reported document fixed, release documents worse (Case B) | Full set and the bug-report pass |
| Latency compared across setups | Different concurrency, timeout or retries | Execution contract (page 7) |

## What is committed and what is not

Committed: the matrix runner, MLflow tracking, the 2x2 pairing analysis, the comparability check (page 7), the eKYC model check and snapshot scripts, the repeat orchestrator (`scripts/run/repeat_condition.py` in `ocr_eval_mlflow`) and the variance analyser (`scripts/run/run_variance.py` in the same repository). Not committed: the validator-only screening scripts and the LOW/HIGH simulation. Do not cite them as repository tools; the demo (page 9) rebuilds the ideas on invented models.

## Key takeaways

1. Use a ladder: screen the role alone, simulate offline, run gated arms, repeat in stages, then verify on deployed environments.
2. Stop early: a candidate that fails the first pass is a recorded negative result, not a reason to spend the other repeats.
3. Prove the served model and effort from the call events before any arm counts; also assert that the primary produced fields.
4. Judge differences against the A/A noise band and the worst baseline run; list every document that got worse.
5. Name which tools are committed and which were scratch; do not present a scratch result as a repeatable procedure.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Home]] | Next: [[6. Cost and Call Counts]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Cost and Call Counts

# 6. Cost and Call Counts

Navigation: Previous: [[5. Evaluating a Model Change]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[7. Latency, Concurrency and the Execution Contract]]

---

**Time:** 6 minutes.
**Say this:** "We do not know what a document costs. No file in the repository records a cost per document, a token count per document or a monthly bill. What we can do is count calls, because the structure of the pipeline fixes how many calls a document makes, and multiply by a price if one is recorded. I will show the formula, a worked example with illustrative numbers, and the list of things we cannot say. The honest message is: cost is the fourth axis, and today it is the one we measure least."

## What is recorded and what is not

| Item | Status at the time of writing | Source class |
|---|---|---|
| Price per 1M input and output tokens | Recorded for ten model classes in the project knowledge file, 'as recorded on 2026-11-13' (the day the validator study was written up). Units are written "$ per 1M"; per 1M tokens is the evident reading, the file does not say so | Private project note |
| Price for the models that currently act as primary extraction and as validator on most forms | The strong reasoning class used as primary is in the table. The cheaper validator class and the older primary class have **no recorded price** | Gap |
| Cost per document, per form, per month | **Not recorded anywhere** (searched the service, the harness, the workbench and the docs) | Absence |
| Tokens per call | Logged by the service for reasoning calls only (completion, reasoning and output tokens, in the application log). Not stored in the API response or as a metric | Code |
| A cost metric in the evaluation workbench | The lane publication check looks for a metric named `cost.usd_per_1k_docs` and a `cost_basis` tag and only warns "no cost metric recorded". No script in the three evaluation packages writes that metric (checked by search) | Code |
| Human review cost per LOW field | Not recorded. See the confidence series for how to model it | Gap |

So every cost-per-document number in this series is ILLUSTRATIVE (built from the formula below) or SIMULATION (the demo). None is a measurement.

## The recorded prices, as recorded

These are the only prices the project notes contain. They sit next to the accuracy findings of the validator study. Class labels are used instead of model names; the names are in Appendix D.

| Class (descriptive) | Input / output, $ per 1M, as recorded | Why it is in the study |
|---|---|---|
| Cheapest reasoning-family class | 0.1 / 0.5 | Cheap but slow under load and unstable between repeats |
| Mid-priced class that scored best and most stable | 1 / 5 | Chosen as validator in the study, later used as primary on three forms |
| Mid-priced classic class | 2.5 / 15 | Slow and middling accuracy |
| Premium class | 10 / 50 | Many retries, slow |

Two warnings. First, a price per token is not a price per document: a reasoning call also pays for hidden reasoning tokens, so the same model costs more at a higher effort. Second, the price list was a snapshot. Prices change; re-read the provider's current list before a decision.

## The formula

Calls per document come from the structure (derived from the code; counts drift when a profile changes):

```
calls = extraction calls
      + Lane B extraction calls          (if the form has a second lane)
      + validator calls                  (same number as the Lane A extraction calls)
      + secondary validator calls        (same number as the Lane B extraction calls)
      + bbox calls                       (one per review segment, made speculatively)
      + retries                          (up to 2 extra attempts per failed call)
```

Rules read in the code:

| Rule | Detail |
|---|---|
| Whole-document profile | One call per page (the segmenter default for an empty layout was not read; this is the recorded design statement) |
| Segmented profile | One call per region per page that holds at least `min_fields_per_segment` fields; the value is 1 in every JP profile read, so every region with a field is called |
| Validator | Runs the same bundle through the same service class, so it makes as many calls as the lane it checks |
| Bbox detection | One call per review segment. Single-page A4 forms are reviewed as one segment; one form is an A3 scan reviewed as two. The call starts speculatively and is cancelled if unused, so assume it is paid even when no field is LOW (the cancel may save part of it; how much was not measured) |
| Retries | `LLM_MAX_RETRIES=3` means 3 total attempts, so at most 2 retries. Only rate-limit, timeout, connection and 5xx errors are retried |
| Classification | One call per file; a PDF uses its first page only |

Current region counts (at the time of writing; re-read the profiles): the request form has a whole-document Lane A and 5 Lane B regions; the certificate form has a whole-document Lane A and 7 Lane B regions; the treatment report has 2 Lane A regions and 1 Lane B region; the declaration form has 6 regions and no Lane B.

```mermaid
flowchart LR
  D[One page] --> E[Lane A extraction: 1 call]
  D --> F[Lane B crops: 5 calls]
  E --> V1[Validator A: 1 call]
  F --> V2[Validator B: 5 calls]
  D --> B[Bbox detection: 1 call]
  V1 --> M[Compare and merge]
  V2 --> M
  B --> M
```

## Derived call counts for one page (ILLUSTRATIVE assumptions: one page, every region active, no retries)

| Form shape | Extraction | Lane B | Validators | Bbox | Total |
|---|---|---|---|---|---|
| Whole-document Lane A plus 5 crops | 1 | 5 | 1 + 5 | 1 | **13** |
| Whole-document Lane A plus 7 crops | 1 | 7 | 1 + 7 | 1 | **17** |
| 2 regions plus 1 crop | 2 | 1 | 2 + 1 | 1 | **7** |
| 6 regions, A3 scan, no Lane B | 6 | 0 | 6 | 2 | **14** |
| Classification | 1 | 0 | 0 | 0 | **1** |

The bbox count is the speculative part of the model. Treat the totals as upper-ish planning numbers, not as billing facts.

## A worked example, all numbers ILLUSTRATIVE

Take the 13-call form. Assume (ILLUSTRATIVE, not measured) 3,000 input tokens and 1,500 output tokens per call including hidden reasoning, the same for every call. Cost per call = input tokens x input price + output tokens x output price.

| Role (calls) | Assumed price, $ per 1M in / out | Cost per call | Cost for the role |
|---|---|---|---|
| Extraction + Lane B (6) | 1 / 5 (the recorded mid-priced class) | $0.0105 | $0.063 |
| Validators (6), cheap class | 0.1 / 0.5 (ILLUSTRATIVE stand-in; the real price is not recorded) | $0.00105 | $0.0063 |
| Bbox (1), cheap class | 0.1 / 0.5 (stand-in) | $0.00105 | $0.00105 |
| **Total per document** | | | **about $0.070** |

What the arithmetic teaches, independent of the made-up token counts:

| Alternative (same calls) | Validators priced at | Validators cost | Total | Reading |
|---|---|---|---|---|
| Cheap validator | 0.1 / 0.5 | $0.0063 | about $0.070 | Extraction is about 90 percent of the bill |
| Same price as the extractor | 1 / 5 | $0.063 | about $0.127 | Validators now equal the extractor |
| Premium validator | 10 / 50 | $0.63 | about $0.69 | The validator is about 90 percent of the bill |

A validator is cheap only while its price per call is small, because it makes as many calls as the lane it checks. That is why the validator study (page 5) cared about latency and retries and not only accuracy.

Retries add cost. If 2 percent of calls fail once (ILLUSTRATIVE), 13 calls become about 13.3 attempts per document; the worst case for a call is 3 attempts. A failed attempt that ends in a timeout can also hold a slot for up to the read timeout (page 7).

Throughput ceiling, derived: the per-process limiter defaults to 60 calls per minute, so at 13 calls per document a process can sustain at most about 4.6 documents per minute, and at 17 calls about 3.5. The production values of the limiter were not found in the deployment files of the checkout, so the real ceiling is unknown. This is a latency and capacity limit more than a cost limit (page 7).

## Cost levers, and what we actually decided

| Lever | Effect on calls or price | What the project decided or recorded |
|---|---|---|
| Lower effort | Fewer hidden reasoning tokens; fewer truncations | Effort stays low by owner rule; medium was tried and was no better, about 24 percent slower (Case CW) |
| Cheaper validator | Price per validator call | Only if accuracy and stability hold; the cheapest class was unstable and slow (Case CN) |
| Fewer crops | Fewer Lane B and secondary validator calls | A crop exists to fix a defect; cost is a reason to review old crops, not to drop them blindly |
| Skip bbox | Saves the speculative call | Only through the `llm_bbox_detection` flag; it removes review images, which the reviewers use |
| Third read on disagreeing cells | One extra call on LOW cells | Modelled offline, not adopted: it lowered LOW but raised escaped HIGH-wrong (Case CV) |
| Retry less | Fewer repeated attempts | Retry settings are code and environment; the gate is retry rate at most 5 percent, undefined per call or per document |

None of these levers has a recorded dollar effect. They are decisions on accuracy, latency and risk that happen to change cost.

## What to record from tomorrow

1. Tokens per call (input, output, reasoning) as a metric, not only a log line.
2. The price used, its date and its source, in the same record as the run.
3. A `cost.usd_per_1k_docs` value with a `cost_basis` tag, so the existing publication check stops warning.
4. The number of calls per document that the run really made (count the call events).

## Key takeaways

1. The repository records prices for some model classes and no cost per document; every per-document figure here is illustrative.
2. Calls per document follow from the structure: extraction, crops, validators that mirror the lanes, and one speculative bbox call per review segment.
3. The validator mirrors the lane it checks, so its price per call matters as much as the extractor's.
4. Retries are at most 2 per call and add cost and latency; the limiter caps throughput in calls, not in documents.
5. Start recording tokens, price date and call counts with every run; without them cost stays a guess.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]] | [[Appendix D: Model Role and Setting Catalogue]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[5. Evaluating a Model Change]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[7. Latency, Concurrency and the Execution Contract]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Latency, Concurrency and the Execution Contract

# 7. Latency, Concurrency and the Execution Contract

Navigation: Previous: [[6. Cost and Call Counts]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]

---

**Time:** 8 minutes.
**Say this:** "A latency number means nothing without its setup. The same model can look fast or slow depending on how many documents run at once, which retry and timeout settings are used, and what the provider was doing that hour. We keep an execution contract next to every latency figure, and the comparison code refuses to compare runs when the contract is missing or different. I will go through where the time goes in one document, what the limiter and the semaphore do, how to read a p95, what the contract really contains in the code, and why every latency number in this series says 'harness only'."

## Where the time goes in one document

```mermaid
flowchart TD
  S[Submit] --> E[Extraction calls: Lane A and Lane B]
  S --> P[Prefetch: validators and bbox start early]
  P --> V[Validator calls: A and B run together]
  E --> C[Compare and merge]
  V --> C
  C --> R[Review image if a LOW field exists]
  R --> O[Result]
```

| Stage | Behaviour read in the code | Consequence |
|---|---|---|
| Extraction | One call per page or region; regions run in batches of at most `max_concurrent_segments` (default 4 in settings; the service class falls back to 3 if none is given) | A form with many crops waits in batches |
| Validator | The executor starts the next feature's prefetch before it awaits the current one, so validators run while extraction runs; the primary and the secondary validator run together | The total is close to the slower path, not the sum |
| Bbox detection | Starts speculatively in the same prefetch and is cancelled if unused | Hides its time behind the other work, costs a call (page 6) |
| Review image | Built only if at least one field is LOW | Extra seconds only on documents with LOW cells |
| Retries | Wait about 2 to 3 s, then 4 to 5 s between attempts, plus the failed attempt's own time | A retried call can add a minute (below) |

Recorded harness numbers (local runs over a shared proxy, three forms, 63 to 71 documents, at the time of writing): total mean about 17 to 20 s, p95 about 20 to 25 s, validator time mean about 15 to 18 s. The validator time dominates, which fits the overlap: the slower of the two paths sets the total. A second lane of focused crops was recorded at mean about 5 s against about 20 s for the main lane, and the combined time stayed close to the main lane because the lanes run in parallel.

**Harness only.** The repository holds no production latency percentiles. The trace and snapshot scripts support DEV and UAT, and production monitoring is assigned to DevOps in the release procedure. Never quote these harness values as the production latency.

## Concurrency: four different limits

People say "concurrency" for several things. Keep them apart.

| Limit | Default | Scope | What it does |
|---|---|---|---|
| Document concurrency in the harness | 1 | One evaluation run | How many documents the run sends at once; above 1 is load evidence, not a baseline |
| Segments per job | 4 in settings | One job | Extra regions wait in batches |
| In-flight model calls | 5 (`llm_max_concurrent`) | One process | A semaphore; the HTTP pool allows this plus 2 connections |
| Call rate | 60 per minute (`llm_rate_limit_rpm`) | One process | A token bucket: starts full, refills rpm/60 per second, one token per attempt, sleeps instead of rejecting |

Order per attempt: limiter, then semaphore, then the call. A retry goes through both again. The logged call duration covers the limiter wait, the semaphore wait and the request itself; the two waits are also logged separately. Each attempt logs its own event with its own duration; the wait fields are on the success event only. So read the separate wait fields to tell queueing from a slow model.

The defaults above are code defaults. The deployed values were not found in the deployment files of the checkout, so say "default" unless you read the running service.

Analogy: the token bucket is the ticket dispenser at a toll plaza and the semaphore is the number of open lanes. Cars do not drive slower when the queue grows; they wait. That is why p95 rises with load while the per-call time stays the same.

## Reading a p95

p95 is the value that 95 percent of documents beat. With 20 documents it is the second-slowest, so one slow document moves it. With 6 documents it is almost the maximum.

| Question | Answer |
|---|---|
| Method | Nearest rank: sort, take the value at rank ceil(0.95 x n). Other tools interpolate; say which you used |
| Sample size | Report n beside p95; below about 20 documents treat it as indicative |
| Gate | In the repository the gate is p95 at most +25 percent against the worst baseline run, and retry rate at most 5 percent (the retry rate has no definition per call or per document in the gate text) |
| Window | Run baseline and candidate interleaved in the same window; two baselines hours apart differed on about 30 unrelated cells, and provider speed changes over a day (recorded in the project notes) |
| Accepted exceptions | An arm with p95 +32 percent was accepted by the owner because the target cells were fixed in every repeat (Case CY). The acceptance is a decision, recorded in the change description |

## Retries and timeouts as latency sources

| Setting | Value | Note |
|---|---|---|
| Attempts | `LLM_MAX_RETRIES` = 3 means 3 total attempts, so 2 retries | The module docstring says "max retry attempts"; the loop shows the total |
| Backoff | min(2 x 2^(attempt-1), 60) s plus 0 to 1 s jitter; a `Retry-After` header replaces the backoff term | |
| Retried errors | Rate limit, timeout, connection, 5xx | A 400, 401, 422 or a truncation error is not retried |
| Service timeouts | Connect 10 s, read 300 s, write 30 s | Environment variables can change them |
| Harness timeout | 120 s request timeout by default | Not the service value; a harness result says nothing about the 300 s |

Derived upper bound for one call that always fails with a timeout: 3 attempts x 300 s plus about 8 s of backoff, about 15 minutes. In screening, the models with 39 and 85 retries were also the slowest (Case CN). Retries and p95 belong in the score.

A truncation is a different failure: a reasoning model that runs out of its completion budget (8,000 tokens at low effort, 20,000 at medium, 40,000 at high) raises an error, is not retried, and the segment returns empty fields with an error string (Case Y is the whole-document form of it).

## The execution contract

The documentation lists what must match before latency is comparable: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. That is eight items. The code is narrower.

| Layer | What it holds |
|---|---|
| Docs (experiments and metrics guides) | The eight items above; a missing value in the baseline means latency is reported as not comparable |
| Matrix runner (`ocr_eval_mlflow`) | An `execution_contract` with four keys: `parallel` (default true), `document_concurrency` (default 1), `request_timeout_s` (default 120.0), `max_retries` (default 3) |
| Pair comparison (`ocr_eval_workbench`, comparability module) | Six items per pair: form, dataset release, evaluation hash, document-set hash, field-policy hash, execution-contract hash. The contract enters as one hash |

Verdict words in the code, exactly:

| Situation | Check value | Final status |
|---|---|---|
| Item present on both sides and equal | PASS | PASS if every item passes |
| Item present on both sides and different | FAIL | NOT_COMPARABLE |
| Item missing or empty on either side | UNAVAILABLE | UNAVAILABLE |
| One item missing and another different | UNAVAILABLE and FAIL | UNAVAILABLE (missing wins) |

So the documentation's "not comparable when missing" is stricter in words than the code: the code says UNAVAILABLE for a gap and NOT_COMPARABLE for a mismatch, and checks missing first. Two further points: whether provider route, image detail, temperature and effort enter the hash through the pipeline identity was not confirmed, so do not assume the four recorded keys cover all eight; and a condition is BLOCKED, never scored as zero, when a document is incomplete, a lane has logical errors, the provider strips images or the response is truncated.

## Harness versus production

| Difference | Effect | Mitigation |
|---|---|---|
| Document concurrency 1 in the harness; real load is parallel | Harness p95 understates queueing | Run a load arm separately and label it load evidence |
| Timeout 120 s versus 300 s | Slow calls fail in the harness that would finish in production | Say which timeout applied |
| Image bytes: an older runner wrapped images as 72-dpi PDFs, about 1.33 times larger than production; newer lanes send raw bytes (Case AU) | Different image size changes accuracy and latency | Check the input path before comparing |
| Shared proxy, provider load by hour | Latency moves by window | Interleave arms in one window |
| Harness concurrency above 3 | A focused-crop profile hung once at 6 (Case CS) | Keep to the owner's cap of 3 for validator-only and matrix runs |
| Warm containers and cached config (PH) | The arm may not run the intended model | Verify the model from logs first (Case Q) |

Rollback of a latency regression is the rollback of the model change: revert config through the release procedure (the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises").

## Key takeaways

1. Extraction and validation overlap, so total time is close to the slower path; the validator usually sets it.
2. Concurrency has four limits (harness documents, segments per job, in-flight calls, call rate); queueing raises p95 without slowing any call.
3. Report p95 with n, the method, the window and the execution contract; the gate is +25 percent against the worst baseline run.
4. The code distinguishes UNAVAILABLE (missing) from NOT_COMPARABLE (different) and checks missing first; the runner records four of the eight documented items.
5. Every latency number in the repository is harness only; production percentiles are not recorded here.

---

Related: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[5. Evaluating a Model Change]] | [[6. Cost and Call Counts]] | [[Appendix E: Model Decision and Gate Rules]] | the series "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes"

Navigation: Previous: [[6. Cost and Call Counts]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Model Changes That Paid Off, Failed or Surprised

# 8. Case Studies: Model Changes That Paid Off, Failed or Surprised

Navigation: Previous: [[7. Latency, Concurrency and the Execution Contract]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[9. Live Demo: The Model Selection Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Eleven cases told in full and eight short ones from model changes on these forms. Some paid off, some failed a gate, and several surprised us because the model that ran was not the model we thought, or the setting we thought we had set was not applied. Each case is told in the same way: what we saw, what it taught, and what we do now. Every result is 'on these forms, this data, at that time'. None of them is a ranking of models, and the model names stay out of the page; they are in Appendix D."

## How the cases are told

Letters are the ones used across the series. Letters CI and CN onward belong to this series; earlier letters are reused when the story is the same. No ticket numbers, document values or model names appear. Models are described by class. All figures are recorded results from small frozen sets (6 to 44 documents per form), so a few points are noise-sensitive. Latency values are harness only.

## Case AY: a new model family ran at default effort

**Situation.** A validator study screened ten model classes. The effort was meant to be low for all.

**What happened.** The newest model generation was not in the routing list of reasoning prefixes. The service routed it like a classic model: temperature sent, effort not sent, so the provider default effort applied. The results labelled "low" for that family were really "default". A small probe of reasoning tokens showed it: 67 at default, 33 at low, 46 at medium and 57 at high on a tiny prompt (one probe, not a statistic).

**Lesson.** An unknown model name falls to the default family silently. Verify that effort is applied, from a probe or a log, for each family before you compare.

**What we do now.** The prefix is in the list (verified in code) and a unit test pins that the new family routes as reasoning. After the fix, the same class at low effort scored as well as at medium (97.5 against 97.6 percent validator-only) and was faster, so the rule "use low if validator-only accuracy at low is at least 96 percent" was met.

## Case CN: screening ranks noise and retries as well as accuracy

**Situation.** Validator-only screening on the same 71 frozen documents (about 2,662 cells per repeat, 3 repeats; two expensive classes got 2).

**What happened.** Accuracy ranged from 88.1 to 97.5 percent. The number of cells that changed between repeats ranged from 17 to 303. The cheapest class changed 201 cells and was slow under load. A premium-priced class and a weak class had 39 and 85 retries and ran about 87 to 137 s per document in the 6-way parallel screening setup (rough, shared proxy).

**Lesson.** A few points of accuracy mean little next to run-to-run noise. Retries and time per document are part of the score.

**What we do now.** At least 3 repeats and a per-cell majority before comparing models; retries and latency in the scorecard. The screening script itself was scratch outside the repository; only the method is documented (page 5).

## Case CO: a cheap model fills in a blank box

**Situation.** Ground truth never fills a blank checkbox with a default: three such fields were blank in 44 of 44 documents.

**What happened.** One cheap class wrote a default into those boxes. On one field it scored about 30 percent where another class scored about 95 percent. Each wrong default created a false LOW.

**Lesson.** Blank-field behaviour is a separate property. A model can score well overall and still make the confidence step worse.

**What we do now.** Score blank fields on their own line in the scorecard and look at them before the headline accuracy.

## Case W: a validator upgrade lowered the LOW rate with the gates passed

**Situation.** The confidence step compares a strong primary with a validator; about 65 to 69 percent of LOW cells were "primary right, validator wrong". Format-only comparator fixes covered about 10 of 573 disagreeing pairs.

**What happened.** The best class from screening replaced the old validator at low effort. Full arms: baseline 1 run, candidate 3 runs, on three forms (2,611 cells per run), plus the pass over promoted bug cases.

| Metric | Baseline validator | Candidate (3 runs) |
|---|---|---|
| LOW rate | 9.73% | 3.45%, identical in all 3 |
| HIGH precision | 97.62% | 97.98 to 98.02% |
| Escaped HIGH-wrong (cells) | 56 | 50 to 51 |
| LOW, main right and validator wrong | 179 | 9 to 10 |
| Total latency mean / p95 | 20.3 s / 24.8 s | 16.8 to 17.8 s / 20.3 to 25.2 s |
| Failed documents, validator retries | 0, 0 | 0, 0 |

**Lesson.** When the weak reader is the validator, change the validator, not the comparator. All gates passed. The candidate's validator was also more accurate than the primary on those fields (97.2 against 95.0 percent), so remaining LOW cells are mostly real difficulty.

**Limit.** The baseline was one run; the candidate three. Gains in LOW cells do not prove fewer wrong HIGH values, which is why the escaped HIGH-wrong row is in the gate.

## Case CR: offline pairing predicted the real arm

**Situation.** A full arm costs many model calls. Pairing saved primary outputs with saved validator-only outputs recomputes HIGH and LOW for free.

**What happened.** The offline pairing predicted a LOW rate of 3.7 percent where the real full arm gave 3.45, and it reproduced two older real arms within noise.

**Lesson.** The ladder (page 5) works: screen cheaply, pair offline, then pay for a few full arms. The committed code is the four-cell pairing analysis in the workbench (both right, primary only, validator only, both wrong, with rescue rate, shared-error Jaccard and phi correlation); the simulation script was scratch.

**Limit.** Three agreeing numbers on three forms are not a law. Keep the real arm as the decider.

## Case CP: a newer reasoning-family class at default effort failed the gates

**Situation.** A PH model candidate was tested against the baseline classic model, three repeats for the baseline and one arm for the candidate.

**What happened.** Baseline normalised accuracy 80.20 percent (repeats 80.13 to 80.23, so a noise floor of about 0.1 point on 61 documents). The candidate at default effort scored 78.79 percent; against the worst baseline repeat the overall delta was -1.69 points and two categories fell by more than the -2 point limit. Not adopted. A probe showed default behaving like medium (107 reasoning tokens at default, 83 at low, 117 at medium; one probe). The deployed PH service tree read here had no `reasoningEffort` key in the config handler, so effort could not be set through the config until a code change.

**Lesson.** The default effort is a hidden parameter. If you cannot set it, you cannot test the cheap setting. A low-effort arm was still pending at the time of writing.

## Case Q: the arm never ran the new model

**Situation.** PH reads its model config per channel from a remote document, and only fetches when its cached copy is empty.

**What happened.** Each warm container kept its first load. A candidate arm served the old model for its whole window (6 config loads in 4 hours; the containers loaded before the deploy took all candidate traffic). Differences between arm and baseline equalled repeat noise.

**Lesson.** A deployed config version is a permit; the log is the licence plate. Prove the served model from the logs before an arm counts.

**What we do now.** Force cold starts, then run the read-only model check, which reads the model events in a window and returns MODEL_CONFIRMED, MIXED, OTHER_MODEL or NO_EVENTS (exit code 0 only for MODEL_CONFIRMED). The matrix runner requires an expected model and a stated verification method.

## Case CQ: an incident arm that looked like a model failure

**Situation.** A main-model experiment: the current other-family primary against two newer classes of that family (one also at a lower thinking setting), with the validator fixed.

**What happened.** A payload guard on the proxy answered 413 for a large input (about 5.2 MB); the proxy surfaced it as a 500, the retries failed twice, and the pipeline silently fell back to second-lane fields only. In one form 18 of 44 documents lost their main extraction, with an empty error list. Two arms were contaminated and wall times (28, 26, 96 and 69 minutes) were not model properties.

**Lesson.** A pipeline that degrades without an error makes a failed arm look like a bad model.

**What we do now.** Record the count of primary fields per document and require a minimum (the recorded check used at least 20) before trusting an arm.

## Case CS: concurrency six hung a profile

**Situation.** Validator-only runs on a profile with focused crops.

**What happened.** At document concurrency 6 one profile hung; 3 documents at concurrency 1 took 34 s. The owner set a rule: validator-only and matrix runs use 3 only.

**Lesson.** Concurrency is a safety cap and part of the execution contract (page 7), not a free speed-up. It is a harness rule, not a measured property of the service.

## Case CT: a model-id typo returned a quick, empty answer

**Situation.** Classification reads its model from a profile file.

**What happened.** A model id with its dots and hyphen missing made client creation fail inside an exception handler. The service returned the fallback class in about 0.3 s with an empty class name and no visible error.

**Lesson.** Fast and empty is a symptom. Validate model ids in a config test. The class-default string in the config module is still the typo form at the time of writing; the profile value wins.

## Case T: a role swap fixed accuracy and moved the format

**Situation.** The strong reasoning class became the primary on three forms and the cheaper other-family class became the validator.

**What happened.** Three baseline and three candidate runs on 63 documents: canonical accuracy up on all three forms, HIGH precision and coverage equal, escaped HIGH-wrong not higher, 0 failures. The owner accepted that the gains sit in LOW cells. Follow-up regressions were format-level: a full-width comma where the ground truth uses the ideographic one (the confidence step ignores punctuation, so it stayed HIGH), and "0日" for unused months (the share of cells with the unwanted wording differed greatly between three wordings on one repeated probe).

**Lesson.** A model swap shifts output conventions. Test list separators and zero-value wording. The fixes were a per-field `char_map` and wording judged on repeats; medium effort was no better and about 24 percent slower (Case CW).

## Smaller cases used on other pages

| Case | Story in brief | Lesson |
|---|---|---|
| CV | A third call on disagreeing cells halved LOW in an offline model but raised escaped HIGH-wrong | LOW and HIGH-wrong trade off; the gate decides; not adopted |
| CW | Reasoning effort medium gave no gain over low on the fix and was about 24 percent slower | Set effort by measured accuracy at low first |
| CY | An arm with p95 +32 percent was accepted by the owner because the target cells were fixed in every repeat | Record who accepted what |
| CI | A bbox model whose name routes to the reasoning family makes box drawing skip silently (a warning only), so review images vanish; a prefix update can switch off an unrelated role | After any routing change, re-check every role |
| B | A model switch fixed the reported document but failed the gate on the other release documents; nothing shipped (told in the earlier series) | Full set and the bug-report pass decide |
| AG | An aggregate gain hid one printed-layout regression; accepted in writing (told in the earlier series) | List every document whose target field got worse before PASS |
| AU | The older harness rendered images about 1.33 times larger than production | Harness input must equal production input |
| Y | A whole-document reasoning validator returned all-null values when its output was truncated | Count missing output; the current code raises on truncation (a project note still says unverified) |

## Case index

Every case letter used anywhere on pages 1 to 10 and the appendices (A1 to A8), with the story and the pages where it is told or used.

| Case | One-line story | Pages |
|---|---|---|
| AG | An aggregate gain hid one printed-layout regression | 5, 8, A1, A5, A7 |
| AU | The evaluation harness rendered images larger than production | 5, 7, 8, A7 |
| AY | A model outside the reasoning-prefix list ran at default effort | 1, 4, 5, 8, 9, 10, A1, A4, A5, A7 |
| B | A model switch fixed the reported document but failed the gate on the others | 2, 5, 8, A7 |
| CI | A bbox model in the reasoning family silently skips box drawing | 3, 4, 8, A4, A5, A7 |
| CN | Screening showed 17 to 303 self-inconsistent cells and retries; cheap models were unstable | 1, 2, 5, 6, 7, 8, 10, A1, A4, A5, A7 |
| CO | A cheap model filled blank boxes with defaults, creating false LOW | 1, 2, 5, 8, 9, 10, A1, A5, A7 |
| CP | A newer reasoning-family class at default effort lost 1.69 points and failed the gates; effort not settable | 4, 8, A1, A5, A7 |
| CQ | A proxy guard made primary extraction fail silently; the arm looked like a model failure | 1, 4, 5, 8, 9, 10, A1, A2, A4, A5, A7 |
| CR | Offline pairing predicted the LOW rate of the real arm within noise | 8, 9, 10, A5 |
| CS | Harness concurrency 6 hung a focused-crop profile; cap 3 | 7, 8, 9, A1, A5, A7 |
| CT | A model-id typo returned the fallback class in about 0.3 s | 3, 8, 10, A4, A7 |
| CV | A third read lowered LOW and raised escaped HIGH-wrong; not adopted | 5, 6, 8, A1, A5, A7 |
| CW | Effort medium was no better than low and about 24 percent slower | 6, 8, A5, A7 |
| CY | An owner accepted p95 +32 percent for fixed target cells | 7, 8, A5, A7 |
| Q | An arm never ran the new model because warm containers kept the old config | 1, 3, 4, 5, 7, 8, 9, 10, A1, A2, A4, A7 |
| T | A role swap raised accuracy and moved list-separator and zero-day wording | 3, 8, A4, A5, A7 |
| W | A validator upgrade lowered the LOW rate with the gates passed | 2, 5, 8, 9, 10 |
| Y | A truncated reasoning validator returned all-null values | 4, 7, 8, 9, A4, A7 |

## Key takeaways

1. The model that runs is not always the model you named: unknown family, cached config and a silent fallback each produced a misleading arm.
2. Screening ranks noise and retries as well as accuracy; use 3 repeats and read blank-field behaviour on its own.
3. When the validator is the weak reader, change the validator; the full arm, with gates, decides.
4. A model swap shifts formats; test separators and wording, and judge wording on repeats.
5. Every result here is on these forms, this data, at that time; none is a ranking.

---

Related: [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]] | [[6. Cost and Call Counts]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Latency, Concurrency and the Execution Contract]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[9. Live Demo: The Model Selection Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Model Selection Demo Repo

# 9. Live Demo: The Model Selection Demo Repo

Navigation: Previous: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and six invented models. I will give one model name to the routing rule and watch it silently take the wrong path. I will price one document from its call count, screen the candidates, predict the confidence effect offline, apply the gates and then repeat the same arm to see what noise looks like. A change that is not a change must not pass. Then I will compare two latency runs and watch the tool refuse when the setups differ, and I will break the pipeline six ways to show that every silent failure has a check. Nothing here calls a model and every number is invented. The lesson is in the shape of each answer and in the exit code, not in the numbers."

> Before presenting: everything in the demo is invented. **SIMULATION: the six models M1 to M6, their accuracy, stability, latency, price, token counts and failure rates are made up, and every price and cost is ILLUSTRATIVE. The model names are synthetic prefixes (`gx`, `rx-small`, `rx.`, `rz` ...), not real ones.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, and `python3 -B tools/capture_expected.py --check` printed `PASS`, so the shipped `EXPECTED_OUTPUT.md` equals what the commands print. The 110 tests passed (`Ran 110 tests ... OK`, about 13 seconds on the machine used for this page). Where this page trims an output, it says so with a "[... trimmed: N line(s) ...]" line; no number is changed. The case letters are the ones of page 8; the stories behind them are not reproduced here. Layout, the mapping to production and the honest gaps are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from code that we read: family routing by name prefix, effort values and completion budgets (8000, 20000, 40000 tokens), the retry rule (3 means 3 attempts in total, so 2 retries), backoff from 2 seconds doubling up to 60 plus up to 1 second of jitter, the four retryable error classes, the documented defaults (60 requests per minute per process, 5 requests in flight), the service read timeout (300 s) against the harness request timeout (120 s), the four contract keys the matrix runner records, the six items of the comparability check, the order of its verdicts, the nearest-rank formula and the list of gates against the worst baseline run.
- **Series guidance**: the ladder of page 5, staged repeats (1 + 1, then 3 + 3), the A/A check before a change is believed, the effort rule "use low if validator-only accuracy at low reaches the threshold".
- **Demo choice**: the invented models, the data, the seeds, the cost gate (a candidate may cost at most 30 percent more per document than the baseline), the definitions of "retry rate" and "failed document", the 96 percent threshold of the effort rule and the way hardness is shared between models. They are labelled SIMULATION or DEMO CHOICE in the tool output or in `gates.json`.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no cloud login, no packages). Six invented models read invented documents of 20 cells; the tools then do what a model change review does: route a name, count calls and price them, screen, pair offline, score four axes against gates, repeat to measure noise, tag the execution contract, compute p95 and break the pipeline on purpose.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/catalogue.py`, `tools/simulate.py` | The models M1 to M6, field classes, call kinds, form templates; synthetic cells with shared hardness and seeded noise | [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] |
| `tools/routing.py` | Family by prefix, effort, budgets, request parameters, retry, token bucket, semaphore (virtual time) | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] |
| `tools/pipeline_calc.py`, `tools/arms.py` | Calls per document by role, cost, latency with overlap, limiter ceiling; a full-pipeline arm with readings, HIGH and LOW, calls, retries | [[6. Cost and Call Counts]] |
| `tools/screening.py` | Validator-only screening with stability over repeats; effort screening | [[5. Evaluating a Model Change]] |
| `tools/pairing.py` | Offline pairing: 2x2 counts, rescue, Jaccard, phi, predicted LOW rate | [[5. Evaluating a Model Change]] |
| `tools/selection.py`, `tools/ab_noise.py` | Gates against the worst baseline run, four-axis scorecard, Pareto view; seeded repeats, noise band, A/A, PASS, FAIL, INCONCLUSIVE | [[5. Evaluating a Model Change]] |
| `tools/contract.py`, `tools/p95.py` | Execution-contract tagging and the comparability verdicts; nearest-rank p95, limiter and semaphore queue | [[7. Latency, Concurrency and the Execution Contract]] |
| `tools/failures.py` | Six silent-failure scenarios, each ending with the check that catches it | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] |
| `tools/run_demo.py` | The single entry point (subcommands below) | this page |
| `tools/check_parity.py`, `tools/capture_expected.py`, `tools/report.py`, `tools/common.py` | Optional read-only comparison with a checkout; regenerate or `--check` the expected output; plain-text tables; exit codes and shared helpers | [[Appendix H: Demo Repo Location and Mapping to Production]] |

The module that applies the gates is `selection.py`, not `select.py`: a file named `select.py` would shadow the standard-library module of the same name for every script in `tools/`. The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
model_selection_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 29 commands (1065 lines), with exit codes
  gates.json                repository gates (VERIFIED text) and demo choices (cost gate, seeds)
  .gitignore
  tools/
    run_demo.py             entry: catalogue | route | audit | calc | screen | pair | select | decision | ab | contract | p95 | failures
    catalogue.py  routing.py  simulate.py
    pipeline_calc.py  arms.py
    screening.py  pairing.py  selection.py  ab_noise.py
    contract.py  p95.py  failures.py  report.py  common.py
    check_parity.py         optional: demo rules against the REAL code, read-only
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        110 unittest tests
```

```mermaid
flowchart LR
  C["catalogue: M1 to M6"] --> R["route and audit: which family"]
  R --> K["calc: calls, cost, latency"]
  K --> S["screen: validator only"]
  S --> P["pair: offline LOW rate"]
  P --> G{"select: gates and Pareto"}
  G -->|candidate passes| A["ab: repeats vs noise"]
  G -->|no candidate| N["next lever"]
  A -->|PASS, FAIL or INCONCLUSIVE| X["contract and p95: comparable?"]
  X --> F["failures: silent breaks and their checks"]
```

The idea behind the design: the simulator knows which model is good at what, the tools do not. A candidate is only "good" when the four axes, the gates and the noise band say so, and a clean-looking number from a broken setup (a stale prefix table, a stripped image, a cached config) is caught by a check, not by luck.

## Setup (1 minute)

Open a wide terminal (about 200 columns; several tables are wide). From the `model_selection_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Do not edit the demo folder. Output is deterministic: fixed seeds, no timestamps, no absolute paths.

```
$ python3 -B -m unittest discover -s tests
[... trimmed: 2 line(s) ...]
Ran 110 tests in 13.083s

OK
PASS
[exit 0]
```

```
$ python3 -B tools/capture_expected.py --check
PASS
[exit 0]
```

```
$ python3 -B tools/run_demo.py --help
usage: run_demo.py [-h]
                   {catalogue,route,audit,calc,screen,pair,select,decision,ab,contract,p95,failures}
                   ...

Entry point of the model selection demo. SIMULATION: invented models M1..M6,
real rules.

positional arguments:
  {catalogue,route,audit,calc,screen,pair,select,decision,ab,contract,p95,failures}

options:
  -h, --help            show this help message and exit

Exit codes: 0 ok, 1 FAIL / blocked, 2 bad usage, 3 INCONCLUSIVE / UNAVAILABLE.
[exit 0]
```

Exit codes of the demo: `0` ok, PASS or comparable; `1` FAIL, NOT_COMPARABLE, BLOCKED, routing audit failed or no candidate passes; `2` bad usage (unknown model, effort or scenario, or no subcommand); `3` INCONCLUSIVE or UNAVAILABLE. A non-zero exit code is part of the lesson. The first help screen above lists the twelve subcommands.

## Moment 1: one model name, two routing tables (1 minute)

Page 4: the service decides the family by the name prefix alone. Lower-case, keep the part after the last `/`, first matching prefix; an unknown name is not an error, it becomes the default family. Look at four things in the first output: the family, the parameters sent, `NOT sent: temperature`, and the budget. The effort goes with a completion budget that hidden reasoning shares with the output.

```
$ python3 -B tools/run_demo.py route --model rz-m5 --effort low
Routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        reasoning   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    create_json_schema_strict
sent:          reasoning_effort=low, max_completion_tokens=8000, response_format=json_schema(strict)
NOT sent:      temperature
effort sent:   low
budget:        8000
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, rz, ro1, ro3
[exit 0]
```

Now the same name against a stale table, where the newest prefix (`rz`) was never added. Nothing raises. The model runs as an ordinary model: temperature sent, effort not sent, no budget. This is Case AY.

```
$ python3 -B tools/run_demo.py route --model rz-m5 --effort low --stale
Routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        default   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    parse
sent:          temperature=0.0, response_format=typed parse
NOT sent:      reasoning_effort, max_completion_tokens
effort sent:   none
budget:        n/a (no completion budget for this family)
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, ro1, ro3
[exit 0]
```

The config test that catches it is one command, and its exit code is 1. This is the first of the three commands of the core path.

```
$ python3 -B tools/run_demo.py audit --stale
Routing audit against the STALE (rz missing) prefix table
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Model  API id       Family     Check
-----  -----------  ---------  -------------------------
M1     gx-m1        jsonmode   ok
M2     rx-small-m2  reasoning  ok
M3     rx.3-m3      reasoning  ok
M4     rx.4-m4      reasoning  ok
M5     rz-m5        default    WRONG: expected reasoning
M6     sx-m6        default    ok

1 model(s) route to the wrong family
[exit 1]
```

The real service has the same rule over a longer list of real prefixes; `tools/check_parity.py` (Moment 9) compared 38 probes against it with no difference. A unit test that every reasoning-capable model routes to the reasoning family is the control.

## Moment 2: calls, cost and latency of a profile (1 minute)

Page 6: a document is not one call. The formula is printed. Look at the `Calls` column, the formula line, the cost line (ILLUSTRATIVE) and the gap between overlapped and serial latency.

```
$ python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1
Calls, cost and latency of a profile (form form_x: whole-document lane A plus 5 focused crops; routing table: current)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Role                 Model:effort sent  Family     Kind        Calls  Cost/call  Cost/doc  Lat s/call
-------------------  -----------------  ---------  ----------  -----  ---------  --------  ----------
primary              M3:low             reasoning  whole_page  1        0.01692   0.01692        14.0
validator            M5:low             reasoning  whole_page  1        0.01768   0.01768        12.0
secondary            M3:low             reasoning  region      5        0.00798   0.03990         7.7
secondary_validator  M5:low             reasoning  region      5        0.00800   0.03998         6.6
bbox                 M1                 jsonmode   bbox        1        0.00029   0.00029         2.4

calls per document = primary 1 + secondary 5 + validator 1 + secondary_validator 5 + bbox 1 = 13
expected attempts per document (retries included) = 13.10  [1 + p + p^2 per call, 3 attempts]
cost per document (ILLUSTRATIVE) = 0.11476   per 1000 documents = 114.76
latency, lanes and validators OVERLAPPED:   mean 19.4 s   p95 25.2 s
latency if everything ran SERIALLY:         mean 37.1 s   p95 45.0 s
limiter ceiling of ONE process at 60 requests/min: 4.58 documents/min (each attempt takes one token; the deployed value is not known)
[exit 0]
```

The count is 13 calls per document because the profile has a second lane of 5 focused crops that is read and then double-checked, plus one box-drawing call. The slowest path sets the latency (19.4 s mean) while the serial sum would be 37.1 s. The limiter line is a ceiling for one process at the documented 60 requests per minute; the deployed value is not known to the demo. Now put the box model in the other family:

```
$ python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M5:low
Calls, cost and latency of a profile (form form_x: whole-document lane A plus 5 focused crops; routing table: current)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Role                 Model:effort sent  Family     Kind        Calls  Cost/call  Cost/doc  Lat s/call
-------------------  -----------------  ---------  ----------  -----  ---------  --------  ----------
primary              M3:low             reasoning  whole_page  1        0.01692   0.01692        14.0
validator            M1                 jsonmode   whole_page  1        0.00107   0.00107         6.0
secondary            M3:low             reasoning  region      5        0.00798   0.03990         7.7
secondary_validator  M1                 jsonmode   region      5        0.00025   0.00123         3.3
bbox                 M5:low             reasoning  bbox        0        0.00832   0.00000         4.8

calls per document = primary 1 + secondary 5 + validator 1 + secondary_validator 5 + bbox 0 = 12
expected attempts per document (retries included) = 12.06  [1 + p + p^2 per call, 3 attempts]
cost per document (ILLUSTRATIVE) = 0.05912   per 1000 documents = 59.12
latency, lanes and validators OVERLAPPED:   mean 18.7 s   p95 24.1 s
latency if everything ran SERIALLY:         mean 27.0 s   p95 33.9 s
limiter ceiling of ONE process at 60 requests/min: 4.98 documents/min (each attempt takes one token; the deployed value is not known)
note: bbox: bbox model is in the reasoning family: detection is SKIPPED silently, no review images
[exit 0]
```

The bbox calls drop to 0, the document is cheaper (0.05912 against 0.11476, ILLUSTRATIVE) and nothing failed. The cost went down because the review images are gone, not because anything got more efficient. The service skips box detection when the box model is in the reasoning family (read in `app/pipeline/features/confidence.py`); a cheaper bill with a missing call is a regression to look for, not a saving.

## Moment 3: screening and offline pairing (1 minute)

Page 5, rungs 1 and 2. Screening reads the validator role alone, with repeats. Look at accuracy, the `Inconsistent` column (cells whose reading changed between repeats), `Blank box`, retries and p95. No model wins every column.

```
$ python3 -B tools/run_demo.py screen --repeats-for M4=2
Validator-only screening: 40 documents, 3 repeats (cells per document: printed 8, number 5, handwritten 4, blank_box 3)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec    Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M1      none            3     93.6%     93.5%        12/800    84.6%      93.9%          3/120         5.9       10.0          1.07
M2:low  low             3     87.5%     90.0%       147/800    82.5%      70.8%          2/120         8.9       16.8          4.48
M3:low  low             3     96.8%     96.9%         9/800    91.7%      94.7%          0/120        13.7       20.8         16.92
M4:low  low             2     95.2%     95.0%        28/800    88.4%      95.4%           2/80        42.2       70.4        153.90
M5:low  low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M6      none            3     90.1%     90.6%        53/800    84.0%      84.4%          0/120         9.7       14.1         22.68

Accuracy is pooled over repeats (correct cells / cells x repeats); Majority is the per-cell majority of the repeats;
Inconsistent = cells whose reading changed between repeats (stability); cost per 1k documents is ILLUSTRATIVE (one whole-page call per document).
[exit 0]
```

M2 is cheap and its accuracy is 87.5 percent, but 147 of 800 cells changed between repeats and its blank-box accuracy is 70.8 percent: Case CO. M4 is accurate and takes 42.2 s per call on average with 153.90 per thousand documents (ILLUSTRATIVE); it was given 2 repeats on purpose (`--repeats-for M4=2`). Then the effort screen for M5, with a fourth row that sends no effort at all:

```
$ python3 -B tools/run_demo.py screen --effort M5
Effort screening of M5 (validator-only, 40 documents)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec       Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
---------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M5:low     low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M5:medium  medium          3     97.1%     97.0%         8/800    94.0%      97.5%          0/120        17.6       25.8         28.73
M5:high    high            3     97.2%     97.1%         7/800    94.0%      97.5%          2/120        30.2       46.1         57.98
M5         NOT SENT        3     94.3%     94.2%        10/800    90.2%      95.6%          1/120        21.7       32.4         30.68

Accuracy is pooled over repeats (correct cells / cells x repeats); Majority is the per-cell majority of the repeats;
Inconsistent = cells whose reading changed between repeats (stability); cost per 1k documents is ILLUSTRATIVE (one whole-page call per document).

rule (ILLUSTRATIVE threshold 96.0%): accuracy at low 97.0% -> use low
[exit 0]
```

Low reaches 97.0 percent; medium and high add 0.1 and 0.2 points for much more time and money. The last row is the stale-table behaviour of Moment 1: 94.3 percent, slower and dearer. Offline pairing now predicts what each validator would do to the confidence step next to the saved primary outputs, and checks the prediction against full arms:

```
$ python3 -B tools/run_demo.py pair --check
Offline pairing: saved primary outputs (M3:low) x saved validator-only outputs, 40 documents, 3 repeats
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Validator  LOW rate  HIGH cov.  HIGH prec.  Escaped HIGH-wrong  Primary only  Validator only  Both wrong  Rescue  Jaccard   phi
---------  --------  ---------  ----------  ------------------  ------------  --------------  ----------  ------  -------  ----
M1             8.3%      91.7%       99.5%          11 (0.46%)           133              58          20     74%     0.09  0.14
M2:low        13.8%      86.2%       99.4%          13 (0.54%)           267              46          32     59%     0.09  0.16
M3:low         0.8%      99.2%       97.2%          67 (2.79%)             9              10          68     13%     0.78  0.87
M5:low         5.9%      94.1%       99.8%           4 (0.17%)            68              73           5     94%     0.03  0.04
M6            11.2%      88.8%       99.5%          11 (0.46%)           201              42          36     54%     0.13  0.22

Cells: Primary only = false alarms (primary right, validator wrong -> LOW); Validator only = rescues (primary wrong, validator right);
Both wrong = shared errors (HIGH-wrong when the wrong values agree). Rescue = Validator only / primary errors.
Jaccard = both wrong / (all wrong in either); phi = correlation of the two correctness flags.

Prediction against full arms (fresh noise seeds 101..103, whole pipeline):
Validator  Predicted LOW  Full-arm LOW band  Full-arm pooled  Difference  Verdict
---------  -------------  -----------------  ---------------  ----------  ------------------------
M1                 8.33%     7.75% .. 9.12%            8.33%   +0.00 pts  within the full-arm band
M2:low            13.83%   12.50% .. 13.50%           12.88%   +0.96 pts  within the full-arm band
M3:low             0.83%     0.25% .. 0.62%            0.46%   +0.38 pts  within the full-arm band
M5:low             5.92%     6.00% .. 6.38%            6.17%   -0.25 pts  within the full-arm band
M6                11.17%   10.88% .. 11.38%           11.04%   +0.13 pts  within the full-arm band
Tolerance: the band widened by 0.5 point. A prediction inside the band is as good as the repeats allow; it is not approval.
[exit 0]
```

Read the M3:low row against the M5:low row. M3:low as validator next to an M3:low primary gives the lowest LOW rate (0.8 percent) and the worst escaped HIGH-wrong (67 cells, 2.79 percent): the two readers share their errors (`Both wrong` 68, Jaccard 0.78, phi 0.87), so they agree on wrong values and the confidence step cannot see them. M5:low rescues 94 percent of the primary errors with 5 shared errors. A low LOW rate alone is not a good sign. The lower half shows that the offline prediction fell inside the band of three full arms for every validator, the way it did in the recorded study (Case CR). That is as good as the repeats allow; it is not approval.

## Moment 4: four axes, gates and a decision record (45 seconds)

Page 2 and page 5. The scorecard shows accuracy, stability, latency and cost side by side; the gates compare against the WORST baseline run, not the best or the average; the Pareto column says which candidates nobody beats on all four axes.

```
$ python3 -B tools/run_demo.py select
Four-axis scorecard and gates: form form_w, primary M3:low, baseline validator M6, 3 repeat(s) per side
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Candidate (validator)  Valid. acc.  Unstable/1000  p95 s  Cost/doc  LOW rate  Esc. HIGH-wrong  Gates  Pareto
---------------------  -----------  -------------  -----  --------  --------  ---------------  -----  ---------------------------
M6 (baseline)                90.1%             66   20.9    0.0396     11.0%            0.46%  -      front
M1                           93.4%             15   21.0    0.0180      8.2%            0.50%  PASS   front
M2:low                       87.6%            184   21.2    0.0214     13.3%            0.79%  FAIL   dominated by M1
M3:low                       96.8%             11   21.8    0.0338      0.8%            2.75%  FAIL   front
M4:low                       95.0%             49   65.2    0.1708      7.2%            0.33%  FAIL   dominated by M3:low, M5:low
M5:low                       97.0%             10   21.2    0.0346      5.9%            0.12%  PASS   front

Axes: accuracy (validator accuracy), stability (cells that change between repeats per 1000), latency (document p95),
cost (ILLUSTRATIVE). Pareto: 'front' = no other candidate is at least as good on all four axes and better on one.

Gates against the WORST baseline run (pass / FAIL / noise = violation inside the baseline spread):
Gate                                M1  M2:low  M3:low  M4:low  M5:low
--------------------------------  ----  ------  ------  ------  ------
accuracy_not_lower                pass    pass    pass    pass    pass
high_precision_not_lower          pass    FAIL    FAIL    pass    pass
escaped_high_wrong_not_higher     pass    FAIL    FAIL    pass    pass
blank_false_positives_not_higher  pass    pass    pass    pass    pass
high_coverage_drop                pass    pass    pass    pass    pass
overall_delta                     pass    pass    pass    pass    pass
p95_increase                      pass    pass    pass    FAIL    pass
retry_rate                        pass    pass    pass    pass    pass
no_failed_documents               pass    pass    pass    pass    pass
cost_per_doc                      pass    pass    pass    FAIL    pass

Gates that did not pass:
  M2:low: high_precision_not_lower FAIL: value 99.09%, limit >= 99.44% [VERIFIED] (violation 0.35%, baseline spread 0.14%)
  M2:low: escaped_high_wrong_not_higher FAIL: value 0.79%, limit <= 0.50% [VERIFIED] (violation 0.29%, baseline spread 0.13%)
  M3:low: high_precision_not_lower FAIL: value 97.23%, limit >= 99.44% [VERIFIED] (violation 2.21%, baseline spread 0.14%)
  M3:low: escaped_high_wrong_not_higher FAIL: value 2.75%, limit <= 0.50% [VERIFIED] (violation 2.25%, baseline spread 0.13%)
  M4:low: p95_increase FAIL: value 65.2 s, limit <= 26.1 s [VERIFIED] (violation 39.1 s, baseline spread 1.7 s)
  M4:low: cost_per_doc FAIL: value 0.1708, limit <= 0.0515 [DEMO CHOICE] (violation 0.1193, baseline spread 0.0000)

Passing all gates: M1, M5:low
Passing and on the Pareto front: M1, M5:low
A gate pass is not approval: real jobs, per-document checks and UAT repeats are outside this demo.
[exit 0]
```

Look at three rows. M3:low is on the Pareto front and fails two gates: front membership is not permission. M4:low fails the p95 gate (65.2 s against a limit of 26.1 s) and the cost gate, which is a DEMO CHOICE and is labelled so. M1 and M5:low pass everything. The decision record is the template of Appendix A filled from this run:

```
$ python3 -B tools/run_demo.py decision
Decision record (template filled from the simulation; every number is SIMULATION)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Change:        validator M6 -> M5:low on form form_w (primary stays M3:low)
Evidence:      full arms, 3 repeats per side, seeded; scope: these invented documents only
Accuracy:      validator 90.1% -> 97.0%; primary accuracy unchanged by design
Routing:       LOW rate 11.0% -> 5.9%; HIGH precision 99.5% -> 99.9%; escaped HIGH-wrong 0.46% -> 0.12%
Latency:       p95 20.9 s -> 21.2 s (harness-style, document concurrency 1, no limiter)
Cost:          0.0396 -> 0.0346 per document (ILLUSTRATIVE prices)
Gates:         all passed (list in the select report); the cost gate is a DEMO CHOICE
Not covered:   real documents, provider variance by time of day, production limiter settings, per-document flips
Rollback:      revert the config copy and restore the pre-change backup of the deployed items (see the release package)
Verify after:  the model named in the call events equals the intended model (identity from logs, not from the config version)
Approval:      NOT given by this record
[exit 0]
```

The last line is the rule of the series: this record does not approve anything. The rollback line points to the release procedure and the "Verify after" line asks for the model named in the call events, not in the config.

## Moment 5: the same arm three times, then A/A, PASS, FAIL and INCONCLUSIVE (1 minute 30 seconds)

Page 5. Before believing a change, measure what no change looks like. The same arm is run three times and every metric moves:

```
$ python3 -B tools/run_demo.py ab --noise
A/A noise: the SAME arm 3 times (form form_w, primary M3:low, validator M6)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

          LOW rate  Primary acc.  Validator acc.  Esc. HIGH-wrong  p95 s
--------  --------  ------------  --------------  ---------------  -----
repeat 1    10.88%        97.00%          89.88%            0.50%   19.8
repeat 2    11.38%        96.88%          90.00%            0.38%   19.2
repeat 3    10.88%        96.88%          90.38%            0.50%   20.9
min         10.88%        96.88%          89.88%            0.38%   19.2
max         11.38%        97.00%          90.38%            0.50%   20.9

cells whose primary reading changed between repeats: 6/800 (0.8%)
cells whose validator reading changed between repeats: 35/800 (4.4%)
per-cell majority accuracy: primary 96.88%, validator 90.38%
Nothing was changed between the repeats, yet every metric moved: that spread is the noise a real change must beat.
[exit 0]
```

That spread is the noise a real change must beat. Now the A/A check: the baseline against itself. Every gate passes, and the verdict is still not PASS. This is the second command of the core path (exit code 3).

```
$ python3 -B tools/run_demo.py ab
A/B: baseline M6 against candidate M6
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: INCONCLUSIVE   target: low_rate (within noise)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%  10.88% .. 11.12%            11.00%
HIGH precision                              99.44% .. 99.58%            0.14%  99.30% .. 99.72%            99.58%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    0.25% .. 0.62%             0.38%
Primary accuracy                            96.88% .. 97.00%            0.12%  96.88% .. 97.00%            96.92%
Validator accuracy                          89.88% .. 90.38%            0.50%  90.25% .. 91.12%            90.58%
Latency p95 (s)                                 19.2 .. 20.9              1.7      20.5 .. 23.3              21.2
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.0396 .. 0.0396            0.0396

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             99.58%  >= 99.44%  PASS    VERIFIED
escaped_high_wrong_not_higher         0.38%   <= 0.50%  PASS    VERIFIED
blank_false_positives_not_higher      4.44%   <= 5.00%  PASS    VERIFIED
high_coverage_drop                   89.00%  >= 86.62%  PASS    VERIFIED
overall_delta                        96.92%  >= 96.72%  PASS    VERIFIED
p95_increase                         21.2 s  <= 26.1 s  PASS    VERIFIED
retry_rate                            0.42%   <= 5.00%  PASS    VERIFIED limit, DEMO definition
no_failed_documents                       0       == 0  PASS    VERIFIED rule, DEMO definition
cost_per_doc                         0.0396  <= 0.0515  PASS    DEMO CHOICE

- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.
- warning: candidate equals baseline: this is an A/A check, a change that is not a change must not PASS
[exit 3]
```

A real candidate: M5:low as validator. The target (LOW rate) improved beyond the baseline band, so the verdict is PASS and the exit code is 0. The gate table is trimmed here; every modelled gate passed, as the last line says. Note the metric table: the primary is unchanged, so primary accuracy stays inside its band, and the validator accuracy moves from about 90 to about 97 percent.

```
$ python3 -B tools/run_demo.py ab --candidate M5:low
A/B: baseline M6 against candidate M5:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: PASS   target: low_rate (improved)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%    5.50% .. 6.25%             5.88%
HIGH precision                              99.44% .. 99.58%            0.14%  99.87% .. 99.87%            99.87%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    0.12% .. 0.12%             0.12%
Primary accuracy                            96.88% .. 97.00%            0.12%  96.88% .. 97.00%            96.92%
Validator accuracy                          89.88% .. 90.38%            0.50%  96.50% .. 97.38%            96.96%
Latency p95 (s)                                 19.2 .. 20.9              1.7      20.6 .. 23.3              21.2
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.0346 .. 0.0346            0.0346

[... trimmed: 14 line(s) ...]
- every modelled gate passed and target 'low_rate' improved beyond the noise band. A PASS here is not approval: real jobs, the per-document check and UAT repeats are outside the demo.
[exit 0]
```

This is the third command of the core path. A PASS is not approval. Now a candidate that looks good on LOW and fails the gates: M3:low as validator next to an M3:low primary, the same model reading twice (the contrast with Case W, where a different and better reader took the validator seat).

```
$ python3 -B tools/run_demo.py ab --candidate M3:low
A/B: baseline M6 against candidate M3:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: FAIL   target: low_rate (improved)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%    0.62% .. 1.00%             0.75%
HIGH precision                              99.44% .. 99.58%            0.14%  97.11% .. 97.47%            97.23%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    2.50% .. 2.88%             2.75%
[... trimmed: 5 line(s) ...]
Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             97.23%  >= 99.44%  FAIL    VERIFIED
escaped_high_wrong_not_higher         2.75%   <= 0.50%  FAIL    VERIFIED
[... trimmed: 8 line(s) ...]
- gate failed beyond the baseline spread: high_precision_not_lower, escaped_high_wrong_not_higher. Rule: choose another lever, or the owner accepts the trade-off in writing.
[exit 1]
```

LOW falls to 0.75 percent and escaped HIGH-wrong rises to 2.75 percent against a limit of 0.50 percent: FAIL, exit 1, "choose another lever, or the owner accepts the trade-off in writing". Finally the staged rule: with one repeat per side the noise is unknown, so neither PASS nor FAIL is allowed.

```
$ python3 -B tools/run_demo.py ab --candidate M5:low --repeats 1
A/B: baseline M6 against candidate M5:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: INCONCLUSIVE   target: low_rate (improved)   repeats per side: 1

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 10.88%            0.00%    5.50% .. 5.50%             5.50%
[... trimmed: 6 line(s) ...]

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.88%  >= 97.00%  FAIL    VERIFIED
[... trimmed: 10 line(s) ...]
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE with care: a gate looks violated (accuracy_not_lower); one repeat cannot separate that from noise, so check it in the 3 + 3 run.
[exit 3]
```

The first pass is a screen, not a verdict (exit 3). The line also says what to do next: the 3 + 3 run. The same exit code 3 appeared for the A/A check, but for a different reason: there the target was within the baseline band.

## Moment 6: the execution contract, and UNAVAILABLE wins (45 seconds)

Page 7. A latency number is only comparable when the setups match. The matrix runner records four keys (parallelism, document concurrency, request timeout, retries); the docs list four more (provider route, image detail, temperature, reasoning effort) that are not recorded. Missing items give UNAVAILABLE, differing items give NOT_COMPARABLE, and UNAVAILABLE wins when both occur:

```
$ python3 -B tools/run_demo.py contract --scenario missing_and_mismatch
Execution contract and comparability verdicts
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

recorded by the matrix runner (4 keys, defaults): parallel=True, document_concurrency=1, request_timeout_s=120.0, max_retries=3
documented but NOT recorded (4): provider route, image detail, temperature, reasoning effort
compared items (6): form, dataset_release, evaluation_hash, document_set_hash, field_policy_hash, execution_contract_hash
missing item -> UNAVAILABLE (wins) | differing item -> NOT_COMPARABLE | all equal -> PASS

Comparability: missing_and_mismatch: baseline contract missing AND a different dataset release: UNAVAILABLE wins over a mismatch
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           MISSING       -           True
document concurrency  MISSING       -           1
timeout               MISSING       -           120.0
retries               MISSING       -           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  -----------
form                     PASS
dataset_release          FAIL
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  UNAVAILABLE
identity_scope           FAIL

verdict: UNAVAILABLE   mismatches: dataset_release mismatch, execution_contract_hash unavailable
latency: not comparable (a contract value is missing: the docs rule; the code verdict is UNAVAILABLE)
[exit 3]
```

The baseline has no contract and a different dataset release. The verdict is UNAVAILABLE and the exit code is 3, not 1: the tool will not call the pair "different" when it cannot even read one side. The other scenarios of `contract` show a concurrency of 3 against 1 (NOT_COMPARABLE), a 120 s timeout against 300 s (NOT_COMPARABLE) and a newer dataset release (NOT_COMPARABLE); run them without `--scenario` to see all seven. One more is worth a look, the blind spot:

```
$ python3 -B tools/run_demo.py contract --scenario blind_spot
[... trimmed: 8 line(s) ...]
Comparability: blind_spot: reasoning effort low against medium: the four recorded keys are identical, so the contract hash does not see it (another identity hash may cover it; not confirmed here)
[... trimmed: 2 line(s) ...]
Documented attribute  Left status   Left value                Right value
--------------------  ------------  ------------------------  ---------------------------
parallelism           recorded      True                      True
document concurrency  recorded      1                         1
timeout               recorded      120.0                     120.0
retries               recorded      3                         3
provider route        NOT RECORDED  -                         -
image detail          NOT RECORDED  -                         -
temperature           NOT RECORDED  -                         -
reasoning effort      NOT RECORDED  low (only in your notes)  medium (only in your notes)
[... trimmed: 11 line(s) ...]
verdict: PASS   mismatches: none
latency: comparable
[exit 0]
```

Reasoning effort low against medium, and the verdict is PASS: the four recorded keys are identical, so the contract hash cannot see it. Whether another identity hash covers it is not confirmed here. Record the effort in the plan and verify it from the call events.

## Moment 7: p95 is a rank, and concurrency is not a slower model (45 seconds)

Page 7. Nearest-rank p95 for five documents is the maximum:

```
$ python3 -B tools/run_demo.py p95 --ranks
Nearest-rank p95: which value is the 95th percentile
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documents n  Rank = ceil(0.95 n)  Rank / n  Value taken
-----------  -------------------  --------  ----------------
          5                    5      100%  the maximum
         10                   10      100%  the maximum
         19                   19      100%  the maximum
         20                   19       95%  the 2nd largest
         21                   20       95%  the 2nd largest
         40                   38       95%  the 3rd largest
        100                   95       95%  the 6th largest
        200                  190       95%  the 11th largest

With 5 to 20 documents p95 is the maximum or the second largest value: one slow document sets it.
[exit 0]
```

Same call latency, more documents in flight at once:

```
$ python3 -B tools/run_demo.py p95 --sweep
Same call latency, more documents in flight (burst arrival; 13 calls per document, call mean 6 s, rpm 60, 5 slots, 4 calls per document at a time)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

In flight  Docs  Calls/doc  Call mean s  Doc mean s  Doc p95 s  Limiter wait s  Semaphore wait s  Docs/min
---------  ----  ---------  -----------  ----------  ---------  --------------  ----------------  --------
        1     1         13          6.0        23.0       23.0            0.00              0.00      2.61
        2     2         13          6.0        35.1       38.3            0.00              3.08      3.13
        4     4         13          6.0        64.4       71.4            0.00             11.08      3.36
        8     8         13          6.0       124.7      129.5            0.00             26.96      3.71
       16    16         13          6.0       246.3      254.9            0.06             58.50      3.77
[exit 0]
```

The calls are the same 6 s on average; the document p95 climbs from 23.0 s to 254.9 s because the documents queue on the per-process slots (`Semaphore wait`). Which limit binds?

```
$ python3 -B tools/run_demo.py p95 --limits
Which limit binds? 24 documents in a burst, 13 calls each
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Setting                     Doc p95 s  Limiter wait s  Semaphore wait s  Docs/min
--------------------------  ---------  --------------  ----------------  --------
defaults (rpm 60, 5 slots)      378.4            9.19             80.56      3.80
10 slots (rpm 60)               256.7           48.31              8.02      5.60
rpm 600 (5 slots)               378.4            0.00             89.75      3.80
rpm 600 and 10 slots            190.9            0.00             42.32      7.53

limiter-only ceiling at rpm 60: 4.62 documents/min for 13 calls per document (after the 60-call burst)
the slot limit gives (slots x 60 / call mean) calls/min; the lower of the two ceilings binds
[exit 0]
```

At the documented defaults the slots bind (semaphore wait 80.56 s, limiter wait 9.19 s). Raising only the rate limit to 600 changes nothing (p95 stays 378.4 s); raising only the slots moves the wait to the limiter; raising both is the only setting that helps much. The queue simulation is separate from the arms, which run one document at a time; it ignores retries and the fleet. A latency comparison made at another concurrency is a load result, not a speed result (Case CS).

## Moment 8: silent failures and the check that catches each (1 minute 30 seconds)

Page 4. Six scenarios; each ends with the control. The unknown family, with the routing outputs of Moment 1 trimmed away:

```
$ python3 -B tools/run_demo.py failures unknown_family
[... trimmed: 22 line(s) ...]
M5 labelled 'low': what the two tables actually ran
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec    Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M5:low  low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M5:low  NOT SENT        3     94.3%     94.2%        10/800    90.2%      95.6%          2/120        22.3       32.7         30.68
[... trimmed: 4 line(s) ...]
Row 1: effort low sent. Row 2: the SAME spec 'M5:low' under the stale table: effort NOT sent, provider default ran.
note: effort 'low' is NOT sent: M5 routes to the default family (provider default behaviour, profile 'default')

log probe: intended effort 'low'; events from the stale run:
  DETECTED: rz-m5 (validator): intended effort 'low', logged None, family default
[... trimmed: 14 line(s) ...]
[exit 0]
```

The same spec `M5:low` gives 97.0 percent with effort sent and 94.3 percent when the table is stale; the log probe has the check: intended effort `low`, logged `None`, family `default` (Case AY). Next the primary that fails without an error (Case CQ). The first table is the provider that strips images, the second a proxy guard where a second lane keeps 6 fields:

```
$ python3 -B tools/run_demo.py failures primary_outage
Primary outage: provider strips images (all primary fields empty): 16 of 40 documents
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Metric                     Healthy arm  Outage arm
-------------------------  -----------  ----------
accuracy                         97.0%       63.9%
validator_accuracy               92.8%       92.8%
low_rate                          9.1%       39.8%
high_precision                   99.6%       99.6%
escaped_high_wrong                0.4%        0.2%
failed documents reported            0           0
documents below 14 non-empty primary fields: 16 (first: [(1, 0), (2, 0), (3, 0)])
error list: empty; documents reported failed: 0; status by the field-count check: BLOCKED
rule: a condition is BLOCKED (never scored as zero) when the provider strips images or the response is truncated

Primary outage: proxy guard, lane B fallback keeps 6 fields: 16 of 40 documents
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Metric                     Healthy arm  Outage arm
-------------------------  -----------  ----------
accuracy                         97.0%       75.9%
validator_accuracy               92.8%       92.8%
low_rate                          9.1%       28.2%
high_precision                   99.6%       99.7%
escaped_high_wrong                0.4%        0.2%
failed documents reported            0           0
documents below 14 non-empty primary fields: 16 (first: [(1, 6), (2, 6), (3, 6)])
error list: empty; documents reported failed: 0; status by the field-count check: BLOCKED
rule: a condition is BLOCKED (never scored as zero) when the provider strips images or the response is truncated

[exit 1]
```

Accuracy falls to 63.9 percent, the error list is empty, no document is reported failed, and the only thing that sees it is a count of non-empty primary fields per document: 16 documents below the demo minimum of 14, status BLOCKED, exit 1. A blocked arm is never scored as zero. Next, hidden reasoning that uses the whole budget:

```
$ python3 -B tools/run_demo.py failures truncation
Truncation: hidden reasoning tokens + output tokens against the completion budget
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec       Reasoning mean  Real budget  Truncated  Unscaled budget  Truncated  Retries
---------  --------------  -----------  ---------  ---------------  ---------  -------
M2:high              8000        40000      0/400             8000    286/400        5
M3:medium            3500        20000      0/400             8000      4/400        2
M4:medium            6000        20000      0/400             8000    121/400       20
M4:high             14000        40000      5/400             8000    382/400       10
M5:high              7000        40000      0/400             8000    200/400        9
a truncated call raises (finish_reason length) and is NOT retried: the retry column stays 0

Arm (validator M4:high)       LOW rate  Validator accuracy  Failed documents
----------------------------  --------  ------------------  ----------------
real budgets                      5.8%               96.1%                 0
budget 8000 for every effort     77.9%               22.9%                36
[exit 0]
```

With the real budgets four of the five specs have no truncated call (M4:high: 5 of 400). With a flat 8000 for every effort, M4:high truncates in 382 of 400 calls; as the validator it sends the LOW rate to 77.9 percent and fails 36 documents (Case Y is the recorded shape of this failure). A truncated call raises and is not retried. (The `Retries` column is the transient retries of both columns together; the truncated call itself adds none. The note under the table says the retry column stays 0, which is not what the column shows: see "Demo oddities" in Appendix H.) Next the retry rule:

```
$ python3 -B tools/run_demo.py failures retry
Retry semantics: LLM_MAX_RETRIES=3 means 3 TOTAL attempts, so at most 2 retries
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Scripted outcomes                     Attempts  Retries  Final        Propagated at once    Delays s
------------------------------------  --------  -------  -----------  ------------------  ----------
ok at once                                   1        0  ok           no                           -
timeout, ok                                  2        1  ok           no                        2.65
timeout, timeout, ok                         3        2  ok           no                  2.61, 4.94
timeout x3                                   3        2  timeout      no                  2.84, 4.23
server error, then ok                        2        1  ok           no                        2.54
rate limit with Retry-After 20 s, ok         2        1  ok           no                       20.70
bad request                                  1        0  bad_request  yes                          -
truncated output (RuntimeError)              1        0  truncated    yes                          -
timeout, bad request                         2        1  bad_request  yes                       2.08

delay = min(2 x 2^(attempt-1), 60) + uniform(0, 1); a rate-limit Retry-After value replaces the backoff term
deterministic backoff by failed attempt: 1: 2 s, 2: 4 s, 3: 8 s, 4: 16 s, 5: 32 s, 6: 60 s
worst case for one call that times out every time: 3 x 300 s read timeout + 6 s backoff (+ up to 2 s jitter) = 906 s
harness request timeout is 120 s: a call that takes 200 s works in the service and fails in the harness
[exit 0]
```

Three attempts in total, so at most two retries; a bad request or a truncation propagates at once; a rate-limit `Retry-After` replaces the backoff. The worst case for a call that times out every time is 906 s in the service, while the harness gives up after 120 s: a call of 200 s works in one and fails in the other. Next the model that never ran (Case Q):

```
$ python3 -B tools/run_demo.py failures stale_cache
Stale cache: which model served? (expected M5; verdicts of the model check)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Log window                         Verdict          Events  Models seen
---------------------------------  ---------------  ------  ------------
no events logged in the window     NO_EVENTS             0  -
6 warm containers, deploy ignored  OTHER_MODEL          30  M6=30
4 warm + 2 cold containers         MIXED                30  M5=10, M6=20
after forced cold starts           MODEL_CONFIRMED      30  M5=30

validator LOW rate per repeat (primary M3:low in every arm):
  baseline arm (validator M6):                 11.50%, 11.00%, 11.50%
  'candidate' arm that really served M6:       10.75%, 11.25%, 11.62%
  candidate arm that really served M5:         6.38%, 6.00%, 6.12%
the first two arms differ only by noise: a difference between them is the repeat noise, not a model effect
rule: only MODEL_CONFIRMED lets an arm count; a deployed config version is a permit, the log is the licence plate
[exit 0]
```

The deployed config version is the permit; the call events are the licence plate. Only MODEL_CONFIRMED lets an arm count. The two arms that differ by noise only are the picture of an experiment that never changed the model. Last, the box model:

```
$ python3 -B tools/run_demo.py failures bbox_skip
Bbox model M5: adding the prefix fixes effort for M5 and silently removes review images
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Prefix table              Bbox family  Bbox calls  Calls/doc  Note
------------------------  -----------  ----------  ---------  ---------------------------------------------------------------------------------------------------------
stale table (rz missing)  default      1           13         effort 'low' is NOT sent: M5 routes to the default family (provider default behaviour, profile 'default')
current table             reasoning    0           12         bbox model is in the reasoning family: detection is SKIPPED silently, no review images
[exit 0]
```

The stale table sends one box call per document and ignores the effort; adding the missing prefix fixes the effort for M5 and, if M5 is also the box model, silently removes the review images. Fixing one failure can create another, so the checks run together.

## Moment 9: is the demo faithful? (15 seconds)

The optional parity check is read-only: it reads the constants of the real service client with `ast` (the service module is not imported), extracts the one real family function and runs it on probe names built from the real prefixes, and loads four small standard-library modules of the workspace (the comparability check, the paired analysis, the nearest-rank helper and the PH model verdicts) to run them on the demo's own inputs. It checks seven things and is a drift detector, not proof that the demo matches production in every respect.

```
$ python3 -B tools/check_parity.py
PARITY with the checkout
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code
info: retryable classes in the service: APIConnectionError, APITimeoutError, InternalServerError, RateLimitError (4), demo kinds: rate_limit, timeout, connection, server_error
info: family rule: 38 probes from 11 real prefixes, 0 differences (the demo uses 7 synthetic prefixes; the real list has 11)
info: comparability: 7 scenarios compared against the real function
info: execution contract: 1 dict(s) with the four keys; harness timeout/retries 120.0/3 vs service read timeout 300.0
info: paired analysis: 400 cells compared (counts, rescue, Jaccard, phi, confidence block, duplicate refusal)
info: nearest rank: 160 cases compared
info: model verdicts: 4 windows compared against the real function
PASS
[exit 0]
```

Exit code 2 when no checkout is found: the demo is self-contained. The mapping table is in [[Appendix H: Demo Repo Location and Mapping to Production]].

## The three-command version (3 minutes, core path)

For the 30 minute path of the Home page run only these, in this order, and say one sentence after each:

```
python3 -B tools/run_demo.py audit --stale
python3 -B tools/run_demo.py ab
python3 -B tools/run_demo.py ab --candidate M5:low
```

1. `audit --stale` (exit 1): "A model name nobody listed does not fail, it runs the default way."
2. `ab` (exit 3): "A change that is not a change does not pass: every gate is green and the verdict is INCONCLUSIVE."
3. `ab --candidate M5:low` (exit 0): "A real change beats the noise band, and still is not approval."

## Run it live in about 10 minutes (the full demo is about 20)

The README of the demo runs six steps and about 20 minutes. The plan below is series guidance (not a measured timing): talk time per moment, commands in order. Skip the optional ones when time is short.

| Time | Moment | Commands | Must-say |
|---|---|---|---|
| 1 min | Setup (before the audience) | `unittest discover`, `capture_expected.py --check` | 110 tests, `PASS`; the demo calls no model |
| 1 min | 1. Routing | `route --model rz-m5 --effort low` (and `--stale`), `audit --stale` | name prefix decides, unknown means default, exit 1 |
| 1 min | 2. Calls and cost | `calc ... --bbox M1`, then `--validator M1 --bbox M5:low` | 13 calls, ILLUSTRATIVE cost, a cheaper bill can be a missing call |
| 1 min | 3. Screening and pairing | `screen --repeats-for M4=2`, optional `screen --effort M5`, `pair --check` | stability and blank boxes, a low LOW rate is not enough |
| 45 s | 4. Gates and decision | `select`, `decision` | worst baseline run, front is not permission, cost gate is a demo choice |
| 1 min 30 s | 5. Noise and verdicts | `ab --noise`, `ab`, `ab --candidate M5:low`, `ab --candidate M3:low`, `ab --candidate M5:low --repeats 1` | exit codes 3, 0, 1, 3; PASS is not approval |
| 45 s | 6. Contract | `contract --scenario missing_and_mismatch` | UNAVAILABLE wins, exit 3 |
| 45 s | 7. p95 | `p95 --sweep`, `p95 --limits` | concurrency is not a slower model |
| 1 min 30 s | 8. Silent failures | `failures unknown_family`, `primary_outage`, `stale_cache`, optional `truncation`, `retry`, `bbox_skip` | every silent failure has a check |
| 15 s | 9. Parity | `check_parity.py` (optional) | drift detector |
| 30 s | Close | none | the three kinds of statement; nothing here is approval |

That is 10 minutes with the optional commands skipped; if the setup minute happens before the audience arrives, the talk itself is 9 minutes. Output is deterministic, so the same command prints the same text on any day.

## If something goes wrong

| Symptom | Cause | What to do |
|---|---|---|
| A number differs from this page | Another Python minor version can change the random streams; the expected output was captured on Python 3.12 | Run `python3 -B tools/capture_expected.py --check`; if it prints FAIL, regenerate with `python3 -B tools/capture_expected.py` and re-read the page against the new output. Say so |
| Wrapped tables | Terminal narrower than about 200 columns | Widen the window or reduce the font; do not trim the tables by hand |
| `check_parity.py` exits 2 | No checkout of the service and evaluation code found (it looks three levels above the demo, or at `--workspace`) | Skip it; the demo is self-contained |
| An exit code is not 0 | Part of the lesson (1 FAIL or BLOCKED, 3 INCONCLUSIVE or UNAVAILABLE) | Say what the code means; do not "fix" it |
| `__pycache__` folders appear | Python run without `-B` | Delete them; always run `python3 -B` |
| `select.py` not found | There is none: the module is `selection.py` | Use `run_demo.py select` |
| Someone asks "which real model is M5?" | M1 to M6 are invented | Say none; no real model name appears in the demo or on this page. The real names are in Appendix D, at the time of writing |
| An audience member quotes a number as a finding | Every figure is SIMULATION | Say it is how the rule behaves, not how a real model behaves |

## What the demo does not model

- Every accuracy, price, latency and failure rate comes from invented models. The demo ranks nothing in the real world.
- Cells are read independently by the primary and the validator. Lane B and box calls cost money and time but read no cells. A failed call empties all cells of its role for the document (the real segments fail one by one).
- Agreement is plain equality; the service also treats canonical and normalised equality as HIGH. The invented values have no formatting noise.
- Arms process one document at a time. The limiter and the semaphore appear only in `p95`. The queue ignores retries and the fleet.
- Provider variance by time of day, image-input differences between the harness and production, per-document flips, the post-deploy repeat rule and the rollback drill are not simulated.
- The comparability check mirrors six items. The demo has no pipeline-identity hash, so the blind spot shows only that the four recorded keys do not contain the effort.
- A PASS is never approval. Real jobs, per-document checks and UAT repeats are outside the demo.

## SIMULATION labels

Every output starts with a SIMULATION line right under its title; prices and costs carry ILLUSTRATIVE. Gate rows carry their origin: `VERIFIED` (a gate or limit written in the repository), `VERIFIED limit, DEMO definition` (the limit is written, the definition of "retry rate" is the demo's), `VERIFIED rule, DEMO definition` (the rule "no failed documents" is written, what counts as failed is the demo's) and `DEMO CHOICE` (the cost gate). Quote a demo number only with its label.

## Key takeaways

1. The model name decides what the service sends; an unlisted name silently takes the default path, so test the routing table and log the effort that was sent.
2. A document is many calls; count them, price them and read the slowest path before comparing models, and treat a cheaper bill with a missing call as a defect.
3. A change is believed only beyond the noise band of the same arm repeated; A/A, first passes and gates give PASS, FAIL or INCONCLUSIVE and the exit code says which.
4. Latency, cost and accuracy are comparable only under an equal execution contract, and a missing contract is UNAVAILABLE, not "close enough".
5. Every silent failure here (stale prefix, stripped image, truncation, cached config, skipped box call) is made visible by one check; none of it proves anything about a real model.

---

Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Model Selection Demo Repo]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our evaluation stack to choose a model better. You need five habits: write down the role the model plays, prove which model really ran, compare against the worst of a few baseline repeats, look at accuracy, stability, latency and cost together, and write the rollback before the change. That is a day of work and a spreadsheet. Everything else in this series is what we added when the minimum failed."

## The principle

A model change is a role-fit decision measured on four axes (page 2). Do the cheap checks first, and never believe a result until you have proved the model you named is the model that ran.

## The minimum, in five habits (guidance)

| # | Habit | What to do tomorrow | Why (case) | Time to set up (ILLUSTRATIVE) |
|---|---|---|---|---|
| 1 | Name the role and the setting | One line per role (extraction, validator, classification): the model class, the effort, the temperature, where it is configured. Re-read the config; do not trust a note | Notes go stale (a knowledge file still shows older roles as current) | 1 hour |
| 2 | Prove the served model | For every run, copy the model and effort from the service log or a probe, not from the config you edited. Check that effort is really sent for that family | Case AY (default effort); Case Q (cached config); Case CQ (silent fallback) | 1 to 2 hours |
| 3 | Repeat and compare to the worst baseline | Three baseline repeats on the same documents; the candidate must beat the worst baseline, not the best, and the spread is your noise band | Case CN; Case CR | half a day |
| 4 | Score four axes in one table | Accuracy (and blank-field behaviour), stability (cells that flip between repeats), latency (mean and p95 with the setup written beside it), cost (price, call count, ILLUSTRATIVE per-document figure) | Case CO; Case W | 1 hour for the template |
| 5 | Write the rollback first | The old config value, where it lives, who pushes it, and how you will know it worked. A model change is a config change; revert it through the release procedure | Case CT (config test) | 30 minutes |

The time column is a planning guess for a small team, not a measurement.

## The four-axis scorecard without tooling

Copy this into a sheet (ILLUSTRATIVE values, not recorded results).

```
change:     validator model X -> Y        role: validator        date: <date>
served model proof: log line / probe        effort proof: yes/no
repeats: 3 baseline + 3 candidate           window: same hour, interleaved

axis         baseline (worst)   candidate (worst)   gate
accuracy     90.0               96.0                not lower
blank boxes  ok                 ok                  not worse
stability    180 cells flip     40 cells flip       report
latency p95  21.0 s (n=60)      22.5 s (n=60)       at most +25 percent
cost         price x calls, ILLUSTRATIVE            owner decides
retries      0                  0                   at most 5 percent
decision: <ship / reject / stop>   decided_by: <role>   rollback: <old value, where>
```

Three rules make it work: the worst baseline repeat is the bar; a documented exception (for example p95 above the gate) is a decision with a name, not a quiet pass; and a missing value (no cost, no contract) is written as "not recorded", never as zero.

## The three screening steps before you pay for a full arm

1. Run the candidate as the validator only on frozen documents and score it against ground truth.
2. Pair the saved outputs offline to predict the LOW rate (page 5).
3. Only then run a full arm with the gates, one baseline and one candidate first, the rest only if the first pass is clean.

## What to add next, in order

1. A script that refuses a run without a recorded model proof and an expected model.
2. A cost metric (tokens per call, price date, calls per document) next to every run.
3. A config test that validates model ids and the family routing for every model in the profiles (Case CT, Case AY).
4. A load arm kept separate from the baseline, with the execution contract recorded (page 7).
5. A scheduled re-check of the price list and of the vendor's model list.

## What this approach is not

- **Not a model ranking.** Every result in this series is on these forms, this data, at that time. A model that lost here may win on your documents.
- **Not a cost forecast.** Per-document costs in this series are illustrative; no real cost per document is recorded.
- **Not production latency.** Harness latency over a shared proxy says little about production; production percentiles are not in the repository.
- **Not proof that the model ran.** A config value or a deployed version is a permit; only the log or a probe shows what served the request.
- **Not approval to ship.** A smoke, one document or a local arm is not DEV, UAT or production approval; the release procedure still applies.
- **Not a substitute for human review.** Reviewers still check LOW fields, and a stronger validator does not remove escaped HIGH-wrong values.

## When this is overkill

| Situation | What to do instead |
|---|---|
| A one-off script on ten documents | Try two models side by side and read the outputs; keep the served-model check |
| A prototype with no consumers | Pick a default and revisit when a user depends on it |
| A model that cannot change (contract, region or policy fixes it) | Record the constraint; spend the effort on prompts, crops and rules |
| One role, one form, runs a few times a year | The scorecard sheet and one repeat; no tooling |
| A price difference too small to matter against the review cost | Decide on accuracy and stability; skip the cost model |

The approach pays when several forms share a pipeline, when a model change can move a rate that people act on (the LOW rate), and when someone other than you must trust the result. If none of those holds, keep the served-model check and the rollback line and stop there.

## Key takeaways

1. Name each role's model, effort and config location, and re-read the config instead of trusting a note.
2. Prove which model ran and that effort was applied, from logs or a probe, before any result counts.
3. Compare to the worst of three baseline repeats on four axes in one table; missing values are written "not recorded".
4. Write the rollback before the change; a model change is a config change.
5. This is not a ranking, a cost forecast or production latency; for a one-off, it is overkill.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[5. Evaluating a Model Change]] | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Appendix A: Templates]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[9. Live Demo: The Model Selection Demo Repo]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to plan a model change, record a validator screening, fill the four-axis scorecard, write the decision of a model change, write the rollback note before a deploy, or record the execution contract that makes two latency numbers comparable. Fill every `<placeholder>`. Never invent a value: a count that a script or a log printed is marked `[MEASURED]`, a rule that comes from the repository (agent files, guides, code) is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a figure copied from a project note is `[RECORDED]`, an invented example is `[ILLUSTRATIVE]` and a statement we could not verify is `[HYPOTHESIS]`. The repository has its own case record, hand-off note and release templates in the project's case and deployment template folders; these templates sit beside them and do not replace them. Models are written as class labels (Model class A, B, D, J ...); the real names are only in [[Appendix D: Model Role and Setting Catalogue]]. Never put document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs into a filled template that leaves your machine. Counts, hashes, field names, event names and run labels are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count, time or hash that a script, a log or a run printed, copied with the command or run label that produced it | The person who ran it |
| `[REPOSITORY RULE]` | A rule written in the repository; copy it, do not edit it | Copy from [[Appendix E: Model Decision and Gate Rules]] |
| `[GUIDANCE]` | Our advice in this series; a team may change it | The owner of the change |
| `[RECORDED]` | A figure from a project note, with its date; not recomputed | Copy with the date |
| `[HYPOTHESIS]` | A statement we did not verify, with the check that would settle it | Leave the marker until the check is done |
| `[ILLUSTRATIVE]` | An invented value that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one change: the model change plan (1) is written first, before any run; the screening record (2) is filled for each candidate on the cheap rung; the scorecard (3) is filled for the full arms; the decision record (4) is written after the gates are read; the rollback note (5) is written before the deploy and not after; the execution-contract record (6) is filled whenever two latency numbers are put side by side.

Keep filled templates next to the case record, which is local and git-ignored. Do not paste them into a shared prompt or a public page. A missing value is written `not recorded`, never `0` and never blank.

## 1. Model change plan

One per change, written before any run. It is the model counterpart of the bug-fix plan; if the change is a bug fix, the case plan holds the same facts and this template is its model section. `[GUIDANCE]` with the gate list `[REPOSITORY RULE]`.

```markdown
# Model change plan: <short label, no ids>

Owner: <name>     Written: <date>     Status: DRAFT | APPROVED by <name> on <date>
Role: primary | secondary (Lane B) | validator | secondary validator | bbox detection | classification
Form(s) or profile(s): <names>     Environments in scope: <dev | uat | prod>

## Why this lever
- Problem in one sentence, no values: <what the consumer or the reviewer sees>
- Evidence that the cause is reader quality and not format, comparison or scoring: <artifact, count>
- Cheaper levers already tried (hint, postprocess, crop, second lane): <list with results>   [GUIDANCE: a model change moves everything at once]

## What changes
| Item | Before | After | Where it is set (key chain, Appendix D) |
|---|---|---|---|
| Model class | <class> | <class> | <key> |
| Effort | <low | medium | high | not sent> | <...> | <key> |
| Temperature | <value> | <value> | <key> |
| Other (image detail, budget, prompt) | <...> | <...> | <key> |
Copies to change: git profile <yes/no>, git feature-config items <yes/no>, deployed profile item <yes/no>, deployed feature-config items <yes/no>, classification profile item <yes/no>.
Code change needed (new family prefix, budget, retry rule)? yes | no   If yes: <what, owner, test>

## Path check before the first run   [GUIDANCE]
- Family the new name routes to: reasoning | gemini | default (gpt4)   How checked: <rule run on the name | unit test | call event>
- Effort: sent | ignored | not settable for this family or service     Proof: <probe of reasoning tokens | call event | not proven>
- Budget for the effort: <tokens>     Truncation seen in a small run: yes | no
- Roles affected by the same routing change (box drawing, classification): <list, checked yes/no>
- Image input: reaches the model through the production path: yes | no | not proven   How: <direct call>

## Evidence plan
- Dataset version(s): <ids and hashes, newest frozen, not "latest">     BU-case pass: auto | off (reason)
- Rungs: validator-only screening <yes/no>, offline pairing <yes/no>, full arms <yes/no>, DEV jobs <yes/no>, UAT repeats <yes/no>
- Staged repeats [REPOSITORY RULE]: 1 baseline + 1 candidate first (same session, interleaved); extra 2 + 2 only after an audited improvement.
- Served-model proof: <call events in the arm window | model check verdict | asserted with reason>
- Minimum primary fields per document (block the arm below it): <n>

## Gates (against the WORST baseline run)  [REPOSITORY RULE]
target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents.
Definitions this plan adds (the repository leaves them open):
- Retry rate = <retries / calls | retries / documents>
- p95 method = <nearest rank | other>, reported with n
- Failed document = <definition>
- Cost gate = <none | owner limit and unit>     Stability report = <flipping cells per repeat pair>
- Noise band = <spread of the baseline repeats, how computed>

## Execution contract (fill section 6)  record id: <label>

## Cost
- Calls per document, derived: extraction <n> + Lane B <n> + validators <n> + secondary validators <n> + bbox <n> = <n>   [ILLUSTRATIVE until counted from events]
- Price used: <input / output per 1M, as recorded on <date>> | not recorded for <class>

## Rollback (fill section 5 before approval)  rollback note id: <label>

## Decisions needed from the owner
- <consumer- or BU-facing choice>: <options>     Default if unavailable: <safer option>

## Approver and date: <name>, <date>
```

Notes:
- The path check exists because an unknown family takes the default path without a warning (Case AY) and some services cannot set the effort at all (Case CP).
- The minimum primary-field count exists because a failed primary can be hidden by the other lane (Case CQ).
- The retry-rate line exists because the gate text does not say whether it is per call or per document.
- A plan without the rollback section is not approved `[GUIDANCE]`.

## 2. Screening record (validator-only or role-only)

One per screening campaign: the cheap rung, one role, frozen documents, no full pipeline. `[GUIDANCE]`; the method is the recorded practice of the validator study, whose scripts were scratch files, so the record carries what the scripts did.

```markdown
# Screening record: <label>

Run by: <name>     Date(s): <dates>     Role screened: <validator | primary | other>
Documents: <n> from <dataset versions and hashes>     Fields scored: <list or class>     Cells per repeat: <n> [MEASURED]
Reference: primary accuracy on the same cells <value> [MEASURED]; baseline validator <value> [MEASURED]
Comparator: canonical     Ground truth: frozen, not edited
Call path: the production call (same bundle, same service class), no primary, no confidence step: yes | no
Setup: document concurrency <n>; proxy shared: yes | no; same time window for all candidates: yes | no

| Candidate (class) | Family path | Effort sent (proof) | Repeats | Accuracy | Blank-field accuracy | Cells that flip between repeats | Retries | Time per document (setup) | Truncations | Price as recorded |
|---|---|---|---|---|---|---|---|---|---|---|
| <class> | <reasoning | gemini | gpt4> | <low | n/a | not proven> | <n> | <%> | <%> | <n of cells> | <n> | <s, rough> | <n> | <in / out, date | not recorded> |

Pairwise (candidate right and baseline wrong, against the reverse), cells: <class>: <n> against <n>
Effort screening (if a reasoning model): accuracy at low <value>, at medium <value>, rule applied: <recorded rule or owner decision>

## Reading
- Best candidate on accuracy: <class>     On stability: <class>     On blank fields: <class>
- Candidates removed for retries or time, not accuracy: <list and why>
- Self-check: all candidates went down the intended call path: yes | no (list the exceptions)   [GUIDANCE]
- Not compared: <what and why>

## Next rung
- Candidates for offline pairing: <list>     Candidates dropped: <list with reason>
```

Notes:
- The table has no "winner" column: a screening ranks noise as well as accuracy (Case CN), so read stability and retries with accuracy.
- "Effort sent (proof)" is a column, because screening runs labelled low once ran at the default (Case AY).
- Time per document under shared load is rough; label it as such and do not move it into the scorecard `[GUIDANCE]`.
- The offline pairing (next rung) is computed by pairing saved outputs; the committed analysis counts four cells and derives rescue rates, shared-error Jaccard and phi `[REPOSITORY RULE]`.

## 3. Four-axis scorecard

One per candidate per arm set. It is the table of page 2 with the evidence beside each number. `[GUIDANCE]` with the gate list `[REPOSITORY RULE]`.

```markdown
# Scorecard: <change label>

Prepared by: <name>     Date: <date>     Arms: baseline <n> runs, candidate <n> runs, same window: yes | no
Served-model proof: baseline <how>, candidate <how>     Effort proof: yes | no | not applicable
Minimum primary fields per document met in every run: yes | no     Failed documents: baseline <n>, candidate <n>

| Axis | Metric (repository key where one exists) | Baseline, worst run | Candidate, worst run | Candidate, all runs | Gate | Verdict |
|---|---|---|---|---|---|---|
| Accuracy | canonical accuracy (`quality.primary_canonical_micro` / `quality.validator_canonical_micro`) | <v> | <v> | <v, v, v> | not lower | pass | fail | not recorded |
| Accuracy | HIGH coverage | <v> | <v> | <...> | drop at most 2 points | |
| Accuracy | HIGH precision | <v> | <v> | <...> | not lower | |
| Accuracy | escaped HIGH-wrong (cells) | <n> | <n> | <...> | not higher | |
| Accuracy | LOW rate (with the LOW count) | <v> (<n>) | <v> (<n>) | <...> | report | |
| Accuracy | LOW: primary right and validator wrong / both wrong / validator right and primary wrong | <n / n / n> | <n / n / n> | <...> | report | |
| Accuracy | blank false positives | <n> | <n> | <...> | not higher | |
| Accuracy | target recall | <v> | <v> | <...> | not lost | |
| Stability | cells that flip between repeats (same arm) | <n of cells> | <n of cells> | <...> | report; collateral within baseline noise | |
| Stability | per-document list of target fields that got worse | <list or none> | | | listed before PASS | |
| Latency | mean per document (`latency.total.mean_s`) | <s> | <s> | <...> | report | |
| Latency | p95 (`latency.total.p95_s`), n = <n>, method <nearest rank> | <s> | <s> | <...> | at most +25 percent | |
| Latency | validator time mean / p95 | <s / s> | <s / s> | <...> | report | |
| Latency | retries (`reliability.retry_total`) and retry rate (definition in the plan) | <n, v> | <n, v> | <...> | rate at most 5 percent | |
| Cost | calls per document (counted from events) | <n> | <n> | <...> | none in the repository | owner decision |
| Cost | price used, with date and source | <in / out, date> | <in / out, date> | | none | not recorded | |
| Cost | cost per document | ILLUSTRATIVE <v> | ILLUSTRATIVE <v> | | none | owner decision |
| BU cases | confirmed fields of promoted cases (`--bu-cases auto`) | <n worse> | <n worse> | | none worse | |

Execution contract identical for the latency rows: yes | NOT_COMPARABLE | UNAVAILABLE   (record id from section 6)
Latency window: baseline and candidate interleaved in <window>: yes | no   Latency is harness only: yes

## Named regressions (every document or field that got worse, even when the aggregate improved)
| Document label | Field | Before | After | Cause hypothesis | Decision |
|---|---|---|---|---|---|
| <label> | <field name only> | <state> | <state> | <HYPOTHESIS> | <accepted by <name> | fix | open> |

## Gates summary
Passed: <list>     Failed: <list>     Not measured: <list, for example cost, production latency>
```

Notes:
- The "worst run" columns come from the rule that gates are judged against the worst baseline run `[REPOSITORY RULE]`. For the candidate, the worst run is also the honest one.
- A missing value is `not recorded`; the cost rows stay empty of dollar figures unless you wrote down the price and its date.
- Every figure here is on these forms, this data, at that time; the scorecard is not a ranking of models.
- The per-document list is mandatory before a PASS (Case AG), and the blank-field row exists because of Case CO.

## 4. Decision record

One per model change, written after the gates are read. It records who decided what on which evidence. `[GUIDANCE]`; consumer- or BU-facing choices are asked of the user and recorded `[REPOSITORY RULE]`.

```markdown
# Decision record: <change label>

Date: <date>     Written by: <name>     Decided by: user | owner <name> | default (safer option, open item)
Outcome: ADOPT | REJECT | STOP (no further lever) | ADOPT WITH TRADE-OFF | DEFER

## Evidence (counts, run ids, dates; no adjectives without proof)
1. Scorecard: <label>, runs <ids>, window <date, time zone>
2. Served-model proof: <verdict or log evidence>
3. Staged repeats: first pass <result>; extra repeats run: yes | no (reason)
4. Gates: passed <list>; failed <list>; not measured <list>
5. BU-case pass: <n cases, n confirmed fields worse>

## Trade-offs accepted (each with a name and a date)
| Trade-off | Size (counts) | Accepted by | Date | Written into the change description: yes | no |
|---|---|---|---|---|
| <for example p95 above the gate> | <value> | <name> | <date> | |

## Consumer- or BU-facing effects
- <field, what changes for the consumer, who was asked, answer>

## What this decision is not
- Not approval for DEV, UAT or production: <release procedure still applies>
- Not a ranking of models; it holds on <forms>, <dataset versions>, as of <date>
- Not measured: <cost per document, production latency, ...>

## Next steps
- <deploy order, owner, date>     Rollback note: <label>
- Open items: <list>
```

Notes:
- "Decided by" has a `default` value because the shared instructions say to take the safer default when the user is unavailable and to list it as an open item.
- Banned without proof in reports: "model drift", "flaky", "proven", "verified", "no regression" `[REPOSITORY RULE]`.
- A rejected candidate is a finished decision. Record it, with the first-pass numbers; it saves the next person the arm (Case CP, Case CV).

## 5. Rollback note

Written before the deploy. A model change is a configuration change, so the rollback is a configuration restore through the release procedure; see the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises". `[GUIDANCE]` built on the release agent's rules `[REPOSITORY RULE]`.

```markdown
# Rollback note: <change label>

Written by: <name>     Date: <date>     Approved by: <name>
Environment(s): <dev | uat | prod>     Role(s) and key(s) changed: <list>

## What goes back
| Item | Old value | Where it lives | New value |
|---|---|---|---|
| <model class, effort, temperature> | <old> | <git profile | git feature-config item | deployed profile item | deployed feature-config item | classification profile item> | <new> |

## Backup
- Pre-push backup taken before the first push, pinned once: yes | no   Hash: <sha256 of the backup>
- Read-back diff after the push compares item keys, not values: yes | no

## Order
- Change order: code, then profile, then feature configs   [REPOSITORY RULE]
- Rollback order: <config restore first; code redeploy only if the code change is the cause>
- Who runs the push and the restore: the user, in their own terminal   Dry run of the restore reviewed: yes | no

## Triggers  [REPOSITORY RULE]
- Verification failed; a regression against the baseline on a confirmed field; a new error pattern; failed jobs.
- Series guidance: p95 above the plan's gate for <n> consecutive checks; the served model differs from the planned one.

## How we will know the old model is back   [GUIDANCE]
- JP: the call event shows the old model, role and effort in the log window: <how checked>
- eKYC: the config is read once per warm container, so force fresh containers, then run the model check; MODEL_CONFIRMED for the old model
- Classification: the profile is read per job; re-run the watch documents <n> times

## Post-check on the same documents  [REPOSITORY RULE, release agent]
- Label `post`; stable-correct cells that moved: <n>; confirmed-field flips re-sent twice before any rollback talk: yes | no

## What rollback does not undo
- Output already stored for jobs run under the new model: <how handled, owner decision>
- Anything the consumer already accepted: <who is told>

## Decision to roll back belongs to: <name>     Time-box: none documented; <ILLUSTRATIVE> <n> minutes
```

Notes:
- The backup is pinned once; a second backup after a half-push would capture the half-pushed state `[REPOSITORY RULE]`.
- A profile copied wholesale once dropped a production-only effort key; diff the item keys before you push `[RECORDED]`.
- The eKYC row exists because a deployed version is not the served model (Case Q).

## 6. Execution-contract record

Use it before any sentence that compares two durations, and before any "faster" or "slower". `[GUIDANCE]`; the runner keys and the verdict words are `[REPOSITORY RULE]`.

```markdown
# Execution-contract record: <label>

Prepared by: <name>     Date: <date>     Question: <what is claimed, e.g. "candidate p95 is within +25 percent">

## The eight documented items, per run
| Item | Baseline | Candidate | In the runner's four keys? | Equal? |
|---|---|---|---|---|
| Parallelism (`parallel`) | <true | false> | <...> | yes | yes, no or missing |
| Document concurrency (`document_concurrency`) | <n> | <n> | yes | |
| Request timeout (`request_timeout_s`) | <s> | <s> | yes | |
| Retries (`max_retries`; attempts in the service: total) | <n> | <n> | yes | |
| Provider route (proxy, family path) | <text> | <text> | no, record by hand | |
| Image detail | <value> | <value> | no, record by hand | |
| Temperature | <value or omitted for reasoning> | <...> | no, record by hand | |
| Reasoning effort (proof) | <value, proof> | <...> | no, record by hand | |

## The six identity items of a pair comparison
| Item | Baseline | Candidate | Check |
|---|---|---|---|
| Form | <name> | <name> | PASS | FAIL | UNAVAILABLE |
| Dataset release | <id> | <id> | |
| Evaluation hash | <hash> | <hash> | |
| Document-set hash | <hash> | <hash> | |
| Field-policy hash | <hash> | <hash> | |
| Execution-contract hash | <hash> | <hash> | |

Final status: PASS | NOT_COMPARABLE | UNAVAILABLE   (any missing item gives UNAVAILABLE; else any different item gives NOT_COMPARABLE)
Window: baseline and candidate interleaved in <window>: yes | no     Time of day and proxy load noted: <text>
Harness only, not production: yes

## Environment of the measurement
- Service defaults in force or overridden: attempts <n>, read timeout <s>, limiter <n per minute>, in-flight calls <n>   [defaults are 3, 300 s, 60, 5; deployed values not recorded in the repository]
- Harness timeout <s> differs from the service timeout: yes | no     Image bytes sent: original | re-encoded

## What may be said
- Latency comparison allowed: yes | no (reason)
- Accuracy comparison allowed: yes | no (identity items must match)
- Load evidence (concurrency above 1): <label as load evidence, not a baseline>
```

Notes:
- The code says UNAVAILABLE for a missing item and NOT_COMPARABLE for a different one, and missing wins; the guides say "not comparable" for a missing value in words. Use the code's words `[REPOSITORY RULE]`.
- The runner records four of the eight items; fill the other four by hand, because whether the pipeline identity covers them was not confirmed.
- Concurrency above the owner's cap of 3 for validator-only and matrix runs is not allowed `[RECORDED]` (Case CS).
- Do not quote a harness latency as a production number; the repository records none.

## Key points

1. Write the plan, with the gates and the rollback, before any run.
2. Record the family path and the effort proof for every candidate; screening runs once labelled low ran at the default.
3. Fill the scorecard from the worst run of each arm and list every document that got worse.
4. Write who decided what, on which evidence, with a name and a date.
5. Put the execution contract beside every latency number, and say `UNAVAILABLE` or `NOT_COMPARABLE` when it does not hold.

---

Back to [[Home]] | Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix E: Model Decision and Gate Rules]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a PM or BU liaison, a QA engineer or auditor, an SRE or DevOps engineer, a director and a new engineer ask about choosing and changing models, their cost and their latency. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "recorded", "as read from the code", "default" or "not recorded", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27 by reading code, configuration and notes; no live log and no vendor price list was read for this page. Models are written as class labels; real names are only in [[Appendix D: Model Role and Setting Catalogue]]. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names, URLs or model rankings to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Roles and configuration

| Term | Meaning |
|---|---|
| AppConfig overlay | A remote configuration document that can set service settings (for example the default models and effort) at start-up. In the JP service it is only the last fallback after the profile and the feature configs. In the eKYC service it is the place where the model is set, and it is read once per warm container |
| Bbox detection | The model call that draws boxes on review images. One call per review segment, started speculatively before anyone knows whether a LOW cell exists. A bbox model in the reasoning family means the detection is not started |
| Class (model class) | A label of this series for a kind of model (Model class A, B, D, J ...), used instead of real names. The mapping is in Appendix D, "at the time of writing" |
| Classification | The model call that chooses the form type: one call per file, first page only for a PDF, a fallback class on any error or low confidence |
| Code change versus config change | Model id, effort, temperature, image detail, validator or bbox model and the classification model are config only. A new family prefix, a token budget, the retry rule and the limiter are code |
| `feature_role` | The label on every model call: `primary`, `secondary`, `primary_validator`, `secondary_validator`, `bbox_detection`, `classification` |
| Feature config | A configuration item per country and form (`general_genai_extraction`, `general_genai_confidence_validation`) that can override the profile's embedded feature block |
| Lane A, Lane B | Lane A is the main extraction of a profile. Lane B is an optional second profile that reads focused crops and replaces Lane A values for the fields it owns |
| Profile | The self-contained JSON of a form: runtime (model, effort, temperature, image detail), prompt, schema, rules, layout, hints and features. The git copy is the source; the deployed copy runs |
| Role | One of the six jobs a model does in the pipeline. The unit of a model decision |
| Role-fit | The idea of page 2: a model is chosen and judged for one role, not for a leaderboard |
| Secondary validator | The validator of Lane B: it reads the Lane B bundle again |
| Validator | The model that reads the same bundle again independently so that agreement can give HIGH. It makes as many calls as the lane it checks |

### Calling a model

| Term | Meaning |
|---|---|
| Completion budget | `max_completion_tokens` for a reasoning call: 8000 at low, 20000 at medium, 40000 at high. It covers hidden reasoning plus the answer |
| Default path (`gpt4`) | The path for any name that is not `gemini` and not in the reasoning prefix tuple: SDK structured parse, temperature sent, no effort. An unknown family lands here without a warning |
| Effort (`reasoning_effort`) | `low`, `medium` or `high`; sent only on the reasoning path. Any other value raises an error at construction |
| Family | One of three call paths decided by the lower-cased model name after the last `/`: `gemini`, `reasoning`, `gpt4` |
| `gemini` path | Effort never sent, temperature sent, JSON object output with the schema appended as a text hint; strict schema only when the call asks for it (bbox detection does) |
| Reasoning path | Strict `json_schema` output, effort and budget sent, temperature omitted; truncation raises an error |
| Reasoning prefix tuple | The list of name prefixes (eleven at the time of writing) that route a name to the reasoning path. Matching is `startswith` |
| Silent failure | A failure that raises no error: unknown family at default effort, truncation inside a segment, a stripped image, a fallback to the other lane, a stale config |
| Truncation | The provider stops with `finish_reason` `length`; the service raises an error, does not retry it, and the segment returns empty fields with an error string |

### Measuring a change

| Term | Meaning |
|---|---|
| A/A run | Two or more runs of the identical setup. Their spread is the noise band for judging a change |
| Arm | One variant in an experiment (baseline or candidate), run on the pinned frozen set |
| Baseline, worst baseline run | The reference setup. Gates are judged against the worst of its repeats, not the best or the mean |
| BU cases (bug-reported cases) | Documents reported by the business unit, kept as a separate frozen set; the matrix reruns the newest snapshot (`--bu-cases auto`) and scores only the confirmed fields |
| Canonical accuracy | The decision metric: accuracy with the canonical comparator against frozen ground truth. Exact, normalized and fuzzy are diagnostics |
| Escaped HIGH-wrong | A cell that is HIGH and wrong: two readers agreed on a wrong value. Gate: not higher |
| Four axes | Accuracy, stability, latency and cost |
| Frozen dataset | A dataset version that is immutable and pinned by hash; "newest" is chosen from the lineage, not by name or memory |
| HIGH, LOW | Binary confidence: exact, canonical or normalized agreement of two readers gives HIGH; fuzzy or none gives LOW |
| LOW rate | LOW / (HIGH + LOW) per form-field pair, always shown with the LOW count |
| Offline pairing | Pairing saved primary outputs with saved validator-only outputs to predict HIGH and LOW without new model calls. The committed part counts four cells (both correct, primary only, validator only, both wrong) and derives rescue rates, shared-error Jaccard and phi |
| Primary field count | The number of fields a primary produced per document; used to block an arm whose primary silently failed |
| Rescue rate | Of the cells where one reader is wrong, the share the other gets right |
| Staged repeats | Run 1 baseline and 1 candidate first; run the other 2 of each only after an audited improvement (3 + 3) |
| Stability | How many cells change value between repeats of the same setup (self-inconsistency) |
| Validator-only screening | Running the production validator call alone on frozen documents to score candidates cheaply. The scripts of the recorded study were scratch files, not repository tools |

### Latency, cost and evidence

| Term | Meaning |
|---|---|
| BLOCKED | A condition that is not scored (never zero): incomplete document, logical lane errors, identity hash drift, stripped images or truncation |
| Call count | Calls per document = extraction + Lane B + validators + secondary validators + bbox (+ retries). Derived from the structure; not recorded anywhere |
| Execution contract | What must match before latency is comparable. The guides list eight items; the matrix runner records four (`parallel`, `document_concurrency`, `request_timeout_s`, `max_retries`) |
| Harness only | A label for latency measured in the local harness over a shared proxy; the repository holds no production percentiles |
| ILLUSTRATIVE, SIMULATION | Marks of this series: ILLUSTRATIVE for an invented example figure, SIMULATION for any value in the demo |
| MODEL_CONFIRMED (also MIXED, OTHER_MODEL, NO_EVENTS) | Verdicts of the eKYC model check: events exist and all name the expected model; both appear; the expected one never appears; no events |
| NOT_COMPARABLE | Comparison status when an identity item is present on both sides and differs |
| p95 | The value that 95 percent of documents beat. Nearest rank: sort and take rank ceil(0.95 x n). Report n, the method and the window |
| Price as recorded | A price copied from the project knowledge file with its date; recorded for ten classes only; units written "$ per 1M" |
| Retry attempts | `LLM_MAX_RETRIES=3` means 3 total attempts, so at most 2 retries; only rate-limit, timeout, connection and 5xx errors are retried |
| Semaphore, token bucket | Per-process limits: in-flight calls (default 5) and call rate (default 60 per minute, starts full, sleeps instead of rejecting) |
| Served-model proof | Evidence of which model really answered: call events in the log or the model check verdict. A deployed config version is a permit; the log is the licence plate |
| UNAVAILABLE | Comparison status when an identity item is missing or empty; missing wins over different |
| Warm container | An eKYC runtime instance that keeps its first configuration load; a config change takes effect only after a fresh start |

## FAQ

### Choosing a model

**1. Which model is best?** None is best in general. The series judges a model for one role on four axes, on these forms, this data, at that time. A model that lost here may win on your documents. Real names appear only in Appendix D, and no page ranks models.

**2. Why do the pages say "Model class J" and not a name?** Names and availability change faster than the method. Classes keep the pages stable; Appendix D maps them to names "at the time of writing". Re-read the config before you quote a name.

**3. Is a cheaper model enough for the validator?** It can be, if its accuracy and stability hold. In the recorded study the cheapest classes were slow under load and unstable, and one filled defaults into blank boxes. A validator makes as many calls as the lane it checks, so its price per call matters as much as the extractor's (page 6).

**4. When should I change a model at all?** When the cause is reader quality (for example a weak validator causing false LOW), and cheaper levers (hint, postprocess, crop, second lane) did not fix it. A model change moves everything at once, so it is a late lever.

### Settings and routing

**5. Where do I change the validator model?** In the confidence feature config (`validator_model`) or the profile's embedded confidence feature block, in every copy that exists (git and deployed). Editing the profile `runtime` block moves the primary and not the validator.

**6. I wrote "effort low". Was it applied?** Only if the model's name routes to the reasoning path. A name that matches no prefix takes the default path: temperature sent, no effort, the provider's own default depth. Check the family by running the rule on the name, then read the call event or probe the reasoning tokens.

**7. Does a `gemini`-type model get an effort?** No. The service never sends effort on that path, and temperature is sent. Some models of that kind think by default and others do not, so "effort low" cannot be set for them through the service.

**8. Do I need a code change for a new model?** Not if its name already routes where you want. A new family prefix, a different token budget, a retry change or a limiter change is a code change with a unit test.

**9. What happens when a reasoning call runs out of tokens?** The service raises an error, does not retry it, and the segment returns empty fields with an error string. The budget is 8000, 20000 and 40000 tokens for low, medium and high. Count missing outputs in a small run when you raise or lower effort.

**10. What does `LLM_MAX_RETRIES=3` mean?** Three total attempts, so at most two retries. Only rate-limit, timeout, connection and 5xx errors are retried. The module docstring says "max retry attempts"; the loop shows the total.

### Evidence

**11. How many repeats do I need?** At least three per arm for a final comparison, with a per-cell majority. For a first look, one baseline and one candidate; run the other two of each only if the first pass improves and an audit says the gain is real.

**12. Why compare with the worst baseline run?** Because the baseline's own spread is noise. A candidate that beats only the best baseline run may be inside that noise. The gates in the repository are written against the worst baseline run.

**13. Is one baseline run enough?** The recorded validator verification used one baseline run and three candidate runs and says so as a limit. One baseline run gives no noise band; add repeats when the margin is small.

**14. How do I prove which model ran?** JP: read the call events (`llm_call_completed` carries model, role, family and, for reasoning calls, effort) in the arm's time window. eKYC: run the model check; the arm counts only on MODEL_CONFIRMED. The matrix refuses to start without an expected model and a verification method.

**15. Why did my eKYC candidate arm look identical to the baseline?** Probably because warm containers kept the old model: the config is fetched only when the cached copy is empty. Force fresh containers, then confirm the model in the logs before the arm counts (Case Q).

**16. An arm shows no errors but few fields. Is the model bad?** Not necessarily. A failed primary call returns empty fields with an error string, and the other lane can cover the document with an empty error list. Check the primary field count per document before you judge the model (Case CQ).

### Cost

**17. What does a document cost?** Not recorded. No file holds a cost per document, per form or per month, or a token count per document. Page 6 derives calls per document from the structure and multiplies by a recorded price; those figures are ILLUSTRATIVE.

**18. Is there a price for every model?** No. A price is recorded for ten classes in one knowledge file ("$ per 1M", as recorded). None is recorded for class A, which is the validator on three forms, or for the other cheap reader classes.

**19. How many calls does one document make?** It depends on the form: for one page with every region active, the derived counts range from 7 to 17 for the forms read at the time of writing, plus up to two extra attempts per failed call. The bbox call is part of the count and its saving when cancelled was not measured.

### Latency

**20. Is the harness latency the production latency?** No. The repository holds no production percentiles. Harness numbers come from a local runner over a shared proxy, with document concurrency 1 by default and a 120 s request timeout (the service read timeout is 300 s).

**21. Why does my p95 rise when load rises while each call takes the same time?** Queueing: the per-process limiter and the in-flight semaphore make calls wait. The call duration in the log includes the waits; the two waits are also logged separately, so read them to tell queueing from a slow model.

**22. When are two latency numbers comparable?** When the execution contract matches (parallelism, document concurrency, timeout, retries, and by hand the provider route, image detail, temperature and effort), the identity items of the pair match, and the runs were interleaved in one window. Otherwise say NOT_COMPARABLE or UNAVAILABLE.

**23. What is the difference between UNAVAILABLE and NOT_COMPARABLE?** UNAVAILABLE: an identity item is missing or empty on a side. NOT_COMPARABLE: it is present on both sides and different. The code checks missing first, so missing wins.

### Process and limits

**24. How do I roll a model change back?** As a config revert through the release procedure: the pre-push backup pinned once, the restore run by the user in their own terminal after a dry run, and the served model proved again. A code rollback is a redeploy of the previous image and a config compatibility check. The decision is the user's (Appendix E, rules 26 and 27).

**25. Who decides when a gate fails but the owner wants to ship?** The owner, in writing: the trade-off, its size, the name and the date go into the decision record and the change description. A consumer- or BU-facing choice is asked of the user and recorded.

**26. Are the screening and simulation scripts of the validator study in the repository?** No. They were scratch files outside the repository; only the method is documented. The committed analysis is the four-cell pairing, the matrix runner, the comparability check and the model check scripts.

**27. Does the demo call a real model, and can I use its numbers?** No model is called; models M1 to M6 are invented and every value is SIMULATION or ILLUSTRATIVE. The routing, retry, limiter and verdict rules mirror the real code. Do not use demo values as budgets or targets.

**28. When is all this overkill?** For a throwaway script, a prototype with no consumer, a model that policy fixes, or one role on one form that runs rarely. Keep the served-model check and a rollback line even then (page 10).

## Key points

1. A model is a role-fit decision on four axes; classes in the pages, names only in Appendix D.
2. The name decides the call path and an unknown name takes the default path silently.
3. Judge against the worst baseline run, with repeats, and prove the served model.
4. Cost and production latency are not recorded; every cost figure is ILLUSTRATIVE and every latency figure is harness only.
5. Missing is UNAVAILABLE, different is NOT_COMPARABLE, and an unmeasured axis is written "not recorded".

---

Back to [[Home]] | Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Appendix G: Common Mistakes]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Model Role and Setting Catalogue]]

> AI reader note: this page lists the real commands that matter for running, checking and comparing a model change (the controlled model-arm runner, the matrix runner options that define an arm, the canonical confidence workflow, the PH model-arm runner, the config snapshot, the PH model check and AppConfig snapshot, the 2x2 pairing catalogue and the comparability check) and every command of the model selection demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers, docstrings and entry functions; none was run for this page, because they call models, need cloud credentials or write local evidence. Demo commands were all run on Python 3.12.4. Placeholders such as `<spec.json>`, `<ticket>` and `<model-name>` are deliberate: real values live in the project files and are not repeated in this series. Never paste document values, job ids, bucket, table or log-group names, host names or model names from a command's output into chat, tickets or documents. Real model names appear only in Appendix D.

---

## Conventions

- Paths are relative to the workspace root. `PY` means the project Python of the evaluation repository (`ocr_eval_mlflow/.venv/bin/python`); scripts of `ocr_eval_mlflow` run from that folder with `PYTHONPATH=src`, as the experiments guide shows.
- Exit codes: `0` success. `argparse` errors exit `2`. `SystemExit("text")` exits `1`. An uncaught exception (an expired sign-on session, a missing file) exits `1` with a traceback. Where a script uses another convention, the entry says so.
- Three marks decide whether to run a command:
  - **Read-only**: reads files or the cloud and prints.
  - **Writes local files**: writes a run folder, an evidence folder (git-ignored) or MLflow tracking data under the runtime folder.
  - **Calls models or the service**: sends requests that cost money and time. Not on any list of forbidden actions, but series guidance is to ask the user first, and to run `--dry-run` where the script offers one.
- No command on this page writes to the cloud configuration. Config pushes, restores and the production steps belong to the release procedure of the config series, not to this appendix. Commands that read AWS need a valid single sign-on session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). If it has expired, ask the user to log in and wait; never skip the step silently and never disable certificate verification.
- Where a gate or limit is mentioned, the source is `docs/guide/experiments.md` or `docs/guide/metrics-and-privacy.md`; see [[Appendix E: Model Decision and Gate Rules]].

### Which command, when

| You want to | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Plan the four 2x2 conditions (old/new primary and validator) without running them | `run_factor_matrix.py --spec <spec.json> --dry-run` | Writes local files (condition configs and manifests) | Assistant |
| Run the four conditions on the local lane | `run_factor_matrix.py --spec <spec.json> --execute` | Calls models; writes local files and MLflow data | User approves, assistant runs |
| Run one arm through the matrix runner with an explicit contract | `run_smoke_matrix.py ... --config-root <bundles>` | Calls models (local or DEV lanes); writes local files and MLflow data | User approves |
| Run primary plus validator bundles over a folder | `run_json_confidence.py` or `run_workflow.py confidence` | Calls models; writes local files and MLflow data | User approves |
| Plan or run a PH model arm | `python -m ocr_eval_mlflow.experiments.ekyc_matrix ... --dry-run` | `--dry-run`: prints the plan, nothing is sent | Assistant (dry run); user approves a real run |
| Keep a dated copy of the deployed config | `config_snapshot.py backup --env E --ticket T --filter F` | Writes local files; scans the config tables (read) | Assistant after login |
| Compare two config copies | `config_snapshot.py diff LEFT RIGHT` | Reads local files only | Assistant |
| Prove which model served a PH window | `ekyc_model_check.py --expected-model M --since-minutes N` | Read-only (writes evidence only with `--ticket`) | Assistant after login |
| Save the PH app config as deployed | `appconfig_snapshot.py --ticket T --label L` | Writes local files; reads AppConfig | Assistant after login |
| Rebuild the pair-complementarity catalogue | `build_pair_complementarity.py` | Writes one local JSON file | Assistant |
| Practise all of it on invented models | `run_demo.py ...` (demo) | Nothing outside the demo folder | Anyone |

## Production commands

### A. `ocr_eval_mlflow/scripts/run/run_factor_matrix.py`: the 2x2 model arms

Purpose: run a controlled same-environment experiment of four conditions (`old_old`, `new_primary`, `new_validator`, `new_pair`) through the matrix runner, so that the primary model and the validator model can be changed one at a time and together. Method: [[5. Evaluating a Model Change]].

```
PY scripts/run/run_factor_matrix.py --spec <spec.json> (--dry-run | --execute) [--condition <id> ...] [--out-dir <folder>] [--run-baseline]
```

| Option | Meaning | Default |
|---|---|---|
| `--spec` | The experiment spec (required). It must carry the schema `ocr-eval-workbench-controlled-experiment/v1`, `forms` (from the four supported JP forms), `lane` equal to `ocr_eval_local`, a release manifest, an input root, a ground-truth map, a runtime root, an LLM env file, `documents_per_form` (a positive integer or `all`), `document_concurrency` equal to 1, `fixed_parameters.parallel` equal to true, exactly the four conditions each with a `primary_model` and a `validator_model`, and a baseline snapshot reference | none |
| `--dry-run` / `--execute` | Exactly one is required; otherwise the script stops with "choose exactly one of --dry-run or --execute" | none |
| `--condition` | Repeatable; one of `old_old`, `new_primary`, `new_validator`, `new_pair` | all four |
| `--out-dir` | Output root | `output_root` of the spec |
| `--run-baseline` | Run the `old_old` condition instead of reusing a published baseline snapshot | off |

What it does: validates the spec (any violation is a `SystemExit` with a message), writes one folder per condition under the output root with a mutated copy of each form's bundle and policy, and writes a manifest per condition. In each copy it sets the primary model in the runtime block and in the extraction feature, sets the validator model in the confidence feature, **and fixes the validator effort to `low`**: this tool cannot test another validator effort. It updates the policy sidecar's bundle hash. `--dry-run` stops there and prints the planned manifests as JSON. `--execute` then runs the matrix runner (section B) for each condition in turn, with the request timeout and retries of the spec's `fixed_parameters` (defaults 120.0 and 3), and stops at the first condition that fails. A condition whose process returns non-zero or writes no matrix summary is marked `BLOCKED`; the experiment ends `PASS` or `BLOCKED`.

Changes anything? Both modes write local files (even `--dry-run` creates the condition folders). `--execute` calls models. Exit codes: `0` all run conditions finished; `1` a condition failed, or a spec or flag error; `2` an option error. The tool has no cost estimate and no comparability check: run the checks of this page after it.

### B. `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py`: the matrix runner (options that define a model arm)

Purpose: run the four-form, multi-lane matrix. The script only calls `main` of `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py`. A model arm is the same command run against a **config root** whose bundles name the arm's models (section A builds such roots).

```
PY scripts/run/run_smoke_matrix.py --input-root <inputs> --config-root <bundles> --out-dir <folder> --forms <form> ... --lane ocr_eval_local [contract options] [--dry-run]
```

| Option | Meaning | Default |
|---|---|---|
| `--input-root` | Folder with one subfolder per form (required) | none |
| `--config-root` | Folder with the canonical bundles; this is where the arm's model lives | project or repository `config/bundles` |
| `--forms`, `--lane`, `--environment` | Forms; lanes (repeatable; `all` or named lanes); `all`, `local`, `dev` or `uat` | project forms, all lanes, `all` |
| `--confirm-uat` | Required to execute a UAT lane (not needed with `--dry-run`) | off |
| `--documents-per-form`, `--all-documents` | Exactly N supported documents per form, or every document | 5 |
| `--ground-truth-map`, `--dataset-version` | Two-row GT CSV per form; the dataset version tag | none, `smoke-v1` |
| `--out-dir`, `--project-config`, `--mlflow-tracking-uri` | Output folder, project manifest, tracking store | project cache |
| `--bu-cases` | `auto` also runs the newest snapshot of the BU-reported cases and scores only confirmed fields; `off` skips; never with `--official-snapshot` | `auto` |
| `--llm-env-file` | Ignored env file with provider settings | none |
| `--dry-run` | Validate everything and write the plan; run nothing | off |

The **execution contract** the runner records has exactly four keys: `--parallel` / `--no-parallel` (default on), `--document-concurrency` (default 1), `--request-timeout-s` (default 120.0) and `--max-retries` (default 3, meaning attempts per request). The documented wider contract (provider route, image detail, temperature, reasoning effort) is not recorded. Other options (`--timeout-s`, `--poll-interval-s`, `--max-poll-attempts`, `--ocr-aws-root`, `--ocr-aws-config-root`, `--ocr-aws-config-backend`, `--ocr-aws-config-bootstrap`, `--official-snapshot` and its cadence and snapshot options, `--country`, `--channel`, `--store-result-artifacts`, `--form-registry`) belong to the service lanes and to governed snapshots; see the script's `--help`.

Changes anything? Writes local files and MLflow data (the plan file even with `--dry-run`; with `--bu-cases auto` a dry run may also materialise BU-case inputs). A real run calls models or the deployed service. Exit codes: `0`; `1` when any lane outcome is `FAILED`, or a validation error (`SystemExit` with a message); `2` option errors.

### C. Canonical confidence workflows: `run_workflow.py` and `run_json_confidence.py`

Purpose: run a primary bundle and its validator (and optional secondary validator) over a folder of documents and track the run. Two entry points exist.

```
cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python scripts/run_workflow.py <smoke|confidence|extraction-batch|extraction-and-confidence> --input <folder> [options]
PY scripts/run/run_json_confidence.py --input <folder> --primary-config <bundle> [--secondary-validator-config <bundle>] (--mlflow | --dry-run) [options]
```

| Option (both) | Meaning |
|---|---|
| `--input` | Folder of documents (required) |
| `--primary-config`, `--project-config` | The primary bundle; the project manifest (the workbench workflow needs a tracking store from `--tracking-uri` or the project manifest) |
| `--secondary-validator-config` | Bundle of the second lane's validator |
| `--max-docs`, `--out-dir`, `--dataset-name`, `--dataset-version` | Limits and tagging |
| `--evaluate`, `--gt-csv` | Score against a two-row ground-truth CSV; use only official ground truth |
| `--repeat-index` | Repeat number (`run_json_confidence.py` default 1) |

`run_workflow.py` options: `--runtime-root`, `--python-executable`, `--tracking-uri`, `--no-parallel`, `--selection-artifact` (confidence), `--profile` or `--profile-id` with `--profile-registry`, `--select`, `--min-canonical-accuracy`, `--max-failed-documents`, `--max-retry-total` (batch); `smoke` defaults `--max-docs` to 1. `run_json_confidence.py` options: `--parent-run-id`, `--parallel` (off unless given), `--request-timeout-s` (default 120.0), `--max-retries` (default 3 attempts per request), `--mlflow`, `--mlflow-tracking-uri`, `--dry-run`. Without `--dry-run` the script refuses to run unless `--mlflow` is given ("--mlflow is required for systematic execution"). `--dry-run` writes a `dry_run.json` into the output folder.

Changes anything? Writes local files and MLflow data; calls models unless `--dry-run`. Exit codes: `run_workflow.py` returns `0` when the executed workflow was successful and `1` otherwise (a missing tracking store or output folder is a `SystemExit`); `run_json_confidence.py` returns the result of its run function (`0` after "[OK] Output") and `2` for option errors. I did not trace every failure path of the run function.

### D. `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py`: PH model arms

Purpose: run one arm of the PH eKYC service on a frozen release, one MLflow parent run per arm and one child per repeat. It never decides which model served; you state it and prove it. Method: case Q on [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]].

```
OCR_EVAL_PROJECT_ID=<ph-project-id> PYTHONPATH=src PY -m ocr_eval_mlflow.experiments.ekyc_matrix --dataset-version <folder> --arm <label> --appconfig-evidence <file> --appconfig-version <N> --expected-model <model-name> --model-verification <cloudwatch|asserted> --env-file <file> [--dry-run]
```

| Option | Meaning | Default |
|---|---|---|
| `--dataset-version` | Folder name of the frozen release; never `latest` (required) | none |
| `--arm` | Arm label (required) | none |
| `--repeats`, `--repeat-start` | Number of repeats; first repeat number | 3, 1 |
| `--complete-from` | Earlier repeat folder: reuse its successful documents and re-run only the failed ones (needs `--repeats 1` and the same `--repeat-start`) | none |
| `--max-attempts` | Attempts per document for transient failures | 3 |
| `--appconfig-evidence`, `--appconfig-version` | The saved hosted config and its version (required) | none |
| `--expected-model`, `--expected-effort` | Must equal the evidence, or the arm is refused; empty effort means unset | none, empty |
| `--model-verification`, `--model-verification-ref` | `cloudwatch` or `asserted` (required); the evidence reference | none |
| `--prompt-revision`, `--prompt-sha256`, `--ocr-aws-commit`, `--code-sha256` | Identity tags | empty |
| `--env-file` | Env file with the service access (required) | none |
| `--poll-interval-s`, `--poll-timeout-s`, `--category`, `--policy`, `--out-dir`, `--project-config`, `--releases-root` | Polling, category filter (repeatable), policy file, folders | see `--help` |
| `--allow-older-version REASON` | Run on an older frozen version although a newer one exists; the reason is tagged | none |
| `--dry-run` | Verify everything locally; no network and no MLflow run | off |

The environment variable `OCR_EVAL_PROJECT_ID` must equal the PH project id or the script stops. `asserted` verification prints a warning and tags the run. Changes anything? `--dry-run` prints the plan JSON and sends nothing. A real run sends requests to the DEV service and writes MLflow data and local run folders. Exit codes: `0`; `1` when any repeat failed, or `[BLOCKED] <reason>` (identity mismatch, missing evidence, older version without a reason); `2` option errors.

### E. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff of the deployed config

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py [--project <project>] backup --env <dev|uat|prod> --ticket <TICKET> --filter <substring> [--label before]
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left-folder> <right-folder>
```

`backup` scans the config tables named in the project profile (a read), keeps the items whose JSON contains the filter and writes them to the case evidence folder; `diff` prints three key lists (`only_left`, `only_right`, `changed`): key names only, never values. For a model change, back up before the change and after it, and diff the two. Changes anything? `backup` writes local files and reads the cloud; `diff` reads local files. Exit codes: `backup` `0`; `diff` `0` when nothing differs, `1` when any list is non-empty. A scan can take a while; its length was not measured. The restore side of a rollback belongs to the release procedure and is not described here.

### F. `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`: which model served the PH service

```
PY ocr_eval_projects/scripts/bugfix/ekyc_model_check.py --expected-model <model-name> (--since-minutes N | --start-ms MS [--end-ms MS]) [--env dev|uat] [--ticket <TICKET> --label <name>]
```

| Option | Meaning | Default |
|---|---|---|
| `--expected-model` | The model the arm should have used (required) | none |
| `--since-minutes` | Window ending now | 0 |
| `--start-ms`, `--end-ms` | Epoch milliseconds; one of `--since-minutes` or `--start-ms` is required | 0, 0 |
| `--env` | `dev` or `uat` | `dev` |
| `--ticket`, `--label` | With a ticket, also write `evidence/model_check_<label>.json` | none, `check` |

It calls the AWS command line for the PH log group with the filters `primary_model` and `"getAppConfig resp content"` (paged, up to 200 pages) and prints a JSON summary with `verdict`, `expected_model`, per-model event counts, config loads, per-container counts and the window. Verdicts: `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL`, `NO_EVENTS`. Run it before trusting an arm and again after. Changes anything? Read-only; with `--ticket` it writes one local file. Exit codes: `0` only for `MODEL_CONFIRMED`; `2` for every other verdict (note: the demo's `failures stale_cache` shows the verdicts, not this exit code); `1` for "[BLOCKED] CloudWatch read failed" or missing window options.

### G. `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py`: the PH app config as deployed

```
PY ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py --ticket <TICKET> --label <name> [--version N] [--env dev]
```

Downloads the hosted config version the DEV PH service reads (default: the newest deployment) and writes the hosted JSON plus a small record (version, hash, the configured model and effort, the recent deployments) to the case evidence folder. Only `dev` is accepted. It never writes to AWS. A deployed version proves nothing about the model that served: use script F. Changes anything? Writes local files; reads AppConfig. Exit `0`; `1` after "[BLOCKED] AWS read failed".

### H. The 2x2 pairing analysis and the comparability check (workbench)

```
cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python scripts/build_pair_complementarity.py [--official-root <folder>] [--output <file>] [--snapshot-root <folder>]
```

The committed pairing analysis is the module `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` (four cells: both correct, primary only, validator only, both wrong, with rescue rates, shared-error Jaccard and phi). The script above builds a catalogue of it from approved confidence publications: for each condition and form it records the model pair, the pipeline identity, six comparability items and the analysis, and writes `pair_complementarity.json` under the runtime catalog folder (or `--output`). `--snapshot-root` uses repaired snapshot folders instead of the official packages. It prints `status`, `output` and `analyses` and returns `0`.

The comparability check is a library, not a command: `compare_pair_context` (two runs) and `compare_single_pair_context` (one run, all six items present) in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py`. The six items are form, dataset release, evaluation hash, document-set hash, field-policy hash and execution-contract hash; a missing item gives `UNAVAILABLE`, a differing item `NOT_COMPARABLE`, all equal `PASS`. In the workbench sources searched, `compare_pair_context` has no caller outside tests, and the catalogue script uses the single-run form. The demo command `contract` shows the semantics. Changes anything? The script writes one local JSON file; the library nothing.

### I. Never run (series rules)

- Any command in this appendix with `--env prod` or a UAT lane without the user's explicit approval; UAT execution of the matrix also needs `--confirm-uat`.
- Config pushes, restores and DynamoDB writes: they belong to the release procedure and need the user's confirmation and a dry run.
- A real `ekyc_matrix` arm without a model check before and after.
- Any command that prints document values into a chat, ticket or this series.

## Demo commands

All demo commands run from the `model_selection_demo/` folder with the standard library only and change nothing outside it. Use `python3 -B` so that no `__pycache__` folders are written. The entry point is `python3 -B tools/run_demo.py <subcommand>`. Output is deterministic. **SIMULATION: every model, number and price is invented; prices and costs are ILLUSTRATIVE.**

Exit codes of the demo: `0` ok, PASS or comparable; `1` FAIL, NOT_COMPARABLE, BLOCKED, routing audit failed, no candidate passes (or `check_parity.py` found a difference or `capture_expected.py --check` found the file out of date); `2` bad usage (unknown model, effort, form or scenario, no subcommand, no checkout for the parity check); `3` INCONCLUSIVE or UNAVAILABLE.

A model spec is `M1` to `M6`, optionally with an effort, for example `M3:low`; `M1` and `M6` have no effort (they take none). Forms: `form_w`, `form_x`, `form_y`, `form_z`, `form_s`.

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The invented models and field classes | `run_demo.py catalogue` | 0 |
| What one model name sends | `run_demo.py route --model ID [--effort E] [--temperature T] [--stale]` | 0, 2 |
| The routing config test | `run_demo.py audit [--stale]` | 0, 1 |
| Calls, cost and latency of a profile | `run_demo.py calc --form F --primary S --validator S --bbox S [options]` | 0, 2 |
| Validator-only screening, effort screening | `run_demo.py screen [--specs ...] [--effort M] [options]` | 0, 2 |
| Offline pairing against full arms | `run_demo.py pair [--primary S] [--validators ...] [--check]` | 0 |
| Gates, four axes and Pareto | `run_demo.py select [options]` | 0, 1, 2 |
| A decision record | `run_demo.py decision [options]` | 0, 1 |
| A/B verdict, A/A noise | `run_demo.py ab [--candidate S] [--noise] [options]` | 0, 1, 2, 3 |
| Contract tagging and comparability | `run_demo.py contract [--scenario NAME]` | 0, 1, 2, 3 |
| p95, concurrency and limits | `run_demo.py p95 [--ranks] [--sweep] [--limits] [options]` | 0 |
| A silent failure and its check | `run_demo.py failures SCENARIO [options]` | 0, 1, 2 |
| Parity with the checkout | `check_parity.py [--workspace ROOT]` | 0, 1, 2 |
| The expected output is current | `capture_expected.py [--check]` | 0, 1 |
| The tests | `python3 -B -m unittest discover -s tests` | 0 |

### Options of `run_demo.py`

| Subcommand | Options (default) | Notes |
|---|---|---|
| `catalogue` | none | Prints the models, the per-class accuracy and the token counts |
| `route` | `--model ID` (required), `--effort` (none, effective `low`), `--temperature` (0.0), `--stale` | Exit 2 for an effort other than `low`, `medium`, `high` ("reasoning_effort must be one of ..."). The id is lower-cased and the part after the last `/` is used |
| `audit` | `--stale` | Exit 1 when a reasoning-capable model routes to the wrong family |
| `calc` | `--form` (`form_x`), `--primary` (`M3:low`), `--validator` (`M1`), `--secondary`, `--secondary-validator`, `--bbox`, `--rpm` (60), `--docs` (600 Monte-Carlo documents), `--stale` | Exit 2 for an unknown model or form. Prints the calls formula, cost (ILLUSTRATIVE), overlapped and serial latency and the one-process limiter ceiling |
| `screen` | `--specs ...` (six defaults), `--effort M` (screen one model at low, medium, high and none), `--repeats-for M4=2 ...`, `--docs` (40), `--repeats` (3), `--stale` | Exit 2 for an unknown spec |
| `pair` | `--primary` (`M3:low`), `--validators ...` (five defaults), `--docs` (40), `--check` | `--check` adds the comparison with full arms (tolerance: the band widened by 0.5 point) |
| `select` | `--form` (`form_w`), `--primary` (`M3:low`), `--baseline` (`M6`, a validator spec), `--candidates ...` (five defaults), `--docs` (40), `--repeats` (3) | Exit 0 when at least one candidate passes all gates, 1 otherwise, 2 for bad specs |
| `decision` | same as `select` | Exit 0 with a chosen candidate (lowest LOW rate on the Pareto front among those passing), 1 when none passes |
| `ab` | `--form`, `--primary`, `--baseline` as `select`, `--candidate` (default: the baseline, an A/A check), `--target` (`low_rate`; `latency_p95` is also used), `--noise`, `--docs`, `--repeats` (3) | Exit 0 PASS, 1 FAIL, 3 INCONCLUSIVE, 2 bad spec. `--noise` repeats the baseline arm and exits 0. Fewer than 3 repeats never gives PASS or FAIL |
| `contract` | `--scenario NAME` | Names: `identical`, `concurrency`, `timeout`, `missing_baseline_contract`, `dataset_release`, `missing_and_mismatch`, `blind_spot`. Without a scenario all seven print and the exit is 0; with one, the exit code follows the verdict (0 PASS, 1 NOT_COMPARABLE, 3 UNAVAILABLE); 2 for an unknown name |
| `p95` | `--ranks`, `--sweep`, `--limits` (none given: all three), `--calls` (13), `--call-mean` (6.0), `--call-sd` (2.0), `--rpm` (60), `--slots` (5) | Always exit 0 |
| `failures` | `SCENARIO` (required): `unknown_family`, `primary_outage`, `truncation`, `retry`, `stale_cache`, `bbox_skip`; `--docs` (40), `--repeats` (3) | `primary_outage` exits 1 (BLOCKED by the field-count check); the others exit 0. An unknown scenario exits 2 |

`--stale` is available on `route`, `audit`, `calc` and `screen`; `--docs` and `--repeats` exist where the table lists them. Other tools: `check_parity.py` reads the real service and evaluation code read-only (`--workspace` defaults to the workspace root three levels above the demo; exit 2 when no checkout is found); `capture_expected.py` regenerates `EXPECTED_OUTPUT.md` by running the 29 commands, and with `--check` writes nothing and exits 1 when the file is out of date.

### What this page could not verify

- None of the production commands was run: they call models or need credentials, and some write local evidence. Their behaviour comes from reading the code and the guides.
- What `run_json_confidence.py` does on each failure path, and what the matrix runner writes on a failed lane beyond the summary, were not traced.
- Whether the scripts work against the production environment was not tested: `config_snapshot.py` accepts `--env prod`; the model-arm runners are for local and DEV lanes.
- How long a table scan, a log search or a full arm takes was not measured.
- The exact `aws` options inside scripts F and G are those of the scripts; the sign-on command is the standard AWS command line, not a repository fact.

---

Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[9. Live Demo: The Model Selection Demo Repo]] | [[Appendix E: Model Decision and Gate Rules]] | [[Appendix F: Demo Repo Exercise]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Model Role and Setting Catalogue]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Model Role and Setting Catalogue

# Appendix D: Model Role and Setting Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Model Decision and Gate Rules]]

> AI reader note: use this page to answer "which model does this role use", "where is that model set", "which key wins", "what effort does it run at", "what does Model class J mean in the pages", "what price is recorded" and "which note is stale". This is the ONLY page of the series where real model names appear. Every name here is "at the time of writing": the configuration files of the JP service were read on 2026-11-27 on the develop checkout (last commit dated 2026-11-25), read-only; the prices were copied from the project knowledge file; a deployed environment can differ from the git copy (page 3). Re-read the files before you quote any row. Where a row rests on a note and not on a file, it says "recorded". Do not copy a model name from this page into any other page, ticket or message that outlives the next config change, and do not invent a price, a ranking or a cost: for most models no price is recorded. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs when you use this page.

---

## 1. How to read this page

| Kind of statement | Meaning | Marked as |
|---|---|---|
| Verified in a file | Read in code or in a config file on the date above | "verified" |
| Recorded | Written in a project note; the figure was copied, not recomputed | "recorded" |
| Not recorded | Searched for and absent | "no price recorded", "not recorded" |
| Guidance | Advice of this series | "guidance" |

The same three kinds of statement are kept apart in the other pages (see [[Appendix E: Model Decision and Gate Rules]]).

## 2. Class labels and real names, at the time of writing

Pages 1 to 10 use class labels. The four classes that page 3 defines are listed first, with the same definitions; the other classes are used only on this page, for the price table. The letters are labels of this series, not vendor terms.

| Class | Definition used on page 3 (identical) | Real name as written in the configuration | How the name was established |
|---|---|---|---|
| Model class A | A fast, cheap reader on the `gemini` code path (no effort is sent to it) | `gemini/gemini-3.1-flash-lite-preview` | Verified: the primary of one form, the validator of the three forms that have a second lane, and the code default for the primary |
| Model class B | A small reasoning model | `gpt-5.4-mini` | Verified: the validator of one form, one classification profile, the code default for the validator |
| Model class D | A mid-size reasoning model | `gpt-5.6-luna` | Verified: the default classification profile |
| Model class J | The strong reasoning model | `gpt-6.1-terra` | Verified: the primary and the second-lane primary of three forms |

Other classes (not defined on page 3; named here because the price table needs them):

| Class | Real name as written | Where it appears | Status |
|---|---|---|---|
| Model class C | `gpt-5.4` | Validator-only screening table | Recorded |
| Model class E | `gpt-5.6-terra` | Same table | Recorded |
| Model class F | `gpt-5.6-sol` | Same table | Recorded |
| Model class G | `gpt-6-luna` | Same table; also the eKYC main-model arm at default effort | Recorded |
| Model class H | `gpt-6-sol` | Same table | Recorded |
| Model class I | `gpt-6-astra` | Same table | Recorded |
| Model class K | `gpt-6.1-sol` | Same table | Recorded |
| Model class L | `gemini/gemini-3.5-flash-lite` | Main-model experiment, arm 2 of 4 | Recorded |
| Model class M | `gemini/gemini-3.8-flash` | Main-model experiment, arm 3 and 4; and the code default for the box-drawing model | Code default verified; the experiment recorded |
| Model class N | `gemini-4-hydrogen` (a bare id on the proxy) | A hard-image probe on one form | Recorded |
| Model class O | `gpt-4o-241120` | The eKYC baseline model in the evaluation notes | Recorded (the eKYC model itself lives in a remote document, page 3) |

Two more strings appear in code and not as classes: the classification service falls back, when the profile has no model and the environment has none, to a hard-coded classic non-reasoning name (`gpt-4o`), and the classification config class carries a malformed default id that the profile value overrides (do not copy it; Case CT is the story).

## 3. Roles by config key and precedence (verified)

Highest precedence first. A value is used only if the one above is empty. "Settings" are the service settings; a remote overlay (AppConfig) can set them at start-up, so they are only the last fallback after the profile and the feature configs (`app/core/appconfig_loader.py` says so in a comment).

| Role | `feature_role` | Model chain | Effort chain | Temperature chain |
|---|---|---|---|---|
| Primary extraction (Lane A) | `primary` | call config, the extraction feature-config item `model`, the profile's embedded feature block `model`, the profile `runtime.model`, `settings.primary_model`, the code constant | call config, feature config, profile `runtime.reasoning_effort`, `settings.reasoning_effort`, the constant `low` | call config, feature block, profile `runtime.temperature` |
| Secondary extraction (Lane B) | `secondary` | only the Lane B bundle's own `runtime` block, then settings, then the constant | the same, own block only | own block |
| Validator of Lane A | `primary_validator` | call config, confidence feature config `validator_model`, `settings.validator_model`, the constant | call config, feature config `reasoning_effort`, `settings.reasoning_effort`, `low`; the profile `runtime` block is NOT read | not part of the chain read here |
| Secondary validator | `secondary_validator` | only the Lane B bundle's own embedded confidence feature block, then settings, then the constant | the same, own block only | n/a |
| Bbox detection | `bbox_detection` | call config, feature block `bbox_model`, `settings.bbox_model`, the constant | not sent for a `gemini` name; a reasoning-family name makes the speculative detection return nothing (it is not started) | the call uses 0 |
| Classification | `classification` | profile `llm.model`, else the environment variable `LLM_MODEL`, else the hard-coded default | profile `llm.reasoning_effort`, passed to the client | profile `llm.temperature` |

Two switches: `llm_bbox_detection` (call config, feature block, `settings.llm_bbox_detection`, default true) turns box drawing on or off; a bbox model whose name routes to the reasoning family means the detection is not started, so no boxes and no review image (Case CI, page 4).

Rules of thumb that follow (guidance):
- A change of `runtime.model` moves the primary and not the validator.
- A validator change needs the confidence feature-config key (or the profile's feature block) in every place that carries it: the git copy and the deployed copy.
- Lane B has its own bundle: a Lane B model is changed in the Lane B profile, not in the Lane A one.
- The classification model lives in the classification profile only; it is read per job (recorded).

## 4. Current model class and effort by form (verified, develop checkout)

"Effort" is what the file sets. For a class A model the effort key is not sent at all (the `gemini` path never sends it), so an empty cell is correct. Temperature is 0 in the profiles; for a reasoning-family model the service omits it.

| Form (JP) | Primary, Lane A | Validator, Lane A | Second-lane primary | Second-lane validator | Box drawing |
|---|---|---|---|---|---|
| Medical certificate | Class J, effort `low` | Class A, no effort | Class J, effort `low` | Class A, no effort | Code default: class M |
| Medical treatment report | Class J, effort `low` | Class A, no effort | Class J, effort `low` | Class A, no effort | Code default: class M |
| Request form | Class J, effort `low` | Class A, no effort | Class J, effort `low` | Class A, no effort | Code default: class M |
| Contracted physician declaration | Class A, no effort | Class B, effort `low` | none (no second lane) | none | Code default: class M |

| Classification profile | Model class | Effort |
|---|---|---|
| Default profile | Class D | `low` |
| Second classification profile | Class B | `low` |

Reading notes:
- The three forms with a second lane carry the explicit primary effort `low` in the profile `runtime` block and in the extraction feature-config item. The validator blocks carry no effort.
- The contracted physician declaration keeps the older roles (cheap reader as primary, small reasoning model as validator): the swap of page 3 (Case T) did not touch it. Its feature-config items agree with its profile.
- No JP profile or feature config that was read sets `bbox_model`, so the code constant applies on every JP form.
- The same resource folder holds profiles and feature configs of another country. Those that were scanned name class A as primary and class B at effort `low` as validator. They are out of scope for this series; do not read the JP state from them.
- A deployed environment holds its own copy of these items (profile table, feature-config table, classification profile table). The git state above is the source of the deployment, not proof of what runs (Cases Q and CQ).

## 5. Code constants and service settings (verified, defaults only)

| Item | Value | Where | Note |
|---|---|---|---|
| Default primary model | Class A | `app/core/config.py` | Last fallback of the primary chain |
| Default validator model | Class B | same | Last fallback of the validator chain |
| Default bbox model | Class M | same | The constant that applies when no `bbox_model` is set |
| Default effort | `low` | same | |
| `llm_bbox_detection` | true | same | |
| `llm_max_concurrent` | 5 | same | In-flight model calls per process (a semaphore); the connection pool allows this plus 2 |
| `llm_rate_limit_rpm` | 60 | same | Capacity of the per-process token bucket; refill rpm / 60 per second; starts full |
| `max_concurrent_segments` | 4 | same | Segment calls per job at a time; the service class falls back to 3 when none is passed |
| Completion budget by effort | low 8000, medium 20000, high 40000 | `llm_service.py` | `max_completion_tokens`, shared by hidden reasoning and output; an unknown key falls back to 8000 |
| Attempts | 3 total (2 retries) | `LLM_MAX_RETRIES` | The module docstring says "max retry attempts"; the loop shows the total |
| Backoff | min(2 x 2^(attempt-1), 60) s plus 0 to 1 s | `LLM_BASE_DELAY`, `LLM_MAX_DELAY`, `LLM_RETRY_JITTER` | A rate-limit `Retry-After` replaces the backoff term |
| Timeouts | connect 10 s, read 300 s, write 30 s, pool 5 s | `LLM_CONNECT_TIMEOUT`, `LLM_READ_TIMEOUT`, `LLM_WRITE_TIMEOUT` | The first three are overridable by environment variable |
| Certificate verification | on | `LLM_SSL_VERIFY` | The workspace rule is never to turn it off |

These are defaults. Production overrides were not found in the deployment files of the checkout, so say "default" unless you read the running service. The harness uses different values (request timeout 120 s, retries 3, document concurrency 1, page 7).

## 6. Family routing: the names that decide the path (verified)

The service lower-cases the name, keeps the part after the last `/`, and tests in order: starts with `gemini` gives the `gemini` path; starts with an entry of the reasoning prefix tuple gives the `reasoning` path; anything else gives the `gpt4` path.

| Group (as commented in the code) | Prefix strings (eleven in total) |
|---|---|
| Dash-notation small models | `gpt-5-mini`, `gpt-5-nano` |
| Dot-notation versioned family | `gpt-5.` |
| Un-versioned chat | `gpt-5-chat` |
| Next generation family | `gpt-6` |
| o-series | `o1`, `o1-mini`, `o1-preview`, `o3`, `o3-mini`, `o4-mini` |

Class by path, at the time of writing:

| Path | Classes (from section 2) |
|---|---|
| `reasoning` (effort and budget sent, no temperature) | B, C, D, E, F, G, H, I, J, K |
| `gemini` (no effort, temperature sent, schema a text hint unless enforced) | A, L, M, N |
| `gpt4` default (SDK parse, temperature, no effort) | O, and any name that matches nothing above |

A new family that is not in the tuple lands on the `gpt4` path without a warning (Case AY). A unit test in the service repository (`tests/test_llm_reasoning_effort.py`) checks three names of the newest family and one name each of the other paths.

## 7. The eKYC service (verified keys, recorded state)

| Item | State |
|---|---|
| Where the model is set | A remote configuration document, per channel and country; keys include `openaiModel`, `gptTimeout`, `gptRetry` (read in `common/src/services/AppConfigHandler.ts` of the eKYC service tree) |
| When it is read | `initiate()` fetches only when the cached copy is empty, so every warm container keeps its first load (Case Q) |
| Reasoning effort | No `reasoningEffort` key in the handler type of the checked-out tree (main branch) at the time of writing; whether a newer branch has it is not known. The snapshot script reads such a key if it exists |
| Baseline model | Class O (recorded) |
| Proof of the served model | `ekyc_model_check.py` verdicts: MODEL_CONFIRMED, MIXED, OTHER_MODEL, NO_EVENTS ([[Appendix C: Command Reference]]) |

## 8. Prices, as recorded

The only price record in the repository is one table of the project knowledge file for the JP service, inside the validator-comparison section dated 2026-11-13 (the file's own last-reviewed date is 2026-11-24). The column is headed "Price in/out $ per 1M"; per 1M tokens is the evident reading, the file does not say so. The figures below are copied as written, not recomputed and not checked against any vendor list. A price is a snapshot: re-read the provider's current list before a decision.

| Class | Real name | Input / output, "$ per 1M", as recorded |
|---|---|---|
| Model class J | `gpt-6.1-terra` | 1 / 5 |
| Model class H | `gpt-6-sol` | 2 / 10 |
| Model class I | `gpt-6-astra` | 10 / 50 |
| Model class F | `gpt-5.6-sol` | 4 / 20 |
| Model class G | `gpt-6-luna` | 0.1 / 0.5 |
| Model class C | `gpt-5.4` | 2.5 / 15 |
| Model class E | `gpt-5.6-terra` | 2 / 12 |
| Model class B | `gpt-5.4-mini` | 0.75 / 4.5 |
| Model class D | `gpt-5.6-luna` | 0.2 / 1.2 |
| Model class K | `gpt-6.1-sol` | 2 / 10 |

No price is recorded for classes A, L, M, N and O. Class A is the validator on three forms, the primary of one form and the code default of two roles, so for the model that makes the cheaper calls of the current profile the repository has no price at all. No file records a cost per document, per form or per month, a token count per document or a monthly bill. Every cost-per-document figure in this series is ILLUSTRATIVE (page 6) or SIMULATION (page 9).

Reading the price column (guidance): a price per token is not a price per document; a reasoning call also pays for hidden reasoning tokens, so effort moves cost; and the screening table that carries these prices also carries retries and time per document, which matter as much (Case CN).

## 9. Statements in the repository that are stale or contradictory

| Statement (where) | What the code or config shows | Rule |
|---|---|---|
| The main project knowledge file names the older roles as current and the strong model as a candidate | The develop profiles show the swap on three forms (section 4) | Code and config win |
| The same file says the newest family is not routed as reasoning, and gives the `gpt-6` names as running at the default effort | The prefix tuple has `gpt-6` and a unit test covers it (section 6); the text is a correction of an earlier state | Re-read the tuple |
| The same file's table marks the old validator as "(current)" | That was true on the date of the study; the profiles now differ | Date every "current" |
| Lessons notes describe an allowlist of vision-capable reasoning models | It exists only in the retired evaluation repository; the service has no allowlist and no image stripping; `is_reasoning()` and `supports_vision()` exist but no application code calls them | Test with a direct call, not a list |
| The `LLMService` docstring says reasoning models cause a proxy 504 with images | Production sends images to a reasoning primary | Outdated for the production path |
| The classification config docstrings say reasoning models are rejected and effort is unused | The service logs a notice for a reasoning-family name and passes the effort on; the default classification profile uses a reasoning-family model | Service code wins |
| The module docstring of the service calls `LLM_MAX_RETRIES` "max retry attempts" | It is the number of total attempts | Count 3 attempts, 2 retries |
| A note says the whole-document truncation fix is unverified | The code is schema-constrained for reasoning calls and raises on `finish_reason == "length"` (Case Y) | Code wins |

## 10. How to re-verify this page in a few minutes (read-only)

1. Open the profile of each form and read `runtime.model`, `runtime.reasoning_effort` and the confidence feature block's `validator_model` and `reasoning_effort`; do the same for the second-lane profile.
2. Open the two feature-config items per form (`general_genai_extraction`, `general_genai_confidence_validation`) and compare with the profile.
3. Open the classification profiles and read `llm.model` and `llm.reasoning_effort`.
4. Read the prefix tuple and the budget table in `llm_service.py`, and the constants in `config.py`.
5. Read the deployed items with the config snapshot script ([[Appendix C: Command Reference]]), and compare names and keys without printing values that are not model settings.
6. Update the "at the time of writing" date, and write down every row that changed.

## Key points

1. Real model names live only on this page; every page says class labels and "at the time of writing".
2. Each role has its own key chain: the validator ignores the profile `runtime` block, Lane B reads only its own bundle, and the bbox constant applies where no key is set.
3. At the time of writing three forms run the strong class as primary at `low` with the cheap class as validator; one form keeps the older roles.
4. The only price record is one table for ten classes, as recorded; no price exists for class A and no cost per document exists anywhere.
5. The name decides the call path: an unknown family silently takes the default path, so re-read the tuple when a new family arrives.

---

Back to [[Home]] | Related: [[3. The Model Roles in the Pipeline]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[6. Cost and Call Counts]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Model Decision and Gate Rules

# Appendix E: Model Decision and Gate Rules

Navigation: Previous: [[Appendix D: Model Role and Setting Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "may I change this model", "which gates apply", "what must I prove before I trust an arm", "who decides a trade-off", "what is a repository rule and what is only our advice", "when do I roll back" and "what does the demo choose differently". It keeps three kinds of statement apart: rules written in the repository (the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md`, the shared instructions `.github/copilot-instructions.md`, the metrics and experiments guides under `docs/guide/`, the release agent `.github/agents/uat-to-prod-deploy.agent.md`, and the code of the matrix runner, the comparability check and the model check), guidance of this series, and choices made only for the demo. All were read on 2026-11-27. The decision flow below is a reading order built by this series; it is not an algorithm in the repository. The repository has no cost gate, no stability gate and no definition of "retry rate"; where this page names one, it says whose choice it is. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs when you use these rules in a note.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in code, a config file, a script, an agent file or a guide, and checkable there | `[RULE]` |
| Series guidance | Our advice; a team may change it | `[GUIDANCE]` |
| Demo choice | Made only for the demo; every number is SIMULATION | `[DEMO]` |

A fourth mark is used where a figure comes from a project note: `[RECORDED]` (copied, not recomputed; a decision of that project at that time, not a rule for all).

## 2. The decision flow

```mermaid
flowchart TD
  P["Change proposed: role, model class, effort"] --> W["Write the plan: gates, variants, repeats, rollback"]
  W --> F{"Family and effort path checked for the new name?"}
  F -->|no| F1["Check routing and the call event first"]
  F1 --> F
  F -->|yes| S["Cheap rungs: validator-only screening, offline pairing"]
  S --> R1["Run 1 baseline and 1 candidate, same session"]
  R1 --> I{"Improvement and no obvious gate failure?"}
  I -->|no| N["Record a negative result and stop"]
  I -->|yes| A["Audit raw outputs; then the 2 extra repeats of each"]
  A --> G{"All gates pass against the worst baseline run?"}
  G -->|no| T{"Owner accepts a named trade-off in writing?"}
  T -->|no| N
  T -->|yes| D["Deploy in order: code, profile, feature configs; backup pinned first"]
  G -->|yes| D
  D --> V["Prove the served model from logs, then post-check on the same documents"]
  V --> X{"Verification failed or a confirmed field regressed?"}
  X -->|yes| B["Rollback by the release procedure: config restore, then code if needed"]
  X -->|no| C["Close with counts, run ids and dates"]
```

How to read it:
- Everything up to "Deploy" is read-only or runs on frozen data; nothing in it writes to a shared environment.
- The two exits "negative result" and "rollback" are finished outcomes, not failures of the process.
- The question about the family and effort path comes first because a wrong path makes every later number a measurement of something else (Case AY).
- The deploy box compresses the release procedure; its own gates are in the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises".

## 3. Repository rules `[RULE]`

### 3.1 Gates and staged repeats

| # | Rule | Source |
|---|---|---|
| 1 | Gates are judged against the WORST baseline run, not the best or the mean | Metrics guide; BU Bugfix agent, Phase 2 |
| 2 | The gate list: target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents | The same |
| 3 | Staged repeats: run one baseline and one candidate first, same session, interleaved; read the first pass; if it shows no improvement or an obvious gate failure, stop and record a negative result; only after an audited improvement run the other 2 repeats of each (3 + 3); never start 3 + 3 automatically | BU Bugfix agent, Phase 2 (text; not machine-enforced here) |
| 4 | Read in order: target field, whole form (canonical accuracy, escaped HIGH-wrong), collateral against the spread of the baseline repeats | The same |
| 5 | Rerun the bug-report cases automatically with the matrix (`--bu-cases auto`, the default) and read that pass separately; no promoted case may get worse on its confirmed fields | The same; matrix runner argparse |
| 6 | Before "PASS", list every document whose target field got worse, even when the aggregate improved (Case AG) | The same |
| 7 | Use the dataset version the plan names, not "latest"; a draft is never gate evidence | The same; release agent |
| 8 | Stop iterating when accuracy exceeds 95 percent or three different approaches in a row each gain under 2 points | Metrics guide |
| 9 | Canonical accuracy is the decision metric; exact, normalized and fuzzy are diagnostics; missing ground truth is unavailable, never zero | Metrics guide |
| 10 | Five documents per form is directional only | Metrics guide; experiments guide |

### 3.2 Evidence of which model ran

| # | Rule | Source |
|---|---|---|
| 11 | The eKYC matrix refuses to start without `--expected-model` and `--model-verification` (`cloudwatch` or `asserted`); `--expected-effort` is optional and recorded | `ekyc_matrix.py` argparse |
| 12 | The model check returns MODEL_CONFIRMED only when events exist and every event names the expected model; MIXED when the expected model and others appear; OTHER_MODEL when the expected model never appears; NO_EVENTS when nothing was logged; exit code 0 only for MODEL_CONFIRMED | `ekyc_checks.py`; `ekyc_model_check.py` |
| 13 | A deployed configuration version does not prove which model served a run | Docstring of the snapshot script |
| 14 | A condition is BLOCKED, never scored as zero, when a document is incomplete, a lane has logical errors, identity hashes drift, the provider strips images or the response is truncated | Experiments guide |
| 15 | Experiments run in the evaluation repositories and are tracked in MLflow with ticket, role and project tags; never inside the service repository | Experiments guide |

### 3.3 Comparing runs: the execution contract and verdict words

| # | Rule | Source |
|---|---|---|
| 16 | The matrix runner records an `execution_contract` with four keys: `parallel` (default true), `document_concurrency` (default 1), `request_timeout_s` (default 120.0), `max_retries` (default 3) | Matrix runner |
| 17 | The guides list a wider contract of eight items (parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort); a missing value in the baseline makes latency "not comparable" in words | Experiments and metrics guides |
| 18 | The comparison code checks six items per pair: form, dataset release, evaluation hash, document-set hash, field-policy hash, execution-contract hash. A missing or empty item gives UNAVAILABLE, a different item gives FAIL, all equal gives PASS. A seventh entry, `identity_scope`, is derived (PASS only if form and dataset release both pass) | `comparability.py` |
| 19 | Final status: any UNAVAILABLE gives UNAVAILABLE (missing wins); else any FAIL gives NOT_COMPARABLE; else PASS | The same |
| 20 | Concurrency above one in the harness is load evidence, not a baseline | Experiments guide |
| 21 | The pairing analysis counts four cells (both correct, primary only correct, validator only correct, both wrong) and derives rescue rates, shared-error Jaccard and phi; it refuses evidence that is not comparable | `paired_analysis.py` |

### 3.4 Decisions, approvals, deploy and rollback

| # | Rule | Source |
|---|---|---|
| 22 | Consumer- or BU-facing decisions (an accepted regression, an output type) are asked of the user and recorded; if the user is unavailable, take the safer default, record it as a default and list it as an open item | Shared instructions |
| 23 | Ask before push, pull request, database write, deploy, delete, Jira comment or status change, email, scheduler load | Shared instructions |
| 24 | A smoke, one document or a local run is not DEV, UAT or production approval | Shared instructions |
| 25 | Frozen datasets and snapshots are immutable; a new case goes to the bug-reported cases | Shared instructions |
| 26 | Release order for a combined change: code, then profile, then feature configs; the pre-push backup is pinned once (a second backup would capture a half-pushed state); the push and the restore are run by the user in their own terminal; a restore needs a dry run first | Release agent, G5 and G6 |
| 27 | Rollback triggers (any): verification failed, a regression against the baseline on a confirmed field, a new error pattern, failed jobs. Config: the user runs the restore of the pinned backup; code: redeploy the previous image, then re-verify config compatibility; the choice is the user's | Release agent, G6 |
| 28 | Post-deploy check: same documents with label `post`; PASS when the production-versus-UAT disagreement is within the UAT repeat noise plus a stated margin and no confirmed field moves from stable-correct to wrong; a confirmed-field flip is re-sent twice before any rollback talk | Release agent, G6 |
| 29 | The evaluation repository's config mirror must equal the service profiles byte for byte after every merge; after a model change update the policy sidecar hash and the test expectations; rerun all suites | Shared instructions; `sync_project_config.py` |
| 30 | Reporting words: counts, run ids and dates; no "model drift", "flaky", "proven", "verified" or "no regression" without proof | Release and deployment guide |

### 3.5 eKYC gates

| # | Rule | Source |
|---|---|---|
| 31 | The eKYC bug-fix profile carries its own gates (accuracy delta at least -1 point; category-level deltas at least -2 points; 0 failed documents; retries at most 5 percent; p95 at most +25 percent of a recorded baseline; 3 repeats; compare with the worst baseline repeat). The metrics guide calls them a proposed baseline until a human tunes them | eKYC project note `[RECORDED]`; metrics guide |

## 4. What the repository does not define `[RULE]` gaps

| Missing | Consequence | Who must decide |
|---|---|---|
| The definition of "retry rate" (per call or per document) | The 5 percent gate can be passed or failed by definition | The plan author writes it into the plan |
| Any cost gate or price per document | Cost cannot fail a gate; it is an owner decision | The owner; record the price used and its date |
| Any stability gate (flipping cells between repeats) | The "regressions within baseline noise" gate is the only guard | The plan author; report the flip count |
| A rule for a failed primary segment (no equivalent was found of the guard that protects Lane A from a failed Lane B crop) | A silent fallback can look like a model failure (Case CQ) | Assert a primary field count in the run |
| Production latency percentiles | Harness numbers cannot be called production | DevOps monitoring; say "harness only" |
| The remaining four items of the eight-item contract in the runner | Provider route, image detail, temperature and effort may differ between runs without a NOT_COMPARABLE; whether the pipeline identity hash covers them was not confirmed | Record them in the plan; check by hand |

## 5. Series guidance `[GUIDANCE]`

| # | Guidance | Why |
|---|---|---|
| G1 | Name the role and the key chain before you change a model (Appendix D); a change to the wrong key moves nothing | The validator ignores `runtime`; Lane B reads its own bundle |
| G2 | Check the family and effort path of the new name before the first run: sent, ignored or not settable | Unknown names take the default path silently (Case AY, Case CP) |
| G3 | Climb the ladder from the cheap rung: validator-only screening, offline pairing, then full arms | A weak candidate should die early (Case CR) |
| G4 | Use at least 3 repeats and a per-cell majority to compare models; report the cells that flip | Stability gaps are larger than most accuracy gaps (Case CN) |
| G5 | Score blank-field behaviour on its own line | A model that fills defaults creates false LOW (Case CO) |
| G6 | Assert a minimum primary field count per document and block the arm below it | A silent fallback hides a failed primary (Case CQ) |
| G7 | Run baseline and candidate interleaved in the same time window; do not edit a profile while a run reads it | Provider speed varies by time of day |
| G8 | Judge a prompt wording on a repeated probe, not one run | Wordings of one hint gave very different results at temperature 0 |
| G9 | Write the gates, the p95 method, the retry-rate definition and the rollback in the plan before the run | The gate text leaves definitions open |
| G10 | Record price, price date, tokens per call and calls per document with every run | Cost is the least measured axis |
| G11 | Gate on escaped HIGH-wrong, not on LOW alone | A third read lowered LOW and raised escaped HIGH-wrong (Case CV) |
| G12 | Set effort by measured accuracy at low first; try medium only if low fails | Medium was no better and slower on one fix (Case CW) |
| G13 | Keep harness concurrency at the owner's cap and label any load arm separately | Concurrency above the cap hung a profile once (Case CS) |
| G14 | After any routing or prefix change, re-check every role, not only the one you meant (box drawing, classification) | A prefix update can switch off an unrelated role (Case CI) |
| G15 | After a model swap test list separators, widths and zero-value wording | The swap moved output conventions (Case T) |
| G16 | A documented exception is a decision with a name, a date and the evidence | An accepted p95 gap needs a record (Case CY) |

## 6. Recorded project decisions `[RECORDED]`

These are what the JP project decided on its own evidence. They are not rules for another project and may be superseded.

| Decision | Evidence class | Source |
|---|---|---|
| Use effort `low` when validator-only accuracy at low is at least 96 percent; otherwise ask the owner | A study result (97.5 percent at low, 97.6 at medium for one class) | Project knowledge file |
| Keep reasoning effort at `low` for the primary; medium was tried and discarded | Owner rule | Form knowledge page |
| Validator-only and matrix runs use document concurrency 3 only | Owner rule after a hang at 6 | Project note |
| The primary-field-count check used a threshold of at least 20 fields | One experiment | Project note |
| A third read on disagreeing cells was modelled and not adopted | Offline model | Case handoff |
| p95 +32 percent in one arm was accepted for fixed targets | Owner acceptance | Form knowledge page |

## 7. Demo choices `[DEMO]`

The demo (page 9, [[Appendix H: Demo Repo Location and Mapping to Production]]) mirrors the repository rules above and adds choices the repository does not make. Every number there is SIMULATION or ILLUSTRATIVE.

| Demo choice | Value in the demo | Repository status |
|---|---|---|
| Cost gate | A candidate may raise cost per document by at most 30 percent | None in the repository; an owner would set it |
| Minimum repeats | 3 per arm | Matches the 3 + 3 rule after the first pass |
| Retry rate definition | Retries divided by calls | Not defined in the repository |
| Failed document definition | A document with at least one call that ended in error (truncated or out of retries) | Not defined in the repository |
| Accuracy epsilon | 0 | A demo simplification |
| Seeds | Fixed baseline and candidate start seeds | Demo only; with other seeds a clean candidate can read as within noise |
| Target recall | Not modelled | It is a repository gate |
| Verdict words of the A/A check | PASS, FAIL, INCONCLUSIVE | INCONCLUSIVE is a demo word; the repository words for comparison are PASS, NOT_COMPARABLE, UNAVAILABLE |
| Models and routing prefixes | Invented models M1 to M6 and synthetic prefixes | The routing RULE mirrors the service; the names do not exist |

A demo PASS is not an approval, and a demo gate value is not a recommendation for production.

## 8. Quick decision table `[GUIDANCE]` over `[RULE]`

| Situation | Do this |
|---|---|
| A model name is new to the service | Run the routing rule on the name; read the unit test; probe effort; only then plan the arm |
| First pass shows no gain | Record a negative result; do not run the other repeats |
| First pass improves | Audit the raw outputs, list per-document flips, then run the 2 extra repeats of each |
| One gate fails | Next lever, or a written trade-off accepted by the owner; never a quiet ship |
| Two runs differ in concurrency, timeout or retries | Say NOT_COMPARABLE for latency; compare accuracy only if the other identity items match |
| A contract item is missing | Say UNAVAILABLE; fill the item or do not compare |
| An arm shows few primary fields | Block the arm; look for a failed primary before you judge the model |
| The eKYC arm's model is unverified | Force fresh containers; run the model check; count the arm only on MODEL_CONFIRMED |
| Verification fails after deploy | Rollback triggers apply; the user restores the pinned backup; the choice is the user's |
| A consumer-facing choice appears | Ask the user and record the decision |

## Key points

1. Gates are judged against the worst baseline run, and repeats are staged: 1 + 1 first, 3 + 3 only after an audited improvement.
2. Prove the served model before a number counts; a deployed config version is a permit, not evidence.
3. The code says UNAVAILABLE for a missing identity item and NOT_COMPARABLE for a different one, and missing wins.
4. The repository defines no cost gate, no stability gate and no retry-rate definition: write them in the plan.
5. Rollback is a config restore by the user through the release procedure, with a pinned backup and a dry run.

---

Back to [[Home]] | Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix A: Templates]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Model Decision and Gate Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the model selection demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number and every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every model, accuracy, price and latency in the demo is invented (SIMULATION; prices and costs ILLUSTRATIVE); the lesson is the shape of each answer and the exit code, not the numbers. Do not give the answer before the user has tried. If a user's output differs, check the Python version (another minor version can change the random streams), whether a tool was edited, and run `python3 -B tools/capture_expected.py --check`. Never let the user turn a demo number into a statement about a real model.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `model_selection_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 80 minutes for all five exercises, 10 to 20 minutes each.

Work in the `model_selection_demo/` folder. The tools call no model and write nothing. Do not edit the tools; to change a number, copy the folder to a scratch location first.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). To see an exit code, run `echo $?` right after a command; it is half of every answer here. All numbers are SIMULATION. The method is pages 4 to 7, the demo is page 9, the options are in [[Appendix C: Command Reference]].

## Exercise 1: one model name, two routing tables

**Goal.** Practice page 4: the family is decided by the name prefix, an unknown name silently takes the default family, and a config test turns that into an exit code.

**Steps.**

1. See what the call sends under the current table and under the stale table:

```
python3 -B tools/run_demo.py route --model rz-m5 --effort low
python3 -B tools/run_demo.py route --model rz-m5 --effort low --stale
```

   - a. For the current table: which family, which call style, what is sent, what is not sent and which budget applies?
   - b. For the stale table: the same five questions. Did anything raise an error, and what is the exit code?

2. Run the config test on both tables:

```
python3 -B tools/run_demo.py audit
python3 -B tools/run_demo.py audit --stale
```

   - c. Which row is wrong, what does the check column say, what is the last line and what is the exit code of each command?

3. Three more names:

```
python3 -B tools/run_demo.py route --model SX-M6 --effort low
python3 -B tools/run_demo.py route --model gx-m1
python3 -B tools/run_demo.py route --model rz-m5 --effort extreme
```

   - d. Which family does each get? For the first, why is effort not sent although `--effort low` was given, and what happens to the capital letters? For the second, what is sent and what is not?
   - e. What does the third command print and what is its exit code?

## Exercise 2: count the calls, then price them

**Goal.** Practice page 6: calls per document come from the profile, cost comes from calls times tokens, and the slowest path sets the latency. A cheaper bill can hide a missing call.

**Steps.**

1. Count by hand first, then run:

```
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1
```

   - a. How many calls per document and per role? What is the cost per document and per 1000 documents (ILLUSTRATIVE)? What are the overlapped and the serial latency, mean and p95?

2. Make both validators cheap and the box model cheap, then move the box model into the reasoning family:

```
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M1
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M5:low
```

   - b. How much does the cost fall in the first command, and how much does the overlapped mean latency change? Why so little?
   - c. In the second command how many box calls remain, what is the call total and what does the note say? Is the drop in cost a saving?

3. A scan reviewed in two halves, and the limiter:

```
python3 -B tools/run_demo.py calc --form form_s --primary M3:low --validator M1 --bbox M1
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1 --rpm 600
```

   - d. For `form_s`: how many calls per role, and why are there 2 box calls?
   - e. With `--rpm 600`: what changes and what does not?

4. The stale table in a profile:

```
python3 -B tools/run_demo.py calc --form form_x --primary M5:low --validator M3:low --bbox M1 --stale
```

   - f. Which effort is sent to the primary? Compare the primary's cost per call and latency per call with an M3:low call, and the cost per document with the 0.11476 of step 1.

## Exercise 3: screen, pair and apply the gates

**Goal.** Practice page 5, rungs 1 to 3: screening ranks stability and blank-box habits as well as accuracy; pairing predicts the confidence effect; the gates compare against the worst baseline run.

**Steps.**

1. Screen the validators and the effort of the newest model:

```
python3 -B tools/run_demo.py screen --repeats-for M4=2
python3 -B tools/run_demo.py screen --effort M5
```

   - a. Which spec has the highest accuracy, and what are its handwriting and blank-box accuracies? Which spec is the most unstable and which the most stable (the `Inconsistent` column)? Why does M4 have 2 repeats, and what are its mean latency and cost per 1000 documents?
   - b. In the effort screen: what is the accuracy at low, medium and high, what does the rule line say, and what does the row with no effort sent show?

2. Pair offline and check the prediction:

```
python3 -B tools/run_demo.py pair --check
```

   - c. Which validator has the lowest LOW rate, and why is it not the one to choose? Give the escaped HIGH-wrong, the `Both wrong` count, Jaccard and phi.
   - d. Which validator rescues the most primary errors? Is every prediction inside the full-arm band, and which has the largest difference?

3. Apply the gates:

```
python3 -B tools/run_demo.py select
python3 -B tools/run_demo.py select --candidates M3:low
python3 -B tools/run_demo.py decision --candidates M3:low
```

   - e. Which candidates pass all gates, which fail and on which gates? Which candidates are dominated and by whom? Which failing candidate is on the Pareto front?
   - f. What are the exit codes of the last two commands and what does the decision record say?

## Exercise 4: noise, A/A and the four verdicts

**Goal.** Practice page 5: measure what no change looks like, then predict PASS, FAIL or INCONCLUSIVE and the exit code before you run.

**Steps.**

1. The same arm several times:

```
python3 -B tools/run_demo.py ab --noise
python3 -B tools/run_demo.py ab --noise --repeats 5
```

   - a. What is the LOW rate range over 3 repeats and over 5? Why does the range widen? How many validator readings change between repeats in each?

2. Predict the verdict and the exit code, then run each:

```
python3 -B tools/run_demo.py ab
python3 -B tools/run_demo.py ab --candidate M5:low
python3 -B tools/run_demo.py ab --candidate M3:low
python3 -B tools/run_demo.py ab --candidate M5:low --repeats 1
python3 -B tools/run_demo.py ab --candidate M4:low --target latency_p95
python3 -B tools/run_demo.py ab --candidate M9
```

   - b. `ab` against itself: verdict, exit code, how many gates pass and what the warning says.
   - c. M5:low: verdict, exit code, the candidate LOW rate against the baseline band, and the escaped HIGH-wrong.
   - d. M3:low: verdict, exit code, which gates fail and their values against their limits. Why does a LOW rate of 0.75 percent not rescue it?
   - e. M5:low with 1 repeat: verdict, exit code, and what happens to the accuracy gate. What does the note recommend?
   - f. M4:low with the latency target: verdict, exit code, and which two gates fail.
   - g. M9: what is printed and what is the exit code?

## Exercise 5: contract, p95 and the silent failures

**Goal.** Practice pages 4 and 7: a verdict before any delta, p95 as a rank, concurrency as load, and the check that catches each silent failure.

**Steps.**

1. Predict the verdict and exit code of each scenario, then run:

```
python3 -B tools/run_demo.py contract --scenario concurrency
python3 -B tools/run_demo.py contract --scenario timeout
python3 -B tools/run_demo.py contract --scenario missing_baseline_contract
python3 -B tools/run_demo.py contract --scenario missing_and_mismatch
python3 -B tools/run_demo.py contract --scenario blind_spot
```

   - a. For each: the verdict, the item that decided it, the exit code and the latency line. Which verdict wins when an item is missing and another differs? What does the blind spot show?

2. p95 as a rank, and concurrency:

```
python3 -B tools/run_demo.py p95 --ranks
python3 -B tools/run_demo.py p95 --sweep
python3 -B tools/run_demo.py p95 --sweep --calls 6
python3 -B tools/run_demo.py p95 --limits
```

   - b. Which value is the p95 for n = 5, 20 and 40? 
   - c. In the sweep with 13 calls: the document p95 with 1 and with 16 documents in flight, and what the call latency was. Repeat for 6 calls.
   - d. In `--limits`: which setting changes nothing, and which single change moves the wait from one limit to the other?

3. Break the pipeline five ways:

```
python3 -B tools/run_demo.py failures primary_outage
python3 -B tools/run_demo.py failures truncation
python3 -B tools/run_demo.py failures retry
python3 -B tools/run_demo.py failures stale_cache
python3 -B tools/run_demo.py failures bbox_skip
```

   - e. `primary_outage`: how many documents are affected, what happens to accuracy and LOW rate in the first table, how many documents are reported failed, which check sees it and what is the exit code?
   - f. `truncation`: with the unscaled budget of 8000, how many calls of M4:high are truncated, and what happens to the LOW rate, validator accuracy and failed documents of an arm that uses it?
   - g. `retry`: for `timeout x3` and for `bad request`, the attempts, retries and final result. What is the worst case for one call that times out every time, and what does the harness timeout mean for a call of 200 s?
   - h. `stale_cache`: the four verdicts with their event counts. What do the two arms with a LOW rate near 11 percent show?
   - i. `bbox_skip`: how many box calls and calls per document under each table, and why is the second line not good news?

## Answer key (SIMULATION)

All values were produced by running the commands on 2026-11-27 with Python 3.12.4 and the default seeds. They are invented. Cost values are ILLUSTRATIVE.

### Exercise 1 (SIMULATION)

- a. Family `reasoning`, call style `create_json_schema_strict`. Sent: `reasoning_effort=low`, `max_completion_tokens=8000`, `response_format=json_schema(strict)`. Not sent: `temperature`. Effort sent `low`, budget 8000. The prefix table lists `rx-small, rx-tiny, rx., rx-chat, rz, ro1, ro3`.
- b. Family `default`, call style `parse`. Sent: `temperature=0.0`, `response_format=typed parse`. Not sent: `reasoning_effort`, `max_completion_tokens`. Effort sent none, budget "n/a (no completion budget for this family)". Nothing raised; exit 0. The stale table lacks `rz`.
- c. `audit` exits 0 with "every reasoning-capable model routes to the reasoning family". `audit --stale` exits 1: the row `M5  rz-m5  default  WRONG: expected reasoning`, last line "1 model(s) route to the wrong family".
- d. `SX-M6` routes to `default` (the id is lower-cased, then the first matching prefix; none matches), so effort is not sent although it was given: `effort sent: none`. `gx-m1` routes to `jsonmode`, call style `create_json_object_with_hint`, sent `temperature=0.0` and `response_format=json_object + schema text hint`, not sent `reasoning_effort` and `max_completion_tokens`.
- e. `error: reasoning_effort must be one of ('low', 'medium', 'high'), got: 'extreme'` and exit 2 (bad usage).

### Exercise 2 (SIMULATION)

- a. 13 calls: primary 1, secondary 5, validator 1, secondary validator 5, box 1 (the formula line prints it). Cost per document 0.11476, per 1000 documents 114.76. Overlapped latency mean 19.4 s, p95 25.2 s; serial mean 37.1 s, p95 45.0 s. Expected attempts per document 13.10; one process at 60 requests per minute gives 4.58 documents per minute.
- b. Cost 0.05941 per document (59.41 per 1000), about half. The overlapped mean latency moves from 19.4 s to 18.7 s (p95 25.2 s to 24.1 s): the slowest path is the primary lane (M3:low, 14.0 s for a whole page and 7.7 s per crop), and the validators overlap it, so a cheaper validator saves money, not wall time.
- c. 0 box calls, 12 calls in total. The note: "bbox: bbox model is in the reasoning family: detection is SKIPPED silently, no review images". Cost 0.05912. It is not a saving: the call that vanished was the one that draws the boxes.
- d. `form_s`: primary 6, validator 6, box 2 = 14 calls (no second lane). There are 2 box calls because the scan is reviewed in two halves. Cost 0.04993 per document (with M1 validator and box).
- e. The limiter ceiling goes from 4.58 to 45.82 documents per minute. The cost (0.11476), the calls (13) and the latency (mean 19.4 s) do not change: the rate limit is a throughput ceiling, not a per-document speed.
- f. No effort is sent: the notes say "effort 'low' is NOT sent: M5 routes to the default family". The primary costs 0.03068 per call at 22.0 s, against 0.01692 and 14.0 s for M3:low; the cost per document is 0.19276 against 0.11476, and the mean latency 28.9 s against 19.4 s.

### Exercise 3 (SIMULATION)

- a. `M5:low`: accuracy 97.0 percent, handwriting 94.0 percent, blank box 97.5 percent. Most unstable: `M2:low` with 147 of 800 cells changed (blank box 70.8 percent); most stable: `M5:low` with 8 of 800 (`M3:low` has 9). M4 was given 2 repeats because it is the expensive one (`--repeats-for M4=2`): mean latency 42.2 s (p95 70.4 s) and 153.90 per 1000 documents.
- b. Low 97.0, medium 97.1, high 97.2 percent, at 12.2, 17.6 and 30.2 s mean and 17.68, 28.73 and 57.98 per 1000 documents. The rule line: "(ILLUSTRATIVE threshold 96.0%): accuracy at low 97.0% -> use low". The `NOT SENT` row: 94.3 percent at 21.7 s and 30.68 per 1000, which is the stale-table behaviour.
- c. `M3:low`: LOW rate 0.8 percent, but escaped HIGH-wrong 67 cells (2.79 percent), `Both wrong` 68, Jaccard 0.78, phi 0.87. The same model reads twice and shares its errors, so the readers agree on wrong values and the confidence step cannot see them.
- d. `M5:low` rescues 94 percent of the primary errors (73 validator-only cells, 5 shared errors). Every prediction is "within the full-arm band"; the largest difference is `M2:low` at +0.96 points.
- e. Pass all gates: `M1` and `M5:low` (both on the Pareto front). `M2:low` fails `high_precision_not_lower` and `escaped_high_wrong_not_higher` and is dominated by `M1`. `M3:low` fails the same two gates and is on the front. `M4:low` fails `p95_increase` (65.2 s against 26.1 s) and `cost_per_doc` (DEMO CHOICE) and is dominated by `M3:low` and `M5:low`. The baseline is `M6`.
- f. Both exit 1. `select --candidates M3:low`: "Passing all gates: none". The decision record: "Change: none recommended: no candidate passes all gates", then "Next: pick another lever, or ask the owner to accept a named trade-off in writing".

### Exercise 4 (SIMULATION)

- a. Over 3 repeats LOW is 10.88, 11.38 and 10.88 percent (range 10.88 to 11.38); over 5 repeats 10.50 to 12.12 percent. The range of a sample widens as more repeats are drawn, which is why a noise band needs enough repeats and why three is the minimum for a verdict. Validator readings that changed between repeats: 35 of 800 (4.4 percent) over 3 and 57 of 800 (7.1 percent) over 5; primary 6 of 800 and 12 of 800.
- b. `INCONCLUSIVE`, exit 3. All ten gates pass; the target is within the baseline band (candidate pooled LOW 11.00 percent against the band 10.88 to 11.38). The warning: "candidate equals baseline: this is an A/A check, a change that is not a change must not PASS".
- c. `PASS`, exit 0. LOW 5.88 percent pooled (band 5.50 to 6.25) against the baseline band 10.88 to 11.38; escaped HIGH-wrong 0.12 percent. All gates pass. A PASS is not approval.
- d. `FAIL`, exit 1. `high_precision_not_lower` 97.23 percent against at least 99.44, and `escaped_high_wrong_not_higher` 2.75 percent against at most 0.50. The LOW rate (0.75 percent) improves, but the readers share errors and the confidence step cannot see wrong values: "choose another lever, or the owner accepts the trade-off in writing".
- e. `INCONCLUSIVE`, exit 3. With one repeat per side the noise is unknown, so neither PASS nor FAIL is possible. The accuracy gate shows FAIL (96.88 percent against at least 97.00, one baseline run), but one repeat cannot separate it from noise. The note: "CONTINUE with care: ... check it in the 3 + 3 run".
- f. `FAIL`, exit 1. `p95_increase` (65.2 s against at most 26.1 s) and `cost_per_doc` (0.1708 against at most 0.0515, DEMO CHOICE) fail; the validator accuracy is higher (95.0 percent) and the LOW rate lower, but "a worse target is a failure".
- g. `error: "unknown model 'M9'; choose one of ['M1', 'M2', 'M3', 'M4', 'M5', 'M6']"` and exit 2.

### Exercise 5 (SIMULATION)

- a. `concurrency` (candidate at 3, baseline at 1): `NOT_COMPARABLE`, item `execution_contract_hash`, "contracts differ on: document_concurrency", exit 1, latency not comparable. `timeout` (120 s against 300 s): `NOT_COMPARABLE`, `execution_contract_hash`, "contracts differ on: request_timeout_s", exit 1. `missing_baseline_contract`: `UNAVAILABLE`, `execution_contract_hash` unavailable, exit 3, "a contract value is missing: the docs rule; the code verdict is UNAVAILABLE". `missing_and_mismatch`: `UNAVAILABLE` (it wins over the dataset-release mismatch), mismatches "dataset_release mismatch, execution_contract_hash unavailable", exit 3. `blind_spot`: `PASS`, exit 0, "latency: comparable", although the reasoning effort is low on one side and medium on the other: the four recorded keys are identical, so the contract hash does not see it (another identity hash may cover it; not confirmed).
- b. n = 5: rank 5, the maximum. n = 20: rank 19, the 2nd largest. n = 40: rank 38, the 3rd largest. With 5 to 20 documents one slow document sets p95.
- c. With 13 calls: p95 23.0 s with 1 document in flight and 254.9 s with 16; the call latency stays at a mean of 6 s, so the rise is queueing on the per-process slots (semaphore wait 0.00 s to 58.50 s). Documents per minute 2.61 to 3.77. With `--calls 6`: p95 15.2 s to 125.6 s; documents per minute 3.93 to 7.64.
- d. Raising only the rate limit to 600 (5 slots) changes nothing for p95: 378.4 s as at the defaults, where the semaphore wait (80.56 s) dominates the limiter wait (9.19 s). Raising only the slots to 10 gives p95 256.7 s and moves the wait to the limiter (48.31 s against 8.02 s). Both together give 190.9 s.
- e. 16 of 40 documents. In the first table (the provider strips images) accuracy falls from 97.0 to 63.9 percent and LOW rises from 9.1 to 39.8 percent; documents reported failed: 0 in both arms; the error list is empty. The check is the count of non-empty primary fields per document: 16 documents below the demo minimum of 14, status `BLOCKED`, exit 1. In the second table (a proxy guard with a second lane keeping 6 fields) accuracy is 75.9 percent and LOW 28.2 percent, also `BLOCKED`.
- f. 382 of 400 calls truncated. An arm with validator M4:high and that budget has LOW 77.9 percent (5.8 with the real budgets), validator accuracy 22.9 percent (96.1) and 36 failed documents (0). A truncated call raises and is not retried. (The table's `Retries` column counts transient retries and is not 0, although the note under the table says it stays 0.)
- g. `timeout x3`: 3 attempts, 2 retries, final `timeout`. `bad request`: 1 attempt, 0 retries, final `bad_request`, propagated at once. Worst case for one call that times out every time: 906 s (3 x 300 s read timeout and 6 s of backoff, plus up to 2 s of jitter). The harness timeout is 120 s, so a call of 200 s works in the service and fails in the harness. Backoff by failed attempt: 2, 4, 8, 16, 32, 60 s.
- h. `NO_EVENTS` (0 events), `OTHER_MODEL` (30 events, M6=30; 6 warm containers, deploy ignored), `MIXED` (30 events, M5=10, M6=20; 4 warm and 2 cold containers) and `MODEL_CONFIRMED` (30 events, M5=30; after forced cold starts). The baseline arm (11.50, 11.00, 11.50 percent) and the "candidate" arm that really served M6 (10.75, 11.25, 11.62 percent) differ only by noise; the arm that really served M5 has 6.38, 6.00, 6.12 percent. Only `MODEL_CONFIRMED` lets an arm count.
- i. Stale table: 1 box call, 13 calls per document, family `default`, note "effort 'low' is NOT sent". Current table: 0 box calls, 12 calls, family `reasoning`, note "detection is SKIPPED silently, no review images". Adding the missing prefix fixes the effort of M5 and, when M5 is also the box model, removes the review images: fixing one failure created another.

---

Related: [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[9. Live Demo: The Model Selection Demo Repo]] | [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]]

Navigation: Previous: [[Appendix E: Model Decision and Gate Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake in choosing or changing a model, and to diagnose a problem they describe ("my arm shows no difference", "the effort did nothing", "the p95 doubled", "the validator did not change"). Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket ids, job ids or values), from reading the service code (routing, effort, retry, limiter, configuration chains), the evaluation and workbench code (matrix runner, comparability, pairing), the repository guides, the BU Bugfix and release agent files, and from the demo's silent-failure scenarios (page 9). A row that rests on a statement we did not verify says so. Marks: Case letters refer to [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]; "demo" means the synthetic demo, where every value is SIMULATION; "recorded" means a figure copied from a project note. Models are written as class labels; real names are only in [[Appendix D: Model Role and Setting Catalogue]]. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs when you use these rows in a ticket or a message.

---

## Choosing a model

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing a model from a public headline score | Our forms, handwriting and scans differ; no frozen reference | Screen on frozen documents scored with the canonical comparator (page 5) |
| Judging one model for every role | A role has habits that overall accuracy hides: filling blanks, format drift, drawing boxes | Judge per role and test the role's habits (page 2) |
| Reaching for a model change as the first lever | A model moves everything at once; a cheaper lever may fix it | Follow the lever order: hint, postprocess, crop, second lane, then model |
| Reading accuracy alone | The accurate candidates can also be slow, retry a lot or flip many cells (Case CN) | Put accuracy, stability, latency and cost in one scorecard (Appendix A) |
| Picking the validator by price per token | The validator makes as many calls as the lane it checks, and a cheap one can be unstable or slow | Measure accuracy, flips, retries and time; estimate calls per document (page 6) |
| Ignoring blank-field behaviour | A model that writes a default into a blank box creates false LOW (Case CO) | Score blank fields on their own line before the headline number |
| Assuming a premium class is better | The premium class in the recorded study had many retries and was slow; an eKYC arm of a newer class at default effort failed the gates (Cases CN, CP) | Measure on your forms; accept no price signal as a quality signal |
| Assuming a stronger validator removes review | Two readers can agree on a wrong value; escaped HIGH-wrong remains | Gate on escaped HIGH-wrong and keep human review (page 10) |
| Concluding from a gap of a point or two on a small set | One document can move several points; repeats of one setup differ cell by cell | Repeat, take a per-cell majority, compare with the noise band |
| Quoting a recorded result as a model ranking | Every result is on these forms, this data, at that time | Say "on these forms, at that time"; re-measure for yours |

## Settings and configuration

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Editing `runtime.model` to change the validator | The validator does not read the profile `runtime` block; only the primary moves | Edit the confidence feature config or the profile's confidence feature block (Appendix D) |
| Changing the git copy and calling it deployed | The deployed copy in the configuration tables is what runs | Change both copies; read back the deployed items |
| Pushing the profile without the feature-config items | The validator model may live in the feature-config item (recorded) | Push both tables; test one real job per form |
| Changing the primary but not the second lane | Lane B reads only its own bundle's `runtime` block | Change the Lane B profile as well, or say that it keeps the old model |
| Copying a profile wholesale | A production-only key (for example `reasoning_effort`) can be dropped (recorded) | Diff the item keys before you push |
| Expecting the remote overlay to override a profile | It is only the last fallback after the profile and feature configs | Set the value where the chain reads it first (Appendix D) |
| Writing a malformed model id | Client creation failed inside a handler and the classifier answered with the fallback class in about 0.3 s and an empty name (Case CT) | Validate model ids in a config test; treat "fast and empty" as a symptom |
| Trusting a note that names the "current" model | The knowledge file still presented older roles after the swap (Case T) | Re-read the profiles and feature configs; date every "current" |
| Believing classification rejects reasoning models because a docstring says so | The service only logs a notice and passes the effort; the default profile uses a reasoning-family model | Read `service.py`, not the config docstring |
| Setting a bbox model whose name routes to the reasoning family | The detection is not started: no boxes, no review image, no error (Case CI) | Keep the bbox model on the `gemini` path or accept no review images on purpose |
| Forgetting the other roles after a routing change | A prefix update can switch off an unrelated role (Case CI) | Re-check every role that uses the routing rule |
| Not re-syncing the config mirror and the test expectations after a model change | The evaluation mirror must equal the service profiles; counts and validator expectations in tests drift | Sync after the merge, update the sidecar hash and expectations, rerun all suites |

## Calling a model: effort, budget, retries

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "effort low" for a name the service does not route as reasoning | The default path runs: no effort sent, temperature sent, the provider's default depth; results labelled "low" were really "default" (Case AY) | Run the routing rule on the name; read the call event; probe reasoning tokens |
| Expecting an effort on the `gemini` path | The service never sends it there; some models think by default and others do not | Treat effort as not settable; measure the model as it is |
| Expecting the profile temperature to reach a reasoning model | The reasoning path omits temperature | Do not tune temperature for those models |
| Ignoring that hidden reasoning shares the completion budget | A truncated answer raises an error, is not retried and leaves an empty segment (Case Y) | Check for `length` finishes in a small run; count missing outputs |
| Raising effort to fix a wording or format problem | Medium was no better than low and about 24 percent slower on one fix (Case CW) | Fix the wording or the rule; judge it on repeats |
| Reading `LLM_MAX_RETRIES=3` as three retries | It is three total attempts: at most two retries | Count 3 attempts per failed call in latency and cost bounds |
| Expecting every error to be retried | Only rate-limit, timeout, connection and 5xx errors are; 400, 401, 422 and truncation fail at once | Read the retry list before you explain a failure |
| Assuming the schema is enforced on the `gemini` path | It is a text hint unless the call asks for strict output; a mistake shows as a parse error or a wrong field | Check the output shape; use the strict option only where the code does |
| Assuming an image allowlist or image stripping protects you | The service has none; production sends images to a reasoning primary; `supports_vision()` is never called | Test image input with a direct call through the production path |

## Evidence and noise

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Comparing one run with one run | No noise band; a single run ranks noise (Case CN) | At least 3 repeats and a per-cell majority for a final comparison |
| Comparing against the best baseline run | The baseline's own spread is noise | Gates are judged against the worst baseline run |
| Starting 3 + 3 automatically | Expensive runs on a candidate that fails the first pass | Run 1 + 1 first; run the rest only after an audited improvement |
| Running baseline and candidate hours apart | Provider speed and answers vary by time of day | Interleave them in one window |
| Editing a profile while a run reads it | The run is contaminated | Stop, restart the run, then edit |
| Judging a wording on one run | Wordings gave very different results at temperature 0 (recorded) | Probe with repeats, for example 15 documents times 6 |
| Reading the aggregate and skipping the per-document list | A gain can hide a regression on a printed layout (Case AG) | List every document whose target field got worse before PASS |
| Passing on the reported document only | Other release documents got worse (Case B) | Full set plus the bug-case pass |
| Skipping the BU-case pass | A promoted case can regress | Keep `--bu-cases auto` and read that pass separately |
| Using a harness input that differs from production | An older runner rendered images about 1.33 times larger than production (Case AU) | Send the original bytes at the production page size |
| Trusting an arm because it shows no errors | A failed primary can be covered by the other lane with an empty error list (Case CQ) | Assert a minimum primary field count and block the arm |
| Scoring a blocked condition as zero | A zero is a measurement; a block is "not scored" | Report BLOCKED with the reason |
| Adopting a change because LOW went down | A third read halved the modelled LOW and raised escaped HIGH-wrong (Case CV) | Gate on escaped HIGH-wrong |
| Citing the validator-study scripts as repository tools | They were scratch files outside the repository | Cite the committed pairing analysis, the matrix runner and the check scripts; describe the method |

## Proving which model ran

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Treating a deployed config version as proof | Warm containers kept the old model; the arm differed only by noise (Case Q) | Read the model events in the arm's window; require MODEL_CONFIRMED |
| Not forcing fresh containers for an eKYC arm | The configuration is fetched only when the cached copy is empty | Force a cold start, then run the model check |
| Not recording the effort proof | An arm may run at a hidden default (Cases AY, CP) | Record the call event or the reasoning-token probe |
| Looking for the model in the JP API response | No model identity field was found in the result metadata of the code read; this is a statement about the code, not a live log | Read the call events (model, role, effort) |
| Believing the model proof of one arm holds for the next | A later arm can hit another container or another proxy route | Prove each arm |

## Cost

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Quoting a cost per document as a measurement | None is recorded; every figure is ILLUSTRATIVE or SIMULATION | Label the figure, state the formula and the assumptions |
| Treating the recorded price table as current | It is a snapshot with no date column and no price for several classes | Re-read the provider's list; record the price and its date with the run |
| Treating "no price recorded" as zero | The cheaper validator class has no recorded price at all | Write "not recorded" |
| Forgetting the speculative bbox call and the Lane B validator calls | The call count is understated | Use the formula of page 6 and count events |
| Forgetting retries in cost and time | Up to 2 extra attempts per failed call | Add the retry term; track the retry rate |
| Waiting for the workbench to show a cost metric | The publication check looks for one and warns; nothing in the repository produces it | Record tokens, price and calls per document yourself |

## Latency and the execution contract

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Quoting harness latency as production latency | The repository has no production percentiles; the harness runs over a shared proxy | Write "harness only" |
| Comparing p95 across different concurrency, timeout or retries | Queueing and the 120 s versus 300 s timeout change the number | Fill the execution-contract record first (Appendix A) |
| Reporting a p95 without n, method or window | With 20 documents p95 is the second-slowest; methods differ | Report n, nearest rank or other, and the window |
| Assuming the service defaults are the deployed values | The limiter and concurrency defaults were not confirmed in the deployment files | Say "default" unless you read the running service |
| Raising harness concurrency above the owner's cap | One focused-crop profile hung at 6 (recorded, Case CS) | Keep to 3 for validator-only and matrix runs; label any load arm separately |
| Saying "not comparable" for a missing contract value | The code says UNAVAILABLE for missing and NOT_COMPARABLE for different | Use the code's words; missing wins |
| Assuming the runner's four contract keys cover the eight documented items | Provider route, image detail, temperature and effort are not among the four | Record the other four by hand |
| Ignoring the limiter ceiling | At the default 60 calls per minute, a 17-call document gives about 3.5 documents per minute per process (derived) | Read the deployed limiter before capacity claims |

## Deploy, rollback and decisions

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing the rollback after the deploy | Nobody knows the old value or where it lives | Fill the rollback note before approval (Appendix A) |
| Taking a second backup after a half-push | It captures the half-pushed state | Pin the pre-push backup once |
| Running the push or the restore yourself | The release rules reserve them for the user in their own terminal | Ask the user; they run them; a restore needs a dry run |
| Deploying in the wrong order | Code, profile and feature configs can disagree | Code first, then profile, then feature configs |
| Shipping with a failed gate, quietly | An accepted regression is a decision with a name | Write the trade-off, its size, who accepted it and the date (Case CY) |
| Deciding a consumer-facing choice yourself | The choice is the user's | Ask, record the answer; if the user is unavailable, take the safer default and list it as open |
| Calling a smoke or a local arm approval | It is not DEV, UAT or production approval | Follow the release procedure |

## Reporting and privacy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "model drift", "flaky", "proven" or "no regression" without proof | Banned wording without evidence | Write counts, run ids and dates |
| Putting real model names into pages, tickets or messages that outlive the next config change | The name ages; the note becomes stale | Use classes; keep names in Appendix D with a date |
| Pasting document values, job ids or log lines into a record | Customer data leaves the machine | Field names, counts, hashes and labels only |
| Putting scratch scripts or value notes into the case's data folder | The folder holds the original and the one-row ground truth only | Use a scratch folder outside the repository |

## Key points

1. Most mistakes here are silent: the setting was not applied, the model did not run, the failure was swallowed or the numbers were measured in different conditions.
2. Check the key chain, the family path and the effort proof before the first run.
3. Compare with repeats, against the worst baseline run, in one window, with a per-document list.
4. Cost is not recorded and latency is harness only; label every figure accordingly.
5. Write the rollback before the deploy, and record every accepted trade-off with a name.

---

Back to [[Home]] | Related: [[1. Why Model Choice Becomes Guesswork]] | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Appendix E: Model Decision and Gate Rules]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the model selection demo lives, which demo tool mirrors which production code or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real models or services?" The answer is almost always no: the demo shows how a model change is reviewed (routing, call counts, screening, pairing, gates, noise, comparability, silent failures) on six invented models; nothing in it was measured on a real model or service (SIMULATION). The family rule, effort values, completion budgets, retry constants, timeouts, the four recorded contract keys, the six comparability items, the verdict order, the nearest-rank formula, the 2x2 pairing counts and the PH model verdicts are mirrored from real code and can be checked with `tools/check_parity.py`. Everything else (the models, accuracies, prices, token counts, latencies, failure rates, the cost gate, the definitions of retry rate and failed document) is invented or a demo choice. Never put a real model name, a real price, a document value or an identifier into the demo folder or into this series.

---

## Where it is

The demo is the folder `model_selection_demo/` inside the folder of this series (`notion/model-cost-latency-playbook/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except what you ask for: `tools/check_parity.py` reads (never writes) the service source under `OCR_AWS/vision-document-ocr-service/` and three folders of the evaluation repositories; it exits 2 when no checkout is found.

## What you need

- Python 3 (tested on 3.12.4). Only the standard library; no `pip install`, no network, no cloud login, no credentials, no model calls.
- A wide terminal (about 200 columns); several tables are wide.
- For the optional parity check: the workspace root with `OCR_AWS`, `ocr_eval_mlflow`, `ocr_eval_workbench` and `ocr_eval_projects`. The tool looks three levels above the demo folder, or at `--workspace ROOT`.

## Layout

| Path | What it holds | Lines at the time of writing |
|---|---|---|
| `README.md` | Quick start, the key moments with commands, design table, mapping and limits | 141 |
| `EXPECTED_OUTPUT.md` | Real captured output of 29 commands, with exit codes | 1065 |
| `gates.json` | The gate limits copied from the repository text (VERIFIED), the demo choices (cost gate, minimum repeats) and the seeds | 33 |
| `tools/run_demo.py` | The entry point: `catalogue`, `route`, `audit`, `calc`, `screen`, `pair`, `select`, `decision`, `ab`, `contract`, `p95`, `failures` | 398 |
| `tools/catalogue.py` | The six invented models, effort profiles, field classes, call kinds, form templates (`form_w` to `form_s`) | 226 |
| `tools/routing.py` | Family by prefix, effort and budgets, request parameters, retry and backoff, token bucket, semaphore, timeouts (virtual time) | 260 |
| `tools/simulate.py`, `tools/arms.py` | Synthetic cells with shared hardness and keyed noise; a full-pipeline arm with HIGH and LOW, calls, cost, latency, retries | 96, 171 |
| `tools/pipeline_calc.py` | Calls per document by role, cost, latency with overlap, limiter ceiling | 238 |
| `tools/screening.py`, `tools/pairing.py` | Validator-only and effort screening; offline pairing with the 2x2 counts and the prediction check | 129, 223 |
| `tools/selection.py`, `tools/ab_noise.py` | Gates against the worst baseline run, scorecard, Pareto; seeded repeats, noise band, A/A, verdicts | 200, 185 |
| `tools/contract.py`, `tools/p95.py` | Contract tagging and comparability verdicts; nearest rank and the queue simulation | 157, 107 |
| `tools/failures.py`, `tools/report.py`, `tools/common.py` | Six silent-failure scenarios; text tables; exit codes, keyed random streams, nearest rank | 237, 287, 105 |
| `tools/check_parity.py`, `tools/capture_expected.py` | Compare the demo with the real code (read-only); regenerate or `--check` the expected output | 287, 130 |
| `tests/test_demo.py` | 110 unittest tests | 720 |
| `.gitignore` | `work/`, `__pycache__/`, `*.pyc` | 3 |

Seeds are fixed (`gates.json` holds the A/B seeds) and nothing depends on the date, so output is the same on any day. The module that applies the gates is `selection.py`: a file named `select.py` would shadow the standard-library module.

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
python3 -B tools/check_parity.py
```

Expected: `Ran 110 tests ... OK`; `PASS`; and `PASS` with seven `info:` lines (retryable classes, family rule probes, comparability scenarios, the recorded contract, the paired analysis, nearest rank, the model verdicts). `--check` compares what the commands print now with the stored `EXPECTED_OUTPUT.md`; it prints FAIL and exits 1 when someone changed a tool or another Python version prints differently. The unit tests include one that runs the same check, so a stale expected output fails the tests too.

## How the demo maps to production

Paths are relative to the workspace root; the service lives under `OCR_AWS/vision-document-ocr-service/`.

| Demo element | Production counterpart | How faithful |
|---|---|---|
| Family by prefix: lower-case, keep the part after the last `/`, first matching prefix; unknown means the default family | `_model_family` and `_REASONING_PREFIXES` in `app/pipeline/llm_service.py` | Same logic, read in code. The real list is longer and mixes dash, dot and series prefixes; the demo has 7 synthetic prefixes (`rx-small`, `rx-tiny`, `rx.`, `rx-chat`, `rz`, `ro1`, `ro3`) plus `gx` for the JSON family. `check_parity.py` feeds the demo's rule the real prefixes and compares the two on 38 probes. The service labels the three families with internal strings (the default and the JSON-mode families carry vendor-flavoured labels; the third is `reasoning`); the demo calls them `default`, `reasoning`, `jsonmode` |
| Effort values `low`, `medium`, `high`; budgets 8000, 20000, 40000; fallback budget | `_VALID_REASONING_EFFORTS` and `_REASONING_MAX_COMPLETION_TOKENS` in the same file | Compared by `check_parity.py`; temperature omitted for the reasoning family and `max_completion_tokens` and `reasoning_effort` sent: read in `_call_reasoning` |
| Request parameters per family (parse with temperature; strict JSON schema with effort; JSON mode with a schema hint) | The three per-family call methods and the dispatcher `generate_response` in `app/pipeline/llm_service.py` | The parameter sets were read by the demo author; `check_parity.py` does not compare them. The demo's JSON-mode style (schema as a text hint) was not re-read for this page |
| A truncated reasoning call raises and is not retried; the segment returns empty fields | `_call_reasoning` (`finish_reason` length), the retry decorator, the segment catch in `app/pipeline/service.py` | Raise and "no retry" read in the decorator (only the four retryable classes retry); the segment catch is a finding of this package's research notes, read in `service.py` |
| Retry: 3 means 3 attempts in total; backoff `min(2 x 2^(attempt-1), 60)` plus jitter up to 1 s; `Retry-After` replaces the backoff | `_llm_retry`, `_compute_delay` in `llm_service.py` | Constants compared by `check_parity.py`; loop and propagate-at-once rule read in code |
| Token bucket (60 per minute) and semaphore (5 in flight), per process; the limiter acquires before the semaphore; every attempt takes a token | `_TokenBucket`, `_CrossLoopSemaphore`, `generate_response` | Order and defaults read in code (the defaults are the docstring's; the deployed values are not known). The queue simulation is virtual time and separate from the arms |
| Timeouts: read 300 s in the service, 120 s request timeout in the harness | `LLM_READ_TIMEOUT` docstring; `--request-timeout-s` in `experiments/matrix.py` | Compared by `check_parity.py` |
| Calls per document: primary, secondary, validator, secondary validator, box | `app/pipeline/features/extraction.py`, `features/confidence.py`, `confidence/bbox_detection.py` | Derived formula (page 6). Region counts drift with every profile; the box call count per form is a derived guess, not measured |
| Box model in the reasoning family: speculative detection is not started; later no review images | `features/confidence.py` (`_start_bbox_detection`; the later path logs a warning and skips) | Read in code. The code takes the box model from the box setting or, when empty, the validator model. The demo's note says "SKIPPED silently"; the service logs a warning in the later path only |
| `contract.py` verdicts: six items, `UNAVAILABLE` over `NOT_COMPARABLE` over `PASS` | `compare_pair_context` in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py` | Compared by `check_parity.py` on all seven scenarios. In the workbench sources searched the two-run function has no caller outside tests; the catalogue script uses the single-run form |
| The four recorded contract keys: parallel, document concurrency, request timeout, retries | The matrix runner `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py` (argparse and plan metadata) | Compared by `check_parity.py`; the four documented-but-not-recorded attributes are from `docs/guide/experiments.md` |
| `pairing.py` counts, rescue, Jaccard, phi | `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` | Compared on a demo arm by `check_parity.py`. The demo adds a LOW-rate prediction and a comparison with full arms; the committed analysis is the correctness analysis only |
| `common.nearest_rank` | `nearest_rank` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py` | Compared for n = 1 to 40 and several percentiles |
| `failures stale_cache` verdicts `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL`, `NO_EVENTS` | `ocr_eval_projects/src/ocr_eval_projects/ekyc_checks.py` and `scripts/bugfix/ekyc_model_check.py` | Compared on 4 windows by `check_parity.py`. The PH log layout and the container counts are invented. The real script exits 2 for every verdict except `MODEL_CONFIRMED`; the demo prints the verdicts and exits 0 |
| `selection.py` gates against the worst baseline run | `docs/guide/metrics-and-privacy.md` and the bug-fix agent, phase 2 | The limits (2 points, -0.2 points, +25 percent, 5 percent) are the written ones; the definitions of retry rate and failed document, and the cost gate, are the demo's |
| `screening.py` and the staged `ab_noise.py` rule | No committed code for the screening scripts; the staged-repeats rule is a convention of the bug-fix procedure | A reconstruction of a method; see the gaps below |
| Prices, token counts, accuracies, latencies, failure rates | None | Invented. The repository records no cost per document |

## Honest gaps: read before quoting the demo

| Gap | What it means |
|---|---|
| The cost gate is a demo choice | The repository has no cost gate and records no cost per document. The demo's limit (a candidate may cost at most 30 percent more per document than the baseline) lives in `gates.json` under demo choices and is labelled `DEMO CHOICE` in every gate table. Owners set real cost limits |
| The `d_AA` and `d_PU` rule is not built | The post-deploy rule of the release procedure (production disagreement against the UAT repeat noise) and the rollback drill are not simulated. The demo's `decision` record only names them as "Rollback" and "Verify after" lines |
| One document at a time | The arms process one document at a time, like the harness default. The limiter and the semaphore appear only in `p95`, which ignores retries and the fleet (the limiter is per process, so more pods raise the ceiling). The deployed limiter and concurrency values are not known |
| The prefixes are synthetic | `gx`, `rx-small`, `rx.`, `rz` and the others are invented so that no real model name appears. The real list has 11 entries; an unknown real name behaves like an unknown synthetic one, which is the lesson, but the demo cannot tell you which real names are listed |
| Cells are independent readings | The primary and the validator read each cell on their own; lane B and box calls cost money and time but read no cells; a failed call empties all cells of its role for the document, while real segments fail one by one |
| Agreement is plain equality | The service also treats canonical and normalised equality as HIGH. The invented values have no formatting noise |
| Shared hardness is a modelling choice | Some cells are hard for every model and wrong readings come from one confuser, so errors correlate. The real correlation is an empirical question per form (the pairing analysis measures it) |
| The comparability check has no pipeline-identity hash | The demo mirrors the six items. Whether another identity hash in production covers the reasoning effort is not confirmed here; the `blind_spot` scenario shows only that the four recorded keys do not contain it |
| Screening and staged repeats have no committed code | The validator-only screening scripts and the LOW/HIGH simulation of the recorded study were scratch files outside the repository. `screening.py` and `ab_noise.py` rebuild the ideas on invented data; they are not those scripts |
| Not simulated | Provider variance by time of day, image-input differences between the harness and production, per-document flips, proxy payload guards beyond the `primary_outage` scenario, the PH log layout, config pushes and restores |
| Approval | A gate pass or a PASS verdict is not approval. Real jobs, per-document checks and UAT repeats are outside the demo |

## Demo oddities (found while writing the series)

| Oddity | Where | Effect |
|---|---|---|
| The note under the truncation table says "the retry column stays 0", but the `Retries` column shows 5, 2, 20, 10 and 9 | `failures truncation` | The column is the transient retries of both budget settings together, not the retries of truncated calls; the truncated call itself is not retried (see the retry scenario). The note is misleading and should say so |
| `failures unknown_family` exits 0 although its last block (the config test on the stale table) shows `WRONG` | `failures unknown_family` | The scenario is a demonstration; only `audit --stale` carries the exit 1. Say so when you run it |
| "SKIPPED silently" for the box model | `calc`, `failures bbox_skip` | The service logs a warning in the later path (when review fields exist); the speculative start is skipped without a line. "Silently" means no error and no failed call |
| `contract` without `--scenario` always exits 0 | `run_demo.py contract` | The exit code follows the verdict only when a scenario is named, because the command then prints seven verdicts |
| The demo's `MIXED` and `OTHER_MODEL` do not set a non-zero exit code | `failures stale_cache` | The real model check exits 2 for them; the demo prints the verdicts of four windows in one run |

## Differences and limits of the demo

- **No models, no network.** Single sign-on, rate limits of a real provider, proxy behaviour and the permissions of a read-only role are not exercised.
- **Seeded noise.** A/A runs use different seeds, so the noise is real inside the demo; with other seeds a clean candidate can show `WITHIN_NOISE` on primary accuracy. The seeds in `gates.json` give the printed outcome; they do not make it a law.
- **Candidates, not approvals.** Every record the demo prints ends with "Approval: NOT given".
- **Identifiers.** Models are `M1` to `M6`, API ids are `gx-m1`, `rx-small-m2`, `rx.3-m3`, `rx.4-m4`, `rz-m5` and `sx-m6`. None resembles a real model name by design.

## How to adapt it to your own process

1. Copy the folder to a scratch location. Never run the tools against real outputs inside this series folder and never commit real model names, prices or documents.
2. Replace the six models in `tools/catalogue.py` with your own candidates only in a private copy, and keep the SIMULATION labels on anything you invent.
3. Replace the prefix tuple in `tools/routing.py` with your service's real prefixes in the private copy; the parity check then compares the demo's rule with your code.
4. Rewrite the failure scenarios for the failures you have seen (one per case of page 8); a scenario is useful only when a check can catch it from observable evidence.
5. Set the gates from your own procedure, mark every number that is yours and not the repository's, and say where each came from.
6. Keep the exit codes: they are what lets a script, an agent or a pipeline act on the verdict.
7. Keep the tests and the expected output captured from real runs (`capture_expected.py --check`), so a changed tool cannot leave stale text behind.

## Never load real data

The demo, its expected output and the pages of this series hold only invented values. Do not paste a real model name, a real price, a real latency, a real document value, a job identifier, a bucket, table or log-group name, a host name or a customer record into the demo, into a scenario, into a test or into this series. If you need a case from your own environment, describe its shape and re-create it with the simulator. Customer data, inputs, ground truth and ticket cases stay out of git.

## Data note

The seeds, the models, the cells, the prices and every count in the demo are invented. The rules were read in code on 2026-11-27 and may change when the service or the evaluation code changes; re-run `tools/check_parity.py` after such a change and treat a difference as a reason to update the demo, not as a reason to trust the demo over the code.

---

Related: [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[9. Live Demo: The Model Selection Demo Repo]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[7. Latency, Concurrency and the Execution Contract]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 5, 6, 7, 9 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
