# PROMPT: Build the "Confidence and Review Economics" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk". The presentation is for AI engineers who tune an OCR extraction and validation pipeline, for PMs and BU liaisons, reviewer managers, QA, auditors and the director who owns the review budget. It explains how two independent readings of a document produce a HIGH or LOW routing signal, how to measure that signal with the right denominators, how to turn it into review workload and wrong-value risk, what drives LOW, and how to change it safely. Every economics parameter in it is illustrative unless it says it comes from the repository.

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
Home: Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk
  1. Why Confidence Is a Business Question
  2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee
  3. How HIGH and LOW Are Decided
  4. The Four Outcomes and the Metrics That Describe Them
  5. From Metrics to Review Workload and Risk
  6. What Drives LOW: A Root-Cause Taxonomy
  7. Changing Confidence Safely
  8. Case Studies: Numbers That Moved
  9. Live Demo: The Confidence Economics Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Metric Dictionary
  Appendix E: Threshold and Gate Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk |
| 1 | 1. Why Confidence Is a Business Question |
| 2 | 2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee |
| 3 | 3. How HIGH and LOW Are Decided |
| 4 | 4. The Four Outcomes and the Metrics That Describe Them |
| 5 | 5. From Metrics to Review Workload and Risk |
| 6 | 6. What Drives LOW: A Root-Cause Taxonomy |
| 7 | 7. Changing Confidence Safely |
| 8 | 8. Case Studies: Numbers That Moved |
| 9 | 9. Live Demo: The Confidence Economics Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Metric Dictionary |
| A5 | Appendix E: Threshold and Gate Rules |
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
- Tags (only if properties are supported): `OCR`, `Confidence`, `Review workload`, `Metrics`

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
   - Keep code blocks fenced, with the language tag (`mermaid`, `json`, `bash`, `markdown`, `text`, or none). If a page body itself contains a fenced code block, use a longer outer fence so that the blocks do not break each other.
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
Notion title: Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk

# Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who tune the extraction and validation pipeline, PMs and BU liaisons, reviewer managers, QA, and the director who owns the review budget
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A document is read twice, and the agreement of the two readings routes each field either straight through (HIGH) or to a person (LOW); so the questions that matter are not "how accurate are we" but "how many values must a person look at, and how many wrong values pass without anyone looking", and both can be measured, priced and changed safely.

## Who this is for

You may recognise these problems:
- Nobody can say in business terms what HIGH and LOW mean, or whether a LOW is an error.
- The LOW rate is high, reviewers are overloaded, and the discussion stops at "the model is not accurate enough".
- A wrong value reached a downstream system and nobody can say how often that happens.
- Two people quote different "confidence" numbers for the same run, because they used different denominators.
- Someone changed the validator, the comparator or a rule, and nobody measured the side effects on other fields.
- A form-wide percentage looked fine while one field was LOW on almost every document.
- You are asked to set a threshold, and you are not sure which numbers come from the repository and which must come from the business.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (6 min), page 4 (6 min), page 5 (6 min), page 9 shortened to the three key commands (2 min), page 10 (3 min). That is 30 minutes. Pages 6, 7 and 8 are the depth: what drives LOW, how to change confidence safely, and the case studies. The extended path adds pages 6 (8 min), 7 (8 min), 8 (10 min) and the rest of page 9 (8 min), about 64 minutes in total, plus the exercise in Appendix F.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | How much review work and how much silent error risk does this create, and what does it cost? | [[5. From Metrics to Review Workload and Risk]] | [[1. Why Confidence Is a Business Question]], [[8. Case Studies: Numbers That Moved]] |
| PM or BU liaison | What does LOW mean for reviewers and for the SLA, and what do I tell the business? | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[4. The Four Outcomes and the Metrics That Describe Them]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | Which levers lower LOW without raising silent errors, and how do I change one safely? | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]], [[Appendix E: Threshold and Gate Rules]] |
| DevOps or QA | How is each number measured, with which denominator, and what do the gates say? | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix D: Metric Dictionary]], [[Appendix C: Command Reference]] |
| Reviewer manager | How big is the queue, which fields fill it, and how do I size the team? | [[5. From Metrics to Review Workload and Risk]] | [[6. What Drives LOW: A Root-Cause Taxonomy]], [[Appendix A: Templates]] |
| New joiner | How is HIGH or LOW actually decided in code? | [[3. How HIGH and LOW Are Decided]] | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]], [[9. Live Demo: The Confidence Economics Demo Repo]] |
| Auditor | What controls exist over wrong values that skip review, and where is the evidence? | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[7. Changing Confidence Safely]], [[Appendix E: Threshold and Gate Rules]], [[Appendix G: Common Mistakes]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Confidence Is a Business Question]] | Two costs instead of one accuracy number; three real examples | 3 min |
| 2 | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | The two-reader design, the four-quadrant picture, the three questions | 4 min |
| 3 | [[3. How HIGH and LOW Are Decided]] | The comparator order, canonical rules, blanks, the second lane, the known gap | 6 min |
| 4 | [[4. The Four Outcomes and the Metrics That Describe Them]] | Formulas, denominators, worked example, denominator traps | 6 min |
| 5 | [[5. From Metrics to Review Workload and Risk]] | Workload and risk formulas, an illustrative model, sensitivity, who decides | 6 min |
| 6 | [[6. What Drives LOW: A Root-Cause Taxonomy]] | Causes of LOW, how to diagnose each, the lever | 8 min |
| 7 | [[7. Changing Confidence Safely]] | One change at a time, staged repeats, gates, validator on-boarding | 10 min |
| 8 | [[8. Case Studies: Numbers That Moved]] | Cases where a number moved, what was really wrong, lessons | 10 min |
| 9 | [[9. Live Demo: The Confidence Economics Demo Repo]] | A runnable synthetic demo of the metrics, the economics and the gates | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules, a spreadsheet model, no tooling needed | 3 min |
| A | [[Appendix A: Templates]] | Review-capacity plan, threshold decision record, change verdict, LOW triage sheet, field card | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real production and demo commands | reference |
| D | [[Appendix D: Metric Dictionary]] | Every confidence, coverage and presence metric with its denominator | reference |
| E | [[Appendix E: Threshold and Gate Rules]] | The gates in the repository and how to decide pass, fail or inconclusive | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Ground rule for this document

This document contains no customer data. Only folder names, script names, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, account IDs, host names, bucket names or secrets when you edit it. Cases are told as letters (Case W and so on) with generic descriptions. Every parameter in the economics model is illustrative unless the page says it comes from the repository; real parameters must come from the business owner.

## Companion presentations

- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains how the numbers on these pages are made trustworthy: frozen ground truth, denominators and the A/B protocol. This document uses its results and does not repeat its metric chapter.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains how a bug report about a LOW or a wrong value moves from ticket to fix, and where the gates in page 7 are applied.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the comparator, the validator configuration, the datasets and the cases live, and who owns them.

This document is about one signal, confidence; those three are the journeys around it.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the formula table in page 4.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about a confidence metric, prefer [[Appendix D: Metric Dictionary]]; for gates and thresholds, [[Appendix E: Threshold and Gate Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `docs/guide/metrics-and-privacy.md` (definitions, denominators, gates), `docs/guide/uat-confidence.md` (UAT confidence workflow), `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` (metric formulas), `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` (experiment-side comparison), and the service comparator `app/pipeline/confidence/comparison.py` in the service repository; if this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, thresholds, cost figures or reviewer times that are not listed in the appendices or in those files: the economics numbers in this document are illustrative, and business thresholds are decisions for the business owner. Never write document values, job IDs or secrets into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Confidence Is a Business Question

# 1. Why Confidence Is a Business Question

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]]

---

**Time:** 3 minutes.
**Say this:** "When we say 'accuracy is 95 percent' we have said almost nothing a manager can act on. The questions that cost money are different: how many values must a person look at, and how many wrong values reach the consumer without anyone looking. HIGH and LOW are the switch between those two costs."

## The situation in one picture

The service reads each document twice. A primary reader extracts the fields. An independent second reader, the validator, reads the same document again with the same form definition. For every field the service compares the two readings.

| Readers agree? | Label | What happens next |
|---|---|---|
| Yes | HIGH | The value goes straight through to the consumer |
| No | LOW | The value is flagged for a person to check (review image, review queue) |

That is the whole mechanism. Everything else in this presentation is about what that label means, how to measure it without fooling ourselves, and what it costs.

## Two costs, not one

A label can be right or wrong about the value it describes. That gives four outcomes (page 4 defines them in detail). Two of them cost money or trust:

| Outcome | Cost | Who feels it |
|---|---|---|
| HIGH and the value is wrong ("escaped HIGH-wrong") | A wrong value reaches the consumer with no human look | The consumer, the customer, the auditor |
| LOW and the primary value was right ("false alarm") | A reviewer spends time confirming what the system already had right | The review team, the SLA |

The other two outcomes are the good ones: HIGH and right (automation worked), LOW and wrong (the review path caught an error).

Accuracy alone cannot tell these costs apart. Two systems with the same accuracy can have very different review workloads and very different numbers of silent errors.

## Example 1: the number that did not move, and the workload that did (Case W)

A validator upgrade was tested end to end on 63 frozen documents from three forms (44, 6 and 13 documents), with 2,611 confidence rows per run (values from the project knowledge file; the earlier validator-only screening used 71 documents).

| Measure | Before (cheaper validator) | After (stronger validator, 3 runs) |
|---|---|---|
| Primary reader accuracy on those rows | 95.0 percent | 95.0 percent (unchanged by design) |
| LOW rate | 9.73 percent | 3.45 percent |
| LOW cells where the primary was right (false alarms) | 179 | 9 to 10 |
| HIGH precision | 97.62 percent | 97.98 to 98.02 percent |
| Escaped HIGH-wrong cells | 56 | 50 to 51 |

If you only quote accuracy, this change is a non-event: the primary reader did not change. If you quote workload and risk, the change removed about two thirds of the LOW rows (from 9.73 to 3.45 percent, a drop of about 6.3 points, or about 63 fewer cells to review per 1,000 rows) and did not increase the silent errors. Same accuracy, a very different business result.

## Example 2: a LOW that was not about width (Case S)

A business user reported that a name field was LOW although the two readings "only differed in character width". The investigation found that the comparator already normalises width, so width-only differences are HIGH. The field was LOW because the two readings still differed after normalisation (a recognition difference, for example a voiced versus semi-voiced kana mark). On that document 8 of 40 confidence rows were LOW. The owner decided not to relax the comparison, because a looser comparator would turn real disagreements into HIGH and risk escaped wrong values that the consumer cannot see. Lesson: before arguing about a LOW, read the two raw values and the match type.

## Example 3: a LOW produced by our own rule (Case A)

A form-title field was LOW in all 1,638 result files for one form. The cause was not the readers. A post-processing rule rewrote the primary value to a canonical string copied from a ground-truth file that contained a typo. The validator read the image correctly, so the two values differed by one character and fell to the fuzzy tier, which is LOW by design. Removing the rule moved that field from 0 of 44 HIGH to 44 of 44 HIGH in the test set. Lesson: a high LOW rate on one field can be a configuration or ground-truth defect, not a reading problem.

## Arguments that go wrong when only "accuracy" is quoted

| The argument | Why it misleads | What to ask instead |
|---|---|---|
| "The extraction is 95 percent accurate, so review should be small" | Review volume depends on disagreement between readers, not on accuracy alone | What is the LOW rate per form and field, and what is the false-alarm share? |
| "LOW means the value is wrong" | A LOW row is not an error until a reviewer or a ground-truth comparison says so | In how many LOW rows was the primary value right? |
| "HIGH means the value is right" | HIGH only means the two readers agreed | What fraction of HIGH rows is wrong, measured against ground truth? |
| "The form-wide LOW rate is 3 percent, we are fine" | A field with a 100 percent LOW rate can hide inside a large form | What is the LOW count and rate per form-field pair? |
| "The new validator improved things" | It may have moved cost from one side to the other | Did HIGH precision, escaped HIGH-wrong and latency stay within the gates? |
| "We should loosen the comparator to cut LOW" | Fewer LOW means more automation and also more silent errors | How many extra escaped HIGH-wrong values per 1,000 rows does it add? |

## What you will be able to do after this presentation

- Say in one sentence what HIGH and LOW mean, and what they do not mean.
- Read the four outcomes and the metrics that describe them, with the right denominator.
- Turn a LOW rate and an escaped-error rate into reviewer hours and expected wrong values, using parameters that the business owner supplies.
- Explain why a LOW row happens, with one diagnostic step per cause.
- Change the validator, comparator or a rule without guessing: one change, repeated runs, written gates.

## Key takeaways

1. HIGH and LOW are a routing decision: straight through, or look at it. They are not a statement of truth.
2. Confidence turns one quality number into two costs: needless review and silent wrong values.
3. The same accuracy can hide a large change in workload, as the validator upgrade (Case W) showed.
4. A LOW is a symptom. Read the two raw values, the match type and the ground truth before choosing a fix (Cases S and A).
5. Always ask for the form-field denominator and the count, not a form-wide percentage.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix B: Glossary and FAQ]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee

# 2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee

Navigation: Previous: [[1. Why Confidence Is a Business Question]] | [[Home]] | Next: [[3. How HIGH and LOW Are Decided]]

---

**Time:** 4 minutes.
**Say this:** "HIGH does not mean right and LOW does not mean wrong. HIGH means two independent readers agreed, so we let the value through. LOW means they disagreed, so a person looks. Every confidence number must say which field, which denominator and which ground truth. Without those three, it is an opinion."

## The idea

Confidence in this system is a **routing signal**. It answers one operational question for each field of each document: does this value need a human look before it is used?

- The signal is produced by **agreement between two readers**, not by the model's own opinion of itself.
- The signal is **binary**: HIGH or LOW. There is no score the consumer must interpret. (The service also returns the match type and a fuzzy score for diagnosis, see page 3.)
- The signal is **checked afterwards against ground truth** to learn how good the routing is. That check is a different activity from the routing itself.

## The two-reader design

```mermaid
flowchart LR
  D[Document] --> P[Primary reader: extracts all fields]
  D --> V[Validator: independent second read, same form definition]
  P --> C{Compare per field}
  V --> C
  C -->|agree| H[HIGH: straight through]
  C -->|disagree| L[LOW: person reviews, review image attached]
  H --> O[Consumer]
  L --> R[Reviewer] --> O
```

The validator is a second reading of the same page, not a proof. It is useful because two readers rarely make the identical mistake. It is limited because they sometimes do (see "Agreement is not truth" below).

## The four-quadrant picture

Cross the label with the truth. The truth comes from a ground-truth comparison or from a reviewer, never from the label itself.

| | Value is right | Value is wrong |
|---|---|---|
| **HIGH** | Automation worked (HIGH-correct) | **Escaped HIGH-wrong**: a silent error reaches the consumer |
| **LOW** | **False alarm**: the reviewer confirms what the system already had | Error caught: the review path did its job |

Read the quadrants as costs and benefits:

| Quadrant | Cost or benefit | Typical lever to change it |
|---|---|---|
| HIGH-correct | The benefit we want to maximise (straight-through) | A better validator turns false alarms into this |
| Escaped HIGH-wrong | The expensive error | A stricter comparator, a better primary reader, a fix of ground truth |
| False alarm | Wasted reviewer time | A better validator, a normalisation rule, a field hint |
| Error caught | The reason the review path exists | Keep it; do not tune it away to cut workload |

Page 4 gives the exact formulas for each quadrant and its denominator.

## Two costs and one trade-off

There is no free setting. Making the comparator stricter turns more agreements into disagreements: more LOW rows (more review), fewer escaped HIGH-wrong values. Making it more lenient does the reverse. Page 5 prices that trade-off with illustrative numbers. The repository does not decide the price of a wrong value or of a reviewer minute; the business owner does.

## The three questions every confidence number must answer

| Question | Why it matters | Example of a missing answer |
|---|---|---|
| Which field and which form? | Rates are per form-field pair; a form-wide figure dilutes a bad field | "LOW is 3 percent" with no field named |
| Which denominator and how many rows? | A rate on three rows is weak evidence | "100 percent LOW" on a field with 3 rows |
| Which ground truth? | Correctness is only as good as the label it is compared to | A frozen version that is not the newest, or a ground-truth typo (Case A) |

If a number cannot answer these three, do not decide on it. Put the count next to every rate.

## Agreement is not truth

Two readers can agree and both be wrong. The repository does not split the escaped HIGH-wrong cells into "both readers made the same mistake" and "the ground truth is wrong", so we cannot say how many of each there are (unverified). What the data does show:

- In the validator upgrade (Case W), about 2.4 percent of HIGH rows were wrong before the upgrade (HIGH precision 97.62 percent) and about 2.0 percent after (97.98 to 98.02 percent). HIGH is a good signal, not a clean one.
- Some cells are wrong for every model tried: the knowledge file records about 56 cells wrong for both the cheaper and the stronger validator in the validator-only study. Cells that several models cannot read are where a shared mistake is most likely (our reading, not a measured split). When two readers fail the same way, no comparator can detect it.
- Ground truth can be wrong too. In Case A a typo in the ground truth was copied into a rule, which forced a wrong value and produced a LOW. The measurement and the system were both repeating the same mistake.

Consequence: confidence reduces risk, it does not remove it. Say "the route is automatic only when two readers agree" and never "HIGH values are correct".

## Disagreement is not error either

A LOW row is not an error until a reviewer or a ground-truth comparison says so. In the same study the cheaper validator produced 179 LOW cells in which the primary reader was right (false alarms) against 45 in which both were wrong and 30 in which the validator was right and the primary wrong. LOW was mostly noise, and the fix was in the second reader, not the first (Case W).

## What this means for how we talk

| Say | Do not say |
|---|---|
| "HIGH precision is 97.6 percent on these 2,611 rows" | "Our HIGH values are 97.6 percent accurate" without a population |
| "A LOW row goes to review" | "A LOW row is a wrong row" |
| "Escaped HIGH-wrong is 56 rows out of 2,611" | "The error rate is 2 percent" |
| "Primary accuracy did not change; the false alarms fell" | "Accuracy improved" |

## Key takeaways

1. Confidence is a routing signal produced by agreement between two readers: HIGH goes straight through, LOW goes to a person.
2. Cross the label with the truth to get four outcomes; two of them cost something (escaped HIGH-wrong, false alarm).
3. Stricter comparison means more LOW and fewer silent errors; looser means the opposite. The price of each side is a business decision.
4. Every number needs a field, a denominator with its count, and a named ground truth.
5. Agreement is not truth, and disagreement is not error. Measure both against ground truth before acting.

---

Related: [[1. Why Confidence Is a Business Question]] | [[3. How HIGH and LOW Are Decided]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[1. Why Confidence Is a Business Question]] | [[Home]] | Next: [[3. How HIGH and LOW Are Decided]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. How HIGH and LOW Are Decided

# 3. How HIGH and LOW Are Decided

Navigation: Previous: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[Home]] | Next: [[4. The Four Outcomes and the Metrics That Describe Them]]

---

**Time:** 6 minutes.
**Say this:** "HIGH is decided by a short, ordered list of equality tests on the two readings: exact, then canonical, then a normalised comparison. Fuzzy matching never makes a value HIGH. It only tells the reviewer that a LOW was a near miss. Because the rules are code, we can state them exactly, and we can test them."

## The pieces

| Piece | What it is | Where it lives |
|---|---|---|
| Primary reader (lane A) | Extracts every field of the form; its value is the one the consumer gets | The deployed service, extraction feature |
| Validator | A second, independent read of the same document. It uses the same form bundle (schema, prompt, hints) and runs the same post-processing rules as the primary lane, so both emit values in the same format | The confidence-validation feature of the service |
| Comparator | Compares the two readings per field and returns a label and a match type | `app/pipeline/confidence/comparison.py` in the service repository |
| Second lane (lane B, optional) | A segmented, high-resolution re-read of a few hard fields, with its own validator | Configured per form (`secondary_override_fields`) |
| Review images | For LOW fields, annotated page images for the reviewer | Confidence feature, review-image step |

The validator model and its reasoning effort are configuration, not code: they are read from the confidence feature configuration of the profile, with a service-level default as the last fallback. The validator runs in parallel with extraction (a prefetch step), so it adds little wall time when the two take similar time. Changing the validator is therefore a configuration change plus, in one documented case, a small code change (see page 7).

## The decision flow

```mermaid
flowchart TD
  A[Two readings of one field, converted to text] --> B{Both empty?}
  B -->|yes| H1[HIGH exact]
  B -->|no| C{Identical text?}
  C -->|yes| H2[HIGH exact]
  C -->|no| D{Equal after canonical rules?}
  D -->|yes| H3[HIGH canonical]
  D -->|no| E{Equal after normalised rules?}
  E -->|yes| H4[HIGH normalized]
  E -->|no| F{Fuzzy score at or above threshold?}
  F -->|yes| L1[LOW fuzzy]
  F -->|no| L2[LOW none]
```

HIGH has three doors: exact, canonical, normalised. LOW has two labels, fuzzy and none, and both route to a reviewer. The label HIGH or LOW is a function of the match type only.

## The comparator, step by step (service code)

All values are first converted to text. A missing value (null) becomes the empty string, so null and empty are the same reading.

| Step | Rule | Example (synthetic values) | Result |
|---|---|---|---|
| 1 | Both readings empty | null and empty | HIGH, exact |
| 2 | Identical text | `ABC` and `ABC` | HIGH, exact |
| 3 | **Canonical**: apply the same rules to both sides and compare | `2026/01/15` and `2026-01-15` | HIGH, canonical |
| 4 | **Normalised**: more aggressive; lower case, remove all whitespace, remove listed punctuation | `ABC Clinic` and `abc clinic` | HIGH, normalized |
| 5 | **Fuzzy**: token-sort ratio on the normalised text, threshold 85 | `AAAAAABBBBBB` and `AAAAAABBBBBC` (score about 91.7) | **LOW**, fuzzy |
| 6 | Otherwise | `10` and `100` (score 80) | LOW, none |

What the canonical step does (symmetric, so both sides are treated the same way):

| Rule | Detail |
|---|---|
| Unicode normalisation (NFKC) | Full-width letters and digits become half-width; width-only differences disappear |
| Dates | Variants such as year, month, day separated by slash, dot, hyphen or the kanji markers become `YYYY-MM-DD`; a month/day/year form with a two-digit year is expanded to four digits |
| Time of day | Padding differences and a space before a morning or afternoon marker are ignored |
| Name fields | Internal whitespace removed (the service holds a short, fixed list of such fields) |
| Middle dot fields | Dot variants unified (a short, fixed list of fields) |
| Reading (kana) fields | A field whose name ends with the kana suffix folds hiragana into katakana before comparing, because both spell the same reading |

What the normalised step does on top: lower case, remove all whitespace, and remove a fixed list of punctuation characters (period, comma, hyphen, slash, round brackets and the common Japanese brackets and marks). Other symbols, such as an apostrophe, an ampersand, a currency sign, an underscore or a colon, are kept. Because it applies to every field, many small formatting differences that the canonical step does not cover still end as HIGH.

One consequence is worth knowing: because separators are stripped, two numbers that differ only in where the separators or the decimal point sit can become equal. A value read as `1,250.00` and a value read as `125,000` both reduce to the same digits, so the pair is HIGH even though the amounts differ by a factor of one hundred. This is a real way for a wrong value to escape as HIGH. If a numeric field matters, check it with a field-specific rule or with ground truth, not only with the confidence signal.

What the comparator does **not** do: it does not convert Japanese era years, it does not repair a wrong reading, and it does not treat a one-character difference as agreement, however small (unless the difference is only case, whitespace or a listed punctuation mark, which the normalised tier ignores). A one-character difference in a long value is a "near miss" and goes to review.

## What fuzzy matching is for

Fuzzy matching is a diagnostic. It cannot make a value HIGH. It splits the LOW rows into "close" (fuzzy) and "far" (none), and the service returns the score with each field. A reviewer, or an engineer triaging LOW rows, can see at a glance that a LOW is a one-character difference rather than a different value. This is also why a fix that makes values differ by one character (for example a rule that forces a wrong value) shows up as fuzzy LOW (Case A).

## Blank handling

| Primary | Validator | Result | Reason |
|---|---|---|---|
| empty | empty | HIGH | Both agree there is no value |
| value | empty | LOW | The validator saw nothing; review |
| empty | value | LOW | The primary saw nothing, the validator did; review |
| value | value, different | LOW or HIGH | Depends on the match steps above |

A checkbox or any other field has no special rule: it is compared as text like every other field. If the validator fills a default into a blank box while the ground truth leaves it blank, the result is a false alarm. The project knowledge file records this for blank yes/no boxes that are empty in all 44 documents of one form. Never infer a default for a blank field. If the validator returns nothing at all for a document, every non-empty primary value becomes LOW (Case Y), which is why "missing validator output" is a tracked data-quality count.

## Lists, types and shapes

The service stringifies the values before comparing. A field that the API later shapes into a list for the consumer is compared as text inside the pipeline; the list shape is applied afterwards, when the result is returned. Consequently, a change that puts a non-text value (a list or a number) inside the pipeline would break HIGH and LOW, and contract changes are made at the API boundary instead. The evaluation side handles lists differently: when it scores a predicted list against ground truth it splits both sides with the same separators as the service, so a list is never wrong only because of its shape.

## Lane B: the second reader for hard fields

For a form with a second lane, the fields listed in `secondary_override_fields` (or all fields of the second profile if the list is absent) are compared a second time: the value in the output against the lane B validator's reading of the same fields. That comparison **replaces** the first one for those fields. Every other field keeps the lane A result. This keeps the main lane untouched and gives hard fields (small handwriting, tick boxes) a reader that sees a higher-resolution crop.

## What the consumer receives

Per field the result carries: the value, the label (`HIGH` or `LOW`), the match type, the fuzzy score and the validator's reading. A field that did not go through the confidence step carries only its value, and missing confidence is never read as HIGH. For LOW fields, review images are produced when the profile enables them and storage is configured: the review image shows a box around the region found by a detection step, on whole pages (or a two-part layout for one form). If detection fails, no image is produced rather than a guessed box.

## Known gap: two comparators

The experiment package has its own scorer for confidence runs run through the standalone pipeline. It is shorter: exact, then canonical (Unicode normalisation, date to `YYYY-MM-DD` with four-digit years, name and middle-dot rules taken from the evaluation policy), then LOW. It has no normalised tier, no kana folding and no time-of-day rules. The same two comparators, applied to synthetic pairs on 2026-11-27:

| Pair (synthetic) | Service | Experiment scorer |
|---|---|---|
| `2026/01/15` and `2026-01-15` | HIGH canonical | HIGH canonical |
| `ABC Clinic` and `abc clinic` | HIGH normalized | LOW |
| `A B` and `AB` (any field) | HIGH normalized | LOW unless the field is a listed name field |
| Hiragana and katakana of one reading, kana field | HIGH canonical | LOW |
| `10` and `100` | LOW | LOW |

The project reporting note says that exact, canonical and normalised matches all count as agreement. The service code does this; the experiment scorer and the ground-truth comparison in the evaluation policy count only exact and canonical, and keep the normalised match as a separate diagnostic. Until the two are reconciled, state which comparator produced the labels (the deployed service, or the standalone experiment scorer) whenever you compare confidence numbers across runs, and do not compare labels from one against labels from the other.

## Key takeaways

1. HIGH comes from three equality tests in order (exact, canonical, normalised); fuzzy and "none" both mean LOW.
2. Fuzzy is a diagnostic that labels near misses; it never promotes a value to HIGH.
3. Null and empty are the same reading; both empty is HIGH; one empty and one filled is LOW; there is no special rule for checkboxes or lists.
4. A second lane replaces the comparison for its own fields only, leaving the rest of the form unchanged.
5. The service comparator and the experiment scorer are not identical. Record which one made the labels before comparing numbers.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[Appendix D: Metric Dictionary]]

Navigation: Previous: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[Home]] | Next: [[4. The Four Outcomes and the Metrics That Describe Them]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. The Four Outcomes and the Metrics That Describe Them

# 4. The Four Outcomes and the Metrics That Describe Them

Navigation: Previous: [[3. How HIGH and LOW Are Decided]] | [[Home]] | Next: [[5. From Metrics to Review Workload and Risk]]

---

**Time:** 6 minutes.
**Say this:** "Four outcomes, five rates, and one rule: every rate names its denominator. Escaped HIGH-wrong over all rows and over HIGH rows are different numbers, and so are a form-wide LOW rate and a field LOW rate. If we agree on the denominator first, we stop arguing about the number."

This page defines the confidence metrics. The general metric rules (canonical accuracy, micro and macro, missing ground truth) are in the chapter on metrics and denominators of "Trustworthy Evaluation: Ground Truth Governance and A/B Gates". Here we stay on confidence.

## The four outcomes

A **confidence row** is one field of one document that has a HIGH or LOW label and a ground-truth value. "Right" and "wrong" mean: the primary value is equal to the ground truth under the evaluation policy (canonical comparison). Each row falls in exactly one cell.

| | Primary right | Primary wrong |
|---|---|---|
| **HIGH** | HIGH-correct (automation worked) | **Escaped HIGH-wrong** (silent error) |
| **LOW** | **False alarm** (reviewer confirms) | **Caught error** (review path worked) |

In the code these are the counts `count.high_correct`, `count.high_wrong`, `count.low_correct` and `count.low_wrong` (see Appendix D).

## The formulas and their denominators

Source: `evaluate_confidence_rows` in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py`. Let N be all confidence rows, H the HIGH rows, L the LOW rows, and W the rows whose primary value is wrong against ground truth.

| Metric | Formula | Denominator | What it answers |
|---|---|---|---|
| HIGH coverage | H / N | all confidence rows | How much goes straight through (automation rate) |
| LOW coverage (LOW rate) | L / N | all confidence rows | How much goes to review |
| HIGH precision | HIGH-correct / H | HIGH rows | Can we trust the straight-through path |
| Escaped HIGH-wrong | HIGH-wrong / N | **all** confidence rows | Silent errors as a share of everything we output |
| LOW error recall | LOW-wrong / W | all wrong rows | Of all errors, how many did the review path catch |
| LOW false positive rate | LOW-correct / L | LOW rows | Of the rows sent to review, how many were needless |

Two identities help to sanity-check a report:

- Escaped HIGH-wrong = (1 minus HIGH precision) times HIGH coverage.
- LOW rate = 1 minus HIGH coverage.

Be careful with the name of the last metric. "LOW false positive rate" is the share of LOW rows whose primary value was right, that is, the false-alarm share of the review queue. It is not a rate over all correct cells.

Related diagnostics in the same function: HIGH precision split into rows where the primary value is non-empty and rows where it is empty (`high_precision_non_null`, `high_null_correctness`), and exact-only variants (`exact_high_precision`, `exact_escaped_high_wrong`, `exact_low_error_recall`). The exact variants are diagnostics; canonical correctness is the decision metric.

## Presence and blank metrics

These describe whether a value is present, not whether it is right. They come from the aggregate function in the same file.

| Metric | Formula | Denominator |
|---|---|---|
| `coverage.missing_prediction` | cells with ground-truth value and empty prediction / non-empty-ground-truth cells | non-empty ground-truth cells |
| `coverage.hallucinated_non_null` | cells with a prediction where ground truth is blank / blank-ground-truth cells | blank-ground-truth cells |
| `presence.precision` | presence TP / (TP + FP) | non-empty predictions |
| `presence.recall` | presence TP / (TP + FN) | non-empty ground-truth cells |
| `presence.f1` | 2 x precision x recall / (precision + recall) | derived |

The business treats an invented value (value where the ground truth is blank) as worse than an honest blank, so hallucinated non-null is a gate in the candidate-fix list (page 5).

## Worked example (synthetic numbers)

One form-field group with 100 confidence rows. The counts are invented to show the arithmetic.

| Outcome | Rows |
|---|---|
| HIGH-correct | 82 |
| HIGH-wrong (escaped) | 3 |
| LOW-correct (false alarm) | 10 |
| LOW-wrong (caught error) | 5 |
| Total N | 100 |

| Metric | Calculation | Value |
|---|---|---|
| HIGH coverage | 85 / 100 | 85.0 percent |
| LOW rate | 15 / 100 | 15.0 percent |
| HIGH precision | 82 / 85 | 96.5 percent |
| Escaped HIGH-wrong | 3 / 100 | 3.0 percent |
| LOW error recall | 5 / (3 + 5) | 62.5 percent |
| LOW false positive rate | 10 / 15 | 66.7 percent |
| Primary accuracy | 92 / 100 | 92.0 percent |
| Review rows per caught error | 15 / 5 | 3.0 |

The last line is not a metric in the code; it is a derived ratio we find useful: how many rows a reviewer opens for every real error found. It is the bridge to page 5.

## The same arithmetic on real counts (Case W)

The project knowledge file reports these counts for the end-to-end validator comparison (2,611 confidence rows per run; the candidate was run three times). The ratios in the right-hand columns are our arithmetic from those counts, not values the file reports.

| Quantity | Cheaper validator | Stronger validator |
|---|---|---|
| Rows N | 2,611 | 2,611 |
| LOW rate (reported) | 9.73 percent (about 254 rows) | 3.45 percent (about 90 rows) |
| LOW, primary right, validator wrong (false alarm) (reported) | 179 | 9 to 10 |
| LOW, both wrong (caught) (reported) | 45 | 13 to 16 |
| LOW, validator right, primary wrong (caught) (reported) | 30 | 65 to 67 |
| Escaped HIGH-wrong (reported) | 56 | 50 to 51 |
| HIGH precision (reported) | 97.62 percent | 97.98 to 98.02 percent |
| Escaped HIGH-wrong over all rows (derived) | about 2.1 percent | about 1.9 percent |
| LOW error recall (derived) | about 57 percent (75 of about 131) | about 61 to 62 percent |
| LOW false positive rate (derived) | about 70 percent (179 of 254) | about 10 to 11 percent |
| Review rows per caught error (derived) | about 3.4 | about 1.1 |

How to read it: the false alarms fell from 179 to about 10, so the review queue is no longer mostly needless work. The caught errors did not fall; they moved from "both readers wrong" to "validator right, primary wrong", where a reviewer has the right candidate in front of them (our reading). Escaped HIGH-wrong did not rise. Recall stays at about three fifths: the wrong values that remain HIGH are, by definition, values on which the two readers agreed (or that the ground truth itself disputes), and this signal cannot see them.

## Denominator traps

| Trap | What happens | Rule |
|---|---|---|
| Form-wide dilution | A form with 40 fields and 50 documents has 2,000 rows. One field with 100 percent LOW (50 rows) and 2 percent LOW elsewhere (40 rows of 1,950) gives a form-wide LOW rate of 4.5 percent. The bad field disappears | Report LOW per form-field pair, with the count (rule in the metrics guide) |
| Tiny n | A field with 3 rows and 3 LOW is "100 percent", which is weak evidence. With 12 marked documents one document is about 8 points | Always print the count; say "directional" under small samples |
| Escaped HIGH-wrong denominator | Over all rows (N) it is a share of output; over HIGH rows it is `1 - precision`. Both are legitimate, they are different numbers | Name the denominator in every sentence |
| Blank-heavy forms | Many fields are empty in both readings: both empty is HIGH, so coverage and precision look excellent while saying nothing about handwriting | Look at the non-empty split (`high_precision_non_null`) |
| Undefined rates printed as zero | HIGH precision with no HIGH rows, and LOW error recall with no wrong rows, are returned as 0.0 by the code | Treat 0.0 with a zero denominator as "not defined" |
| Missing ground truth | Documents with no unique ground-truth row are not scored; only scored fields become confidence rows | Count scored documents; missing is "unavailable", never zero |
| Skipped fields | Fields in the policy skip list are not scored | Know which fields the policy excludes before quoting coverage |
| Averaging rates over repeats | A mean of three rates weights runs equally; the condition summary pools counts across repeats | Pool the counts, then divide |
| Mixed comparators | Labels from the service comparator and the experiment scorer differ (page 3) | Compare like with like |
| Missing rows | A document with no confidence results is not LOW and not HIGH | Count missing separately; it is a data-quality finding, never read as HIGH |

## Key takeaways

1. Four outcomes: HIGH-correct, escaped HIGH-wrong, false alarm, caught error. Everything else is arithmetic on those four counts.
2. Escaped HIGH-wrong is divided by all confidence rows; HIGH precision by HIGH rows; LOW error recall by all wrong rows; LOW false positive rate by LOW rows. Say which one you mean.
3. In Case W the false-alarm share of the review queue fell from about 70 to about 10 percent while HIGH precision stayed flat; that is the real result, and it is invisible in accuracy.
4. Per form-field denominators and visible counts prevent dilution and tiny-n claims.
5. A rate computed on a zero denominator is "not defined", not zero.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[5. From Metrics to Review Workload and Risk]] | [[Appendix D: Metric Dictionary]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[3. How HIGH and LOW Are Decided]] | [[Home]] | Next: [[5. From Metrics to Review Workload and Risk]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. From Metrics to Review Workload and Risk

# 5. From Metrics to Review Workload and Risk

Navigation: Previous: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Home]] | Next: [[6. What Drives LOW: A Root-Cause Taxonomy]]

---

**Time:** 6 minutes.
**Say this:** "Two rates turn into two bills. The LOW rate times the minutes per row is a workload. The escaped-error rate times the cost of one wrong value is a risk. The repository measures the rates. It does not know the minutes or the cost; the business owner does. So every number on the economics slide is a placeholder until the owner replaces it."

> **All parameter values on this page are ILLUSTRATIVE and synthetic.** They are not repository facts, not targets, and not recommendations. The only repository numbers are the Case W counts in the last section, and the gate values in the gates section. Real parameters must come from the business owner.

## The model in one picture

```mermaid
flowchart LR
  subgraph Levers
    V[Validator quality]
    K[Comparator strictness]
    R[Rules, hints, regions]
  end
  V --> LR[LOW rate]
  K --> LR
  R --> LR
  V --> E[Escaped HIGH-wrong rate]
  K --> E
  LR --> W[Review volume and hours]
  E --> X[Expected wrong values downstream]
  W --> S[Review cost and queue size]
  X --> Z[Downstream cost and risk]
  S --> D[Owner decision]
  Z --> D
```

Levers on the left change the two rates. The rates, multiplied by volumes and by parameters that the business supplies, give a workload (hours, queue size) and a risk (wrong values, cost). The owner decides how to balance them.

## The formulas

Let N be the confidence rows per period (for example per month).

| Quantity | Formula | Needs from the business |
|---|---|---|
| Review rows | N x LOW rate | none (measured) |
| Review hours | review rows x m / 60, where m is minutes per reviewed row | m |
| Review cost | review hours x h, where h is the cost of a reviewer hour | h |
| Expected silent wrong values | N x escaped HIGH-wrong rate | none (measured) |
| Expected wrong values left after review | optional: N x (LOW-wrong rate) x (1 minus q), where q is the share of wrong values a reviewer fixes | q |
| Downstream cost | wrong values x c, where c is the cost of one wrong value reaching the consumer | c |
| Total | review cost + downstream cost | |
| Reviewers needed | review hours / productive hours per reviewer | productive hours |
| Break-even cost of a wrong value | (extra review cost) / (wrong values avoided) | |

Use "escaped HIGH-wrong over all rows", exactly as the repository defines it (page 4), so the multiplication by N is correct.

## ILLUSTRATIVE worked example

Parameters (synthetic): N = 100,000 rows per month; m = 1 minute per reviewed row; h = 30 cost units per hour (so one reviewed row costs 0.5 units); c = 10 cost units per wrong value; q = 1 (reviewers fix every wrong value they see; real reviewers do not); 140 productive hours per reviewer per month.

Two comparator settings, A (lenient) and B (strict), with invented rates:

| | A: lenient comparator | B: strict comparator | B minus A |
|---|---|---|---|
| LOW rate | 8 percent | 12 percent | +4 points |
| Escaped HIGH-wrong rate | 2.0 percent | 1.5 percent | -0.5 points |
| Review rows per month | 8,000 | 12,000 | +4,000 |
| Review hours per month | 133.3 | 200.0 | +66.7 |
| Reviewers needed | 0.95 | 1.43 | +0.48 |
| Review cost | 4,000 | 6,000 | +2,000 |
| Silent wrong values per month | 2,000 | 1,500 | -500 |
| Downstream cost | 20,000 | 15,000 | -5,000 |
| **Total cost** | **24,000** | **21,000** | **-3,000** |

Reading: with these parameters the strict setting saves 3,000 units, because avoiding 500 wrong values (5,000 units) is worth more than the 2,000 units of extra review. The break-even cost of a wrong value is 2,000 / 500 = 4 units. Below that, lenient wins; above it, strict wins.

Capacity can overrule money. If the team has one reviewer (140 hours), B needs 200 hours and is not feasible, whatever the total says. Then the choices are A, more reviewers, or a better reader (below).

A third option, C, improves the validator instead of moving the comparator (invented rates in the shape of a real validator upgrade): LOW rate 4 percent, escaped rate 1.9 percent. Review rows 4,000 (66.7 hours, 2,000 units); silent wrong values 1,900 (19,000 units); total 21,000. It matches B on cost with half of A's review hours. Moving the comparator moves you along the trade-off; improving a reader shifts the whole trade-off.

## Sensitivity (ILLUSTRATIVE): which parameter flips the decision

Cost of one wrong value c (minutes per row 1, other parameters as above):

| c (units) | Total A | Total B | Cheaper |
|---|---|---|---|
| 2 | 8,000 | 9,000 | A by 1,000 |
| 4 | 12,000 | 12,000 | tie (break-even) |
| 10 | 24,000 | 21,000 | B by 3,000 |
| 25 | 54,000 | 43,500 | B by 10,500 |

Minutes per reviewed row m (c = 10):

| m (minutes) | Total A | Total B | Cheaper |
|---|---|---|---|
| 0.5 | 22,000 | 18,000 | B by 4,000 |
| 1 | 24,000 | 21,000 | B by 3,000 |
| 2 | 28,000 | 27,000 | B by 1,000 |
| 2.5 | 30,000 | 30,000 | tie (break-even) |
| 4 | 36,000 | 39,000 | A by 3,000 |

The point of the tables is not the numbers; it is that the decision flips at a break-even value that anyone can compute, and that a disagreement between a reviewer manager and a director is usually a disagreement about c or m, not about the system.

## Two more lessons from the model

- **Not every reviewed row is waste.** Caught errors are the benefit of the review path. Waste is the false-alarm share (page 4). Cutting LOW by loosening the comparator removes caught errors too. Cutting LOW by improving a reader removes mostly false alarms.
- **Cost is per field, not per form.** A wrong value in a claim-critical field costs far more than a wrong value in a descriptive field. The UAT workflow classifies every form-field pair (business critical, business useful, conditional, metadata or constant, needs BU review) and records "field usefulness" and "confidence acceptability" as separate decisions. A single c for the whole form is a simplification; use a per-field c where the owner can give one.

## Case W through the model (repository counts; our arithmetic)

The reported change: LOW rate from 9.73 to 3.45 percent on 2,611 rows per run, false alarms 179 to 9 or 10, escaped HIGH-wrong 56 to 50 or 51, HIGH precision unchanged. The LOW rate fell by about 6.3 points, which is about 63 rows fewer to review per 1,000 rows. Multiply by your own m and h for hours and cost. The review rows per caught error went from about 3.4 to about 1.1 (page 4), so each hour of review found about three times more errors. The silent errors did not rise (and the arithmetic shows a few fewer). In the model's terms this is option C: the whole trade-off moved.

## Where the repository sets gates, and where the owner decides

The repository holds **gates**: rules a candidate change must pass before it ships. They protect against regressions. They are **not** business thresholds.

| Gate family | Where | What it says (verified list) | Scope |
|---|---|---|---|
| Candidate-fix gates | Metrics guide and the BU Bugfix agent, phase 2 | Compared with the worst baseline run: target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 latency at most +25 percent; retries at most 5 percent; no failed documents. Staged repeats: 1 baseline plus 1 candidate first, then 3 plus 3 | Relative to a baseline |
| Condition-summary gates | `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py` (defaults, each overridable by an option) | Three finished repeats; mean canonical accuracy at least 0.90 and each repeat at least 0.87; range at most 0.03; HIGH precision at least 0.96; escaped HIGH-wrong at most 0.04; LOW error recall at least 0.20; mean latency at most 8.68 s; zero retries; zero missing validator output; confidence coverage 1.0. Status: eligible, provisional or blocked | Absolute, per condition |
| Project gate block | `gates` in a project's `bugfix_profile.json` | Structure only here: the JP project points to the agent's phase 2; the PH eKYC project holds a hard-gate block, a review-not-blocking block, a target-field rule, a BU-regression rule and a stop rule (its status field records an owner approval for one dataset, while the metrics guide still calls it a proposed baseline: a documentation lag to fix) | Per project |

Two cautions. First, the condition-summary values are defaults in a tool; the repository does not record why those numbers were chosen (unverified), so confirm them before you cite them as targets. Second, none of these gates says "LOW rate must be below X". Whether a LOW rate is acceptable depends on reviewer capacity, which only the business knows.

A failed gate means "choose another lever, or the owner accepts the trade-off in writing". An inconclusive result means "measure more". A pass on one document or one run is not approval.

| Decision | Who decides | Evidence they need |
|---|---|---|
| Minutes per row, cost per reviewer hour, reviewer capacity | Reviewer manager and director | Time study or estimate |
| Cost of a wrong value, per field | Business owner, with the BU | Impact on claims, payments, compliance |
| Acceptable escaped HIGH-wrong and LOW rate, per field | Business owner | This page's model and the measured rates |
| Whether a candidate passes the gates | AI engineer proposes, QA verifies, owner approves a trade-off | Staged repeats, per-document check |
| Record of the decision | Whoever decides | Threshold decision record (Appendix A) |

## Key takeaways

1. Review hours = LOW rows x minutes per row; expected silent errors = escaped HIGH-wrong rows x cost per wrong value. The repository measures the rows; the business supplies the minutes and the cost.
2. Stricter comparison trades more review for fewer silent errors; there is a break-even cost of a wrong value that anyone can compute.
3. Improving a reader (the validator) shifts the whole trade-off; moving the comparator only slides along it (Case W is the first kind).
4. Gates in the repository protect against regressions and record staged-repeat discipline; they are not business thresholds, and the condition defaults have no recorded rationale.
5. Write every threshold choice as a decision record with an owner, parameters and a review date.

---

Related: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[7. Changing Confidence Safely]] | [[Appendix A: Templates]] | [[Appendix E: Threshold and Gate Rules]]

Navigation: Previous: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Home]] | Next: [[6. What Drives LOW: A Root-Cause Taxonomy]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. What Drives LOW: A Root-Cause Taxonomy

# 6. What Drives LOW: A Root-Cause Taxonomy

Navigation: Previous: [[5. From Metrics to Review Workload and Risk]] | [[Home]] | Next: [[7. Changing Confidence Safely]]

---

**Time:** 8 minutes.
**Say this:** "A high LOW rate is a symptom, not a diagnosis. Before anyone proposes a lever, we split the LOW rows by who was right: the primary reader, the validator, both, or neither. That split, read from three columns per cell, usually tells us which lever to pull, and which levers will do nothing."

> This page gives no frequencies. The share of each cause differs by form, by field and by validator, and the repository documents only a few measured splits. Where a count appears, it is labelled as one case.

## Counts first, then cells

Do these in order. Each step is cheap and each one removes whole families of causes.

1. **Count per form-field pair, not per form** (page 4). Rank pairs by LOW count and LOW rate, and keep the sample size next to the rate.
2. **Check data quality before quality.** Missing validator output, missing confidence rows, and a changed model or configuration are not reading problems.
3. **Split every LOW row by truth.** Read three columns per cell: primary value, validator value, ground truth (or reviewed truth). The split has four classes.

| Class | Primary vs truth | Validator vs truth | What it means |
|---|---|---|---|
| Validator misread | right | wrong | A false alarm. The extraction was fine; the second reader let it down |
| Caught error | wrong | right | The review path worked; the reviewer has the right candidate in front of them |
| Both wrong, different | wrong | wrong | Real difficulty, or a region the readers cannot see; LOW is justified |
| Both right, still LOW | right | right | The comparator does not treat the two spellings as equal: formatting, script or blank handling |

4. **Only then** look at the images and pick a lever. Values stay in the restricted review package; tracked notes keep counts and field names.

The fifth class is invisible here: **both wrong and equal** is HIGH, not LOW. It is the escaped HIGH-wrong of page 4, and no change to the LOW rate will find it. Look for it with ground truth, not with confidence.

## The taxonomy

| Cause | Symptom pattern | How to diagnose | Typical lever | Trap |
|---|---|---|---|---|
| **1. Validator misread (primary right)** | Many LOW rows where primary equals truth; concentrated in handwriting, long names, hospital or institution names | Three-column split; count the "right, wrong" class; run the validator alone against ground truth, with the same bundle and no primary | Validator model or reasoning effort (Case W) | Scoring a validator at an effort level the production call does not use |
| **2. Primary misread (validator right)** | LOW rows where the validator equals truth and the primary does not | Same split, "wrong, right" class; look for one field or one layout | Improve the primary: hint, second lane crop, model | Treating the LOW as a defect of confidence; it is the signal working |
| **3. Genuine ambiguity (both wrong)** | LOW on small, cramped or overwritten handwriting; same cells LOW in every repeat | "Wrong, wrong" class; view the image; check whether both readers fail the same way in every repeat | Second lane at higher resolution; accept the field as a review field | Spending iterations on prompts; wording changes swing results without a real gain |
| **4. Formatting and script differences** | Differences of spacing, punctuation, width, date notation, kana script; fuzzy match with a high score | "Right, right" class plus match type `fuzzy`; apply the canonical rules by hand to both values | Deterministic post-processing in both lanes; a comparator rule only when the business agrees the two spellings are equal | Width-only differences are already equal after NFKC (Case S); the experiment scorer and the service comparator differ (page 3) |
| **5. Blank and default handling** | LOW where one reader leaves a box empty and the other fills it; blank yes/no boxes | Compare empty-ness first: primary empty, validator non-empty, and the reverse; check truth is blank | Validator model or a prompt rule for blank fields; never infer a default | Ground truth never fills a blank box with a default, so a filled default is a false LOW |
| **6. Region or crop miss** | Empty predictions that cluster on one layout variant or one form edition | Cross-tabulate empty vs wrong by layout; read the run log for the region used | Widen region overlap; test boundaries on every variant (Case Z) | If both readers use the same crop, both read empty: HIGH and wrong, not LOW |
| **7. Missing or truncated validator output** | Every non-empty value of a document is LOW; the validator value is empty for all fields | Count documents with no validator output (a tracked data-quality count); read the run log for the finish reason | Set reasoning effort explicitly; use schema-constrained output (Case Y) | Reading it as "the extraction failed"; the primary values were fine |
| **8. Second-lane clash** | A field owned by the second lane is correct against truth but LOW | Check which validator reads the lane B value; compare the lane B value with its own validator, not with the lane A validator | Validator settings for the second lane; review the override list | Judging the field by accuracy only; accuracy and confidence are separate questions |
| **9. Hint or prompt side effects** | After a prompt edit, unrelated fields flip LOW or wrong | Compare flips against the spread of baseline repeats; list every field that moved | A second-lane crop for one sparse field; leave the whole-page prompt alone | A prompt edit regenerates the whole output; one pass is not evidence |
| **10. Configuration not in effect** | A change that "did nothing", or a model that differs from the one you think ran | Check the run log and the deployed configuration; probe the parameter on a tiny prompt | Wire the parameter; add a unit test for the routing | A zero difference is a result only after you prove the change was applied |
| **11. Ground-truth or label problem** | A "wrong" primary that looks right on the image; a pin rule copied from a wrong label | Image check against truth; ask the owner; never edit a frozen version | New dataset version; reviewed-truth decision (Case R) | Counting a caught error or false alarm against a wrong label |

Reading rules for the table:

- Causes 1 to 3 are about **who read well**. Causes 4 and 5 are about **how we compare**. Causes 6 to 8 are about **what the readers were given**. Causes 9 and 10 are **self-inflicted**. Cause 11 is about **truth**.
- One field can have several causes at once. Fix the cause that moves the most rows and measure again; do not stack changes (page 7).

## A diagnostic decision tree

```mermaid
flowchart TD
  S[LOW rows for one form-field pair, with counts] --> V{Validator output present for these documents?}
  V -->|no| Q7[Cause 7 or 10: data quality or configuration]
  V -->|yes| T{Truth available and trusted?}
  T -->|no| Q11[Cause 11: get reviewed truth, record the decision]
  T -->|yes| P{Primary equals truth?}
  P -->|yes| VV{Validator equals truth?}
  VV -->|no| B{One side blank?}
  B -->|yes| Q5[Cause 5: blank or default handling]
  B -->|no| Q1[Cause 1: validator misread or lane clash 8]
  VV -->|yes| Q4[Cause 4: compare after canonical rules, check match type]
  P -->|no| VW{Validator equals truth?}
  VW -->|yes| Q2[Cause 2: caught error, improve the primary]
  VW -->|no| E{Primary empty, clustered on a layout?}
  E -->|yes| Q6[Cause 6: region or crop]
  E -->|no| D{Differs only in format?}
  D -->|yes| Q4b[Cause 4: post-processing rule]
  D -->|no| Q3[Cause 3: real ambiguity, second lane or accept]
```

If the tree ends in cause 9 or 10, stop and re-check what changed in the last edit before using any other branch.

## One documented split (Case W, one baseline run)

On 2,611 confidence rows with the cheaper validator, about 254 rows were LOW (9.73 percent). The knowledge file splits them as follows; the sum is our arithmetic.

| Class | Rows | Share of LOW (derived) |
|---|---|---|
| Primary right, validator wrong (cause 1) | 179 | about 70 percent |
| Both wrong (cause 3) | 45 | about 18 percent |
| Validator right, primary wrong (cause 2) | 30 | about 12 percent |

In a separate snapshot of production-like LOW rows (573 in-scope pairs with both values) only about 10 could be fixed by formatting rules, so cause 4 was not the lever in that case. This is one case on one set of fields: do not reuse these shares for another form.

## How the reviewer classes map to the causes

The UAT workflow asks a reviewer to classify each LOW cluster (page 5 and the UAT confidence guide). The classes line up with the causes.

| Reviewer class | Causes |
|---|---|
| `genuine_extraction_error` | 2, 3, 6 |
| `validator_disagreement_extraction_acceptable` | 1, 5, 8 |
| `formatting_or_normalization` | 4 |
| `conditional_or_expected_blank` | 5 (and fields that apply to one layout only) |
| `useless_or_metadata_field` | none: a field decision, not a cause |
| `data_quality_or_deployment_issue` | 7, 10 |
| `undecided` | 11 until truth is settled |

## LOW is not always bad

| Situation | Why LOW is the right output |
|---|---|
| Primary wrong, validator right | The review path caught a real error; this is the benefit of the review queue |
| Both wrong and different | Nobody knows the value; a person should look |
| Handwriting that people also read differently | The system is honest about the ceiling; routing it to review is the control |
| A field that is blank on the form, read differently by the two readers | Review is cheap and removes a silent invention |

A reviewer's time is wasted only on the false-alarm share (cause 1 and parts of 4 and 5). Cutting LOW across the board by loosening the comparator also removes the caught errors (page 5). A LOW rate that falls because the validator improved is progress; a LOW rate that falls because a rule was loosened needs the escaped HIGH-wrong rate next to it.

## Key takeaways

1. Split LOW rows by who was right (primary, validator, both, neither) before choosing a lever; the split needs three columns per cell and counts per form-field pair.
2. Rule out data quality and configuration first: missing validator output, a parameter that was never sent, a region that missed a layout variant.
3. Validator misreads are fixed in the validator; formatting differences in post-processing; real ambiguity needs a better crop or a person.
4. Both-wrong-and-equal never shows as LOW; measure it with ground truth, not with confidence.
5. A correct LOW is the system working. Judge a change by false alarms removed without escaped errors added.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[7. Changing Confidence Safely]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[5. From Metrics to Review Workload and Risk]] | [[Home]] | Next: [[7. Changing Confidence Safely]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Changing Confidence Safely

# 7. Changing Confidence Safely

Navigation: Previous: [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[Home]] | Next: [[8. Case Studies: Numbers That Moved]]

---

**Time:** 10 minutes.
**Say this:** "A confidence change has two ways to fail: it does not help, or it helps one field and quietly hurts others. The cure for both is the same: one change, a baseline that has a measured spread, a first cheap pass before the expensive one, and gates that are written down before we look at the result. When we change the validator itself, we screen it cheaply before we pay for a full run."

## The flow

```mermaid
flowchart TD
  H[One hypothesis, one lever, one category] --> W{Is the change really in effect?}
  W -->|no| H
  W -->|yes| B[Baseline run and candidate run, same session, same contract]
  B --> F{First pass improves and no obvious gate failure?}
  F -->|no| N[Record a negative result, next lever]
  F -->|yes| A[Audit the first pass: outputs real, no document-specific wording, expected regressions written down]
  A --> R[Extra repeats: 3 baseline and 3 candidate in total]
  R --> G[Gates against the worst baseline run, spread of baseline repeats as noise]
  G --> D[Per-document check: name every field or document that got worse]
  D --> V{Verdict}
  V -->|pass| P[Ship, then verify on real jobs]
  V -->|fail| X[Another lever, or an owner-accepted trade-off in writing]
  V -->|inconclusive| M[Measure more]
```

## Rule 1: one change at a time

The UAT confidence workflow states it as one falsifiable hypothesis, one intervention category and a comparable baseline. The evidence pattern suggests the first lever:

| Evidence pattern | First lever |
|---|---|
| Spacing, punctuation, era representation | Deterministic post-processing |
| Wrong interpretation, unclear location | Field hint or prompt |
| Small handwriting, table, region failure | Segmentation or region |
| Valid only in one form, layout or option | Schema or routing rule |
| Primary and validator systematically disagree | Validator, profile or field scope |
| Missing confidence, document type or validator output | Deployment or data-quality fix |

Two reasons to stay strict. A wording change to a whole-page prompt regenerates the whole output, so unrelated fields can flip (page 6, cause 9). And a configuration change can be silently inactive (cause 10): prove it took effect in the run log or with a probe before you read a zero difference as a result.

## Rule 2: know the noise before you claim a difference

Language-model runs are not deterministic, even at temperature zero. The repository documents the following measurements; none is a rule of nature.

| Measurement | Value | Source and scope |
|---|---|---|
| Cells that change between repeats, validator-only, stronger validator | 17 of 2,662 | One screening, 3 repeats |
| Same, current cheaper validator | 228 of 2,662 | Same screening |
| Same, a cheap model of another family | 201 of 2,662 | Same screening |
| Self-disagreement between repeats, saved arms | about 11.9 percent of cells (cheaper validator), about 5.8 percent (another cheap model) | Offline analysis of earlier arms, a different cell set |
| Fields that differ between two develop repeats | 5 fields on one form | Request-form notes: "judge any change against 3 develop repeats, not one" |
| Disagreeing cells between primary and validator in two baseline repeats | 232 to 252 per repeat (in-scope cells with ground truth, 64 to 65 documents) | Case W handoff |
| LOW rate of the candidate in 3 full runs | 3.45 percent in each | Case W |

The repository does **not** record a numeric noise threshold for LOW rate or escaped HIGH-wrong (unverified for other forms). How to measure it yourself:

1. Run the **baseline** at least three times, in the same session and in the same order as the candidate (interleaved: baseline, candidate, baseline, candidate).
2. For every metric, take the **minimum to maximum across the baseline repeats**. That band is your first estimate of noise.
3. For cells, compare **per-cell majority** across repeats, and list the cells that flip between repeats. A change smaller than the band, or limited to flipping cells, is not evidence.
4. Keep the counts. With about 2,600 rows one row is about 0.04 points; with 12 marked documents one document is 8 points.
5. Without an A/A repeat a change cannot be called noise or signal. One contract-track change showed small shifts in LOW and HIGH-wrong counts across a 4,576-cell run on the fix branch; with no A/A run, the repository states that it was not proven to be noise (Case F).

## Rule 3: stage the repeats (1 + 1, then 3 + 3)

| Stage | What you run | Why |
|---|---|---|
| First pass | One baseline and one candidate, same session, interleaved | Cheap. Stops a candidate that does not help or obviously fails a gate |
| Audit | Read per-document flips; confirm the outputs are real; write down expected regressions; confirm no document-specific wording | Prevents tuning to the test set |
| Extra repeats | Two more of each, so 3 baseline and 3 candidate | Gives the spread for the "within noise" gate. Never start automatically |

If the first pass shows no improvement or an obvious gate failure, stop and record it as a negative result. A negative result with run identifiers is a deliverable: it keeps the next person from repeating it.

## Rule 4: the gates (verified)

The repository applies these gates to a candidate against the **worst baseline run**. They are documented in the metrics guide and applied in the bug-fix workflow.

| Gate | Statement |
|---|---|
| Target | Target recall not lost |
| Blank false positives | Not higher |
| Quality | Accuracy and HIGH precision not lower |
| Automation | HIGH coverage drop at most 2 points |
| Overall | Overall delta at least -0.2 points |
| Silent errors | Escaped HIGH-wrong not higher |
| Collateral | Regressions within baseline noise |
| Latency | p95 at most +25 percent |
| Reliability | Retries at most 5 percent; no failed documents |

Failed gate: choose another lever, or the owner accepts the trade-off in writing. Inconclusive: measure more. Also read the regression pass for earlier BU-reported cases separately: no promoted case may get worse on its confirmed fields. The condition-summary tool has absolute defaults for a finished condition (page 5); the repository does not record why those numbers were chosen.

## Rule 5: an execution contract for latency

Latency is comparable only with an identical contract: primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. Otherwise report "not comparable". Two repository rules follow:

- Concurrency above one is load evidence, not a baseline. In validator-only and matrix runs the owner's rule is concurrency 3 and never 6 (a second-lane profile hung at 6).
- Screening latency (for example 6 documents in parallel on a shared proxy) is rough. Take the latency gate from the full arms.

## Rule 6: on-board a new validator in three steps

A validator change is a configuration change plus, in one case, a small code change. Screen cheaply first.

| Step | What | Output | Decision |
|---|---|---|---|
| 1. Validator-only run | The production validator call, same bundle and service class, no primary, no confidence; frozen documents (71 in Case W); 3 repeats; effort set explicitly | Accuracy against ground truth, self-consistency, pairwise "A right, B wrong" cells, rough latency | Keep the best one or two |
| 2. Offline pairing | Pair existing primary outputs with the validator-only outputs and compute the labels | Predicted LOW rate, HIGH precision, escaped HIGH-wrong | Pass the gates on paper, or stop |
| 3. Full arms | Primary plus validator, 3 baseline and 3 candidate runs, plus the BU-case pass | The real confidence outcome and the latency gate | Gates, then owner decision |

Notes from the validator comparison:

- In Case W the simulation predicted a LOW rate of 3.7 percent, and the full arm gave 3.45 percent. The simulation also reproduced two earlier real arms within noise, so it is a valid cheap screen. It does not replace the full arm for latency and retries.
- The first screening ran the stronger models at their default effort, because the routing list in the service did not know the new model family: the effort parameter was never sent. Check the family routing and the effort before you trust a screening number.
- A validator that fills a default into a blank box creates false LOW rows (page 6, cause 5). Read blank boxes separately in the pairwise comparison.
- After the code is merged, the deployed feature-configuration items must be updated per environment, and a real job must confirm the validator model that ran. The deployed item overrides the bundled profile.

## Rule 7: record everything that makes the number repeatable

| Record | Why |
|---|---|
| Hypothesis, lever, category, expected effect | A result without a hypothesis cannot be interpreted |
| Dataset version, document count, repeats, session | Numbers move with the dataset |
| Validator model, reasoning effort, configuration hash, which comparator produced the labels | The service comparator and the experiment scorer differ (page 3) |
| Run identifiers for baseline and candidate | Look in the experiment tracker before you rerun |
| Counts for every rate, per form-field pair | Denominators and tiny-n |
| Gate table with named regressions | The verdict is auditable |
| Decisions and who accepted which trade-off | Appendix A has the template |
| Execution contract next to every latency number | Otherwise "not comparable" |

## Trade-offs owners accepted (documented examples)

Each was recorded as a decision and written into the change description. None is a recommendation for your project.

| Case | What got worse | What was gained |
|---|---|---|
| Case J (second-lane crop for a hand-drawn mark) | Maximum HIGH-wrong 16 against 15 in the baseline | The target mark read correctly 3 of 3 |
| A second-lane change for two receipt-table fields | p95 latency +32 percent in one arm (gate 25); 7 non-target cells worse against 4 better by majority | The target cells read correctly in every run |
| Case R (reviewed truth against frozen truth) | One release document counts as a regression against the frozen ground truth | A reading the owner confirmed; ground truth not edited |
| A second-lane fix for a checkbox group on a medical certificate form | One document (printed layout) regresses | Target reads improved in the probe; other cells within A/A noise |
| Case I (intermittent suffix defect) | Evidence of 0 of 60 after against 2 of 30 before in the same environment (3 of 40 counting the other environment's jobs), a one-sided p of about 0.11 | The owner accepted it as sufficient |
| Case E (not reproducible on the current build; name field still LOW) | Value correct on the current build; confidence stays LOW because the validator reads one character differently; nothing shipped | Value correct; out of scope until another validator is on-boarded |

## Key takeaways

1. One hypothesis, one lever; prove the change is in effect before you read a zero.
2. Measure the noise: at least three baseline repeats, the min-to-max band, and per-cell majority. The repository documents spreads but no universal threshold.
3. Run 1 + 1 first, audit, and only then 3 + 3; gates compare with the worst baseline run, and a per-document check precedes any pass.
4. Latency needs an execution contract; concurrency above one is load evidence.
5. Onboard a validator in three steps (validator-only, offline pairing, full arms) and record the model, effort, comparator and run identifiers.

---

Related: [[5. From Metrics to Review Workload and Risk]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[8. Case Studies: Numbers That Moved]] | [[Appendix A: Templates]] | [[Appendix E: Threshold and Gate Rules]]

Navigation: Previous: [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[Home]] | Next: [[8. Case Studies: Numbers That Moved]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Numbers That Moved

# 8. Case Studies: Numbers That Moved

Navigation: Previous: [[7. Changing Confidence Safely]] | [[Home]] | Next: [[9. Live Demo: The Confidence Economics Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Seven stories where a number moved, or did not, and what was really behind it. The biggest move came from changing the second reader, not from touching the comparator. Two stories show a number that looked like a model problem and was a configuration or a region problem. One shows a number that should not be chased at all."

> No ticket labels, no job identifiers, no document values. Case letters are the series letters. Pick W and Y for the 30-minute path.

## Case W: the validator upgrade (the biggest number that moved)

**What the number said.** A form family had a LOW rate of 9.73 percent: about 254 of 2,611 confidence rows per run. Reviewers saw a queue that was mostly needless: in 179 of the LOW rows the primary value was right and the validator was wrong. Primary accuracy was 95.0 percent, the validator's 89.3 percent.

**What was really wrong.** The weak part was the second reader, not the comparator. In the knowledge file, about 65 to 69 percent of LOW cells were "primary right, validator wrong", and formatting rules could fix only about 10 of 573 disagreeing pairs in a separate production-like snapshot. The failures concentrated in handwriting and in institution, person and date fields.

**What we did.** Followed the three steps of page 7.

1. *Validator-only screening* of ten models on 71 frozen documents, about 2,662 cells per repeat, 3 repeats (two for the most expensive). One reference table:

| Reader | Accuracy against ground truth | Cells that change between repeats | Note |
|---|---|---|---|
| Stronger validator (`gpt-6.1-terra`) | 97.5 percent | 17 | Most accurate and most stable |
| Second strong validator (`gpt-6-sol`) | 96.5 percent | 43 | Stable, slower |
| A cheap model (`gpt-6-luna`) | 93.1 percent | 201 | Slow and unstable |
| Current cheaper validator (`gpt-5.4-mini`) | 89.0 percent | 228 | Least stable of the fast models |
| Primary (Gemini flash-lite family) | 94.8 percent | not measured here | Same cells |

2. *A configuration surprise.* The screening ran the new family at its default effort, because the routing list in the service did not include the family: the effort parameter was never sent. The fix was one entry in the routing list plus a unit test. With effort really set to low, the stronger validator stayed at about 97.5 percent and was faster.
3. *Full pipeline*, 63 documents (a request form 6, a medical certificate form 44, a treatment status form 13), 2,611 rows per run, one baseline run and three candidate runs, plus the BU-case pass:

| Metric | Cheaper validator | Stronger validator (3 runs) |
|---|---|---|
| LOW rate | 9.73 percent | 3.45 percent (identical in 3 runs) |
| HIGH coverage | 90.27 percent | 96.55 percent |
| HIGH precision | 97.62 percent | 97.98 to 98.02 percent |
| Escaped HIGH-wrong (rows) | 56 | 50 to 51 |
| LOW, primary right, validator wrong | 179 | 9 to 10 |
| LOW, both wrong | 45 | 13 to 16 |
| LOW, validator right, primary wrong | 30 | 65 to 67 |
| Validator time, mean | 18.0 s | 15.2 to 15.8 s |
| Failed documents, validator retries | 0, 0 | 0, 0 |
| BU-case pass | 1.0 | 1.0 |

All gates passed. The offline pairing had predicted a LOW rate of 3.7 percent.

**Limits we state plainly.** The recorded comparison has one baseline run against three candidate runs; two earlier baseline repeats are kept as reference (the plan was interleaved 3 + 3, and we could not verify from the notes that three baseline arms completed). Primary accuracy did not change. Escaped HIGH-wrong did not fall to zero: the wrong values that remain HIGH are agreed by both readers (or disputed by ground truth).

**Lessons.**
- Find who was wrong before you pick a lever; here it was the second reader.
- Improving a reader shifts the whole trade-off; loosening the comparator only slides along it (page 5).
- Screening is cheap and the pairing simulation is good, but the full arm owns the latency and retry gates.
- Prove that the parameter you set is sent.

## Case X: the width problem that a prompt could not fix

**What the number said.** On a treatment status report form, the baseline whole-page extraction scored 65.1 percent exact accuracy on 21 documents. The first confidence run on the same form had about 20 percent LOW (118 of 588 rows).

**What was really wrong.** The model normalised full-width parentheses and the ideographic space into their half-width forms, even when told to preserve them. The notes record that prompt wording did not suppress it. Other causes were in the same bucket: a constant document-type field, spacing in names, and a telephone dash.

**What we did.** Deterministic post-processing rules (pin the constant, restore the full-width characters for listed fields, name spacing, telephone dash). The same iteration also added about 20 field hints, and exact accuracy rose to 83.0 percent (+17.9 points).

**Honest reading.** The gain cannot be attributed to the width rule alone, because the rules and the hints were bundled. The confidence run was not repeated after the change; the notes call the earlier confidence figure stale. Our reading of page 3: the comparator applies NFKC to both sides, so a width-only difference between the two readers is already equal and does not create LOW. The width rule matters for exact accuracy and for the text the consumer receives. We did not find a documented measurement showing that HIGH coverage rose after the change.

**Lessons.**
- Name the metric (exact or canonical, accuracy or confidence) before you celebrate a gain.
- Deterministic normalisation beats prompting for width, spacing and constants.
- Do not bundle changes you want to attribute (page 7, rule 1).

## Case Y: the validator that returned nothing

**What the number said.** One form had real validator values; another form, with the same validator model, had an empty validator value for every field in the response that was checked. Primary values were fine. By the blank rules of page 3, every non-empty primary value would then be LOW.

**What was really wrong.** The second form sends about 97 fields in one call. The validator is a reasoning model; its hidden reasoning shares the output budget at the default effort. The output was truncated, the JSON failed to parse, and the schema-less helper swallowed the error and returned an empty result, so every validator value was empty. The segmented form asks a few fields per call and never hit the limit.

**What we did.** First fix: make truncation loud and raise the effort. That commit was reverted after comparing with the experiment harness, which always uses schema-constrained output. The structural fix was to build a real schema for the whole-document path. The knowledge file lists the final status as unverified; on 2026-11-27 the schema-less helper named in the note no longer exists in the service code (we did not trace when it was removed).

**Lessons.**
- A silent empty result looks like a reading problem. Track "missing validator output" as a data-quality count and gate it at zero.
- Set the reasoning effort explicitly for a whole-document profile with a reasoning-family validator, scaled to field count.
- A fix for a symptom (more budget) can be wrong; find why the two paths differ.

## Case Z: the region that fitted one layout

**What the number said.** On the treatment status form (two mutually exclusive layouts), predictions for one table were empty on the older layout. Region boxes had been calibrated on the newer layout (13 of 21 documents).

**What was really wrong.** The segmentation boundary fitted one layout and silently cut the other. The failure showed as empty predictions, not wrong ones, clustered on one layout.

**What we did.** Widened the bottom region boundary from 0.42 to 0.30 and re-measured. Exact accuracy went from 90.1 to 91.3 percent (+1.2 points).

**Where it touches confidence.** The validator reads the whole page, so a region miss in the extraction lane usually gives an empty primary against a non-empty validator, which is LOW: the confidence signal sees the problem, and the cell goes to review. The risk to watch is a miss that both readers share (for example a second lane and its validator that use the same crop); then both read empty, which agrees and is HIGH. This is our own reading of the design, not something the notes record for this case. For another form, the notes record that review-image regions are deliberately coarse, because tight per-field boxes fail across scans with positioning variation.

**Lessons.**
- Cross-tabulate empty against wrong, and against layout variant.
- Calibrate on one layout, test on all.
- An empty cell in both readers looks like agreement.

## Shorter cases

**Case R: frozen truth and reviewed truth disagree.** A second-lane crop read a handwritten character on one release document differently from the frozen ground truth. The owner's human evaluation agreed with the crop; the frozen ground truth was not edited. The document counts as an accepted regression and the decision was recorded. The same notes show a confidence twist: a second-lane value that is correct against truth can still be LOW when the secondary validator reads the handwriting differently (HIGH on the release documents fell from 5 to 6 of 6 to 2 to 3 of 6 until the validator settings changed). *Lesson:* record owner truth as a decision; confidence and accuracy are separate questions.

**Case S: the width-only ticket.** A report asked that a width-only mismatch should be HIGH. The comparator already applies NFKC to both sides, so width-only differences were `canonical` HIGH. The field was LOW because the two readings differed by real characters after NFKC. No change shipped. *Lesson:* read the match type before you touch a rule.

**Case J: the ring mark.** A hand-drawn ring mark read as null on the whole-page pass. Three prompt variants either left it unread, caused blank false positives with lower accuracy (84.6 to 85.8 against 86.7 to 87.1), or made four unrelated fields worse. A second-lane crop (config only) read the mark HIGH 3 of 3 on the BU image and on a sample (null 3 of 3 before), kept blanks null, accuracy 86.67 to 87.5, p95 +18 percent. Maximum HIGH-wrong was 16 against 15 and the owner accepted it. *Lesson:* for one sparse field, crop it; do not edit the whole-page prompt.

## Case index

| Case | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | 1, 2, 3 |
| E | Not reproducible on the current build; nothing shipped; a documented negative result | 7 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key | 7 |
| I | Intermittent validator-only suffix that local runs could not show; fixed through shared prompt rows | 7 |
| J | Hand-drawn ring mark read as null; a second-lane crop fixed it | 7, 8 |
| R | Frozen and reviewed truth disagree on one document; owner truth recorded, ground truth not edited | 6, 7, 8 |
| S | Width-only difference already equal after normalisation; the real cause was recognition | 1, 6, 8, 9 |
| W | Validator model upgrade lowered the LOW rate with gates passed | 1, 2, 4, 5, 6, 7, 8, 9 |
| X | Full-width versus half-width characters fixed by a deterministic rule, not by wording | 8, 9 |
| Y | Validator returned null for all fields: truncated reasoning output, a silent error | 3, 6, 8, 9 |
| Z | A region boundary tuned on one layout failed on another | 6, 8, 9 |

## One-line lessons

| Case | Lesson |
|---|---|
| W | Split LOW by who was right; improve the reader that was wrong, and prove the setting is in effect |
| X | Name the metric; do not bundle changes you want to attribute; normalise deterministically |
| Y | Silent empty output looks like a reading error; track and gate missing validator output |
| Z | A region fitted to one layout fails silently on the other; both readers empty means HIGH and wrong |
| R | Record owner truth as a decision and do not edit frozen truth |
| S | Read the match type before changing a rule |
| J | Crop a sparse field instead of editing the whole-page prompt |

## Key takeaways

1. The largest LOW reduction came from changing the weak reader, with HIGH precision and escaped HIGH-wrong not worse; the comparator was not the problem.
2. Two "model problems" were configuration and region problems; check what was actually sent and what the reader actually saw.
3. A silent empty output must be counted; "missing validator output" belongs in the gates.
4. Say which metric and which comparator produced a number, and do not attribute a gain to a bundle of changes.
5. Accepted regressions and owner truth are decisions with an owner and a record.

---

Related: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Changing Confidence Safely]] | [[Home]] | Next: [[9. Live Demo: The Confidence Economics Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Confidence Economics Demo Repo

# 9. Live Demo: The Confidence Economics Demo Repo

Navigation: Previous: [[8. Case Studies: Numbers That Moved]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (2 minutes for the core path, see "The 2-minute version").
**Say this:** "Everything on the slides is one folder of Python scripts and 480 invented cells. I will change one thing at a time: the second reader, the comparator, a failure mode. Each time you will see the four counts move, the price move, and the gate or the verdict say what we are allowed to claim. Nothing here is real data, and every money figure is a placeholder."

> Before presenting: everything in the demo is synthetic. Field names are invented insurer-style fields, values come from small invented word lists, and the noise is seeded. Every economics parameter is ILLUSTRATIVE and fictional; real values come from the business owner. Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder. Output is deterministic (fixed seeds, no dates, no absolute paths), and `python3 tools/capture_expected.py --check` confirmed that the shipped `EXPECTED_OUTPUT.md` equals what the commands print. Where this page trims an output, it says so; numbers are never changed. Layout and mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages) that makes the idea of [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] runnable. A seeded generator makes 60 invented documents of 8 fields. Two noisy readers (a primary and a validator) read each cell. A comparator turns the two readings into HIGH or LOW. Metrics count the four outcomes with their denominators. An economics model prices the result. Gates and an A/B tool say what may be claimed.

| Tool | Job | Section in this series |
|---|---|---|
| `tools/confidence.py` | The comparator in two modes: `service` (exact, canonical, normalised make HIGH) and `experiment` (exact and canonical only) | [[3. How HIGH and LOW Are Decided]] |
| `tools/scenarios.py` | The seeded generator and seven named scenarios | this page |
| `tools/metrics.py` | The confidence formulas, per field, with a tiny-n flag and a Wilson interval | [[4. The Four Outcomes and the Metrics That Describe Them]] |
| `tools/economics.py` | Review hours, silent wrong values, cost, break-even, sensitivity (ILLUSTRATIVE parameters) | [[5. From Metrics to Review Workload and Risk]] |
| `tools/gate.py` | The repository gates plus ILLUSTRATIVE business thresholds | [[7. Changing Confidence Safely]] |
| `tools/ab_noise.py` | Seeded repeats, the noise band and the PASS, FAIL or INCONCLUSIVE verdict | [[7. Changing Confidence Safely]] |
| `tools/run_demo.py` | The single entry point with seven subcommands | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
confidence_economics_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 24 commands, with exit codes
  gates.json                VERIFIED gates and ILLUSTRATIVE business thresholds
  economics_params.json     ILLUSTRATIVE, fictional: minutes per cell, cost per wrong value, volumes, capacity
  data/
    baseline_cells.csv        every cell of the baseline: primary, validator, ground truth (480 rows)
    compare_pairs.csv         the 15 reading pairs used by `compare`
  tools/
    run_demo.py               entry: scenarios | compare | metrics | economics | gate | ab | traps
    confidence.py  scenarios.py  metrics.py  economics.py  gate.py  ab_noise.py  report.py  common.py
    generate_data.py          write or --check data/
    capture_expected.py       regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        112 unittest tests
```

```mermaid
flowchart LR
  S[scenarios.py: 60 documents x 8 fields, seeded noise] --> C[cells: primary, validator, truth]
  C --> K[confidence.py: HIGH or LOW per cell]
  K --> M[metrics.py: four outcomes, rates, denominators]
  M --> E[economics.py: hours, wrong values, break-even]
  M --> G[gate.py: gates and thresholds]
  M --> A[ab_noise.py: repeats, noise band, verdict]
```

## Setup (1 minute)

Open a terminal at least 200 columns wide (the widest A/B lines are 192 characters; the first line of `economics` is 333 characters and wraps anyway). From the `confidence_economics_demo/` folder:

```
$ python3 -m unittest discover -s tests
.......................................................................................................
----------------------------------------------------------------------
Ran 112 tests

OK
$ python3 tools/capture_expected.py --check
PASS
$ python3 tools/generate_data.py --check
PASS: data/ is up to date
```

Exit code 0 for all three (the dots line is shortened here). If the first two do not print `OK` and `PASS`, stop and read "If something goes wrong on stage" below.

## Moment 1: the comparator tiers (1 minute)

Same 15 invented reading pairs, two comparators. This is page 3 in one table.

```
$ python3 tools/run_demo.py compare
Comparator tiers on synthetic reading pairs (null and empty are the same reading)
service    : service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW
experiment : experiment comparator: exact, canonical -> HIGH; everything else -> LOW

case                           field          primary           validator        service          score  experiment
-----------------------------  -------------  ----------------  ---------------  ---------------  -----  --------------
both empty                     remarks        ''                ''               HIGH exact       100.0  HIGH exact
identical                      policyNo       'ZX-100'          'ZX-100'         HIGH exact       100.0  HIGH exact
date separators                claimDate      '2026/01/15'      '2026-01-15'     HIGH canonical   100.0  HIGH canonical
full-width digits              amount         '１,２００.００'        '1,200.00'       HIGH canonical   100.0  HIGH canonical
name spacing (name field)      claimantName   'Orla Pemberton'  'OrlaPemberton'  HIGH canonical   100.0  HIGH canonical
same spacing, other field      hospitalName   'Test Wing'       'TestWing'       HIGH normalized  100.0  LOW none
case only                      hospitalName   'ABC Clinic'      'abc clinic'     HIGH normalized  100.0  LOW none
separators only                policyNo       'ZX-100'          'ZX100'          HIGH normalized  100.0  LOW none
misplaced decimal              amount         '1,200.00'        '120,000'        HIGH normalized  100.0  LOW none
one character in a long value  diagnosisText  'AAAAAABBBBBB'    'AAAAAABBBBBC'   LOW fuzzy         91.7  LOW none
short numbers                  amount         '10'              '100'            LOW none          80.0  LOW none
currency sign                  amount         '$1,200.00'       '1,200.00'       LOW fuzzy         92.3  LOW none
value vs empty                 remarks        'urgent'          ''               LOW none           0.0  LOW none
empty vs value                 remarks        ''                'urgent'         LOW none           0.0  LOW none
blank box, default filled      checkbox       ''                'N'              LOW none           0.0  LOW none

Fuzzy rows: 2; fuzzy rows that are HIGH: 0. Rule: fuzzy never makes a value HIGH; it only labels a near miss.
Rule: the two comparators disagree on the normalised-only rows; record which comparator produced the labels before comparing runs.
```

Exit code 0. Point at four rows: the full-width digits are already equal after the canonical step (the width-only point of Case X and Case S in [[8. Case Studies: Numbers That Moved]]); four rows differ between the comparators (the normalised-only rows); the misplaced decimal `1,200.00` against `120,000` is HIGH in the service comparator because the normalised tier strips punctuation; and the last three rows (empty against a value, a default in a blank box) are LOW in both.

**Say:** "Fuzzy never makes a value HIGH. A one-character difference is a near miss and goes to a person. And look at the misplaced decimal: a hundred times the amount, and the service comparator calls it HIGH."

**What it teaches.** HIGH has three doors, LOW two labels, and the two comparators are not the same code. Record which one made the labels ([[3. How HIGH and LOW Are Decided]]).

## Moment 2: the baseline and the four outcomes (1.5 minutes)

First the hand example of page 4 (82, 3, 10, 5), so that nobody believes the code is magic.

```
$ python3 tools/run_demo.py metrics --worked-example
Worked example from the counts: HIGH-correct 82, escaped HIGH-wrong 3, false alarm 10, caught error 5

metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      85.0%  HIGH rows / all rows                    85 / 100
LOW rate (LOW coverage)            15.0%  LOW rows / all rows                     15 / 100
HIGH precision                     96.5%  HIGH-correct / HIGH rows                82 / 85
Escaped HIGH-wrong (of all rows)    3.0%  HIGH-wrong / all rows                   3 / 100
Escaped HIGH-wrong (of HIGH rows)   3.5%  HIGH-wrong / HIGH rows = 1 - precision  3 / 85
LOW error recall                   62.5%  LOW-wrong / all wrong rows              5 / 8
LOW false positive rate            66.7%  LOW-correct / LOW rows                  10 / 15
Review rows per caught error         3.0  LOW rows / LOW-wrong rows (derived)     15 / 5

Primary accuracy: 92.0% (92 / 100)
```

Then the baseline: the cheaper validator, the deployed (service) comparator, 60 documents, 8 fields, 480 rows.

```
$ python3 tools/run_demo.py metrics
Scenario: baseline | seed 1 | documents: 60 | confidence rows: 480
Comparator: service (service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      86.9%  HIGH rows / all rows                    417 / 480
LOW rate (LOW coverage)            13.1%  LOW rows / all rows                     63 / 480
HIGH precision                     98.3%  HIGH-correct / HIGH rows                410 / 417
Escaped HIGH-wrong (of all rows)    1.5%  HIGH-wrong / all rows                   7 / 480
Escaped HIGH-wrong (of HIGH rows)   1.7%  HIGH-wrong / HIGH rows = 1 - precision  7 / 417
LOW error recall                   75.9%  LOW-wrong / all wrong rows              22 / 29
LOW false positive rate            65.1%  LOW-correct / LOW rows                  41 / 63
Review rows per caught error         2.9  LOW rows / LOW-wrong rows (derived)     63 / 22

Four outcomes: HIGH-correct 410 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 41 | caught error (LOW, primary wrong) 22
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
Match types: exact 345 | canonical 50 | normalized 22 | fuzzy 45 | none 18
Blank cells: missing prediction 0.0% (0/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 0; cells where the validator is empty but the primary is not 1

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60   15.0% (9/60)   94.1% (48/51)         5.0% (3/60)      57.1% (4/7)*
claimantName     60   10.0% (6/60)   96.3% (52/54)         3.3% (2/60)      66.7% (4/6)*
claimDate        60    8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (2/2)*
amount           60    5.0% (3/60)  100.0% (57/57)         0.0% (0/60)         n/a (0/0)
hospitalName     60  16.7% (10/60)  100.0% (50/50)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  21.7% (13/60)   95.7% (45/47)         3.3% (2/60)      71.4% (5/7)*
checkbox         60  18.3% (11/60)  100.0% (49/49)         0.0% (0/60)     100.0% (1/1)*
remarks          60   10.0% (6/60)  100.0% (54/54)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code 0 for both. Read it in this order: the four outcomes line (410, 7, 41, 22); the denominators in the last column; the LOW queue (63 rows) of which 41 are false alarms (65.1 percent); the `n/a (0/0)` for the amount field (no wrong rows, so the recall is not defined, not zero); and the star on every small denominator.

**Say:** "Of the 63 rows a person must open, 41 are needless. Seven wrong values went through without review. These are the two bills of page 5. Accuracy, 94 percent, hides both."

**What it teaches.** Four counts, five rates, named denominators ([[4. The Four Outcomes and the Metrics That Describe Them]]). Every other moment is a change of these four counts.

## Moment 3: a stronger validator (1.5 minutes)

Same primary, same documents, a stronger second reader (Case W in miniature). The generator is paired: the stronger validator changes a cell only where its lower error rate crosses the fixed draw, so the primary readings are exactly the baseline's.

```
$ python3 tools/run_demo.py metrics --scenario stronger_validator
Scenario: stronger_validator | seed 1 | documents: 60 | confidence rows: 480
...
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      92.1%  HIGH rows / all rows                    442 / 480
LOW rate (LOW coverage)             7.9%  LOW rows / all rows                     38 / 480
HIGH precision                     98.4%  HIGH-correct / HIGH rows                435 / 442
Escaped HIGH-wrong (of all rows)    1.5%  HIGH-wrong / all rows                   7 / 480
Escaped HIGH-wrong (of HIGH rows)   1.6%  HIGH-wrong / HIGH rows = 1 - precision  7 / 442
LOW error recall                   75.9%  LOW-wrong / all wrong rows              22 / 29
LOW false positive rate            42.1%  LOW-correct / LOW rows                  16 / 38
Review rows per caught error         1.7  LOW rows / LOW-wrong rows (derived)     38 / 22

Four outcomes: HIGH-correct 435 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 16 | caught error (LOW, primary wrong) 22
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
```

(The first lines and the per-field table are trimmed.) Compare with the baseline: the LOW rate falls from 13.1 to 7.9 percent, the false alarms from 41 to 16, the rows reviewed per caught error from 2.9 to 1.7. The escaped HIGH-wrong stays at 7, the caught errors stay at 22 and the accuracy does not move at all, because the primary did not change. This is the shape of Case W: the queue shrinks and the silent errors do not grow.

One seed is one run. Ask the tool whether the change is bigger than the noise:

```
$ python3 tools/run_demo.py ab --candidate stronger_validator
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'stronger_validator' (seeds 201..203) | 60 documents x 8 fields per repeat | target: low_rate
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts      7.3%      9.0%         7.9%
HIGH precision                       97.4%     98.1%     0.71 pts     97.5%     99.3%        98.6%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.6%      2.3%         1.2%
LOW error recall                     64.5%     78.4%    13.86 pts     65.6%     90.3%        80.4%
LOW false positive rate              54.0%     67.2%    13.24 pts     30.6%     40.0%        35.1%
Primary accuracy                     92.3%     93.5%     1.25 pts     93.3%     94.0%        93.6%

Target 'low_rate': improved

[... candidate gate table trimmed: six gates PASS, four SKIP (latency, retries, failed documents, target recall: not simulated) ...]

VERDICT: PASS
- every modelled gate passed and target 'low_rate' improved beyond the noise band. A PASS here is not approval: latency, retries and the per-document check are not modelled.
```

Exit code 0. The whole candidate band for the LOW rate (7.3 to 9.0 percent) lies below the whole baseline band (12.3 to 13.1 percent). The escaped HIGH-wrong bands overlap (0.6 to 2.3 against 1.7 to 2.3), which is why nobody may claim that silent errors fell: only that they did not rise.

**Say:** "PASS here means: the target moved beyond the noise of the baseline, and no modelled gate failed. It does not mean approved. Latency and the per-document check are not in this demo."

**What it teaches.** A reader upgrade shifts the whole trade-off ([[5. From Metrics to Review Workload and Risk]], option C), and the claim is made against a measured noise band ([[7. Changing Confidence Safely]], rule 2).

## Moment 4: a stricter comparator, the trade-off and its price (2 minutes)

Same readers, same cells, the experiment comparator (exact and canonical only). Only the labels change.

```
$ python3 tools/run_demo.py metrics --comparator experiment
Scenario: baseline | seed 1 | documents: 60 | confidence rows: 480
Comparator: experiment (experiment comparator: exact, canonical -> HIGH; everything else -> LOW)
...
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      82.3%  HIGH rows / all rows                    395 / 480
LOW rate (LOW coverage)            17.7%  LOW rows / all rows                     85 / 480
HIGH precision                     99.0%  HIGH-correct / HIGH rows                391 / 395
Escaped HIGH-wrong (of all rows)    0.8%  HIGH-wrong / all rows                   4 / 480
Escaped HIGH-wrong (of HIGH rows)   1.0%  HIGH-wrong / HIGH rows = 1 - precision  4 / 395
LOW error recall                   86.2%  LOW-wrong / all wrong rows              25 / 29
LOW false positive rate            70.6%  LOW-correct / LOW rows                  60 / 85
Review rows per caught error         3.4  LOW rows / LOW-wrong rows (derived)     85 / 25

Four outcomes: HIGH-correct 391 | escaped HIGH-wrong 4 | false alarm (LOW, primary right) 60 | caught error (LOW, primary wrong) 25
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
Match types: exact 345 | canonical 50 | normalized 0 | fuzzy 0 | none 85
```

Do the arithmetic with the audience. The 22 rows that agreed only after the normalised tier (the baseline line `normalized 22`) are now LOW: the LOW rows go from 63 to 85. Of those 22 rows, 19 were right (false alarms 41 to 60) and 3 were wrong (caught errors 22 to 25, escaped 7 to 4). So 22 more rows are reviewed to catch 3 more errors. The 4 escaped values that remain are exact agreements on a wrong value, which no comparator rule can see. Accuracy is unchanged (94.0 percent): this is a routing change, not a reading change.

Now the price. The command uses the ILLUSTRATIVE parameters in `economics_params.json`, the rates are measured on the synthetic data (3 repeats, counts pooled), A is the lenient comparator and B the strict one:

```
$ python3 tools/run_demo.py economics
ECONOMICS (ILLUSTRATIVE): ILLUSTRATIVE AND FICTIONAL. None of these numbers is a repository fact, a target or a recommendation. ...
...
Rates MEASURED on synthetic data: scenario baseline, 3 repeats x 60 documents x 8 fields = 1440 rows (counts pooled), then scaled to N.
A = lenient (service comparator); B = strict (experiment comparator); same cells, only the labels differ.
option  LOW rate  escaped HIGH-wrong (of all rows)  HIGH precision  LOW false positive rate
------  --------  --------------------------------  --------------  -----------------------
A          12.7%                             2.01%           97.7%                    60.7%
B          17.4%                             1.04%           98.7%                    65.6%

quantity                                 A       B  B minus A
----------------------------------  ------  ------  ---------
Review rows per period              12,708  17,361     +4,653
Review hours per period              211.8   289.4      +77.5
Reviewers needed                      1.51    2.07      +0.55
Feasible with 1 reviewer(s)             NO      NO
Review cost                          6,354   8,681     +2,326
Wrong values reaching the consumer   2,014   1,042       -972
Downstream cost                     20,139  10,417     -9,722
TOTAL cost                          26,493  19,097     -7,396

Break-even cost of a wrong value c* = extra review cost 2,326 / wrong values avoided 972 = 2.39 units (strict B wins above it, lenient A wins below it; assumed c = 10.0).
Break-even minutes per reviewed cell m* = 4.18 (strict B wins below it; assumed m = 1.0).
Capacity can overrule money: if reviewers needed exceed reviewers available, the option is not feasible.

Sensitivity (ILLUSTRATIVE): cost of one wrong value c; other parameters as above
cost_per_wrong_value  total A  total B  cheaper
--------------------  -------  -------  ----------------
                   2   10,382   10,764  A by 382
                2.39   11,173   11,173  tie (break-even)
                   4   14,410   12,847  B by 1,563
                  10   26,493   19,097  B by 7,396
                  25   56,701   34,722  B by 21,979
```

Exit code 0. (The notice line, the parameter table and the minutes sensitivity table are trimmed. This run pools seeds 101 to 103, so its rates differ from the single-seed block above: 2.01 percent escaped against 1.5 percent.) Read three things. With the invented parameters the strict comparator is cheaper (19,097 against 26,493), and the decision flips at a break-even cost of a wrong value of 2.39 units and a break-even of 4.18 minutes per reviewed cell: below the first or above the second, the lenient comparator wins. And neither option is feasible with one reviewer. Capacity overrules money.

Now what the repository's gate says about the same change:

```
$ python3 tools/run_demo.py ab --candidate stricter_comparator --target escaped_high_wrong
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'stricter_comparator' (seeds 201..203) | 60 documents x 8 fields per repeat | target: escaped_high_wrong
...
Target 'escaped_high_wrong': improved

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
escaped_high_wrong_not_higher      0.42%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
high_coverage_drop                82.85%    >= 84.88% (worst baseline - 2 pts)  FAIL    violation 2.03 pts, baseline spread 0.83 pts
[... other gate lines trimmed: accuracy, HIGH precision, blank false positives and overall delta PASS; four SKIP ...]

Warning: the two sides use different comparators (service vs experiment): this is a deliberate trade-off experiment, not a like-for-like run (page 3: do not compare labels across comparators).
VERDICT: FAIL
- gate failed beyond the baseline spread: high_coverage_drop. Rule: choose another lever, or the owner accepts the trade-off in writing.
```

Exit code 1. The target improved and the gate still fails: HIGH coverage fell by more than 2 points against the worst baseline run (82.85 against 84.88 percent). Money says "strict is cheaper under these parameters", the gate says "this is a trade-off, not a free win", and capacity says "not with one reviewer". All three are true. The decision belongs to the owner, and it goes into a decision record ([[Appendix A: Templates]]).

**Say:** "Stricter is not better or worse. It moves 22 rows into the queue to catch 3 errors. Whether that is worth it depends on two numbers that are not in the repository: minutes per row and the cost of a wrong value. The demo gives you the break-even; the owner gives you the numbers."

**What it teaches.** Moving the comparator slides along the trade-off; improving a reader shifts it ([[5. From Metrics to Review Workload and Risk]]). A gate is not a business threshold.

## Moment 5: shared bias, where confidence cannot see the error (1 minute)

In this scenario both readers make the same wrong read on some cells (the same wrong value in both). The comparator sees agreement.

```
$ python3 tools/run_demo.py metrics --scenario shared_bias
Scenario: shared_bias | seed 1 | documents: 60 | confidence rows: 480
...
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      87.1%  HIGH rows / all rows                    418 / 480
LOW rate (LOW coverage)            12.9%  LOW rows / all rows                     62 / 480
HIGH precision                     96.4%  HIGH-correct / HIGH rows                403 / 418
Escaped HIGH-wrong (of all rows)    3.1%  HIGH-wrong / all rows                   15 / 480
Escaped HIGH-wrong (of HIGH rows)   3.6%  HIGH-wrong / HIGH rows = 1 - precision  15 / 418
LOW error recall                   58.3%  LOW-wrong / all wrong rows              21 / 36
LOW false positive rate            66.1%  LOW-correct / LOW rows                  41 / 62
Review rows per caught error         3.0  LOW rows / LOW-wrong rows (derived)     62 / 21

Four outcomes: HIGH-correct 403 | escaped HIGH-wrong 15 | false alarm (LOW, primary right) 41 | caught error (LOW, primary wrong) 21
Accuracy: primary canonical 92.5% (444 / 480), exact 88.5%
...
policyNo         60   15.0% (9/60)   88.2% (45/51)        10.0% (6/60)     40.0% (4/10)*
diagnosisText    60  20.0% (12/60)   87.5% (42/48)        10.0% (6/60)     40.0% (4/10)*
[... other per-field lines trimmed ...]
```

Compare with the baseline. The LOW rate hardly moves (13.1 against 12.9 percent): the reviewers' queue looks the same. The escaped HIGH-wrong more than doubles (7 to 15), the HIGH precision falls (98.3 to 96.4 percent), the recall falls (75.9 to 58.3 percent), and the damage sits in two fields (policyNo and diagnosisText, 6 escaped each). Only a comparison with ground truth shows it. The gates do, because the demo has ground truth:

```
$ python3 tools/run_demo.py gate --scenario shared_bias
Scenario: shared_bias | comparator: service | repeats: 3 (seeds 101..103) | documents per repeat: 60

Condition gates (VERIFIED defaults of the condition-summary tool; counts pooled over repeats)
gate                          value       limit  status  rule
--------------------------  -------  ----------  ------  ----------------------------------------------
...
high_precision               94.77%   >= 96.00%  FAIL    pooled HIGH-correct / HIGH rows
escaped_high_wrong            4.58%    <= 4.00%  FAIL    pooled HIGH-wrong / all rows
...
Condition status: blocked
[... business thresholds trimmed: escaped_high_wrong_form_wide (ILLUSTRATIVE) 4.58% FAIL; business view FAIL ...]
```

Exit code 1. (Seven other gate lines are trimmed; they pass or are skipped.)

**Say:** "Two readers agreed and both were wrong. The LOW rate did not move, so nobody in the review queue would ever see this. Only a reviewed sample finds it, and only a gate on HIGH precision stops it."

**What it teaches.** Agreement is not truth ([[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]]). The control is outside the signal: a reviewed sample, a gate on HIGH precision, and, if you can afford it, a second reader of a different kind. The demo models none of the latter.

## Moment 6: the truncated validator (0.5 minute)

The validator output is cut short on 30 percent of documents, and for half of those it returns nothing at all (Case Y in miniature).

```
$ python3 tools/run_demo.py metrics --scenario truncated_validator
Scenario: truncated_validator | seed 1 | documents: 60 | confidence rows: 480
...
HIGH coverage                      74.8%  HIGH rows / all rows                    359 / 480
LOW rate (LOW coverage)            25.2%  LOW rows / all rows                     121 / 480
HIGH precision                     98.3%  HIGH-correct / HIGH rows                353 / 359
Escaped HIGH-wrong (of all rows)    1.2%  HIGH-wrong / all rows                   6 / 480
LOW error recall                   79.3%  LOW-wrong / all wrong rows              23 / 29
LOW false positive rate            81.0%  LOW-correct / LOW rows                  98 / 121
Review rows per caught error         5.3  LOW rows / LOW-wrong rows (derived)     121 / 23
...
Data quality: documents with no validator output 7; cells where the validator is empty but the primary is not 73
```

```
$ python3 tools/run_demo.py gate --scenario truncated_validator
...
missing_validator_output         24        <= 0  FAIL    documents where the validator returned nothing
...
Condition status: blocked
```

Exit code 1 for the gate (the `metrics` command exits 0). The LOW rate almost doubles (13.1 to 25.2 percent), the false-alarm share of the queue rises to 81.0 percent, and the escaped HIGH-wrong does not rise: the extra LOW rows are caused by missing output, not by disagreement. The one number that tells it is `documents with no validator output 7` (24 over three repeats in the gate). Gate it at zero.

**Say:** "If the second reader goes quiet, every value becomes LOW and the reviewers drown. The signal looks like a reading problem and is a plumbing problem. So we count missing validator output as its own number."

**What it teaches.** [[6. What Drives LOW: A Root-Cause Taxonomy]]: a data-quality cause looks like a model cause until you count it separately.

## Moment 7: the denominator trap and tiny n (1 minute)

```
$ python3 tools/run_demo.py traps
TRAP 1: a form-wide denominator hides a field-level LOW problem

1a. Arithmetic: 40 fields x 50 documents = 2,000 rows. One field is LOW on 50 of 50 rows; the other fields have 40 LOW rows of 1,950.
    Form-wide LOW rate = (50 + 40) / 2,000 = 4.5%. That field's own LOW rate = 100.0%.

1b. Synthetic data: scenario region_miss (extraction misses the amount region on layout variants B and C), seed 1, service comparator.
scenario     form-wide LOW rate  field amount LOW rate
-----------  ------------------  ---------------------
baseline         13.1% (63/480)            5.0% (3/60)
region_miss      17.5% (84/480)          40.0% (24/60)

Per field, region_miss:
...
amount           60  40.0% (24/60)  100.0% (36/36)         0.0% (0/60)   100.0% (23/23)*
...

Illustrative business thresholds on region_miss:
gate                                                               value      limit  status  rule
-------------------------------------------  ---------------------------  ---------  ------  -------------------------------------------------
low_rate_form_wide (ILLUSTRATIVE)                                 17.50%  <= 20.00%  PASS    LOW rows / all rows of the form
escaped_high_wrong_form_wide (ILLUSTRATIVE)                        1.46%   <= 4.00%  PASS    HIGH-wrong rows / all rows of the form
low_rate_per_field (ILLUSTRATIVE)            40.00% (amount, 24/60 rows)  <= 30.00%  FAIL    LOW rows / field rows, per field; failing: amount
Rule: report LOW per form-field pair, with the count. A form-wide PASS can sit next to a field FAIL.

TRAP 2: tiny n, 100 percent on 3 rows

2a. Scenario region_miss, field amount, by layout variant (seed 1); interval = Wilson 95 percent (demo addition).
layout  rows  LOW  LOW rate     95% interval  flag
------  ----  ---  --------  ---------------  ----------------
A         36    1      2.8%    [0.5%, 14.2%]
B         21   20     95.2%   [77.3%, 99.2%]  TINY-N (21 < 30)
C          3    3    100.0%  [43.8%, 100.0%]  TINY-N (3 < 30)
all       60   24     40.0%   [28.6%, 52.6%]

2b. HIGH precision on 3 HIGH rows, all correct: 100.0% (3/3). One more HIGH row that is wrong: 75.0% (3/4). One row moves the rate by 33.3% at n=3 and by 1.7% at n=60.
Rule: always print the count; with a small denominator say 'directional', not 'proven'.
```

Exit code 0. (The per-field table is trimmed to the amount line.) Two traps in one command. Trap 1: the form-wide LOW rate goes from 13.1 to 17.5 percent, which looks like a mild change, while the amount field goes from 5.0 to 40.0 percent, and 23 of its 24 LOW rows sit on two layouts. An ILLUSTRATIVE form-wide threshold passes while the per-field threshold fails. Trap 2: layout C has 3 rows, all LOW: 100 percent, with an interval of 43.8 to 100 percent. Say "directional", and look at layout B (20 of 21) for the real signal. This is Case Z: a region calibrated on one layout, silently wrong on another.

**Say:** "A form-wide number is an average over a hundred decisions. The field that hurts is one of them. And 3 of 3 is not a rate, it is an anecdote with a percent sign."

**What it teaches.** Per form-field pair, count beside every rate ([[4. The Four Outcomes and the Metrics That Describe Them]], denominator traps).

## Moment 8: the A/B noise verdict (1.5 minutes)

Three verdicts, and what each one allows you to say. The rules (printed under every verdict): the noise band of a metric is the minimum to maximum over the baseline repeats; the target is `improved` only if the whole candidate band lies beyond the whole baseline band; a gate violation larger than the baseline spread is FAIL, a smaller one is WITHIN_NOISE; fewer than 3 repeats can never be PASS or FAIL.

| Verdict | Meaning | Exit code | What you may say |
|---|---|---|---|
| PASS | Every modelled gate passed and the target improved beyond the noise band | 0 | "Candidate for the next stage" (not approval) |
| FAIL | A gate failed beyond the baseline spread, or the target got worse beyond the band | 1 | "Choose another lever, or the owner accepts the trade-off in writing" |
| INCONCLUSIVE | No failure, but the target is within noise, a gate violation is within noise, or fewer than 3 repeats | 3 | "Not proven. Measure more" |

Start with the A/A check: a change that is not a change must not PASS.

```
$ python3 tools/run_demo.py ab --candidate baseline
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'baseline' (seeds 201..203) | 60 documents x 8 fields per repeat | target: low_rate
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts     12.5%     14.4%        13.1%
HIGH precision                       97.4%     98.1%     0.71 pts     97.1%     99.5%        98.6%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.4%      2.5%         1.2%
LOW error recall                     64.5%     78.4%    13.86 pts     62.5%     93.5%        80.4%
LOW false positive rate              54.0%     67.2%    13.24 pts     58.0%     66.7%        60.8%
Primary accuracy                     92.3%     93.5%     1.25 pts     93.3%     94.0%        93.6%

Target 'low_rate': within noise

[... candidate gate table trimmed: six gates PASS, four SKIP ...]

VERDICT: INCONCLUSIVE
- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 3. Note the LOW error recall: it moves by 13.86 points between baseline repeats, because its denominator is only about 30 wrong rows per repeat. Never compare a recall across runs without that spread.

Now the same stronger validator with a first pass only (1 baseline and 1 candidate):

```
$ python3 tools/run_demo.py ab --candidate stronger_validator --repeats 1
...
Target 'low_rate': improved
...
blank_false_positives_not_higher   8.96%             <= 1.49% (worst baseline)  FAIL    violation 7.46 pts, baseline spread 0.00 pts
...
VERDICT: INCONCLUSIVE
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE with care: a gate looks violated (blank_false_positives_not_higher); one repeat cannot separate that from noise, so check it in the 3 + 3 run.
```

Exit code 3. One repeat has no spread. The baseline run has 1 invented value on the 67 blank cells (1.49 percent) and the candidate run has 6 (8.96 percent), which looks like a 7.46 point violation even though the primary reader did not change: it is noise. The screen says "continue with care", not "stop", and the 3 + 3 run (shown above) then passes that gate. This is the staging of [[7. Changing Confidence Safely]], rule 3.

The same tool on the other scenarios (each command was run, the full output is in `EXPECTED_OUTPUT.md` or in the exercises):

| Command | Target | Verdict | Exit code | Why |
|---|---|---|---|---|
| `ab --candidate baseline` | LOW rate | INCONCLUSIVE | 3 | A/A: the band covers the difference |
| `ab --candidate stronger_validator` | LOW rate | PASS | 0 | Whole candidate band below the baseline band, gates pass |
| `ab --candidate stronger_validator --repeats 1` | LOW rate | INCONCLUSIVE | 3 | Spread unknown |
| `ab --candidate stricter_comparator --target escaped_high_wrong` | escaped HIGH-wrong | FAIL | 1 | HIGH coverage drop 2.03 points beyond the limit |
| `ab --candidate shared_bias --target escaped_high_wrong` | escaped HIGH-wrong | FAIL | 1 | Target worse beyond the band; HIGH precision, escaped HIGH-wrong and overall delta gates fail |
| `ab --candidate normalisation_fix --target escaped_high_wrong` | escaped HIGH-wrong | PASS | 0 | Escaped HIGH-wrong 0.4 to 0.8 percent against 1.7 to 2.3 |
| `ab --candidate normalisation_fix` | LOW rate | INCONCLUSIVE | 3 | Candidate band 9.6 to 12.3, baseline band 12.3 to 13.1: the bands touch |
| `ab --candidate truncated_validator` | LOW rate | FAIL | 1 | Target worse beyond the band; HIGH coverage 67.64 against a limit of 84.88 percent |

**Say:** "The same change is INCONCLUSIVE on one target and PASS on another. So we write the target before we run, not after. And a run that cannot tell signal from noise says so out loud: exit code 3, not 0."

**What it teaches.** An honest tool has three answers, not two ([[7. Changing Confidence Safely]], rules 2 to 4, and [[Appendix E: Threshold and Gate Rules]]). Exercise 5 in [[Appendix F: Demo Repo Exercise]] continues with the `normalisation_fix` case and shows what to run next.

## The 2-minute version (core path)

If you only have the three key commands, run these and say one sentence each:

| # | Command | One sentence |
|---|---|---|
| 1 | `python3 tools/run_demo.py metrics` | "63 rows to review, 41 of them needless, 7 wrong values that nobody sees." |
| 2 | `python3 tools/run_demo.py ab --candidate stronger_validator` | "A better second reader cut the queue from 13.1 to 7.9 percent, silent errors did not grow, and the noise band says it is real." |
| 3 | `python3 tools/run_demo.py metrics --scenario shared_bias` | "When both readers are wrong the same way, the LOW rate does not move. Agreement is not truth." |

## How to run it live in 10 minutes

| Minute | Moment | Command | Land this |
|---|---|---|---|
| 0:00 | Setup | `python3 -m unittest discover -s tests` and `python3 tools/capture_expected.py --check` (run these before the audience arrives) | It is real code with tests |
| 0:00 | 1. Tiers | `python3 tools/run_demo.py compare` | Fuzzy never makes HIGH; the misplaced decimal is HIGH |
| 1:00 | 2. Baseline | `python3 tools/run_demo.py metrics --worked-example`, then `python3 tools/run_demo.py metrics` | Four outcomes, named denominators |
| 2:30 | 3. Stronger validator | `python3 tools/run_demo.py metrics --scenario stronger_validator`, then `python3 tools/run_demo.py ab --candidate stronger_validator` | Queue shrinks, silent errors flat, PASS is not approval |
| 4:00 | 4. Stricter comparator | `python3 tools/run_demo.py metrics --comparator experiment`, `python3 tools/run_demo.py economics`, `python3 tools/run_demo.py ab --candidate stricter_comparator --target escaped_high_wrong` | A trade-off with a break-even and a FAIL |
| 6:00 | 5. Shared bias | `python3 tools/run_demo.py metrics --scenario shared_bias` | LOW does not move; agreement is not truth |
| 7:00 | 6 and 7. Truncation, traps | `python3 tools/run_demo.py gate --scenario truncated_validator`, `python3 tools/run_demo.py traps` | Missing output and diluted fields |
| 8:30 | 8. Verdicts | `python3 tools/run_demo.py ab --candidate baseline` | INCONCLUSIVE is a legitimate answer |
| 10:00 | Close | Ask: "Which of the two numbers, minutes per row and cost of a wrong value, do you own?" | The owner supplies the parameters |

Tips for the stage:

- Run each command once before the audience arrives, so the terminal history holds them. Press the up arrow instead of typing.
- Use a wide terminal (200 columns) or pipe a command to `less -S` to avoid wrapped tables.
- Skip the per-field tables when you are short on time; the overall block carries the story.
- Do not edit the demo folder. For parameter changes, copy the folder to `/tmp` and edit the copy (Exercise 2 in [[Appendix F: Demo Repo Exercise]]).
- Say "ILLUSTRATIVE" each time money appears.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers differ from this page | A different Python minor version changes the random streams (the demo was tested on 3.12 only), or someone edited `gates.json`, `economics_params.json` or a tool | Run `python3 tools/capture_expected.py --check`. If it prints `FAIL`, say so, then show `EXPECTED_OUTPUT.md` (the same numbers, captured earlier) and continue |
| `python3 tools/generate_data.py --check` prints `FAIL: out of date` | The generator output differs from `data/` (a changed seed or Python version) | Do not regenerate on stage; use `EXPECTED_OUTPUT.md` |
| Tables are wrapped and unreadable | Terminal narrower than 200 columns | Widen the window, reduce the font, or pipe to `less -S` |
| `error: ...` and exit code 2 | A bad option (argparse prints the choices), a missing file for `--cells-csv` or `--pairs`, or `--repeats 0` | Read the message; it names the problem. Exit code 2 means "usage", never a verdict |
| Exit code 1 or 3 looks like a crash | It is the lesson: 1 is FAIL or blocked, 3 is INCONCLUSIVE or provisional | Run `echo $?` and say what the code means |
| A command shows no output at all | A pipe to `head` or `grep` that matched nothing | Run it without the pipe |
| `python3: command not found` or an old Python | Python 3 is not installed or not on the path | Use the screenshots or `EXPECTED_OUTPUT.md`; do not install on stage |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show the formulas, not our forms. Case W has the real counts on page 8" |
| The audience asks for a "target LOW rate" | The repository sets none | Say: "That is a business threshold. The template for it is in Appendix A" |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| Latency, retries, failed documents | Three of the repository gates are about them; the demo lists them as SKIP | [[7. Changing Confidence Safely]], rule 5 |
| Target recall ("the field the change was meant to fix is not lost") | A gate in the repository; needs a marked list of target cells | [[Appendix E: Threshold and Gate Rules]] |
| The per-document check | A PASS in the demo is never approval | [[7. Changing Confidence Safely]], rule 3 |
| Real model noise | Here noise is independent coin flips per cell and field. Real runs have correlated failures (a page the model cannot read fails in every field) | [[7. Changing Confidence Safely]], rule 2 |
| Rules that the synthetic fields do not need: kana folding, middle-dot unification, time of day, two-digit years | The service has them; the experiment scorer does not (page 3). The two-digit-year rule depends on today's date, which would break determinism | [[3. How HIGH and LOW Are Decided]] |
| The service similarity library | The demo uses `difflib`; fuzzy is LOW either way, so the tier decision is unchanged, but fuzzy scores can differ | [[3. How HIGH and LOW Are Decided]] |
| A second lane (lane B) overriding the comparison for hard fields | Replaces the first comparison for listed fields | [[3. How HIGH and LOW Are Decided]] |
| Both readers using the same wrong crop | The `region_miss` scenario empties only the primary reading, so the validator disagrees and the cell is LOW (23 of 23 wrong amount rows are caught). When both lanes share a crop, both read empty, which is HIGH and possibly wrong | [[8. Case Studies: Numbers That Moved]], Case Z |
| Wrong ground truth, or a reviewed truth that disagrees with the frozen one | The demo treats its ground truth as correct | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] |
| Per-field cost of a wrong value, and reviewers who do not fix every error | The model uses one flat cost and `share_of_wrong_fixed_by_reviewer` = 1.0 | [[5. From Metrics to Review Workload and Risk]] |
| Reviewer queue dynamics (delay, backlog, fatigue) | Capacity is a single "reviewers needed" ratio | [[5. From Metrics to Review Workload and Risk]] |
| List, number and checkbox shapes in the API | Everything is text, as inside the service pipeline | [[3. How HIGH and LOW Are Decided]] |
| MLflow and the real condition summary | The demo pools counts itself, like the real tool, but reads no run store | [[Appendix C: Command Reference]] |
| Thresholds that matter to the business | The demo's business thresholds are ILLUSTRATIVE; the repository sets none | [[Appendix E: Threshold and Gate Rules]] |

Two smaller limits. Eight fields and 60 documents is a small sample on purpose: it makes the noise visible, and an A/A check can separate by chance (about 1 in 10 with 3 + 3 repeats, according to the demo README); the seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds. And the tiny-n limit of 30 and the Wilson interval are demo choices: the repository only says to print the count.

## Key takeaways

1. One folder, seven subcommands, 480 invented cells: every claim on pages 2 to 7 is a command you can run, with the exit code as part of the answer.
2. A better second reader shrinks the queue and leaves the silent errors where they were; a stricter comparator moves rows into the queue to catch a few errors, and the break-even decides whether that pays.
3. Shared bias and truncation are invisible or misleading in the LOW rate: they are found by ground truth, by a gate on HIGH precision, and by a count of missing validator output.
4. A form-wide denominator and a tiny n both give confident-looking numbers that mean nothing; always print the count.
5. An A/B tool needs three answers. INCONCLUSIVE (exit code 3) is the honest one when the band covers the change or the repeats are too few.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[5. From Metrics to Review Workload and Risk]] | [[7. Changing Confidence Safely]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Numbers That Moved]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our pipeline to start. You need two readings of the same value, a rule for when they agree, a sample with a reviewed answer, and a spreadsheet. Seven rules, one table, one hour."

## Seven rules that need no tooling

1. **Read twice, independently.** A second reader (another model, another pass, a person) sees the same document. Agreement routes straight through; disagreement goes to a person.
2. **Write the agreement rule down, and make it symmetric.** Exact match, then a short list of formatting rules applied to both sides. Never treat a one-character difference as agreement. Fuzzy scores may annotate a near miss but never pass a value.
3. **Treat blank as a reading.** Both empty is agreement; one empty is review. Never fill a default.
4. **Count four outcomes on a reviewed sample:** agreed and right, agreed and wrong (silent error), disagreed and right (false alarm), disagreed and wrong (caught error). Everything else is arithmetic.
5. **Name the denominator in every sentence, and report per field.** A form-wide number hides a bad field; a rate on a handful of rows is a hint, not a result. Show the count next to the rate.
6. **Change one thing at a time, and measure the noise first.** Repeat the baseline at least three times, in the same session, and keep the min-to-max band. A change inside the band is not a result.
7. **Price it with the business owner's numbers.** Review volume = LOW rows times minutes per row. Expected silent errors = silent-error rows times cost per wrong value. The owner supplies the minutes and the cost; you supply the rows.

## The spreadsheet version of the review-workload model

### Sheet 1: rows (one line per field per document, from a reviewed sample)

| Column | Content | Formula or note |
|---|---|---|
| A | Form | text |
| B | Field | text |
| C | Document id | anonymous id, never a name |
| D | Reading 1 | text, kept in a restricted file |
| E | Reading 2 | text |
| F | Reviewed answer | text; blank if the field is really blank |
| G | Label | `=IF(TRIM(LOWER(D2))=TRIM(LOWER(E2)),"HIGH","LOW")` (start simple; add your formatting rules here) |
| H | Reading 1 correct? | `=IF(TRIM(LOWER(D2))=TRIM(LOWER(F2)),"Y","N")` |
| I | Outcome | `=IF(G2="HIGH",IF(H2="Y","HC","HW"),IF(H2="Y","LC","LW"))` |

HC is agreed and right, HW agreed and wrong (silent error), LC disagreed and right (false alarm), LW disagreed and wrong (caught error). Keep one more column for notes about why a LOW is LOW (page 6).

### Sheet 2: summary per form and field

Let `Form` and `Field` be the columns on Sheet 1 and `Out` the outcome column. For one field (put the names in cells):

| Cell | Quantity | Formula |
|---|---|---|
| N | Rows | `=COUNTIFS(Form,x,Field,y)` |
| HC, HW, LC, LW | Counts | `=COUNTIFS(Form,x,Field,y,Out,"HC")` and so on |
| H | HIGH rows | `=HC+HW` |
| L | LOW rows | `=LC+LW` |
| HIGH coverage | H / N | `=IF(N=0,"n/a",H/N)` |
| LOW rate | L / N | `=IF(N=0,"n/a",L/N)` |
| HIGH precision | HC / H | `=IF(H=0,"n/a",HC/H)` |
| Escaped HIGH-wrong | HW / N | `=IF(N=0,"n/a",HW/N)` |
| LOW error recall | LW / (HW + LW) | `=IF(HW+LW=0,"n/a",LW/(HW+LW))` |
| False-alarm share of the queue | LC / L | `=IF(L=0,"n/a",LC/L)` |
| Rows reviewed per caught error | L / LW | `=IF(LW=0,"n/a",L/LW)` |

Print "n/a" for an empty denominator. These are the definitions of page 4; a rate on a zero denominator is "not defined", not zero. Show N next to every rate.

### Sheet 3: workload and risk (all values below are ILLUSTRATIVE)

Leave the parameter cells empty until the business owner fills them. The example values are the synthetic ones of page 5, not repository facts.

| Cell | Meaning | ILLUSTRATIVE value | Formula |
|---|---|---|---|
| P1 | Rows per month | 100,000 | owner |
| P2 | Minutes per reviewed row | 1 | owner |
| P3 | Cost per reviewer hour | 30 units | owner |
| P4 | Cost per wrong value downstream | 10 units | owner, per field if possible |
| P5 | Productive hours per reviewer per month | 140 | owner |
| Q1 | LOW rate | from Sheet 2 | measured |
| Q2 | Escaped HIGH-wrong over all rows | from Sheet 2 | measured |
| R1 | Review hours | | `=P1*Q1*P2/60` |
| R2 | Reviewers needed | | `=R1/P5` |
| R3 | Review cost | | `=R1*P3` |
| R4 | Silent wrong values | | `=P1*Q2` |
| R5 | Downstream cost | | `=R4*P4` |
| R6 | Total | | `=R3+R5` |

Put a second column of Q values for the alternative you want to compare (a better reader, a stricter rule). The break-even cost of a wrong value is `=(R3_alt - R3_base)/(R4_base - R4_alt)`, valid only when the alternative has more review and fewer silent errors.

## One-hour start plan

| Minutes | Step | Result |
|---|---|---|
| 10 | Pick one form and the five fields people care about. Ask the business owner which are claim-critical | A short field list with an owner |
| 15 | Build a reviewed sample: 30 to 50 documents, the five fields, the reviewed answer from a person | A table with a truth column |
| 10 | Get the second reading (a second model call or a second reader) for the same sample | Two readings per cell |
| 10 | Fill Sheet 1 and Sheet 2; read the four counts per field | The first honest confidence table |
| 10 | Split the LOW rows by who was right; write one sentence per field | A first diagnosis (page 6) |
| 5 | Ask the owner for minutes per row and cost per wrong value; fill Sheet 3 | A priced trade-off and a decision to record |

With 30 to 50 documents, one document moves a field rate by 2 to 3 points: treat results as directional.

## What NOT to do first

| Do not start with | Why |
|---|---|
| A new threshold or a gate list | Gates are regression guards; the business threshold is the owner's decision |
| A fuzzy-match rule that auto-accepts near misses | It converts review work into silent errors |
| A model swap for the second reader | First split the LOW rows; the cause may be formatting, blanks or a missing region |
| A form-wide dashboard | It hides the field that is LOW on every document |
| A change to the comparator to lower the LOW rate | It also removes caught errors; measure escaped errors next to it |
| Many changes at once | You cannot attribute the result, and you cannot see noise |
| Real values in the shared sheet | Keep values in a restricted file; share counts and field names |

## What this approach is not

- It is not a guarantee of correctness. A value both readers get wrong in the same way is HIGH and wrong. Only a reviewed sample reveals it.
- It is not a calibrated probability. HIGH and LOW are a routing signal from agreement; HIGH precision is measured, not promised.
- It is not a replacement for a trusted ground truth. Without a reviewed sample you can measure the LOW rate and the workload, but not the silent errors.
- It is not our production system. The pipeline, gates and agents in this document solve our audited workflows; the numbers in the spreadsheet are illustrative until the business owner replaces them.
- It is a snapshot. The repository files win when this page disagrees with them.

## When this approach is overkill

| Situation | Do instead |
|---|---|
| A handful of documents a week and a person already reads everything | Skip the second reader; keep a simple error log |
| Low-stakes fields where a wrong value costs almost nothing | Sample a few documents each month and count errors |
| No reviewer capacity and no plan to add any | Fix the extraction first; routing to nobody gives nothing |
| A single reader with high, stable accuracy on a reviewed sample | Report accuracy per field and revisit when volume grows |
| A short prototype | Use Sheet 1 and the four counts only; skip the pricing |

The cost is real: a reviewed sample and a second reading are work, and the second reading costs money on every document. Pay it where a wrong value has a clear owner and a clear cost.

## Key takeaways

1. Two readings, a symmetric agreement rule and a reviewed sample are enough to start.
2. Count the four outcomes per field, and name the denominator.
3. Split LOW rows by who was right before changing anything; repeat the baseline to see the noise.
4. Price with the owner's minutes and cost; every number in the spreadsheet is illustrative until then.
5. Do not start with thresholds, fuzzy auto-accept or form-wide dashboards.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[5. From Metrics to Review Workload and Risk]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to size a review team, record a threshold, judge a confidence change, triage LOW rows, describe one field's confidence, lay out the workload spreadsheet or brief a director. Fill every `<placeholder>`. Never invent a value: a number that comes from the business is marked `[OWNER]`, a number that comes from a measured sample is marked `[MEASURED]`, a limit that comes from a repository gate is marked `[ENGINEERING GATE]`, and an invented example is marked `[ILLUSTRATIVE]`. A template filled with illustrative numbers is a demonstration, not a decision. The repository holds no business thresholds, no minutes per reviewed row and no cost of a wrong value. Never put document values, job ids, ticket ids, customer names, account ids, host names or secrets into a filled template; counts, field names and hashes are fine. Metric definitions are in [[Appendix D: Metric Dictionary]]; gates are in [[Appendix E: Threshold and Gate Rules]].

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[OWNER]` | A business decision or an estimate that only the business owner, reviewer manager or director can give | The named owner. Leave empty until given |
| `[MEASURED]` | A number computed from a reviewed sample or from a run, with its counts | QA or the AI engineer, with the denominator printed |
| `[ENGINEERING GATE]` | A limit written in the repository (gate list, tool default) | Copy it from [[Appendix E: Threshold and Gate Rules]]; do not edit it |
| `[ILLUSTRATIVE]` | An invented value that shows how a template is filled | Anyone, but never use it as a target |
| `<placeholder>` | Text to replace | The author |

Order of work: capacity plan (1), then the decision record (2), then the change verdict (3) whenever a change is proposed. The triage sheet (4) and the field card (5) feed the others. The workload spreadsheet (6) is the calculator behind (1). The director summary (7) is the output.

## 1. Review-capacity plan

Use it before you promise a review service level, and again after any change of validator, comparator or volume. It prices the two rates of page 5. All parameters in section 2 belong to the business.

```markdown
# Review-capacity plan: <form or form family>, <period, e.g. one month>

Prepared by: <name>      Date: <YYYY-MM-DD>      Version: <n>
Status: DRAFT until every [OWNER] cell in section 2 is filled and signed.
Scope: <which fields are in scope; the field list and its owner>
Sample used for the rates: <dataset version, number of documents, number of repeats, session date>
Comparator that produced the labels: <deployed service comparator | experiment-side scorer>
Validator: <model family and reasoning effort, or "unchanged">

## 1. Volume (from the business)

| Id | Quantity | Value | Kind |
|---|---|---|---|
| P1 | Documents per period | <n> | [OWNER] |
| P1b | Fields per document in scope | <n> | [MEASURED] from the form definition |
| P1c | Rows per period, N = P1 x P1b | <n> | calculation |

## 2. Parameters (do not fill with guesses)

| Id | Quantity | Value | Kind | Decided by, date |
|---|---|---|---|---|
| P2 | Minutes per reviewed row (m) | <x> | [OWNER] | <name, date> |
| P3 | Cost per reviewer hour (h) | <x> | [OWNER] | <name, date> |
| P4 | Cost of one wrong value reaching the consumer (c), per field if possible | <x> | [OWNER] | <name, date> |
| P5 | Productive hours per reviewer per period | <x> | [OWNER] | <name, date> |
| P6 | Share of wrong values a reviewer fixes (q), 0 to 1 | <x> | [OWNER] | <name, date> |
| P7 | Working days per period | <x> | [OWNER] | <name, date> |
| P8 | Reviewers available | <x> | [OWNER] | <name, date> |

## 3. Measured rates (one column per scenario)

| Id | Quantity | Baseline | Alternative 1 | Alternative 2 | Denominator |
|---|---|---|---|---|---|
| Q1 | LOW rate | <x> | <x> | <x> | all confidence rows |
| Q2 | Escaped HIGH-wrong rate | <x> | <x> | <x> | all confidence rows |
| Q3 | LOW-wrong rate (wrong rows that were LOW) | <x> | <x> | <x> | all confidence rows |
| Q4 | Confidence rows behind the rates | <n> | <n> | <n> | count |
| Q5 | Repeats behind the rates | <n> | <n> | <n> | count |

## 4. Formulas

| Id | Result | Formula |
|---|---|---|
| R1 | Review rows per period | N x Q1 |
| R2 | Review hours per period | R1 x P2 / 60 |
| R3 | Reviewers needed | R2 / P5 |
| R4 | Review queue per working day (rows) | R1 / P7 |
| R5 | Review cost | R2 x P3 |
| R6 | Silent wrong values per period | N x Q2 |
| R7 | Wrong values left after review (optional, when q is below 1) | N x Q3 x (1 - P6) |
| R8 | Downstream cost | (R6 + R7) x P4 |
| R9 | Total cost | R5 + R8 |
| R10 | Headroom in hours | P8 x P5 - R2 (negative means the plan is not feasible) |
| R11 | Break-even cost of a wrong value between two scenarios | (R5 of the alternative - R5 of the baseline) / ((R6 + R7) of the baseline - (R6 + R7) of the alternative); leave R7 out when q is 1 |
| R12 | Rows reviewed per caught error | LOW rows / LOW-wrong rows |

Note: the page 5 totals use R6 only (q = 1 and no leftover). Use R7 when reviewers do not fix everything.
R11 is valid only when the alternative has more review and fewer wrong values. If it has less of both, compare the totals directly.

## 5. Result (fill after sections 2 and 3 are complete)

| Quantity | Baseline | Alternative 1 | Alternative 2 |
|---|---|---|---|
| Review rows per period (R1) | | | |
| Review hours (R2) | | | |
| Reviewers needed (R3) vs available (P8) | | | |
| Queue per working day (R4) | | | |
| Silent wrong values (R6) | | | |
| Total cost (R9) | | | |
| Feasible with available capacity? (R10 at least 0) | | | |

## 6. Sensitivity (the two parameters that most often flip a decision)

| c (P4) | Total, baseline | Total, alternative | Cheaper |
|---|---|---|---|
| <low value> | | | |
| <break-even> | | | tie |
| <high value> | | | |

| m (P2) | Total, baseline | Total, alternative | Cheaper |
|---|---|---|---|
| <low value> | | | |
| <break-even> | | | tie |
| <high value> | | | |

## 7. Decision

Chosen scenario: <name>        Accepted by: <owner name>      Date: <YYYY-MM-DD>
Reason in one sentence: <...>
Open items: <what is not yet decided; who answers; by when>
Review date: <YYYY-MM-DD, or "after the next validator or comparator change">
Link to the threshold decision record: <id>
```

Rules of use: print N and the row counts next to every rate; per-field c where the owner can give one, otherwise state that one c covers the form; capacity can overrule money (R10 negative means the plan is not feasible, whatever the total says).

## 2. Threshold decision record

Use it whenever a number that the repository does not own is chosen: a LOW-rate limit, an escaped HIGH-wrong limit, a review service level, a cost, a trade-off after a failed gate. One record per decision. The record states which numbers are business decisions and which are measurements or engineering gates, so nobody later quotes a measurement as a decision or a gate as a target.

```markdown
# Threshold decision record <id>: <short title>

Date: <YYYY-MM-DD>        Review date: <YYYY-MM-DD or trigger>        Status: <proposed | accepted | superseded by <id>>
Scope: <form(s), field(s), environment, period>
Decision owner: <role and name>        Proposed by: <name>        Verified by (QA): <name>

## 1. The decision in one sentence
<e.g. "For field <name> on form <name>, a LOW rate of at most <x> and an escaped HIGH-wrong rate of at most <y> are acceptable until <date or trigger>.">

## 2. Numbers in this record

| Number | Value | Kind | Source | Decided by |
|---|---|---|---|---|
| Acceptable LOW rate for <field> | <x> | [OWNER] | owner decision | <name> |
| Acceptable escaped HIGH-wrong for <field> | <x> | [OWNER] | owner decision | <name> |
| Cost of one wrong value for <field> | <x> | [OWNER] | owner estimate | <name> |
| Minutes per reviewed row | <x> | [OWNER] | time study or estimate | <name> |
| Reviewer capacity (hours per period) | <x> | [OWNER] | staffing plan | <name> |
| Measured LOW rate with counts | <x> (<LOW rows> of <rows>) | [MEASURED] | run <id>, dataset <version> | <name> |
| Measured escaped HIGH-wrong with counts | <x> (<HIGH-wrong rows> of <rows>) | [MEASURED] | run <id> | <name> |
| Measured LOW error recall | <x> (<LOW-wrong> of <wrong>) | [MEASURED] | run <id> | <name> |
| Gate that applies to the change | <gate wording, copied> | [ENGINEERING GATE] | Appendix E | not editable here |

## 3. Parameters of the measurement
- Dataset version and document count: <...>
- Ground truth: <frozen version, or reviewed truth with the decision that approved it>
- Comparator that produced the labels: <deployed service comparator | experiment-side scorer>
- Validator: <model family, reasoning effort, configuration hash if known>
- Repeats: <n baseline and n candidate>; noise band of the baseline: <min to max for each metric used>
- Population of each rate: <evaluated rows | all rows>; per form-field pair: <yes | no>

## 4. Options considered

| Option | LOW rate | Escaped HIGH-wrong | Review hours | Total cost | Why not chosen |
|---|---|---|---|---|---|
| <option A> | | | | | |
| <option B> | | | | | |

## 5. Rationale
<Why this option. State what it costs (more review, more silent errors, latency) and what it gains. Say which numbers the owner supplied and which are measured. Say what is not known.>

## 6. Trade-off accepted (fill when a gate failed)
- Gate that failed: <wording>        Size of the violation: <x points>        Baseline spread: <x points>
- What was gained: <...>
- Named regressions (fields or documents that got worse): <list, counts only>
- Accepted by: <owner name, date>

## 7. Conditions that reopen this record
- A change of validator, comparator, normalisation rule or form version
- Volume change of more than <x percent> [OWNER]
- A reviewer capacity change
- The review date above

## 8. Sign-off
Decision owner: <name, date>        Reviewer manager: <name, date>        QA: <name, date>
Revision history: <date, change, who>
```

## 3. Confidence change verdict

Use it for every confidence change: a validator swap, a comparator or normalisation rule, a hint, a second-lane crop. It records the plan before the runs, the results with their counts, the gates with their verdicts, and every regression by name. The verdict sheet is what an auditor reads.

```markdown
# Confidence change verdict: <short title>

Date: <YYYY-MM-DD>      Author: <name>      Reviewer: <name>      Status: <planned | first pass | final>
Related decision record: <id>

## 1. Plan (write this before the runs)
- Hypothesis (one, falsifiable): <e.g. "The LOW rows of field <name> are validator misreads; a stronger validator reduces false alarms without raising escaped HIGH-wrong.">
- Lever (one) and category: <post-processing | hint or prompt | segmentation or region | schema or routing | validator or profile | deployment or data quality>
- Expected effect and size: <...>
- Target: <form, field(s), metric>        Guard fields: <list>
- Dataset version and document count: <...>        Ground truth: <frozen version / reviewed truth>
- Repeats: first pass <1 + 1>, then <3 + 3> after an audited improvement
- Execution contract (for latency): <primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort>
- Comparator that produces the labels: <deployed service comparator | experiment-side scorer>
- Proof that the change is in effect: <run log line, configuration hash, probe on a tiny prompt>
- Gate list fixed before the runs: <copy the wording from Appendix E; no edits after results>

## 2. Results (counts next to every rate)

| Metric | Baseline repeats (min to max) | Candidate (pooled) | Denominator and counts |
|---|---|---|---|
| LOW rate | | | <LOW rows> of <rows> |
| HIGH coverage | | | |
| HIGH precision | | | <correct HIGH> of <HIGH rows> |
| Escaped HIGH-wrong (all rows) | | | <HIGH-wrong> of <rows> |
| LOW error recall | | | <LOW-wrong> of <wrong rows> |
| LOW false positive rate (false-alarm share of the queue) | | | <LOW-correct> of <LOW rows> |
| Rows reviewed per caught error (derived) | | | <LOW rows> / <LOW-wrong> |
| Primary canonical accuracy | | | |
| Validator canonical accuracy | | | |
| Missing validator output | | | count |
| Latency mean and p95 | | | contract comparable? <yes | no> |
| Retries | | | |
| Failed documents | | | |

Split of the LOW rows (page 6): primary right and validator wrong <n>; both wrong <n>; validator right and primary wrong <n>; both right but still LOW <n>.

## 3. Gates (against the worst baseline run)

| Gate | Statement | Value vs reference | Violation vs baseline spread | Verdict |
|---|---|---|---|---|
| Target | Target recall not lost | | | |
| Blank false positives | Not higher | | | |
| Accuracy | Not lower | | | |
| HIGH precision | Not lower | | | |
| HIGH coverage | Drop at most 2 points | | | |
| Overall delta | At least -0.2 points | | | |
| Escaped HIGH-wrong | Not higher | | | |
| Collateral | Regressions within baseline noise | | | |
| Latency | p95 at most +25 percent | | | |
| Retries | Retry rate at most 5 percent | | | |
| Failed documents | None | | | |

Verdict words: pass | fail | within noise (not proven) | inconclusive | not comparable.

## 4. Named regressions (every field or document that got worse)

| Field or document id | Metric | Baseline | Candidate | Expected? | Accepted by |
|---|---|---|---|---|---|
| <field> | <metric> | | | <yes | no> | <owner or "not accepted"> |

Earlier BU cases (regression pass): <n of n unchanged or better>; any promoted case that got worse on a confirmed field: <list>.

## 5. Overall verdict
<PASS (candidate only) | FAIL | INCONCLUSIVE | NEGATIVE RESULT>
Next step: <per-document check | extra repeats | next lever | owner decision | stop>
Statement of limits: <one baseline run against three candidate runs? one session? sample size? documents with no ground truth?>
This is not an approval: <what is still needed: per-document check, UAT validation, owner acceptance of trade-offs>

## 6. Records
Run identifiers (baseline and candidate): <ids, never values>
Where the evidence is stored: <local case evidence folder>
```

## 4. LOW triage sheet

Use it to turn a LOW rate into a diagnosis. One row per form-field pair, ranked by LOW count. Counts, field names and cause numbers only; values stay in the restricted review package.

```markdown
# LOW triage sheet: <form or form family>, snapshot or run <id>, <date>

Source: <UAT snapshot label | experiment run id>      Ground truth available: <yes (version) | no>
Population: <evaluated rows | all rows>      Comparator: <deployed service | experiment-side scorer>
Data quality first (tick before reading any row):
- [ ] Missing validator output counted: <n documents>
- [ ] Rows with no confidence label counted: <n>
- [ ] Deployed model and effort confirmed from a real job or run log: <model, effort>
- [ ] Documents with no ground truth counted: <n>

| Rank | Form | Field | Rows | LOW rows | LOW rate | Mostly fuzzy or none? | Primary right, validator wrong | Both wrong | Validator right, primary wrong | Both right, still LOW | Cause number (page 6) | Reviewer class | First lever | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | | | | | |
| 2 | | | | | | | | | | | | | | | |
| 3 | | | | | | | | | | | | | | | |

Notes:
- Rate with fewer than <n> rows: mark "tiny n" and do not rank on it. (<n> is chosen by QA; the demo uses 30 as a demo choice.)
- Without ground truth the four class columns stay empty and the reviewer class column is the first source of truth. A LOW row is not an error until a reviewer or a ground-truth comparison says so.

## Diagnosis per row (one block per form-field pair that is acted on)

Pair: <form, field>      Rows: <n>      LOW: <n>      Class split: <a / b / c / d>
1. Data quality ruled out? <missing validator output | missing labels | model or effort changed | no>
2. Which class dominates? <primary right and validator wrong | validator right and primary wrong | both wrong | both right but LOW>
3. Blank handling: primary empty and validator filled <n>; primary filled and validator empty <n>; truth blank <n>
4. Match type mix: exact <n>, canonical <n>, normalized <n>, fuzzy <n>, none <n> (fuzzy-heavy means a near miss: format or one character)
5. Clustered on one layout, edition or scan variant? <yes: which | no>
6. Cause number (1 to 11 of page 6): <n>        Evidence: <counts, image check done by <name>>
7. Lever (one): <deterministic rule | hint | second lane crop or region | validator or effort | schema or routing | data-quality fix | field decision | none>
8. Expected effect on false alarms: <n rows>        Expected effect on caught errors: <must not fall unexplained>
9. Needs a business decision? <field usefulness | confidence acceptability | frozen versus reviewed truth | none>
```

Reviewer classes (from the UAT workflow): `genuine_extraction_error`, `validator_disagreement_extraction_acceptable`, `formatting_or_normalization`, `conditional_or_expected_blank`, `useless_or_metadata_field`, `data_quality_or_deployment_issue`, `undecided`. The mapping to the eleven causes is on page 6.

## 5. Per-field confidence card

Use it as the one-page answer to "how does confidence behave on field F of form X". One card per field that matters to the business. Counts always shown.

```markdown
# Confidence card: <form> / <field>

Owner of the field: <business owner>      Criticality class: <business_critical | business_useful | conditional | metadata_or_constant | needs_bu_review>
Card date: <YYYY-MM-DD>      Next review: <date or trigger>
Consumed by: <downstream system or team, no URLs>
Where the field appears: <layouts, editions, conditional on which option>

## Measured (name the sample and the comparator)
Sample: <dataset version, documents, repeats>      Ground truth: <frozen version | reviewed truth>
Comparator: <deployed service comparator | experiment-side scorer>      Validator: <model family, effort>

| Metric | Value | Counts |
|---|---|---|
| Rows | | |
| HIGH coverage | | <HIGH> of <rows> |
| LOW rate | | <LOW> of <rows> |
| HIGH precision | | <correct HIGH> of <HIGH> |
| Escaped HIGH-wrong (all rows) | | <HIGH-wrong> of <rows> |
| LOW error recall | | <LOW-wrong> of <wrong> |
| False-alarm share of LOW | | <LOW-correct> of <LOW> |
| Primary canonical accuracy | | |
| Validator canonical accuracy | | |
| Empty in ground truth | | <n> of <rows> |
| Primary empty but truth has a value (missed) | | <n> |
| Primary filled where truth is blank (invented) | | <n> |
| Tiny n? | <yes | no> | rows < <QA limit> |

## Behaviour of this field
- Comparator notes: <for example a name field with internal whitespace, a date, a kana reading, a numeric amount, a checkbox>
- Known failure modes (cause numbers from page 6): <...>
- Blank rule: <truth leaves blank boxes blank; do not infer a default>
- Second lane: <yes or no; which validator reads it; override list membership>
- Known risk of escaped HIGH-wrong: <both readers agree on a wrong form of the value? format difference that only the normalised tier removes? numbers where only the separator differs?>
- Review image for LOW: <available | not available; why>

## Business parameters [OWNER]
- Acceptable LOW rate: <x or "not decided">
- Acceptable escaped HIGH-wrong: <x or "not decided">
- Cost of one wrong value: <x or "not decided">
- Minutes per reviewed row for this field type: <x or "not decided">
- Decision record: <id>

## History

| Date | Change | LOW rate before and after | Escaped HIGH-wrong before and after | Verdict record |
|---|---|---|---|---|
```

## 6. Spreadsheet column layout for the workload model

A spreadsheet is enough to start (page 10). This layout extends it into five sheets. Keep values in a restricted file; share the Summary, Workload and Noise sheets, which hold counts only. Ranges below are written for a spreadsheet that allows whole-column references; replace them with fixed ranges if yours does not.

### Sheet `Params` (all `[OWNER]` cells empty until given)

| Cell | Name | Meaning | Kind |
|---|---|---|---|
| B2 | rows_per_period | N, confidence rows per period | [OWNER] volume times fields in scope |
| B3 | minutes_per_row | m | [OWNER] |
| B4 | cost_per_hour | h | [OWNER] |
| B5 | cost_per_wrong | c (or one per field in the Summary sheet) | [OWNER] |
| B6 | productive_hours | Per reviewer per period | [OWNER] |
| B7 | share_fixed | q, 0 to 1 | [OWNER] |
| B8 | working_days | Per period | [OWNER] |
| B9 | reviewers_available | | [OWNER] |
| B10 | tiny_n_limit | Rows below which a rate is "tiny n" | QA decides (the demo uses 30 as a demo choice) |

### Sheet `Rows` (one line per field per document, from a reviewed sample; restricted)

| Column | Name | Content | Formula or note |
|---|---|---|---|
| A | Form | Text | |
| B | Field | Text | |
| C | Doc | Anonymous id, never a name | |
| D | Primary | Primary reading | Kept in the restricted file |
| E | Validator | Second reading | |
| F | Reviewed | Reviewed or frozen answer; blank if truly blank | |
| G | Label | HIGH or LOW | Start with `=IF(TRIM(D2)=TRIM(E2),"HIGH","LOW")` and add your symmetric formatting rules; both empty is HIGH |
| H | Match type | exact, canonical, normalized, fuzzy, none | Optional; from the run if available |
| I | Primary correct | Y or N | `=IF(TRIM(D2)=TRIM(F2),"Y","N")`, then the same formatting rules as the label |
| J | Outcome | HC, HW, LC, LW | `=IF(G2="HIGH",IF(I2="Y","HC","HW"),IF(I2="Y","LC","LW"))` |
| K | Variant | Layout or edition | Needed for cause 6 (region miss) |
| L | Cause | Cause number 1 to 11 (LOW rows) | From the triage sheet |
| M | Note | Why | No values |

HC = HIGH and right, HW = HIGH and wrong (escaped), LC = LOW and right (false alarm), LW = LOW and wrong (caught).

### Sheet `Summary` (one line per form-field pair; shareable, counts only)

| Column | Name | Formula (row 2) |
|---|---|---|
| A | Form | typed or pulled from Rows |
| B | Field | typed or pulled from Rows |
| C | N | `=COUNTIFS(Rows!$A:$A,$A2,Rows!$B:$B,$B2)` |
| D | HC | `=COUNTIFS(Rows!$A:$A,$A2,Rows!$B:$B,$B2,Rows!$J:$J,"HC")` |
| E | HW | same with `"HW"` |
| F | LC | same with `"LC"` |
| G | LW | same with `"LW"` |
| H | HIGH rows | `=D2+E2` |
| I | LOW rows | `=F2+G2` |
| J | HIGH coverage | `=IF(C2=0,"n/a",H2/C2)` |
| K | LOW rate | `=IF(C2=0,"n/a",I2/C2)` |
| L | HIGH precision | `=IF(H2=0,"n/a",D2/H2)` |
| M | Escaped HIGH-wrong (all rows) | `=IF(C2=0,"n/a",E2/C2)` |
| N | LOW error recall | `=IF(E2+G2=0,"n/a",G2/(E2+G2))` |
| O | False-alarm share of LOW | `=IF(I2=0,"n/a",F2/I2)` |
| P | Rows reviewed per caught error (derived) | `=IF(G2=0,"n/a",I2/G2)` |
| Q | Primary accuracy | `=IF(C2=0,"n/a",(D2+F2)/C2)` |
| R | Tiny n | `=IF(C2<Params!$B$10,"tiny n","")` |
| S | Cost of a wrong value (field) [OWNER] | typed, or `=Params!$B$5` |

Print "n/a" for an empty denominator: a rate on a zero denominator is "not defined", not zero. Add a total line that sums the counts (`=SUM(...)`) and recomputes the rates from the sums, never from an average of rates. Check: D + E + F + G equals N on every line.

### Sheet `Workload` (one column per scenario; the calculator behind template 1)

| Row | Quantity | Formula, scenario in column B (copy right for more scenarios) |
|---|---|---|
| 2 | LOW rate | from Summary total, or typed for a scenario |
| 3 | Escaped HIGH-wrong (all rows) | from Summary total, or typed |
| 4 | LOW-wrong rate | `=Summary!<LW total>/Summary!<N total>` |
| 5 | Review rows per period | `=Params!$B$2*B2` |
| 6 | Review hours | `=B5*Params!$B$3/60` |
| 7 | Reviewers needed | `=B6/Params!$B$6` |
| 8 | Queue per working day | `=B5/Params!$B$8` |
| 9 | Review cost | `=B6*Params!$B$4` |
| 10 | Silent wrong values | `=Params!$B$2*B3` |
| 11 | Wrong values left after review | `=Params!$B$2*B4*(1-Params!$B$7)` |
| 12 | Downstream cost | `=(B10+B11)*Params!$B$5` |
| 13 | Total cost | `=B9+B12` |
| 14 | Headroom hours | `=Params!$B$9*Params!$B$6-B6` |
| 15 | Feasible | `=IF(B14>=0,"yes","no")` |
| 16 | Break-even cost of a wrong value (scenario C against B) | `=(C9-B9)/((B10+B11)-(C10+C11))`, valid only when C has more review and fewer wrong values |

### Sheet `Noise` (one line per metric; baseline repeats side by side)

| Column | Content | Formula |
|---|---|---|
| A | Metric | LOW rate, HIGH precision, escaped HIGH-wrong, LOW error recall, accuracy |
| B to D | Baseline repeat 1, 2, 3 | from each run's Summary total |
| E | Minimum | `=MIN(B2:D2)` |
| F | Maximum | `=MAX(B2:D2)` |
| G | Spread (the noise band) | `=F2-E2` |
| H | Candidate (pooled) | pooled counts, then divide |
| I | Inside the band? | `=IF(AND(H2>=E2,H2<=F2),"within noise","outside")` |

The band comes from at least three baseline repeats. With fewer, the spread is unknown and the verdict is inconclusive. A change inside the band is not evidence.

## 7. One-page director summary

Use it for a decision meeting. One page, five blocks. Every number carries its denominator; every business number says who supplied it. No document values, no ids.

```markdown
# Confidence summary for <form or service>, <date>

## Decision needed
<One sentence: what is being asked of the director, and by when. Example: "Approve moving the validator from <current> to <proposed> for form family <name>, or tell us the review capacity we should plan for.">

## The answer in three numbers
| | Today | Proposed | Denominator |
|---|---|---|---|
| Share of values that need a person (LOW rate) | <x> | <x> | <LOW> of <rows> |
| Review hours per <period> | <x> [OWNER minutes] | <x> | rows x minutes / 60 |
| Wrong values that pass without a look, per 1,000 values output (escaped HIGH-wrong) | <x> | <x> | all confidence rows |

## What we changed and why it is believable
- Change: <one sentence, one lever>
- Evidence: <n documents, n repeats, dataset version, session>; the baseline noise band is <min to max>; the change is <outside | inside> the band
- Gates: <passed | failed | inconclusive>; named regressions: <list or "none">
- Primary accuracy: <unchanged | moved by x> (confidence is a routing signal; it does not change what the extraction reads)

## What the numbers do not tell you
- Two readers that agree can both be wrong; this signal cannot see those values. Measured against reviewed truth, <x> of every 1,000 output values were wrong and HIGH.
- The sample is <n> documents; one document moves a rate by <x> points.
- <the comparator and the ground truth used; any known gap, for example documents without ground truth or a comparator that differs from production>
- Cost figures are <supplied by <name> | not yet supplied>.

## Risks, trade-offs and decisions already taken
| Item | Who decided | Date |
|---|---|---|
| <trade-off accepted, for example slower response for fewer reviews> | <owner> | <date> |

## Next step and review date
<action, owner, date>      Next review: <date or trigger: validator change, volume change, form change>
```

Example fill, ILLUSTRATIVE (synthetic numbers from the model of page 5; not measurements, not targets): 

| | Today | Proposed | Denominator |
|---|---|---|---|
| LOW rate | 8 percent | 4 percent | LOW rows of confidence rows |
| Review hours per month at 1 minute per row and 100,000 rows | 133.3 | 66.7 | rows x minutes / 60 |
| Silent wrong values per 1,000 rows output | 20 | 19 | all confidence rows |

With a cost of 10 units per wrong value and 30 units per reviewer hour (both ILLUSTRATIVE), the totals would be 24,000 and 21,000 units. The real parameters must come from the business owner; until then, show the formulas and leave the cost lines empty.

## Key points

1. Every template separates business decisions (`[OWNER]`), measurements (`[MEASURED]`) and repository gates (`[ENGINEERING GATE]`), so nobody quotes a measurement as a decision or a gate as a target.
2. Counts and denominators go next to every rate; "n/a" replaces a rate on a zero denominator.
3. The plan, the gate wording and the proof that the change is in effect are written before the runs; the named regressions are written after.
4. The workload spreadsheet needs five sheets: parameters, rows (restricted), summary, workload and noise. Only the last three are shared.
5. A filled template with illustrative numbers shows the arithmetic; it is not a decision.

---

Related: [[5. From Metrics to Review Workload and Risk]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Threshold and Gate Rules]]

Back to [[Home]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that a PM, a reviewer manager, a QA engineer, an auditor, an AI engineer or a director asks about confidence and review workload. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE" or "not verified", keep that wording: the answer depends on the state of the repository on 2026-11-27, and the business numbers are not in the repository. If a term here disagrees with `docs/guide/metrics-and-privacy.md`, `docs/guide/uat-confidence.md`, the comparator `app/pipeline/confidence/comparison.py` or `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py`, those files win and the disagreement is a documentation bug. For formulas and denominators use [[Appendix D: Metric Dictionary]]; for gates and thresholds use [[Appendix E: Threshold and Gate Rules]]; for templates use [[Appendix A: Templates]]; for mistakes use [[Appendix G: Common Mistakes]].

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The signal and the two readers

| Term | Meaning |
|---|---|
| Agreement | The condition that makes a field HIGH: the two readings are equal as text under the exact, canonical or normalized tier (page 3). Agreement is not truth |
| Blank (null and empty) | A missing reading is converted to the empty string, so null and empty are the same reading. Both empty is agreement (HIGH); one empty is disagreement (LOW) |
| Comparator | The code that compares the two readings of one field and returns a label, a match type and a fuzzy score. The deployed one is `app/pipeline/confidence/comparison.py` in the service repository |
| Confidence | In this system a binary routing signal, HIGH or LOW, produced by agreement between two readers. It is not a probability and not the model's opinion of itself |
| Experiment-side scorer | The shorter comparator of the experiment package (`confidence/scorer.py`): exact, then canonical, then LOW. It has no normalized tier, no kana folding and no time-of-day rules, so its labels are not interchangeable with the service's |
| HIGH | The two readers agreed. The value goes straight through to the consumer |
| LOW | The two readers disagreed. The value is flagged for a person to check |
| Match type | The tier at which a pair matched, or did not: `exact`, `canonical`, `normalized`, `fuzzy` or `none`. HIGH comes from the first three; LOW from the last two |
| Primary reader (lane A) | The extraction that reads every field of the form. Its value is the one the consumer gets |
| Review image | For a LOW field, an annotated page image for the reviewer, produced when the profile enables it and storage is configured. If region detection fails, no image is produced rather than a guessed box |
| Second lane (lane B) | An optional segmented, high-resolution re-read of a few hard fields, with its own validator. Its comparison replaces the lane A comparison for those fields only |
| Validator | An independent second reading of the same document with the same form definition and the same post-processing rules as the primary. The validator model and its reasoning effort are configuration, not code |

### The four tiers of comparison

| Term | Meaning |
|---|---|
| Canonical | A symmetric comparison after unicode normalisation (NFKC), date separator normalisation, time-of-day padding, internal whitespace removal for a short fixed list of name fields, middle-dot unification for a fixed list of fields, and hiragana-to-katakana folding for reading (kana) fields (service comparator) |
| Exact | The two texts are identical |
| Fuzzy | A token-sort similarity of the normalised texts; threshold 85 in the service comparator. It only labels a LOW as a near miss; it never makes a value HIGH |
| NFKC | A unicode normal form that folds full-width and half-width characters into one form. A width-only difference disappears before comparison |
| Normalized | The most aggressive tier of the service comparator: lower case, no whitespace, a fixed list of punctuation removed. It is HIGH in the service and it can make two different numbers equal when only separators or the decimal point differ |

### Outcomes and metrics

| Term | Meaning |
|---|---|
| Caught error | LOW and the primary value is wrong. The review path worked. In the code: `count.low_wrong` |
| Confidence row | One field of one document that has a HIGH or LOW label and a ground-truth value. Documents without a unique ground-truth row do not produce confidence rows |
| Dilution | A bad field disappearing inside a form-wide rate. The rule against it: report LOW per form-field pair, with the count |
| Escaped HIGH-wrong | HIGH and the primary value is wrong: a silent error. Divided by all confidence rows in the repository's definition. In the code: `count.high_wrong` and `confidence.escaped_high_wrong` |
| False alarm | LOW and the primary value is right. A reviewer confirms what the system already had. In the code: `count.low_correct` |
| Form-field pair | One field of one form type. The unit of rates and of the review queue |
| HIGH coverage | HIGH rows over all confidence rows: the automation rate |
| HIGH-correct | HIGH and the primary value is right. Automation worked. In the code: `count.high_correct` |
| HIGH precision | Correct HIGH rows over HIGH rows. Can the straight-through path be trusted |
| Hallucinated non-null | A value invented where the ground truth is blank. Over blank ground-truth cells. A gate in the candidate-fix list is that it must not be higher |
| LOW error recall | Wrong LOW rows over all wrong rows. Of all errors, how many the review path caught |
| LOW false positive rate | Correct LOW rows over LOW rows: the false-alarm share of the review queue. It is not a rate over all correct cells |
| LOW rate (LOW coverage) | LOW rows over all confidence rows. The share that goes to review. Per form-field pair for a business statement |
| Missing prediction | A ground-truth value with an empty prediction, over the non-empty ground-truth cells |
| Review rows per caught error | LOW rows over wrong LOW rows. A derived ratio, not reported by the repository: how many rows a reviewer opens for every real error found |
| Tiny n | A rate computed on too few rows to say anything. With 12 marked documents one document is about 8 points. The demo flags 30 rows as a demo choice |
| Undefined rate | A rate on a zero denominator. The code returns `0.0` for most; read it as "not defined", never as a real zero |

### Truth and its limits

| Term | Meaning |
|---|---|
| Canonical accuracy | Fields equal to the ground truth under the evaluation policy, over evaluated fields. The decision metric for primary quality. Exact, normalized and fuzzy accuracy are diagnostics |
| Frozen version | A dataset version that is never edited. New cases go to a new version. Use the newest frozen version for a regression; an older pinned version needs a recorded decision |
| Ground truth | The reviewed answer against which correctness is computed. It can be wrong too, and it is never edited in a frozen version |
| Reviewed truth | A reading confirmed by the owner (for example from the image) that differs from the frozen ground truth. It is recorded as a decision (Case R); the frozen file is not edited |
| Shared bias | Both readers make the same mistake, so they agree and the value is HIGH and wrong. No comparator can detect it. The repository does not split the escaped HIGH-wrong cells into "both readers wrong" and "ground truth wrong" (unverified) |

### Change process

| Term | Meaning |
|---|---|
| A/A check | Running the same configuration twice and comparing the result with itself. It shows how much a metric moves when nothing changed |
| Baseline | The current configuration, run in the same session and under the same contract as the candidate, three times |
| Execution contract | Primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. Latency is comparable only under an identical contract |
| Gate | A rule a candidate must pass before it ships, relative to the worst baseline run, or an absolute default for a finished condition. Gates protect against regressions; they are not business thresholds |
| Negative result | A candidate that did not help, recorded with run identifiers so nobody repeats it |
| Noise band | The minimum to maximum of a metric over the baseline repeats. A change inside it is not evidence |
| Offline pairing | Pairing existing primary outputs with validator-only outputs and computing the labels, as a cheap screen before a full run |
| Per-document check | Reading the flips of every document, naming every field or document that got worse, before any pass is accepted |
| Staged repeats | Run 1 baseline and 1 candidate first; run the other two of each only after an audited improvement (3 + 3 in total) |
| Validator-only run | The production validator call on frozen documents, with no primary and no confidence step, to measure the validator against ground truth |
| Within noise | A violation or a difference smaller than the baseline spread. Not a pass and not a fail; the repository records no numeric noise threshold (unverified for other forms) |
| Worst baseline run | The lowest value for a higher-is-better metric and the highest for a lower-is-better metric, over the baseline repeats. The reference point of the candidate gates |

### Business and reporting terms

| Term | Meaning |
|---|---|
| Break-even cost of a wrong value | The cost at which two comparator settings or validators cost the same in total: extra review cost divided by wrong values avoided |
| Business threshold | A number only the business owner can decide (acceptable LOW rate, cost of a wrong value, minutes per row). The repository has none |
| Condition | One configuration run for the required number of repeats and summarised together. Its status is `eligible`, `provisional` or `blocked` |
| Criticality class | `business_critical`, `business_useful`, `conditional`, `metadata_or_constant` or `needs_bu_review`: how much a wrong value in the field matters. A decision, not a measurement |
| Engineering gate | A rule in the repository that guards against regressions (page 7, Appendix E) |
| ILLUSTRATIVE | Invented to show arithmetic. Not a measurement, not a target, not a repository fact |
| Review workload | Review rows times minutes per row, in hours; divided by productive hours it gives reviewers needed. The repository measures rows; the business supplies minutes |
| Reviewer class | The classification a reviewer gives to a cluster of LOW rows in the UAT workflow, for example `genuine_extraction_error` or `formatting_or_normalization` (page 6) |

## FAQ

### For PMs and BU liaisons

**1. What does HIGH mean in business terms?**
Two independent readings of the field agreed, so the value goes straight through without a person looking. It does not mean the value is right. Measured against ground truth on one validator comparison, about 98 percent of HIGH rows were right (Case W, HIGH precision 97.98 to 98.02 percent), so about 2 percent of HIGH rows were wrong. Say "the route is automatic only when two readers agree", never "HIGH values are correct".

**2. What does LOW mean for a reviewer?**
The two readings disagree, so a person should look. It is not a statement that the value is wrong: in the cheaper-validator baseline of Case W, 179 of about 254 LOW rows had a right primary value (false alarms), 45 had both readers wrong and 30 had a right validator and a wrong primary. What a reviewer is obliged to do with a LOW row (service level, turnaround) is a business process rule and is not defined in the repository.

**3. A user says "this value is correct, why is it LOW?" What do I answer?**
First read the two raw values and the match type. The usual reasons are: the second reader misread it (a false alarm, the most frequent class in Case W); a formatting difference that the comparator does not treat as equal; one reader left a blank that the other filled; or a configuration problem such as missing validator output. Page 6 has a diagnostic step for each cause. Do not loosen the comparator before you know which one it is.

**4. A user says "a width-only difference should be HIGH". Is that a defect?**
The comparator already applies unicode normalisation to both sides, so a width-only difference is HIGH by the canonical tier (Case S). If the field is LOW, the two readings differ by real characters after normalisation, for example a voiced versus a semi-voiced mark. The owner decided not to relax the comparison, because a looser comparator turns real disagreements into HIGH.

**5. A value was wrong and HIGH. How can that happen?**
The repository defines it as an escaped HIGH-wrong row. There are three ways, and the repository does not split them into counts. (1) Both readers read the same wrong value, so they agree: a shared mistake that no comparator can see. (2) The ground truth is wrong or disputed, so a correct value counts as wrong. (3) In the deployed service the readings agreed only after the normalized tier (case, listed punctuation, whitespace, separators), while correctness against ground truth uses the stricter canonical rules, so the pair is HIGH but not equal to the truth. A specific form of the third way: two numbers that differ only in where the separators or the decimal point sit become equal after normalisation. Report it as a case with the field name and counts, never with the values in the shared channel.

**6. Can we loosen the comparator to reduce the LOW rate?**
Yes, and it removes LOW rows of two kinds: false alarms and caught errors. The fewer rows go to review, the more silent errors pass. Measure the escaped HIGH-wrong rate next to the LOW rate, and price both (page 5). A LOW rate that falls because a reader improved is progress; one that falls because a rule was loosened needs the escaped rate next to it.

**7. What LOW rate should we promise BU?**
The repository has no target. The acceptable LOW rate depends on reviewer capacity and on the cost of a wrong value for each field, and only the business owner knows both. Use the capacity plan and the threshold decision record in [[Appendix A: Templates]], and show the measured rate per field with its counts.

### For reviewer managers

**8. How do I size the review queue and the team?**
Review rows per period = rows x LOW rate. Review hours = review rows x minutes per row / 60. Reviewers needed = review hours / productive hours per reviewer. The rows and the LOW rate come from the repository's measurements; minutes per row and productive hours come from you. Example, ILLUSTRATIVE and synthetic: 100,000 rows per month, a LOW rate of 8 percent and 1 minute per row give 133.3 hours, or 0.95 of a reviewer at 140 productive hours. Use the spreadsheet layout in [[Appendix A: Templates]].

**9. Which fields fill my queue?**
Rank form-field pairs by LOW count, then by LOW rate, and keep the sample size next to each rate. The UAT workflow does this for the confidence rows already persisted in UAT (capture a snapshot, then build the review queue), and keeps a separate view for metadata and constant fields. A form-wide percentage is the wrong tool: a field that is LOW on every document can hide inside it.

**10. Is a LOW row on a correct value a failure? And is a LOW on a wrong value good?**
A LOW on a wrong value is the system working: the review path caught an error. A LOW on a right value costs reviewer time, which is the price of the control; it is waste only to the extent that a better reader or a rule can remove it without removing caught errors. In Case W the false-alarm share of the queue fell from about 70 to about 10 percent (derived) while the caught errors did not fall, which is the improvement to look for. Judge a change by false alarms removed without escaped errors added.

**11. Do reviewers fix every wrong value they look at?**
Unknown. The repository does not record the share of wrong values that a reviewer corrects. The model of page 5 has a parameter q for it (1 in the simplest example, which real reviewers do not reach). Measure it on a sample of reviewed LOW rows if you want to use it.

**12. If we change the validator, will my queue shrink?**
In the one documented upgrade (Case W) the LOW rate fell from 9.73 to 3.45 percent on 2,611 rows per run, and the HIGH precision did not fall. That is one change on three forms; do not reuse the figure for another form. Ask for a run on your own form and read the false-alarm share, not only the LOW rate.

### For directors

**13. What does confidence cost and what does it save?**
It costs one extra reading per document (the validator call) and reviewer time for LOW rows. It saves silent errors: the wrong values that would otherwise reach the consumer unseen. The repository measures the rates; it does not know the minutes per reviewed row or the cost of a wrong value. Those come from the business owner. The model of page 5 turns them into a total, and the director summary template shows it on one page.

**14. How many wrong values reach the consumer without a person looking?**
Measure it as the escaped HIGH-wrong rate against reviewed truth: in Case W, 56 rows of 2,611 before and 50 to 51 after, so about 2 percent of output rows, or about 20 per 1,000 values. Two limits apply. It is measured on a reviewed sample, so it can be off for another form or period. And it only counts what the ground truth knows to be wrong; shared mistakes that the ground truth shares are not visible.

**15. Can we reach zero silent errors?**
No claim of that kind is supported. A confidence signal that comes from agreement cannot see an error both readers share, and LOW error recall stays at about three fifths in Case W (derived). Reducing the silent errors needs a better primary reader, a stricter comparison (more review), a corrected ground truth or a second independent signal; every one has a price.

**16. Why is accuracy not enough?**
Two systems with the same accuracy can have very different review workloads and very different numbers of silent errors. In Case W the primary accuracy did not change, yet the LOW rate fell by about 6 points. The two business costs, needless review and silent wrong values, are not visible in accuracy.

**17. Who decides the thresholds and the trade-offs?**
The business owner decides acceptable LOW and escaped rates, the cost of a wrong value, and which trade-off to accept when a gate fails. The AI engineer proposes, QA verifies, the owner approves in writing. Record it in the threshold decision record ([[Appendix A: Templates]]).

**18. Is the stronger validator worth its price?**
The repository shows the effect on LOW rate, HIGH precision, escaped errors and latency for one case. The price per call is one more input of the model; this package does not tabulate model prices. Combine the measured rates with the owner's minutes and costs in the capacity plan and let the break-even cost of a wrong value tell you which side wins.

### For QA and auditors

**19. Which denominator does a number use?**
Always ask. HIGH and LOW coverage: all confidence rows. HIGH precision: HIGH rows. Escaped HIGH-wrong: all confidence rows (over HIGH rows it is 1 minus precision). LOW error recall: all wrong rows. LOW false positive rate: LOW rows. UAT snapshot LOW percentage: HIGH plus LOW of one form-field pair. [[Appendix D: Metric Dictionary]] lists every denominator.

**20. Why can two reports of the same run show different confidence numbers?**
Common reasons: one quotes evaluated rows (documents with ground truth) and the other all rows; one uses a form-wide denominator and the other a form-field pair; one pools three repeats and the other quotes one; the labels come from different comparators (the deployed service or the experiment-side scorer); the ground-truth version differs. Name all five in the record.

**21. How many documents are enough?**
There is no repository rule. The facts you can use: with 12 marked documents one document moves a rate by about 8 points; five documents per form is directional; with about 2,600 rows one row is about 0.04 points. The repository has a Wilson interval for exact micro accuracy only, not for the confidence rates. For a rate on few rows, show the count and say "directional".

**22. Which controls exist over wrong values that skip review?**
Measurement against frozen ground truth (escaped HIGH-wrong, HIGH precision); gates against the worst baseline run, staged repeats and an A/A noise check; a per-document check naming every regression; a regression pass of earlier BU-reported cases; owner-accepted trade-offs recorded in writing; and UAT validation before production. None is a guarantee. The evidence of a run is not an approval: a smoke, one document or a local run is not DEV, UAT or production approval.

**23. Does a passing gate list mean the change is approved?**
No. The gates detect regressions relative to a baseline (or check fixed tool defaults). They contain no business tolerance. After a pass you still need the per-document check, latency and retry gates from the full arms, the BU-case regression pass, UAT validation and the owner's acceptance of the trade-offs.

**24. What does "within noise" mean and who sets the limit?**
A difference smaller than the spread of the baseline repeats (min to max over at least three runs). The repository documents example spreads but records no numeric noise threshold for LOW rate or escaped HIGH-wrong (unverified for other forms), so you measure the spread on your own form. A violation inside the spread is not proven either way: run an A/A check.

### For AI engineers

**25. Why did the LOW rate change when we changed nothing?**
Language-model runs are not deterministic, even at temperature zero. In the validator screening, 228 of 2,662 cells changed between repeats with the cheaper validator and 17 with the stronger one. Other reasons: a different set of documents, a changed deployed configuration (the deployed item overrides the bundled profile), a missing validator output, or a different comparator. Measure at least three baseline repeats in the same session before you call anything a change.

**26. Why does fuzzy matching never make a value HIGH?**
Because a one-character difference in the content is not agreement, however small (a difference only in case, whitespace or listed punctuation is ignored by the normalised tier). A fuzzy match at or above the threshold only marks the LOW as a near miss, so a reviewer or an engineer sees at a glance that it is one character, not a different value. A rule that makes values differ by one character shows up as fuzzy LOW (Case A).

**27. How do the service comparator and the experiment-side scorer differ?**
The service has four steps after the empty and identical checks: canonical (unicode normalisation, dates, time of day, name whitespace, middle dot, kana folding), then normalized (lower case, whitespace and listed punctuation removed), then fuzzy, then none. The experiment scorer has only exact and canonical, with no normalized tier, no kana folding and no time-of-day rules. The same pair can be HIGH in the service and LOW in the scorer (for example a difference of case only). Compare labels only from one comparator, and state which one produced them.

**28. Does the validator see the primary's answer?**
No. It is an independent second read of the same document with the same form definition (page 3). It runs the same post-processing rules as the primary, so both emit values in the same format. It runs in parallel with the extraction, so it adds little wall time when the two take similar time.

**29. How do I know which validator model is really in effect?**
Read the run log or confirm from a real job, and read the deployed feature configuration: the deployed item overrides the bundled profile. A parameter can be silently inactive: in Case W the reasoning effort was not sent for the new model family until the routing list in the service knew the family. Probe a tiny prompt and keep the configuration hash in the record.

**30. What happens when the validator returns nothing?**
Every non-empty primary value of that document becomes LOW, because one reading is empty and the other is not (Case Y). That is a data-quality finding, not a reading problem. Count missing validator output and gate it at zero (the condition summary does). For a whole-document profile with a reasoning-family validator, set the reasoning effort explicitly and prefer schema-constrained output.

### Honest limits

**31. Both readers can be wrong in the same way. How large is that risk?**
Unknown as a split, and not removable by this signal. The knowledge file records about 56 cells wrong for both the cheaper and the stronger validator in the validator-only study (one case, one field set): cells that several models cannot read are where a shared mistake is most likely (our reading, not a measured split). The paired analysis of the analysis layer reports the overlap of the two readers' errors (shared error Jaccard, both-wrong rate), which tells you how much room exists. Treat confidence as a reduction of risk, never as its removal.

**32. Can I trust a rate on a few rows?**
No. A field with 3 rows and 3 LOW is "100 percent", which is weak evidence. A rate on a handful of rows is a hint. Always print the count next to the rate, flag "tiny n", and ask for a larger sample before deciding.

**33. Can I compare confidence numbers from the service and from an experiment?**
Not directly. The two comparators differ (question 27), so the labels differ for the same pair. The project's reporting note says exact, canonical and normalized matches all count as agreement; the service code does, the experiment scorer and the ground-truth comparison keep the normalized match as a separate diagnostic. Until the two are reconciled, state which comparator made the labels.

**34. Is the ground truth always right?**
No. A typo in the ground truth was once copied into a rule and forced a wrong value (Case A). Frozen ground truth is never edited; a reading the owner confirms against the image is recorded as reviewed truth (Case R). Ground-truth problems produce false "wrong" rows and so distort escaped HIGH-wrong and LOW error recall.

**35. Are the numbers in this document targets?**
No. Repository numbers are results of documented runs, labelled by case, and the gate values are limits of tools. Every economics parameter (minutes per row, cost per reviewer hour, cost of a wrong value, volume, capacity) is ILLUSTRATIVE unless the business owner supplied it. Cost units in examples are invented.

## Key points

1. HIGH means two readers agreed; LOW means they disagreed. Neither is a statement of truth; both are checked against ground truth afterwards.
2. Every confidence number needs its field, its denominator with the count, and its ground truth. Say which comparator made the labels.
3. A correct LOW (on a wrong value) is the system working; a LOW on a right value is the price of the control, and a better reader removes it.
4. Escaped HIGH-wrong has three origins that the repository does not split: shared reader mistakes, wrong ground truth, and agreement that exists only in the service's normalized tier.
5. The repository measures rates; the business supplies minutes, costs and tolerances. Gates guard against regressions and are not those tolerances.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[3. How HIGH and LOW Are Decided]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Threshold and Gate Rules]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Metric Dictionary]]

> AI reader note: this page lists the real production commands that touch confidence and the demo commands of this package. Use only the commands and options listed here. If a user asks for an option that is not listed, say it is not documented here and point to the `--help` output or the source of the tool. Every production entry was checked against the script's `argparse` definition, and the `--help` output of each script was read (on 2026-11-27); the entries that write or read AWS were not executed. The demo commands were all run, and every option was checked with `--help`. Never run a command that writes to MLflow, DynamoDB, a case folder or a shared location "to see what happens": read the "Changes anything?" row first. Never put document values, job ids, ticket ids, account ids, host names or bucket names into this page or into a command you share; placeholders are in angle brackets.

---

## Conventions

- Production paths are relative to the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. Scripts in `ocr_eval_mlflow` need its package on the path: run them from `ocr_eval_mlflow/` with `PYTHONPATH=src` (the experiments guide does the same). `capture_snapshot.py` printed `ModuleNotFoundError: No module named 'ocr_eval_mlflow'` when `--help` was run without it (see the gap listed at the end of "Production commands"). Scripts of `ocr_eval_projects` add their own `src` and were run with `PYTHONPATH=src:../ocr_eval_mlflow/src` from `ocr_eval_projects/`.
- Exit codes: `0` success. A script that ends with an exception or an uncaught assertion exits `1`. `argparse` and `parser.error` exit `2`. Where a tool uses another convention, the entry says so.
- "Changes anything?" answers one question: does the command write a file, an MLflow run or tag, or an AWS resource? "Read-only" means it only reads.
- Commands that read AWS need a valid SSO session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). Profile, region, table names and log groups come from the project's `bugfix_profile.json` or from options. Do not copy their values into notes.
- The word "snapshot" has two meanings here: a UAT confidence snapshot (counts of HIGH and LOW per form-field pair, section A) and a config snapshot (a backup of deployed configuration items, section D).

### Which command, when

| You want to know | Run | Changes anything? |
|---|---|---|
| How many LOW rows does UAT have per form-field pair, in a period? | `capture_snapshot.py`, then `validate_snapshot.py` | Writes a snapshot folder; reads DynamoDB |
| Which form-field pairs should reviewers look at first? | `build_review_queue.py` | Writes `review_queue.csv`; updates the snapshot manifest |
| Is a validator change real? Run the baseline and candidate three times each | `repeat_condition.py` (or `run_json_confidence.py` per repeat) | Writes run folders; writes MLflow runs |
| Does a finished condition pass the absolute gates? | `aggregate_condition.py` | Writes a summary file and an MLflow summary run; exit `1` unless eligible |
| How much did repeated runs disagree with each other? | `run_variance.py` | Writes five files |
| Which validator model will this bundle use? | `run_json_confidence.py --dry-run` (reads `dry_run.json`) | Writes `dry_run.json` only |
| Was the deployed configuration changed by a push? | `config_snapshot.py backup` before and after, then `diff` | Backup writes local files; reads DynamoDB |
| What did a deployed job log (HIGH and LOW counts)? | `trace_job.py` | Writes the raw log into the case evidence folder |
| Which model served PH eKYC calls in a window? | `ekyc_model_check.py` | Read-only; optional evidence file |
| Which of the seven demo scenarios changes what? | `run_demo.py scenarios` | Read-only |

---

## Production commands

### A. Capturing and triaging UAT confidence

The workflow is `docs/guide/uat-confidence.md`: capture, validate, triage, review queue, one controlled improvement. Captured data stays outside tracked source.

#### `capture_snapshot.py`

Script: `ocr_eval_mlflow/scripts/uat/capture_snapshot.py`.

| Item | Detail |
|---|---|
| Purpose | Capture a PII-safe snapshot of the confidence rows persisted in the UAT job table, by calling the trusted analyzer `analyze_uat_confidence.py`, then write a manifest with hashes |
| Command | `cd ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python scripts/uat/capture_snapshot.py --profile <sso-profile> --table-name <table> --start <YYYY-MM-DD> --end <YYYY-MM-DD> --label <label>` |
| Options | `--profile` (default: environment variable `AWS_PROFILE`); `--region`; `--table-name` (default: `OCR_DYNAMODB_TABLE`); `--start` (inclusive UTC date or timestamp with time zone); `--end` (inclusive UTC date, so the interval ends the next UTC day); `--end-exclusive` (explicit exclusive UTC timestamp, takes precedence over `--end`); `--label` (default: today's date); `--output-dir`; `--page-size` (0 = service default); `--expected-raw-rows` (fail if the raw row count differs) |
| Output | Under `~/ocr_runtime/<project>/cache/uat_snapshots/<label>/` unless `--output-dir`: `raw_field_confidence.csv`, `field_statistics.csv`, `form_statistics.csv`, `monthly_statistics.csv`, `data_quality.csv`, `analysis.json`, `manifest.json`. Prints a JSON of counts (raw field rows, form-field pairs, quality issues, matched jobs) |
| Exit codes | `0` success. A missing profile or table, an end not after the start, a negative option value, or a missing analyzer exit `1` with a message. A failing analyzer raises and exits `1` |
| Changes anything? | Reads DynamoDB (a scan; the analyzer is described as read-only). Writes the snapshot folder |
| Gotchas | The defaults of `--start` and `--end` are a fixed historical window written in the script: always pass both. Values of primary and validator readings are not included (`include_values` is false in the manifest) |

#### `analyze_uat_confidence.py`

Script: `ocr_eval_mlflow/scripts/uat/analyze_uat_confidence.py`. Called by `capture_snapshot.py`; you rarely run it alone.

| Item | Detail |
|---|---|
| Purpose | Read-only field-level confidence analysis for a UAT job table |
| Options | `--profile`, `--region`, `--table-name`, `--start` (inclusive ISO-8601 UTC timestamp), `--end` (exclusive ISO-8601 UTC timestamp), `--output-dir`, `--page-size`, `--include-values` |
| Warning | `--include-values` puts primary and validator values into the raw rows. The help text says they may contain personal data. Never use it for a normal snapshot; the capture script never passes it |
| Changes anything? | Reads DynamoDB; writes the output folder |

#### `validate_snapshot.py`

Script: `ocr_eval_mlflow/scripts/uat/validate_snapshot.py`.

| Item | Detail |
|---|---|
| Purpose | Check a snapshot: all files and the manifest exist, no value columns, rows inside the interval, no duplicate field rows, denominators reconcile (`evaluated = HIGH + LOW`), rates recomputed, totals agree across files, file hashes equal the manifest, and the review queue (if present) covers every form-field pair |
| Command | `PYTHONPATH=src .venv/bin/python scripts/uat/validate_snapshot.py <snapshot-dir> [--expected-raw-rows N]` |
| Output | A JSON with `status: valid` and the counts of rows, pairs, HIGH, LOW and quality issues |
| Exit codes | `0` valid. Any failed check raises an assertion error with the reason (a traceback, exit `1`) |
| Changes anything? | Read-only |

#### `build_review_queue.py`

Script: `ocr_eval_mlflow/scripts/uat/build_review_queue.py`.

| Item | Detail |
|---|---|
| Purpose | Rank every form-field pair (zero-LOW pairs included) for human or BU review, from `field_statistics.csv` |
| Command | `PYTHONPATH=src .venv/bin/python scripts/uat/build_review_queue.py <snapshot-dir> [--output <file>] [--field-catalog <csv>]` |
| Options | `--output` (default: `<snapshot-dir>/review_queue.csv`); `--field-catalog` (a CSV keyed by `doc_type` and `field_name` with `criticality`, `usefulness_category`, `candidate_reason`, `review_status`, `exclusion_decision`) |
| Ranking | Priority score = criticality weight (business critical 3; business useful and conditional 2; everything else 1) times one billion, plus LOW count times one million, plus LOW percentage times one thousand, plus evaluated count. Fields named like a title or document type are only "candidates" for the metadata class |
| Output | `review_queue.csv` with the added columns `provisional_category`, `candidate_reason`, `criticality`, `review_status`, `exclusion_decision`, `priority_score`, `recommended_next_step`. Prints a JSON with the output path and the number of pairs |
| Exit codes | `0` success |
| Changes anything? | Writes the queue; if `manifest.json` sits next to it, rewrites the manifest with the queue's hash and row count |
| Note | The queue only ranks. It does not say which LOW rows are errors: a reviewer classifies each LOW cluster (the classes are in `uat-confidence.md`) |

### B. Running confidence runs

Cheapest to most governed: one run, three repeats of a condition, the four-form matrix, a controlled factor matrix. Each run writes to the experiment tracker, so check for an existing run before you start another one.

#### `run_workflow.py confidence` (workbench entry point)

Script: `ocr_eval_workbench/scripts/run_workflow.py`. Sub-commands: `extraction-batch`, `confidence`, `smoke`, `extraction-and-confidence`.

| Item | Detail |
|---|---|
| Purpose | Run the canonical confidence workflow (primary plus validator) through the workbench runtime boundary; the MLflow runner executes |
| Command | `cd ocr_eval_workbench && PYTHONPATH=src .venv/bin/python scripts/run_workflow.py confidence --project-config <project.json> --primary-config <bundle> --input <inputs> [--evaluate --gt-csv <two-row-header GT>] [--max-docs N]` |
| Options | `--runtime-root`, `--python-executable`, `--project-config`, `--tracking-uri`, `--input` (required), `--out-dir`, `--gt-csv`, `--evaluate`, `--dataset-name`, `--dataset-version`, `--max-docs`, `--primary-config` or `--selection-artifact` (mutually exclusive), `--secondary-validator-config`, `--no-parallel`, `--repeat-index`, `--profile-registry` |
| Exit codes | `0` if the run succeeded, `1` otherwise; `--tracking-uri` or `--project-config` is required (`SystemExit`, exit `1`) |
| Changes anything? | Yes: calls the model provider, writes the run folder and MLflow runs |
| Note | Add `--evaluate --gt-csv` only with official ground truth. Set `OCR_EVAL_TICKET`, `OCR_EVAL_CASE_ROLE` and `OCR_EVAL_PROJECT_ID` before a ticket experiment (experiments guide) |

#### `run_json_confidence.py`

Script: `ocr_eval_mlflow/scripts/run/run_json_confidence.py`.

| Item | Detail |
|---|---|
| Purpose | Run primary and validator canonical bundles over documents and write confidence results (labels, match types) with optional ground-truth evaluation |
| Options | `--primary-config`, `--project-config`, `--secondary-validator-config`, `--input` (required), `--max-docs`, `--out-dir`, `--dataset-name`, `--dataset-version`, `--evaluate`, `--gt-csv`, `--repeat-index` (default 1), `--parent-run-id`, `--parallel`, `--request-timeout-s` (default 120), `--max-retries` (default 3), `--dry-run`, `--mlflow`, `--mlflow-tracking-uri` |
| Rules | A real run requires `--mlflow` (`parser.error`, exit `2`: "required for systematic execution"). `--evaluate` requires `--gt-csv` |
| Dry run | `--dry-run` writes `dry_run.json` in the output folder and exits `0`. It lists the primary config, form name, profile id, **the validator model**, the lane B profile, the document names, the evaluate flag and the tracking URI. It calls no model. Use it to check which validator model a candidate bundle will use, before you pay for a run |
| Exit codes | `0` success; an exception ends the run with a failed tracked run and exit `1` |
| Changes anything? | Dry run: writes one file. Real run: calls the model provider; writes the output folder and MLflow artifacts |

#### `repeat_condition.py`

Script: `ocr_eval_mlflow/scripts/run/repeat_condition.py`.

| Item | Detail |
|---|---|
| Purpose | Run the same condition several times (repeat 1, 2, 3 ...) with one `run_key`, write a repeat manifest, and optionally aggregate into a condition summary |
| Options | `--project-config`, `--primary-config` (one of the two is required), `--input` (required), `--output-base-dir`, `--dataset-name`, `--dataset-version`, `--gt-csv`, `--evaluate`, `--repeat-count` (default 3), `--skip-repeats` (comma-separated indexes of repeats that already exist and are reused), `--max-docs`, `--parallel`, `--dry-run`, `--mlflow`, `--mlflow-tracking-uri`, `--aggregate` |
| Rules | A real run requires `--mlflow`. `--aggregate` requires `--mlflow` (and is ignored with `--dry-run`). `--dry-run` plans the repeats (status `planned`) and writes the manifest only |
| Output | Prints the repeat manifest as JSON; each repeat has a status (`finished`, `skipped_existing`, `failed`, `planned`). Writes `repeat_manifest.json` (and `condition_summary.json` with `--aggregate`) |
| Exit codes | `0` when no repeat failed and, with `--aggregate`, the summary is `eligible`. `1` when a repeat failed or the aggregate status is not `eligible` (this includes `provisional`). A usage error is `2` |
| Changes anything? | Dry run: writes the manifest. Otherwise provider calls, run folders, MLflow runs, and with `--aggregate` the summary run of section C |

#### `run_smoke_matrix.py` (options relevant to confidence)

Script: `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py`, a wrapper of `ocr_eval_mlflow.experiments.matrix`. It is the four-form, multi-lane smoke matrix (the experiments guide documents five documents per form; the default of `--documents-per-form` was not checked), not only a confidence tool, but its lanes produce confidence rows.

| Option | Meaning |
|---|---|
| `--lane {all,ocr_eval_local,ocr_aws_local,ocr_aws_dev,ocr_aws_uat}` | Which lanes run; `all` cannot be combined with another lane |
| `--environment {all,local,dev,uat}` | Keep only the lanes of an environment |
| `--forms`, `--documents-per-form`, `--all-documents`, `--input-root` (required) | Which forms and documents |
| `--document-concurrency` (default 1) | Concurrency above one is load evidence, not a baseline (experiments guide) |
| `--parallel` or `--no-parallel`, `--request-timeout-s`, `--max-retries` | The execution contract; it is stored in the plan metadata, so latency stays comparable only with an identical contract |
| `--confirm-uat` | Required to execute the `ocr_aws_uat` lane. Without it (and without `--dry-run`) the command stops with "UAT execution requires --confirm-uat" |
| `--dry-run` | Writes `matrix_plan.json` and exits `0` |
| `--official-snapshot`, `--cadence`, `--snapshot-id`, `--snapshot-date`, `--snapshot-sequence`, `--official-root` | Write a governed weekly or monthly snapshot |
| `--bu-cases {auto,off}` | `auto`: after the run, also run the newest snapshot of the BU-reported cases of each form and score only the fields BU confirmed (never with `--official-snapshot`) |
| `--ground-truth-map`, `--dataset-version`, `--mlflow-tracking-uri`, `--project-config` | Ground truth, dataset and tracking |

Exit codes: `0` when no lane outcome failed; `1` when at least one outcome is `FAILED`, or when a plan is invalid (message from `SystemExit`). Changes anything: a dry run writes the plan; a real run calls the endpoints and writes the output folder and MLflow runs. UAT is only ever run after explicit confirmation.

#### `run_factor_matrix.py`

Script: `ocr_eval_mlflow/scripts/run/run_factor_matrix.py`.

| Item | Detail |
|---|---|
| Purpose | Run controlled same-environment factor conditions, for example a changed primary, a changed validator, or both |
| Options | `--spec <spec.json>` (required); `--condition {old_old,new_primary,new_validator,new_pair}`; `--out-dir`; `--dry-run`; `--execute`; `--run-baseline` (execute the `old_old` baseline instead of reusing a published snapshot) |
| Rules | Choose exactly one of `--dry-run` and `--execute`, otherwise the command stops with "choose exactly one of --dry-run or --execute" |
| Changes anything? | Dry run: plans only. Execute: provider calls, run folders, MLflow runs. Run conditions sequentially, with the execution mode of the baseline (experiments guide) |

### C. Metrics and aggregation

#### `aggregate_condition.py`

Script: `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`. Implements the condition-summary gates of [[Appendix E: Threshold and Gate Rules]].

| Item | Detail |
|---|---|
| Purpose | Collect the active confidence runs of one `run_key` (one per repeat index), pool the counts, evaluate the absolute gates, and write one condition summary |
| Command | `PYTHONPATH=src .venv/bin/python scripts/mlflow/aggregate_condition.py --experiment-name <experiment> --run-key <run_key> [--output <file>]` |
| Options | `--tracking-uri`; `--experiment-name` (required); `--run-key` (required); `--output` (default: `condition_summary.json` under the cache folder `conditions/`); `--required-repeats` 3; `--min-mean-canonical-accuracy` 0.90; `--min-canonical-accuracy` 0.87; `--max-canonical-range` 0.03; `--min-high-precision` 0.96; `--max-escaped-high-wrong` 0.04; `--min-low-error-recall` 0.20; `--max-latency-mean-s` 8.68; `--max-retry-total-mean` 0.0; `--max-missing-validator-output` 0; `--min-confidence-coverage` 1.0 (every default is overridable) |
| Output | A JSON with the summary run id, the summary path, the run key, `promotion_status` and every gate with its value and limit. The summary lists `block_reasons` |
| Status | `blocked` if any repeat failed or a gate failed; `provisional` if fewer repeats than required finished and nothing failed; `eligible` if every gate passed |
| Exit codes | `0` only for `eligible`. `1` for `blocked` and for `provisional`. An unknown experiment or no matching runs raises (exit `1`). The demo uses `3` for provisional; production does not |
| Changes anything? | Yes. It writes the summary file and creates (or reuses, by summary fingerprint) an MLflow run of type `condition_summary`, sets its tags and logs the summary as an artifact. It never changes the repeat runs |
| Gotcha | Counts are pooled across repeats, then divided; the mean of three rates is not what the gate uses. The defaults are tool defaults: the repository does not record why those numbers were chosen |

#### `summarize_current_confidence.py`

Script: `ocr_eval_mlflow/scripts/report/summarize_current_confidence.py`.

| Item | Detail |
|---|---|
| Purpose | Summarize confidence runs (one per supported form) from MLflow artifacts, without raw values |
| Options | `--run-id FORM=RUN_ID` (repeat once per form, at least one, unique forms); `--tracking-uri`; `--output-json` (required); `--output-csv` (required) |
| Output | A JSON and a CSV with totals and one record per condition (rows, coverage, validator measured and missing, document errors, queued BU rows, canonical accuracy). A stated limitation: one repeat per condition, so variance and the three-repeat gates do not apply |
| Exit codes | `0`; a bad `--run-id` raises (exit `1`) |
| Changes anything? | Reads MLflow; writes the two output files |

#### `run_variance.py`

Script: `ocr_eval_mlflow/scripts/run/run_variance.py`.

| Item | Detail |
|---|---|
| Purpose | Compare repeated run outputs cell by cell: which fields and documents change between repeats |
| Options | `--run-json <file>` (repeat, required); `--field <name>` (repeat, optional filter); `--output-dir`; `--project-config` |
| Output | `variance_report.json`, `variance_summary.json`, `variance_detail.csv`, `variance_field_summary.csv`, `variance_document_summary.csv` |
| Exit codes | `0` |
| Changes anything? | Writes the five files |

#### `generate_bu_review_csv.py`

Script: `ocr_eval_mlflow/scripts/report/generate_bu_review_csv.py`.

| Item | Detail |
|---|---|
| Purpose | Generate a privacy-preserving BU confidence review queue from a confidence run's results |
| Options | `--confidence-results <file>` (required); `--gt-csv`; `--evaluation-manifest`; `--evaluation-policy`; `--exclude-field <name>` (repeat); `--out-dir` (required) |
| Output | `review_queue.csv` and `review_manifest.json` in `--out-dir` |
| Exit codes | `0` |
| Changes anything? | Writes the two files |

### D. Configuration and validator model checks

A validator is configuration, not code (page 3). Three questions need three tools: which model will the bundle use, which configuration is deployed, and what did a real job do.

#### `config_snapshot.py`

Script: `ocr_eval_projects/scripts/bugfix/config_snapshot.py`.

| Item | Detail |
|---|---|
| Purpose | Back up the deployed pipeline configuration (the profile table and the feature-configuration table of an environment) and compare two backups by item key |
| Commands | `config_snapshot.py [--project <id>] backup --env {dev,uat,prod} --ticket <TICKET> --filter <substring> [--label before]` and `config_snapshot.py diff <left-dir> <right-dir>` |
| `backup` | Scans both tables with the SSO profile of the project's `bugfix_profile.json`, keeps the items whose JSON contains `--filter` (for example a profile id), and writes one JSON file per table into the case evidence folder `config_<label>_<env>_<timestamp>`. Prints the number of matching items per table |
| `diff` | Compares two backup folders by item key and prints the added, removed and changed keys as JSON, never the values |
| Exit codes | `backup`: `0`. `diff`: `0` if nothing differs, `1` if anything differs |
| Changes anything? | Read-only on AWS (scan). Writes local evidence files in the case folder (git-ignored). Use it for before and after a push: backup, push, backup again, diff |
| Use for validators | The confidence feature configuration holds the validator model and its reasoning effort. A backup filtered on the profile id shows what is deployed. A deployed item overrides the bundled profile (page 7, rule 6) |

#### `trace_job.py`

Script: `ocr_eval_projects/scripts/bugfix/trace_job.py`.

| Item | Detail |
|---|---|
| Purpose | Read the log trace of one job and summarise the key markers, among them the validation-complete line with the HIGH, LOW and total counts of the job |
| Command | `trace_job.py [--project <id>] --env {dev,uat,prod} --job <job-id> --ticket <TICKET> [--days 30] [--label <name>] [--result]` |
| Output | A JSON with the number of events, the time of the first event and, per marker, a count and the first match. The raw events are written into the case evidence folder (git-ignored); only marker counts are printed |
| `--result` | Also saves the full stored result of the job (fields and confidence results) into `/tmp/<TICKET>_scratch/`, outside git. This file holds document values: delete it when done |
| Exit codes | `0` events found; `2` no events found (the message suggests another environment; DEV logs expire) |
| Changes anything? | Read-only on AWS; writes evidence files locally |

#### `ekyc_model_check.py`

Script: `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`.

| Item | Detail |
|---|---|
| Purpose | Find out which model the PH eKYC service really used in a time window, from `primary_model` log events and configuration loads. A deployed configuration version proves nothing, because the service caches the configuration per warm container |
| Options | `--env {dev,uat}`; `--expected-model <name>` (required); `--since-minutes N` or `--start-ms` and `--end-ms` (one of the two forms is required); `--ticket <TICKET>` and `--label` (write an evidence JSON into the case folder) |
| Verdicts | `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL`, `NO_EVENTS` |
| Exit codes | `0` only for `MODEL_CONFIRMED`, otherwise `2`; an unreadable log (for example an expired SSO session) stops with `[BLOCKED]` |
| Changes anything? | Read-only; with `--ticket` it writes an evidence file |
| Scope | It reads the **primary** model events of one project. No equivalent check for the validator model was found in the workspace scripts (unverified beyond a search of `ocr_eval_projects`); for the validator use the dry-run file, the config snapshot and the real job's log |

#### `appconfig_snapshot.py` and `materialize_current_confidence.py`

| Script | Detail |
|---|---|
| `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | Read-only for DEV: backs up the hosted configuration version the PH eKYC service reads, with its sha256 and the model and reasoning-effort fields, into the case folder. Options: `--env {dev}`, `--ticket`, `--label` (both required), `--version` (default: the deployed one) |
| `ocr_eval_mlflow/scripts/util/materialize_current_confidence.py` | Turns one current service confidence setup into complete v2 bundles. Options (all paths): `--aws-profile <service profile JSON>` (this is a file, not an SSO profile), `--extraction-feature`, `--confidence-feature`, `--evaluation-template` (all required), `--output-dir`, `--secondary-profile`. Prints a JSON; exit `0`; writes the bundles |

### What this page could not verify

- No production command that writes or reads AWS was executed. Their flows were read in the source and their `--help` output was read; the outputs described are what the code writes.
- `docs/guide/uat-confidence.md` shows `capture_snapshot.py` without the `PYTHONPATH` setting; running its `--help` without it failed on the import of `ocr_eval_mlflow`. Whether a shell setting hides this in daily use was not checked.
- The default gate values of `aggregate_condition.py` are verified as defaults. Their rationale is not recorded in the repository.

---

## Demo commands

Run from the `confidence_economics_demo/` folder, with `python3` (tested on 3.12). The demo is synthetic and deterministic: fixed seeds, no dates, no network, nothing written except by `generate_data.py` and `capture_expected.py` (below). Every command and option listed here was run, and the `--help` output was read.

**Exit codes of the demo.**

| Code | Meaning | Printed by |
|---|---|---|
| `0` | OK, PASS, eligible | all subcommands; `ab` PASS; `gate` eligible |
| `1` | FAIL or blocked | `ab` FAIL; `gate` blocked |
| `2` | Bad usage: an unknown scenario or choice (argparse usage message), a missing file (`error: [Errno 2] ...`), `--repeats` below 1 (`error: --repeats must be at least 1`), or a missing subcommand | all |
| `3` | INCONCLUSIVE or provisional | `ab` INCONCLUSIVE; `gate` with fewer than 3 repeats |

Production differs for `provisional`: `aggregate_condition.py` exits `1` (section C). Common options (not on every subcommand): `--scenario <name>` (default `baseline`), `--comparator {service,experiment}` (override the scenario's default), `--docs N` (documents per repeat, default 60), `--csv` (print CSV instead of tables). Scenario names: `baseline`, `stronger_validator`, `stricter_comparator`, `normalisation_fix`, `shared_bias`, `truncated_validator`, `region_miss`.

### `tools/run_demo.py scenarios`

Lists the seven scenarios with their default comparator and a one-line description. No options. Exit `0`.

### `tools/run_demo.py compare`

| Item | Detail |
|---|---|
| Purpose | Show how the comparator tiers decide on 15 synthetic reading pairs, in both modes |
| Options | `--pairs <csv>` (default `data/compare_pairs.csv`; columns `label`, `field`, `primary`, `validator`); `--csv` |
| Output | A table with the service label and match type, the fuzzy score, and the experiment label; then the count of fuzzy rows and a rule line (the rule lines are omitted with `--csv`) |
| Exit codes | `0`; `2` for a missing pairs file |

### `tools/run_demo.py metrics`

| Item | Detail |
|---|---|
| Purpose | The confidence metrics of one scenario and seed, overall and per field, with every numerator and denominator |
| Options | `--scenario`; `--comparator`; `--docs`; `--csv`; `--seed N` (noise seed of the repeat, default 1); `--cells-csv <file>` (score a cells CSV instead of generating cells; the comparator defaults to `service`, `--scenario` is ignored); `--counts HIGH_OK HIGH_WRONG LOW_OK LOW_WRONG` (compute the metrics from four outcome counts); `--worked-example` (the same as `--counts 82 3 10 5`) |
| Output | Overall table (HIGH coverage, LOW rate, HIGH precision, escaped HIGH-wrong over all rows and over HIGH rows, LOW error recall, LOW false positive rate, review rows per caught error); the four outcomes; accuracy; match types; blank-cell coverage; data quality (documents with no validator output); a per-field table with a star on denominators below 30. Undefined rates print `n/a` |
| Exit codes | `0`; `2` for a missing cells file or a bad option |
| Note | `--counts` prints the header "Worked example from the counts" for any counts. The demo rejects negative counts, all-zero counts and `--docs` below 1 with exit code 2 |

### `tools/run_demo.py economics`

| Item | Detail |
|---|---|
| Purpose | Review workload and risk with ILLUSTRATIVE parameters from `economics_params.json`; break-even cost of a wrong value (`c*`) and break-even minutes per cell (`m*`); sensitivity tables |
| Options | `--source {scenario,worked-example}` (default `scenario`: rates measured on synthetic data, A = service comparator, B = experiment comparator, on the same cells; `worked-example`: the invented rates of page 5, with options A, B and C); `--scenario`; `--repeats N` (default 3, counts pooled); `--docs`; `--csv`. `--comparator` is accepted but not used here: both comparators always run |
| Output | The notice and the parameter table; the rates; the quantity table with feasibility against the reviewers available; `c*` and `m*`; a note on capacity; two sensitivity tables |
| Exit codes | `0`; `2` for `--repeats` below 1 |
| Change the parameters | Copy the demo folder and edit `economics_params.json` in the copy (Exercise 2 in [[Appendix F: Demo Repo Exercise]]); the command has no option for the parameters |

### `tools/run_demo.py gate`

| Item | Detail |
|---|---|
| Purpose | Apply `gates.json` to a scenario: the condition gates (verified defaults of the condition-summary tool) and the ILLUSTRATIVE business thresholds |
| Options | `--scenario`; `--comparator`; `--docs`; `--csv`; `--repeats N` (default 3; fewer is provisional) |
| Output | The condition gate table (value, limit, status `PASS`, `FAIL` or `SKIP`, rule) and the condition status (`eligible`, `provisional`, `blocked`); the business thresholds table (form-wide LOW rate, form-wide escaped HIGH-wrong, worst field LOW rate) and the business view |
| Exit codes | `0` eligible; `1` blocked; `3` provisional. The business view does not change the exit code |

### `tools/run_demo.py ab`

| Item | Detail |
|---|---|
| Purpose | Seeded repeats of a baseline and a candidate scenario on the same documents; noise band; candidate gates; verdict |
| Options | `--candidate <scenario>` (required; use `baseline` for an A/A check); `--baseline <scenario>` (default `baseline`); `--target {low_rate,escaped_high_wrong,high_precision,low_false_positive_rate,accuracy}` (the metric the change should improve, default `low_rate`); `--repeats N` (default 3; 1 is a first pass); `--comparator` (forces one comparator on both sides); `--docs`; `--csv` |
| Seeds | Baseline repeats use seeds 101, 102, ...; candidate repeats use 201, 202, ... |
| Rules | The noise band is the minimum to maximum over baseline repeats. The target is `improved` only if the whole candidate band lies beyond the whole baseline band. Gates compare the pooled candidate with the worst baseline run; a violation within the baseline spread is `WITHIN_NOISE`. Fewer than 3 repeats can never be PASS or FAIL |
| Verdicts and exit codes | `PASS` `0`; `FAIL` `1`; `INCONCLUSIVE` `3` |
| Warning line | A different comparator on the two sides (for example `stricter_comparator`) prints a warning that it is a trade-off experiment, not a like-for-like run |
| Note | More repeats widen the min-to-max band: `ab --candidate normalisation_fix --repeats 6` stays INCONCLUSIVE (see Exercise 5) |

### `tools/run_demo.py traps`

| Item | Detail |
|---|---|
| Purpose | The two denominator traps: form-wide dilution (arithmetic plus the `region_miss` scenario) and tiny n (per-layout counts with a Wilson interval) |
| Options | `--seed N` (default 1); `--docs N` (default 60). No `--scenario` and no `--csv` |
| Exit codes | `0` |

### Helpers

| Command | Purpose | Options | Exit codes | Changes anything? |
|---|---|---|---|---|
| `python3 tools/generate_data.py` | Write `data/baseline_cells.csv` (480 rows: `doc`, `layout`, `field`, `primary`, `validator`, `truth`) and `data/compare_pairs.csv` | `--check` (write nothing; exit `1` if a file differs; prints `PASS: data/ is up to date`) | `0` ok; `1` out of date | Without `--check` it rewrites the two files in `data/`. Run it only after an intentional change of the generator |
| `python3 tools/capture_expected.py` | Run the 24 documented commands and rewrite `EXPECTED_OUTPUT.md` | `--check` (prints `PASS` or `FAIL: EXPECTED_OUTPUT.md is out of date; run capture_expected.py`) | `0` current or written; `1` out of date | Without `--check` it rewrites `EXPECTED_OUTPUT.md`. This is the only tool that writes the expected output |

### The tests

```
python3 -m unittest discover -s tests -v
```

112 tests, about 6 seconds, exit `0` when all pass (run on Python 3.12.4). The tests include a check that `EXPECTED_OUTPUT.md` and `data/` are current, so the output shown in [[9. Live Demo: The Confidence Economics Demo Repo]] is checked mechanically. Set `PYTHONDONTWRITEBYTECODE=1` to avoid leaving `__pycache__` folders in the demo.

---

Related: [[7. Changing Confidence Safely]] | [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Appendix E: Threshold and Gate Rules]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Metric Dictionary

# Appendix D: Metric Dictionary

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Threshold and Gate Rules]]

> AI reader note: this is the single list of confidence, coverage, presence and quality metrics used on pages 3 to 8, with the definition, the numerator and denominator, the source function or file, when to use the metric and the trap that goes with it. Every key and formula was read in the source on 2026-11-27. Quote the denominator whenever you quote a rate. A metric marked "reported" is emitted by repository code. A metric marked "by hand" or "derived" is not emitted by the repository: it is arithmetic on reported counts, and you must say so when you quote it. Do not invent metric names. If this page and the source disagree, the source wins and the disagreement is a documentation bug. For thresholds and gates that use these metrics, go to [[Appendix E: Threshold and Gate Rules]]; for the arithmetic worked on one small example, go to [[4. The Four Outcomes and the Metrics That Describe Them]].

---

## How to read this page

| Column | Meaning |
|---|---|
| Metric | The key stored on a run (for example `confidence.high_precision`), or a plain name for a derived ratio |
| Definition | What the number says, in one sentence |
| Numerator / denominator | The two counts. A rate without its denominator is incomplete |
| Source | The file and function that produce it. Paths are relative to the workspace root; the service comparator lives in the separate service repository |
| Status | `reported` (emitted by repository code), `derived` (computed by hand from reported counts), `demo` (printed only by the demo of this package) |
| Trap | The usual misreading |

Four words used throughout:

| Word | Meaning here |
|---|---|
| Confidence row | One field of one document that has a HIGH or LOW label and a ground-truth value. Only documents with a unique ground-truth row become confidence rows |
| Correct | The primary value equals the ground truth under the evaluation policy (`canonical_match`: exact, or equal after the canonical rules). The normalised tier of the service comparator is not part of correctness (see the trap in section 2) |
| Escaped HIGH-wrong | A confidence row that is HIGH and not correct |
| Undefined | The denominator is zero. The code returns `0.0` for most rates; the paired analysis returns nothing (`None`). Treat both as "not defined", never as a real zero |

The experiment-side metrics are computed in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` and written to `tracking/metrics.json` of a run by `ocr_eval_mlflow/scripts/run/run_json_confidence.py`. The shipped catalogue of metric names and denominators is `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/contracts.py` (`iter_metric_definitions`).

## 1. The four outcome counts

All four come from `evaluate_confidence_rows` in `evaluation/metrics.py`. They are the base of everything in sections 2 and 13.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `count.high_correct` | HIGH rows whose primary value is correct (automation worked) | A count; its population is the HIGH rows | reported | Do not read it as "accuracy" of the form: it excludes every LOW row |
| `count.high_wrong` | HIGH rows whose primary value is wrong: the escaped HIGH-wrong cells | A count; its rate over all rows is `confidence.escaped_high_wrong` | reported | The count says that the row is wrong and HIGH. It does not say who was at fault: a shared reader mistake, a wrong ground truth, or the normalised tier (section 2) |
| `count.low_correct` | LOW rows whose primary value is correct (false alarms) | A count; its share of LOW is `confidence.low_false_positive_rate` | reported | A false alarm costs reviewer time only; it is not an error |
| `count.low_wrong` | LOW rows whose primary value is wrong (errors caught) | A count; its share of all wrong rows is `confidence.low_error_recall` | reported | A caught error is the benefit of the review path, not waste |
| `count.low_total` | All LOW rows | `low_correct + low_wrong` | reported | |
| `count.total_wrong` | All wrong rows | `high_wrong + low_wrong` | reported | Includes primary errors in rows where the primary was empty |
| `confidence.rows` | Number of confidence rows used for the rates | The population of every rate in sections 2 and 3 | reported | Smaller than the number of fields extracted when documents have no ground truth (section 7) |

The identity to check on every report: `high_correct + high_wrong + low_correct + low_wrong = confidence.rows`.

## 2. Confidence routing rates

Source for all rows of this section: `evaluate_confidence_rows` in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py`. Denominators match the catalogue in `tracking/contracts.py`.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `confidence.high_coverage` | Share of rows that go straight through | HIGH rows / all confidence rows | You quote the automation rate | Both-empty rows are HIGH, so a blank-heavy form shows high coverage that says nothing about reading quality (use `confidence.high_precision_non_null`) | reported |
| `confidence.low_coverage` (LOW rate) | Share of rows that go to a reviewer | LOW rows / all confidence rows | You size the review queue | A form-wide LOW rate hides a field that is LOW on every document. Report per form-field pair, with the LOW count (rule in `docs/guide/metrics-and-privacy.md`) | reported |
| `confidence.high_precision` | Can the straight-through path be trusted | Correct HIGH rows / HIGH rows | You judge the quality of automation | With no HIGH rows the code returns `0.0`: not defined. A high precision on few HIGH rows is weak evidence | reported |
| `confidence.escaped_high_wrong` | Silent errors as a share of everything output | Wrong HIGH rows / all confidence rows | You price the silent-error risk (page 5 multiplies it by N) | Over all rows, not over HIGH rows. Over HIGH rows it is `1 - high_precision`. Name the denominator in every sentence | reported |
| `confidence.low_error_recall` | Of all wrong rows, how many the review path catches | Wrong LOW rows / all wrong rows | You ask "what did the signal see" | With no wrong rows the code returns `0.0`: not defined. It cannot see an error both readers share, so a recall of about three fifths is a property of the design, not of the tuning | reported |
| `confidence.low_false_positive_rate` | Share of the review queue that was needless | Correct LOW rows / LOW rows | You ask how much of the queue is waste (false-alarm share) | It is not a rate over all correct cells. It is a rate over LOW rows only. The key is emitted by the function but is not listed in the catalogue of `contracts.py` (observed on 2026-11-27) | reported |
| `confidence.high_precision_non_null` | HIGH precision on rows where the primary value is non-empty | Correct non-empty HIGH rows / non-empty HIGH rows | A form has many blank fields | Hides the blank rows on purpose: read next to `high_null_correctness` | reported |
| `confidence.high_null_correctness` | How often HIGH with an empty primary value is right | Correct empty HIGH rows / empty HIGH rows | You suspect missed values (an empty cell that should have a value) | A wrong empty HIGH cell is a missed value that both readers missed | reported |

Two identities help you to sanity-check a report: `escaped_high_wrong = (1 - high_precision) x high_coverage`, and `low_coverage = 1 - high_coverage`. Both hold exactly because every row is HIGH or LOW.

Trap that deserves its own paragraph: the service decides HIGH with three tiers (exact, canonical, normalised), while correctness against ground truth (`canonical_match` in `evaluation/policies.py`, class `DefaultEvaluationPolicyPlugin`) keeps the normalised comparison as a separate diagnostic (`normalized_match`). A pair that agrees only after the normalised tier (case, listed punctuation, whitespace) is HIGH in the service, and counts as wrong against ground truth if it differs from the truth by more than the canonical rules remove. That pair is an escaped HIGH-wrong cell. The experiment-side scorer has no normalised tier, so the effect does not occur there. The project knowledge file states the opposite policy in one sentence (all three match types count as agree and correct); the code, read on 2026-11-27, does what this page says. Treat that as a documentation discrepancy and keep both comparators named in every comparison.

## 3. Exact-only variants (diagnostics)

Same function, same denominators; the correctness test is exact equality instead of the canonical rules. Use them to see how much of a difference is formatting.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `confidence.exact_high_precision` | Exact-correct HIGH rows / HIGH rows | as named | reported | Lower than canonical precision by design. Never the decision metric |
| `confidence.exact_escaped_high_wrong` | Exact-wrong HIGH rows / all confidence rows | as named | reported | Counts formatting differences as errors |
| `confidence.exact_low_error_recall` | Exact-wrong LOW rows / all exact-wrong rows | as named | reported | Inflated by formatting-only LOW rows |

Rule from `docs/guide/metrics-and-privacy.md`: canonical decides; never call a field wrong from an exact mismatch alone. The lessons file records a bug pattern of exactly that kind (filtering wrong rows on exact mismatch only).

## 4. Coverage and presence (does a value exist)

These describe whether a value is present, not whether it is right. Source: `aggregate_documents` in `evaluation/metrics.py`. They are computed on the primary reading of the evaluated documents.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `coverage.non_null_prediction` | Share of cells where the primary reading is non-empty | Non-empty predictions / evaluated fields | You look for missing output | Says nothing about correctness | reported |
| `coverage.gt_non_null` | Share of cells where ground truth has a value | Non-empty ground-truth cells / evaluated fields | You describe how blank the form is | A very blank form flatters coverage and precision | reported |
| `coverage.missing_prediction` | Values the reader missed | Cells with ground-truth value and empty prediction / non-empty ground-truth cells | A target field is read as empty | Do not confuse with "LOW": a missed value shared by both readers is HIGH | reported |
| `coverage.hallucinated_non_null` | Values the reader invented on blank cells | Cells with a prediction where ground truth is blank / blank ground-truth cells | Blank false positives (a gate in the candidate list) | The business treats an invented value as worse than an honest blank | reported |
| `coverage.empty_document` | Documents with nothing extracted | Documents with no non-empty predicted value / evaluated documents | You suspect a failed read | Not a per-field metric | reported |
| `presence.precision` | Of the non-empty predictions, how many sit on a cell that has a value | Presence true positives / (true positives + false positives) | Blank discipline | A non-empty prediction can still be the wrong value: presence is not correctness | reported |
| `presence.recall` | Of the cells that have a value, how many were filled | Presence true positives / (true positives + false negatives) | Missing values | Same | reported |
| `presence.f1` | Harmonic mean of the two | 2 x precision x recall / (precision + recall) | One-line summary | Derived inside the function; hides which side is weak | reported |

Validator versions exist for the same family (`coverage.validator_non_null_prediction`, `coverage.validator_missing_prediction`, `coverage.validator_hallucinated_non_null`, `presence.validator_precision`, `presence.validator_recall`, `presence.validator_f1`); the denominators are the validator-evaluated fields (catalogue in `tracking/contracts.py`). Use them for the validator-blank problem (page 6, cause 5).

## 5. Quality (correctness)

Source: `aggregate_documents` in `evaluation/metrics.py`; for the validator, `run_json_confidence.py` evaluates the validator readings with the same function.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `quality.canonical_micro` | Primary canonical accuracy over all fields | Canonical matches / evaluated fields | The decision metric for primary quality | Not a confidence metric: it does not change when only the validator changes (Case W) | reported |
| `quality.primary_canonical_micro` | Same, named for the primary reader | Canonical matches of the primary / evaluated fields | Two-reader reports (2x2 model reports) | `run_json_confidence.py` stores the primary aggregate under `quality.canonical_micro` and the validator aggregate under `quality.validator_canonical_micro`. The key `quality.primary_canonical_micro` is the catalogue name (`tracking/contracts.py`); `tracking/smoke_report.py` writes it and `evaluation/endpoint_parity.py` reads it. Check which key a given run holds before you compare | reported |
| `quality.validator_canonical_micro` | The validator's canonical accuracy against ground truth | Canonical matches of the validator / validator-measured fields | You choose or screen a validator | The denominator is the measured fields: a validator that returned nothing for a document is not "wrong" here, it is missing (section 7) | reported |
| `quality.validator_exact_micro` | Validator exact accuracy | Exact matches / validator-measured fields | Diagnostic | | reported |
| `quality.exact_micro`, `quality.normalized_micro`, `quality.fuzzy_micro` | Exact, normalised and fuzzy-threshold accuracy | Matches / evaluated fields | Diagnostics only | Never call a field wrong from exact mismatch alone | reported |
| `quality.canonical_macro`, `quality.exact_macro` | Mean of per-document accuracy | Documents | You want every document to weigh the same | Differs from micro when documents have different field counts | reported |
| `quality.avg_fuzzy_score` | Mean fuzzy score, 0 to 100 | Evaluated fields | Spotting near misses | A mean hides the shape: a few far misses and many exact hits average high | reported |
| `quality.exact_micro_ci_lower`, `quality.exact_micro_ci_upper` | Wilson 95 percent interval for exact micro accuracy | Exact matches and evaluated fields | A small sample | Exists for exact micro accuracy only. There is no interval in the repository for the confidence rates; for a rate on few rows, show the count and say "directional" | reported |
| `quality.exact_doc_std` | Population standard deviation of per-document exact accuracy | Documents | Spread across documents | Not a measure of run-to-run noise | reported |

Sample-size reading, from the metrics guide: with 12 marked documents one document is about 8 points. Five documents per form is directional.

## 6. Which population: evaluated rows or all rows

`run_json_confidence.py` writes two populations, and a report can quote either. This is the most common source of two people quoting different "confidence" numbers for the same run.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `confidence.high_coverage`, `confidence.low_coverage` | HIGH and LOW share over the rows that have ground truth when a ground-truth file was supplied (the function result overwrites the run script's first value), otherwise over all rows | As in section 2 | reported | The population changes with the ground truth you pass |
| `confidence.all_rows` | All confidence rows of all processed documents | Count | reported | Includes documents with no ground truth |
| `confidence.all_high_coverage`, `confidence.all_low_coverage` | HIGH and LOW share over all rows of all documents, with or without ground truth | HIGH or LOW rows / `confidence.all_rows` | reported | Use these for "what does the reviewer queue look like"; use section 2 for "how good is the routing" |
| `count.confidence_rows`, `count.high_total`, `count.low_total` | The counts behind the evaluated rates | Counts | reported | |
| `count.confidence_rows_all_documents`, `count.high_total_all_documents`, `count.low_total_all_documents` | The counts behind the all-rows rates | Counts | reported | |
| `count.evaluation_missing_documents` | Documents with no unique ground-truth row; not scored | Count | reported | Missing ground truth is "unavailable", never zero. Unscored documents still count for completion and latency |

The report script `ocr_eval_mlflow/scripts/report/summarize_current_confidence.py` names the two populations `all_*` and `evaluated_*`, and adds `confidence_row_coverage_pct` (confidence rows over fields evaluated) and `evaluation_status` (`full`, `partial` or `unavailable`). Quote the status next to any number.

## 7. Data quality of the confidence step

A LOW or HIGH label that is missing is not HIGH and not LOW. Count it.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `count.validator_measured` | Fields for which the validator reading was evaluated against ground truth | Count (the `fields_evaluated` of the validator aggregate) | reported | |
| `count.validator_missing` | Confidence rows with no measured validator reading | `confidence_rows - validator_measured`, floored at zero | reported | A document where the validator returned nothing makes every non-empty primary value LOW (Case Y). Gate at zero |
| `validator_coverage_pct` | Validator-measured fields over evaluated fields | Percent | reported (report layer) | Read next to `count.validator_missing` |
| `confidence.coverage.mean` | Confidence coverage of a condition: how many evaluated fields received a label | Confidence rows / fields evaluated, pooled over repeats | reported (condition summary) | Below 1.0 means some fields have no label: not HIGH, not LOW |
| `confidence.validator_output_coverage.mean` | Share of confidence rows whose validator output exists | (Rows minus missing) / rows, pooled | reported (condition summary) | |
| UAT data-quality rows (`data_quality.csv`) | Per-record issues such as `missing_confidence_results`, `empty_confidence_results`, `missing_doc_type`, `missing_confidence`, `unexpected_confidence`, `invalid_fuzzy_score`, `missing_completed_at`, `out_of_range` | Counts per issue | reported | Track them per snapshot: low confidence coverage is its own finding, and missing rows are never HIGH |

Source for UAT rows: `ocr_eval_mlflow/scripts/uat/analyze_uat_confidence.py` (issue names read in the source). Source for the condition rows: `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`.

## 8. Condition summary (three repeats, pooled)

Source: `build_condition_summary` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`, called by `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`. Counts are pooled across the finished repeats, then divided. It is not a mean of per-repeat rates.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `quality.canonical_micro.mean` | Pooled canonical accuracy | Sum of canonical-correct / sum of fields evaluated | reported | A pooled rate weights big runs more |
| `quality.canonical_micro.minimum`, `.range`, `.stddev` | Worst repeat, max minus min, population standard deviation of the per-repeat accuracies | Per-repeat canonical accuracy | reported | The range is the first estimate of noise; three repeats are a small sample |
| `confidence.high_coverage.mean` | Pooled HIGH share | Sum of HIGH rows / sum of confidence rows | reported | |
| `confidence.high_precision.mean` | Pooled HIGH precision | (HIGH rows minus HIGH-wrong) / HIGH rows, summed over repeats | reported | |
| `confidence.escaped_high_wrong.mean` | Pooled escaped HIGH-wrong | Sum of HIGH-wrong / sum of confidence rows | reported | Over all rows |
| `confidence.low_error_recall.mean` | Pooled LOW error recall | Sum of LOW-wrong / sum of wrong rows | reported | |
| `latency.total.mean_s`, `reliability.retry_total.mean`, `reliability.retry_total.sum` | Mean latency of the repeats; mean and sum of retries | Per-repeat values | reported | Comparable only with an identical execution contract |
| `count.high_wrong`, `count.low_wrong`, `count.total_wrong`, `count.validator_missing`, `count.fields_evaluated`, `count.canonical_correct` | Pooled counts | Counts | reported | |
| `promotion_status` | `eligible`, `provisional` or `blocked` | See [[Appendix E: Threshold and Gate Rules]] | reported | `provisional` can hide a gate that would fail: the status is decided by the number of repeats before the gates are read |

## 9. Complementarity of the two readers (paired analysis)

Source: `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` (class `OutcomeCounts`, function that builds the `confidence` block). It classifies every cell by whether the primary and the validator are each correct, and reports the confidence outcome with its own denominators. It returns `None` for an undefined rate, where `evaluate_confidence_rows` returns `0.0`.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `both_correct`, `primary_only_correct`, `validator_only_correct`, `both_wrong` | The 2x2 count of reader correctness, regardless of the label | Counts of cells | You want the "who was right" split of page 6 for all cells, not only the LOW ones | It needs ground truth for both readers | reported |
| `both_wrong_rate` | Share of cells both readers get wrong | `both_wrong` / total cells | Estimating the room for a shared mistake | Both wrong and different is LOW; both wrong and equal is HIGH. The count does not separate them | reported |
| `validator_rescue_rate` | Of the primary's errors, how many the validator reads correctly | `validator_only_correct` / primary errors | Does the second reader add information | Not the same as LOW error recall | reported |
| `primary_rescue_rate` | Of the validator's errors, how many the primary reads correctly | `primary_only_correct` / validator errors | The reverse | | reported |
| `balanced_rescue_rate` | The smaller of the two rescue rates | min of the two | A symmetric summary | Not defined when either reader has no errors | reported |
| `useful_disagreement_rate` | Share of cells where exactly one reader is right | (`primary_only_correct` + `validator_only_correct`) / total | How much the signal can possibly help | | reported |
| `shared_error_jaccard` | Overlap of the two readers' error sets | `both_wrong` / cells where at least one reader is wrong | Honest limit: how correlated the errors are | A high value means confidence cannot see most errors | reported |
| `phi_correlation` | Correlation of the two readers' correctness | Phi coefficient of the 2x2 | Same | Not defined when a margin is zero | reported |
| `confidence.escaped_high_wrong_high_rows` | Wrong HIGH rows over HIGH rows | HIGH-wrong / HIGH rows | The `1 - precision` view | The paired block reports both denominators: `escaped_high_wrong_all_rows` and `escaped_high_wrong_high_rows`. Say which | reported |
| `confidence.agreement_observed_rate` | Share of cells with an observed agreement flag | Cells with an agreement flag / scored cells | A data-quality guard for the paired data | | reported |

## 10. UAT snapshot metrics (no ground truth)

Source: `analyze_uat_confidence.py` and `build_review_queue.py` under `ocr_eval_mlflow/scripts/uat/`. These come from the confidence rows the deployed service already persists. There is no ground truth, so a LOW row is not a confirmed error (rule 6 of `docs/guide/uat-confidence.md`).

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `evaluated_count` | Rows with a valid HIGH or LOW label for a form-field pair | Count | reported | Rows with a missing or unexpected label are excluded and counted as quality issues |
| `high_count`, `low_count` | HIGH and LOW rows of the pair | Counts | reported | Show the LOW count next to the rate |
| `low_confidence_percentage` | LOW rate of the pair | LOW / (HIGH + LOW) x 100, per form-field pair | reported | Never a form-wide denominator. A rate of 100 percent on three rows is weak evidence |
| `high_confidence_percentage` | HIGH rate of the pair | HIGH / (HIGH + LOW) x 100 | reported | |
| `match_<type>_count` for exact, canonical, normalized, fuzzy, none | Count of rows by match type | Counts | reported | A pair that is mostly `fuzzy` is a near-miss pair: look for a formatting or one-character cause |
| fuzzy score summary | Distribution of fuzzy scores of the pair | Scores of rows that carry one | reported | |
| `form_statistics.csv` totals | LOW and HIGH totals per form | Weighted totals over all fields of the form | reported | Weighted form totals are not field denominators: they dilute a bad field |
| Review queue rank | Order in which form-field pairs go to a reviewer | Criticality, LOW count, LOW rate, sample size, conditional status and data quality | reported | `build_review_queue.py` includes zero-LOW pairs and keeps a separate view for metadata and constant fields |

## 11. Per-field output of the service (what the consumer sees)

These are fields of the result, not metrics, but every metric above is built on them. Source: the service comparator `app/pipeline/confidence/comparison.py` (service repository), class `FieldComparison`.

| Field | Meaning | Trap |
|---|---|---|
| Label `HIGH` or `LOW` | Decided from the match type only: exact, canonical and normalized are HIGH; fuzzy and none are LOW | A field that did not go through the confidence step has no label. Missing is never HIGH |
| `match_type` | `exact`, `canonical`, `normalized`, `fuzzy` or `none` | `normalized` is HIGH in the service and is not HIGH in the experiment-side scorer (page 3) |
| `fuzzy_score` | Token-sort ratio of the normalised texts, 0 to 100, threshold 85 in the service comparator | Only meaningful for LOW rows. It never makes a value HIGH |

## 12. Latency and reliability (the metrics behind the operational gates)

Source: `tracking/contracts.py` for the catalogue; `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py` (`summarize_timing`, nearest-rank percentiles) for the family of timing keys.

| Metric | Definition | Denominator | Trap |
|---|---|---|---|
| `latency.total.mean_s`, `latency.total.p95_s` | Mean and nearest-rank 95th percentile of end-to-end time per document | Timed documents | Comparable only with an identical execution contract (parallelism, concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort); otherwise report "not comparable" |
| `latency.primary.*`, `latency.validator.*`, `latency.secondary_validator.*`, `latency.parallel_extract.*`, `latency.confidence_compare.*` | The same family per phase (the run script writes mean, median, p90, p95, p99, max and standard deviation) | Documents timed in that phase | Screening latency with several documents in parallel on a shared proxy is rough: take the latency gate from the full arms |
| `reliability.retry_total`, `reliability.docs_with_retry` | Retry attempts; distinct documents with at least one retry | Timed documents | The condition gate default is zero retries; the candidate gate is a retry rate of at most 5 percent |
| `run.documents_processed`, `run.documents_succeeded`, `run.documents_failed` | Documents processed; completed without lane errors; with one or more lane errors | Processed documents | A failed document is not LOW; it is missing. The candidate gate is "no failed documents" |

## 13. Derived ratios (computed by hand unless the table says otherwise)

Use these for a conversation with a manager or director. They are arithmetic on the reported counts of section 1. Label them "derived" when you quote them.

| Ratio | Formula | Which counts | Reported by the repository? | Trap |
|---|---|---|---|---|
| LOW error recall | `low_wrong / total_wrong` | `count.low_wrong`, `count.total_wrong` | Yes: `confidence.low_error_recall` (run), `confidence.low_error_recall.mean` (condition, pooled) | Undefined with no wrong rows |
| LOW false positive rate (false-alarm share of the queue) | `low_correct / low_total` | `count.low_correct`, `count.low_total` | Yes in the run metrics (`confidence.low_false_positive_rate`); not in the condition summary; hand-computed from pooled counts there | It is over LOW rows, not over all correct cells |
| Caught-error share of the queue | `low_wrong / low_total` = `1 - false positive rate` | as above | No (derived) | |
| Missed-error share | `high_wrong / total_wrong` = `1 - low error recall` | `count.high_wrong`, `count.total_wrong` | No (derived) | The share of all errors that passed without review |
| Review rows per caught error | `low_total / low_wrong` | as above | No (derived) | Infinite with no caught error; with few rows it is noisy. It is the bridge from metrics to reviewer hours (page 4) |
| Escaped HIGH-wrong over HIGH rows | `high_wrong / high_total` = `1 - high_precision` | `count.high_wrong`, HIGH rows | Yes in the paired analysis (`escaped_high_wrong_high_rows`); by hand elsewhere | A different number from the all-rows rate. Name the denominator |
| Silent wrong values per 1,000 rows | `1000 x confidence.escaped_high_wrong` | The reported rate | No (derived) | Valid only for a population that looks like the sample |
| Review rows per period | `N x confidence.low_coverage` | N is your volume | No (derived) | N is the business owner's volume, not the sample's |
| Review hours | `review rows x m / 60` | m = minutes per reviewed row | No (derived); `m` is an owner decision | Page 5 and Appendix A |
| Reviewers needed | `review hours / productive hours per reviewer` | | No (derived); productive hours is an owner decision | |
| Expected wrong values left after review | `N x (low_wrong / confidence.rows) x (1 - q)` | q = share of wrong values a reviewer fixes | No (derived); `q` is an owner decision | Real reviewers fix less than all |
| Break-even cost of a wrong value | `extra review cost / wrong values avoided` | Two scenarios | No (derived) | Valid only when the alternative has more review and fewer silent errors |
| Per-field versions of any rate | The same formula on the rows of one form-field pair | Filter the rows first | Not as a shipped experiment report (unverified); the UAT snapshot gives per-pair LOW counts and rates | Always print the row count. Many pairs have too few rows to say anything |

## 14. Identities and sanity checks

Run these before you quote a report.

| Check | Should hold |
|---|---|
| Counts add up | `high_correct + high_wrong + low_correct + low_wrong = confidence.rows` |
| Coverages add up | `high_coverage + low_coverage = 1` |
| Escaped rate | `escaped_high_wrong = (1 - high_precision) x high_coverage` |
| Recall and misses | `low_error_recall + (high_wrong / total_wrong) = 1` |
| Queue split | `low_false_positive_rate + (low_wrong / low_total) = 1` |
| Population is named | Evaluated rows or all rows (section 6); one repeat or pooled repeats (section 8) |
| Comparator is named | Deployed service comparator or experiment-side scorer (page 3). Do not compare labels from one with labels from the other |
| Missing is counted | Missing validator output, missing confidence rows and documents with no ground truth are listed separately |
| Counts are shown | Every rate sits next to its numerator and denominator |

## 15. Which denominator? A one-table cheat sheet

| Question | Metric | Denominator |
|---|---|---|
| How much goes through? | HIGH coverage | All confidence rows |
| How much goes to review? | LOW rate | All confidence rows (per form-field pair for a business statement) |
| Can I trust the straight-through path? | HIGH precision | HIGH rows |
| How many silent errors per row output? | Escaped HIGH-wrong | All confidence rows |
| How many silent errors among automated rows? | `1 - HIGH precision` | HIGH rows |
| Which share of errors did review catch? | LOW error recall | All wrong rows |
| Which share of the queue was waste? | LOW false positive rate | LOW rows |
| Did the reader miss a value? | Missing prediction | Non-empty ground-truth cells |
| Did the reader invent a value? | Hallucinated non-null | Blank ground-truth cells |
| Did a value get filled where truth is blank, how often? | Presence precision (for non-empty predictions) | Non-empty predictions |

## 16. Sample-size cheat sheet

| Population | One row or document moves the rate by | Note |
|---|---|---|
| 2,611 confidence rows (Case W) | about 0.04 points | Enough to see a move of 6 points; not enough to talk about one rare field |
| 12 marked documents | about 8 points | Rule of the metrics guide |
| 30 to 50 documents, one field | about 2 to 3 points | Directional only |
| 3 rows | 33 points | "100 percent LOW on three rows" is not a finding |

Repeat noise in language-model runs is separate from sample size: measure it with at least three baseline repeats (page 7).

## Key points

1. Four counts, five rates, one rule: name the denominator. Escaped HIGH-wrong is over all rows; HIGH precision over HIGH rows; LOW error recall over all wrong rows; LOW false positive rate over LOW rows.
2. LOW error recall and the false positive rate are reported by the repository; review rows per caught error and every workload or cost figure are computed by hand.
3. Two comparators produce labels, and two populations (evaluated and all rows) produce coverage. Say which.
4. Missing is a finding, not a zero and not a HIGH: count missing validator output, missing confidence rows and documents without ground truth.
5. The repository has no interval for confidence rates. Show the counts and say "directional" on small samples.

---

Related: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[5. From Metrics to Review Workload and Risk]] | [[Appendix B: Glossary and FAQ]] | [[Appendix E: Threshold and Gate Rules]]

Back to [[Home]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Threshold and Gate Rules

# Appendix E: Threshold and Gate Rules

Navigation: Previous: [[Appendix D: Metric Dictionary]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "is this change allowed to ship", "what does this gate say" and "who decides this number". It separates three things that are often mixed up: engineering gates (rules in the repository that guard against regressions), code-default limits of two tools, and business thresholds (decisions that belong to the business owner and that the repository does not contain). The gate wording is quoted from `docs/guide/metrics-and-privacy.md` and `.github/agents/bu-bugfix.agent.md`, and the defaults were read in the tools' source on 2026-11-27. Every number that is labelled ILLUSTRATIVE is invented to show arithmetic; it is not a target and not a repository fact. Do not state that a gate "means" a business tolerance. Do not change a gate after you have seen a result. For metric definitions use [[Appendix D: Metric Dictionary]]; for the templates that record a decision use [[Appendix A: Templates]].

---

## The one-paragraph version

The repository holds gates. A gate protects against a regression relative to a baseline, or checks a finished condition against fixed engineering defaults. A gate never says "a LOW rate of X percent is acceptable": that depends on how many reviewer hours exist and what a wrong value costs, and only the business owner knows. When a gate fails, you choose another lever or the owner accepts the trade-off in writing. When a result is inconclusive, you measure more. A pass on one document, one run or one gate list is not approval.

## 1. Engineering gates versus business thresholds

| | Engineering gates | Business thresholds |
|---|---|---|
| What it protects | The pipeline against regressions and unmeasured side effects | Reviewer capacity, the cost of wrong values, the service level |
| Examples | HIGH precision not lower than the worst baseline run; HIGH coverage drop at most 2 points; p95 latency at most +25 percent | Acceptable LOW rate per field; acceptable escaped HIGH-wrong per field; minutes per reviewed row; cost of one wrong value |
| Reference point | A baseline run (relative), or a fixed default of a tool (absolute) | The owner's budget and risk appetite |
| Where it lives | `docs/guide/metrics-and-privacy.md`, the BU Bugfix agent (Phase 2), `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`, `ocr_eval_workbench/src/ocr_eval_workbench/catalog/ranking.py`, the `gates` block of a project's `bugfix_profile.json` | Nowhere in the repository. Record it in a threshold decision record ([[Appendix A: Templates]]) |
| Who sets it | The workflow owner. The numbers were chosen by the engineers; the rationale is not recorded in the repository (unverified) | The business owner, with the BU and the reviewer manager |
| What a pass means | "No regression was detected by this list" | Nothing: a business threshold is not a test |
| What a fail means | Choose another lever, or the owner accepts the trade-off in writing | The owner re-balances review capacity, cost or the target |
| May an agent or engineer change it alone | No. A gate change is a decision with an owner; a tuned eKYC gate needs a human (metrics guide) | No. It is the owner's decision |

If someone asks "what is our LOW rate target", the correct answer is "the repository has none; here is the template to record the owner's decision, and here is the model that prices it" (page 5).

## 2. Candidate-fix gates (relative to the worst baseline run)

### Exact wording

From `docs/guide/metrics-and-privacy.md`, section "Gates for a candidate fix (versus the worst baseline run)":

> Target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents. Use 3 baseline plus 3 changed repeats, staged: one baseline and one candidate first, the other two each only after an audited improvement. With 12 marked documents one document is 8 points. Stop iterating when accuracy exceeds 95 percent, or three different approaches in a row each gain under 2 points (repeating the same approach does not advance the streak).

From `.github/agents/bu-bugfix.agent.md`, Phase 2 (the record step and the meaning of a failed or inconclusive gate):

> A failed gate means the next lever or an owner-accepted trade-off in writing; inconclusive means measure more.

The agent also asks you to read, in order: the target field (accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips); the whole form (canonical accuracy, escaped HIGH-wrong); the collateral against the spread of the baseline repeats (the A/A check, available after the extra repeats); latency mean and p95, retries, failures; and to name every regressing document.

### The gates, one by one

"Worst baseline run" means the lowest value for a higher-is-better metric and the highest value for a lower-is-better metric, over the baseline repeats.

| Gate | Statement | Metric (Appendix D) | What a FAIL usually means | First thing to check |
|---|---|---|---|---|
| Target recall | Target recall not lost | `coverage.missing_prediction` on the target field, per-document flips | The fix lost a value it used to read | The per-document flips of the target field |
| Blank false positives | Not higher | `coverage.hallucinated_non_null` | The change invents values on blank cells | Blank boxes; a prompt or validator that fills a default (page 6, cause 5) |
| Accuracy | Not lower | `quality.canonical_micro` | Collateral damage on other fields | Which fields moved (page 6, cause 9) |
| HIGH precision | Not lower | `confidence.high_precision` | More wrong values pass as HIGH | The comparator and the validator; read the escaped cells |
| HIGH coverage | Drop at most 2 points | `confidence.high_coverage` | More rows go to review | The LOW rows that appeared: who was right (page 6) |
| Overall delta | At least -0.2 points | `quality.canonical_micro` versus the pooled baseline | The whole form got slightly worse | Name the regressing documents |
| Escaped HIGH-wrong | Not higher | `confidence.escaped_high_wrong` | More silent errors | Read page 2 "agreement is not truth" |
| Collateral | Regressions within baseline noise | Spread of the baseline repeats (max minus min) | A field moved by more than the noise | The A/A check, per-cell majority |
| Latency | p95 at most +25 percent | `latency.total.p95_s` | The change slows the service | The execution contract (page 7, rule 5) |
| Retries | Retry rate at most 5 percent | `reliability.retry_total`, `reliability.docs_with_retry` | Provider instability or timeouts | The provider route and concurrency |
| Failed documents | None | `run.documents_failed` | A document fails | The error body; never publish raw error bodies |

Other rules of the same workflow:

| Rule | Source | Note |
|---|---|---|
| Staged repeats: 1 baseline plus 1 candidate first, the other two each only after an audited improvement | Metrics guide | Never start the extra repeats automatically |
| A first pass that does not improve, or that obviously fails a gate, stops here; record a negative result | BU Bugfix agent, UAT workflow | A negative result with run identifiers is a deliverable |
| Read the regression pass for earlier BU-reported cases separately | Page 7 | No promoted case may get worse on its confirmed fields |
| Stop rule | Metrics guide | Accuracy above 95 percent, or three different approaches in a row each gaining under 2 points |
| Latency comparable only with an identical execution contract | Metrics guide | Otherwise report "not comparable" |

### Vocabulary: what the repository says and what the demo adds

| Word | In the repository | In the demo of this package |
|---|---|---|
| FAIL | "A failed gate" (agent, Phase 2) | A gate violated beyond the baseline spread, or a target that got worse beyond the noise band |
| INCONCLUSIVE | "Inconclusive means measure more" (agent, Phase 2) | No failure, but the target or a gate is within noise, or fewer than 3 repeats ran |
| WITHIN_NOISE | Not a status in the tools. The gate wording is "regressions within baseline noise". The repository records no numeric noise threshold (unverified for other forms) | A gate violation smaller than the baseline spread (max minus min over baseline repeats) |
| PASS | Not a status word of the gate list; the condition tool uses `eligible` | Every modelled gate passed and the target improved beyond the noise band. "A PASS is not approval" |

Use the repository's words in the record, and the demo's words only when you talk about the demo.

## 3. Condition-summary defaults (absolute, per finished condition)

Source: `build_condition_summary` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`; every default is an option of `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`. Counts are pooled across the repeats. These are limits for one finished condition, not for a change against a baseline.

| Gate name | Option | Default | Comparison | Reads from (Appendix D) |
|---|---|---|---|---|
| `minimum_repeats` | `--required-repeats` | 3 | successful repeats at least the required number | repeat count |
| `all_repeats_finished` | (follows the repeats) | all required repeats finished | no failed, none missing | run status |
| `mean_canonical_accuracy` | `--min-mean-canonical-accuracy` | 0.90 | at least | pooled canonical accuracy |
| `minimum_canonical_accuracy` | `--min-canonical-accuracy` | 0.87 | at least, the worst single repeat | per-repeat accuracy |
| `canonical_accuracy_range` | `--max-canonical-range` | 0.03 | at most, max minus min | per-repeat accuracy |
| `high_precision` | `--min-high-precision` | 0.96 | at least | pooled HIGH precision |
| `escaped_high_wrong` | `--max-escaped-high-wrong` | 0.04 | at most, over all rows | pooled escaped HIGH-wrong |
| `low_error_recall` | `--min-low-error-recall` | 0.20 | at least | pooled LOW error recall |
| `latency_total_mean_s` | `--max-latency-mean-s` | 8.68 | at most, seconds | mean latency of the repeats |
| `retry_total_mean` | `--max-retry-total-mean` | 0.0 | at most | mean retries |
| `missing_validator_output` | `--max-missing-validator-output` | 0 | at most | `count.validator_missing` |
| `confidence_coverage` | `--min-confidence-coverage` | 1.0 | at least | `confidence.coverage.mean` |

How the status is decided (read from the code): any non-finished repeat gives `blocked`; fewer successful repeats than required gives `provisional`; all gates passing gives `eligible`; otherwise `blocked`. The summary lists the failed gate names under `block_reasons`. The script exits `0` only for `eligible` and `1` otherwise.

Cautions:

- These numbers are defaults in a tool. The repository does not record why these values were chosen (unverified). Confirm them before you cite them as targets, and never present them as business thresholds.
- `provisional` is decided before the gates are read: a condition with two repeats shows `provisional` even if a gate would already fail. Read the gate table, not only the status.
- The default of 0.20 for LOW error recall is far below the recall derived for Case W (about three fifths, page 4). The signal cannot see errors that both readers share (page 2), so recall is limited by the share of errors that both readers share. Do not read the default as an expectation.
- The latency default of 8.68 seconds is an absolute figure that depends on the execution contract; compare it only with the same contract.

## 4. Pair-eligibility defaults (the analysis layer)

Source: `PairThresholds` and `evaluate_pair` in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/ranking.py`. They decide whether a pair of extraction and confidence pipelines is eligible to be ranked and compared in a catalogue.

| Threshold | Default | Direction |
|---|---|---|
| `min_primary_canonical` | 0.80 | at least |
| `min_validator_canonical` | 0.80 | at least |
| `min_high_precision` | 0.90 | at least |
| `max_escaped_high_wrong` | 0.05 | at most |
| `min_confidence_observed_rate` | 0.95 | at least |
| `max_error_rate` | 0.05 | at most |

Further blockers read in the code: publication validation not `PASS`; no evaluation hash (the pair is not comparable); comparability status not `PASS`; a missing pair identity (dataset release, lane, environment, confidence pipeline id, extraction pipeline id). Status: `BLOCKED` if any blocker, `REVIEW` if only warnings (a metric is unavailable), otherwise `ELIGIBLE`.

Do not mix this family with the condition defaults. The escaped HIGH-wrong limit here is 0.05 and in the condition summary 0.04; the two serve different purposes (catalogue eligibility and condition promotion). Neither is a business tolerance.

## 5. Project gate blocks (structure only)

Each project's `bugfix_profile.json` holds a `gates` block. This page records its structure only, as read on 2026-11-27, because values belong to the project owner.

| Project | Keys of the `gates` block | Reading |
|---|---|---|
| Japanese insurance forms (`vision_document_ocr`) | `status`, `regression_pack_repeats` | Points to the Phase 2 gate list of the agent |
| Philippine eKYC (`ekyc_id_card_ph`) | `status`, `note`, `eval_set`, `repeats`, `compare_against`, `hard`, `review_not_blocking`, `target_field_not_lost`, `bu_case_regressions_allowed`, `baseline`, `stop_rule` | A hard-gate block, a review-not-blocking block, a target-field rule, a BU-regression rule and a stop rule. The metrics guide calls the eKYC gates "a proposed baseline" until a human tunes them; read the `status` key of the file before you quote them |

## 6. Business thresholds: owner decisions

Every row below is a decision that the repository does not make. Write the answer in a threshold decision record ([[Appendix A: Templates]]), with the owner, the parameters, the date and the rationale. Where the owner has not yet decided, write "not decided" and leave the cell empty.

| Threshold or parameter | Who decides | Evidence they need | Repository value |
|---|---|---|---|
| Acceptable LOW rate, per form-field pair | Business owner with the reviewer manager | LOW count and rate per pair (page 4), reviewer capacity, queue turnaround | None |
| Acceptable escaped HIGH-wrong, per form-field pair | Business owner with the BU | Escaped HIGH-wrong over all rows, the field's criticality class, a measured sample against reviewed truth | None. The condition default (0.04) is an engineering limit |
| Cost of one wrong value, per field | Business owner | Impact on claims, payments, compliance or customer outcome | None |
| Minutes per reviewed row | Reviewer manager | A time study or an estimate, per field type | None |
| Cost per reviewer hour, productive hours per reviewer | Reviewer manager, director | Staffing data | None |
| Share of wrong values a reviewer fixes (q) | Reviewer manager | A sample of reviewed LOW rows | None |
| Review turnaround and queue size limit | Director, PM | The service-level commitment | None |
| Field criticality class and whether a field is in the KPI | Business owner and the BU | `business_critical`, `business_useful`, `conditional`, `metadata_or_constant`, `needs_bu_review` (UAT workflow); BU confirmation before exclusion | None. The class is a decision; telemetry cannot make it |
| Whether a LOW rate is acceptable for a field that is "useful" | Business owner | The workflow records `field_usefulness` and `confidence_acceptability` as separate decisions | None |
| Which trade-off to accept when a gate fails | Business owner, on the engineer's proposal and QA's verification | The gate table with named regressions | None |
| Which truth wins when reviewed truth and frozen truth differ (Case R) | Business owner | The image, the reviewed reading, the frozen version | None. Frozen ground truth is not edited |

ILLUSTRATIVE only, for the shape of a business threshold: the demo of this package uses a per-field LOW-rate limit with a minimum row count to show that a form-wide limit can pass while one field fails. Its values (in `gates.json`, section `business_thresholds_ILLUSTRATIVE`) are invented, are labelled as such in the file, and must not be used as targets.

## 7. What to do on each result

Read the verdict, then take the actions in the row. In all rows: write the verdict, the run identifiers, the counts and the named regressions in the change verdict ([[Appendix A: Templates]]); never claim approval from a local run, a smoke or one document.

| Verdict | Meaning | What to do | What not to do |
|---|---|---|---|
| PASS (all modelled gates passed, target improved beyond the noise band) | The candidate is a candidate for the next step, not approved | Run the per-document check and name every document that got worse; take latency and retry gates from the full arms; run the regression pass for earlier BU cases; verify in UAT before production; ask the owner to accept any trade-off | Do not ship on a pass of a screening or on one run; do not skip the per-document check |
| FAIL (a gate violated beyond the baseline spread, or the target worse beyond the band) | A real regression or no gain | Choose one: (1) the next lever, one change at a time; (2) ask the owner to accept the trade-off in writing, with the gate, the size of the violation and what was gained in the record; (3) stop and record a negative result with run identifiers | Do not loosen the gate; do not re-run until a repeat passes; do not stack a second change to compensate |
| INCONCLUSIVE, first pass (fewer than 3 repeats per side) | Noise unknown; neither PASS nor FAIL is possible | Audit the first pass (outputs are real, no document-specific wording, expected regressions written down); then run the extra repeats so there are 3 baseline and 3 candidate runs | Do not start the extra repeats automatically; do not report the first pass as a result |
| INCONCLUSIVE, within noise (no failure, but the target or a gate is within the baseline spread) | The change is smaller than the measured noise | Measure more: more repeats, a larger frozen sample, per-cell majority, per-field view; list the cells that flip; if it stays inconclusive, treat it as no evidence | Do not call it a pass; do not call it a fail; do not ship on "probably better" |
| Gate violated within baseline noise (the demo calls it WITHIN_NOISE) | A violation smaller than the baseline spread | Treat it as "not proven": check whether the flipping cells are the same in every baseline repeat; run an A/A check; record that it was not proven to be noise or signal (the Case F wording) | Do not dismiss it as noise without an A/A run; do not accept it silently |
| Latency "not comparable" | The execution contracts differ | Compare only with an identical contract (parallelism, concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort) | Do not quote a latency ratio across contracts; do not use screening latency for the gate |
| Condition `blocked` | A repeat failed, or a gate failed | Read `block_reasons`; fix the cause; re-run the missing repeat | Do not change a default to make it pass |
| Condition `provisional` | Fewer successful repeats than required | Finish the repeats; read the gate table meanwhile | Do not treat it as passed |
| Condition `eligible` | All condition gates passed | It is a statement about this condition and these defaults, not about business tolerance | Do not quote it as a target or as approval |

## 8. Decision flow

```mermaid
flowchart TD
  S[Candidate change with one hypothesis] --> I{Is the change really in effect?}
  I -->|no| S
  I -->|yes| F[First pass: 1 baseline and 1 candidate, same session]
  F --> G{Target improved and no obvious gate failure?}
  G -->|no| N[Record a negative result with run ids, next lever]
  G -->|yes| A[Audit: outputs real, no document-specific wording, expected regressions written down]
  A --> R[Extra repeats: 3 baseline and 3 candidate in total]
  R --> B[Noise band: min to max over the baseline repeats]
  B --> V{Gates against the worst baseline run}
  V -->|violation beyond the spread| X[FAIL]
  V -->|violation within the spread, or target within the band| M[INCONCLUSIVE: measure more]
  V -->|all gates pass, target beyond the band| P[PASS: candidate only]
  X --> X1{Owner accepts the trade-off in writing?}
  X1 -->|yes| D[Record the decision, then per-document check]
  X1 -->|no| N
  M --> R
  P --> D
  D --> U[Regression pass for BU cases, UAT validation, then owner approval]
  U --> W{Does the result fit the business thresholds the owner set?}
  W -->|owner decides| O[Business decision: record it]
```

The last diamond is outside the gates on purpose. The gates tell you whether the change is safe to propose. Whether the resulting LOW rate and silent-error rate are acceptable is the owner's decision.

## 9. Worked examples (ILLUSTRATIVE)

All numbers are invented. They use the verdict rules of the demo (violation compared with the baseline spread) and the gate list of the repository.

| # | Situation | Arithmetic | Verdict | Next step |
|---|---|---|---|---|
| 1 | HIGH precision. Three baseline repeats: 97.0, 97.2, 97.4 percent. Pooled candidate: 96.8 percent | Worst baseline 97.0; violation 0.2 points; baseline spread 0.4 points | Violation within the spread: INCONCLUSIVE (WITHIN_NOISE on that gate) | Run an A/A check and more repeats; list the flipping cells |
| 2 | Escaped HIGH-wrong. Baseline repeats 1.8, 2.0, 2.1 percent; pooled candidate 2.6 percent | Worst baseline 2.1 (highest); violation 0.5 points; spread 0.3 points | Violation beyond the spread: FAIL | Next lever, or the owner accepts the extra silent errors in writing |
| 3 | HIGH coverage. Baseline repeats 96.0, 96.2, 96.4 percent; pooled candidate 93.5 percent | Allowed floor: worst baseline 96.0 minus 2 points = 94.0; violation 0.5 points; spread 0.4 points | Beyond the spread: FAIL | Look at the new LOW rows: who was right (page 6) |
| 4 | All engineering gates pass and the target improved beyond the band. One field has 20 LOW rows out of 50 | Gate list does not contain a per-field LOW limit | PASS (candidate only) | The owner decides whether a LOW rate of 40 percent on that field is acceptable; record it |
| 5 | Latency. Candidate p95 is 30 percent higher, measured with six documents in parallel on a shared proxy; the baseline used three | Contracts differ | "Not comparable" | Re-measure with an identical contract in the full arms |
| 6 | Only one baseline and one candidate ran | Spread unknown | INCONCLUSIVE, first pass | Audit, then 3 + 3 |

## 10. Rules for how to talk about a gate

| Say | Do not say |
|---|---|
| "The candidate passes the engineering gates; the owner has not yet accepted the LOW rate" | "The change is approved" |
| "The violation is smaller than the baseline spread; not proven either way" | "It is just noise" |
| "The condition default is 0.04 for escaped HIGH-wrong; the repository does not record why" | "Our target for silent errors is 4 percent" |
| "Fewer than three repeats: inconclusive" | "No effect" |
| "Not comparable, the execution contracts differ" | "Latency is 20 percent worse" without a contract |

## Key points

1. The repository has gates, not business thresholds. Gates compare a candidate with the worst baseline run, or a finished condition with fixed tool defaults; neither says what LOW rate or silent-error rate is acceptable.
2. FAIL means another lever or an owner-accepted trade-off in writing; INCONCLUSIVE means measure more; a pass is a candidate, never approval.
3. The noise band is the min-to-max spread of at least three baseline repeats; a violation inside it is not proven either way. The repository records no numeric noise threshold.
4. Condition defaults (0.90, 0.87, 0.03, 0.96, 0.04, 0.20, 8.68 seconds, 0 retries, 0 missing validator output, coverage 1.0) have no recorded rationale. The pair-eligibility defaults of the analysis layer are a third, separate list.
5. Write every business threshold as a decision with an owner, parameters, a date and a rationale.

---

Related: [[5. From Metrics to Review Workload and Risk]] | [[7. Changing Confidence Safely]] | [[Appendix A: Templates]] | [[Appendix D: Metric Dictionary]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Threshold and Gate Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the confidence economics demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the "Expected" lines and explain any difference. Do not show the answer key before the user has tried. All data is synthetic and every money figure is ILLUSTRATIVE and fictional. Every step on this page was run when the page was written (2026-11-27, Python 3.12.4). If the numbers differ, the first thing to check is `python3 tools/capture_expected.py --check`. Never let the user load real documents into the demo (see [[Appendix H: Demo Repo Location and Mapping to Production]]).

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `confidence_economics_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 60 minutes for all five exercises, about 30 for exercises 1, 3 and 5.

Work in the `confidence_economics_demo/` folder. The tools write nothing while you run them (only `generate_data.py` and `capture_expected.py` write, and you do not need them). Exercise 2 edits a parameter file, so it works on a copy under `/tmp`; never edit the shipped files. Output is deterministic: the same command prints the same numbers on any day. Run the baseline first:

```
export PYTHONDONTWRITEBYTECODE=1
python3 -m unittest discover -s tests
python3 tools/capture_expected.py --check
```

Expected: `Ran 112 tests ... OK` (about 6 seconds), then `PASS`. If the baseline is not green, stop and fix that first. Use a terminal at least 200 columns wide; the A/B tables are wide. To see an exit code, run `echo $?` right after a command. The exit codes of the demo: `0` OK or PASS, `1` FAIL or blocked, `2` bad usage, `3` INCONCLUSIVE or provisional ([[Appendix C: Command Reference]]).

## Exercise 1: predict, then measure, what a stronger validator changes

**Goal.** Practice the four outcomes and the idea of page 5, option C: improving a reader shifts the whole trade-off. You commit to predictions before you look, and then check them against the baseline, the stronger validator and the noise band.

**Steps.**

1. On paper, predict for the stronger validator (same primary, same documents) whether each of these goes up, down or stays the same: LOW rate, false alarms (LOW, primary right), caught errors (LOW, primary wrong), escaped HIGH-wrong, primary accuracy. Add a guess for the field whose LOW rate falls the most.
2. Run the baseline and write down its four outcomes and its per-field LOW counts:

```
python3 tools/run_demo.py metrics
```

3. Run the stronger validator and compare:

```
python3 tools/run_demo.py metrics --scenario stronger_validator
```

4. Ask whether the change is bigger than the noise:

```
python3 tools/run_demo.py ab --candidate stronger_validator
```

**Expected.**

- Step 2: `Four outcomes: HIGH-correct 410 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 41 | caught error (LOW, primary wrong) 22`; LOW rate 13.1 percent (63 / 480); accuracy 94.0 percent (451 / 480).
- Step 3: `HIGH-correct 435 | escaped HIGH-wrong 7 | false alarm ... 16 | caught error ... 22`; LOW rate 7.9 percent (38 / 480); LOW false positive rate 42.1 percent (it was 65.1); review rows per caught error 1.7 (it was 2.9); accuracy unchanged at 94.0 percent. The per-field LOW counts fall from 9, 6, 5, 3, 10, 13, 11, 6 to 7, 4, 3, 1, 7, 7, 5, 4 (field order as in the table). The largest fall is 6 rows, in two fields.
- Step 4: exit code 0, `Target 'low_rate': improved` (baseline band 12.3 to 13.1 percent, candidate band 7.3 to 9.0 percent), `VERDICT: PASS`.

**Think about.** (a) Why did the escaped HIGH-wrong not move, and why is the accuracy exactly the same? (b) Which two fields gained most, and what do they have in common? (c) The PASS says "improved beyond the noise band". What does it not say? (d) Write one sentence for the director that uses the two bills of page 5 and no word "accuracy".

## Exercise 2: choose the comparator and justify it with the economics model

**Goal.** See that the lenient or strict choice is a price decision with three inputs that the repository does not hold (minutes per row, cost of a wrong value, reviewer capacity), and learn to read the break-even values.

**Steps.**

1. Measure what the stricter comparator does to the same cells:

```
python3 tools/run_demo.py metrics --comparator experiment
```

2. Price both comparators with the demo's ILLUSTRATIVE parameters. A is lenient (service comparator), B is strict (experiment comparator):

```
python3 tools/run_demo.py economics
```

3. Make a throwaway copy, change the cost of one wrong value from 10 to 2 in the copy, and run the model there (on Linux use `sed -i` without the empty quotes):

```
rm -rf /tmp/ex2
cp -R . /tmp/ex2
sed -i '' 's/"cost_per_wrong_value": {"value": 10.0/"cost_per_wrong_value": {"value": 2.0/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
```

4. Repeat with two reviewers and then three, other parameters as shipped:

```
rm -rf /tmp/ex2
cp -R . /tmp/ex2
sed -i '' 's/"reviewers_available": {"value": 1,/"reviewers_available": {"value": 2,/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
sed -i '' 's/"reviewers_available": {"value": 2,/"reviewers_available": {"value": 3,/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
```

5. Repeat with five minutes per reviewed cell instead of one:

```
rm -rf /tmp/ex2
cp -R . /tmp/ex2
sed -i '' 's/"minutes_per_reviewed_cell": {"value": 1.0,/"minutes_per_reviewed_cell": {"value": 5.0,/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
rm -rf /tmp/ex2
```

6. Write a decision in two sentences: which comparator you would run, under which parameters, and which number you would ask the owner for first.

**Expected.**

- Step 1: LOW rate 17.7 percent (85 / 480), escaped HIGH-wrong 4 / 480, LOW error recall 86.2 percent (25 / 29), false alarms 60, caught errors 25. Compared with the baseline: 22 more LOW rows, of which 19 were right and 3 were wrong.
- Step 2: `TOTAL cost 26,493 19,097 -7,396`; `Feasible with 1 reviewer(s) NO NO`; `c* = ... 2.39 units`; `m* = 4.18`.
- Step 3: `TOTAL cost 10,382 10,764 +382` (the lenient option A is cheaper); still `NO NO` for feasibility; `c*` is still 2.39 and `m*` is now 0.84, because `m*` depends on the assumed cost of a wrong value.
- Step 4: with two reviewers `Feasible with 2 reviewer(s) yes NO`; with three `yes yes`. The totals stay `26,493 19,097`.
- Step 5: `TOTAL cost 51,910 53,819 +1,910` (A cheaper); `c* = ... 11.96 units`; `m* = 4.18`; `Reviewers needed 7.56 10.33`.

**Think about.** (a) At the shipped parameters strict B is cheaper by 7,396 units, and still you may not run it. Why? (b) What exactly changed `c*` in step 5, and why did `m*` not change? (c) Which of the five parameters do you own, and which would you ask whom for? (d) The strict comparator caught 3 more errors for 22 more reviewed rows. Is that a good trade? Compute the review rows per extra caught error and say what you would need to know.

## Exercise 3: find the field hidden by the form-wide denominator

**Goal.** Find a field-level LOW problem that a form-wide number hides, localise it to a layout variant, and see why a count beside the rate matters.

**Steps.**

1. Compare the form-wide LOW rate of the baseline (you have it from Exercise 1) with the scenario `region_miss`:

```
python3 tools/run_demo.py metrics --scenario region_miss
```

2. In the per-field table, find the field whose LOW rate is far above the rest. Read the line `Blank cells: missing prediction ...` and compare it with the baseline's.
3. Localise it to a layout variant, and read the interval for the small variant:

```
python3 tools/run_demo.py traps
```

4. See what a form-wide limit and a per-field limit say (ILLUSTRATIVE thresholds, 3 repeats):

```
python3 tools/run_demo.py gate --scenario region_miss
```

**Expected.**

- Step 1: LOW rate 17.5 percent (84 / 480) against 13.1 percent for the baseline. A change that looks mild.
- Step 2: `amount  60  40.0% (24/60)` (baseline 5.0 percent, 3 / 60) with `LOW error recall 100.0% (23/23)*`; `Blank cells: missing prediction 5.6% (23/413) of non-empty truth` (baseline `0.0% (0/413)`): the primary reader returned nothing.
- Step 3: `1b` shows `field amount LOW rate 40.0% (24/60)`; the layout table in `2a` shows A `1` of 36 rows LOW, B `20` of 21 (95.2 percent) and C `3` of 3 (100.0 percent, interval [43.8%, 100.0%], flagged `TINY-N`).
- Step 4: exit code 1. The business thresholds show `low_rate_form_wide (ILLUSTRATIVE) 17.22% <= 20.00% PASS` next to `low_rate_per_field (ILLUSTRATIVE) 46.67% (amount, 84/180 rows) <= 30.00% FAIL`. The condition status is `blocked` because the mean canonical accuracy is `88.54%` against a limit of 90 percent.

**Think about.** (a) The form-wide LOW rate passes the ILLUSTRATIVE limit and the field fails. Which is the right number to give a reviewer manager? (b) Layout C shows 100 percent LOW. Why is layout B the better evidence? (c) All 23 wrong amount rows were LOW, so the recall is 100 percent. Is that good news? What would the same failure look like if both readers shared the crop and both read empty (see Case Z in [[8. Case Studies: Numbers That Moved]])? (d) Which artifact would you open first in a real project: the per-cell primary and validator values for the 24 LOW rows, or a new prompt?

## Exercise 4: spot the shared-bias failure and name the control that could catch it

**Goal.** See that agreement is not truth: the signal stays calm while wrong values pass, and work out which control, inside or outside the confidence signal, can see it.

**Steps.**

1. Run the shared-bias scenario and compare it with the baseline on five numbers: LOW rate, escaped HIGH-wrong, HIGH precision, LOW error recall, accuracy.

```
python3 tools/run_demo.py metrics --scenario shared_bias
```

2. Find the two fields with the most escaped HIGH-wrong rows in the per-field table.
3. Ask the gates and the A/B tool:

```
python3 tools/run_demo.py gate --scenario shared_bias
python3 tools/run_demo.py ab --candidate shared_bias --target escaped_high_wrong
```

4. Try the obvious fix, a stricter comparator, on the same cells:

```
python3 tools/run_demo.py metrics --scenario shared_bias --comparator experiment
```

5. List every control you could add, and mark for each one whether the demo can test it.

**Expected.**

- Step 1: LOW rate 12.9 percent (62 / 480; baseline 13.1), escaped HIGH-wrong 15 / 480 = 3.1 percent (baseline 7 / 480), HIGH precision 96.4 percent (baseline 98.3), LOW error recall 58.3 percent, 21 / 36 (baseline 75.9), accuracy 92.5 percent (baseline 94.0). The queue looks the same; the silent errors more than double.
- Step 2: `policyNo` `10.0% (6/60)` and `diagnosisText` `10.0% (6/60)` escaped HIGH-wrong.
- Step 3: `gate` exits 1 and shows `high_precision 94.77% >= 96.00% FAIL` and `escaped_high_wrong 4.58% <= 4.00% FAIL`, `Condition status: blocked`. `ab` exits 1, `Target 'escaped_high_wrong': worse`, `VERDICT: FAIL`.
- Step 4: escaped HIGH-wrong `12 / 480` (2.5 percent), LOW rate 17.5 percent (84 / 480): the stricter comparator removes 3 of the 15 and adds 22 LOW rows. The other 12 are exact agreements on a wrong value.

**Think about.** (a) Why did the LOW rate not move, and why can no comparator rule fix this? (b) Which controls outside the signal can catch a shared error? (c) The gates caught it only because the demo has ground truth. In a real UAT table, what do you have instead? (d) Which control would you propose to the owner, and what does it cost in reviewer time?

## Exercise 5: read an A/B verdict as INCONCLUSIVE and decide what to run next

**Goal.** Read exit code 3 correctly, find out why a verdict is inconclusive, and choose the next experiment without cheating (choosing the target after you saw the result).

**Steps.**

1. The change `normalisation_fix` (a post-process that removes format noise from both readers) with the target you declared before the run, the LOW rate:

```
python3 tools/run_demo.py ab --candidate normalisation_fix
echo $?
```

2. Read the noise band table and the gate table. Which gates fail, and which are within noise?
3. Try the obvious remedy, more repeats:

```
python3 tools/run_demo.py ab --candidate normalisation_fix --repeats 6
```

4. Try the other remedy, more documents (one frozen sample of 120 instead of 60):

```
python3 tools/run_demo.py ab --candidate normalisation_fix --docs 120
```

5. The temptation: run the same change with a different target.

```
python3 tools/run_demo.py ab --candidate normalisation_fix --target escaped_high_wrong
```

6. Write what you would tell the owner, and what you would run next.

**Expected.**

- Step 1: `Target 'low_rate': within noise`; `VERDICT: INCONCLUSIVE`; `- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.`; exit code 3. Baseline band for the LOW rate 12.3 to 13.1 percent, candidate band 9.6 to 12.3 percent (the bands touch at 12.3).
- Step 2: every modelled gate is `PASS` (four are `SKIP`). Nothing failed; the only reason is the target.
- Step 3: still `INCONCLUSIVE` (exit 3). The baseline band for the LOW rate is now 12.3 to 14.4 percent (spread 2.08 points) and the candidate band 9.6 to 12.5 percent. More repeats widened the min-to-max band.
- Step 4: `Target 'low_rate': improved`; `VERDICT: PASS`, exit code 0. Baseline band 11.8 to 13.2 percent, candidate band 10.2 to 11.6 percent. A PASS is not approval.
- Step 5: `Target 'escaped_high_wrong': improved`, `VERDICT: PASS`, exit code 0 (candidate band 0.4 to 0.8 percent against 1.7 to 2.3 percent).

**Think about.** (a) What does exit code 3 permit you to say? (b) Why did six repeats not help but 120 documents did? (c) Is step 5 a legitimate way out? (d) In a real project you cannot add 60 documents by running a command. What would adding them cost, and what is the cheaper alternative to try first?

---

## Answer key

### Exercise 1

- The escaped HIGH-wrong did not move because the primary did not move: the escaped values are wrong values on which the two readers agree, and a better second reader does not disagree with an agreeing pair (the 7 are the same cells). The accuracy is the accuracy of the primary against ground truth, which is the same.
- The two fields that fell most (6 rows each) are `diagnosisText` (13 to 7) and `checkbox` (11 to 5). `checkbox` is the one with the cheaper validator's default fill in blank boxes (the `blank box, default filled` row of the comparator table); the stronger validator fills fewer defaults, so false alarms disappear. `diagnosisText` is the long free-text field, where the cheaper validator made the most errors and format variants (the pairs the comparator labels `fuzzy`). Both are false alarms, not errors of the primary.
- The PASS says that the whole candidate band lies beyond the whole baseline band and that no modelled gate failed. It does not say anything about latency, retries, a per-document check or approval.
- A sentence for the director: "The review queue fell from 63 to 38 rows per 480 and the share of needless rows from 65 to 42 percent, while the silent wrong values stayed at 7 per 480; the cost is a stronger second reader on every document."

### Exercise 2

- (a) Capacity: with one reviewer neither option is feasible (needed 1.51 and 2.07 reviewers). Money does not overrule capacity. The choices are more reviewers, a better reader (Exercise 1), or a lenient comparator with a lower queue and more silent errors.
- (b) Minutes per cell. The break-even `c*` is the extra review cost divided by the wrong values avoided; five times the minutes make the extra review five times dearer, so `c*` rises from 2.39 to 11.96 and the assumed 10 now sits below it. `m*` is the break-even of minutes and does not depend on the assumed minutes, so it stays 4.18.
- (c) The reviewer manager owns minutes per row and capacity; the director owns the cost of a reviewer hour; the business owner, with the BU, owns the cost of a wrong value (ideally per field); the share of wrong values a reviewer fixes (`share_of_wrong_fixed_by_reviewer`, shipped as 1.0) comes from a sample of reviewed work. The volumes come from operations. All five are ILLUSTRATIVE in the demo.
- (d) 22 extra review rows for 3 extra caught errors: about 7.3 rows per extra caught error. Whether that pays depends on the cost of a wrong value in the 3 caught cases and the minutes per row; the demo's break-even (`c*` 2.39 and `m*` 4.18) answers it for the invented numbers. Note that the money model also counts the avoided silent errors (972 over the scaled period, a different number because the rows are scaled to 100,000 and pooled over three repeats).
- A good decision names `c`, `m` and capacity, for example: "Under c = 10 and m = 1 the strict comparator is cheaper, but it needs 2.07 reviewers and we have one, so we run the lenient comparator until capacity or a better validator arrives; we ask the business owner for the cost of a wrong value in the two claim-critical fields first." Any answer that ignores capacity is incomplete. Record it with the template in [[Appendix A: Templates]].

### Exercise 3

- (a) The field number. A form-wide LOW rate of 17.5 percent passes a 20 percent limit, and 40 percent of the amount rows go to review. Give the reviewer manager the per-field count (24 of 60, or 84 of 180 over three repeats) so that the queue can be sized for that field.
- (b) Layout B has 21 rows (20 LOW); layout C has 3. The interval on 3 rows (43.8 to 100 percent) is wide; the interval on layout B is [77.3%, 99.2%]. Both say the same thing, but only B carries weight. Say "directional" for C.
- (c) It is good news in this scenario because only the primary reader misses the region: the validator reads the amount, the two disagree, and all 23 wrong amount rows are caught. The cost is the queue. If both readers use the same crop and both read empty, the pair agrees (both empty is HIGH) and the empty value is a wrong value that escapes. The demo does not model that case. The control is to cross-tabulate empty against ground truth and against layout, as in page 8, Case Z.
- (d) The per-cell values of the 24 LOW rows, split by layout: you would see empty primary readings clustered on two layouts, which points at a region or crop failure and not at a prompt. See [[6. What Drives LOW: A Root-Cause Taxonomy]].

### Exercise 4

- (a) The LOW rate did not move because the comparator sees two equal readings: shared errors are HIGH. No comparator rule can fix it: 12 of the 15 escaped values are exact agreements on a wrong value, and the strict comparator in step 4 only removes the 3 that agreed through the normalised tier. A stricter rule cannot distinguish an agreeing wrong pair from an agreeing right pair.
- (b) Controls outside the signal: a reviewed sample of HIGH rows (an audit of values nobody flagged); a gate on HIGH precision from that sample; field-specific rules (a format or checksum rule for an identifier such as `policyNo`); a third reader of a different kind (another model family, or a non-model reader) for claim-critical fields; and a feedback path from downstream corrections into the ground truth. The demo can test only the gate on HIGH precision, because it has ground truth.
- (c) In a real UAT table you have the HIGH and LOW labels and the data-quality counts, but no ground truth. You can measure the LOW rate and the workload; you cannot measure the silent errors until a reviewed sample exists ([[10. Minimum Version You Can Adopt Tomorrow]], and the UAT workflow in [[Appendix C: Command Reference]], section A).
- (d) An example: audit a random sample of HIGH rows per form-field pair every month, starting with the claim-critical fields. The cost is the audited rows times the minutes per row. A sample of 100 HIGH rows per field with an expected precision of 96 percent gives about 4 errors to learn from, which is still directional. Record the choice and its owner in a decision record.

### Exercise 5

- (a) Exit code 3 permits: "not proven, measure more". It does not permit "no effect" and it does not permit "approved".
- (b) The band is the minimum to maximum over the baseline repeats, so more repeats can only make the baseline band wider: with six repeats it grew from 12.3 to 13.1 percent to 12.3 to 14.4 percent, and the candidate band (9.6 to 12.5 percent) overlapped it. More documents make each repeat less noisy: with 120 documents the candidate band narrowed from 9.6 to 12.3 percent (2.7 points) to 10.2 to 11.6 percent (1.4 points), and the two bands separated. Be careful with the baseline band, though: it is estimated from three repeats, and it was wider with 120 documents (1.46 points) than with 60 (0.83 points). That is chance in the estimate of the noise, and a reason to repeat the PASS rather than to celebrate it.
- (c) No, if the target was declared as the LOW rate before the run. Switching to the metric that happened to pass after you saw the result is the cheat the three-answer verdict is built to prevent. It is legitimate as an exploratory finding, recorded as such ("the change lowers escaped HIGH-wrong in this sample"), with a new run in which that target is declared up front.
- (d) More documents mean more ground truth: reviewed values for each new cell. The cheaper alternatives to try first: narrow the target to the fields the change was meant for (a per-field target on fewer, better-chosen cells), check the per-cell flips between repeats ([[7. Changing Confidence Safely]], rule 2), and state in writing that the change is not proven for the LOW rate, with a plan to repeat on the next sample.

---

Related: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[Appendix A: Templates]]

Back to [[Home]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases and lessons of this series (pages 3 to 8) and from the repository's own rules (`docs/guide/metrics-and-privacy.md`, `docs/guide/uat-confidence.md`, `docs/lessons.md`, the project knowledge files and the BU Bugfix agent), told without ticket labels, job ids or values. Where a cause was not established, the row says so. Do not invent additional incidents, numbers or thresholds. Examples with numbers use the documented counts or are marked ILLUSTRATIVE. For definitions use [[Appendix D: Metric Dictionary]]; for gates [[Appendix E: Threshold and Gate Rules]]; for templates [[Appendix A: Templates]]; for questions [[Appendix B: Glossary and FAQ]].

---

## Measurement and denominators

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Quoting a form-wide LOW rate | A field that is LOW on every document disappears. Example in page 4: 50 LOW rows in one field and 2 percent elsewhere give a form-wide 4.5 percent | Report LOW per form-field pair: LOW divided by HIGH plus LOW of that pair, with the LOW count next to the rate |
| Quoting a rate without its count | A 100 percent LOW rate on three rows is weak evidence, and nobody can tell | Print numerator and denominator; mark "tiny n" and say "directional" below your sample limit |
| Mixing denominators for escaped HIGH-wrong | Over all rows it is a share of output; over HIGH rows it is 1 minus HIGH precision. People quote both as "the error rate" | Name the denominator in every sentence. The repository's definition is over all confidence rows |
| Reading a rate on a zero denominator as zero | The code returns `0.0` for HIGH precision with no HIGH rows and for LOW error recall with no wrong rows. A reader sees "0 percent recall" | Treat a rate with a zero denominator as "not defined", never as a real zero |
| Averaging three repeat rates | Runs of different size are weighted equally, and the average hides the spread | Pool the counts across the repeats, then divide, as the condition summary does; keep the min-to-max band separately |
| Mixing evaluated rows and all rows | A run reports both (documents with ground truth, and every document). Two people quote different numbers for the same run | State the population: evaluated rows for "how good is the routing", all rows for "what does the queue look like" |
| Reading high coverage and precision on a blank-heavy form as quality | Both empty is HIGH, so a form with many blank fields looks excellent while saying nothing about handwriting | Look at HIGH precision on non-empty rows next to the null correctness of the empty ones |
| Treating a missing confidence row or missing validator output as HIGH, or not counting it | A document where the validator returned nothing makes every non-empty primary value LOW; a missing label is neither. The signal looks better or worse than it is | Count missing validator output, rows with no label and documents with no ground truth as separate data-quality findings; gate missing validator output at zero |
| Calling a LOW row an error | A LOW row is not an error until a reviewer or a ground-truth comparison says so. In one baseline 179 of about 254 LOW rows had a right primary value | Split the LOW rows by who was right (page 6); without ground truth rely on the reviewer class |
| Treating missing ground truth as zero | Documents without a unique ground-truth row are not scored; counting them as wrong or as zero distorts every rate | Missing ground truth is "unavailable". Count the unscored documents and report them next to the rates |
| Calling a field wrong from an exact mismatch alone | Exact accuracy counts formatting differences as errors. The lessons file records this as a bug pattern in a report generator | Canonical decides. Use exact only as a diagnostic |

## Comparator and rules

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Comparing labels from the deployed service and from the experiment-side scorer | The service has a normalized tier and kana folding; the scorer does not. The same pair can be HIGH in one and LOW in the other (a case-only difference) | State which comparator made the labels in every report; do not compare labels across the two until they are reconciled |
| Letting fuzzy matching accept near misses | A one-character difference is not agreement. It turns review work into silent errors | Keep fuzzy as a diagnostic that labels a LOW as a near miss; it never makes a value HIGH |
| Arguing about a LOW without reading the match type | In Case S a width-only complaint was already `canonical` HIGH; the field was LOW for real characters, and no change shipped | Read the two raw values and the match type before touching a rule |
| Loosening the comparator to lower the LOW rate | It removes false alarms and caught errors together, and adds silent errors | Measure escaped HIGH-wrong next to the LOW rate and price both (page 5). Prefer improving a reader |
| Trusting HIGH on numeric fields | The normalized tier strips separators, so a value read as `1,250.00` and one read as `125,000` reduce to the same digits: HIGH, and wrong by a factor of one hundred | Check amounts with a field-specific rule or against ground truth, not only the confidence label |
| Adding comparator rules to fix a validator problem | In one snapshot only about 10 of 573 disagreeing pairs could be fixed by format rules; the rest were real disagreements | Split the LOW rows first. If the second reader is the weak one, change the reader (Case W) |
| Forcing a primary value with a rule copied from a wrong label | The validator read the image correctly, the values differed by one character and the field fell to fuzzy LOW in every result file (Case A) | Check the rule against the image; fix the label through a new dataset version; remove the rule |
| Putting a list or a number inside the pipeline | The service stringifies values before comparing; a non-text value breaks HIGH and LOW | Make contract changes at the API boundary; keep pipeline values as text |
| Inferring a default for a blank field, or special-casing checkboxes | There is no special rule for checkboxes: they compare as text. A filled default against a blank truth is a false alarm | Never infer a default; blank stays blank, and a blank in the truth is read as blank |
| Applying post-processing to the primary but not to the validator | The two readings differ in format and the pair is LOW for no reading reason | Apply the same rules to both lanes; the service runs the bundle's post-processing rules on the validator as well |
| Reading a width-only or format rule as a confidence win | Case X: the width rule helped exact accuracy and the text the consumer sees; the comparator already folds width, so no HIGH coverage gain was documented | Name the metric (exact or canonical, accuracy or confidence) before you claim a gain |

## Validator and models

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Swapping the validator before diagnosing | The weak part may be the formatting, a blank rule or a region, not the reader | Split LOW rows by who was right; change the validator when "primary right, validator wrong" dominates (Case W) |
| Scoring a validator at an effort the production call does not use | The accuracy and speed numbers do not transfer | Screen with the production validator call (same bundle, same service class) and set the effort explicitly |
| Assuming a parameter was sent | In Case W the reasoning effort was never sent for the new model family because the routing list did not know it. A zero effect is a result only after you prove the change applied | Check the routing and the run log; probe a tiny prompt; add a unit test for the routing |
| A whole-document profile with a reasoning validator and no explicit effort | Hidden reasoning shares the output budget with a many-field output; truncated JSON gave an empty validator result for every field (Case Y) | Set the reasoning effort explicitly, scaled to the field count; prefer schema-constrained output; count missing validator output |
| Fixing the symptom of an empty validator and calling it done | The first fix (loud truncation, more budget) was reverted after comparison with the experiment harness; the real cause was the schema-less path | Find why the two paths differ before you patch; the final status of the structural fix was unverified in the knowledge file |
| Choosing a cheap validator on price or one run | The cheaper models changed 201 and 228 of 2,662 cells between repeats; the stronger one 17 | Compare models with at least three repeats and per-cell majority |
| Letting a validator fill a default into a blank box | The truth leaves blank boxes blank (blank in all 44 documents of one form), so the default is a false LOW | Read blank boxes separately in the pairwise comparison; never infer a default |
| Taking screening latency as the latency gate | Six documents in parallel on a shared proxy give rough wall times | Take the latency gate from the full arms, with an identical execution contract |
| Running a matrix or validator-only run at concurrency 6 | A second-lane profile hung at 6; the owner's rule is concurrency 3 | Use concurrency 3 and treat anything above one as load evidence, not a baseline |
| Merging the code and forgetting the deployed configuration | The deployed feature-configuration item overrides the bundled profile; the model you think ran may not be the one that ran | Update the deployed items per environment, then confirm the validator model on a real job |
| Judging a validator by LOW rate alone | A LOW rate can fall because the reader improved or because errors now agree | Read HIGH precision, escaped HIGH-wrong and the caught-error count next to it |

## Change process

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Making several changes at once | You cannot attribute the result. In Case X the width rules and about twenty hints were bundled, so the gain of 17.9 points cannot be assigned to one | One hypothesis, one lever, one category |
| One run per side | Language-model runs are not deterministic; with no A/A you cannot call a change signal or noise. One contract-track change showed small shifts in LOW and HIGH-wrong counts across a 4,576-cell run and was not proven to be noise (Case F) | Run 1 + 1 first, then 3 + 3 after an audited improvement; keep the baseline band |
| Starting the extra repeats automatically | It spends time and money on a candidate that does not help | Stage them: audit the first pass, then run the other two of each |
| Tuning to the test set | Document-specific wording passes the sample and fails in production | Audit the candidate for document-specific wording before the extra repeats |
| Editing the whole-page prompt for one sparse field | A prompt edit regenerates the whole output; unrelated fields flip. In Case J three prompt variants either left the mark unread, added false positives or hurt four other fields | Use a second-lane crop for a single sparse field |
| Reading a zero difference as a result | The change may not have been in effect | Prove it in the run log or with a probe first |
| Changing a gate after seeing the result | The gate then says nothing | Write the gate list before the runs; a failed gate means the next lever or an owner-accepted trade-off in writing |
| Reporting a pass on one document, one run or a smoke as approval | The workspace rule: a smoke, one document or a local run is not DEV, UAT or production approval | Pass the per-document check, take latency and retries from the full arms, run the regression pass, validate in UAT |
| Not naming regressions | A verdict without named fields or documents cannot be audited | Name every field or document that got worse, with counts |
| Running the confidence tests with a cloud profile exported in the shell | The full test suite called real cloud services and 69 confidence and profile-router tests failed; after unsetting the variable there were none | Unset the profile variable before running the tests |
| Rerunning an old baseline before looking in the experiment tracker | The tracker holds run identifiers and artifacts; scratch folders get cleaned; a rerun repeats work and adds noise | Look in the tracker first; record run identifiers in the case |
| Continuing the same approach after the stop rule | The metrics guide stops at accuracy above 95 percent or three different approaches in a row gaining under 2 points; repeating the same approach does not advance the streak | Try a genuinely different lever, or stop |

## Business framing

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Presenting illustrative parameters as facts | Minutes per row, cost per reviewer hour and cost of a wrong value are not in the repository. A made-up number in a slide becomes a target | Label every invented number ILLUSTRATIVE; leave the cell empty until the owner supplies it |
| Treating a gate or a tool default as a business threshold | The condition default of 0.04 for escaped HIGH-wrong has no recorded rationale; it is an engineering limit | Write the business threshold in a decision record with an owner; quote the gate as a gate |
| Using one cost per wrong value for the whole form | A wrong value in a claim-critical field costs far more than in a descriptive field | Use per-field costs where the owner can give them; record the simplification where not |
| Quoting accuracy as proof of a small review load | Review volume depends on disagreement between readers, not on accuracy. Case W: accuracy unchanged, LOW rate down by about 6 points | Quote the LOW rate and the false-alarm share per form-field pair, with counts |
| Assuming reviewers fix every wrong value they see | The model then understates the wrong values left after review | Keep q as a parameter; measure it on a reviewed sample before using it |
| Promising a LOW rate target without checking capacity | Capacity can overrule cost: a plan with a lower total can still need more hours than the team has | Check reviewers needed against reviewers available first, then the total |
| Excluding a "useless" field from the KPI on telemetry alone | Constants, titles and routing fields are candidates for exclusion, never automatically useless | Record field usefulness and confidence acceptability as separate decisions; confirm with the BU before excluding |
| Letting engineers decide a consumer-facing behaviour | A choice such as the empty value of a field or a type change affects the consumer | Ask the owner and record the decision; if unavailable, take the safer default and list it as open |

## Reporting and communication

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Saying "HIGH means correct" | HIGH means two readers agreed. About 2 percent of HIGH rows were wrong in the documented upgrade | Say "the route is automatic only when two readers agree" and quote HIGH precision with its population |
| Not stating the comparator, dataset version and repeats | The number cannot be reproduced or compared | Put the comparator, ground-truth version, document count, repeats and session next to every number |
| Hiding the limits of a comparison | Case W has one baseline run against three candidate runs; the plan was interleaved 3 + 3 and the completion of three baseline arms could not be verified from the notes | State the limit in the record: how many runs, which session, what was not verified |
| Quoting latency across execution contracts | The ratio is meaningless when parallelism, concurrency, timeout, route or effort differ | Report "not comparable" unless the contract is identical |
| Quoting a stale confidence figure after a fix | In Case X the earlier confidence figure was not repeated after the change and the notes call it stale | Re-measure after the change, or say that the figure predates it |
| Putting document values into a ticket, chat, knowledge file or doc | Customer data does not belong in shared records | Keep values in the restricted review package; share counts, field names and hashes; use the redaction option for a wider audience |
| Naming real ticket, job or account identifiers in a shared page | Identifiers leak internal detail | Use case letters and generic descriptions |
| Calling a gain "the fix" when the cause was not established | Case Y's final structural status was unverified; Case I's evidence (0 of 60 after against 2 of 30 before in the same environment; 3 of 40 counting the other environment) was accepted by the owner, with a one-sided p of about 0.11 | Say what was shown, with the numbers, and what remains open |

## Ground truth

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Using an older frozen version | A manager snapshot pinned an older version in which a field was blank; the readings were scored "wrong" falsely | Run the dataset ledger per form and use the newest frozen version; an older pinned version needs a recorded decision |
| Editing a frozen ground truth | Frozen versions are immutable; an edit rewrites history behind past results | Create a new version; record a reading the owner confirms as reviewed truth (Case R) |
| Copying a typo from the ground truth into a rule | The rule forces a wrong value and the measurement and the system repeat the same mistake (Case A) | Verify the ground truth against the image before using it as a pin |
| Using self-authored pseudo ground truth without checking | A model-written answer carries the same biases as the model output | Re-verify it visually, as you would a model output |
| A key mismatch between cases and release files | Ground-truth keys of BU cases are file stems; release keys carry the original names, so documents do not pair | Normalise the key (including NFKC folding) when pairing |
| Scoring a list returned as a list against a text truth | The deployed API returns some fields as a list of strings while the truth keeps text; a scorer without list handling marks them wrong | Split both sides with the service's separators before comparing, as the evaluation policy now does |
| Counting a caught error or a false alarm against a wrong label | Every confidence metric inherits the label's mistake | Resolve the label first (image check, owner), then recount |
| Reporting a regression on the full dataset when only documents with ground-truth rows are scored | A form can have many documents but only a few with ground-truth rows; a reader assumes all were scored | State the number of scored documents; missing is "unavailable" |
| Assuming the ground truth fills blank boxes with a default | The frozen ground truth leaves blank boxes blank, so a reader that fills a default scores a false alarm | Keep blanks blank in the truth, in the prompt and in the validator |

## Key points

1. Most mistakes are about names, not numbers: the missing denominator, the missing comparator, the missing population, the missing count.
2. A change needs a hypothesis, a proof that it took effect, a measured noise band and a gate list written before the runs.
3. A validator problem is solved in the validator, a formatting problem in post-processing, a region problem in the region; split LOW rows by who was right before choosing.
4. Gates are not business thresholds, and illustrative numbers are not facts; both must be labelled in every report.
5. Ground truth is evidence that can be wrong. Version it, never edit a frozen file, and record owner truth as a decision.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]] | [[8. Case Studies: Numbers That Moved]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Threshold and Gate Rules]]

Back to [[Home]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: use this page to tell a user where the demo repo is, how to run it, how it relates to the real tools, and what it deliberately leaves out. Do not claim the demo is the production code, and do not claim that every demo tool has a production counterpart: the economics model, the scenario generator and the A/B verdict tool have none. The production facts on this page come from reading the scripts and their source modules (on 2026-11-27); no production command was executed for this page. Never advise a user to load real documents, real extracted values or real ground truth into the demo folder (see "Never load real documents" below).

---

## Where it is

The demo repo is the folder `confidence_economics_demo` next to these pages, in the workspace at `notion/confidence-and-review-economics/confidence_economics_demo/`. It is a plain folder of files with no dependencies and no network access. To share it, copy the folder. It is not a repository of its own and has no remote.

## What you need

- Python 3. The 112 tests pass on Python 3.12.4, the only version tried. A different minor version could change the random streams and with them the printed numbers (see the demo README).
- A shell. The commands in this series were written for macOS and Linux. The `sed -i ''` used in [[Appendix F: Demo Repo Exercise]] is the macOS form (on Linux write `sed -i`).
- Nothing else. No packages, no accounts, no data. The demo can run from any folder, because it finds its files from its own location.

## Layout

```
confidence_economics_demo/
  README.md                  what it is, how to run it, mapping, limits
  EXPECTED_OUTPUT.md         real output of 24 commands with exit codes, captured by tools/capture_expected.py
  gates.json                 VERIFIED gates (candidate and condition) and ILLUSTRATIVE business thresholds
  economics_params.json      ILLUSTRATIVE and fictional parameters, sensitivity grid, the page 5 worked example
  data/
    baseline_cells.csv         480 cells of the baseline scenario: doc, layout, field, primary, validator, truth
    compare_pairs.csv          15 reading pairs for `compare`
  tools/
    run_demo.py                entry point: scenarios | compare | metrics | economics | gate | ab | traps
    confidence.py              the comparator in two modes (service, experiment) and the correctness rule
    scenarios.py               the seeded generator, the noise model and the seven scenarios
    metrics.py                 confidence metrics, per field, tiny-n flag, Wilson interval, data quality
    economics.py               workload, risk, break-even, sensitivity
    gate.py                    condition gates, candidate gates, ILLUSTRATIVE business thresholds
    ab_noise.py                seeded repeats, noise band, verdict
    report.py  common.py       table and CSV output; paths and exit codes
    generate_data.py           write or --check data/
    capture_expected.py        regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py         112 unittest tests
```

Everything in `data/` is generated: `generate_data.py` reproduces it exactly, and a test fails when it drifts. Nothing is generated when you run the tools, except that Python may leave `__pycache__` folders; set `PYTHONDONTWRITEBYTECODE=1` to avoid them.

## Run the checks

```
python3 -m unittest discover -s tests -v
python3 tools/capture_expected.py --check
python3 tools/generate_data.py --check
```

Expected: `Ran 112 tests ... OK` (about 6 seconds), then `PASS`, then `PASS: data/ is up to date`. One test fails when `EXPECTED_OUTPUT.md` is out of date, so the output shown in [[9. Live Demo: The Confidence Economics Demo Repo]] is checked mechanically.

## How the demo maps to production

The demo is a model of the rules, not a copy of the code. Production paths are relative to the workspace root, or to the service repository where stated.

| Demo | Production | Same idea | Difference |
|---|---|---|---|
| `tools/confidence.py`, mode `service` | `app/pipeline/confidence/comparison.py` in the service repository (`compare_field`, `classify_confidence`, the canonical and normalised helpers) | Order: both empty, exact, canonical, normalised make HIGH; fuzzy at or above 85 and none make LOW; fuzzy never makes HIGH | Production adds a kana fold applied before both tiers, middle-dot and time-of-day rules, a two-digit-year expansion that depends on today's date, and a fixed list of name fields (the demo has one invented name field). Production uses `rapidfuzz` token-sort ratio, the demo `difflib`; the tier decision is the same because fuzzy is LOW either way |
| `tools/confidence.py`, mode `experiment` | `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` (`compare_value`, `canonicalize`, `score_document`) | Exact and canonical make HIGH, everything else is `none` and LOW; no fuzzy score | Production takes the name-field and middle-dot lists from the evaluation policy; the demo hard-codes one name field and no middle-dot rule |
| `score_against_truth` in `tools/confidence.py` | The correctness rule of the evaluation policy: canonical equality of the primary value with ground truth (`docs/guide/metrics-and-privacy.md`) | Correctness never uses the normalised tier, so a value that agrees only through the normalised tier can be HIGH and wrong | Production applies the policy's field rules (name, middle dot, lists); the demo applies the canonical rules of its own comparator |
| `confidence_metrics` in `tools/metrics.py` | `evaluate_confidence_rows` in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` | Same keys and denominators: HIGH coverage, LOW coverage, HIGH precision, escaped HIGH-wrong over all rows, LOW error recall over all wrong rows, LOW false positive rate over LOW rows, the HIGH split into non-empty and empty predictions | Production returns `0.0` for an undefined rate (page 4); the demo returns `0.0` too but also lists the undefined names and prints `n/a`. Production also has the `exact_*` variants of precision, escaped rate and recall; the demo does not |
| `summarize` in `tools/metrics.py` (blank-cell and accuracy lines) | `aggregate_documents` in the same file (`coverage.missing_prediction`, `coverage.hallucinated_non_null`, `quality.*`) | Missing prediction over non-empty truth; invented value over blank truth | Production has more (macro averages over documents, normalised and fuzzy accuracy, presence precision, recall and F1, empty-document coverage); the demo prints two coverage figures and accuracy |
| `per_field`, the tiny-n flag and `wilson_interval` | The UAT snapshot's `field_statistics.csv` (LOW over HIGH plus LOW, per form-field pair; `uat-confidence.md`) and the rule "show the count next to the rate" | Per form-field pair, count beside the rate | The star at 30 rows is a demo choice (the repository only says to print the count). Production has a Wilson interval, but for exact accuracy, not for per-field LOW rates |
| `pool_rows` | The pooling of counts across repeats in `build_condition_summary` (`ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`) | Pool the counts, then divide; never average rates | The demo pools rows; production pools stored run counts from MLflow |
| `gate.py` condition gates | The defaults of `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py` and `build_condition_summary` | The same nine modelled limits: three repeats, mean accuracy at least 0.90, worst repeat at least 0.87, range at most 0.03, HIGH precision at least 0.96, escaped HIGH-wrong at most 0.04, LOW error recall at least 0.20, missing validator output zero, confidence coverage 1.0; statuses eligible, provisional, blocked | Production also gates mean latency (default 8.68 s), retries (default 0) and "all repeats finished"; the demo lists them as SKIP and uses the option names, not the gate names. Production counts missing validator output in cells (rows without a validator reading), the demo counts documents. Production coverage is confidence rows over fields evaluated; the demo's coverage gate is trivially 100 percent. A failed repeat makes production `blocked` even with fewer repeats than required. Exit codes: production `0` only for eligible and `1` otherwise; the demo uses `3` for provisional |
| `gate.py` candidate gates and `tools/ab_noise.py` | `docs/guide/metrics-and-privacy.md` ("Gates for a candidate fix"), the BU Bugfix agent, phase 2 (`.github/agents/bu-bugfix.agent.md`), and the ticket checklist (`case.py plan`, `case.py step`) | Gates against the worst baseline run; staged 1 + 1 then 3 + 3; a failed gate means another lever or an owner-accepted trade-off; inconclusive means measure more | **No production code computes this verdict.** In production the gates are applied by the agent and the owner and recorded in the case. The demo automates the logic and adds rules of its own: the min-to-max band as the noise band, `WITHIN_NOISE` for a violation smaller than the baseline spread, and exit code 3. The repository does not record a numeric noise threshold |
| `tools/economics.py`, `economics_params.json` | **No production equivalent** | The model of page 5: review hours, silent wrong values, break-even | The repository measures rates; minutes, costs and capacity come from the business owner. All demo parameters are ILLUSTRATIVE and fictional. The threshold decision record in [[Appendix A: Templates]] is the production-side artifact |
| `tools/scenarios.py` | **No production equivalent** | Seeded, paired scenarios that change one thing | Production noise is real model non-determinism on real documents, run through `repeat_condition.py` and `run_json_confidence.py` ([[Appendix C: Command Reference]]). The demo's noise is independent per cell and field |
| `run_demo.py traps` | **No production equivalent** | The denominator traps of page 4 | The rule lives in the metrics guide; the UAT snapshot computes the rate per form-field pair |
| `gates.json`, section `business_thresholds_ILLUSTRATIVE` | **No production equivalent** | A form-wide limit and a per-field limit side by side | The repository sets no LOW-rate limit. Business thresholds are an owner decision |
| `data/baseline_cells.csv` | The confidence results of a run (`confidence_results.json`) plus a two-row-header ground-truth CSV | One row per field per document with both readings and the truth | The demo file is flat and synthetic, one row per cell |
| `tests/test_demo.py` | The test suites of `ocr_eval_mlflow` (`docs/maintenance.md`) | Tests pin the rules | The demo tests also check that `EXPECTED_OUTPUT.md` is current. They say nothing about the production code |

Not in the demo at all: the UAT capture, validation and review-queue scripts, the MLflow store, the matrix and factor runners, lane B and its override, review images, the validator on-boarding steps, the config snapshot and model checks. They are in [[Appendix C: Command Reference]] and [[7. Changing Confidence Safely]].

## Differences and limits of the demo

- **All rates come from invented noise.** They show how the formulas behave, not how any real form or model behaves.
- **The comparator omits rules the synthetic fields do not need** (kana folding, middle-dot unification, time of day, two-digit years). Two-digit years are left out because they depend on the date and would break determinism. Real LOW rates on real forms depend on those rules.
- **Escaped HIGH-wrong in service mode comes from two sources.** In the baseline, 7 rows: 3 agree only through the normalised tier (strict mode makes them LOW) and 4 are exact agreements on a wrong value. Whether a case-only difference is "wrong" for the consumer is a business question; the demo follows the repository policy.
- **The per-field table lists only the eight demo fields.** A cells file with other field names scores correctly overall but its per-field table is empty (all `n/a`). See "How to adapt it" below.
- **The economics use one flat cost per wrong value and one flat time per reviewed cell.** Real costs are per field, and reviewers fix less than every error (`share_of_wrong_fixed_by_reviewer`, shipped as 1.0).
- **Eight fields and 60 documents is a small sample on purpose.** An A/A check can separate by chance (about 1 in 10 with 3 + 3 repeats, according to the demo README). The seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds. More repeats widen the min-to-max band; more documents narrow the noise (Exercise 5).
- **A PASS is not approval.** There is no latency, no per-document review and no real-job check in the demo.
- **Input checks are minimal.** `--docs` below 1, a negative `--counts` value, all-zero counts, `economics --comparator` and a cells file with a missing required column (the `layout` column is required) all stop with a one-line message and exit code 2. Beyond those checks the demo trusts its input; a production tool would validate more.

## How to adapt it to your own data

First decide what you want, because the safe paths and the unsafe path differ.

| You want | Safe path | Steps |
|---|---|---|
| The metrics of your own outcome counts | Numbers only. No values enter the demo | Count the four outcomes per form-field pair with the production tools in your private runtime area. Then run `python3 tools/run_demo.py metrics --counts <HIGH-correct> <escaped HIGH-wrong> <false alarm> <caught error>` once per pair. The command prints every rate with its numerator and denominator |
| The price of your own rates | Numbers only | Copy the demo folder to a private place. In the copy, edit the rates under `worked_example` in `economics_params.json` and the parameters under `parameters` with the numbers the business owner gives you. Run `python3 tools/run_demo.py economics --source worked-example` in the copy. The output says ILLUSTRATIVE; do not paste it as a result without the owner's parameters. Record the decision with the template in [[Appendix A: Templates]] |
| The verdict logic on your own run summaries | Numbers only | Not supported by a command: `ab` generates its own cells. Keep the written rules of [[7. Changing Confidence Safely]] and [[Appendix E: Threshold and Gate Rules]] and apply them to your condition summary |
| A cells file with your own field names | Only with values that are not customer data (for example values you invented to mimic the formats) | See below |

**Format of a cells file** (UTF-8 CSV, one header row, one row per cell). All six columns are required, even when you have one layout:

| Column | Content |
|---|---|
| `doc` | An anonymous document id |
| `layout` | A layout label (any text, for example `A`). The reader requires the column; only the built-in `traps` view, which uses generated data, groups by it |
| `field` | The field name |
| `primary` | The primary reading (empty text for a missing value) |
| `validator` | The validator reading |
| `truth` | The ground-truth value (empty text if the field is blank) |

A missing value and an empty value are the same reading. Score it with `python3 tools/run_demo.py metrics --cells-csv <file> [--comparator experiment]`. The command prints counts and rates, never the cell values. A file with 9 cells and three invented field names printed `Four outcomes: HIGH-correct 6 | escaped HIGH-wrong 1 | false alarm (LOW, primary right) 2 | caught error (LOW, primary wrong) 0` in the service mode; its per-field table was empty, which is the limit above.

**Per-field table for your own fields.** The per-field table of `run_demo.py` is fixed to the eight demo fields, and the scenario module refuses field names it has no noise rates for, so editing the field list alone breaks the demo. Use the functions directly, from the demo folder:

```
import sys
sys.path.insert(0, "tools")
from pathlib import Path
from generate_data import read_cells_csv
from metrics import per_field, score_cells

rows = score_cells(read_cells_csv(Path("my_cells.csv")), "service")
for name, s in per_field(rows, ["invoiceNo", "total", "note"]).items():
    print(name, s["confidence.rows"], s["count.low_total"], s["count.high_wrong"], s["count.low_wrong"])
```

Each line prints the field, its rows, LOW rows, escaped HIGH-wrong rows and caught errors. The summary dictionary has every metric key (`confidence.high_precision` and so on).

**Name fields.** The canonical step removes internal whitespace only for the fields in `NAME_FIELDS` in `tools/confidence.py` (one invented field in the shipped file). Put the name fields of your own forms there, in a copy, and keep the rule symmetric (both sides).

Four rules when you adapt it:

1. **Change the demo, not the question.** If a rule of your comparator is missing in the demo, say so next to the number; do not tune the data until the demo agrees with production.
2. **Keep every denominator printed.** A rate without its count is the mistake the demo exists to prevent.
3. **Keep the gates honest.** The verified gates mirror defaults of a tool; if the tool changes, change `gates.json` in your copy and say so. Business thresholds are the owner's: replace the ILLUSTRATIVE ones only with an approved decision record.
4. **Keep the expected-output check.** After an intentional change, run `python3 tools/capture_expected.py` in your copy, read the diff, and keep `--check` in your routine.

## Never load real documents

Do not put real documents, real extracted values, real ground truth, customer identifiers, ticket ids, job ids or secrets into the demo folder, a cells file in it, or a page of this series.

- `compare` prints the reading pairs it is given, in clear (`repr` of each value). Only the synthetic pairs of `data/compare_pairs.csv` belong there.
- A cells file holds the values on disk. The folder is meant to be copied and shared; a real file in it travels with every copy and can be committed by mistake.
- `metrics` and `traps` print counts only, but the file you pass them is still the data.
- Customer data (inputs, ground truth, predictions, evidence) stays in the git-ignored runtime and case folders, and counts, hashes and field names are what leave them. That is the same rule as the rest of the workspace ([[Appendix G: Common Mistakes]]).

When you need numbers from real data, compute the counts in the private area and carry only the counts across.

## Data note

Every value in the demo is invented. Field names, documents, layouts, names, hospital names, amounts and ids are synthetic, generated from small word lists with a fixed seed. Every economics parameter and every business threshold is ILLUSTRATIVE and fictional. The verified gates are defaults of a production tool, labelled as such in `gates.json`. Do not replace them with real data, and do not paste output from your own workspace into the demo or into these pages.

---

Related: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix C: Command Reference]] | [[5. From Metrics to Review Workload and Risk]]

Back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 5, 6, 7, 9 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
