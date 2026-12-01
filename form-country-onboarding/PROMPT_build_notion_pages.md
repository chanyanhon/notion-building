# PROMPT: Build the "Form and Country Onboarding" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Form and Country Onboarding: From First Document to a Frozen Baseline". The presentation is for AI engineers and tech leads who add a document form or a country, PMs and BU liaisons who plan the effort, QA engineers and auditors who check that a baseline is frozen and a stop was justified, SRE and DevOps engineers who own the service side, and the director who decides when a form is ready. It explains why onboarding takes longer than expected, the order of work (ground truth first, then schema, then levers), the thirteen-step lifecycle and who owns each step, ground truth and schema derivation, the audit for hardcoded defaults, iteration journals and the stop rule, what changes for a second country and for classification, a set of case studies, and a minimum version a team can adopt tomorrow. It includes a workshop of paper exercises with invented data and an answer key; every value in the exercises is invented and labelled SIMULATION. There is no demo repository.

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
Home: Form and Country Onboarding: From First Document to a Frozen Baseline
  1. Why Onboarding Takes Longer Than Expected
  2. Core Idea: Ground Truth First, Then Schema, Then Levers
  3. The Onboarding Lifecycle and Who Owns Each Step
  4. Ground Truth and Schema Derivation
  5. Auditing for Hardcodings
  6. Iteration, Journals and the Stop Rule
  7. A Second Country and Classification: What Changes
  8. Case Studies: Onboarding Surprises
  9. Workshop: Paper Exercises
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Onboarding Checklist
  Appendix E: Ownership and File Map
  Appendix F: Workshop Exercise Answer Key
  Appendix G: Common Mistakes
  Appendix H: Source Map and Where to Look in the Repository
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Form and Country Onboarding: From First Document to a Frozen Baseline |
| 1 | 1. Why Onboarding Takes Longer Than Expected |
| 2 | 2. Core Idea: Ground Truth First, Then Schema, Then Levers |
| 3 | 3. The Onboarding Lifecycle and Who Owns Each Step |
| 4 | 4. Ground Truth and Schema Derivation |
| 5 | 5. Auditing for Hardcodings |
| 6 | 6. Iteration, Journals and the Stop Rule |
| 7 | 7. A Second Country and Classification: What Changes |
| 8 | 8. Case Studies: Onboarding Surprises |
| 9 | 9. Workshop: Paper Exercises |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Onboarding Checklist |
| A5 | Appendix E: Ownership and File Map |
| A6 | Appendix F: Workshop Exercise Answer Key |
| A7 | Appendix G: Common Mistakes |
| A8 | Appendix H: Source Map and Where to Look in the Repository |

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
- Tags (only if properties are supported): `OCR`, `Onboarding`, `Ground truth`, `Iteration`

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
4. Mermaid code blocks exist on pages 2, 3, 4, 6 and A5, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 4, 6 and A5), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Form and Country Onboarding: From First Document to a Frozen Baseline

# Form and Country Onboarding: From First Document to a Frozen Baseline

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers and tech leads who add a document form or a country, PMs and BU liaisons who plan the effort, QA and auditors who check the baseline, and the director who decides when a form is ready
**Length:** 30 minutes (core path) or about 70 minutes (extended path, including the workshop)

---

## The idea in one sentence

Onboarding a new form or country goes faster and breaks less when you read the ground truth first, derive the schema from it, audit the defaults the tools carry from the first project, pull one lever at a time with a journal, and stop by a written rule that the code already computes.

## Who this is for

You may recognise these problems:
- The schema was written from a field list, and the ground truth turned out to have different columns.
- A prompt instruction changed nothing, and nobody noticed for three iterations.
- A profile change showed 0.0 points and was read as "converged", but the parameter was never used.
- A run on a new country silently read the first country's configuration.
- A check printed PASS for a project it was never written to cover.
- The form worked locally and failed on the first real job, because the service has a second store.
- Tuning went on for weeks because nobody had written down when to stop.
- The second country started from a blank page, and nobody knew what was shared and what differed.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 6, one exercise from 9, and 10 | about 30 minutes (estimate) |
| Extended path | All numbered pages, with the full workshop on page 9 and Appendix F as the answer key | about 70 minutes |

Core path timing: page 1 (3 min), page 2 (3 min), page 3 (5 min), page 4 (4 min), page 6 (7 min), page 9 shortened to one exercise (5 min), page 10 (3 min). That is 30 minutes. Pages 5, 7 and 8 are the depth: the hardcoding audit, a second country and classification, and the cases. The extended path adds page 5 (6 min), page 7 (7 min), page 8 (10 min) and the rest of page 9 (15 min), 68 minutes in total.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | How many steps are there, who owns them, and when is a form "done"? | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[6. Iteration, Journals and the Stop Rule]], [[10. Minimum Version You Can Adopt Tomorrow]] |
| PM or BU liaison | What do you need from us, and why does it take this long? | [[1. Why Onboarding Takes Longer Than Expected]] | [[4. Ground Truth and Schema Derivation]], [[Appendix D: Onboarding Checklist]] |
| AI engineer | In which order do I work, and what do I check before I tune? | [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[5. Auditing for Hardcodings]], [[6. Iteration, Journals and the Stop Rule]] |
| QA or auditor | Which evidence says a baseline is frozen and the stop was justified? | [[6. Iteration, Journals and the Stop Rule]] | [[Appendix A: Templates]], [[Appendix E: Ownership and File Map]] |
| SRE or DevOps | Which parts live in the service repository and move only by pull request? | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[7. A Second Country and Classification: What Changes]], [[Appendix E: Ownership and File Map]] |
| New engineer | What do I run, in which order, and what does each script not do? | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix C: Command Reference]], [[9. Workshop: Paper Exercises]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Onboarding Takes Longer Than Expected]] | Why the plan is short and the work is long; five surprises | 3 min |
| 2 | [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | The order of work, the cheapest-lever-first table, the loop diagram | 3 min |
| 3 | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | Thirteen steps, three owners, tool gaps | 5 min |
| 4 | [[4. Ground Truth and Schema Derivation]] | The two-row convention, the loader contract, scope, policy, converters, a worked example | 4 min |
| 5 | [[5. Auditing for Hardcodings]] | Classes of hardcoding, the current defaults, how to audit a new form or country | 6 min |
| 6 | [[6. Iteration, Journals and the Stop Rule]] | The journal, the approach categories, the stop rule as the code computes it | 7 min |
| 7 | [[7. A Second Country and Classification: What Changes]] | What a second country shares and what differs; classification onboarding | 7 min |
| 8 | [[8. Case Studies: Onboarding Surprises]] | Cases, the cause and the rule | 10 min |
| 9 | [[9. Workshop: Paper Exercises]] | Six paper exercises with invented data; core path uses one | about 20 min (estimate) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set and a checklist that needs no tooling | 3 min |
| A | [[Appendix A: Templates]] | Onboarding plan, ground-truth intake record, schema derivation sheet, hardcoding audit sheet, journal entry, stop-rule decision record, new-country skeleton | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Verified commands, marked read-only or writing | reference |
| D | [[Appendix D: Onboarding Checklist]] | Every step with the evidence that closes it | reference |
| E | [[Appendix E: Ownership and File Map]] | Which file lives where, who owns it, tracked or local | reference |
| F | [[Appendix F: Workshop Exercise Answer Key]] | Answers to the workshop with the reasoning | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Source Map and Where to Look in the Repository]] | Where each claim comes from in the repository | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how teams end up believing a habit is a rule.
- **Repository rule**: written in a script, a test or a document of the workspace, and checkable there. Pages name the file.
- **Series guidance**: our advice in this series. It is labelled "guidance".
- **Workshop choice**: a decision made only for the paper exercises. It is labelled "SIMULATION".

Known tool gaps (for example, no tool creates the root version of a new dataset) are stated as gaps, not as rules.

## Ground rule for this document

This document contains no customer data. Only folder names, script names, counts and invented values appear. Do not add document values, job IDs, ticket IDs, pull request numbers, commit hashes, account IDs, table names, bucket names, host names or secrets when you edit it. Cases are told as letters (Case DA and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE or SIMULATION unless the page says it comes from the repository.

## Companion presentations

- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains which folder owns which file; page 3 and Appendix E use that map.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains frozen datasets, pins and the gates behind the numbers used here.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers you pull after the baseline.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the service-side push and release that step 11 of the lifecycle hands over to.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains the confidence routing that a new form also needs.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket-level path once a form is live.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the table of tool gaps in page 3. If you are about to start a form today, read page 4 first and open the ground-truth file before you open anything else.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering about the stop rule, prefer page 6 and the code in `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` with its tests; for the ground-truth contract, page 4 and `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`; for the scaffold, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/scaffold.py`; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The shared documents are `docs/guide/forms-datasets.md`, `docs/guide/experiments.md`, `docs/guide/metrics-and-privacy.md` and `docs/guide/ekyc-ph.md`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Known disagreements at the time of writing: the PH guide words its plateau rule differently from the code (page 6), and the sources disagree on how many PH categories there are (page 7). Do not invent commands, thresholds or counts; the state of the repository changes daily. Never write document values, job IDs, account IDs or secrets into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Onboarding Takes Longer Than Expected

# 1. Why Onboarding Takes Longer Than Expected

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]]

---

**Time:** 3 minutes.
**Say this:** "Adding a form looks like three jobs: write a schema, write a prompt, run the numbers. In practice the time goes to five surprises that all have the same cause: we assumed something about the ground truth, the layout, the code path or the other store, and we did not check it. This series gives an order of work that finds those assumptions early."

## What the plan looks like, and what happens

A new form or a new country is usually planned like this: get documents, get the expected values, write the schema, tune the prompt until the accuracy is good, deploy. The plan is short because every step looks like one action. Each step hides a check.

| Planned step | What it hides | Where this series covers it |
|---|---|---|
| "Write the schema" | The schema must come from the real ground truth columns, not from the field list in a spec | Page 4 |
| "Tune the prompt" | Most early gain comes from deterministic rules; some errors are not the model's | Pages 2 and 6 |
| "Run the numbers" | Every run reads defaults (country, dataset family, project) that may belong to the first form | Page 5 |
| "Stop when good" | "Good" needs a written rule, or the loop never ends | Page 6 |
| "Deploy" | The service has its own stores and a second script; the evaluation repository does not deploy | Page 3 |
| "Do the second country" | The same discipline, but a different lane, scoring plugin and set of automated checks | Page 7 |

## Five surprises

Each surprise is a real pattern from this workspace, told without values. Page 8 tells them in full.

| # | Surprise | Case | What it cost |
|---|---|---|---|
| 1 | After many iterations, the last mismatches were not all model errors. A review of the remaining mismatches of one form found mostly genuine misreads, a few suspected ground-truth problems, a systematic misread from one scan, and schema limits (one field for several dates) | Case DA | Effort spent on fields the model could not fix; a list sent to the data owner |
| 2 | Two layouts of one form had fields that exist in only one of them. An instruction in the prompt to leave the other layout's field empty changed nothing; a deterministic rule keyed on another field fixed it | Case AI | A wasted prompt iteration |
| 3 | Region boundaries calibrated on one layout produced EMPTY predictions on the other. The signal was "empty", not "wrong" | Case Z | A confusing score drop on part of the set |
| 4 | A profile parameter (a higher image resolution) showed 0.0 points of change. The path did not read it; the run log still showed the old value | Case DC | A false "converged" signal |
| 5 | A new form was pushed to the service with the profile script, and the first real job failed: the feature config lives in a second store with a second script | Case AJ | A failed job after "it works locally" |

## The common cause

| Surprise | The unchecked assumption | The early check |
|---|---|---|
| 1 | Every mismatch is a model error | Reopen the source image for each mismatch before deciding which side is wrong |
| 2 | A prompt instruction is followed | Compare mismatch counts before and after; if equal, the instruction was ignored |
| 3 | One calibration fits every layout | Look for empty values clustered on one layout variant |
| 4 | A parameter in the profile is used | Find the new value in the run log |
| 5 | The local run proves the deployed run | Check both service stores and run one real job |

The checks are cheap. The cost comes from finding them late: after ten iterations, after a deploy, or after a report was shown.

## Why this is a workspace problem, not a talent problem

- The pieces live in different places. The evaluation repository owns the form registry, the policy and the dataset skeleton; the service repository owns the deployed profile and feature config; the project folder owns local copies and notes. No single command creates all of them (page 3).
- Several defaults belong to the first project. The scaffold, the matrix runner and the config readers default the country to `jp`; the release validation and the sync check are written for one project (page 5).
- The tools stop at the skeleton. The scaffold script registers the form and creates empty folders; it does not write the bundle, the policy or the knowledge file (page 3).
- Notes age. Older notes use paths of a retired repository; the code and the current docs do not always agree with each other (page 6, stop-rule wording).

## What a lifecycle gives you

| Without an order of work | With it |
|---|---|
| Schema written from a spec, fixed later | Schema derived from the real ground truth first |
| Prompt tuned on whatever fails first | Deterministic levers first, one lever per iteration, journal per step |
| "Good enough" is an opinion | A written stop rule that the code computes |
| Second country starts from zero | A checklist of what is shared and what differs |
| Deploy discovered at the end | Service-side steps named and owned from the start |

## When this is too much

A throw-away proof of concept with a handful of documents does not need a release ledger, a registry entry and a project copy. A flat folder, a ground truth whose mismatches you verify against the images, and one baseline run can be enough. Use the full lifecycle when the form will be deployed, when a business unit will report bugs on it, or when a second person will continue the work. Page 10 gives the smallest version that still avoids the five surprises.

## Key takeaways

1. Onboarding is slow because each simple step hides a check, not because the steps are hard.
2. Five patterns repeat: not all mismatches are model errors, instructions can be ignored, calibration can be layout-specific, parameters can be dead, and the service has a second store.
3. The cheap early checks are: reopen the image, compare counts, look for empty values by layout, find the value in the log, run one real job.
4. Defaults and tool limits in this workspace favour the first project; a new form or country must pass its choices explicitly.
5. Use the full lifecycle for deployed forms and a minimal version for throw-away experiments.

---

Related: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[8. Case Studies: Onboarding Surprises]] | [[Appendix G: Common Mistakes]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Ground Truth First, Then Schema, Then Levers

# 2. Core Idea: Ground Truth First, Then Schema, Then Levers

Navigation: Previous: [[1. Why Onboarding Takes Longer Than Expected]] | [[Home]] | Next: [[3. The Onboarding Lifecycle and Who Owns Each Step]]

---

**Time:** 3 minutes.
**Say this:** "We read the ground truth before we write the schema. We get a baseline before we pull any lever. We pull one lever at a time and write it down. And we decide the stop rule before we start, because the code already computes it. In that order, the five surprises on page 1 show up in the first week, not in the third."

## The idea

Onboarding a form is a short loop with a fixed order.

| Part | Meaning | What it looks like in this workspace |
|---|---|---|
| **Ground truth first** | The expected values decide what the schema is | The strict loader reads two header rows (labels, then field keys); the scaffold's onboarding manifest refuses to load when the ground truth does not load or has no data row |
| **Schema derived** | Field names come from the real key row, never from a guess or a position | A key map in the policy when the ground truth uses other names than the schema |
| **Levers after a baseline** | Nothing is tuned before one honest run exists | A one-document smoke, then a small matrix or controlled run; a smoke is never approval |
| **One lever, one record** | Each change is a hypothesis with a category and a number | The iteration journal with eight allowed approach categories |
| **A stop rule** | The loop ends by rule, not by tiredness | The code decides: above 95 percent exact, or a streak of low gains from different approaches (page 6) |

## The loop in one diagram

```mermaid
flowchart LR
  G[Read the real ground truth] --> S[Derive schema and policy]
  S --> B[Baseline run]
  B --> L[One lever, one hypothesis]
  L --> R[Run and compare]
  R --> J[Record in the journal]
  J --> D{Stop rule}
  D -->|continue| L
  D -->|stop| F[Freeze and hand over]
```

The diagram is the whole method. Page 3 puts owners on each box; pages 4 to 6 fill them in.

## Why this order

| If you do this first | What tends to happen | Example |
|---|---|---|
| Schema before ground truth | Fields that the ground truth does not have, or the other way round; scoring that skips fields silently | The ground truth carried a constant document-type value on every row; it belongs in a deterministic rule, not in the prompt (Case DB) |
| Prompt before baseline | You cannot tell a gain from noise | A first baseline of about 65 percent became about 92 percent over ten iterations in one form, and the largest early steps came from postprocessing and routing, not from prompt text (Case DH) |
| Several levers at once | You cannot attribute a change | A model swap and a hint rewrite in one run |
| No stop rule | One more iteration is always possible | Case DH shows a form whose notes record the streak rule as met while the accuracy was still below the target |
| Review at the end | The last points are not the model's | Case DA |

The numbers in the second row come from a local knowledge note of one form at the time of writing, not from a rule. They show the order of magnitude of what deterministic levers can do on a new form.

## Cheapest lever first

Series guidance, not a repository rule: before touching a prompt, ask whether a deterministic rule can do the job.

| Symptom | Lever to try first | Why |
|---|---|---|
| A field has the same value on every document | Pin it in postprocessing (Case DB) | A prompt can be ignored; a rule cannot |
| Full-width versus half-width characters | A deterministic character rule (Case X) | The model normalises them on its own |
| A layout-specific field filled on the wrong layout | A rule keyed on another field (Case AI) | A prompt instruction had no measurable effect |
| Name spacing differs from the ground truth convention | A scoring rule in the evaluator policy | It is a convention of the scorer, not a reading error |
| Empty values on one layout only | Widen or recalibrate the region (Case Z) | The problem is where the model looks |
| Handwriting the model reads inconsistently | A focused second lane or a model decision | Prompt wording rarely fixes perception |

## Repository rule, series guidance, demo choice

| Kind | Example in this package |
|---|---|
| Repository rule | The loader contract; the allowed approach categories; the stop decision computed in code; version names created only by the dataset tool; no experiments inside the service repository |
| Series guidance | Read the ground truth before the schema; cheapest lever first; one lever per iteration; the hardcoding audit list |
| Workshop choice | Invented tables labelled SIMULATION in the exercises |

## What the method does not give you

It does not tell you what the business unit wants; the consuming team may name the fields it really uses, and that list is worth asking for at intake. It does not make a five-document smoke statistical. It does not create the service-side files; those come by pull request (page 3). And it does not remove the need to look at the images: the journal records numbers, and the numbers are only as good as the ground truth.

## Key takeaways

1. Order of work: real ground truth, then schema and policy, then a baseline, then levers one at a time.
2. A schema derived from the key row cannot contain a field the ground truth lacks; the loader refuses a manifest whose ground truth does not load.
3. Deterministic levers (pin, character rule, routing signal, scoring rule) come before prompt wording.
4. The stop rule is decided in code and written in the journal, not argued per iteration.
5. A smoke or a one-document result is a check of the contract, never an approval.

---

Related: [[1. Why Onboarding Takes Longer Than Expected]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[4. Ground Truth and Schema Derivation]] | [[6. Iteration, Journals and the Stop Rule]]

Navigation: Previous: [[1. Why Onboarding Takes Longer Than Expected]] | [[Home]] | Next: [[3. The Onboarding Lifecycle and Who Owns Each Step]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Onboarding Lifecycle and Who Owns Each Step

# 3. The Onboarding Lifecycle and Who Owns Each Step

Navigation: Previous: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[Home]] | Next: [[4. Ground Truth and Schema Derivation]]

---

**Time:** 5 minutes.
**Say this:** "Onboarding is thirteen steps with three kinds of owner: the evaluation repository, the project folder, and the service repository. The evaluation side can run most of it by itself. The service side moves only by pull request, and the last mile has gaps that no tool closes today. Know which step is yours before you start."

## The steps

Steps are numbered 0 to 12, thirteen in all. "Tool" means a script exists in the workspace; "manual" means the step is done by hand or by a document. Paths are relative to the workspace root. `MLF` is the evaluation repository folder, `PRJ` the project registry folder, `WB` the workbench folder and `SVC` the service repository folder.

| # | Step | What happens | Owner of the artifact | Tool or manual |
|---|---|---|---|---|
| 0 | Intake | Scope (form, country, lanes); documents through an approved channel; hash, duplicate, extension and category checks; ground truth confirmed; consumer-facing decisions asked of the user | The user and the workspace | Manual, with a checklist template in the dataset templates folder |
| 1 | Read the real ground truth | Open the file, list the columns, find constants, empty columns and layout-exclusive fields; metadata-only audit | MLF (data), WB (audit tool) | Tool: `ocr_eval_workbench/scripts/audit_gt.py` |
| 2 | Scaffold | Register the form; create the empty version folders; write an onboarding stub | MLF | Tool: `ocr_eval_mlflow/scripts/setup/init_form.py` |
| 3 | Draft bundle and policy | Convert a legacy form or draft from a manifest; write the policy sidecar | MLF | Tools: `import_legacy_form.py`, `onboard_json.py`; the policy file by hand |
| 4 | Sync the project copy | Copy forms, policies and bundles into the project folder; check drift | PRJ (copy), MLF (owner) | Tool: `ocr_eval_projects/scripts/sync_project_config.py` (JP project only, page 5) |
| 5 | Baseline run | One-document smoke, then a matrix or controlled experiment | MLF runs, WB drives | Tools: `ocr_eval_workbench/scripts/run_workflow.py smoke`, the matrix runners |
| 6 | Iterate, one lever at a time | Record each iteration | MLF (schema), WB (reading) | Tools: `record_iteration.py`, `read_iteration_journal.py` |
| 7 | Stop or continue | The code computes the decision per record | MLF | Computed inside the record step |
| 8 | Graduate if needed | Whole-document to segmented profile, or add a second lane | MLF config, then SVC | Manual, same-condition A/B |
| 9 | Freeze and validate | A new immutable dataset version, or an official release; validate | MLF | Tools: `dataset_version.py`, `validate_release.py` (limits below) |
| 10 | Register and pin | Release manifest, project copy, metadata-only MLflow registration; plans pin `<dataset folder>:<version>` | MLF and PRJ | Tool: `register_mlflow_dataset.py`; copies by hand |
| 11 | Service side | Bundled profile, feature configs and classification config by pull request; database push separate and approved; release through the release agent | The service owner | Manual, by pull request |
| 12 | Record knowledge | Per-form knowledge file; workspace map and scripts catalog when folders or scripts were added | PRJ (local only) | Manual, with templates |

## The flow

```mermaid
flowchart TD
  I[0 Intake] --> G[1 Read ground truth]
  G --> S[2 Scaffold]
  S --> D[3 Draft bundle and policy]
  D --> Y[4 Sync project copy]
  Y --> B[5 Baseline run]
  B --> L[6 Iterate]
  L --> C{7 Stop rule}
  C -->|continue| L
  C -->|stop| H[8 Graduate if needed]
  H --> F[9 Freeze and validate]
  F --> P[10 Register and pin]
  P --> V[11 Service side by pull request]
  V --> K[12 Record knowledge]
```

## Three owners, three kinds of change

| Owner | Holds | How it changes | Git |
|---|---|---|---|
| Evaluation repository | Form registry, policies, bundle copies, datasets, release manifests, the scaffold and iteration code | Commits on the workspace branch; mirrors of the service files refreshed by a sync script | Workspace repository, one branch, no remote unless the user adds one |
| Project folder | Project file, config copies, bug-fix profile example; local cases, knowledge, releases, deployments | Copies checked by the sync tool; local files written by hand | Tracked templates; the local folders are git-ignored and have no history |
| Service repository | The deployed profiles, feature configs, classification config | Pull request from a `fix/` or `feat/` branch off a freshly pulled `develop`; never directly on `develop` | Independent repository with its own remote |

The shared rules add: experiments are never run inside the service repository, and a push, a database write or a deploy is asked before it is done.

## Where the lifecycle has gaps

These are known tool limits, not rules. Plan around them.

| Gap | What it means | What to do |
|---|---|---|
| The scaffold returns a bundle path but does not write the bundle | After `init_form.py` the bundle file does not exist | Draft the bundle (step 3), then deploy it by pull request, then refresh the mirror (guidance: draft locally, deploy by pull request, then mirror; the bundle README says the folder holds exact service bytes, so the order matters) |
| The scaffold cannot choose the dataset family | It scaffolds under the default family; the eKYC family cannot be selected with the script | Create the eKYC-style folders by hand or extend the script |
| No tool creates the root version of a new dataset | The dataset tool only creates children of an existing version | Place input and ground truth by hand in the scaffold's first version; ask the owner how its lineage starts |
| Sync and release tools are bound to one project and four JP forms | A green sync check says nothing about a new country project | Treat drift for a new project as a separate decision |
| Adding a second lane touches more than the mirror | Bundle copy, bundle hash in the policy, source-freeze registration, test counts, project registry hash (Case DE) | List these touch points before you graduate |
| The service has two stores for a form | A pushed profile without its feature config fails on the first job (Case AJ) | Push both and run one real job |

## Renames and identity

The form name is an identity used in many places: the registry, policy file names, feature-config keys, classification document types. Two forms in this workspace were renamed to match the deployed document type. In one, the old database keys were deleted after the new ones were pushed (a clean cutover, no aliases) (Case DD). Rename once, then search for the old name everywhere.

## Key takeaways

1. Thirteen steps, numbered 0 to 12; the evaluation side runs most of them, the service side moves only by pull request.
2. Three owners: the evaluation repository, the project folder (local files have no git history), the service repository.
3. Know the tool gaps: no bundle written by the scaffold, no dataset family option, no root dataset version tool, project-bound sync and release checks.
4. A form needs both service stores before it is called deployable (Case AJ).
5. Graduating to a second lane has a maintenance checklist; write it down before you start (Case DE).

---

Related: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[4. Ground Truth and Schema Derivation]] | [[Appendix D: Onboarding Checklist]] | [[Appendix E: Ownership and File Map]]

Navigation: Previous: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[Home]] | Next: [[4. Ground Truth and Schema Derivation]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. Ground Truth and Schema Derivation

# 4. Ground Truth and Schema Derivation

Navigation: Previous: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Home]] | Next: [[5. Auditing for Hardcodings]]

---

**Time:** 4 minutes.
**Say this:** "Open the ground truth file first. Row one has labels, row two has the field keys, and the keys are your schema. Look for constants, empty columns, label-only columns and layout-exclusive fields before you write one line of schema. Then decide, in the policy, which columns are scored."

## The two-row convention

The strict loader in the evaluation repository reads a ground-truth CSV like this.

| Rule | Detail |
|---|---|
| Encoding | UTF-8, with or without a byte-order mark (the loader reads `utf-8-sig`) |
| Header | At least two rows. Row 0 holds labels, row 1 holds field keys. Both rows must have the same length |
| Keys | Field keys must be unique. A key named `FileName` must exist (the file key is a parameter, `FileName` by default) |
| Rows | Every data row must have as many cells as the key row; the file key must not be empty; a file name may appear only once |
| Result | A mapping from document name to {field key: value}; the file key itself is not a field |
| Option | `drop_unkeyed_columns` (off by default) ignores columns whose key is empty; used for exports that carry label-only status columns |

Writing a ground-truth file by the dataset tool (`apply`) always produces UTF-8 with a byte-order mark, and `verify` fails without it. That convention is for spreadsheet programs that otherwise show non-Latin text wrongly.

## What the manifest loader adds

```mermaid
flowchart LR
  C[Ground-truth CSV] --> L[Strict two-row loader]
  L --> S[Optional scope file]
  S --> M[Mapping: document to fields]
  M --> P[Policy: key map, skip list, name fields]
  P --> E[Scoring]
  L -->|bad header or rows| X[Error, nothing is scored]
```

The onboarding manifest has required keys (form name, profile id, ground-truth CSV, sample documents, schema fields, evaluation policy, hypothesis). When the manifest is loaded, the sample documents must exist and the ground truth must load through the strict loader and have at least one data row; schema field names must be unique. That is the code form of "read the ground truth before the schema": a manifest cannot be accepted without a readable file.

## Optional scope file

A file named `ground_truth_scope.json` next to the CSV limits which fields are scored per document. Its schema is `ocr-gt-scope/v1`: a `documents` object that maps a document name to a non-empty list of field names. Unknown documents or fields are errors. This is how a business unit's partial confirmation works: only the fields they confirmed are scored. Every scorer iterates the keys of the loaded mapping, so the scope applies everywhere at once.

## Reading the file before the schema

Do this with the file, in this order. The metadata-only audit script prints shape and coverage without printing values.

1. List the key row. Which keys are metadata (file name, source path, category, status) and which are form fields?
2. Look for constants. A column with the same text on every row is a tag, not an extraction: pin it in postprocessing (Case DB).
3. Look for sparse columns. A column that is empty on most rows may be optional, or exclusive to one layout.
4. Look for label-only columns (a label, no key). Decide whether to drop them with the loader option.
5. Check the field-definition sheet, if one exists. Its remarks column may say "only in the new format" or "only in the old format". Layout-exclusive fields change how you write hints and routing.
6. Ask the consuming team which fields they really use. Optimisation can then target those, and the others are reported but not chased.
7. Check names. The ground truth may use a different key than the schema (a key map in the policy bridges them) or an older combined column that the schema has since split (Case DF).

## Worked example (SIMULATION)

An invented ground-truth file with four documents. Labels in row 0, keys in row 1.

```
Label row,Form title,Holder name,Issue date,Issue date (as printed),Remark
FileName,formTitle,holderName,issueDate,issueDateRaw,remark
a.jpg,Sample form,Name A,2020-03-01,R2.3.1,
b.jpg,Sample form,Name B,2021-07-15,R3.7.15,
c.jpg,Sample form,Name C,,,
d.jpg,Sample form,Name D,2019-12-31,H31.12.31,see note
```

| Column | Decision | Reason |
|---|---|---|
| `FileName` | File key | Not a scored field |
| `formTitle` | Constant tag: pin in postprocessing | Identical on every row |
| `holderName` | Scored field | Four distinct values |
| `issueDate` | Scored field | One blank is a valid expected value |
| `issueDateRaw` | Shadow field: scored or not is a policy choice | It mirrors the date as printed, used to convert eras |
| `remark` | Sparse optional field | Empty on three of four rows |

The schema candidates are the five columns after the file key. The decisions on scoring go in the policy, not in the file.

## The policy: what is scored

Each form has a policy sidecar in the evaluation repository's `config/policies/` folder. Its `evaluation` block holds the choices that touch ground truth.

| Key | Meaning |
|---|---|
| `gt_key_map` | Maps ground-truth header names to schema names; empty for most forms |
| `gt_skip_columns` | Columns that are never scored; at least the file key may be listed |
| `canonical_name_fields` | Name fields where spacing conventions are ignored in matching |
| `fuzzy_threshold` and `fuzzy_medium_threshold` | Fuzzy match thresholds (the scaffold writes 90.0 and 85.0 as defaults) |

Name spacing conventions belong here, not in postprocessing guesses. In one form the ground truth always put a space between two name parts even when the handwriting had none; the fix was an evaluator rule (Case DG). In the default plugin the exact match is strict equality (`predicted == ground_truth`), and `canonical_name_fields` affects only the canonical match (and the fuzzy score computed from canonical values), so a whitespace policy rule leaves `exact_pct` unchanged.

Skipped columns need care. A field listed in `gt_skip_columns` is never scored, so a business unit's confirmed value sitting in a skipped column proves nothing, and a regression case can pass on zero fields (Case C). After every change to the skip list, read how many fields were evaluated.

## Converters

A spreadsheet from a business unit is usually not in the two-row format. The workspace has one converter for one source: `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` turns a PH BU workbook into the canonical two-row CSV (unavailable values become blank, dates become date-only, file names are normalised for matching). I found no current converter for a JP form workbook in the scripts folder; a new form's converter is work to plan. Converter output must be re-read with the strict loader.

## Mismatches that are not the model's

Reopen the source image for every mismatch before deciding which side is wrong. In one form, a review of the remaining mismatches found genuine misreads, a few suspected ground-truth problems that went to the data owner, and schema limits such as one field for several dates (Case DA). A frozen ground truth is never edited; a correction is a new child version with a recorded reason (page 3, step 9).

## Key takeaways

1. The ground truth is read first: row 0 labels, row 1 keys, unique keys, a file key, equal row lengths.
2. Constants, sparse columns, label-only columns and layout-exclusive fields are found by reading the file, and each changes what you write next.
3. The policy decides what is scored: key map, skip list, name-field conventions. Read the evaluated-field count after every change.
4. Scoring conventions go to the evaluator policy; deterministic constants go to postprocessing.
5. Reopen the image for each mismatch; some of the last points are ground truth or schema, not the model.

---

Repository terms such as `gt_skip_columns` are explained in [[Appendix B: Glossary and FAQ]].

Related: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[5. Auditing for Hardcodings]] | [[Appendix A: Templates]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Home]] | Next: [[5. Auditing for Hardcodings]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Auditing for Hardcodings

# 5. Auditing for Hardcodings

Navigation: Previous: [[4. Ground Truth and Schema Derivation]] | [[Home]] | Next: [[6. Iteration, Journals and the Stop Rule]]

---

**Time:** 6 minutes.
**Say this:** "Every tool in this workspace was written for the first project, and some still carry its names. Before you trust a green check or a 0.0 delta on a new form or country, ask what the tool assumed. The audit is a list of places where a default can silently pick the wrong world."

## What a hardcoding is

A hardcoding is a value that a tool uses without being told: a country, a dataset family, a project id, a default manifest, a file pattern. It is harmless while there is one project. With a second form or country, it produces a result that looks valid and answers the wrong question.

## Classes to audit

Series guidance: the classes are general. The current examples below were read in the code at the time of writing.

| Class | Question | Typical symptom |
|---|---|---|
| Country default | Does every command pass the country, or does it fall back to a default? | A run reads the first country's feature config |
| Dataset family and folder | Is the folder under the right family and country? | The scaffold creates folders where the loader does not look |
| Project constant | Does the tool take a project argument, or is the project a module constant? | A check passes because it checked another project |
| Release tooling | Does it cover the new form, or a fixed list of forms? | "Release valid" without the new form |
| Form assumptions | Does any code assume one form's model, file type or prompt file? | A crash on the first run of the new form |
| Dead parameter | Does the changed profile value reach the active path? | A 0.0 point change (Case DC) |
| Identity and keys | Is the form name equal to the deployed document type, and used consistently? | A renamed form with stale keys (Case DD) |
| Harness parity | Does the harness feed the model what production feeds it? | Scores that production does not reproduce (Case AU) |
| Generated narratives | Does a report carry wording from the first form? | A deck with another form's field names |

## Current defaults in the workspace

Read in the code at the time of writing. Files change; re-run the search in step 1 of the audit below.

| Where | What is assumed |
|---|---|
| Form registry definition (`config/forms.py`) | `country` defaults to `jp`, both in the dataclass and when loading a registry entry |
| Scaffold and `init_form.py` | `country` defaults to `jp`; the scaffold has a dataset-family parameter (default `vision_document_ocr`) that the script never passes, so the script cannot scaffold an eKYC-family dataset |
| Matrix runner (`experiments/matrix.py`) | With `--project-config`, the country comes from the project file unless `--country` is given; without it, the default is `jp` |
| Feature-config reader and the local service lane | `country` defaults to `jp`; the feature-config key therefore reads as the JP key unless you pass the country |
| Classification runner (`run_classification.py`) | The default dataset is the JP classification folder and the default service repository is the service checkout in this workspace; `--dataset-dir` and `--service-repo` override them |
| Sync check (`sync_project_config.py`) | Takes only `--write`; the project id and the release id are module constants in the parity module. Some parity functions (`registry_drift`, `release_manifest_paths`) accept a project argument, but the command line passes none, so it checks one project and one release |
| Release validation (`validate_release.py`) | The default manifest is the JP four-form release; it checks that source folders start under the JP dataset path |
| Official release builder | A fixed form-to-source table (imported from a freeze helper); the release id and paths have defaults; the dataset id is a literal |
| PH dataset loader (`datasets/ph_release.py`) | Knows its own manifest schema and the fixed dataset name `id_card` |

The PH runner is the opposite case, deliberately strict: it refuses to start unless the environment variable for the project id equals the PH project id, and it requires an explicit dataset version ("never latest").

## How to audit a new form or country

1. Search for the defaults before the first run: search the source folders for the literal country code and for the project id and release id constants. The list above is a starting point, not a complete one.
2. Pass every choice explicitly: country, dataset family, project id, dataset version, service repository. Write the command line in the case or plan.
3. Check the effective value, not the intention. After a run, find the country, profile, bundle hash and model in the run's recorded manifest or log.
4. For every profile parameter you change, find the new value in the run log (Case DC). If you cannot, the change did not take effect, and the result says nothing about it.
5. Check what each green check covers. A sync check that passes covers the project its constant names. A release validation covers the forms it lists.
6. Compare the harness input with the deployed input: image size, resolution, file handling (Case AU).
7. Read the first generated report for wording from another form.

## Worked mini-audit (SIMULATION)

An invented new country "X" with two ID card types, served by an HTTP service.

| Step | Command shape | Hidden assumption | Fix |
|---|---|---|---|
| Scaffold the form | `init_form.py` with the form options | Family `vision_document_ocr`, country `jp` unless `--country` is given | Pass `--country`; create the family folders by hand if the script cannot |
| Run the matrix | The experiment runner without `--country` | Country becomes `jp` | Pass the country on every run |
| Check config | `sync_project_config.py` prints PASS | It covers the JP project only | State in the case that drift for project X is not checked |
| Release check | `validate_release.py` with defaults | JP four-form manifest | Use a manifest option or write a loader for the new layout |
| Parameter change | A resolution value changed, delta 0.0 | The active path may not read it | Find the value in the log; if absent, the iteration is void |

## Cases to keep in mind

- Case DC: a higher resolution in the profile did nothing on the whole-document path. The run log still named the old value. The zero was not convergence.
- Case DD: a form renamed to match the deployed document type. The name lives in the registry, policy file names, service keys and classification types, so one rename touches several stores. Search for the old name after the change.
- Case DF: a field split across schema, hints, regions, postprocessing, tests and the deployed profile; a wholesale profile copy dropped a production-only setting and it had to be restored. Copy, then diff.
- Case AU: the evaluation harness rendered images larger than production did, so scores did not transfer. The fix is input parity.

## Key takeaways

1. A hardcoding is a default that answers the first project's question; audit them before you trust a result on a new form or country.
2. In this workspace the country, dataset family, project id, release id and classification dataset have JP or first-project defaults; pass every choice explicitly.
3. A passing check covers only what it names; write down what it does not cover.
4. A profile change that does not appear in the run log did not happen; a 0.0 delta is then "dead parameter", not "converged".
5. Renames and splits touch several stores; search for the old name and diff the copied file.

---

Related: [[4. Ground Truth and Schema Derivation]] | [[6. Iteration, Journals and the Stop Rule]] | [[Appendix D: Onboarding Checklist]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[4. Ground Truth and Schema Derivation]] | [[Home]] | Next: [[6. Iteration, Journals and the Stop Rule]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Iteration, Journals and the Stop Rule

# 6. Iteration, Journals and the Stop Rule

Navigation: Previous: [[5. Auditing for Hardcodings]] | [[Home]] | Next: [[7. A Second Country and Classification: What Changes]]

---

**Time:** 7 minutes.
**Say this:** "Every change is one record in a journal: a hypothesis, a category, a number. The code computes the stop decision from the records. It stops above 95 percent, or when the last three records each gain under 2 points and come from three different categories. Read the rule from the code, because the notes and one guide word it differently, and because the code compares each record with the previous record, not with the best one."

## The journal

An iteration journal is a JSON file with the schema `form-iteration-journal/v1`. It is append-only: a record is added, never edited, and a duplicate id is rejected. The file is written atomically (a temporary file, then a rename). Source: `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py`.

| Part | What it holds |
|---|---|
| Root | `schema`, `form_name`, `iterations` (the records), `lessons` (a list of short texts) |
| Record id | `v1`, `v2`, ... assigned by the code in order; the loader rejects any other format and duplicate ids |
| Hypothesis and facts | `label`, `hypothesis`, `trigger_facts`, `changes_made`, `worst_fields`, `bu_evidence`, `guardrails` |
| Result | `exact_pct` (0 to 100, stored with 2 decimals) and `delta_pp` (computed by the code) |
| Category | `approach_category`, one of eight values (below) |
| Run links | `condition_run_key`, `baseline_run_key`, and optional hashes and MLflow run ids |
| Decision | `convergence_decision`, filled in by the code when the record is appended |

You do not type the delta or the decision. The append function takes the percentage and the category, computes `delta_pp` and `convergence_decision`, and writes the record. The code does not know what the percentage measures: it takes whatever number you pass as `exact_pct`. Say in the hypothesis or the guardrails what the denominator is (fields or documents) and keep it the same across records.

## The tools

| Tool | What it does | Writes? |
|---|---|---|
| `ocr_eval_mlflow/scripts/run/record_iteration.py` | Appends one record. Required: `--journal`, `--form-name`, `--label`, `--hypothesis`, `--exact-pct`, `--approach-category`, `--condition-run-key`, `--baseline-run-key`. Repeatable: `--trigger-fact`, `--change`, `--worst-field`, `--bu-evidence`, `--guardrail`. With `--tracking-uri`, `--bundle`, `--dataset-manifest` and `--output-dir` (all four together) it also records an MLflow parent run | Yes: the journal |
| `ocr_eval_workbench/scripts/record_iteration.py` | The workbench wrapper with the same options plus `--runtime-root`; it calls the MLflow runtime | Yes: the journal |
| `ocr_eval_workbench/scripts/read_iteration_journal.py` | Prints a summary of a journal as JSON (`--journal`, `--form-name`) | No |

## The eight approach categories

The set is fixed in code. An unknown value raises an error; there is no value for "refinement" or "hint wording".

| Category | Typical lever (series guidance) |
|---|---|
| `baseline` | The first honest run |
| `postprocess_normalization` | Pin a constant, restore characters, deterministic cleanup (Case DB, Case X) |
| `routing_logic` | A rule keyed on another field (Case AI) |
| `rendering_resolution` | Image size or resolution that the path really reads (Case DC) |
| `evaluation_scoring_rule` | A scoring convention in the evaluator policy (Case DG) |
| `date_extraction_redesign` | Raw plus converted date fields, era handling |
| `model_swap` | A different model for the same schema (Case DO) |
| `segmentation` | Crop bands or a second lane (Case DT, Case Z) |

Choose the category honestly. The stop rule depends on it, and a category that flatters the streak defeats the rule.

## The stop rule, from the code

The function is `convergence_decision`. It is applied to the records including the new one.

```mermaid
flowchart TD
  A[Records including the new one] --> B{Empty?}
  B -->|yes| C[continue]
  B -->|no| D{Newest exact_pct greater than 95?}
  D -->|yes| E[stop_accuracy_target]
  D -->|no| F{At least 4 records?}
  F -->|no| C
  F -->|yes| G{Last 3 each have delta under 2?}
  G -->|no| C
  G -->|yes| H{Last 3 have 3 distinct categories?}
  H -->|no| C
  H -->|yes| I[stop_low_gain_streak]
```

| Condition | Exactly what the code does |
|---|---|
| Accuracy target | The newest `exact_pct` is strictly greater than 95. A value of exactly 95.0 does not stop |
| Minimum length | At least 4 records. The first record has no delta, so the earliest possible streak is records 2, 3 and 4 |
| Low gain | Each of the last 3 records has a delta and it is strictly under 2. A delta of exactly 2.0 is not low. A negative delta is low |
| Distinct approaches | The last 3 records carry 3 different `approach_category` values. Two records of one category mean no streak |
| Metric | `exact_pct` only; the code does not look at canonical or fuzzy accuracy |
| Otherwise | `continue` |

What the tests cover (`ocr_eval_mlflow/tests/test_onboarding.py`, the two tests on iteration): a record of 96 percent stops on the target; a rise of 0.5 points per step over three different categories stops on the fourth record; the same three records relabelled as one category give `continue`; a drop is stored as a negative delta (-0.62 in the example). The tests do not cover a revert followed by a rebound, and they do not cover a delta of exactly 2.0. That assertion passes only three records, so it also fails the 4-record minimum; the category effect is shown by journal 4C on page 9, run through the real function.

Three small consequences:
- A 0.0 delta counts as low gain even when the cause is a dead parameter. The code cannot know. Find the new value in the run log first (Case DC), or the record is void.
- A drop counts as low gain. A bad model swap helps a streak along, which is one more reason to label categories honestly.
- The stop is advice computed per record. Writing the stop decision, and who accepted it, is still a human step (series guidance).

## The caveat: the delta is against the previous record

`delta_pp` is this record's `exact_pct` minus the previous record's `exact_pct`. The code has no notion of "the best kept run". After a revert, the next record is compared with the reverted run.

SIMULATION (invented numbers, categories from the allowed set):

| Record | Category | exact % | Delta in the journal | Delta against the best kept run | Decision by the code |
|---|---|---|---|---|---|
| v1 | `baseline` | 70.0 | none | none | continue |
| v2 | `postprocess_normalization` | 78.0 | +8.0 | +8.0 | continue |
| v3 | `date_extraction_redesign` | 78.2 | +0.2 | +0.2 | continue |
| v4 | `model_swap` (reverted afterwards) | 72.8 | -5.4 | not kept | continue |
| v5 | `segmentation` | 79.7 | +6.9 | +1.5 | continue |

Read by hand against the best kept run, the last three steps (+0.2, the reverted swap, +1.5) look like three different small gains. The code sees +0.2, -5.4 and +6.9; the last one is not under 2, so there is no streak. A revert followed by a rebound can therefore break a "three small gains" streak that a human would count.

Case DO is the real pattern: a model swap lowered one form by about five points and was reverted, and the next iteration (a segmented layout) rose by about seven points against the reverted record and about one and a half against the best kept one. Case DH is the same form: its local knowledge note says the 3-streak rule was met at the tenth iteration, with the accuracy still below 95 percent. The note and the code reading differ:
- The delta basis. At the tenth record the last three deltas, taken against the previous record, include the rebound after the revert, so the code would say `continue`.
- The categories. The note's rows name levers, not categories. The two steps before the last one (the segmented layout, then wider overlap) read as the same kind of work; two records of one category prevent the streak.
- The record. The journal file that the note refers to is not in the workspace, so the tests do not cover what was recorded. Treat the note as a human reading, not as a code result.

Guidance, not a rule: when you revert, write it in the journal (a record or a `lessons` entry) and say which basis you use for the next step. If you want the "best kept" reading, do the arithmetic in the hypothesis text and keep the code's decision as it is; do not edit the stored delta. A stop that depends on the reading is a human decision with a written reason.

## The disagreement between documents

| Source | What it says | Status |
|---|---|---|
| The code and its tests | Above 95 percent, or 4 or more records with the last three each under 2 points and three distinct categories | Governs |
| `docs/guide/metrics-and-privacy.md` | The same rule, in words: three different approaches in a row each gain under 2 points; repeating one approach does not advance the streak | Agrees |
| The PH bug-fix profile example (`gates.stop_rule`) | The same wording | Agrees |
| `docs/guide/ekyc-ph.md`, Mode 1 | "Plateau rule: three consecutive non-improving candidates" | Older wording; "non-improving" is not "under 2 points", and different approaches are not required |
| The PH prompt-iteration template | A target and a strike counter, with placeholders instead of numbers | A template; fill it with the code's rule |

If a document and the code disagree, the code wins and the document is a bug to report. Do not apply the PH guide's wording to a form: on a journal that improves by 1 point per step it would not stop, while the code would.

## One lever per record

Series guidance, consistent with the experiment guide: observe, audit, change one lever, run, evaluate, compare, record, gate, decide. Name the cause class before you edit (prompt, schema, image preparation, provider or model, postprocess, ground truth, orchestration). Look at the field and document failures before you edit prompt text. Ground-truth corrections do not belong in an iteration: they go to a new dataset version (page 4).

| Do | Do not |
|---|---|
| Check the run log for the changed value (Case DC) | Read a 0.0 as "converged" |
| Compare mismatch counts before and after a prompt instruction (Case AI) | Keep a prompt instruction you cannot measure |
| Reopen the image for the worst fields (Case DA) | Chase points the model cannot fix |
| Say which basis you used after a revert (Case DO) | Re-label a category to build a streak |
| Run candidates under the same conditions and the same document set | Compare a candidate with a baseline from another set |

## Small sets make small gains noise

With a small set one document moves the percentage a lot: with 12 marked documents one document is about 8 points (the metrics guide says so). A "gain under 2 points" on such a set may mean no change at all, and a "95 percent" may be a handful of documents. Use the stop rule as a signal, report the set size next to every percentage, and use repeats before you call a gain real (page 7 shows the PH set, where one category of five documents swings by about 18 points).

## Key takeaways

1. The journal is append-only; the code assigns the id, computes the delta and fills the decision.
2. The code stops above 95 percent exact, or with at least 4 records when the last three each gain under 2 points (negative counts) and come from three different categories.
3. The delta is against the previous record, so a revert followed by a rebound can break a streak that a human would count (Case DO); the note for Case DH and the code reading differ.
4. The PH guide's "three consecutive non-improving candidates" is older wording; the code and the metrics guide agree with each other.
5. A 0.0 delta needs the run log before it means anything (Case DC), and a small set makes every percentage coarse.

---

Related: [[5. Auditing for Hardcodings]] | [[7. A Second Country and Classification: What Changes]] | [[8. Case Studies: Onboarding Surprises]] | [[Appendix A: Templates]]

Navigation: Previous: [[5. Auditing for Hardcodings]] | [[Home]] | Next: [[7. A Second Country and Classification: What Changes]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. A Second Country and Classification: What Changes

# 7. A Second Country and Classification: What Changes

Navigation: Previous: [[6. Iteration, Journals and the Stop Rule]] | [[Home]] | Next: [[8. Case Studies: Onboarding Surprises]]

---

**Time:** 7 minutes.
**Say this:** "A second country keeps the discipline and changes the machinery. The journal, the stop rule, the strict ground-truth loader and the frozen sets are the same. The lane, the scoring plugin, the config store and the set of automated checks are different, and the checks that exist were written for the first country. Classification is a different kind of onboarding: labels first, no field accuracy."

## What stays and what changes

The second country in this workspace is the Philippine eKYC ID-card project (called PH below); the first is the Japanese forms project (JP). All rows were read in the repository at the time of writing.

| Topic | JP forms | PH ID cards |
|---|---|---|
| Unit of work | One form, one dataset folder per form | One dataset (`id_card`); the category is the first path segment under `input/` |
| Lanes allowed (project file) | local, `ocr_aws_local`, `ocr_aws_dev`, `ocr_aws_uat` | `ocr_aws_dev` only |
| Execution | In-repository lanes, service code run locally | HTTP calls to the deployed service: submit, then poll |
| Scoring | Default plugin: exact, normalized, canonical and fuzzy matches; skip list; name-field rules | Plugin `ph_ekyc_normalized_v1`: NFKC, case-folded, whitespace and commas removed; per-category field applicability |
| Bundle | A byte mirror of the service's bundled profile | No local bundle; model and prompt live in the service's configuration |
| Config risk | Feature-config and profile records | A configuration read once per warm container |
| Release record | A manifest in the dataset registry plus the project copy | A release manifest inside the version folder |
| Drift check | `sync_project_config.py` covers it | Not covered |
| Data classification (project file) | restricted | highly_restricted |
| Runner | Matrix and workbench runners | `python -m ocr_eval_mlflow.experiments.ekyc_matrix` |

Shared: the two-row ground-truth contract, the iteration journal and its stop rule (page 6), immutable frozen versions, one lever per iteration, the rule that a smoke is never approval, and the rule that no experiment runs inside the service repository.

## The PH structure

| Piece | What it is |
|---|---|
| Project folder | `ocr_eval_projects/projects/ekyc_id_card_ph/`: tracked `project.json`, `README.md`, `bugfix_profile.example.json`, `config/`; local `bugfix_profile.json`, `cases/`, `knowledge/`, `prompt_iteration/`, `data/` |
| Dataset | `ocr_eval_mlflow/datasets/ekyc_id_card/ph/id_card/versions/<version>/` with `input/<CATEGORY>/`, a ground-truth file, a source mapping and a release manifest. The version list at the time of writing: a smoke set, a raw full set, a BU-only reference set and the frozen set |
| Policy | `ocr_eval_mlflow/config/policies/ph_id_card.v2.json`, which skips the five metadata columns and removes fields that do not apply to a category |
| Runtime data | `~/ocr_runtime/ekyc_id_card_ph/`, outside the repository |

The runner refuses to start unless the environment variable `OCR_EVAL_PROJECT_ID` equals the PH project id, because that variable selects the runtime and the MLflow store. That is a hardcoding used as a guard (page 5).

### Categories: the sources disagree

How many categories PH has depends on which file you read: older guides say 11 plus an unclassified one, the frozen set's README and the project README name 13, and the project's category file and form registry list 12. The registry and the project file are the references; re-count in the files when you need the number, and write the date next to it. This series avoids a firm count because the counts have drifted before.

### The frozen set and the pin

- The loader (`datasets/ph_release.py`) fails closed: the manifest schema, the frozen status, the dataset id, every file hash and size, the ground-truth hash and the document set must all match.
- The newest version is decided by the parent chain, never by name or file time; two frozen children of one parent is an error. Commands: `python -m ocr_eval_mlflow.datasets.ph_release list`, `newer --pinned <version>`, `latest --from <version>`.
- The runner requires `--dataset-version` ("never latest"). Running an older version needs `--allow-older-version <reason>`; the reason is tagged on the MLflow run.
- Case DP: after a new frozen version replaced the BU-only set, the profile, a README and some constants still named the old set for weeks. After a new frozen version, update the active version in the bug-fix profile and search for the old name; never fix a document by name alone.
- Case DQ: the frozen set replaced a BU-only set, and the gates were re-based because categories have 3 to 5 documents: one document moves a category by 20 to 33 points, so per-category results are named in the verdict but do not block.

### Gates: a proposed baseline

The tracked example of the bug-fix profile carries the PH gates (the metrics guide calls them a proposed baseline until a human tunes them). Repeats default to 3.

| Gate | Value in the example file |
|---|---|
| Mean accuracy change | not lower than -1.0 point |
| Worst repeat | not lower than -1.5 points |
| Failed documents | at most 0 |
| Retry rate | at most 0.05 |
| p95 latency increase | at most 25 percent |
| Category mean drop (not blocking) | 10 points |
| BU-case regressions | 0 allowed |
| Stop rule | The code's rule, in words (page 6) |

The local profile may have newer values than the tracked example; the example is the sanitised copy. Read the local file before you quote a gate.

### Configuration cached per container

The service reads its configuration once per warm container. A deployed configuration version therefore does not prove which model served a run. Before an arm counts: force cold starts, then verify the model from provider events. The runner has `--expected-model` (required) and `--model-verification cloudwatch|asserted`; `cloudwatch` needs `--model-verification-ref`, and `asserted` labels an unverified arm honestly. The workspace has `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` and `appconfig_snapshot.py` for the evidence (their existence was confirmed at the time of writing; options are in Appendix C). Case Q: a comparison arm never ran the new model because the change had not reached the warm container; the arm was void.

## What a new country needs (series guidance)

| # | Item | Note |
|---|---|---|
| 1 | A project folder with project file, README, example profile, config folders | Data classification, lanes and secure mounts go in the project file |
| 2 | A dataset family and country folder, one frozen version with hashes | No tool creates the root version of a new dataset (page 3) |
| 3 | A converter from the business unit's spreadsheet to the two-row file | Record unmatched rows and unavailable fields; never score missing ground truth as zero |
| 4 | A policy with metadata skip columns and per-category applicability | Read the evaluated-field count |
| 5 | A lane adapter and a runner with a hard project-id check | Pass the country explicitly everywhere (page 5) |
| 6 | An answer to "how do I know which model served this run" | Cache behaviour, cold start, verification |
| 7 | A decision on drift: the sync check does not cover the new project | A separate decision, not automatic |
| 8 | Gates and a stop rule, written before the first iteration | Small categories make per-category gates advisory |

Do not copy the JP bundle path to a country whose service keeps its model and prompt elsewhere; PH has no local bundle on purpose.

## Classification onboarding

Classification onboards a label set, not a field schema. Everything below was read in `docs/guide/forms-datasets.md` and the code it names.

| Piece | Fact |
|---|---|
| Dataset | One folder, `ocr_eval_mlflow/datasets/vision_document_ocr/jp/classification/`: `input/<internal_code>/<file>`, `ground_truth/labels.csv`, and the tracked ledger `bu_cases.json` (hashes and codes, no values). No versions or snapshots |
| Labels | Columns exactly `file, class_code, internal_code, source, ticket, sha256, added_date`; `internal_code` is the scored label; the label of a document is the folder it sits in |
| Sources | `source` says where a document came from; ticket documents use `bu_case`; results are reported per source |
| Run | `scripts/run/run_classification.py` (options include `--dataset-dir`, `--source`, `--exclude-source`, `--profile`, `--service-repo`, `--output-dir`, `--dry-run`, `--mlflow`); the service's own code classifies, the harness labels, scores and tracks |
| Endpoint check | `scripts/run/classification_endpoint_check.py --env dev\|uat\|prod`: submits documents to the deployed endpoint and exits 1 on any miss or error; `--dry-run` sends nothing; production needs `--allow-prod` |
| Metrics | Confusion and accuracy per source; never mixed with field accuracy |

Order (series guidance): labels first (folder equals label), then a `--dry-run`, then a run, then the endpoint check after a deploy.

Two limits to state honestly:
- The harness is JP-bound by default: the default dataset is the JP classification folder and the default service repository is the checkout in this workspace. A new country passes `--dataset-dir` and `--service-repo` and brings its own labels. At the time of writing there is no PH classification dataset; PH categories come from the folder, and a wrongly classified PH document is a classification case, not a ground-truth edit.
- The endpoint client has two generations of the result endpoint, set per environment in a table in `classification/endpoint.py` (at the time of reading: dev on the newer one, uat and prod on the older). A wrong generation reports `generation_mismatch`, never a wrong class (Case DR). Read the table before you trust a pass or a fail.

BU-confirmed misclassifications are added with the case tool (`cls-promote`, then `cls-verify`; a document already present becomes a BU case with `cls-adopt`). The confirmation rule is the same as for extraction. These commands come from the guide; the case tool itself was not opened for this page.

## Honest limits

| Limit | Meaning |
|---|---|
| PH has no automated drift check | A green sync check says nothing about PH (page 5) |
| Gates are a proposal | A human tunes them; they are not repository law |
| Per-category numbers are coarse | 3 to 5 documents per category |
| PH new-category onboarding is only partly traced | It touches configuration, a prompt table and a dataset; the whole path was not traced for this page |

## Key takeaways

1. A second country keeps the ground-truth contract, the journal and the stop rule; it changes the lane, the scoring plugin, the config store and which checks are automated.
2. PH runs only against the deployed service, with a hard project-id check, an explicit frozen version and a model-verification option.
3. A cached configuration means a deployed version is not proof of the model that answered (Case Q); verify before an arm counts.
4. Category counts and gate values are time-sensitive; the sources disagree, so re-count and date them (Case DP, Case DQ).
5. Classification onboards labels per source; its defaults are JP-bound and the endpoint client has two generations (Case DR).

---

Related: [[6. Iteration, Journals and the Stop Rule]] | [[8. Case Studies: Onboarding Surprises]] | [[Appendix C: Command Reference]] | [[Appendix E: Ownership and File Map]]

Navigation: Previous: [[6. Iteration, Journals and the Stop Rule]] | [[Home]] | Next: [[8. Case Studies: Onboarding Surprises]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Onboarding Surprises

# 8. Case Studies: Onboarding Surprises

Navigation: Previous: [[7. A Second Country and Classification: What Changes]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]

---

**Time:** 10 minutes.
**Say this:** "Each case is a surprise that cost an iteration or a deploy, told without values. Look for the unchecked assumption in each one, and for the cheap early check that would have found it. The cases come from local knowledge notes and the repository documents; where a story comes only from an older note, the case says so."

## How to read the cases

Each case has the same parts: what happened, what it cost, the cause, the lever or rule, and where the series uses it. Letters are anonymised; no ticket, job or document value appears. Numbers are rounded and come from a local note at the time of writing unless a case says otherwise. Cases are grouped by the lifecycle step where the surprise showed up.

| Group | Cases |
|---|---|
| Ground truth and review (steps 0 and 1) | DA, DN |
| Layout and regions (step 6) | Z |
| Iteration and stop (steps 6 and 7) | DC, DO |
| Graduation (step 8) | DE |
| Pins and the service side (steps 10 and 11) | DP |
| A second country and classification | DQ, Q, DR |

## Ground truth and review

### Case DA: the last mismatches were not all the model's

- **What happened.** After many iterations, a review of one form's remaining mismatches found mostly genuine misreads, a few suspected ground-truth problems, one systematic misread from a single scan, and schema limits (one field holding several dates).
- **Cost.** Effort spent on points the model could not fix; the suspected ground-truth items went to the data owner.
- **Cause.** The assumption that every mismatch is a model error.
- **Lever or rule.** Reopen the source image for each mismatch; send suspected ground-truth problems to the owner; a frozen ground truth is corrected only by a new version.
- **Used on.** Pages 1, 2, 4, 6, 10.

### Case DN: a self-authored ground truth was the error

- **What happened.** One form's ground truth had been written by a reviewer from the documents themselves. The first baseline looked high, and the few mismatches were all errors in that authored ground truth, found by reopening the source image. After the fixes the small set scored fully.
- **Cost.** Small, because the images were reopened before any lever was pulled.
- **Cause.** A pseudo-ground-truth is a model of the document, not an independent expectation.
- **Lever or rule.** Reopen the image for every mismatch before deciding which side to fix; say in the plan whether the ground truth is independent.
- **Source note.** From an older note of the retired repository; not re-verified in the current workspace.
- **Used on.** Pages 8, 10.

## Layout and regions

### Case Z: a region calibrated on one layout failed on the other

- **What happened.** A form with an old and a new layout had a table region whose edge was calibrated on one layout. On the other, predictions came back empty, not wrong.
- **Cost.** A score drop on part of the set that looked like a model problem.
- **Cause.** One boundary does not fit every layout variant.
- **Lever or rule.** Look for empty values clustered on one layout; widen the overlap of the band generously instead of assuming one box fits all. Check the empty-versus-wrong pattern against the layout suffix of each document.
- **Used on.** Pages 1, 2, 6.

## Iteration and stop

### Case DC: 0.0 points from a parameter nobody read

- **What happened.** A higher image resolution was put in the profile. The result moved by 0.0 points. The whole-document path did not read the value, and the run log still showed the old one.
- **Cost.** An iteration, and a false "converged" signal.
- **Cause.** A parameter present in the profile is not necessarily used by the active path.
- **Lever or rule.** For every changed parameter, find the new value in the run log. If it is absent, the record is void, whatever the code's stop rule says: the code counts a 0.0 as a low gain.
- **Used on.** Pages 1, 5, 6, 10.

### Case DO: a revert and a rebound against the previous record

- **What happened.** A model swap lowered one form by about five points and was reverted. The next iteration (a segmented layout) rose by about seven points against the reverted record, and about one and a half against the best kept run. The form's note says the three-small-gains rule was met at the tenth iteration, below the 95 percent target (Case DH).
- **Cost.** An argument about whether to stop.
- **Cause.** The code compares each record with the previous record, so after a revert the next delta is measured against the reverted run. The note's rows also name levers, not categories, and the journal file is not in the workspace.
- **Lever or rule.** The note and the code reading differ; write the revert in the journal, say which basis you use, and treat a stop that depends on the reading as a human decision with a written reason (page 6).
- **Used on.** Pages 6, 10.

## Graduation

### Case DE: the second lane needed more than the mirror sync

- **What happened.** Adding a focus-crop lane to one form needed a bundle copy, the bundle's hash in the policy, a registration in the source-freeze file, raised bundle counts in several tests and a new hash in the project registry.
- **Cost.** A chain of red checks, each pointing at one forgotten touch point.
- **Cause.** The mirror sync copies service files; it does not know the other places that count or hash bundles.
- **Lever or rule.** Write the maintenance checklist before you graduate; run all test suites after the config edit.
- **Contrast.** In Case DT, a full-page hybrid design was tested against the two-lane design and rejected (about 0.35 points lower on the common fields and about twice the latency); the narrow focus lane was adopted as a candidate.
- **Used on.** Pages 3, 6, 8.

## Pins and the service side

### Case DP: the pin that named the old dataset for weeks

- **What happened.** After a new frozen dataset version replaced the older one, the bug-fix profile, a README, a guide reference and some constants all still named the older version for weeks.
- **Cost.** Runs and statements on a set that was no longer the active one.
- **Cause.** The newest version was remembered or copied by name instead of asked from the parent chain.
- **Lever or rule.** Ask the chain (the listing command), update the active version in the profile, search for the old name, never fix a document by name alone; a pinned older version needs a recorded reason.
- **Used on.** Pages 7, 8, 10.

## A second country and classification

### Case DQ: a frozen PH set and gates that had to be re-based

- **What happened.** A frozen 61-document set replaced a BU-only set as the evaluation set. With 3 to 5 documents per category, one document moves a category by 20 to 33 points.
- **Cost.** Per-category gates would have blocked on noise.
- **Cause.** A gate designed for large strata applied to tiny ones.
- **Lever or rule.** Per-category results are named in the verdict but do not block; the hard gates use the mean and the worst repeat over repeats; the gates are a proposal until a human tunes them.
- **Used on.** Pages 7, 8.

### Case Q: the arm that never ran the new model

- **What happened.** A model-comparison arm was run after a configuration change that had been deployed. The service reads its configuration once per warm container, so the arm served the old model.
- **Cost.** A void arm and the time of the repeats.
- **Cause.** A deployed version was taken as proof of the served model.
- **Lever or rule.** Force cold starts, verify the model from provider events, and label an unverified arm `asserted` in the runner.
- **Used on.** Pages 7, 8.

### Case DR: a wrong client generation is not a wrong class

- **What happened.** The classification endpoint client has two generations of the result endpoint, set per environment. On an environment that lacks the newer one, a unified-style request gets an extraction answer without a class.
- **Cost.** None as an incident: the client reports `generation_mismatch` instead of a miss. This is a design case, not a failure.
- **Cause.** The deployment of the newer endpoint is per environment.
- **Lever or rule.** Read the environment table before you trust a pass or fail; keep confusion metrics apart from field accuracy.
- **Used on.** Pages 7, 8.

## Case index

Every letter used on pages 1 to 10, with the pages where it appears. Page 8 is listed for every letter because this index sits on it. The appendices cite some of the same letters and are not counted here.

| Letter | One-line story | Pages |
|---|---|---|
| DA | The last mismatches of one form were not all the model's: misreads, suspected ground-truth issues, a systematic misread, schema limits | 1, 2, 4, 6, 8, 10 |
| DB | The ground truth carried a constant document-type value on every row; it was pinned in postprocessing, not prompted | 2, 4, 6, 8, 9, 10 |
| DC | A resolution value in the profile showed 0.0 points because the path never read it | 1, 5, 6, 8, 9, 10 |
| DD | Two forms were renamed to match the deployed document type; keys in several stores moved; clean cutover | 3, 5, 8 |
| DE | A second lane needed bundle copy, hash, source-freeze registration, test counts and a registry hash | 3, 8 |
| DF | A field was split in two across many places; a wholesale profile copy dropped a production-only setting | 4, 5, 8 |
| DG | A name-spacing convention of the ground truth was handled by an evaluator rule, not postprocessing | 4, 6, 8 |
| DH | Ten iterations took one form from about 65 to about 92.5 percent; the note records the streak rule as met below target | 2, 6, 8, 10 |
| DN | A self-authored ground truth: the mismatches were its own errors (older note) | 8, 10 |
| DO | A model swap lowered a form and was reverted; the next delta was against the reverted record | 6, 8, 9, 10 |
| DP | After a new frozen version, pins and constants named the older set for weeks | 7, 8, 10 |
| DQ | A frozen PH set replaced a BU-only set; gates re-based for tiny categories | 7, 8, 9 |
| DR | A wrong classification client generation reports generation_mismatch, not a wrong class | 7, 8 |
| DT | A full-page hybrid design was rejected for the two-lane design: slightly lower common accuracy, about twice the latency | 6, 8 |
| AI | "Leave the other layout empty" had no effect; the layout was computed from another field | 1, 2, 6, 8, 9 |
| Z | A region boundary tuned on one layout failed on another | 1, 2, 6, 8, 9 |
| AJ | A new form pushed with the profile script only; the first job failed on a missing feature config | 1, 3, 8, 9, 10 |
| X | Full-width versus half-width characters fixed by a deterministic rule, not wording | 2, 6, 8 |
| C | A regression case scored zero fields because the policy skipped them | 4, 8, 10 |
| AU | The harness rendered images larger than production did | 5, 8 |
| Q | A configuration read once per warm container; the arm never ran the new model | 7, 8, 9 |

## What the cases have in common

| Surprise | Unchecked assumption | Cheap early check |
|---|---|---|
| DA, DN | Every mismatch is a model error | Reopen the image |
| Z | One calibration fits all layouts | Empty values by layout |
| DC | A profile value is used | Find it in the run log |
| DO | The delta is against the best run | Read the code and write the basis |
| DE | The sync copies everything | A written touch-point list |
| DP | The newest version is the one I remember | Ask the chain, search the old name |
| DQ | Gates scale to tiny strata | Count documents per stratum |
| Q | A deployed config is the served config | Cold start and verify |
| DR | A failed check means a wrong answer | Read the environment table |

## Key takeaways

1. Most onboarding surprises are one unchecked assumption: that the mismatch is the model's, the layout is uniform, the parameter is used, the pin is current, the config is the served one.
2. The cheap checks are a few minutes each: reopen the image, look at empties by layout, find the value in the log, ask the chain, verify the served model.
3. The stop rule has a caveat (the delta is against the previous record); a stop that depends on the reading needs a written reason.
4. Graduating, renaming and splitting touch many stores; list the touch points before you start.
5. Small strata and small sets make gates and percentages coarse; say the set size next to every number.

---

Related: [[1. Why Onboarding Takes Longer Than Expected]] | [[6. Iteration, Journals and the Stop Rule]] | [[9. Workshop: Paper Exercises]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. A Second Country and Classification: What Changes]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Workshop: Paper Exercises

# 9. Workshop: Paper Exercises

Navigation: Previous: [[8. Case Studies: Onboarding Surprises]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 20 minutes (estimate).
**Say this:** "Six exercises, all on paper, all with invented data. No laptop, no repository. Each one trains one habit from the earlier pages: read the ground truth, audit the defaults, pick the cheapest lever, apply the stop rule as the code does, plan a new country, and know who owns a file. Work alone for two minutes, compare in pairs, and only then look at the answer key. The answers are not on this page."

## How to run it

| Item | Choice |
|---|---|
| Format | Pairs, one handout per pair. A group of up to 12 works in one room |
| Rhythm per exercise | 1 minute alone, 1 to 2 minutes in pairs, then one pair reports; the facilitator does not reveal the answer yet |
| Answers | [[Appendix F: Workshop Exercise Answer Key]], handed out after exercise 6, or kept for self-study |
| Data | Every table, file, name and number below is invented: SIMULATION. None of it is a repository value |
| Core path | Do only exercise 4, journals 4A and 4D (about 5 minutes, estimate). The full workshop is the extended path |
| Rules used | The loader contract (page 4), the audit classes (page 5), the stop rule as the code computes it (page 6) |

| Exercise | Topic | Time (estimates) |
|---|---|---|
| 1 | Derive a schema from a two-row ground-truth header | 3 min |
| 2 | Spot the hardcodings in a run sheet | 3 min |
| 3 | Choose the next lever from a symptom table | 3 min |
| 4 | Stop or continue, with a revert-and-rebound trap | 6 min |
| 5 | Plan a new-country project skeleton | 3 min |
| 6 | Who owns which file | 2 min |

Exercise 4 often needs 8 to 10 minutes with a room new to the rule; the core path (4A and 4D, 5 minutes) is realistic only if the delta column is pre-printed or the facilitator walks the first journal.

## Exercise 1: derive a schema from a two-row ground-truth header (3 minutes)

**Goal.** Read a ground-truth file before writing any schema, and predict what the strict loader does with it.

**Materials (SIMULATION).** Four documents. Row 1 holds the labels, row 2 the field keys. The last column has a label and no key.

```
File,Form title,Holder name,Holder name (reading),Issue date,Issue date (as printed),Remark,Status
FileName,formTitle,holderName,holderNameReading,issueDate,issueDateRaw,remark,
a.jpg,Sample form,Name A,Reading A,2020-03-01,R2.3.1,,ok
b.jpg,Sample form,Name B,Reading B,2021-07-15,R3.7.15,,ok
c.jpg,Sample form,Name C,Reading C,,,,ok
d.jpg,Sample form,Name D,Reading D,2019-12-31,H31.12.31,see note,ok
```

**Steps.**
1. Label every column: file key, constant, scored candidate, shadow field, sparse optional field, or label-only.
2. Predict the result for the last column with the loader's default settings, and with `drop_unkeyed_columns` switched on.
3. Predict the outcome if a ninth column also had a label and no key.
4. Predict the error for each of four damaged files: (a) the third data row has one cell fewer; (b) `a.jpg` appears twice; (c) the label row has fewer cells than the key row; (d) the label row is deleted, so one header row remains above the data.
5. Write the list of schema fields you would hand to the next lifecycle step.

**Think about.** What would you ask the consuming team about the printed-date column? What does a constant column change about the prompt?

## Exercise 2: spot the hardcodings (3 minutes)

**Goal.** Find the default that answers the first project's question. Page 5 has the classes.

**Materials (SIMULATION).** A run sheet for an invented country X. The commands are shapes, not copies of real command lines.

| # | Line in the run sheet |
|---|---|
| R1 | Scaffold command with the form, short name, dataset name, version and profile options; no country option |
| R2 | "The scaffold printed the bundle path, so the bundle file exists" |
| R3 | Matrix run with `--input-root` and `--forms`; no project config, no `--country` |
| R4 | The project sync check prints PASS, noted as "country X config is in sync" |
| R5 | Release validation run with no manifest option: PASS |
| R6 | Profile resolution changed from 150 to 200; delta 0.0 points; the log line still shows 150 |
| R7 | Classification dry run with no dataset option and no service-repository option: 40 documents planned |
| R8 | PH-style matrix run: project-id variable set to the project's own id, explicit dataset version, model-verification option set |
| R9 | First generated report shows another form's field names in the headline |

**Steps.**
1. For each line write either the hidden assumption or "no assumption".
2. For each assumption name the evidence you would read before trusting the line.
3. Note one line where the right fix is not a command option but a sentence in the plan.

**Think about.** Which of these produce a plausible number instead of an error? Which look green because of what they do not cover?

## Exercise 3: choose the next lever from a symptom table (3 minutes)

**Goal.** Use the cheapest-lever table on page 2 and the eight approach categories on page 6.

**Materials (SIMULATION).** A 20-document baseline of an invented form. All fields are scored with the default policy.

| # | Field | Observation |
|---|---|---|
| S1 | `memoText` (handwritten) | Three repeats of the same document give three different readings; no prompt change altered the mismatch count |
| S2 | `holderName` | 9 of 20 differ from the expected value only by one space; the images show no gap |
| S3 | `issueDate` | 5 wrong, all with the era-year read as another year; the schema already has `issueDateRaw`, and the raw value is correct in 4 of the 5 |
| S4 | `fieldOld` | Filled on 8 documents of the new layout although the prompt says to leave it empty; mismatch count before and after the instruction is identical |
| S5 | `optionalCode` | 6 empty predictions, all on documents whose names end in `_old`; no wrong value anywhere else |
| S6 | `postalLine` | Resolution raised in the profile; result delta 0.0; the run log shows the old value |

Default policy: exact match is strict equality (relevant to S2).

**Steps.**
1. For each symptom choose the lever to try first and one of the eight approach categories.
2. Write the check you would run before spending an iteration.
3. Mark any symptom that is not a lever at all, and say what you would do instead.
4. For the symptom you would fix in the evaluator policy, say what the journal number will show.

**Think about.** Which symptom would you hand to the data owner? Which one ends in an honest limit?

## Exercise 4: stop or continue (6 minutes)

**Goal.** Apply the stop rule exactly as the code computes it. Page 6 states it.

**Materials (SIMULATION).** Four journals. Each record shows the exact accuracy and the approach category. The delta is always against the previous record.

| Journal | Records |
|---|---|
| 4A | v1 70.0 baseline; v2 88.0 postprocess_normalization; v3 95.0 routing_logic; v4 95.4 segmentation |
| 4B | v1 70.0 baseline; v2 71.0 postprocess_normalization; v3 72.5 routing_logic; v4 74.5 segmentation |
| 4C | v1 70.0 baseline; v2 71.0 postprocess_normalization; v3 72.0 postprocess_normalization; v4 72.5 routing_logic; v5 73.0 segmentation |
| 4D | v1 60.0 baseline; v2 75.0 postprocess_normalization; v3 76.5 routing_logic; v4 71.0 model_swap (reverted afterwards); v5 77.5 segmentation; v6 78.0 rendering_resolution; v7 78.6 evaluation_scoring_rule; v8 79.0 date_extraction_redesign |

**Steps.**
1. For each journal write the delta of every record and the decision the code gives after each record: continue, stop on the accuracy target, or stop on the low-gain streak.
2. For 4D, write what a person would conclude at v5 who compares every step with the best kept run instead of the previous record.
3. For 4D, name the first record at which the code stops, and the three records that cause it.
4. For 4C, say why v4 does not stop although every delta is small.

**Think about.** Who writes the stop decision in the journal, and on what basis? What would you put in the journal after the revert at v4?

## Exercise 5: plan a new-country project skeleton (3 minutes)

**Goal.** Order the work for a second country and say what you must not do. Page 7 lists what a new country needs.

**Materials (SIMULATION).** Country X, two ID document types, 6 documents per type. The business unit gives a spreadsheet of expected values. The service is reached only over HTTP. Its model and prompt live in the service's own configuration. Fourteen candidate actions:

| Card | Action |
|---|---|
| A | Create the project folder with its project file: country, lanes, data classification, mounts |
| B | Write a converter from the spreadsheet to the two-row ground-truth file |
| C | Copy a first-country bundle into the project config as the default bundle |
| D | Create the dataset folder under the right family and country; freeze one version with hashes |
| E | Add the new document types directly on the service repository's `develop` branch |
| F | Write the evaluation policy: metadata skip columns, per-category field applicability |
| G | Run the sync check and report its PASS as proof that country X is in sync |
| H | Write the runner with a hard project-id check and an explicit dataset version |
| I | Run three repeats, then call the baseline approved |
| J | Write the stop rule and the gates before the first iteration |
| K | Add the folders and scripts to the workspace map and the scripts catalog |
| L | Decide how you will know which model served a run |
| M | Put the spreadsheet and the documents into git next to the dataset folder |
| N | Ask the consuming team which fields they really use |

**Steps.**
1. Sort the cards into "do", "do later" and "do not".
2. Put the "do" cards in order and name the owner of each (evaluation repository, project folder, service repository, or the user).
3. For every "do not" card write the reason in one sentence.

**Think about.** Which card is a decision, not a task? Which check would stay silent about country X?

## Exercise 6: who owns which file (2 minutes)

**Goal.** Know where a file lives, who changes it and whether it has history.

**Materials (SIMULATION).** Eight files of an invented form `form_f`.

| # | File |
|---|---|
| F1 | The deployed bundled profile of `form_f` |
| F2 | The feature config of `form_f` for country X |
| F3 | The evaluation policy sidecar `form_f.v2.json` |
| F4 | The `form_f` entry in the form registry |
| F5 | The ground-truth CSV of the first dataset version |
| F6 | The official release manifest of the first frozen release |
| F7 | The per-form knowledge note |
| F8 | The bug-fix profile that holds real environment identifiers |

**Steps.**
1. For each file write the owner folder, whether the repository tracks it, and how it changes (by hand, by script, by pull request).
2. Mark the files with no git history.
3. Mark every file that has a copy or mirror elsewhere, and name the script that checks each copy.

**Think about.** Which of these would you never paste into a chat or a ticket?

## Facilitation notes

- Pre-print the tables, not the answers. Give each pair a pencil, not a laptop; the point is to reason from the rule.
- In exercise 1 listen for "the loader will ignore it" about the blank key. The default is not to ignore. For the constant column, remind them that a constant is pinned in postprocessing, not prompted (Case DB).
- In exercise 2 ask "plausible number or error?" for each line; the dangerous ones return a number.
- In exercise 3 let the pairs argue about S3 and S6 before you say anything. Remind them that a lever needs evidence first (Case DC). S4 repeats the instruction that had no effect (Case AI) and S5 is the empty-on-one-layout pattern (Case Z).
- In exercise 4 make people write the delta column. Most mistakes come from comparing with the best run (Case DO) or from counting categories wrongly.
- In exercise 5 insist on the "do not" reasons. A smoke or a green sync check is not approval, and nothing here replaces the service owner's pull request. Card L is Case Q (the served model is not the deployed one), and with 6 documents per type the percentages are coarse, as in Case DQ.
- In exercise 6, F2 is the file whose absence made the first job of a new form fail after a profile-only push (Case AJ).
- Keep time. If the room runs late, drop exercise 6 and hand it out as homework. Ask a PM to report exercise 5, a QA colleague exercise 4, an engineer exercise 1, a director exercise 6; everyone should be able to say why in one sentence.
- Never replace the invented values with real ones, and never bring real documents or expected values to the workshop.

## Key takeaways

1. The loader contract is concrete: unique keys, a file key, equal row lengths, and a default that keeps label-only columns until you switch them off.
2. A hardcoding returns a plausible result for the wrong world; ask what each green line does not cover.
3. A lever needs a symptom and evidence first; some symptoms are not levers (a dead parameter, a perception limit).
4. The stop rule compares each record with the previous record, so a revert and a rebound can break a streak a human would count (Case DO).
5. A second country keeps the discipline and re-plans the machinery; know the owner of every file before you edit it.

---

Related: [[8. Case Studies: Onboarding Surprises]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix F: Workshop Exercise Answer Key]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[8. Case Studies: Onboarding Surprises]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need the whole lifecycle tomorrow. You need eight habits and one page of paper: open the ground truth first, pass every choice explicitly, get a baseline, keep a journal, write the stop rule before you start, reopen the image for every mismatch, check both service stores, and write down what each green check does not cover. The tools make it faster; the habits make it correct."

## Eight rules, no tooling

| # | Rule | Check that it was done | Case |
|---|---|---|---|
| 1 | Read the ground truth before you write the schema | The plan lists the columns, the constants, the sparse columns and the layout-exclusive fields | Case DB |
| 2 | Pass every choice explicitly: country, dataset, project, version, service repository | The command line is written in the plan | Case DC |
| 3 | Get one honest baseline before any lever | One run, with its set size and denominator | Case DH |
| 4 | One lever per iteration, one record per iteration, an allowed category for each | A journal with hypothesis, category and number | Case DO |
| 5 | Write the stop rule first: above 95 percent exact, or at least 4 records whose last three each gain under 2 points with three different approach categories | The rule is in the plan, with the set size next to it | Case DH |
| 6 | Reopen the source image for every mismatch before deciding which side is wrong | Each mismatch has a one-word verdict: model, ground truth, schema or scoring | Case DA, Case DN |
| 7 | Treat the service as a second place with a second store; push nothing without both, and run one real job | A real job result is attached | Case AJ |
| 8 | Write down what each green check does not cover | One line per check in the plan | Case C |

## The one page

Copy this into a text file or a Notion page. Fill it before the first run and update it at every record. The fields are series guidance, not a repository format.

```
Form / country:            <name> / <country>
Documents and set size:    <n> documents, <n> scored fields; denominator = <fields or documents>
Ground truth file:         <path>   read on <date>
Columns: file key / metadata / constants / sparse / layout-exclusive: <lists>
Explicit choices:          country=<x> family=<x> project=<x> version=<x> service repo=<x>
Baseline:                  <number>, run <id>, <date>
Stop rule:                 above 95 percent exact, or at least 4 records whose last three each gain under 2 points with three different approach categories
Journal (one line each):   v<N> | <category> | <hypothesis> | <exact %> | <delta> | <log shows the change? y/n>
Mismatch verdicts:         <field/doc>: model | ground truth | schema | scoring
Checks and what they do not cover: <check>: <not covered>
Service side:              profile pushed? feature config pushed? one real job? <y/n each>
Decision:                  stop / continue, by whom, why, date
```

## If you have the tools

The minimum version maps onto the workspace tools without changing the habits.

| Habit | Tool (verified to exist; see Appendix C) |
|---|---|
| Read the ground truth | The strict loader; the metadata-only audit in the workbench |
| Journal and stop rule | `record_iteration.py` (the code fills the delta and the decision) |
| Explicit choices | The scaffold's options and the runner's options |
| Frozen dataset | The dataset tool for child versions (it cannot create a root version) |

Case DP shows the cost of an unchecked pin: after a new frozen version, the profile, a README and some constants kept naming the old dataset for weeks. Case C shows the cost of an unread check: a regression case passed while scoring zero fields.

## What this approach is not

| It is not | Why |
|---|---|
| An approval | A smoke, one document or a local run is never DEV, UAT or production approval; approval is a separate decision with its own evidence |
| A statistical result | A five-document smoke is directional; with 12 marked documents one document is about 8 points |
| A replacement for the business unit | It does not say which fields the consumer needs; ask for that list at intake |
| A deployment procedure | The service side moves by pull request, and a database push is asked before it is done |
| A guarantee of a correct ground truth | It tells you to reopen the image; it cannot fix a wrong label, and a frozen ground truth is corrected only by a new version |
| A rule set the repository enforces | Series guidance (the eight habits) is not repository law; the stop rule, the loader contract and the allowed categories are |

## When this is overkill

- A throw-away proof of concept with a handful of documents that nobody will deploy or maintain does not need a release ledger, a registry entry, a project copy or an MLflow run per iteration. A flat folder, a ground truth whose mismatches you verify against the images, and one baseline run can be enough; an older note describes such a case where the first mismatches were all errors of a self-authored ground truth (Case DN; the note is from the retired repository and was not re-verified).
- A one-hour question ("does this model read this field at all?") needs one run and one sentence, not a journal.
- Skip the full lifecycle until one of three things is true: the form will be deployed, a business unit will report bugs on it, or a second person will continue the work. Then the minimum version above is the floor, and the lifecycle on page 3 is the next step.

## Upgrade path

| When | Add |
|---|---|
| The form goes to a service | Pages 3 and 5: both stores, the service pull request, the hardcoding audit |
| More than one person iterates | The journal tool and the stop rule in code (page 6) |
| A business unit reports bugs | A frozen dataset with child versions (page 4) and the bug-fix workflow |
| A second country | Page 7: the lane, the plugin, the config cache, the drift decision |
| A classification need | Page 7: labels per source and the endpoint check |

## Key takeaways

1. Eight habits and one page are enough to avoid the five onboarding surprises; tools make them cheaper, not different.
2. Write the stop rule and the set size before the first run, and use the journal for every change.
3. Reopen the image for every mismatch; write down the verdict.
4. Write down what each check does not cover; a check covers only what it names.
5. Use the minimum version for throw-away work and the lifecycle for anything deployed, reported on or shared.

---

Related: [[1. Why Onboarding Takes Longer Than Expected]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix A: Templates]] | [[Appendix D: Onboarding Checklist]]

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to plan a form or country onboarding, record what a ground-truth file contains, derive a schema, audit a new form for hardcodings, write one iteration record, write down a stop or continue decision, or lay out a project for a new country. Fill every `<placeholder>`. Never invent a value: a count or hash that a script printed is marked `[MEASURED]`, a rule that comes from the code, a test or a repository document is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a statement we could not verify is `[HYPOTHESIS]`, and an invented example is `[SIMULATION]`. All seven templates are guidance of this series, except where a line carries the repository tag. The repository has its own templates beside the data (the dataset templates folder, the project's release templates, the PH prompt-iteration templates, the knowledge templates under `docs/templates/knowledge/`); these templates are built to sit beside them, not to replace them. Never put document values, customer data, job ids, ticket ids, account ids, table, bucket or log-group names, or host names into a filled template that leaves your machine. Counts, hashes, field names and aliases such as `doc-A` are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count, a size or a hash that a script printed, copied with the command that printed it | The person who ran the command |
| `[REPOSITORY RULE]` | A rule written in code, a test or a repository document; copy it, do not edit it | Copy from [[Appendix D: Onboarding Checklist]] |
| `[GUIDANCE]` | Advice of this series; a team may change it | The owner of the onboarding |
| `[HYPOTHESIS]` | A statement not verified, with the check that would settle it | Leave the marker until the check is done |
| `[SIMULATION]` | An invented value that shows how a field is filled | Anyone, never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one onboarding: the onboarding plan (1) is written first, the ground-truth intake record (2) when the file arrives, the schema derivation sheet (3) before any schema is written, the hardcoding audit sheet (4) before the first run, the iteration journal entry (5) after every iteration, the stop-rule decision record (6) when the loop ends, and the new-country project skeleton (7) only when the work is a second country, not a second form.

Keep filled templates next to the form's local knowledge file (local and git-ignored). They are not a repository format: the machine-readable records are the journal file (template 5 maps onto it) and the dataset manifests.

## 1. Onboarding plan

One page, written before the first run, kept up to date. It is the page that a director, a PM and an auditor can read. `[GUIDANCE]`

```markdown
# Onboarding plan: <form or document family>, <country>

Owner: <name>     Opened: <date>     Last updated: <date>
Scope: <one form | several forms | a new country | classification only>
Consumer: <team that uses the fields>   Fields the consumer really uses: <list asked at intake | not asked yet>
Decisions that are the user's (empty values, types, behaviour for stored jobs): <list> -> asked on <date>, answer <text>

## Inputs
| Item | State | Evidence |
|---|---|---|
| Source documents | <n> documents, channel <approved channel> | intake record (template 2) |
| Ground truth | <file>, independent? yes | no (authored by <role>) | intake record |
| Field-definition sheet | present | absent; remarks column read? yes | no | schema sheet (template 3) |

## Explicit choices (written, not defaulted)  [REPOSITORY RULE: defaults answer the first project's question]
country=<x>  dataset family=<x>  dataset=<x>  version=<x>  project id=<x>  service repository=<x>  lanes=<list>

## Steps (see Appendix D for the evidence that closes each)
| # | Step | Owner | Planned | Done | Evidence |
|---|---|---|---|---|---|
| 0 | Intake | <name> | <date> | | |
| 1 | Read the ground truth | <name> | | | |
| 2 | Scaffold | <name> | | | |
| 3 | Draft bundle and policy | <name> | | | |
| 4 | Sync the project copy | <name> | | | |
| 5 | Baseline run | <name> | | | |
| 6-7 | Iterate, stop or continue | <name> | | | |
| 8 | Graduate if needed | <name> | | | |
| 9-10 | Freeze, register, pin | <name> | | | |
| 11 | Service side (pull request, approved pushes) | <service owner> | | | |
| 12 | Knowledge, map, catalog | <name> | | | |

## Stop rule, written before the first run
Above 95 percent exact, or 4 or more records whose last three each gain under 2 points with three different approach categories. [REPOSITORY RULE: iteration.py]
Set size: <n> documents, <n> scored fields; denominator = <fields | documents>. One document moves the result by about <100 / n> points [MEASURED by arithmetic].

## Known tool gaps that apply  [REPOSITORY RULE as stated on page 3]
- [ ] The scaffold does not write the bundle; plan: draft locally, deploy by pull request, then mirror [GUIDANCE]
- [ ] No tool creates the root version of a new dataset; plan: <how the first version and its lineage start; owner asked on <date>>
- [ ] The sync check covers one project; for this project drift is checked by: <hand check | not checked>
- [ ] Release tooling covers four JP forms; for this form: <what replaces it>

## What this plan does not cover
<for example: no approval claim; a smoke is not approval; the service deploy is a separate release>
```

Notes:
- The set-size line exists because the stop rule reads percentages, and a percentage on a small set is coarse (Case DH, page 6).
- "Decisions that are the user's" is a repository rule of the shared instructions; the answers are recorded, not assumed.
- The two-row ground-truth file and the manifest loader are the contract; the plan only says where the file is.

## 2. Ground-truth intake record

Written when a ground-truth file or a document batch arrives. It holds counts, hashes and names only. `[GUIDANCE]` built on the dataset intake checklist `[REPOSITORY RULE]`.

```markdown
# Ground-truth intake record: <form>, <country>, <date>

Received from: <role or team>     Channel: <approved channel>     Received: <date>
Stored at: <path under the git-ignored input and ground_truth folders>  (never in git)

## Documents
| Check | Result | Evidence |
|---|---|---|
| Count of documents | <n> [MEASURED] | file listing |
| SHA-256 and size recorded for every file | yes | no | <source mapping or manifest file> |
| Duplicate check by hash against existing versions | <n> duplicates | <command or file> |
| Extension and real format agree (extensionless objects renamed by real format, never converted) | yes | no | <note> |
| Category or form assigned | <how> | wrong category = a classification case, not a ground-truth edit |
| Layout variants present (old / new, scan / photo) | <list> | <how found> |

## Ground-truth file
| Check | Result | Evidence |
|---|---|---|
| Two header rows (labels, then field keys) | yes | no | strict loader result |
| Keys unique, `FileName` present, equal row lengths | yes | no | loader error text if no |
| Encoding | UTF-8 with or without BOM | <note> |
| Rows (data) | <n> [MEASURED] | metadata-only audit output |
| Unkeyed (label-only) columns | <n> | decision: drop with the loader option | keep |
| Confirmed by | <BU | owner | self-authored> | if self-authored: pseudo-ground-truth, every mismatch re-checked against the image (Case DN) |
| Unknown cells left empty; an expected blank is a valid value | yes | no | |
| Scope file needed (partial confirmation per document) | yes | no | `ground_truth_scope.json` |

## Metadata-only audit
Command: `ocr_eval_workbench/scripts/audit_gt.py --gt-csv <file> [--required-field <key> ...]`  (prints shape and coverage, no cell values)
Output saved as: <file name>

## Findings that change the next step
| Finding | Count | Consequence |
|---|---|---|
| Constant column (same text on every row) | <n> | pin in postprocessing, not prompt (Case DB) |
| Sparse column (empty on most rows) | <n> | optional field, or layout-exclusive; read the remarks column |
| Shadow or raw column | <n> | scored or not is a policy choice |
| Column name differs from the schema name | <n> | key map in the policy (Case DF: a split field kept the old combined column name) |
| Spacing or width convention | <describe, no values> | evaluator policy, not postprocessing (Case DG, Case X) |

## Open questions to the data owner
| Question (no values) | Asked on | Answer |
|---|---|---|
| <question> | <date> | <answer> |
```

Notes:
- A frozen ground truth is never edited. A correction found later goes to a new child version with a recorded reason `[REPOSITORY RULE]` (page 4).
- Counts go in chat, tickets and knowledge notes; values never do `[REPOSITORY RULE]`.

## 3. Schema derivation sheet

Filled from the real key row, never from a field list. It becomes the schema, the key map and the scoring decisions. `[GUIDANCE]`

```markdown
# Schema derivation sheet: <form>

Ground-truth file: <path>   read on <date>   keys in row 1: <n> [MEASURED]
Field-definition sheet used: yes | no     Remarks column read for layout-exclusive fields: yes | no
Consumer's list of fields in use: <list | not asked>

| Column (row 0 label) | Key (row 1) | Kind | Seen in rows | Schema name | Scored? | Where the rule lives | Case |
|---|---|---|---|---|---|---|---|
| <label> | `FileName` | file key | <n> | not a field | no | loader: the file key is never a field | |
| <label> | <key> | constant tag | same text on <n> of <n> | <name> | <yes | no> | postprocessing pin | DB |
| <label> | <key> | scored field | <n> distinct | <name> | yes | | |
| <label> | <key> | sparse optional | empty on <n> of <n> | <name> | yes | | |
| <label> | <key> | layout-exclusive (<old | new> only) | <n> | <name> | yes | routing signal from another field | AI |
| <label> | <key> | shadow raw field | <n> | <name>Raw | <policy choice> | policy | |
| <label> | <key> | metadata | <n> | n/a | no | `gt_skip_columns` | |
| <label> | (blank) | label-only | <n> | n/a | no | loader option `drop_unkeyed_columns` | |

## Policy block (sidecar file in the evaluation repository)
| Key | Value | Reason |
|---|---|---|
| `gt_key_map` | <GT name -> schema name, or empty> | <why the names differ> |
| `gt_skip_columns` | <list> | <why; read fields evaluated after the change> |
| `canonical_name_fields` | <list> | <spacing convention of the GT> |
| `fuzzy_threshold`, `fuzzy_medium_threshold` | <90.0 and 85.0 are the scaffold defaults> | <kept or changed, why> |

## Counts to check  [MEASURED]
Schema fields: <n>   Scored fields: <n>   Shadow fields: <n>   Constants pinned: <n>   Fields evaluated after the policy: <n>
Rule: if "fields evaluated" is lower than "scored fields", find out which column the skip list hides. [REPOSITORY RULE: a skipped column is never scored (Case C)]

## Decisions that need the owner
| Decision | Options | Asked on | Answer |
|---|---|---|---|
| <for example: empty value for a missing optional field> | <option A | option B> | <date> | <answer> |
```

Notes:
- Schema size is a derived fact, not a design choice: one form carried 28 scored fields plus 11 shadow raw date fields `[MEASURED in a local note at the time of writing]`.
- The scaffold writes an empty `schema_fields` list on purpose: the schema comes after the file has been read (page 2).
- Name this sheet "derived from" a real file and a date; a sheet without a file name is a guess.

## 4. Hardcoding audit sheet

Filled before the first run on a new form or country. `[GUIDANCE]` for the audit; the defaults listed are `[REPOSITORY RULE]` as read at the time of writing (page 5). Re-run the search in step 1: files change.

```markdown
# Hardcoding audit: <form or country>, <date>

Repositories and commit state: workspace repo clean? <yes | no>   service repo on `develop`, pulled? <yes | no>
Search done (literal country code, project id, release id, form names): <command> -> <n> hits [MEASURED]

| # | Class | Question | What I found | Explicit value I pass | Evidence | Status |
|---|---|---|---|---|---|---|
| 1 | Country default | Does every command pass the country? | <commands without it> | country=<x> | command line in the plan | open | closed |
| 2 | Dataset family and folder | Is the folder under the right family and country? | <path> | family=<x> | folder listing | |
| 3 | Project constant | Does the sync check take a project argument? | it takes only `--write`; project id and release id are module constants | state in the plan what is not checked | plan line | |
| 4 | Release tooling | Does release validation cover this form? | default manifest is the JP four-form release | <manifest option or own loader> | | |
| 5 | Form assumptions | Does any code assume another form's model, file type or prompt file? | <list> | | first run result | |
| 6 | Dead parameter | Does each changed profile value appear in the run log? | <per change> | | log line | |
| 7 | Identity and keys | Is the form name equal to the deployed document type, in every store? | <stores> | | search for the old name | |
| 8 | Harness parity | Does the harness feed the model what production feeds it? | <image size, resolution, file handling> | | comparison note | |
| 9 | Generated narratives | Does the first report carry another form's wording? | <yes | no> | fix the generator, not the output | | |
| 10 | Classification defaults | Does the run use the JP dataset or the default service checkout? | <yes | no> | `--dataset-dir`, `--service-repo` | | |
| 11 | Scaffold limits | Which of these did the scaffold NOT do? bundle file, policy, knowledge file, project copy, dataset family choice | <list> | | | |

## What each green check covers  [GUIDANCE]
| Check | Passed on | It covers | It does not cover |
|---|---|---|---|
| Sync check for config copies | <date> | the JP project's copies and registry hashes | any other project (page 5) |
| Release validation | <date> | the manifest it was given | forms outside the manifest |
| Mirror test (config mirror byte-for-byte) | <date> | service config files copied into the evaluation repository | a form that is not yet in the service repository |

## Result
Open items that block the first run: <list>   Accepted risks, with owner and date: <list>
```

Notes:
- Row 6 is the cheapest row and the one most often skipped (Case DC): a 0.0 delta with no new value in the log means "dead parameter", not "converged".
- Row 3 is the row that turns "PASS" into an honest sentence: which project the check names.

## 5. Iteration journal entry

One entry per iteration. The machine-readable record is the append-only journal file written by `record_iteration.py`; this template is the thinking you write before you run the command. `[REPOSITORY RULE]` for the fields and the eight categories; `[GUIDANCE]` for the order.

```markdown
# Iteration <v#>: <label>

Date: <date>   Form: <form>   Set: <n> documents, <n> fields; denominator = <fields | documents>
Previous record: <v#>, exact <number> percent     Baseline run key: <key>     This run key: <key>

## Hypothesis (one lever)
Cause class: prompt | schema | image preparation | provider or model | postprocess | ground truth | orchestration
Hypothesis: <one sentence: if I change X, field group Y improves because Z>
Approach category (exactly one of the eight): baseline | postprocess_normalization | routing_logic |
  rendering_resolution | evaluation_scoring_rule | date_extraction_redesign | model_swap | segmentation
Trigger facts (counts and field names, no values): <list>
Change made (one lever): <list of files or settings>

## Evidence that the change took effect
Run log shows the new value? yes | no | not applicable     Line or key: <text, no values>
Mismatch counts before and after for the targeted fields: <n> -> <n>

## Result
exact_pct: <number> (0 to 100)     Delta against the previous record: <computed by the code, do not type it>
Worst fields now (names only): <list>     Regressions on other fields: <list | none>
Guardrails checked: <failed documents, retry rate, latency vs baseline | not applicable>
Convergence decision written by the code: continue | stop_accuracy_target | stop_low_gain_streak

## Revert note (only if this change was reverted)
Reverted? yes | no     Basis I use for the next step: previous record | best kept run     Reason written in the journal: <text>

## Command to append the record
python ocr_eval_mlflow/scripts/run/record_iteration.py --journal <file> --form-name <form> --label "<label>" \
  --hypothesis "<text>" --exact-pct <number> --approach-category <category> \
  --condition-run-key <key> --baseline-run-key <key> \
  --trigger-fact "<text>" --change "<text>" --worst-field <name> --guardrail "<text>"
```

Notes:
- The code assigns the id (`v1`, `v2`, ...), computes the delta against the previous record and fills the decision. You supply the percentage and an allowed category `[REPOSITORY RULE]`.
- Tracking options (`--tracking-uri`, `--bundle`, `--dataset-manifest`, `--output-dir`) are supplied together or not at all; with them the command also records an MLflow parent run `[REPOSITORY RULE]` (Appendix C).
- Choose the category honestly: the stop rule depends on it, and there is no value for "refinement" or "hint wording" (page 6).
- The record does not know what the percentage measures. The denominator line above is how a reader finds out.

## 6. Stop-rule decision record

Written when the journal says stop, or when someone wants to stop or continue against what the code says. The code computes advice; this record is the human decision. `[GUIDANCE]`

```markdown
# Stop-rule decision record: <form>, <date>

Journal file: <path>     Records: <n> [MEASURED]     Set: <n> documents, <n> fields

## What the code says
| Record | Category | exact % | Delta against previous | Decision stored |
|---|---|---|---|---|
| v<N-3> | <category> | <number> | <number> | <decision> |
| v<N-2> | <category> | <number> | <number> | <decision> |
| v<N-1> | <category> | <number> | <number> | <decision> |
| v<N> | <category> | <number> | <number> | <decision> |

Rule check by hand  [REPOSITORY RULE: convergence_decision]
- [ ] Newest exact percent strictly above 95?  <yes | no>
- [ ] At least 4 records?  <yes | no>
- [ ] Each of the last 3 deltas present and strictly under 2 (negative counts)?  <yes | no>
- [ ] Last 3 categories all different?  <yes | no>
- [ ] Every changed parameter visible in the run log (a 0.0 may be a dead parameter)?  <yes | no>

## Reading by a human (only if it differs from the code)
Basis used: previous record | best kept run     Reason: <text>     Revert in the history? <yes | no>
Remaining gap to the target: <points>; where it sits: model misreads <n> | ground truth <n> | schema <n> | scoring <n> (verdict per mismatch after reopening the image)

## Decision
Decision: stop | continue | stop and graduate (second lane or segmented profile)
Decided by: <name, role>     Date: <date>     Written reason: <text>
If continue: next lever must come from a category not in the last three: <category>
If stop below target: handed to <owner> with the open items: <list>

## What this decision does not say
It is not an approval for DEV, UAT or production. A smoke or a local run is not approval. [REPOSITORY RULE]
```

Notes:
- If the PH guide's older wording ("three consecutive non-improving candidates") is quoted in a discussion, the record says so and says that the code governs (page 6).
- A stop that depends on how the delta is read is a human decision with a written reason; do not edit a stored delta (Case DO).

## 7. New-country project skeleton

Only for a second country, not a second form. The tree mirrors the structure of the existing PH project (verified at the time of writing); every item is guidance for a new country, and the gaps are named. `[GUIDANCE]` with `[REPOSITORY RULE]` for the tracked versus local split.

```text
ocr_eval_projects/projects/<project_id>/          tracked: project.json, README.md, bugfix_profile.example.json
  project.json                                    locale, service block, mlflow namespace, allowed forms,
                                                  allowed lanes, data classification, artifact policy
  README.md
  bugfix_profile.example.json                     sanitised copy, tracked
  bugfix_profile.json                             LOCAL (company ids), git-ignored
  config/
    bundles/README.md                             says whether a local bundle exists (PH: no, deployed service only)
    forms/registry.json
    policies/README.md
    workbench/
  cases/        knowledge/        prompt_iteration/        data/        migrations/     LOCAL, git-ignored,
                                                                                         tracked templates only
ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/
  input/<CATEGORY>/<file>                         customer data, git-ignored
  ground_truth/<ground truth file>                customer data, git-ignored (two-row header)
  source_mapping.csv   release_manifest.json      hashes; the manifest is tracked
ocr_eval_mlflow/config/policies/<policy file>     metadata skip columns, per-category applicability
~/ocr_runtime/<project_id>/                       runtime data outside the repository
```

Checklist for the skeleton:

| # | Item | Done | Note |
|---|---|---|---|
| 1 | `project.json` states country, data classification, allowed lanes, experiment namespace | | PH: only the deployed development lane is allowed |
| 2 | Dataset family and country folder exist and hold one frozen version with hashes | | No tool creates the root version `[REPOSITORY RULE: gap]`; ask the owner how lineage starts |
| 3 | A converter from the business unit's spreadsheet to the two-row file | | Unmatched rows and unavailable values recorded; missing ground truth never scored as zero |
| 4 | A policy with metadata skip columns and per-category applicability | | Read fields evaluated |
| 5 | A lane adapter or the HTTP lane, and a runner with a hard project-id check | | Pass the country everywhere (page 5) |
| 6 | How you know which model served a run | | Cached config: cold start, then verify (Case Q) |
| 7 | Drift decision | | The sync check does not cover the new project; write what replaces it |
| 8 | Gates and stop rule written before the first iteration | | Small categories make per-category gates advisory (Case DQ) |
| 9 | Workspace map entry and scripts catalog updated | | `.github/workspace-map.json`, `docs/guide/scripts-catalog.md` |
| 10 | Nothing changed inside the service repository except by pull request | | `[REPOSITORY RULE]` |

Notes:
- The skeleton is a plan, not a generator: no script creates the whole tree, and this appendix does not claim one does.
- Local folders have no git history: do not delete them, and keep the knowledge file current.

---

Related: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix B: Glossary and FAQ]] | [[Appendix D: Onboarding Checklist]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a tech lead, a PM or BU liaison, a QA engineer, an auditor, an SRE or a director asks about onboarding a new document form or a new country. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "as read from the code", "guidance", "hypothesis" or "not verified", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27: code, configuration and documents were read, scripts were not run for this page, and the local knowledge notes (git-ignored, on one machine) were used only for the stories, which are told by letter. Never add document values, job ids, ticket ids, account ids, table or bucket names, or host names to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Ground truth and datasets

| Term | Meaning |
|---|---|
| BU case | A document a business unit reported as wrong and confirmed. In datasets it lives in a `bu_reported_cases` ledger (extraction) or as a label row with source `bu_case` (classification). Frozen BU snapshots are never edited |
| Child version | A new dataset version that records its parent and its changes. The dataset tool creates only children; it has no command that creates the root version of a new dataset |
| Dataset family | The top folder of the dataset tree: `vision_document_ocr` or `ekyc_id_card`. The scaffold script cannot choose it (default `vision_document_ocr`) |
| File key | The ground-truth key that names the document, `FileName` by default. It must exist and be unique per row; it is never a scored field |
| Frozen version | A dataset version that is final: immutable once published. A correction is a new child version with a recorded reason, never an edit |
| Ground truth (GT) | The expected values for each document, in a two-row-header CSV. The first thing you read in an onboarding |
| Layout-exclusive field | A field that exists only in one layout of a form (for example "new format only"). The field-definition sheet's remarks column may say so |
| Lineage | The record of a version's parent and changes (`lineage.json`), from which the newest version is computed by the parent chain, never by name or file time |
| Pin | A plan's statement of which dataset version it uses, in the form `<dataset folder>:<version>` |
| Pseudo-ground-truth | A ground truth written by a reviewer from the documents themselves, not confirmed by the owner. Every mismatch must be checked against the image (Case DN) |
| Release manifest | The record of a release: documents, hashes, counts. The JP official release lives in the dataset registry; a PH version carries its own inside the version folder |
| Scope file | `ground_truth_scope.json` beside the ground-truth CSV: per document, the list of fields that are scored (partial confirmation) |
| Two-row header | Row 0 holds labels, row 1 holds field keys; the keys are the schema candidates. The strict loader refuses anything else |
| Unkeyed column | A column with a label and no key. By default the strict loader treats the blank key as a key; with `drop_unkeyed_columns` it ignores the column |

### Schema, policy and scoring

| Term | Meaning |
|---|---|
| Approach category | One of eight allowed labels on a journal record: `baseline`, `postprocess_normalization`, `routing_logic`, `rendering_resolution`, `evaluation_scoring_rule`, `date_extraction_redesign`, `model_swap`, `segmentation`. An unknown value is an error |
| Bundle | The profile file of a form, in the evaluation repository byte for byte equal to the service's source file. It has sections such as profile, runtime, postprocess, schema, hints, prompt and features |
| Canonical name fields | A policy list of name fields where spacing conventions are ignored in matching. The place for "the ground truth always puts a space here" (Case DG) |
| Constant tag | A field with the same value on every ground-truth row. Pin it in postprocessing; do not ask the model (Case DB) |
| Evaluation policy (sidecar) | The file `config/policies/<form>.v2.json` with the key map, skip list, name fields, thresholds and the source bundle hash. A different schema is used for PH |
| Fields evaluated | The count of fields that were actually scored in a run. Read it after every policy change; a skipped column is never scored |
| Key map (`gt_key_map`) | A policy map from ground-truth header names to schema names |
| Registry (forms) | `config/forms/registry.json`: form name, short name, dataset name, default bundle, documents per form, country |
| Schema field | A key of the form's schema, derived from the real key row |
| Shadow field | An extra field that mirrors a value as printed (for example a raw date) so a conversion can be checked. Scored or not is a policy choice |
| Skip list (`gt_skip_columns`) | Columns never scored. A confirmed value sitting there proves nothing (Case C) |

### Iteration and the stop rule

| Term | Meaning |
|---|---|
| Convergence decision | The value the code writes into each record: `continue`, `stop_accuracy_target` or `stop_low_gain_streak`. Advice computed from the records; the stop is a human decision |
| Dead parameter | A profile value that the active path does not read. A change shows 0.0 points and the log still shows the old value (Case DC) |
| Delta (`delta_pp`) | This record's exact percentage minus the previous record's, rounded to 2 decimals. The first record has none. It is not measured against the best kept run |
| Exact percentage (`exact_pct`) | The accuracy value the stop rule reads, 0 to 100. The code does not know what it measures; the denominator is stated by the author |
| Iteration journal | The append-only `form-iteration-journal/v1` file: records with hypothesis, facts, changes, worst fields, run keys, delta and decision, and a `lessons` list |
| Lever | One change you can make: a pin, a character rule, a routing signal, a scoring rule, a resolution, a model, a segmentation. One lever per record |
| Low-gain streak | Last three records each with a delta strictly under 2 (negative counts), three different categories, and at least 4 records in the journal |
| Revert | Undoing a change after a bad record. The next delta is measured against the reverted record, not the best kept one (Case DO) |
| Stop rule | Stop if the newest exact percentage is strictly above 95, or on a low-gain streak. The PH guide words it differently; the code governs |

### Lifecycle, owners and tools

| Term | Meaning |
|---|---|
| Graduate | Move from a whole-document profile to a segmented profile or add a second lane, after the cheap levers are used |
| Hardcoding | A value a tool uses without being told (a country, a family, a project id, a default release) that answers the first project's question |
| Mirror | A byte copy of a service file in the evaluation repository (bundled profiles, feature configs), refreshed by a sync script and guarded by a byte-for-byte test |
| Onboarding stub | The JSON the scaffold writes for a new form: empty sample documents and schema fields, a default evaluation block, a placeholder hypothesis |
| Project folder | `ocr_eval_projects/projects/<project>/`: tracked project file, readme, example profile and config copies; local cases, knowledge, releases, deployments |
| Scaffold | `init_form.py`: registers the form and creates empty version folders. It names a bundle but does not write it |
| Service repository | An independent repository under `OCR_AWS/` that holds the deployed code and JSON config; changes by pull request only |
| Smoke | A one-document run that checks the contract. Never approval, never accuracy |
| Sync check | `sync_project_config.py`: checks that the JP project's copies match their owners. It takes only `--write` and covers one project and one release |
| Two stores | The deployed profile and the per-country-and-form feature config. A form needs both before it is deployable (Case AJ) |

### Second country and classification

| Term | Meaning |
|---|---|
| App configuration cache | The service reads its configuration once per warm container, so a deployed version does not prove which model served a run (Case Q) |
| Category (PH) | The first path segment under `input/` of a PH dataset version. The count differs between sources; re-count and date it |
| Endpoint generation | One of two result-endpoint styles of the classification endpoint client, set per environment. A wrong one reports `generation_mismatch`, never a wrong class (Case DR) |
| Per-category applicability | A PH policy rule that removes fields that do not apply to a category before scoring |
| PH plugin | `ph_ekyc_normalized_v1`: NFKC, case-folded, whitespace and commas removed; canonical equals normalised |
| Source (classification) | The label row's origin, for example `bu_case`. Results are reported per source |

## FAQ

### Starting

**1. Where do I start on a new form?**
With the ground-truth file, before the scaffold and before any schema. Run the strict loader and the metadata-only audit, list constants, sparse columns, label-only columns and layout-exclusive fields, and ask the consuming team which fields they use. (Pages 2 and 4; [[Appendix D: Onboarding Checklist]] steps 0 and 1.)

**2. Why not write the schema from the field list I was given?**
A field list says what people expect; the file says what will be scored. They differ in names, in constants, in split or combined columns (Case DF). The manifest loader refuses a manifest whose ground truth does not load or has no data row, which is the code form of the same idea.

**3. Which tool creates a new form?**
`init_form.py` registers it and creates empty folders and a stub. It does not write the bundle, the policy, the knowledge file or the project copy, and it cannot pick the dataset family. [REPOSITORY RULE: gap, page 3.]

**4. Which tool creates the first version of a new dataset?**
None, as read at the time of writing. The dataset tool creates children of an existing version. The first version is placed by hand after the scaffold; ask the owner how its lineage starts.

**5. How long does an onboarding take?**
The repository has no time target and this series gives none. The pages say where the time goes: ground truth that does not match the field list, hardcoded defaults, undisciplined iteration and the service-side stores (page 1).

### Ground truth and schema

**6. What if the ground-truth file has two columns with the same key?**
The strict loader raises an error: field keys must be unique. Rename the keys in the file, not in the loader.

**7. What do I do with a column that has the same text on every row?**
Treat it as a constant tag and pin it in postprocessing. A prompt can be ignored; a rule cannot (Case DB).

**8. The ground truth always puts a space between name parts and the handwriting has none. Postprocess?**
No: it is a scoring convention. Put the field in the policy's canonical name fields (Case DG). Postprocessing cannot reliably guess where the split belongs.

**9. A field is split in two in the schema but the ground truth has the old combined column. What now?**
Map or normalise the legacy column before scoring (key map, or a rule), and expect the split to touch schema, hints, regions, postprocessing, tests and the deployed profile. Copy, then diff, so a production-only setting is not lost (Case DF).

**10. Can I edit a frozen ground truth when I find an error?**
No. A correction is a new child version with a trigger, a decision and a confirmation. A suspected error goes to the data owner first.

### Hardcodings and checks

**11. The sync check says PASS. Is the new project in sync?**
Only the project the check names: the JP project and its release are module constants. It takes no project argument. For another project nothing is checked automatically; write down what replaces it.

**12. Why must I pass the country on every command?**
Several tools default to `jp`: the form definition, the scaffold, the matrix runner and the feature-config reader. A run without the country can silently read the JP configuration key.

**13. A profile change showed 0.0 points. Converged?**
Not until the run log shows the new value. A parameter present in the profile may not be read by the active path (Case DC). The code counts a 0.0 as a low gain and cannot know.

**14. Does a passing release validation cover my new form?**
Not unless the manifest lists it. The default manifest is the JP four-form release, and the validator checks the cache path under the JP dataset path. The official release builder has a fixed four-form table.

**15. Why does the PH runner refuse to start?**
By design: it requires `OCR_EVAL_PROJECT_ID` to equal the PH project id and an explicit dataset version ("never latest"). That is a hardcoding used as a guard.

### Iteration and stop

**16. What exactly stops the loop?**
The newest exact percentage strictly above 95, or at least 4 records where the last three each have a delta strictly under 2 and carry three different categories. Otherwise continue. (Page 6.)

**17. The PH guide says "three consecutive non-improving candidates". Which rule applies?**
The code and the metrics guide agree with each other and differ from that older sentence. The code governs; report the difference as a documentation bug.

**18. Does a bad model swap help a streak?**
It can: a negative delta counts as under 2. That is why categories must be chosen honestly and why a revert is written in the journal with the basis you use for the next step (Case DO).

**19. Can I use the same category twice in a row and still stop?**
Not by the code: the last three must be three distinct categories. There is no category for "refinement" or "hint wording".

**20. How big must the set be before the percentage means something?**
The repository gives no minimum. With 12 marked documents one document is about 8 points (the metrics guide); a PH category of five documents swings by about 20 points. Report the set size next to every number and use repeats before you call a gain real.

**21. Who decides to stop?**
A human. The code writes the advice into each record; the stop decision, its reason and its owner are written separately ([[Appendix A: Templates]] 6).

### Second country, classification and the service

**22. What is the main difference between JP and PH?**
The machinery: PH runs only against the deployed service over HTTP, has no local bundle, uses its own scoring plugin and a version-chain loader, and has no automatic drift check. The ground-truth contract, the journal and the stop rule are shared (page 7).

**23. How many PH categories are there?**
The sources disagree (guides, the dataset README, the project's category file and registry). Re-count in the files and write the date. This series gives no firm number.

**24. How do I know which model served a PH arm?**
Not from the deployed configuration version: the service reads it once per warm container. Force cold starts and verify from provider events; label an unverified arm `asserted` in the runner (Case Q).

**25. Is classification onboarded like a form?**
No. It onboards labels per source, not a field schema: the folder is the label, a dry run comes first, then the run, then an endpoint check after a deploy. Its defaults are JP-bound, so a new country passes its own dataset directory and service repository.

**26. A classification check failed with `generation_mismatch`. Is the class wrong?**
No: the client used a result endpoint generation the environment does not have. Read the environment table in the endpoint client before trusting a pass or a fail (Case DR).

**27. Is the form deployed when the local run passes?**
No. A form needs both service stores (the profile and the feature config); the service side moves by pull request, the database push is asked separately, and one real job should run (Case AJ). A local run is never DEV, UAT or production approval.

### Process

**28. What goes in the knowledge file and where is it?**
Four sections (facts and gotchas, bugs faced, attempts, open questions), dated, newest first, no values. It lives under the project folder and is git-ignored: it exists on one machine, so keep your own copy.

**29. What is the minimum I can do if the work is a throw-away POC?**
The eight habits of page 10: read the ground truth first, pass every choice explicitly, one baseline, a journal, a stop rule before you start, reopen images for mismatches, check both service stores, write what each check does not cover. A flat folder and one baseline can be enough when nothing will be deployed or maintained.

**30. What does this approach not do?**
It does not decide what the consumer needs, does not make a five-document smoke statistical, does not create the service-side files, does not approve anything and is not enforced by the repository except where a page names a code rule.

---

Related: [[Appendix A: Templates]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | [[Home]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Onboarding Checklist]]

> AI reader note: this page lists the commands that matter for onboarding a form, a country or a classification set. Every option below was read in the script's `argparse` definition or source on 2026-11-27. No command was run against the real workspace for this page; the stop-rule and loader behaviour that the workshop relies on was checked by calling the real code on invented data in a scratch folder. Use only the commands and options listed here. If a user asks for an option that is not listed, say it is not documented here and point to the script's `--help` output or its source. Never run a writing command "to see what happens". Ask before anything that calls a provider, a service, a cloud account or a database. Placeholders are in angle brackets. This page contains no real ticket, job or document values.

---

## Conventions

- `MLF` below means: `cd ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python`. `WB` means: `cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python`. `PRJ` means the interpreter `ocr_eval_mlflow/.venv/bin/python` run on a script in `ocr_eval_projects/scripts/`; those scripts add their own source path.
- "Changes anything?" answers one question: does the command write a file, a record in MLflow, a git ref or a remote store? "Read-only" means it only reads.
- Exit codes: `0` success; `1` a check failed or an error was reported; `2` bad usage (argparse) or a deliberate stop. Where a tool differs, the entry says so.
- Series guidance: run the read-only form first and read its output before you run the writing form.

### Which command, when

| Lifecycle step (page 3) | You want to | Command | Changes anything? |
|---|---|---|---|
| 1 | See the shape of the ground-truth file without values | `audit_gt.py` | Read-only |
| 2 | Register a form and make empty folders | `init_form.py` | Writes |
| 3 | Draft a bundle from a manifest | `onboard_json.py --dry-run`, then without it | Dry run read-only; otherwise writes the bundle |
| 3 | Convert an old-repository form | `import_legacy_form.py` | Writes |
| 4 | Check project copies against their owners | `sync_project_config.py` | Read-only |
| 5 | One-document smoke | `run_workflow.py smoke` | Calls a service or provider; writes run output |
| 6 | Append an iteration record | `record_iteration.py` | Writes the journal |
| 6 | Read the journal | `read_iteration_journal.py` | Read-only |
| 9 | List, verify, freeze dataset versions | `dataset_version.py` | `list`, `log`, `verify` read-only; the rest write |
| 9 | Validate an official release | `validate_release.py` | Read-only |
| 10 | Register a release in MLflow without files | `register_mlflow_dataset.py` | Writes an MLflow run |
| 11 | Check that the service mirror is equal | `sync_ocr_aws_config_mirror.py --check` | Read-only |
| PH | Find the newest frozen PH version | `ph_release list`, `newer`, `latest` | Read-only |
| PH | Run a model arm | `ekyc_matrix` | Calls the deployed service; writes runs |
| Classification | Run the harness; check an endpoint | `run_classification.py`, `classification_endpoint_check.py` | See entries |

## Read-only commands

### `audit_gt.py` (step 1)

| Item | Detail |
|---|---|
| Script | `ocr_eval_workbench/scripts/audit_gt.py` |
| Command | `WB scripts/audit_gt.py --gt-csv <csv>` |
| Options | `--gt-csv` (required); `--document-key` (default `FileName`); `--expected-document` and `--required-field` (both repeatable) |
| Output | A JSON audit of shape, coverage, duplicates and malformed rows; it does not print cell values |
| Changes anything? | Read-only |

Run it on the ground truth before you write a schema (page 4). What it checks beyond the strict loader was not compared line by line.

### `read_iteration_journal.py` and `form_registry.py`

| Script | Command | Output | Changes anything? |
|---|---|---|---|
| `ocr_eval_workbench/scripts/read_iteration_journal.py` | `WB scripts/read_iteration_journal.py --journal <file> --form-name <form>` | A JSON summary of one journal | Read-only |
| `ocr_eval_workbench/scripts/form_registry.py` | `WB scripts/form_registry.py [--bundle-root <dir>] list-forms` (also `show-form <form>`, `validate-form <bundle>`) | Discovered forms and bundle checks, without executing a run | Read-only |

### `sync_project_config.py` (step 4)

| Item | Detail |
|---|---|
| Script | `ocr_eval_projects/scripts/sync_project_config.py` |
| Command | `PRJ ocr_eval_projects/scripts/sync_project_config.py` |
| Options | `--write` overwrites drifted copies from their owners; it takes no project option |
| Output | `[DRIFT] <message>` lines, then `PASS` or `FAIL`; with `--write`, one `[WRITE] <path>` line per copy |
| Exit codes | `0` PASS, `1` FAIL |
| Changes anything? | Default read-only; `--write` overwrites copies |

Limit: the script passes no project, so the parity module's default project id and release id apply (module constants; some inner functions accept a project argument, the command line does not). The check therefore covers one project and one release (page 5). A PASS says nothing about a new country project.

### `sync_ocr_aws_config_mirror.py --check` (step 11 evidence)

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` |
| Command | `MLF scripts/util/sync_ocr_aws_config_mirror.py --source-root <service resources> --mirror-root <mirror> --check` |
| Options | `--source-root` and `--mirror-root` (required); exactly one of `--check` or `--write`; `--manifest <file>` writes the full report |
| Output | One JSON line with `status`, `source_files`, `mirror_files` |
| Exit codes | `0` PASS, `1` otherwise |
| Changes anything? | `--check` read-only (except `--manifest`); `--write` copies files into the mirror and then re-checks |

### `validate_release.py` (step 9)

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/datasets/validate_release.py` |
| Command | `MLF scripts/datasets/validate_release.py [--manifest <file>]` |
| Options | `--manifest` (default: the JP four-form manifest in the dataset registry) |
| Output | A JSON result with `status`, `selected_versions`, `coverage_by_form`, `failures` |
| Exit codes | `0` PASS, `1` FAIL |
| Checks | Manifest loads; document counts; ground-truth and sources are regular files (no symlinks) with matching SHA-256; `ground_truth_map.json` present; the materialised cache matches |
| Changes anything? | Read-only |

Limits: a manifest without the legacy per-form counts must have exactly 5 documents per form; the cache check requires the source folder to sit under the JP dataset path. It validates JP releases, not another country.

### `dataset_version.py list`, `log`, `verify`

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` |
| Commands | `MLF scripts/datasets/dataset_version.py list --dataset-dir <family>/<country>/<dataset>`; `log --dataset-dir <dir>`; `verify --dataset-dir <dir> (--version <v> or --all)` |
| Common options | `--dataset-dir` (required); `--cases-root` (default: the project folder's `projects`) |
| Output | `list`: version, status, parent, tickets; `verify`: `[PASS]` or `[FAIL]` per version with the reasons |
| Exit codes | `verify`: `0` all pass, `1` any fail, `2` neither `--version` nor `--all` |
| Changes anything? | Read-only |

Run `list` before you pin a version. Never use "latest" by default (page 3, step 10).

### `ph_release` (second country)

| Item | Detail |
|---|---|
| Module | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/ph_release.py` |
| Command | `MLF -m ocr_eval_mlflow.datasets.ph_release <list or newer or latest> [--versions-root <dir>] [--pinned <v>] [--from <v>]` |
| Output | `list`: version, kind, status, parent per line; `newer`: the frozen versions newer than the pin; `latest`: the newest frozen version from `--from` |
| Rule | The newest version comes from the parent chain, never from a name or a file time; two frozen children of one parent is an error |
| Changes anything? | Read-only |

### `case.py` items for onboarding

The case tool belongs to the bug-fix workflow; only these items matter here. Script: `ocr_eval_projects/scripts/bugfix/case.py`; global option `--project` (default `vision_document_ocr`).

| Item | Command | Changes anything? |
|---|---|---|
| Validate every case and the ledger links | `PRJ ocr_eval_projects/scripts/bugfix/case.py validate` | Read-only |
| Next mandatory step of a ticket | `... case.py next <ticket>` | Read-only |
| Add a confirmed classification document | `... case.py cls-promote <ticket> --input <doc> --class-code <code> --internal-code <code> [--tuned-on] [--additional-document]` | Writes into the classification dataset |
| Check labels, files and the BU ledger | `... case.py cls-verify` | Read-only |
| Tag a document already present as a BU case | `... case.py cls-adopt <ticket> --file <labels.csv file column> --internal-code <code> [--tuned-on]` | Writes (updates the dataset's BU records) |
| Link a case to a ledger change | `... case.py gt-update <ticket> --dataset <d> --version <v> --change-id <id>` | Writes the case |

## Commands that write

### `init_form.py` (step 2)

| Item | Detail |
|---|---|
| Script | `ocr_eval_mlflow/scripts/setup/init_form.py` |
| Command | `MLF scripts/setup/init_form.py --form-name <f> --short-name <s> --dataset-name <d> --dataset-version <v> --profile-id <p> [--country <c>]` |
| Options | The five named options are required. Optional: `--bundle-filename`, `--registry` (default the form registry), `--repository-root`, `--documents-per-form` (default 5), `--country` (default `jp`) |
| Writes | An entry in the form registry; empty `input/` and `ground_truth/` folders with `.gitkeep` under `datasets/vision_document_ocr/<country>/<dataset>/versions/<version>/`; an onboarding stub in `config/forms/onboarding/` |
| Prints | One line per path: registry, dataset, input, ground_truth, onboarding, bundle |
| Errors | A duplicate form name or short name stops with a message (exit `1`) |

Limits: it prints the bundle path but does not write the bundle; it writes no policy and no knowledge note; it has no option for the dataset family, so it cannot scaffold under the eKYC family (page 3).

### `onboard_json.py` and `import_legacy_form.py` (step 3)

| Script | Command | Options | Writes |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/run/onboard_json.py` | `MLF scripts/run/onboard_json.py --manifest <file> --output-bundle <file> [--dry-run]` | `--manifest`, `--output-bundle` (required); `--dry-run` prints validity and profile id only | A draft bundle at `--output-bundle` |
| `ocr_eval_mlflow/scripts/util/import_legacy_form.py` | `MLF scripts/util/import_legacy_form.py --form-name <f> --profile-id <p> --schema-file <f> --ground-truth-csv <f> --sample-document <f> --output-manifest <f>` | Also `--output-bundle`, `--hints-file`, `--methods-file`, `--gt-contract-file`, `--postprocess-file`, `--field-specs-file`, `--pipeline-group` (default `whole_document_llm`); `--sample-document` is repeatable | A manifest, and a draft bundle if `--output-bundle` is given |

The manifest loader requires the sample documents to exist and the ground truth to pass the strict loader with at least one data row. Run `--dry-run` first. Point `--output-bundle` at a draft location, never at the service repository: the bundle folder in the evaluation repository must stay equal to the service files (page 3, gaps).

### `dataset_version.py new`, `add-change`, `apply`, `freeze`

| Command | What it does | Notes |
|---|---|---|
| `new --dataset-dir <d> --from <parent> --to <child>` | Creates a draft CHILD version | The name must match `v<major>.<minor>`; there is no command for a root version |
| `add-change --dataset-dir <d> --version <v> --ticket <t> --trigger <x> --decision-key <k> --field <f> --op <o> --expect-changed <n> --confirmation-kind <k> --confirmation-ref <r> --reason <text>` | Records one change in the ledger | `--trigger` in `bu_rule`, `gt_error`, `schema_change`, `policy_change`; `--op` in `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`; `--confirmation-kind` in `bu`, `owner_rule`, `pipeline_probe`; also `--value`, `--from-value`, `--to-value`, `--label`, `--source`. The user's decision must already be in the ticket's case |
| `apply --dataset-dir <d> --version <v>` | Rebuilds the ground truth and manifest from the parent plus the changes | Writes UTF-8 with a byte-order mark |
| `freeze --dataset-dir <d> --version <v> --approved-by <name>` | Makes the version final | Needs the user's approval; the code refuses to freeze while a change rests on `pipeline_probe` only (it needs `bu` or `owner_rule` confirmation) |

All four write inside the dataset folder. Ask before `freeze`.

### `record_iteration.py` (step 6)

| Item | Detail |
|---|---|
| Scripts | `ocr_eval_mlflow/scripts/run/record_iteration.py`; the workbench wrapper `ocr_eval_workbench/scripts/record_iteration.py` (same options plus `--runtime-root`) |
| Command | `MLF scripts/run/record_iteration.py --journal <file> --form-name <f> --label <l> --hypothesis <h> --exact-pct <n> --approach-category <c> --condition-run-key <k> --baseline-run-key <k>` |
| Repeatable | `--trigger-fact`, `--change`, `--worst-field`, `--bu-evidence`, `--guardrail`, `--artifact` |
| Tracking | `--tracking-uri`, `--bundle`, `--dataset-manifest`, `--output-dir` must be given together; then an MLflow parent run is recorded; `--analysis-id` is optional |
| Writes | Appends one record and writes the journal atomically; prints the record as JSON |
| Rules in code | Category one of the eight allowed values; `exact_pct` in 0 to 100; the id (`v1`, `v2`, ...) is assigned; `delta_pp` and `convergence_decision` are computed, not typed |

The stop decision is computed per record (page 6). The command accepts any number as `--exact-pct`; keep the measure and the denominator constant across records.

### `register_mlflow_dataset.py` and `convert_ph_bu_ground_truth_xlsx.py`

| Script | Command | Writes |
|---|---|---|
| `ocr_eval_mlflow/scripts/datasets/register_mlflow_dataset.py` | `MLF scripts/datasets/register_mlflow_dataset.py --release-manifest <file> [--tracking-uri <u>] [--experiment <e>] [--run-name <n>] [--context <c>]` | A metadata-only MLflow run; it accepts only the official release schema |
| `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` | `MLF scripts/util/convert_ph_bu_ground_truth_xlsx.py --bc-xlsx <f> --ni-xlsx <f> --source-mapping <f> --output <csv> --manifest <json>` | The canonical two-row CSV and a manifest |

Limit: the converter is written for two named workbooks and uses fixed row limits in its code. It is a pattern for a new converter, not a general one.

## Run commands

### Smoke, matrix and controlled experiment (step 5)

| Script | Command shape | Options worth knowing | Changes anything? |
|---|---|---|---|
| `ocr_eval_workbench/scripts/run_workflow.py` | `WB scripts/run_workflow.py smoke --input <dir> [--project-config <f>] [--primary-config <f>] [--max-docs 1]` | Subcommands `smoke`, `extraction-batch`, `confidence`, `extraction-and-confidence`; `--evaluate --gt-csv <f>` only with official ground truth; `--dataset-name`, `--dataset-version`, `--out-dir`, `--tracking-uri` | Calls the service or provider; writes run output and MLflow artifacts |
| `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` (calls `experiments/matrix.py`) | `MLF scripts/run/run_smoke_matrix.py --input-root <dir> [--project-config <f>] [--forms ...] [--country <c>] [--dataset-version <v>] [--dry-run]` | `--documents-per-form` (default 5), `--ground-truth-map`, `--lane`, `--environment`, `--confirm-uat`, `--bu-cases auto or off` | `--dry-run` plans only; otherwise calls the selected lanes and writes runs |
| `ocr_eval_mlflow/scripts/run/run_factor_matrix.py` | `MLF scripts/run/run_factor_matrix.py --spec <file> (--dry-run or --execute)` | Exactly one of `--dry-run` or `--execute`; `--condition`, `--out-dir`, `--run-baseline` | Dry run plans; `--execute` runs |

Country default, read in `matrix.py`: with `--project-config` the country comes from the project file; without it, the country becomes `jp`. Pass `--country` or a project config explicitly (page 5).

### `ekyc_matrix` (second country)

| Item | Detail |
|---|---|
| Module | `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` |
| Command | `OCR_EVAL_PROJECT_ID=<the PH project id> MLF -m ocr_eval_mlflow.experiments.ekyc_matrix --dataset-version <v> --arm <label> --appconfig-evidence <file> --appconfig-version <n> --expected-model <m> --model-verification <cloudwatch or asserted> --env-file <file>` |
| Other options | `--repeats` (default 3), `--repeat-start`, `--complete-from`, `--max-attempts` (default 3), `--expected-effort`, `--model-verification-ref`, `--prompt-revision`, `--prompt-sha256`, `--ocr-aws-commit`, `--code-sha256`, `--poll-interval-s`, `--poll-timeout-s`, `--category` (repeatable), `--policy`, `--allow-older-version <reason>`, `--out-dir`, `--project-config`, `--releases-root` |
| Guards in code | Stops unless the project-id variable equals the PH project id; `--dataset-version` is required ("never latest"); an older version needs a reason |
| `--dry-run` | Verifies everything locally, with no network and no MLflow run |
| Changes anything? | Without `--dry-run`: calls the deployed DEV service and writes runs and MLflow records |

### Model evidence for the cached configuration (PH)

| Script | Command | Output | Changes anything? |
|---|---|---|---|
| `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | `PRJ ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py --ticket <t> --label <l> [--version <n>]` | The hosted configuration and a small record, printed and written to the case evidence folder; `--env` accepts only `dev` | Reads the cloud (needs a valid SSO session and the local bug-fix profile); writes local evidence; never writes to the cloud |
| `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` | `PRJ ocr_eval_projects/scripts/bugfix/ekyc_model_check.py --expected-model <m> (--since-minutes <n> or --start-ms <ms> [--end-ms <ms>]) [--env dev or uat] [--ticket <t>] [--label <l>]` | A value-free verdict: `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL` or `NO_EVENTS` | Reads the cloud logs; with `--ticket` writes evidence into the case folder. Exit `0` only for `MODEL_CONFIRMED`, else `2` |

Both scripts are tied to the PH project by a constant and need the local bug-fix profile, which is git-ignored. They are PH tools, not a general model check.

### Classification

| Script | Command shape | Options | Changes anything? |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/run/run_classification.py` | `MLF scripts/run/run_classification.py --mlflow --output-dir <dir>` | `--dataset-dir` (default the JP classification folder), `--service-repo` (default the service checkout), `--source` and `--exclude-source` (repeatable), `--profile`, `--project-config`, `--dataset-version` (free text), `--repeat-index`, `--max-files`, `--concurrency` (default 3), `--dry-run`, `--mlflow-tracking-uri` | `--dry-run` writes only `dry_run.json` in the output folder. A real run needs `--mlflow` (otherwise a usage error, exit `2`), runs the service's code in its own virtual environment and writes results and an MLflow run |
| `ocr_eval_mlflow/scripts/run/classification_endpoint_check.py` | `MLF scripts/run/classification_endpoint_check.py --env <dev or uat or prod> [--dry-run]` | `--result-endpoint auto, unified or legacy`, `--dataset-dir`, `--source` (default `bu_case`), `--all`, `--exclude-source`, `--max-files`, `--profile-id` (default `classification_default`), `--concurrency`, `--output-dir`, `--env-file`, `--allow-prod` | `--dry-run` prints the plan and sends nothing. Otherwise it submits documents to the deployed endpoint (real jobs; PROD needs `--allow-prod`) and optionally writes `endpoint_results.json` |
| `ocr_eval_workbench/scripts/analyze_classification_run.py` | `WB scripts/analyze_classification_run.py --run-dir <dir> [--output <file>]` | | Read-only unless `--output` is given |

Exit codes of the endpoint check: `0` all labelled documents correct and no errors; `1` any miss or error; `2` a deliberate stop (PROD without `--allow-prod`, or a client that cannot be built). The result-endpoint generation per environment is the table `ENVIRONMENTS` in `classification/endpoint.py`; a wrong generation reports `generation_mismatch`, not a wrong class (page 7).

## Known tool limits (gaps, not rules)

| Limit | Where it shows | Plan around it |
|---|---|---|
| No command creates the ROOT version of a new dataset | `dataset_version.py new` needs `--from` | Place input and ground truth by hand in the scaffold folder; ask the owner how its ledger starts |
| `init_form.py` returns a bundle path but writes no bundle; no policy, no knowledge note | After the run the bundle file does not exist | Draft the bundle (`onboard_json.py`), deploy by pull request, then refresh the mirror (series guidance) |
| `init_form.py` cannot choose the dataset family | No option | Create other families by hand or extend the script |
| `sync_project_config.py` and the release tools are bound to the JP project and four forms | Module constants and a fixed form table | State in the plan that drift for a new project is not checked |
| `validate_release.py` expects JP paths and, for legacy manifests, 5 documents per form | Fixed checks in the script | Use a manifest with per-form counts, or write a loader for the new layout |
| `convert_ph_bu_ground_truth_xlsx.py` is bound to two workbooks with fixed row limits | Constants in the script | Write a converter for the new source and re-read its output with the strict loader |
| The PH evidence scripts need the local bug-fix profile and a cloud session | `PROJECT` constant; `[BLOCKED]` message on a failed read | Ask for a session; never paste identifiers |
| Classification harness defaults are JP-bound | `DEFAULT_DATASET`, `DEFAULT_SERVICE_REPO` | Pass `--dataset-dir` and `--service-repo` |

Related: [[Appendix D: Onboarding Checklist]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Onboarding Checklist]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Onboarding Checklist

# Appendix D: Onboarding Checklist

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Ownership and File Map]]

> AI reader note: use this checklist to answer "is this form or country onboarding done, and what proves it" and to plan the order of work. It has the thirteen lifecycle steps of page 3 (numbered 0 to 12). Each step has an owner, the artifact it leaves, the evidence that closes it and the command, where a command exists. Commands were read in the scripts' argument definitions at the time of writing (2026-11-27) and are listed in full in [[Appendix C: Command Reference]]; this page only names the shape. A command marked READ changes nothing; a command marked WRITES changes files, a registry or a journal. Rules marked [REPOSITORY RULE] come from code, tests or repository documents; steps and evidence marked [GUIDANCE] are advice of this series. A box is checked only when its evidence exists. Never put document values, job ids, ticket ids or account ids into the evidence column.

---

## How to read the checklist

| Column | Meaning |
|---|---|
| Owner | Who holds the artifact (page 3 and [[Appendix E: Ownership and File Map]]) |
| Artifact | The file or record the step leaves behind |
| Evidence | What you can show to close the step: a count, a hash, an exit code, a file name |
| Command | The verified command shape; `MLF` = `ocr_eval_mlflow`, `PRJ` = `ocr_eval_projects`, `WB` = `ocr_eval_workbench`, `SVC` = the service repository. Run MLF scripts from the `ocr_eval_mlflow` folder with `PYTHONPATH=src` and its virtual environment |

Do the steps in order. Steps 5 to 7 repeat as a loop; the loop ends by the stop rule of page 6. A step that has no tool is marked "manual": the evidence is then a note or a file you wrote.

## Overview

| # | Step | Owner | Artifact | Evidence in one line |
|---|---|---|---|---|
| 0 | Intake | User, MLF | Intake record, plan | Counts, hashes, confirmation source, decisions asked |
| 1 | Read the ground truth | MLF, WB | Audit output, schema sheet | Strict loader passes; audit saved |
| 2 | Scaffold | MLF | Registry entry, empty version folders, onboarding stub | Registry lists the form; folders exist |
| 3 | Draft bundle and policy | MLF | Draft bundle, policy sidecar | Manifest dry-run valid; policy reviewed |
| 4 | Sync project copy | PRJ, MLF | Project config copy | Sync check exit 0, with its coverage written down |
| 5 | Baseline run | MLF, WB | Run record, baseline number | One baseline with set size and denominator |
| 6 | Iterate, one lever at a time | MLF, WB | Journal records | One record per iteration; log shows the change |
| 7 | Stop or continue | MLF, user | Stop-rule decision | Code decision plus written human decision |
| 8 | Graduate if needed | MLF, then SVC | Second lane or segmented profile | Same-condition A/B; touch-point list done |
| 9 | Freeze and validate | MLF | Frozen version, release manifest | Verify passes; validation exits 0 |
| 10 | Register and pin | MLF, PRJ | Registry manifest, project copy, MLflow dataset | Hashes agree; pin written |
| 11 | Service side | Service owner | Pull request, approved pushes, real job | Both stores present; one real job succeeds |
| 12 | Record knowledge | PRJ, workspace | Knowledge file, map, catalog | Files updated the same day |

## Step 0: Intake

Owner: the user and the workspace. Artifact: the intake record and the onboarding plan ([[Appendix A: Templates]] 1 and 2).

- [ ] Scope written: form or forms, country, lanes. [GUIDANCE]
- [ ] Decisions that face the consumer asked and recorded (empty value, type change, behaviour for stored jobs, which branch continues); if the user was unavailable, the safer default is recorded as a default and listed as open. [REPOSITORY RULE: shared instructions]
- [ ] The fields the consuming team really uses asked for. [GUIDANCE]
- [ ] Source and approval recorded; no personal data outside the secure mount. [REPOSITORY RULE: dataset intake checklist]
- [ ] SHA-256 and size of every file recorded; duplicates checked by hash. [REPOSITORY RULE: intake checklist]
- [ ] Extension and real format checked; extensionless objects renamed by real format, never converted or re-encoded. [REPOSITORY RULE]
- [ ] Category or form assigned; a wrongly classified document is a classification case, not a ground-truth edit. [REPOSITORY RULE]
- [ ] Ground truth confirmed by the business unit or the owner; unknown cells stay empty; an expected blank is a valid value; no fake ground truth in a scored set. [REPOSITORY RULE]
- [ ] Counts only in chat, tickets and notes; no values. [REPOSITORY RULE]

Evidence: the intake record with counts and hashes. Command: none (manual; a checklist template exists in `MLF/datasets/_templates/intake_checklist.md`).

## Step 1: Read the real ground truth

Owner: MLF (data and loader), WB (audit tool). Artifact: audit output; schema derivation sheet ([[Appendix A: Templates]] 3).

- [ ] The file opens through the strict two-row loader: two header rows, unique keys, a `FileName` key, equal row lengths, at least one data row. [REPOSITORY RULE: loader, manifest loader]
- [ ] Metadata-only audit run and saved. READ.
- [ ] Constants, sparse columns, label-only columns and layout-exclusive fields listed. [GUIDANCE]
- [ ] The field-definition sheet's remarks column read for layout-exclusive fields. [GUIDANCE]
- [ ] Policy choices written: key map, skip list, name-field conventions; fields evaluated read after every change. [REPOSITORY RULE: a skipped column is never scored]
- [ ] If the file came from a spreadsheet: a converter step planned and its output re-read with the strict loader. [GUIDANCE]

Evidence: the loader reports no error; the audit file name; the schema sheet with the file name and the read date.
Command (READ): `ocr_eval_workbench/scripts/audit_gt.py --gt-csv <file> [--document-key FileName] [--expected-document <name> ...] [--required-field <key> ...]`. A PH workbook converter exists (`MLF/scripts/util/convert_ph_bu_ground_truth_xlsx.py`, WRITES a CSV); no current converter for a JP workbook was found at the time of writing.

## Step 2: Scaffold

Owner: MLF. Artifact: a registry entry, the version folders with `.gitkeep` files, an onboarding stub. [REPOSITORY RULE: scaffold code]

- [ ] Country passed explicitly (the default is `jp`). [REPOSITORY RULE: default in the code; page 5]
- [ ] Dataset family decided; the script cannot choose it (default `vision_document_ocr`), so a different family is created by hand or by extending the script. [REPOSITORY RULE: gap]
- [ ] Form name equals the deployed document type (renames break keys in several stores). [GUIDANCE, Case DD]
- [ ] The registry now lists the form; a duplicate form name or short name is rejected. [REPOSITORY RULE: scaffold, test]
- [ ] Written down: the scaffold returns a bundle path but does not write the bundle, a policy, a knowledge file or the project copy. [REPOSITORY RULE: gap]
- [ ] How the root version of the dataset starts (input, ground truth, lineage) agreed with the owner. [REPOSITORY RULE: gap; no tool creates a root version]

Evidence: the registry entry; the folder listing; the onboarding stub path.
Command (WRITES): `ocr_eval_mlflow/scripts/setup/init_form.py --form-name <f> --short-name <s> --dataset-name <d> --dataset-version <v> --profile-id <p> [--country <c>] [--bundle-filename <name>] [--documents-per-form N]`.

## Step 3: Draft the bundle and the policy

Owner: MLF. Artifact: a draft bundle and the policy sidecar in `MLF/config/policies/`.

- [ ] Manifest keys present: form name, profile id, ground-truth CSV, sample documents, schema fields, evaluation policy, hypothesis; sample documents exist. [REPOSITORY RULE: manifest loader]
- [ ] Schema field names unique and derived from the real key row. [REPOSITORY RULE and GUIDANCE]
- [ ] Draft bundle built from the manifest and its dry run valid. READ with `--dry-run`.
- [ ] Policy sidecar written (key map, skip list, name fields, thresholds, source bundle hash). By hand.
- [ ] Order for a new form written down: draft locally, deploy by pull request, then mirror (the bundle folder holds exact service bytes). [GUIDANCE; gap]
- [ ] Constants identified for pinning; layout-exclusive fields have a routing signal. [GUIDANCE, Cases DB, AI]

Evidence: the dry-run output (validity and profile id); the policy file path.
Commands: `ocr_eval_mlflow/scripts/run/onboard_json.py --manifest <file> --output-bundle <file> [--dry-run]` (WRITES the bundle unless `--dry-run`); `ocr_eval_mlflow/scripts/util/import_legacy_form.py` (WRITES a manifest; for an older form, with its required options in Appendix C).

## Step 4: Sync the project copy

Owner: PRJ holds the copy, MLF owns the originals. Artifact: `PRJ/projects/<project>/config/`.

- [ ] The sync check run, and what it covers written down: the JP project only; for another project nothing is checked. [REPOSITORY RULE: the script takes only `--write`; project and release are module constants]
- [ ] If the copy drifts, the owner's file is copied over it by `--write`; the write never deletes files. [REPOSITORY RULE: parity code]
- [ ] For a new country project: a drift decision recorded (hand check or not checked). [GUIDANCE]

Evidence: exit code and output of the check; the coverage sentence.
Commands: `ocr_eval_projects/scripts/sync_project_config.py` (READ); the same with `--write` (WRITES).

## Step 5: Baseline run

Owner: MLF runs, WB drives. Artifact: a run record and one baseline number.

- [ ] Explicit choices written in the plan and used in the command: country, dataset, project id, version, service repository. [GUIDANCE]
- [ ] `OCR_EVAL_PROJECT_ID` set before the run; for PH it must equal the PH project id (hard check). [REPOSITORY RULE]
- [ ] One document first (a smoke); a smoke is never approval. [REPOSITORY RULE]
- [ ] Then a small matrix or a controlled experiment with the same environment and the same document set. [REPOSITORY RULE: experiments guide]
- [ ] Set size and denominator written next to the baseline. [GUIDANCE]
- [ ] No experiment run inside the service repository. [REPOSITORY RULE]

Evidence: the run key; set size; baseline number; the effective country, bundle hash and model read from the run record. Commands: `ocr_eval_workbench/scripts/run_workflow.py smoke --input <path> [...]` (one document); `python -m ocr_eval_mlflow.experiments.ekyc_matrix ...` for PH (options in Appendix C). Both write run output under the runtime folder.

## Step 6: Iterate, one lever at a time

Owner: MLF (journal schema), WB (reading). Artifact: one journal record per iteration ([[Appendix A: Templates]] 5).

- [ ] The cause class named before the edit (prompt, schema, image preparation, provider or model, postprocess, ground truth, orchestration). [GUIDANCE]
- [ ] Deterministic levers considered before prompt wording. [GUIDANCE]
- [ ] Exactly one lever changed; one of the eight approach categories chosen honestly. [REPOSITORY RULE: allowed values]
- [ ] Every changed profile value found in the run log; if not, the record is void. [GUIDANCE, Case DC]
- [ ] Mismatches reopened against the source image before deciding which side is wrong. [GUIDANCE, Cases DA, DN]
- [ ] Same condition and same document set as the baseline; a candidate is compared with the worst baseline run. [REPOSITORY RULE: experiments and metrics guides]
- [ ] Record appended; the code fills the id, the delta and the decision. [REPOSITORY RULE]

Evidence: the journal file with the new record. Commands: `ocr_eval_mlflow/scripts/run/record_iteration.py --journal ... --form-name ... --label ... --hypothesis ... --exact-pct ... --approach-category ... --condition-run-key ... --baseline-run-key ...` (WRITES); `ocr_eval_workbench/scripts/read_iteration_journal.py --journal <file> --form-name <form>` (READ).

## Step 7: Stop or continue

Owner: MLF computes, the user decides. Artifact: the stop-rule decision record ([[Appendix A: Templates]] 6).

- [ ] The code decision read: stop above 95 percent exact; or at least 4 records, the last three each with a delta under 2 (negative counts) and three different categories. [REPOSITORY RULE: `convergence_decision` and its tests]
- [ ] If a document words the rule differently (the PH guide's "three consecutive non-improving candidates"), the code governs and the difference is reported. [REPOSITORY RULE]
- [ ] After a revert, the basis for the next step is written (previous record or best kept run). [GUIDANCE, Case DO]
- [ ] A stop below target hands the open items to an owner. [GUIDANCE]

Evidence: the record's decision field and the written decision. Command: none beyond Step 6; the decision is computed when the record is appended.

## Step 8: Graduate if needed

Owner: MLF configuration, then the service repository. Artifact: a segmented profile or a second lane.

- [ ] Same-condition A/B against the whole-document baseline; latency compared only under a recorded execution contract. [REPOSITORY RULE: experiments guide]
- [ ] Maintenance touch points listed before the change: bundle copy, bundle hash in the policy, source-freeze registration, test counts, project registry hash. [GUIDANCE, Case DE; the list comes from a local note and the exact test names were not verified]
- [ ] All three test suites and the sync check re-run after the config edit. [REPOSITORY RULE: finish-every-session routine]
- [ ] A copied profile diffed against the deployed one; production-only keys not dropped. [GUIDANCE, Case DF]

Evidence: the A/B run keys; the touch-point list with each item ticked; green checks.

## Step 9: Freeze and validate

Owner: MLF. Artifact: an immutable dataset version or an official release.

- [ ] A frozen version is never edited; corrections go to a child version with a recorded trigger, decision and confirmation. [REPOSITORY RULE]
- [ ] The version verified (UTF-8 with a byte-order mark for ground truth written by the tool). [REPOSITORY RULE]
- [ ] Freeze approved by the user (`--approved-by`). [REPOSITORY RULE: tool option]
- [ ] Release validation run with the right manifest, and what it covers written down: JP four-form by default; the cache path is checked under the JP dataset path. [REPOSITORY RULE]
- [ ] For a new form: the release builder's fixed four-form table does not list it; the gap is recorded. [REPOSITORY RULE: gap]

Evidence: verify output; exit code 0 of the validation (PASS); the frozen status in the manifest.
Commands: `ocr_eval_mlflow/scripts/datasets/dataset_version.py new|add-change|apply|verify|freeze|list|log --dataset-dir <family/country/dataset> ...` (`new`, `add-change`, `apply`, `freeze` WRITE; `verify`, `list`, `log` READ); `ocr_eval_mlflow/scripts/datasets/validate_release.py [--manifest <file>]` (READ).

## Step 10: Register and pin

Owner: MLF and PRJ. Artifact: the registry manifest, the project copy, a metadata-only MLflow dataset.

- [ ] The manifest in `MLF/dataset_registry/<dataset_id>/<release>/manifest.json`; the project copy agrees on documents and ground-truth hashes. [REPOSITORY RULE]
- [ ] Metadata-only MLflow registration. WRITES (to the tracking store).
- [ ] Plans pin `<dataset folder>:<version>`; the newest version is asked from the lineage chain, never from a name or a file time; the active version updated everywhere it is named. [REPOSITORY RULE and GUIDANCE, Case DP]
- [ ] For PH: the version listing commands used, and an older version run only with a recorded reason. [REPOSITORY RULE: loader and runner]

Evidence: matching hashes; the listing output; the pin in the plan. Commands: `ocr_eval_mlflow/scripts/datasets/register_mlflow_dataset.py --release-manifest <file> [--tracking-uri ...]` (WRITES); `python -m ocr_eval_mlflow.datasets.ph_release list|newer --pinned <v>|latest --from <v>` (READ).

## Step 11: Service side

Owner: the service owner. Artifact: a pull request in the service repository, approved pushes, one real job.

- [ ] Branch `fix/` or `feat/` from a freshly pulled `develop`; never committed on `develop` or `main`. [REPOSITORY RULE]
- [ ] Both stores present: the bundled profile and the feature config for the country and form; classification config if the form is classified. [REPOSITORY RULE and Case AJ]
- [ ] A database push is a separate, approved action; push and pull request only after approval. [REPOSITORY RULE]
- [ ] Mirror refreshed after the service file exists; the mirror test passes. [REPOSITORY RULE]
- [ ] One real job run and its result read (counts and field names, no values). [GUIDANCE, Case AJ]
- [ ] Release by the release agent, not by this checklist. [REPOSITORY RULE]
- [ ] For a cached configuration (PH): cold start forced and the served model verified before an arm counts. [REPOSITORY RULE and GUIDANCE, Case Q]

Evidence: the pull request exists (number kept out of shared text); the job's status; mirror check result. Command: `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --source-root <dir> --mirror-root <dir> --check|--write`. A passed checklist is not a release approval.

## Step 12: Record knowledge

Owner: PRJ (local), workspace (map and catalog). Artifact: the form's knowledge file and map updates.

- [ ] `PRJ/projects/<project>/knowledge/forms/<form>.md` written: facts, bugs faced, attempts, open questions; dated; newest first; superseded statements marked, not deleted. [REPOSITORY RULE: knowledge template]
- [ ] Lessons about tools go to `docs/lessons.md`, not to the form file. [REPOSITORY RULE]
- [ ] Folder or script added: workspace map updated (`last_verified`); scripts also the scripts catalog. [REPOSITORY RULE]
- [ ] Health checks run; commit with a message that says what and why; the pre-commit hook not bypassed. [REPOSITORY RULE]

Evidence: the updated files; check output. Commands (READ): `ocr_eval_projects/scripts/check_workspace_map.py`, `ocr_eval_projects/scripts/check_docs.py`, `ocr_eval_projects/scripts/bugfix/case.py validate`; the catalog is regenerated by `ocr_eval_projects/scripts/build_scripts_catalog.py` (WRITES).

## Classification add-on (when the work includes labels)

[REPOSITORY RULE] for the files and options; the order is [GUIDANCE].

- [ ] Labels first: the folder of a file is its label; `labels.csv` columns exactly `file, class_code, internal_code, source, ticket, sha256, added_date`.
- [ ] A dry run first, then the run, then the endpoint check after a deploy.
- [ ] For a new country: `--dataset-dir` and `--service-repo` passed; the defaults are JP.
- [ ] The environment table of the endpoint client read before a pass or fail is trusted (Case DR).
- [ ] Confusion metrics kept apart from field accuracy.

Commands: `ocr_eval_mlflow/scripts/run/run_classification.py [--dry-run] [--mlflow]` (writes run output); `ocr_eval_mlflow/scripts/run/classification_endpoint_check.py --env <dev|uat|prod> [--dry-run]` (submits documents unless `--dry-run`; production needs `--allow-prod`).

## When is a form "done"

There is no single repository test for "done". The honest sentence is a list [GUIDANCE]:
- the baseline and the last record are in the journal with set size and denominator;
- the stop decision is written, by a named person, with its reason;
- the dataset version is frozen and validated, and the registry and project copies agree;
- the service has both stores and one real job succeeded;
- the knowledge file says what is known and what is open;
- the page says what it does not cover, and no approval is claimed.

---

Related: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix A: Templates]] | [[Appendix C: Command Reference]] | [[Appendix E: Ownership and File Map]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Ownership and File Map]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Ownership and File Map

# Appendix E: Ownership and File Map

Navigation: Previous: [[Appendix D: Onboarding Checklist]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]

> AI reader note: use this page to answer "where does this file live, who owns it, is it in git, and how may it change" for a form or country onboarding. Paths are relative to the workspace root and were checked against the file system and the workspace map at the time of writing (2026-11-27). `MLF` = `ocr_eval_mlflow`, `PRJ` = `ocr_eval_projects`, `WB` = `ocr_eval_workbench`, `SVC` = `OCR_AWS/vision-document-ocr-service`. Owner means the place whose copy is the source of truth, as the workspace map and the shared instructions state it; where the map and a README disagree, the code and the map win and the disagreement is named. Never write document values, job ids, ticket ids, account ids, table or bucket names, or host names into an answer built from this page.

---

## The ownership rule in four lines

[REPOSITORY RULE] (shared instructions and workspace map)
- The service repositories under `OCR_AWS/` own the deployed pipeline code and JSON config. They change by pull request only. No experiment and no experiment file lives there. Never edit the eKYC service (`OCR_AWS/ekyc_id_card_ocr`) without its owner: it serves more than one country.
- `MLF` runs experiments, owns `config/{forms,policies,bundles}` and mirrors the service's profiles byte for byte.
- `PRJ` registers projects, keeps config copies (checked by the sync tool), bug-fix profiles and tooling; its cases, knowledge, releases and deployments are local only, with tracked templates.
- `WB` snapshots, compares, analyses and reports; it has no config of its own. `archive_backup_OCR_eval` is history only.

```mermaid
flowchart LR
  SVC[Service repository: deployed profiles and feature configs] -->|mirror sync| MLF[MLF config: mirrors, forms, policies]
  MLF -->|sync check, JP project only| PRJ[PRJ project folder: copies, profiles, local knowledge]
  MLF -->|datasets and manifests| REL[Releases: registry manifest and project copy]
  WB[WB: audit, run, record, read] --> MLF
  PRJ --> REL
```

Direction matters: for a deployed form the service is the source and MLF mirrors it; for a draft form the first draft is local and reaches the service by pull request (guidance, page 3).

## Which folder for which step

| Step (page 3) | Primary folder | Owner | Git |
|---|---|---|---|
| 0 Intake | `MLF/datasets/_templates/` (checklist), the dataset version's `input/` and `ground_truth/` | MLF (data), user | Templates tracked; `input/` and `ground_truth/` git-ignored |
| 1 Read the ground truth | `WB/scripts/audit_gt.py` with `WB/src/ocr_eval_workbench/gt_audit.py`; loader in `MLF/src/ocr_eval_mlflow/evaluation/ground_truth.py` | WB (audit), MLF (loader) | Tracked |
| 2 Scaffold | `MLF/scripts/setup/init_form.py`, `MLF/src/ocr_eval_mlflow/onboarding/scaffold.py`, `MLF/config/forms/registry.json` | MLF | Tracked |
| 3 Draft bundle and policy | `MLF/scripts/util/import_legacy_form.py`, `MLF/scripts/run/onboard_json.py`, `MLF/config/bundles/`, `MLF/config/policies/` | MLF | Tracked |
| 4 Sync project copy | `PRJ/scripts/sync_project_config.py`, `PRJ/src/ocr_eval_projects/parity.py`, `PRJ/projects/<project>/config/` | PRJ copy, MLF owner | Tracked |
| 5 Baseline run | `WB/scripts/run_workflow.py`, `MLF/src/ocr_eval_mlflow/experiments/`, runtime under `~/ocr_runtime/<project_id>/` | MLF runs, WB drives | Code tracked; runtime outside the repository |
| 6 Iterate | `MLF/scripts/run/record_iteration.py`, `WB/scripts/record_iteration.py`, `WB/scripts/read_iteration_journal.py`, `MLF/src/ocr_eval_mlflow/onboarding/iteration.py` | MLF (schema), WB (reading) | Code tracked; the journal file is where you put it (local knowledge or case folder) |
| 7 Stop or continue | `convergence_decision` in `iteration.py` | MLF | Tracked |
| 8 Graduate | `MLF/config/bundles/`, `MLF/config/policies/`, `MLF/migration/source_freeze.json`, then the service repository | MLF, then SVC | Tracked; service by pull request |
| 9 Freeze and validate | `MLF/scripts/datasets/dataset_version.py`, `MLF/scripts/datasets/validate_release.py`, `MLF/scripts/datasets/create_official_four_form_release.py` | MLF | Tracked code; version data git-ignored |
| 10 Register and pin | `MLF/dataset_registry/<dataset_id>/<release>/manifest.json`, `PRJ/projects/<project>/releases/`, `MLF/scripts/datasets/register_mlflow_dataset.py` | MLF, PRJ | Registry tracked; project `releases/` local only |
| 11 Service side | `SVC/app/pipeline/resources/{bundled_profiles,feature_configs,classification}` | The service owner | Independent repository, its own remote |
| 12 Record knowledge | `PRJ/projects/<project>/knowledge/` (templates in `docs/templates/knowledge/`), `.github/workspace-map.json`, `docs/guide/scripts-catalog.md` | PRJ (local), workspace | Knowledge local; map and catalog tracked |

## Files of one form, by name

For a JP form called `<form>` with a dataset folder `<dataset>`. The first column is the file; the others tell who changes it and whether it is in git.

| File or folder | Holds | Owner | In git? | How it changes |
|---|---|---|---|---|
| `MLF/config/forms/registry.json` | The form registry: form name, short name, dataset name, default bundle, documents per form, country | MLF | Yes | Written by the scaffold (a duplicate name is rejected) or by hand |
| `MLF/config/forms/onboarding/<form>.json` | The onboarding stub the scaffold writes (empty sample documents and schema fields, default evaluation block) | MLF | Yes when it exists | Written by the scaffold; the folder does not exist until a form has been scaffolded (not present at the time of writing) |
| `MLF/config/bundles/<form>.<profile>.unified.json` | The bundle: the exact service source JSON, byte for byte | The service (source), MLF (copy) | Yes | After the service file exists, by the mirror sync; the scaffold names the file but does not write it |
| `MLF/config/policies/<form>.v2.json` | The evaluation policy sidecar: key map, skip list, name fields, thresholds, source bundle hash, overrides | MLF | Yes | By hand; a changed bundle needs its hash updated here |
| `MLF/config/bundled_profiles/`, `MLF/config/feature_configs/` | Byte mirrors of the service's deployed profiles and feature configs | The service | Yes | `MLF/scripts/util/sync_ocr_aws_config_mirror.py`; guarded by a test that compares bytes |
| `MLF/migration/source_freeze.json` | The registered bundle count and hashes (touched when a second lane is added) | MLF | Yes | By hand, with test counts (Case DE) |
| `MLF/datasets/vision_document_ocr/jp/<dataset>/versions/<version>/` | The version's `input/`, `ground_truth/`, `lineage.json`, `mlflow_dataset_manifest.json`, README, changelog | MLF | Manifests and lineage are not ignored; `input/` and `ground_truth/` are git-ignored | New versions only by `dataset_version.py` (children only); the first version by hand after the scaffold (gap) |
| `MLF/datasets/<family>/<country>/<dataset>/bu_reported_cases`, `discovered_cases`, `synthetic_cases` | BU cases, discovered cases, synthetic cases (names as in the JP request-form dataset at the time of writing) | MLF | Snapshots and ledgers yes; discovered cases local only | By the case tool and the dataset tool |
| `MLF/dataset_registry/ocr_forms_four/<release>/manifest.json` | The official four-form release record (JP) | MLF | Yes | By the release builder; checked by `validate_release.py` |
| `PRJ/projects/vision_document_ocr/config/{bundles,forms,policies,workbench}` | The project's copies of the above, and the profile registry owned by the project | PRJ (copy), MLF (owner of forms, policies, bundles) | Yes | `sync_project_config.py --write`; it never deletes |
| `PRJ/projects/vision_document_ocr/releases/` | The project's release copies (manifest, ground-truth map, descriptor, changelog) | PRJ | No (templates tracked) | By hand from the templates; must agree with the registry on documents and hashes |
| `PRJ/projects/vision_document_ocr/knowledge/forms/<form>.md` | Facts, bugs faced, attempts, open questions (four sections) | PRJ | No | By hand, after every session; stale entries are marked, not deleted |
| `PRJ/projects/vision_document_ocr/bugfix_profile.json` and `bugfix_profile.example.json` | Company identifiers and gates (local file) and the sanitised tracked copy | PRJ | Example yes, real file no | Copy the example, fill the placeholders |
| `SVC/app/pipeline/resources/bundled_profiles/` and `feature_configs/` | The deployed profile and the per-country-and-form feature config | The service owner | Yes, in the service repository | Pull request from a `fix/` or `feat/` branch off a freshly pulled `develop` |
| `SVC/app/pipeline/resources/classification/` | The classification profile and the forward-forms config | The service owner | Yes, in the service repository | Pull request; the form name must match the document type |

## Files of a country project (PH as the worked structure)

| File or folder | Holds | Owner | In git? |
|---|---|---|---|
| `PRJ/projects/ekyc_id_card_ph/project.json`, `README.md`, `bugfix_profile.example.json` | Project context (country, lanes, classification, namespace), the readme, the sanitised profile | PRJ | Yes |
| `PRJ/projects/ekyc_id_card_ph/config/` (`bundles/README.md`, `categories.json`, `forms/registry.json`, `policies/README.md`, `service_document_types.json`, `workbench/`) | No local bundle on purpose; categories and forms lists (they lag the dataset README; see below) | PRJ | Yes |
| `PRJ/projects/ekyc_id_card_ph/{cases,knowledge,prompt_iteration,migrations,data}` | Local work (tracked READMEs and templates only) | PRJ | No |
| `MLF/config/policies/ph_id_card.v2.json` | The PH policy: metadata skip columns, per-category applicability, plugin name | MLF | Yes |
| `MLF/src/ocr_eval_mlflow/evaluation/ph_ekyc.py` | The PH scoring plugin | MLF | Yes |
| `MLF/datasets/ekyc_id_card/ph/id_card/versions/<version>/` | `input/<CATEGORY>/`, the ground-truth file, `source_mapping.csv`, `release_manifest.json` | MLF | The release manifest and README are not ignored (checked with git); `source_mapping.csv`, the ground-truth file and `input/` are git-ignored |
| `MLF/src/ocr_eval_mlflow/datasets/ph_release.py` | The fail-closed loader and the version-chain commands | MLF | Yes |
| `MLF/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` | The PH matrix runner with the project-id check | MLF | Yes |
| `OCR_AWS/ekyc_id_card_ocr/` | The deployed eKYC service, with its configuration in a CDK app-config folder; the model and prompt live there | The service owner (shared across countries) | Independent repository |

Two disagreements to know (at the time of writing): the PH category count differs between the dataset README and the project's category file and registry (page 7: the sources disagree; re-count), and the datasets README still describes a classification `versions/` folder that does not exist (the folder wins).

## Local-only and outside the repository

[REPOSITORY RULE] (`docs/local-data-map.md`). Ignored does not mean backed up: ignored folders have no git history, so do not delete them and keep a separate copy of what you need to survive a disk loss.

| Location | Holds | Note |
|---|---|---|
| `PRJ/projects/<project>/{cases,deployments,knowledge,releases,migrations,prompt_iteration,data}` | Tickets, releases, lessons, prompt iterations, images | Tracked README or `_templates/` explains each |
| `MLF/datasets/**/{input,ground_truth,predictions,selected_inputs,archive}` and csv, xlsx, zip files | Customer data | Never committed |
| `PRJ/projects/*/bugfix_profile.json` | Company identifiers | The example is tracked |
| `MLF/config/env/endpoints.local.json` | Endpoint per environment | The example is tracked |
| `~/ocr_runtime/<project_id>/` | MLflow store and artifacts, runs, reports, catalogs | Set `OCR_EVAL_PROJECT_ID` first; never open the SQLite file directly |
| `/tmp/<ticket>_scratch/` | Scratch scripts and value notes | Disposable; copy results you need into the evidence folder |
| `OCR_AWS/`, `archive/`, `archive_backup_OCR_eval/`, `notion/`, `docs/archive/` | Independent repositories, history, this series | Not part of the workspace repository |

## Git rules per place

[REPOSITORY RULE] (shared instructions)

| Place | Branch rule | Push and review |
|---|---|---|
| Workspace repository (`MLF`, `PRJ`, `WB`, `docs`, `.github`) | One branch, `main`; start with a clean `git status`; commit at milestones; never amend or rewrite history; tag before anything destructive | No push without approval; no remote unless the user adds one |
| Each `OCR_AWS/*` repository | Only on a `fix/` or `feat/` branch from a freshly pulled `develop`; never commit on `develop` or `main`; leave the repository on `develop` at session end | Push and pull requests only after approval |
| Ignored folders | No history | Do not delete; never stash, restore, reset or clean work you did not create |

Asked before: push, pull request create or abandon, a database write, a deploy, a delete, a ticket comment or status change, an email, loading or unloading a scheduler. [REPOSITORY RULE]

## Where a new file goes (decision table)

[GUIDANCE]

| You have... | Put it in | Not in |
|---|---|---|
| A new form's schema, policy, bundle draft | `MLF/config/` | The service repository (until the pull request) |
| An experiment script or a run | `MLF/scripts/` or `WB/scripts/`, runtime under `~/ocr_runtime/` | `OCR_AWS/` |
| A new dataset version | The dataset tool (children), or by hand for a first version | An edit of a frozen version |
| A lesson about this form | `PRJ/projects/<project>/knowledge/forms/<form>.md` | `docs/` (tool lessons go to `docs/lessons.md`) |
| A ticket's progress | The case folder's record and hand-off note | `docs/README.md` |
| A scratch script or value dump | `/tmp/<ticket>_scratch/` | The case's `data/` folder (original and one-row ground truth only) |
| A new folder or script | Update `.github/workspace-map.json` and the scripts catalog | Anywhere unlisted |

---

Related: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix D: Onboarding Checklist]] | [[Appendix F: Workshop Exercise Answer Key]] | [[Appendix H: Source Map and Where to Look in the Repository]]

Navigation: Previous: [[Appendix D: Onboarding Checklist]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Workshop Exercise Answer Key

# Appendix F: Workshop Exercise Answer Key

Navigation: Previous: [[Appendix E: Ownership and File Map]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: this page holds the answers and the worked reasoning for the six exercises on page 9. All data in the exercises is invented (SIMULATION). The stop-rule results and the loader results below were produced on 2026-11-27 by calling the real code (`append_iteration` and `load_two_row_csv`) on these exact values in a scratch folder, so they are not hand arithmetic. If the code changes, rerun the recipe at the end; the repository wins over this page. Do not use the invented values as real expected values. Where an exercise has more than one defensible answer, the page says so and gives the reasoning that decides it.

---

## How to use the key

- Mark by reasoning, not by matching words. A pair that names the right lever and the right evidence has the answer, even if the label differs.
- Alternatives are accepted only when the reasoning names the check that would settle it.
- Sources: loader `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`; stop rule `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py`; matching `evaluation/policies.py`; defaults on page 5 and the tool limits in [[Appendix C: Command Reference]].

## Exercise 1: derive a schema from a two-row ground-truth header

**Column labels.**

| Column | Key | Role | Why |
|---|---|---|---|
| File | `FileName` | File key | The loader uses it to name documents and removes it from the field mapping |
| Form title | `formTitle` | Constant | The same text on all four rows: pin it in postprocessing, do not prompt it (Case DB) |
| Holder name | `holderName` | Scored candidate | Four distinct values |
| Holder name (reading) | `holderNameReading` | Scored candidate | Four distinct values |
| Issue date | `issueDate` | Scored candidate | One blank is a valid expected value: the document has no date |
| Issue date (as printed) | `issueDateRaw` | Shadow field | The printed text of the date; blank where the date is blank. Scored or not is a policy choice |
| Remark | `remark` | Sparse optional | Filled on one row of four |
| Status | none | Label-only | A label and no key; the value is `ok` everywhere |

**Loader predictions (checked on the real loader).**

| Case | Result |
|---|---|
| Last column, default settings | Loaded as a field with the empty key: 7 fields per document (six named plus the empty key) |
| Last column, `drop_unkeyed_columns` on | Ignored: 6 fields per document |
| A ninth column also without a key, default | Error: field keys must be unique (two empty keys are equal) |
| The same ninth column, option on | Both ignored: 6 fields |
| (a) third data row has one cell fewer | Error naming row 5 (the two header rows count): 7 values, expected 8 |
| (b) `a.jpg` twice | Error: duplicate ground-truth document |
| (c) label row shorter than key row | Error: label and key rows must have equal length |
| (d) one header row only (the 4-row file loses its label row) | Error: missing file key FileName, because the key row is read as labels and the first data row as keys. The message about two header rows appears only for a file with fewer than 2 rows |
| Extra: no `FileName` key | Error: missing file key |

**Reasoning.** The default keeps every column, so the label-only column survives as a field named with an empty string. One such column works by accident; a second one breaks the uniqueness check. The option exists for exports with label-only status columns. The error for a short row names a row number counted from the top of the file, including both header rows.

**Schema to hand over.** `formTitle` (pinned by a rule), `holderName`, `holderNameReading`, `issueDate`, `issueDateRaw`, `remark`: six keys after the file key. How many are scored is a policy decision in `gt_skip_columns`. Workshop choice: if the pair skips `formTitle` and `issueDateRaw`, four are scored.

**Think about.** Ask the consuming team whether anyone uses the printed string. If it only supports the conversion to a date, keep it in the schema and leave it unscored. A constant column removes one field from prompt tuning: a rule always gives the right value.

Common wrong answers: "the loader ignores the blank key" (not by default); "the file key is a scored field" (the loader removes it); "a blank date is an error" (it is a valid expected value).

## Exercise 2: spot the hardcodings

| # | Hidden assumption | Evidence to read | Plausible number or error? |
|---|---|---|---|
| R1 | The country defaults to `jp`, so the registry entry and the dataset folder go under the JP path; the family is also fixed to the default. The script has --country (default jp); the sheet omits it, so the entry and folder go under JP | The registry entry and the created folder path | Silent: folders look fine |
| R2 | The scaffold returns the bundle path but writes no bundle | Whether the file exists | Error later, at the first run |
| R3 | Without a project config the country becomes `jp`; the feature-config key then reads as `jp#<form>` | The country in the run's recorded manifest | Plausible: the run completes on the wrong config |
| R4 | The sync check covers one project and one release (constants); PASS says nothing about X | The project id constant in the parity module | Plausible: a green PASS |
| R5 | The default manifest is the JP four-form release and the path check expects JP folders | Which manifest was validated | Plausible: a green PASS |
| R6 | A dead parameter: the active path did not read the value, the log still shows 150 | The run log line for the changed value | Plausible: a clean 0.0 |
| R7 | The default dataset is the JP classification folder and the default service repository is the checkout in this workspace | The plan printed by the dry run | Plausible: 40 documents planned from the wrong set |
| R8 | None. This is the guard pattern: the project id is checked, the version is explicit, the model verification is stated | n/a | n/a |
| R9 | A generated narrative carries wording from the first form (series guidance; the case came from an older note) | The headline of the first report | Plausible: fluent text about the wrong form |

**Where the fix is a sentence.** R4 (and R5): write in the plan "drift and release validation for country X are not checked by these tools". There is no option that makes the JP-bound check cover X.

**Nuance.** R3 is exact in code: with `--project-config` the country comes from the project file; without it the country becomes `jp`. One of the two must be given.

R8 has a condition: if the model verification is `asserted`, the arm is unverified and must be labelled so (Case Q). The line is clean as a pattern, not as proof of the served model.

## Exercise 3: choose the next lever

| # | Cheapest lever | Category | Check before spending an iteration |
|---|---|---|---|
| S1 | No deterministic lever. A focus crop as a second lane, or a model decision | `segmentation` or `model_swap` (only after a same-condition A/B) | Confirm on the images that the handwriting is legible; ask whether the consuming team uses the field. An honest limit may be the answer |
| S2 | Evaluator policy: add the field to `canonical_name_fields` | `evaluation_scoring_rule` | Look at the images: no gap printed. The convention belongs to the scorer, not to a guess in postprocessing |
| S3 | A deterministic conversion from the raw printed value in postprocessing | `postprocess_normalization` (`date_extraction_redesign` if you restructure the extraction) | Compare the raw value with the image for the 5 cases; check the era table. The fifth case is a misread: reopen the image |
| S4 | A rule keyed on another field's own output (a layout signal) | `routing_logic` | Mismatch counts before and after the instruction are equal: it was ignored (Case AI). Find a reliable signal in another field |
| S5 | Widen the band overlap or recalibrate the region | `segmentation` | Cross the empty predictions with the document suffix: empty, not wrong, on one layout (Case Z) |
| S6 | Not a lever | none | Find the value in the log. It is absent: the change did not take effect. Fix the wiring or pick another lever (Case DC) |

**What the journal number shows for S2.** The default plugin compares exact matches by strict equality; the canonical name rule changes only the canonical match (`canonicalize` strips whitespace in name fields, and `exact` is `predicted == ground_truth`). So a whitespace rule moves canonical accuracy and leaves exact accuracy where it was. If the journal holds `exact_pct`, the delta is 0.0, and the code counts a 0.0 as a low gain although the lever worked. Decide the measure before the first record (page 6) or record the change as a baseline definition, not as an iteration.

**S6 is not an iteration.** Do not count a change that never reached the path. Note it in the plan and return to the symptom.

**Think about.** The data owner gets S2 (a convention the images do not show) and, if the handwriting is unreadable, S1. S1 ends in an honest limit.

## Exercise 4: stop or continue

All values below come from running the real append function on the exact records of page 9. The delta is `exact_pct` minus the previous record, rounded to two decimals.

| Journal | Record | Category | Exact | Delta | Decision |
|---|---|---|---|---|---|
| 4A | v1 | baseline | 70.0 | none | continue |
| 4A | v2 | postprocess_normalization | 88.0 | +18.0 | continue |
| 4A | v3 | routing_logic | 95.0 | +7.0 | continue |
| 4A | v4 | segmentation | 95.4 | +0.4 | stop_accuracy_target |
| 4B | v1 to v3 | baseline, postprocess_normalization, routing_logic | 70.0, 71.0, 72.5 | none, +1.0, +1.5 | continue |
| 4B | v4 | segmentation | 74.5 | +2.0 | continue |
| 4C | v1 to v4 | baseline, postprocess_normalization, postprocess_normalization, routing_logic | 70.0, 71.0, 72.0, 72.5 | none, +1.0, +1.0, +0.5 | continue |
| 4C | v5 | segmentation | 73.0 | +0.5 | stop_low_gain_streak |
| 4D | v1 | baseline | 60.0 | none | continue |
| 4D | v2 | postprocess_normalization | 75.0 | +15.0 | continue |
| 4D | v3 | routing_logic | 76.5 | +1.5 | continue |
| 4D | v4 | model_swap (reverted) | 71.0 | -5.5 | continue |
| 4D | v5 | segmentation | 77.5 | +6.5 | continue |
| 4D | v6 | rendering_resolution | 78.0 | +0.5 | continue |
| 4D | v7 | evaluation_scoring_rule | 78.6 | +0.6 | continue |
| 4D | v8 | date_extraction_redesign | 79.0 | +0.4 | stop_low_gain_streak |

**Reasoning per journal.** The last-three window never includes v1, because the baseline has no delta.
- 4A: the accuracy check comes first and is strict. 95.0 is not above 95, and there are only three records at v3. At v4, 95.4 is above 95, so the code stops on the target whatever the deltas or categories are.
- 4B: at v4 there are four records, the last three have three distinct categories, but the newest delta is exactly 2.0. The rule asks for strictly under 2, so it continues.
- 4C: at v4 the last three records are v2, v3, v4 with categories postprocess_normalization, postprocess_normalization, routing_logic: two distinct values. Every delta is small, and it still continues. At v5 the last three (v3, v4, v5) have three distinct categories and deltas +1.0, +0.5, +0.5: stop.
- 4D by the code: the window of the last three records must be all under 2. v4 is -5.5 (negative counts as low), but v5 is +6.5, because the delta is against the reverted record. v5 stays in the window at v6 and v7. At v8 the window is v6, v7, v8: +0.5, +0.6, +0.4 with three distinct categories, so the code stops at v8.

**The human reading at v5 (4D).** Compare each step with the best kept run: after v3 the best is 76.5. The reverted swap gives no gain, and v5 gives 77.5 minus 76.5, which is +1.0. A person sees v3 (+1.5), the reverted swap, and v5 (+1.0): three small steps from three categories, and would stop at v5. The code does not: its v5 delta is +6.5. Neither reading is wrong as arithmetic. They answer different questions.

**What goes in the journal.** The code fills `convergence_decision` and the stored delta; do not edit them. After the revert write it down (in the hypothesis or the guardrails of v5): "v4 reverted; compared with v3". If you stop at v5 on the human reading, that is a human decision with a written reason, not the code's result (page 6, Case DO).

**Think about.** Who writes the stop decision? The user, on the basis of the computed decision and the written reading. Also state the set size: on a small set 0.4 points can be less than one field.

Common wrong answers: counting `baseline` as a category in the window at four records (it is outside the last three); treating 95.0 as a stop; counting a negative delta as "not low".

## Exercise 5: plan a new-country project skeleton

| Class | Cards | Reason |
|---|---|---|
| Do now, in this order | N, J, A, B, D, F, L, H | See below |
| Do at the end | K | Folders and scripts exist by then: update the workspace map and the scripts catalog |
| Do, but not as written | I | Run the three repeats, but a baseline is not an approval; approval is a separate decision with its own evidence |
| Do not | C, E, G, M | See below |

**Order and owners.**

| # | Card | Owner | Note |
|---|---|---|---|
| 1 | N, ask which fields the consumer uses | The user and the business-unit liaison | Optimisation then targets those fields |
| 2 | J, stop rule and gates | The user decides, the plan records | Gates are a proposal until a human tunes them; small categories make per-category gates advisory (Case DQ) |
| 3 | A, project folder and project file | Project folder (tracked project file and example; local bug-fix profile) | Data classification, lanes and mounts |
| 4 | B, converter | Evaluation repository | Record unmatched rows and unavailable fields; read the output with the strict loader and the metadata-only audit |
| 5 | D, dataset folder and one frozen version | Evaluation repository | No tool creates the root version: place inputs and ground truth by hand and ask the owner how the ledger starts; inputs and ground truth stay out of git |
| 6 | F, policy | Evaluation repository | Metadata columns skipped, field applicability per category; read the evaluated-field count |
| 7 | L, how to know which model served | Evaluation repository runner and the evidence scripts | A configuration cache means a deployed version is not proof (Case Q) |
| 8 | H, runner with hard project-id check | Evaluation repository | Explicit dataset version, never "latest" |

**Do not, with reasons.**
- C: the second country's service keeps its model and prompt in its own configuration; a copied first-country bundle answers the wrong question (page 7).
- E: the service repository changes by pull request from a `fix/` or `feat/` branch off a freshly pulled `develop`, by its owner; never directly on `develop`.
- G: the sync check covers one project and one release; its PASS says nothing about country X. Write that sentence in the plan instead.
- M: documents and expected values are customer data; only manifests, hashes and code are tracked.

**Think about.** The decision card is J (and N is a question to a person). The checks that stay silent about X are the sync check (G) and the release validation, both bound to the first country.

## Exercise 6: who owns which file

| # | Owner folder | In git? | How it changes | Copy checked by |
|---|---|---|---|---|
| F1 bundled profile | Service repository (bundled profiles resources) | Yes, in the service repository's own history | Pull request | The mirror check `sync_ocr_aws_config_mirror.py` and its test |
| F2 feature config | Service repository (feature configs, one folder per country and form) | Yes, same | Pull request; the database item is pushed separately and asked first (Case AJ) | The same mirror check |
| F3 policy sidecar | Evaluation repository, `config/policies/` | Yes, workspace repository | By hand | `sync_project_config.py` (the copy in the project folder) |
| F4 registry entry | Evaluation repository, `config/forms/registry.json` | Yes, workspace repository | `init_form.py` writes it; hand edits are possible | `sync_project_config.py` (forms copy) |
| F5 ground-truth CSV | Evaluation repository, dataset folder, `ground_truth/` | No: git-ignored customer data, no history | A new child version through `dataset_version.py`; never edited in place | Hashes: `validate_release.py`, `dataset_version.py verify` |
| F6 official release manifest | Evaluation repository, `dataset_registry/<dataset>/<release>/` | Yes, workspace repository | A release script or by hand | `sync_project_config.py` (release drift) and `validate_release.py` |
| F7 knowledge note | Project folder, `knowledge/forms/` | No: local only, no history | By hand | None |
| F8 bug-fix profile | Project folder | No: local only (real identifiers) | By hand | The tracked sanitised example sits beside it, not checked against it |

**No git history in the workspace repository:** F5, F7, F8 (and the project copy of a release, which is local). F1 and F2 have history, but in the service repository.

**Never paste into a chat or a ticket:** F5 (customer values) and F8 (real identifiers). Names, counts and hashes are fine in local records.

Caveats: the sync check covers the JP project only (page 5); the mirror-to-service step for a new form's bundle is described in one place only as series guidance (draft, pull request, mirror).

## Rerun recipe (stop rule)

Run from the evaluation repository with the source path set, in the project's own interpreter. It writes only a temporary file.

```
import pathlib, tempfile
from ocr_eval_mlflow.onboarding.iteration import append_iteration

rows = [(60.0, "baseline"), (75.0, "postprocess_normalization"), (76.5, "routing_logic"),
        (71.0, "model_swap"), (77.5, "segmentation"), (78.0, "rendering_resolution"),
        (78.6, "evaluation_scoring_rule"), (79.0, "date_extraction_redesign")]
journal = pathlib.Path(tempfile.mkdtemp()) / "sim.json"
for pct, category in rows:
    r = append_iteration(journal, form_name="sim_form", label="l", hypothesis="h", exact_pct=pct,
                         approach_category=category, condition_run_key="c", baseline_run_key="b")
    print(r.iteration_id, r.delta_pp, r.convergence_decision)
```

Expected: `stop_low_gain_streak` only on the last line. Change the rows to try the other journals.

Related: [[9. Workshop: Paper Exercises]] | [[6. Iteration, Journals and the Stop Rule]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix E: Ownership and File Map]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (told by letter in [[8. Case Studies: Onboarding Surprises]], without ticket ids, job ids or values), from the code and tests that define the loader, the scaffold and the stop rule (Appendix H), from the shared instructions and the guides in `docs/guide/`, and from the tool limits stated on pages 3, 5 and 7. A row that rests on a local note or on something we did not verify says so. Marks: Case letters refer to page 8; "gap" means a known tool limit, not a rule. Never add document values, job ids, ticket ids, account ids, table, bucket or host names when you use these rows in a ticket or a message.

---

## Intake and ground truth

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing the schema from a field list before opening the ground-truth file | Fields the file does not have, or the reverse; scoring that skips fields silently (page 2) | Open the file first; derive the schema from the key row; the manifest loader refuses a file that does not load |
| Not asking which fields the consumer really uses | Effort goes to fields nobody reads | Ask for the list at intake and record it in the plan |
| Accepting a ground truth confirmed by nobody | The first mismatches may all be errors of the authored file (Case DN) | Record who confirmed it; for a self-authored file say "pseudo-ground-truth" and reopen the image for every mismatch |
| Assuming every mismatch is a model error | Effort is spent on points the model cannot fix (Case DA) | Reopen the source image; give each mismatch a verdict: model, ground truth, schema or scoring |
| Editing a frozen ground truth | History is lost; hashes no longer match | A correction is a new child version with a trigger, a decision and a confirmation |
| Sending suspected ground-truth errors to nobody | They stay in the tail of the accuracy | Send them to the data owner; track the answer in the plan |
| Scoring a missing ground-truth value as zero | The metric punishes the model for a data gap | Leave unknown cells empty, record unmatched rows and unavailable fields, exclude them from denominators |
| Putting document values into chat, a ticket or a note | Customer data leaves the secure place | Counts, hashes, field names and aliases only |
| Converting an extensionless object to give it an extension | The bytes and the hash change | Rename by real format only; never convert or re-encode |
| Assuming a converter exists for a JP workbook | I found none in the current scripts folder; only the PH workbook converter exists | Plan the converter as work; re-read its output with the strict loader |

## Schema and policy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Prompting a constant value | A prompt can be ignored (Case DB) | Pin it in postprocessing |
| Chasing name spacing with postprocessing guesses | The split cannot be inferred reliably | Use the policy's canonical name fields (Case DG) |
| Fixing full-width versus half-width characters by wording | The model normalises them on its own | A deterministic character rule (Case X) |
| Listing a field in the skip list and then reading a pass as evidence | A skipped column is never scored; a case can pass on zero fields (Case C) | Read fields evaluated after every policy change |
| Forgetting the key map when the ground truth names differ from the schema | Fields are compared against nothing | Add `gt_key_map` entries; normalise legacy combined columns before scoring (Case DF) |
| Hand-editing a copied bundle in the evaluation repository | The folder must hold the exact service bytes; a mirror test compares them | Change the service file by pull request, then mirror |
| Changing a bundle and not its hash in the policy | The sidecar no longer matches its source | Update `source_bundle_sha256` with the bundle |
| Copying a whole production profile over a draft | A production-only setting is dropped (Case DF) | Copy, then diff, and restore what is missing |

## Hardcodings and green checks

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Running a command without the country | Several tools default to `jp`; a run may read the JP configuration key | Pass the country on every command and write the command line in the plan |
| Using the scaffold for a different dataset family | The script cannot choose the family (gap) | Create the folders by hand, or extend the script |
| Reading "sync check PASS" as "the new project is in sync" | The check names the JP project and one release as module constants | State which project the check covers; decide drift for the new project separately |
| Using the default release validation for a new form | The default manifest is the JP four-form release and the path check is JP only | Use a manifest option or a loader for the new layout |
| Assuming the release builder will include the new form | It has a fixed four-form table (gap) | Record the gap; plan a builder or a hand-made manifest with the owner |
| Reading 0.0 points as converged | The parameter may be dead (Case DC) | Find the changed value in the run log; if absent, the record is void |
| Not checking what the harness feeds the model | Scores that production does not reproduce (Case AU) | Compare image size, resolution and file handling with production |
| Not reading the first generated report for first-form wording | Narratives may carry another form's names | Fix the shared generator, not the output |
| Assuming a form name can be changed in one place | The name is an identity used in the registry, policy file names, service keys and classification types (Case DD) | Rename once, then search for the old name everywhere |

## Iteration and the stop rule

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Changing several levers in one run | You cannot attribute the change | One lever, one record |
| Tuning before a baseline exists | You cannot tell a gain from noise | One honest baseline with set size and denominator first |
| Starting with prompt wording | Deterministic levers are cheaper and do not depend on compliance | Pin, rule, routing signal and scoring rule first (page 2) |
| Keeping a prompt instruction nobody measured | "Leave the other layout empty" had no effect (Case AI) | Compare mismatch counts before and after; use a deterministic signal from another field |
| Relabelling categories to build a streak | The stop rule depends on honest categories | Choose the category by the lever, never by the result |
| Using the same category twice and expecting a stop | Three distinct categories are required | Try a genuinely different lever; there is no "refinement" category |
| Applying the PH guide's "non-improving" wording to a form | It differs from the code (gain under 2 points, different approaches) | The code governs; report the difference |
| Forgetting that the delta is against the previous record | After a revert the next delta is measured against the reverted run (Case DO) | Write the revert and the basis in the journal; do not edit a stored delta |
| Treating a negative delta as "no streak" | The code counts it as under 2 | Read the code's rule, not the intuitive one |
| Quoting a percentage without the set size | One document is about 8 points on 12 marked documents | Put set size and denominator beside every number |
| Declaring the stop without a written reason | A stop that depends on how the delta is read cannot be audited | Fill the stop-rule decision record ([[Appendix A: Templates]] 6) |
| Treating the computed decision as the user's decision | The code gives advice; the human decides | Record who decided and why |

## Layout, regions and graduation

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calibrating one region on one layout | Empty (not wrong) predictions on the other layout (Case Z) | Check empty versus wrong by layout; widen the overlap generously |
| Assuming a fix for new-layout fields works on old-layout documents | Layout-exclusive fields behave differently | Read the remarks column; test both layouts |
| Graduating to a second lane without a touch-point list | A chain of red checks, one per forgotten place (Case DE) | List bundle copy, hash, source-freeze registration, test counts and registry hash first |
| Comparing latency across different execution contracts | The numbers are not comparable | Record the execution contract or say "not comparable" |
| Adopting a hybrid design without a same-condition A/B | A slower, slightly worse design may look attractive (Case DT, from a local note) | Test against the baseline and the narrow second lane under the same conditions |

## Datasets, releases and pins

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Remembering the newest version by name | After a new frozen version, pins and constants named the older set for weeks (Case DP) | Ask the lineage chain; update the active version; search for the old name |
| Running "latest" | The runner refuses it for PH on purpose | Pass an explicit version; use `--allow-older-version` only with a recorded reason |
| Renaming a dataset or its logical name | Run identity hashes use the logical dataset name and source version | Never rename them |
| Assuming no tool is needed for the first version | No tool creates the root version (gap) | Place the first version by hand; agree the lineage start with the owner |
| Mixing PH and JP release records | They use different schemas and places | Check the manifest schema of the loader you use |
| Ignoring the project copy of a release | Documents and hashes must agree with the registry | Compare the project copy with the registry manifest |

## Second country

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Copying the JP bundle path to a country whose service keeps the model elsewhere | A local bundle that nobody reads | PH has no local bundle on purpose; record where model and prompt live |
| Taking a deployed configuration version as proof of the served model | The service reads configuration once per warm container (Case Q) | Force cold starts; verify from provider events; label an unverified arm `asserted` |
| Applying per-category gates to categories of 3 to 5 documents | One document moves a category by 20 to 33 points (Case DQ) | Name the categories in the verdict; gate on the mean and the worst repeat |
| Trusting a category count from one file | The sources disagree | Re-count and date it |
| Quoting a gate value from memory | The local profile may be newer than the tracked example | Read the local profile; say which file |
| Assuming the PH project has an automatic drift check | The sync check does not cover it | Write the manual check or the risk |

## Classification

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Running the classification harness with defaults for a new country | The defaults are the JP dataset and this workspace's service checkout | Pass `--dataset-dir` and `--service-repo` |
| Reading `generation_mismatch` as a wrong class | The client asked an endpoint generation that the environment lacks (Case DR) | Read the environment table; fix the generation, not the label |
| Mixing confusion metrics with field accuracy | The numbers answer different questions | Report them apart, per source |
| Treating a wrongly classified document as a ground-truth edit | It is a classification case | Add it through the case tool and verify |
| Skipping the dry run | A large run against the wrong profile or dataset | `--dry-run` first |

## Service side and claims

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Pushing only the bundled profile | The first job fails on a missing feature config (Case AJ) | Push both stores; run one real job |
| Committing on `develop` or `main` of a service repository | Breaks the repository rule | Use a `fix/` or `feat/` branch from a freshly pulled `develop` |
| Running experiments inside the service repository | The service layer holds no experiment files | Run them from the evaluation side |
| Writing to the database without asking | A shared system changes | Ask first; the write is a separate action |
| Calling a smoke or a local run an approval | No approval claim is allowed | Say "directional" and name the evidence level |
| Ending a session with a dirty service repository on a feature branch | The next session starts in an unknown state | Leave it on `develop` |

## Records and process

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Not writing the knowledge file | The next onboarding repeats the surprise | Write facts, bugs, attempts and open questions the same day |
| Deleting a stale statement | History is lost | Mark it superseded with the date |
| Creating ticket notes in `docs/` | Notes belong with the case | Use the case record and hand-off note |
| Forgetting the workspace map after adding a folder or script | The map is the single source of truth for folders and owners | Update `.github/workspace-map.json` and the scripts catalog |
| Deleting an ignored folder to tidy up | Ignored folders have no git history | Keep them; copy what must survive a disk loss |
| Using a different Python than the repository's virtual environment | Missing packages and wrong results | Use the evaluation repository's virtual environment |

---

Related: [[8. Case Studies: Onboarding Surprises]] | [[Appendix A: Templates]] | [[Appendix D: Onboarding Checklist]] | [[Home]]

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Source Map and Where to Look in the Repository

# Appendix H: Source Map and Where to Look in the Repository

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: use this page to find the file behind a claim in this document, to see whether that file is tracked or local, and to know who owns it. Every path below was checked to exist on 2026-11-27. Paths are relative to the workspace root. The repository is the authority: when a page and a file disagree, the file wins and the disagreement is a documentation bug to report. Counts, versions and gate values change; read the file, and write the date next to any number you quote. Never copy document values, job identifiers, account identifiers or secrets from any of these files into a page, a chat or a ticket. Several sources are local only and not available to every reader; the table says which.

---

## Legend

| Code | Meaning |
|---|---|
| T | Tracked in the workspace repository (one branch, no remote unless the user adds one) |
| L | Local only: git-ignored, no history, exists on one machine. A template next to it may be tracked |
| S | In the service repository: an independent repository with its own remote; changes by pull request |
| MLF, PRJ, WB, SVC | The evaluation repository folder `ocr_eval_mlflow`, the project folder `ocr_eval_projects`, the workbench folder `ocr_eval_workbench`, the service repository folder under `OCR_AWS` |

Owners follow `.github/workspace-map.json` (the single source of truth for folders) and the ownership rules in `.github/copilot-instructions.md`.

## Where to look, chapter by chapter

| Page | What to read | Path | T / L / S | Owner |
|---|---|---|---|---|
| 1 Why it takes longer | Repository-level lessons and the tool gaps in the scaffold | `docs/lessons.md`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/scaffold.py` | T | Workspace docs, MLF |
| 2 Core idea | The manifest loader that refuses an unreadable ground truth; the stop rule | `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/intake.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/contracts.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` | T | MLF |
| 3 Lifecycle | The new-form path and the evidence ladder; the ownership and git rules | `docs/guide/forms-datasets.md`, `docs/guide/experiments.md`, `docs/guide/overview.md`, `.github/copilot-instructions.md` | T | Workspace docs |
| 3 Lifecycle | What each owner holds | `.github/workspace-map.json`, `docs/local-data-map.md` | T | PRJ (the map checker) |
| 3 Lifecycle | The bundle folder rule (exact service bytes) and its sidecar rule | `ocr_eval_mlflow/config/bundles/README.md`, `ocr_eval_mlflow/config/policies/README.md` | T | MLF |
| 3 Lifecycle | The service resources a form needs | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/` (bundled profiles, feature configs, classification) | S | Service owner |
| 3 Lifecycle | The second-lane touch points | `ocr_eval_mlflow/migration/source_freeze.json`, `ocr_eval_projects/projects/vision_document_ocr/config/workbench/profile_registry.json` | T / L | MLF, PRJ |
| 4 Ground truth | The strict loader and the scope file | `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`, `ocr_eval_mlflow/tests/test_ground_truth_scope.py` | T | MLF |
| 4 Ground truth | The two-row templates and the intake checklist | `ocr_eval_mlflow/datasets/_templates/` | T | MLF |
| 4 Ground truth | The policy: key map, skip list, name fields, scaffold defaults | `ocr_eval_mlflow/config/policies/`, `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/policies.py`, `ocr_eval_mlflow/tests/test_evaluation_policies.py` | T | MLF |
| 4 Ground truth | Canonical matching of names and dates | `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` (function `canonicalize`) | T | MLF |
| 4 Ground truth | The metadata-only audit | `ocr_eval_workbench/scripts/audit_gt.py`, `ocr_eval_workbench/src/ocr_eval_workbench/gt_audit.py`, `ocr_eval_workbench/tests/test_gt_audit.py` | T | WB |
| 4 Ground truth | The one converter in the workspace | `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` | T | MLF |
| 4 Ground truth | The data itself: inputs and ground truth of every dataset version | `ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/` | L for `input/` and `ground_truth/`; T for ledgers and manifests | MLF |
| 5 Hardcodings | Country default `jp` | `ocr_eval_mlflow/src/ocr_eval_mlflow/config/forms.py`, `ocr_eval_mlflow/scripts/setup/init_form.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/config/ocr_aws_feature_config.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/lanes/ocr_aws_local.py` | T | MLF |
| 5 Hardcodings | Project and release constants | `ocr_eval_projects/src/ocr_eval_projects/parity.py`, `ocr_eval_projects/scripts/sync_project_config.py`, `ocr_eval_projects/tests/test_config_parity.py` | T | PRJ |
| 5 Hardcodings | JP-bound release tools | `ocr_eval_mlflow/scripts/datasets/validate_release.py`, `ocr_eval_mlflow/scripts/datasets/create_official_four_form_release.py` | T | MLF |
| 5 Hardcodings | Classification defaults | `ocr_eval_mlflow/scripts/run/run_classification.py` | T | MLF |
| 6 Iteration | The journal, the eight categories, the stop rule | `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` | T | MLF |
| 6 Iteration | What the tests cover | `ocr_eval_mlflow/tests/test_onboarding.py` (the two iteration tests) | T | MLF |
| 6 Iteration | The record and read tools | `ocr_eval_mlflow/scripts/run/record_iteration.py`, `ocr_eval_workbench/scripts/record_iteration.py`, `ocr_eval_workbench/scripts/read_iteration_journal.py`, `ocr_eval_workbench/src/ocr_eval_workbench/iteration_journal.py` | T | MLF, WB |
| 6 Iteration | The stop rule in words and the gates | `docs/guide/metrics-and-privacy.md` | T | Workspace docs |
| 6 Iteration | The older plateau wording | `docs/guide/ekyc-ph.md` (Mode 1) | T | Workspace docs |
| 6 Iteration | The PH iteration templates | `ocr_eval_projects/projects/ekyc_id_card_ph/prompt_iteration/_templates/` | T (templates); L (the real iteration files) | PRJ |
| 7 Second country | The PH project file, example profile and gates | `ocr_eval_projects/projects/ekyc_id_card_ph/project.json`, `ocr_eval_projects/projects/ekyc_id_card_ph/bugfix_profile.example.json` | T | PRJ |
| 7 Second country | The real PH bug-fix profile | `ocr_eval_projects/projects/ekyc_id_card_ph/bugfix_profile.json` | L | PRJ |
| 7 Second country | The PH loader, runner and scoring plugin | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/ph_release.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ph_ekyc.py`, `ocr_eval_mlflow/config/policies/ph_id_card.v2.json` | T | MLF |
| 7 Second country | Their tests | `ocr_eval_mlflow/tests/test_ph_release.py`, `ocr_eval_mlflow/tests/test_ekyc_matrix.py`, `ocr_eval_mlflow/tests/test_ph_ekyc_policy.py` | T | MLF |
| 7 Second country | The model-evidence scripts | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`, `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py`, `ocr_eval_projects/tests/test_ekyc_checks.py` | T | PRJ |
| 7 Second country | The PH guide | `docs/guide/ekyc-ph.md` | T | Workspace docs |
| 7 Classification | The dataset layout, the labels file and the ledger | `ocr_eval_mlflow/datasets/vision_document_ocr/jp/classification/` | L for inputs and labels; T for the ledger | MLF |
| 7 Classification | The loader, scoring and the endpoint table | `ocr_eval_mlflow/src/ocr_eval_mlflow/classification/`, `ocr_eval_mlflow/src/ocr_eval_mlflow/classification/endpoint.py` | T | MLF |
| 7 Classification | The tests | `ocr_eval_mlflow/tests/test_classification.py`, `ocr_eval_mlflow/tests/test_classification_endpoint.py`, `ocr_eval_projects/tests/test_cls_cases.py` | T | MLF, PRJ |
| 7 Classification | The case-tool commands and the adopt logic | `ocr_eval_projects/scripts/bugfix/case.py`, `ocr_eval_projects/src/ocr_eval_projects/cls_cases.py` | T | PRJ |
| 7 Classification | The deployed classification config | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/classification/` | S | Service owner |
| 8 Cases | Local knowledge notes behind the cases | `ocr_eval_projects/projects/<project>/knowledge/` | L | PRJ |
| 8 Cases | Pins and stale-version lessons | `docs/lessons.md` | T | Workspace docs |
| 9 Workshop | Everything in page 4 and page 6, plus the real stop-rule code used for the answer key | `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` | T | MLF |
| 10 Minimum version | The knowledge-note template and the dataset intake checklist | `docs/templates/knowledge/README.md`, `ocr_eval_mlflow/datasets/_templates/intake_checklist.md` | T | Workspace docs, MLF |
| A, D | Templates for intake, new dataset versions and lineage | `ocr_eval_mlflow/datasets/_templates/new_dataset_version.md`, `ocr_eval_mlflow/datasets/_templates/lineage.template.json`, `ocr_eval_projects/projects/vision_document_ocr/releases/_templates/`, `ocr_eval_projects/projects/vision_document_ocr/cases/_templates/` | T | MLF, PRJ |
| C | Command definitions | the scripts named in [[Appendix C: Command Reference]] | T | MLF, PRJ, WB |
| E | The ownership map and the local-data map | `.github/workspace-map.json`, `docs/local-data-map.md`, `docs/maintenance.md` | T | PRJ, workspace docs |

## Registry, releases and version chains

| Question | Where the answer is | T / L |
|---|---|---|
| Which forms are registered, with which country? | `ocr_eval_mlflow/config/forms/registry.json` | T |
| What did the scaffold write for a form? | The onboarding stub goes to `config/forms/onboarding/<form>.json` under the evaluation repository. That folder does not exist in this checkout at the time of writing, because no form was scaffolded here; read `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/scaffold.py` for the contract and `ocr_eval_mlflow/config/forms/README.md` for the registry | T |
| Which official releases exist? | `ocr_eval_mlflow/dataset_registry/` (one folder per dataset id, one per release) | T |
| Which versions exist and who is the parent? | `dataset_version.py list` for the ledger versions; `ph_release list` for the PH versions | T (tools) |
| What does a version ledger look like? | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py` (its models are the only schema), `ocr_eval_mlflow/tests/test_dataset_lineage.py` | T |
| What do the PH versions contain? | `ocr_eval_mlflow/datasets/ekyc_id_card/ph/id_card/versions/` | L for inputs and ground truth; T for manifests |
| Where is the project copy of a release? | `ocr_eval_projects/projects/<project>/releases/` | L (templates are tracked) |

## Sources that disagree with the code (at the time of writing)

| Source | What it says | What the code says | Which wins |
|---|---|---|---|
| `docs/guide/ekyc-ph.md`, Mode 1 | A plateau is three consecutive non-improving candidates | Above 95 percent exact, or at least 4 records with the last three each under 2 points and three distinct categories | The code |
| Older and newer docs on the PH category count | 11 plus one, 12, or 13 | The frozen set's own README and manifest are the data truth; the config files lag | Re-count and date it |
| `ocr_eval_mlflow/datasets/README.md` | A classification `versions/v1` path | The classification dataset folder has no versions | The folder |
| Notes written about the retired repository | Paths such as `forms/<form>/` and `config/unified/` | None of them exists in the current workspace | History only |
| `docs/guide/forms-datasets.md` | New versions are created "only by `dataset_version.py`" | The tool creates children only; a root comes from the scaffold plus hand placement | The tool's limit (gap) |

Retired material: the folder `archive_backup_OCR_eval` is history only; do not use its paths as current.

## How to re-verify a claim

1. Open the file in the table; read the function or the argparse block, not a summary of it.
2. For counts and versions, list the folder or run the read-only list command and write the date.
3. For a stop-rule or loader claim, call the real code on invented data in a scratch folder, as the recipe at the end of [[Appendix F: Workshop Exercise Answer Key]] does.
4. If a page and a file disagree, report the disagreement to the owner of the page; do not edit the file to match the page.

Related: [[Appendix E: Ownership and File Map]] | [[Appendix C: Command Reference]] | [[Home]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 4, 6 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
