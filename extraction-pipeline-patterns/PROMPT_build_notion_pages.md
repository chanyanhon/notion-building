# PROMPT: Build the "Extraction Pipeline Patterns" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First". The presentation is for AI engineers who build and tune an LLM-based document extraction pipeline, for PMs and BU liaisons, QA engineers, reviewer managers, the director who owns the quality and review budget, and new engineers. It explains the parts of the pipeline (lanes, profiles, regions and crops, hints, postprocess rules, the validator), the order in which to pull the levers (cheapest first), how to measure every document instead of the reported one, an escalation loop for hard fields, and how to stop. It includes a live demo of a synthetic lever simulator; every effect size in the demo is invented and labelled SIMULATION.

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
Home: Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First
  1. Why Tuning an Extractor Goes Wrong
  2. Core Idea: Pull the Cheapest Lever First and Measure Every Document
  3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules
  4. Regions, Crops and Resolution
  5. Prompts and Hints: What Works and What Does Not
  6. Post-Processing Rules: The Deterministic Lever
  7. The Escalation Loop: Seeing What the Model Sees
  8. Case Studies: Levers That Worked, Failed or Shipped Nothing
  9. Live Demo: The Lever Simulator Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Post-Processing Rule Catalogue
  Appendix E: Lever Decision Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First |
| 1 | 1. Why Tuning an Extractor Goes Wrong |
| 2 | 2. Core Idea: Pull the Cheapest Lever First and Measure Every Document |
| 3 | 3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules |
| 4 | 4. Regions, Crops and Resolution |
| 5 | 5. Prompts and Hints: What Works and What Does Not |
| 6 | 6. Post-Processing Rules: The Deterministic Lever |
| 7 | 7. The Escalation Loop: Seeing What the Model Sees |
| 8 | 8. Case Studies: Levers That Worked, Failed or Shipped Nothing |
| 9 | 9. Live Demo: The Lever Simulator Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Post-Processing Rule Catalogue |
| A5 | Appendix E: Lever Decision Rules |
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
- Tags (only if properties are supported): `OCR`, `Extraction`, `Prompt tuning`, `Pipeline levers`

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
4. Mermaid code blocks exist on pages 2, 3, 4, 6, 7, 9 and A5, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 4, 6, 7, 9 and A5), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First

# Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who build and tune LLM-based document extraction, PMs and BU liaisons, QA, reviewer managers, and the director who owns the tuning budget
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A field that is read wrongly can be fixed at six levels (a hint, a deterministic rule, a crop or resolution change, a second reading lane, a different model, or code), each level costs more and touches more fields than the one before, so you pull the cheapest lever first, measure every document after every change, and stop by a rule instead of by fatigue.

## Who this is for

You may recognise these problems:
- You tune a field by rewording the prompt, the reported document gets fixed, and three other documents quietly get worse.
- The same lever is tried five times with slightly different wording, and nobody wrote down what was already tried.
- A bug is "fixed in config" but the behaviour lives in code, or the other way round, and the timeline estimate was wrong.
- Each form is tuned in isolation, so the same mistake (a crop calibrated on one layout) appears again on the next form.
- One run looked like a win, the next run did not, and nobody knew how large the normal run-to-run noise was.
- There is no rule for when to stop: a handwriting limit of the model gets another week of hints.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, one of 4, 5 or 6 (your choice), 7 in short form, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (3 min), page 2 (5 min), page 3 (6 min), one of pages 4, 5 or 6 in short form (5 min), page 7 in short form (3 min), page 9 shortened to three demo commands (5 min), page 10 (3 min). That is 30 minutes. Choose page 4 for a talk to engineers who own crops, page 5 for prompt owners, page 6 for people who maintain rules. The extended path adds the full versions: page 4 (8 min), page 5 (8 min), page 6 (8 min), page 7 (8 min), page 8 (10 min) and the rest of page 9 (10 min in full), about 69 minutes in total for all ten pages, plus the exercise in Appendix F.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | Why does tuning have a method and a stop rule, and what does a stop cost or save? | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[1. Why Tuning an Extractor Goes Wrong]], [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] |
| PM or BU liaison | What does "config only" versus "code" mean for the timeline and for the next deployment? | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | Which lever do I pull first, and how do I know it worked? | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]], [[7. The Escalation Loop: Seeing What the Model Sees]], [[Appendix E: Lever Decision Rules]] |
| QA | How do I see a per-document regression that the average hides? | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix A: Templates]], [[Appendix G: Common Mistakes]] |
| Reviewer manager | Which levers reduce LOW, and which can quietly raise it? | [[6. Post-Processing Rules: The Deterministic Lever]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]], [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] |
| New engineer | Where does each lever live in the repository? | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[4. Regions, Crops and Resolution]], [[Appendix H: Demo Repo Location and Mapping to Production]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Tuning an Extractor Goes Wrong]] | The five classic failures, each with a short anonymised story | 3 min |
| 2 | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | The lever ladder, the stop rule, a symptom-to-lever table | 5 min |
| 3 | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | Lanes, bundled profiles, feature configs, merge semantics, config versus code | 6 min |
| 4 | [[4. Regions, Crops and Resolution]] | Segmentation modes, band edges, layout variants, the empty-versus-wrong signature | 8 min |
| 5 | [[5. Prompts and Hints: What Works and What Does Not]] | Hint structure, general wording, contagion, A/A control, hint drift | 8 min |
| 6 | [[6. Post-Processing Rules: The Deterministic Lever]] | Rule families, per-lane placement, traps, rule versus hint | 8 min |
| 7 | [[7. The Escalation Loop: Seeing What the Model Sees]] | The diagnostic probe loop, rounds, observer effect, stop and ask rules | 8 min |
| 8 | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | Eight or more cases and a case index | 10 min |
| 9 | [[9. Live Demo: The Lever Simulator Demo Repo]] | A runnable synthetic simulator of the levers and their side effects | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules and a one-page lever checklist, no tooling needed | 3 min |
| A | [[Appendix A: Templates]] | Lever plan, hint record, probe round log, regression table, verdict | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions | reference |
| C | [[Appendix C: Command Reference]] | Real production commands and demo commands | reference |
| D | [[Appendix D: Post-Processing Rule Catalogue]] | Every rule type with parameters, an invented example and its trap | reference |
| E | [[Appendix E: Lever Decision Rules]] | Entry and exit conditions per lever, stop and ask list | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the simulator | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Simulator layout and how it maps to the real code | reference |

## Ground rule for this document

This document contains no customer data. Only folder names, script names, field descriptions, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, account IDs, host names, bucket names or secrets when you edit it. Cases are told as letters (Case G and so on) with generic descriptions. Hint wording shown here is invented: real hint text names real document content and must not be copied into this document. Every effect size produced by the demo is a SIMULATION with invented parameters. Counts from real runs are labelled as one case and are never a promise for the next case.

## Companion presentations

- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains how a result becomes trustworthy: frozen ground truth, denominators, staged repeats and gates. This document uses those gates and does not repeat them.
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains how a bug report becomes a traced, planned and reviewed fix. The lever order in page 2 is Phase 1 of that workflow.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains what HIGH and LOW mean and what a lever does to the review queue. Page 6 and page 8 touch it; it owns the metrics.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the service code, the profiles, the mirrors and the cases live, and who may change them.

This document is about one question: which lever, in which order, with which evidence.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the symptom table in it, then the stop rule.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about a rule type, prefer [[Appendix D: Post-Processing Rule Catalogue]]; for lever order and stop rules, [[Appendix E: Lever Decision Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are the service code under `OCR_AWS/vision-document-ocr-service/app/pipeline/` (`service.py` for lane and merge logic, `features/extraction.py` for the dual-lane run, `postprocess_engine.py` for the rules, `pdf_segmenter.py` for crops, `resources/bundled_profiles/` and `resources/feature_configs/` for configuration), `ocr_eval_mlflow/docs/field-diagnostic-probe.md` and `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` for the probe, and `.github/agents/bu-bugfix.agent.md` for the lever order and stop rules. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, thresholds, rule types or effect sizes that are not in those files. Field counts, crop counts and rule counts change with every ticket: re-count them in the current profiles before quoting them. Never write document values, job IDs or secrets into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Tuning an Extractor Goes Wrong

# 1. Why Tuning an Extractor Goes Wrong

Navigation: Previous: [[Home]] | Next: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]]

---

**Time:** 3 minutes.
**Say this:** "Nobody tunes badly on purpose. The five failures on this page all feel like progress while you are doing them. The reported document gets better, the run looks good, and the problem shows up a week later in somebody else's document. The rest of this talk is the method that prevents it."

## The situation

A pipeline reads a form with a language model and returns fields. A business user reports that one field on one document is wrong. An engineer opens the profile, finds the hint for that field, changes a sentence, runs the document, sees the right value, and opens a pull request. This is the normal path. It works often enough to feel safe, and that is exactly why the same five failures keep coming back.

## Failure 1: Fix the reported document, break others

The reported document is one sample. A change that fixes it is a change that moved the reading of one field on one image. Whether it moved other fields on other images is a separate question that nobody asked, because the reported document is the only one in front of you.

**Vignette (Case AA, one case).** A date field with a crossed-out entry and a small correction under a stamp was read wrongly. The first idea was a rule added to the whole-page prompt. On the reported document it scored 0 of 5, so it did not even fix the case, and in the same run about 74 unrelated cells changed their reading. Both facts were visible only because the whole set was run, not just the reported document. The rule was rejected.

Why the other cells moved: a prompt is one text. At temperature 0 the model still regenerates the whole answer from the whole text. Change a sentence about one field and every field is generated again from a slightly different context. Page 5 covers this contagion in detail.

## Failure 2: Prompt wording roulette

When a hint does not work, the next idea is another wording. Then another. Each attempt takes a few minutes and feels cheap. Three things go wrong:

- Each wording is judged on one run, and one run is noise. In one documented case the same hint scored 15 of 16 in one session and 6 of 16 in another.
- Nobody records which wordings were tried, so the same idea comes back under different words.
- Wording is the one lever that cannot fix perception. If the model cannot see a thin stroke at the current resolution, a more polite sentence does not help.

**Vignette (Case AC, one case).** A cursive digit in a date of birth was read as a different digit in about half of the runs on the whole-page lane. Hint-only rounds were worse than the baseline. The field was fixed by a 300 DPI crop, with no change to the wording; the crop read it correctly in every one of the 20 runs of that test. The lever was resolution, and the hours spent on wording were wasted.

## Failure 3: Fixing in the wrong layer

A symptom can be owned by five different layers: the hint, a deterministic rule, the crop, the lane merge, or the model. If you fix a format problem with a hint you get a lever that works on most documents and quietly fails on the rest. If you fix a null that came from the merge with a better crop, nothing changes at all.

**Vignette (Case AE, one case).** A small mark was wrong on a customer image. A second lane with a high-resolution crop already existed. The crop ran and returned nothing, but the merge kept the whole-page value, which was wrong. More hints and a better crop could not help, because the cause was the merge rule: the second lane's null did not replace the first lane's value. The fix was code, and the current merge lets the second lane win even when it returns null (page 3). Config alone was not enough.

## Failure 4: No baseline noise

Run the same document with the same profile twice. The two outputs are usually not identical, because the provider and the model are not perfectly deterministic. If you never measured this spread, every difference between a baseline run and a candidate run looks like an effect.

**Vignette (Case AB, one case).** In one test, rewording a row that had nothing to do with the target field moved the count of wrong-but-HIGH values to 14, 14 and 17 across three repeats, against 12, 13 and 13 for the untouched baseline. A change that "does nothing" produced a movement as large as many real fixes. A candidate must be compared with the spread of repeated baselines, not with one baseline run. This repeated no-op comparison is called an A/A control (page 5).

## Failure 5: No stop rule

Some fields are limited by what the model can read. A narrow handwritten character, a dropped stroke, a 5 that looks like a 6. Without a rule that says "stop and ask", the work continues: one more hint, one more model, one more crop. Each round costs time and each win is one lucky run.

**Vignette (Case B and Case D).** In Case B, every allowed lever failed on a handwritten name that was one character short. A different model read the reported document correctly, but 7 of 13 release documents got worse, so the gate failed and nothing shipped. In Case D, a single-field change could not beat the human baseline on a handwritten surname, and the owner decided to leave the field to a later verifier design and let the LOW flag route it to review. Stopping was the right outcome in both.

## What these five have in common

| Failure | The hidden assumption | What the method adds |
|---|---|---|
| Fix the reported document, break others | One document is enough evidence | Measure every document, list every regression by name |
| Wording roulette | A new wording is a new experiment | Record every attempt; judge on repeats, not one run |
| Wrong layer | Every symptom is a prompt problem | A symptom-to-lever table; cheapest lever that can reach the cause |
| No baseline noise | The baseline is a single number | Repeat the baseline and use its spread |
| No stop rule | More effort always helps | Stop after a fixed number of rounds and ask the owner |

## How to notice that you are in one of them

| Sign in the work | Probably failure |
|---|---|
| "It works on the reported document" is the only evidence in the pull request | 1 |
| The third wording of the same hint is being tried | 2 |
| The fix needs a longer and longer explanation of why the model "should" obey | 2 or 3 |
| A crop was added and some fields are now empty on one kind of scan | 3 |
| The candidate is compared with one baseline run | 4 |
| Everyone agrees the field is "almost there" after the second week | 5 |

## Key takeaways

1. Fixing the reported document is a hypothesis; the proof is every other document staying the same or better.
2. A wording change is the cheapest lever and also the one that touches the most fields and is the least repeatable.
3. A symptom has an owning layer; a lever in the wrong layer does nothing or does damage.
4. Measure the noise of the baseline before you believe a difference.
5. "Stop and ask" is a result, not a failure: a limit of the model is information for the owner.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]]

Navigation: Previous: [[Home]] | Next: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Pull the Cheapest Lever First and Measure Every Document

# 2. Core Idea: Pull the Cheapest Lever First and Measure Every Document

Navigation: Previous: [[1. Why Tuning an Extractor Goes Wrong]] | [[Home]] | Next: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]]

---

**Time:** 5 minutes.
**Say this:** "There are six levers. They are ordered by cost, by how many fields they touch, and by how hard they are to undo. You start at the top, you stop as soon as a lever works for every document, and you never judge a lever by the document that was reported. Then you stop by rule."

## The lever ladder

The order below is the order in the repository's bug-fix procedure (the agent file for BU bugs): prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code. Before any lever, run the free checks: read the logs, compare the deployed config with git, check that the job and the image really show the field the report describes, and run one document as a smoke test.

```mermaid
flowchart TD
  F["Free checks: logs, config diff, is the image the right one"] --> L1
  L1["1. Hint or prompt: one text, touches many fields"] --> L2
  L2["2. Postprocess rule: deterministic, format only"] --> L3
  L3["3. Crop, region or DPI: changes what the model sees"] --> L4
  L4["4. Second lane: separate reader for a few fields"] --> L5
  L5["5. Model or reasoning effort: affects every field"] --> L6
  L6["6. Code: merge, contract, new rule type"]
  L1 -.->|stop when it works for every document| S[Stop and verify]
  L2 -.-> S
  L3 -.-> S
  L4 -.-> S
  L5 -.-> S
  L6 -.-> S
```

The ladder is a default, not a law. If the symptom is clearly a format problem (a full-width bracket where half-width was wanted), go straight to the rule; do not first try a hint. The table below says which layer owns which symptom.

## What each lever costs

| # | Lever | Where it lives | Blast radius | Undo | Typical cost |
|---|---|---|---|---|---|
| 1 | Hint or prompt text | Bundled profile (`hints`, or the user prompt for whole-page profiles) | Whole-page prompt: every field of that call. Crop hint: only the crop's fields | Config push | Minutes to write; needs repeats to judge |
| 2 | Postprocess rule | Bundled profile (`postprocess_rules`) | Only the fields the rule names, in the lane or validator that holds the rule | Config push | Cheap, deterministic, no variance |
| 3 | Crop, region, DPI | Bundled profile (`layout`) | The fields of that region | Config push | Latency grows with each extra crop at higher DPI |
| 4 | Second lane | Feature config (`secondary_profile_id`, `secondary_override_fields`) plus a second profile | Only the override fields; every other field is untouched by construction | Remove two keys | Another model call per crop, run concurrently |
| 5 | Model or effort | Feature config or profile `runtime` | Every field of the form and of the lane | Config push | Needs owner approval and a full-set run |
| 6 | Code | Service repository | Every form that uses the code path | Revert and redeploy | PR, tests, deployment, then config |

Reading the table: lever 1 on a whole-page prompt looks cheap and has the widest radius. Lever 4 looks expensive and has the narrowest radius. "Cheapest" means cheapest to try and to undo with the least collateral, not the quickest to type.

## Which layer owns this symptom

| Symptom | Likely bucket | First lever to try |
|---|---|---|
| The right characters but a wrong format (width, brackets, spaces, a trailing mark) | Postprocess | Rule (lever 2) |
| Era text converted to a year wrongly, but the era marker was read | Postprocess | Era conversion rule (lever 2) |
| A mark or checkbox is read empty on one scan, correct on another | Resolution or crop | Crop at higher DPI (lever 3 or 4) |
| Empty value with HIGH confidence only on one layout variant | Crop miss | Move the band edge, check every layout (lever 3) |
| A value is right on the whole page and wrong after a second lane was added | Merge or crop | Check crop height first, then the merge rule (levers 3 and 6) |
| The field reads another field's content (right text, wrong place) | Hint | A positional hint (lever 1) |
| Two fields contradict each other by layout | Postprocess | A conditional rule that reads another field (lever 2) |
| The consumer needs a list or a different type, the value is right | Contract | Shape at the API boundary behind a config key (lever 6) |
| Handwriting is misread after crop, DPI and two hint attempts | Model limit | Escalation loop (page 7), then stop and ask |
| The report does not match the image or the form has no such field | Data or scope | Stop; ask the reporter or the owner |

## Measure every document

A lever is accepted on the evidence of every document in the set, not the reported one. The routine is:

1. Run a baseline and a candidate on the same frozen set, in the same time window, interleaved.
2. Read the target field first, then the whole form, then the other fields against the spread of repeated baselines.
3. List every document where the target field got worse, even if the average improved, and name it.
4. A regression that is accepted must be a written decision by the owner, not a silent drop.

Page 7 and Appendix E give the details; the gates and staged repeats are defined in "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

**Worked example (Case AG, one case).** A lever that returned both circled days on a table of days raised the correct reads on the main test from 12 or 13 to 19 of 21. The aggregate looked like a clear win. The per-document list showed one document with a different printed layout that had got worse, because its table sat at a different height than the crop assumed. The release went ahead with that regression accepted in writing. Without the list, nobody would have known which document paid for the gain.

## The stop rule

Do not tune forever. Three rules from the repository, in plain words:

- **Rounds.** The diagnostic loop on page 7 runs at most 3 rounds. The user is told at the start of each round. After 3 rounds, or earlier when the cause is outside wording (the merge, the validator, a different model), the result is recorded as a negative result and the user is asked what to do: keep it as a known failure with LOW confidence, change the lever, or ask the owner about a model change.
- **Staged repeats.** Run the baseline once and the candidate once first. If the first pass shows no improvement or an obvious gate failure, stop and go to the next lever. Only if it improves do you audit it and run the extra repeats (3 baseline plus 3 candidate). Never launch 3 plus 3 automatically.
- **Convergence for onboarding a form.** At the time of writing, form iteration stops when exact accuracy exceeds 95 percent, or when 3 consecutive iterations, each using a genuinely different approach, each gain less than 2 percentage points. Repeating the same approach twice does not advance the count.

## Why not start with the strongest lever?

A new model or a code change can fix more. It can also move every field and needs owner approval, a full-set run and a deployment. In one documented case a model swap fixed the reported document and regressed 7 of 13 release documents (Case B). In another, the same swap resolved a perception problem that nothing else touched. The ladder does not forbid lever 5. It says: do not skip levers 1 to 4 when they could work, and do not pull lever 5 without measuring every document.

## Key takeaways

1. Six levers, ordered by cost, blast radius and reversibility: hint, rule, crop, second lane, model, code.
2. "Cheapest" is not "fastest to type"; a hint on a shared prompt is cheap to write and wide in effect.
3. Use the symptom table to pick the owning layer before you touch anything.
4. Accept a lever only on every document, with every regression named and any accepted one written down.
5. Stop by rule: 3 rounds, staged repeats, and a written negative result.

---

Related: [[1. Why Tuning an Extractor Goes Wrong]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[1. Why Tuning an Extractor Goes Wrong]] | [[Home]] | Next: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules

# 3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules

Navigation: Previous: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[Home]] | Next: [[4. Regions, Crops and Resolution]]

---

**Time:** 6 minutes.
**Say this:** "Before you pull a lever, know where it lives. A lane is one run of the same service class with one profile. A profile is one JSON file with nine keys. A feature config switches a second lane on with two keys. The merge is code, and its null rule decides whether a crop miss is silent or loud. Config or code: if it is in the JSON it is config, if it is in the merge or the rule engine it is code."

## The pieces

| Piece | What it is | Where it lives |
|---|---|---|
| Lane | One run of the extraction service over the whole input, driven by one bundled profile | `app/pipeline/service.py` (class `ConfigurableSegmentedGeminiV3Service`) |
| Lane A (primary) | The form's main profile. For most forms in the repository it is whole-page (one model call per page); some forms are segmented into regions | `resources/bundled_profiles/` |
| Lane B (secondary, optional) | A second profile of the same class that reads only a few high-resolution crops and only a few fields | A separate bundled profile; switched on in the feature config |
| Validator | A second reader that re-reads the document with the same bundle and its own model; it feeds the HIGH and LOW decision | `app/pipeline/features/confidence.py` |
| Feature config | One JSON per country and form per feature: names the profile, model, effort, and optional second lane | `resources/feature_configs/<country>#<form>/` and a database item with the same shape |
| Postprocess rules | An ordered list of deterministic rules inside each profile | `postprocess_rules` in the profile; engine in `postprocess_engine.py` |

A lane is not a different program. Lane A and Lane B are the same service class, built twice, with different bundles, models and settings.

## What a bundled profile contains

Every bundled profile is one self-contained JSON file. At the time of writing there are 25 bundled profiles (15 segmented and 10 whole-page), and every one has these nine top-level keys (two of them also carry an `evaluation` key). Counts change; re-count before quoting them.

| Key | What it holds | Lever it belongs to |
|---|---|---|
| `profile` | Profile id, description, pipeline group (`whole_document_llm` or `segmented_llm`), form name | none |
| `runtime` | Model, reasoning effort, image detail, temperature, minimum fields per segment | model or effort |
| `postprocess` | A switch for contract-model normalisation (the rules engine is the real postprocess) | rule |
| `schema` | The ordered list of fields with name, type and description; builds the structured response | prompt (descriptions are sent to the model) |
| `postprocess_rules` | Ordered list of `{type, fields, params}` | rule |
| `layout` | Grid or custom regions with normalised boxes and DPI; empty for whole-page profiles | crop |
| `hints` | Per segment, per field hint text; empty for whole-page profiles | hint |
| `prompt` | System prompt, optional whole-page user prompt, instruction lines, segment header template | prompt |
| `features` | Embedded defaults for extraction and confidence-validation features | model or effort, review regions |

Two facts that matter for tuning:
- **Whole-page mode is detected, not declared.** A profile is whole-page when it has no segment hints and has a prebuilt user prompt. In that mode the user prompt is sent as is, so the per-field text lives inside that prompt, and the diagnostic probe of page 7 cannot work on it.
- **The keys under `hints` decide which fields a segment is asked for.** Removing a hint key removes the field from that segment's output at once.

For segmented profiles the user prompt is assembled from the instruction lines, a fixed "fields to extract" marker, and for each field its name followed by its hint, or a fallback sentence if there is no hint.

## How the second lane is switched on

Lane B is switched on by two keys in both feature configs (extraction and confidence validation): `secondary_profile_id` and `secondary_override_fields`. The list in the confidence config must equal the list in the extraction config. Remove both keys and the form is single-lane again, with the old code path unchanged. Both keys are config, so adding or removing a second lane is a config change, not a code change.

## The run and the merge order

```mermaid
flowchart TD
  I[Input image or PDF] --> A["Lane A: whole page or bands"]
  I --> B["Lane B: crops at higher DPI"]
  A --> RA["Lane A own postprocess rules"]
  B --> MB["Merge crops inside Lane B: first non-null wins"]
  MB --> RB["Lane B own postprocess rules"]
  RA --> M["Merge: Lane B value replaces Lane A for override fields"]
  RB --> M
  M --> OUT["Fields to consumer"]
  M --> V["Validator: re-read with its own rules, then compare"]
  V --> L["HIGH or LOW per field"]
```

In words, as the code does it today:

1. Both lanes run concurrently, so the wall time is about the slower of the two, not the sum.
2. Each lane applies **its own** postprocess rules to its own raw values **before** the merge. A rule that exists only in Lane A's profile does nothing for a value that Lane B produced.
3. The override scope is the `secondary_override_fields` list; if the list is absent, all schema fields of the second profile.
4. For each field in scope, Lane B's value replaces Lane A's value, **even when Lane B returned null**. Keys outside the scope are never touched.
5. Failed-crop protection: if the model call for a crop raised an error, the fields of that crop are protected. For them only a non-null Lane B value is applied; a null never clears Lane A, because a failed call is not "the cell is empty".
6. Inside one lane, several segments are merged differently: the first non-null value in segment order wins; a field is null only if every segment returned null. Overlapping bands therefore let an earlier band win when both read something.

The validator also applies its bundle's postprocess rules, so the primary reading and the validator reading are put in the same format before comparison. A Lane B field has its own second validator run on the same crops. Confidence itself belongs to "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk".

**Why the null rule matters (Case AE).** An older merge applied only non-null overlay values. Then a crop that ran, returned nothing and was wrong to do so left a wrong whole-page value in place. The current merge lets the trusted reader win, with failed-call protection. Results measured before that change were produced with the old rule and are not comparable with new runs.

## What a lane never does

- It never moves a field between lanes by itself: only fields in the override scope are overridden.
- The list shape of a field (`response_list_fields`) is not a lane feature. The executor only records the list in the job metadata, and the API shapes the text into a list when it returns the result. Inside the pipeline everything stays text, because the confidence comparison works on text.

## Config versus code

| It is config if... | It is code if... |
|---|---|
| The change is a value in a profile or a feature config: a hint, a rule entry, a crop box, a DPI, a model name, the two second-lane keys | The change is in `service.py`, `features/*.py`, `postprocess_engine.py` or the response shaping: the merge rule, a new rule type, how errors are handled |
| It can be reverted by pushing the previous JSON | It needs a pull request, tests, a build and a deployment |
| It reaches an environment with a config push | It reaches an environment with a deployment, and then possibly also a config push |

Two gotchas for the PM and for the engineer:
- The database holds both kinds of configuration (profile items and feature configs), and a profile item in the database overrides the bundled file. A hint change in the bundled file reaches an environment only after the profile is pushed to that environment.
- A new rule type, a new merge behaviour or a new response shape is code plus config, so it follows the deployment order, not just a config push.

## Key takeaways

1. A lane is one profile run by the same service class; Lane B is a second profile for a few fields, switched on by two keys in both feature configs.
2. A profile has nine keys; each lever lives in exactly one of them, which is how you tell what a change touches.
3. Each lane and the validator run their own postprocess rules; the merge then lets Lane B's value, null included, replace Lane A's for override fields, with failed-crop protection.
4. Anything in the JSON is config and reversible by a push; anything in the merge, the rule engine or the response shaping is code.
5. Numbers about fields, crops and rules change per ticket: re-count in the current profiles.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[4. Regions, Crops and Resolution]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[Home]] | Next: [[4. Regions, Crops and Resolution]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. Regions, Crops and Resolution

# 4. Regions, Crops and Resolution

Navigation: Previous: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[Home]] | Next: [[5. Prompts and Hints: What Works and What Does Not]]

---

**Time:** 8 minutes (5 minutes in the core path).
**Say this:** "A crop is a fraction of the page, not a piece of the content. The same box covers different content when the layout or the page shape changes. So a crop that works on the reported document can be wrong on another layout, and when the second lane is allowed to return null, that miss is not silent any more: it is an empty value, often with HIGH confidence. Check every layout, and look at the crop, not at the wording."

## What the segmenter can do

The segmenter turns a page into one or more images before the model sees them. Its configuration is the `layout` key of a profile (the `SegmentConfig` class in `pdf_segmenter.py`).

| Setting | Meaning | Default in code |
|---|---|---|
| `rows`, `cols` | Grid mode: a uniform grid | 1 row, 2 columns |
| `overlap` | Fractional overlap between grid neighbours (0.0 to 0.5) | 0.10 |
| `dpi` | Resolution used to render the page | 200 |
| `custom_regions` | Named boxes in normalised page coordinates (x0, y0, x1, y1, each 0 to 1) | none |
| `region_dpi` | Optional per-region DPI | none; honoured only in the multipage mode |

Two modes:
- **Grid mode** when there are no custom regions.
- **Custom region mode** when custom regions are present. Then rows, columns and overlap are ignored and there is one segment per region.

A feature-config setting `segmentation_mode` chooses how pages are walked: `spatial` (the default) or `per_form_page`, which needs custom regions with page-prefixed ids and is used by one product line only. Whole-page profiles have an empty `layout`: the page goes to the model as one image per page, and a DPI field on such a profile is not the lever it appears to be (in one documented experiment a DPI change on a whole-page profile moved nothing, because the setting was not wired into that path; always confirm in the run log).

Today's bundled profiles show typical choices: a treatment-status form with two bands of the page at 300 DPI (the top band reaches down to 0.62 of the page height and the bottom band starts at 0.30, so they overlap); a second lane for a claim form with five small boxes at 300 DPI; a second lane for a medical form with several narrow bands at 300 DPI. The number of crops changes with every ticket; count them in the current profile before you quote it.

## Why a crop beats a wording

A crop does two things a hint cannot:
1. It changes the resolution of what the model sees. A mark, a thin stroke or a cursive digit that is a few pixels wide on a full page can be clear in a 300 DPI crop.
2. It removes distractors: the neighbouring text, stamps and form art that confuse the reading.

**Case AC (one case).** A cursive digit in a date of birth was misread in about half of the runs on the whole-page lane. Hints and era conversion cannot repair a misperception. A small second lane with one 300 DPI crop read it correctly in all 20 runs of that test. The crop was the lever.

## The cost

A crop is one more model call. Lane A and Lane B run concurrently, so the combined wall time is about the slower lane, not the sum; calls inside a lane are limited by a concurrency setting (`max_concurrent_segments`; check its current value). The cost is therefore model calls and, for higher DPI, image size and tokens. A hybrid that put a full-page 300 DPI region inside the focus lane was rejected in one measurement because latency about doubled while exact accuracy did not improve. Rule of thumb: crop only the fields that are resolution-bound.

## How a crop fails

| Failure | What you see | Typical cause | Case |
|---|---|---|---|
| Band edge too tight | Empty values, often with HIGH confidence, on some documents only | The field sits higher or lower on another layout variant | Case G, Case Z |
| Crop cuts the helper text | The model gets a value wrong although the hint is correct | The crop clips the line the hint tells the model to use | Case AD |
| Fixed ratio on a different page shape | Wrong values on one image size, right on others | A crop is a fraction of the page, so a different aspect ratio shows different content | Case AH |
| Crop includes form art | A printed frame is read as a mark, a false value appears | The box covers an empty printed circle or frame | Case V |
| Crop completes leftover ink | A plausible but invented value over an erased area | The model fills what it cannot read | Case V |
| Crop covers only one layout | One layout is read, the other is empty | Layout variants place the same field differently | Case Z |

The first row is the most important, and it is the empty-versus-wrong signature.

**The empty-versus-wrong signature.** When the second lane's null replaces a correct whole-page value, the visible result is an empty field. Wrong reads scatter across documents. Empty reads cluster on one layout variant. If the empty predictions cluster on one layout suffix or one scan type, suspect a crop edge before you suspect the model. The old merge hid this by keeping the whole-page value; the current merge makes the miss loud, which is better for the owner and harder for the engineer who just added the lane.

## Case Z: one edge, one layout variant

A treatment-status form exists in an old and a new layout with mutually exclusive field sets. Regions were calibrated on the new layout. On the old layout the admission table sat higher and the predictions were EMPTY, not wrong. The bottom band's top edge moved from 0.42 to 0.30 (the current value in the bundled profile is 0.30) and exact accuracy rose from 90.1 to 91.3 percent in that experiment. The lesson: look at the full comparison table split by layout; the pattern is invisible in the average.

## Case G: the table that sat higher

In production an outpatient table field came back empty with HIGH confidence on one document. The trace showed the crop height was 733 pixels, too small to contain the table, which on this layout sat higher than the band's top edge. The top edge was moved from 0.66 to 0.55 of the page height (the current value is 0.55), the crop grew to 1540 pixels, and the document read correctly. This was config only, and the profile item came from the database, so no build was needed. A parity test now asserts that both known layouts fall inside the band.

## Case AD: one number

A claimant name field came back one character wrong and LOW. The second lane's crop cut off the top of the helper line that the hint steps depend on. The fix was one number: the crop's top edge from 0.29 to 0.26 of the page height, hint unchanged. On the reported document the full pipeline went from 0 of 5 to 24 of 25 in the test, and a probe went from 0 of 8 to 8 of 8. No field got worse on the other documents. Several hint rounds on the same field had given less. When a hint step depends on something, check that the crop contains it.

## How to verify a crop

1. Read the trace: the segmenter logs the size of each crop and the per-crop timing.
2. Render the crop for the reported document and for a document of every layout variant. Look at them.
3. Run the probe on the target field in the control arm (at least 8 runs; page 7).
4. Run the matrix with staged repeats on the frozen set and the reported-case pack.
5. Add a parity test that asserts all known layouts fall inside the band.
6. Cross-tabulate empty-versus-wrong by layout.

```mermaid
flowchart TD
  S[Field empty or wrong after a crop] --> Q1{Empty values cluster on one layout?}
  Q1 -->|yes| E1[Render crops for each layout, widen the band edge]
  Q1 -->|no| Q2{Is the helper text inside the crop?}
  Q2 -->|no| E2[Move the edge so the crop contains it]
  Q2 -->|yes| Q3{Different page shape or form art?}
  Q3 -->|yes| E3[Narrow the scope or add a hint about form art]
  Q3 -->|no| E4[Probe the field; consider a model limit]
```

## Resolution limits

Crops do not fix everything. Beyond roughly 4 percent shift, 10 percent zoom or 2 degrees of rotation, a field can still fail (preprocessing scope, from a project note). Different print variants not covered by a crop are an open item, not a surprise. Review boxes used to show LOW fields to a reviewer are separate from the extraction crops, and they are deliberately coarse.

## Key takeaways

1. A crop is a page fraction: it changes what the model sees, and it fails when the layout or page shape differs.
2. A crop is the lever for resolution-bound fields (marks, thin strokes, digits) and costs extra model calls, not wall time when run in parallel.
3. Empty values that cluster on one layout are the signature of a crop edge problem.
4. Check that the crop contains what the hint tells the model to use; one coordinate can beat several hint rounds.
5. Verify every layout, with rendered crops and a parity test, before you ship a band.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[Home]] | Next: [[5. Prompts and Hints: What Works and What Does Not]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Prompts and Hints: What Works and What Does Not

# 5. Prompts and Hints: What Works and What Does Not

Navigation: Previous: [[4. Regions, Crops and Resolution]] | [[Home]] | Next: [[6. Post-Processing Rules: The Deterministic Lever]]

---

**Time:** 8 minutes (5 minutes in the core path).
**Say this:** "A hint is the cheapest lever and the least repeatable one. On a shared prompt it moves other fields. A prompt that says 'leave this empty if' does nothing. The same wording can score well on Monday and badly on Wednesday. So: general wording, one change at a time, a control run, and a record of every attempt with a hash."

## Where text goes to the model

| Profile type | Where the per-field text lives | What one edit touches |
|---|---|---|
| Whole-page | Inside one prebuilt user prompt | The whole prompt: every field of that call |
| Segmented | In `hints`, per segment and per field; plus instruction lines and the field descriptions in the schema | Only the fields of that segment (for a crop: only the crop) |

The model also sees the field descriptions in the schema, because the schema builds the structured response. A field can therefore be described in three places: the schema description, the hint or prompt row, and a system rule. When these disagree, the model has to pick, and it does not always pick the one you meant.

## What a good hint looks like

Hints in the repository follow patterns. The wording below is invented; real hints name real documents and must never be copied into documents like this one.

| Pattern | Invented example | Why it works |
|---|---|---|
| Positional | "The date is in the third column of the table; ignore the stamp date in the header row." | Layout is positional; the model needs to know where, not what |
| Scope with a null branch | "Return the year only if it is written; otherwise return nothing." | The model needs a defined empty answer, otherwise it guesses |
| Mark class and blank class | "Any pen mark on the box (circle, tick, slash) means selected; printed art is ignored; no mark means empty." | An ambiguous mark needs a rule, set by the owner |
| Step order | "First read the helper line, then write the name that fits it." | Gives the model a sequence for a hard reading |
| Short and general | "Read to the very last character." | A one-sentence hint fixed a dropped last character in one case |

## The general wording rule

A hint must not contain characters, names or digits copied from the reported document. A hint that names the document is overfitting: it can pass the reported case and fail the next one.

**Case AA (second half).** One wording for a crossed-out date reached 10 of 10 on the reported document. It used example digits taken from that document. It was replaced by generic candidate-and-latest rules (an invented paraphrase: "the last handwritten date is the current one; a crossed-out date is ignored"). The generic version was less spectacular and shipped. A result that depends on the document's own digits is not a fix.

## Prompt contagion on a shared prompt

At temperature 0 the model still generates the whole answer from the whole text. Any change in the shared text regenerates every field of that call. In one case, four prompt variants each failed a gate (a missed target document, blank false positives, or unrelated fields shifted), and the same fields flipped in the same way each time (Case J). The effect can be deterministic: the unrelated cells moved reproducibly, not randomly.

Consequences:
- Fixing one sparse field in a whole-page prompt is the wrong lever. A second-lane crop (config only) leaves the whole-page prompt alone.
- Every edit to a shared prompt needs the whole-form numbers, not only the target.
- Any edit moves some cells, so you need to know the normal size of the movement.

## The A/A control

An A/A control runs the baseline against a harmless edit, to learn what "no real change" looks like.

**Case AB (one case).** Rewording a row unrelated to the target changed the count of wrong-but-HIGH values to 14, 14 and 17 across three repeats, against 12, 13 and 13 for the untouched baseline. A gate that said "no more HIGH-wrong than the baseline" would have failed a change that did nothing. The practical rule: repeat the baseline (the staged 1+1, then 3+3 protocol in "Trustworthy Evaluation: Ground Truth Governance and A/B Gates"), take the spread of the baseline repeats as noise, and compare the candidate against the worst baseline run and against the spread. A prompt edit that moves things within that spread is not a finding.

## Why "leave empty if" fails

The sentence "leave field X empty if layout Y" looks like a lever. In one measured case, on a form with two mutually exclusive layouts, the instruction changed nothing: 100 percent of documents still filled both sets of fields. The model fills what it can read. The fix was deterministic: a postprocess rule that nulls the other layout's fields when a field that only exists on one layout (a telephone number, in that form) is present (a case from a form onboarding; page 6). The general lesson: if the correct output depends on a rule that can be computed from other fields, compute it. Do not ask the model to obey it. In the same family, constants and metadata should be set by rule, not prompted.

## Conflicts between sentences

**Case AF (one case).** A name written in kana came back converted to other characters. The cause was inside the hint itself: an earlier ticket had added a step "the kanji must fit the helper reading", and the schema description said "in kanji". For a kana-written name the model followed the step and converted. The fix was a hint change only: return kana names as written; apply the kanji-fit step only to kanji names; description changed to "exactly as written". Before the fix the reported document was LOW 3 of 3 times, after the fix HIGH 3 of 3.

Lessons: an earlier fix leaves hint residue that can cause the next bug, and a Lane B hint review is part of every change to that lane. The hint was in a profile item that the database serves, so the fix needed a per-environment profile push.

Check list for a hint review: is the description consistent with the steps; does a hint step depend on something the crop does not contain; is there a defined answer for blank; is there document-specific wording.

## Hints that cannot fix perception

If the model cannot see a stroke, no sentence will make it see. In one case a hint for a handwritten digit worked on one day (12 of 12) and two days later did not (cause unproven; provider drift is one candidate). The model's reasoning in the failing run showed it saw no top stroke. The field was moved to a stronger primary model, and the final label still depended on the validator reading it as well. Perception problems belong to levers 3 to 5 (crop, second lane, model), not to lever 1.

## Hint drift between sessions

The same hint text scored 15 of 16 in one session and 6 of 16 in another. Appending one sentence to a winning hint removed the win in one case. Practical consequences:
- Judge a wording on a repeated probe (at least 8 runs on the reported document and several runs on the release documents), never on one run.
- Compare arms in the same session and time window.
- A wording that wins once is a candidate, not a result.

## Keep the hint, the hash and the log

The probe records `hint_sha256` for the diagnostic hint, and the procedure asks that each hint attempt is kept in a file with its hash noted. Reasons: a profile edited during a run contaminates it; a harness that reads a modified worktree profile can mislabel "no hint" rows; and a tried-and-failed wording must be findable so it is not tried again. Appendix A has a hint record template.

## When to leave the prompt alone

| Situation | Better lever |
|---|---|
| One sparse field on a whole-page prompt | Second-lane crop, whole-page prompt untouched |
| The right characters but a wrong format | Postprocess rule |
| Resolution-bound mark or stroke | Crop or DPI |
| A relation between fields (exclusive layouts) | Conditional rule |
| A constant | Rule, not prompt |

## Key takeaways

1. Know where the text lives: whole-page prompt (every field moves), crop hint (only the crop), schema description (also sent to the model).
2. Use general wording; a hint that passes only because of the document's own characters is overfitting.
3. Run an A/A control and compare with the spread of baseline repeats before judging a prompt edit.
4. "Leave empty if" does not work; compute exclusivity and constants in a rule.
5. Record every hint attempt with a hash, check descriptions and steps for conflicts, and judge wording on repeats, not on one run.

---

Related: [[4. Regions, Crops and Resolution]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix A: Templates]]

Navigation: Previous: [[4. Regions, Crops and Resolution]] | [[Home]] | Next: [[6. Post-Processing Rules: The Deterministic Lever]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Post-Processing Rules: The Deterministic Lever

# 6. Post-Processing Rules: The Deterministic Lever

Navigation: Previous: [[5. Prompts and Hints: What Works and What Does Not]] | [[Home]] | Next: [[7. The Escalation Loop: Seeing What the Model Sees]]

---

**Time:** 8 minutes (5 minutes in the core path if you choose this page).
**Say this:** "A rule is the only lever with no variance. The same input gives the same output every time, on every document, in every run. It cannot see the image, so it cannot repair a misread. It can fix a format, a constant, an exclusive layout or a missing default. If the right answer can be computed from what the model already returned, compute it. Do not ask the model to obey."

## What the rule engine is

Every bundled profile carries an ordered list `postprocess_rules`. Each entry has three parts: `type`, `fields` and `params`. The engine (`postprocess_engine.py`) runs the list top to bottom and returns a new dictionary; the input is not changed. The behaviours below are read from the code, not from the notes.

| Behaviour | What the code does |
|---|---|
| Order is semantics | Rules run strictly in list order. A later rule sees the values that an earlier rule produced. |
| `fields` | A list of field names. If it is null, the rule targets every key that is present. |
| No new keys (mostly) | A rule only touches keys that already exist in the result. Two types write a key on purpose: the era date rule writes its target date field, and the objectives rule writes its output field. |
| Unknown type | A rule `type` that is not registered raises an error at run time. A typo is loud, not skipped. |
| Registered types | 23 at the time of writing. Re-count in the registry (`_RULE_HANDLERS`) before you quote it. |
| Used by bundled profiles | 21 of the 23 appear in at least one bundled profile today. `pin_by_pattern` and `set_constant` appear in none. |

A rule is config (a JSON entry, reverted by a push). A new rule type is code: a function plus one line in the registry, then a build and a deployment (page 3).

## Where the rules run

Each reader applies the rules of its own bundle, to its own raw values.

```mermaid
flowchart LR
  A["Lane A raw fields"] --> RA["Lane A bundle rules"]
  B["Lane B raw fields"] --> RB["Lane B bundle rules"]
  RA --> M["Merge: Lane B replaces Lane A for override fields"]
  RB --> M
  M --> OUT["Fields to consumer"]
  VA["Validator re-read, primary lane"] --> RVA["Same bundle rules"]
  VB["Validator re-read, secondary lane"] --> RVB["Secondary bundle rules"]
  RVA --> CMP["Compare with the extracted value"]
  RVB --> CMP
```

Three consequences:
1. A rule that exists only in Lane A's profile does nothing for a value that Lane B produced. If Lane B owns a name field and Lane A's profile joins name parts with an ideographic space, Lane B's profile needs its own rule or the values arrive in a different format.
2. The validator runs the bundle's rules too, so the primary reading and the validator reading are put in the same format before they are compared. Before the validator ran them, a format difference alone could make a field LOW (Case K, a defect that touched every form).
3. Rules run before the merge. A rule on a Lane A field cannot see the Lane B value that will replace it later.

## The rule families

The catalogue in [[Appendix D: Post-Processing Rule Catalogue]] lists every type with its parameters, an invented example and its trap. This table groups the real registry by purpose. The examples are invented.

| Family | Real rule types | Typical use | Invented example |
|---|---|---|---|
| Whitespace and spacing | `strip_whitespace`, `normalize_whitespace`, `ideographic_spacing`, `strip_cjk_inner_spaces`, `strip_trailing_cjk_note` | Stray spaces, spaces the model inserted between characters, a trailing annotation | "ab  cd " becomes "ab cd" |
| Characters and width | `char_map`, `unicode_normalize` | Full-width versus half-width brackets, one separator character replaced by another, NFKC folding | Full-width brackets around "x" become half-width brackets |
| Lookups | `value_map`, `slash_split_value_map`, `null_if_in`, `code_normalize` | Map free wording to a canonical label, drop "N/A" strings, compact an ID | "yes" becomes "Y" |
| Patterns | `regex_replace`, `pin_by_pattern` | Reorder or strip with a regular expression; pin a fixed title that has a few variants | "12 / 3 / 2025" becomes "12/3/2025" |
| Dates | `era_date_convert`, `pad_slash_date`, `confusable_date_normalize` | Convert era text to an ISO date; zero-pad a slash date; repair look-alike digits in a day-first date | "2025/2/7" becomes "2025-02-07" |
| Cross-field | `conditional_null`, `presence_to_label`, `policy_backdating`, `fna_objectives` | Null a field because another field says it cannot apply; turn a mark into a label; derive a value from tick boxes | Null the old-layout fields when a field that exists only on the new layout is present |
| Defaults and constants | `default_if_empty`, `set_constant` | The consumer must never get null; a field that always holds one literal | Empty tick box becomes "No" |
| ID repair | `hk_id_normalize` | Repair look-alike letters in an ID value only if the repaired value matches the ID pattern | "O" read inside a number part becomes "0" |

Two notes on the table:
- Four types (`confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives`) are specific to one product line. They are rules because the logic is deterministic, not because they are general.
- The most used types in the bundled profiles are the plain ones: `value_map`, `regex_replace` and `char_map`. The exotic rules are rare.

## Rule or hint: how to choose

| Question | If yes |
|---|---|
| Can the right output be computed from the model's own output or from another field? | Rule |
| Is it a format, a width, a separator, a constant or an exclusive layout? | Rule |
| Does the model need to see something it does not see now? | Not a rule: crop, DPI, second lane or model (page 4) |
| Is the value wrong in its characters, not in its form? | Not a rule: a rule cannot make a wrong character right |
| Does the consumer require a non-null value by business agreement? | Default rule, with the owner's decision recorded |

A hint is a request, and the model follows it some of the time. A rule is a function. That is why page 5 says that "leave empty if" does not work and a rule does.

## Case X: format by rule, not by prompt

A treatment-status form came back from the model with full-width brackets where the consumer expected half-width ones, and the opposite in a few other fields. The model also converted an ideographic space to a plain space even when the prompt said to keep it. The prompt had explicit instructions and the model still normalised the characters. A `char_map` entry per field list fixed all of them, with no variance and no effect on any other field. The same experience repeated on later forms: when the model keeps normalising a character, map it back in a rule instead of arguing with the model.

## Case AI: exclusivity computed from another field

The same form exists in two layouts with mutually exclusive field sets. The prompt said to leave the other layout's fields empty. It had no effect: the model filled whatever it could read, and almost every document had both sets filled. A `conditional_null` rule used the presence of one field that exists only on the new layout (a telephone number) as the layout signal, and nulled the old-layout fields when it was present. Exact accuracy on the form rose from 83.0 to 86.4 percent in that experiment. Lesson: the signal was already in the output. A rule that reads it needs no extra model call and no hint.

## Case M: a default that the consumer required

A tick-box field was null whenever the only box was unticked. The consumer needed the field never to be null, with "empty" meaning the other choice. A prompt or schema change would have moved every field of the call and would still have needed a null default. The change was a generic `default_if_empty` rule: it replaces null or a whitespace-only string with a literal and leaves every non-empty value alone. The choice was reasoned rather than run as an A/B: on the 44-document set the rule was expected to take the correct cells from 6 to 44 of 44 with no document worse. Three real DEV jobs confirmed the behaviour after deployment. Because the rule type did not exist, this was code plus config (page 3), with the usual deployment order.

## Traps

| Trap | What happens | Case |
|---|---|---|
| A pin copied from ground truth | A `pin_by_pattern` rule wrote the canonical title from a ground truth that had a typo on every row. The validator read the image and returned the right title, so every document was LOW: the rule created the LOW it was meant to prevent. That was before the validator applied the bundle rules; today the validator would run the same pin, both readers would agree on the wrong title, and the cell would be HIGH and wrong. Removing the pin fixed it. | Case A |
| Rules only help the lane that owns them | A rule in Lane A's profile does not fix Lane B's value, and the validator needs the same rule to agree with the primary | Case K |
| A default creates false positives | `default_if_empty` fills blanks. If the ground truth keeps those cells blank, every filled blank counts as a wrong value. Use it only when the business says so | Case M |
| Era conversion cannot repair a lost marker | The rule converts era text the model read verbatim. If the raw year lost its era marker (a handwritten letter read as a digit), the rule cannot parse it and the model's own value stays | Case L |
| Era rule accepts any day from 1 to 31 | The parser checks day against 1 to 31 only, so a day that does not exist in that month passes | read from the code |
| Order matters | `conditional_null` reads the current value of its trigger field. If a `char_map` or `value_map` runs after it, the trigger saw the old value | read from the code |
| `regex_replace` touches every target string | A broad pattern changes fields you did not think about, because `fields` null means every key | read from the code |
| Numbers from the database | Config values loaded from the database arrive as decimals; the era rule casts the base years to integers where it uses them, and the same care is needed in any new rule | read from the code |
| A model swap creates new format regressions | After a primary model swap, a separator character appeared in list fields; a per-field `char_map` removed it | Case T |
| Format-only rules move HIGH and LOW little | In one validator study, format-only differences explained only a small share of the disagreements between primary and validator. A rule fixes the format; it does not make the model agree | one study |

## What a rule costs and what to check

A rule costs nothing at run time and adds no model call. Its risk is silent over-reach. For every new rule:
1. Say which fields it targets and in which lanes and validators it must exist.
2. Run the whole set, not the reported document, and list every cell that changed. A good rule changes only the cells you expected.
3. Check blank documents: did a rule start filling or nulling cells that the ground truth keeps the other way?
4. Check that no value in the rule's parameters was copied from a ground truth you have not confirmed.
5. For a derivation across fields (for example "earliest of two dates"), design a generic rule type with a per-form switch, default off, instead of a form-specific hack.

## Key takeaways

1. A rule is deterministic and cheap, and it cannot see the image: it fixes form, constants, exclusivity and defaults, never a misread character.
2. Rules run in list order, and each lane and each validator runs the rules of its own bundle before the merge.
3. If the right answer can be computed from the output, write the rule; do not prompt for it.
4. A rule can create the problem it measures: a pin copied from ground truth made every document LOW.
5. Check the whole set and the blank documents after every rule, and re-count types and usage in the registry before quoting them.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix D: Post-Processing Rule Catalogue]]

Navigation: Previous: [[5. Prompts and Hints: What Works and What Does Not]] | [[Home]] | Next: [[7. The Escalation Loop: Seeing What the Model Sees]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. The Escalation Loop: Seeing What the Model Sees

# 7. The Escalation Loop: Seeing What the Model Sees

Navigation: Previous: [[6. Post-Processing Rules: The Deterministic Lever]] | [[Home]] | Next: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]]

---

**Time:** 8 minutes (3 minutes in the core path).
**Say this:** "When a hint, a crop and a higher resolution have all been tried and the field is still wrong, stop guessing wording. Look at what the model does: run the field many times, read its own listing of the characters, form one hypothesis, change one thing, and test it without the viewing aid. At most three rounds. Then either you have a candidate for the normal A/B, or you have a negative result and a question for the owner. Both are outcomes."

## When to enter the loop

The trigger in the repository's bug-fix procedure is exact: the field still fails after the second lane (Lane B), a higher DPI and two hint attempts. Before that, use the cheaper levers on page 2. Enter the loop earlier only if the cause is clearly not wording.

The loop applies to the accuracy track and to segmented profiles. It does not work on whole-page profiles, because their per-field text lives inside one prebuilt prompt and the probe asks only segments that already hint the target.

## The tool in one paragraph

The diagnostic probe (`ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`, logic in `ocr_eval_mlflow/src/ocr_eval_mlflow/diagnostics/field_probe.py`, method in `ocr_eval_mlflow/docs/field-diagnostic-probe.md`) loads a bundled profile from a service checkout and makes an in-memory copy with one extra text field, `<target>Diagnostic`, placed before the target. The model writes its analysis first and the answer second. The profile files are never edited, and the extra field never reaches the output or the confidence step. It runs two arms interleaved: `control` (the profile as it is) and `diagnostic` (with the extra field), at least 8 repeats per arm. Pass rates always come from the control arm; the diagnostic arm explains, it does not score. Options in the script: `--tag`, `--profile-id`, `--target`, `--image` (repeatable), `--gt-csv`, `--repeats` (default 8), `--allow-small-n` (wiring checks only, never quote it), `--arms`, `--hint-file`, `--segment-id`, `--out-dir`, `--country`, `--channel`. Appendix C has the command form.

## The loop

```mermaid
flowchart TD
  T["Trigger: Lane B, higher DPI and two hints all failed"] --> V
  V["1. View: control and diagnostic, 8+ runs each, read the summary then the raw file"] --> H
  H["2. Adjust: one general hint change, kept in a file with its hash"] --> P
  P["3. Predict without the field: control arm only, one batch of 8 on the reported document"] --> Q{"Clearly better than the same-session baseline?"}
  Q -->|no| D["Drop it, write the round down"]
  Q -->|yes| AU["4. Audit, then 16 runs on the reported document and 5 release documents x 8 runs"]
  AU --> R{"Any release document worse?"}
  R -->|yes| D
  R -->|no| C["Candidate: normal plan, staged A/B, gates, BU pack"]
  D --> N{"Round 3 done, or cause outside wording?"}
  N -->|no| V
  N -->|yes| S["Stop: negative result, ask the owner"]
```

| Round step | What you do | What you get |
|---|---|---|
| 1. View | Run both arms, at least 8 runs each. Read the summary, then read the raw file yourself (local only). Write one cause hypothesis in the case notes, without document values. | A direction to look: for example "the characters are seen correctly when listed, and the loss happens when the name is assembled" |
| 2. Adjust | One hint or prompt change that acts on the hypothesis. General wording only. Keep the text in a file and record its hash. | One variable changed |
| 3. Predict without the field | Control arm only, on a scratch copy of the profile that holds the new hint. One batch of 8 runs on the reported document, compared with the current-hint baseline from the same session. | Keep or drop; a result that is not clearly better is dropped |
| 4. Audit, then extras | Only for a candidate that improved. Read the raw outputs for the improved runs (is the gain real, not an empty or shifted output). Check the hint for document-specific wording and for conflicts. Write what you expect to regress. Then replicate to 16 runs and run 5 release documents of the same form, 8 runs each, per document against the baseline. | A per-document verdict |
| 5. Repeat or stop | Go back to step 1 with the new hint in place, or stop. | Another round, or a negative result |

A run that has no new result after about three times the normal time is stuck: kill it. The procedure gives about 12 seconds per call as the normal figure, so a batch of 8 takes about 2 minutes.

## What the summary shows

The summary holds lengths, classes and fingerprints, never the values. The failure class tells you which family of problem you have.

| Class | Meaning | Where it points |
|---|---|---|
| `exact` | Output equals the expected value | Reference |
| `empty` | Nothing returned | Crop, merge or null branch of a hint |
| `whitespace_only` | Equal after removing whitespace | A rule or the evaluator policy, not the model |
| `dropped_chars` | Only deletions against the expected value | Perception or a dropped last character |
| `extra_chars` | Only insertions | The model completes or invents |
| `substituted` | Same length, characters replaced | Look-alike characters; usually a perception limit |
| `mixed` | Several of these | Read the raw file |
| `unknown` | No expected value was given | Add a ground truth row |

The summary also records the hint hash, the model, an image hash prefix, the checkout state and, for each run, a short fingerprint so equal outputs can be counted without reading them. The raw file with the expected value, the got value and the model's listing is local only, is written with restricted permissions and is never pasted or committed.

## The observer effect

The extra field is a viewing aid and it changes behaviour. The probe tests this with Fisher's exact test on control versus diagnostic (two-sided, no extra library). It sets `diagnostic_changes_behaviour` when each arm has at least 8 runs and p is below 0.10.

**Case B, probe rounds (one case).** A handwritten institution name was one character short. In a self-test the control arm read it right 0 of 8 times and the diagnostic arm 6 of 8 (p about 0.007). A tempting idea: ship the extra field. A rerun with more runs gave control 0 of 16 and diagnostic 14 of 16 on the reported document, and on release documents control 40 of 40 and diagnostic 16 of 40, with three of five documents going from 8 of 8 to 0 of 8. The extra field fixed the reported document and broke the release documents. It was a viewing aid, not a lever.

## Overfitting and drift, seen in the loop

In the same case, five hint variants were tried across rounds. None passed both the reported document and the release documents. One variant scored 6 of 8, then 15 of 16, then 6 of 16 in another session. Another scored on the reported document and left one release document at 0 of 8 because the model inserted a full-width space between two groups of handwriting (class `whitespace_only`). A pass on the reported document with a regressing release document is not effective. Consequences:
- A candidate and its baseline are comparable only in the same session, back to back.
- Appending one sentence to a winning hint can remove the win: change one thing per round, keep every hint file.
- Record the hash of every hint, and do not edit a profile while a run uses it (a harness that reads a modified worktree profile can mislabel arms).

## After a probe pass: it is a hypothesis

A probe has one document, one profile and an owner-confirmed expected value. It finds candidates. A shipped change still needs the plan, the frozen-dataset A/B, the gates and the BU pack. The A/B is staged: run baseline once and candidate once; read the first pass; stop if it shows no improvement or an obvious gate failure; only if it improves, audit it and run the two extra repeats each, for 3 plus 3. Never launch 3 plus 3 automatically. Compare against the worst baseline run and against the spread of the baseline repeats. "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" defines the gates.

A local run also cannot prove everything. **Case I (one case):** an intermittent validator-only honorific suffix appeared in 3 of 40 real jobs (2 of 30 in the development environment, 1 of 10 in the next one; about 7.5 percent, the primary reading never) and did not show up in local runs. The proof was real jobs after the deploy: 0 of 60 in the development environment and 0 of 10 in the next one. At an unchanged rate of 7.5 percent, 0 of 60 would happen about 0.9 percent of the time. A local A/B has little power against a rare, validator-only effect.

## When to stop and ask

After 3 rounds, or earlier when the cause is outside wording (the merge, the validator, a different model), record a negative result and ask the user to choose: keep it as a known failure with LOW confidence, change the lever, or ask the owner about a model change. In one documented case the loop ran 5 rounds against the agent's cap of 3, and the user was asked to decide what to do with the result. **Case D** was stopped this way: single-field changes could not beat the human baseline on a handwritten surname, the owner deferred it to a later verifier design, and the LOW flag routes the field to manual review.

The procedure's wider stop-and-ask list, in plain words:

| Stop and ask when | Why |
|---|---|
| A variant changes more than one thing | You will not know which change worked |
| A result rests on one or two documents | One document is a hypothesis |
| A gate is unverified | You cannot call it a pass |
| The fix needs shared pipeline code | Wide blast radius: owner decision |
| A consumer-facing decision is unrecorded | The choice is the owner's |
| A newer dataset version exists than the one the plan names | Arms must use one version |
| Two arms would use different dataset versions | They are not comparable |
| Anything would write to the database, a shared branch, an issue tracker or email | Needs confirmation |
| A colleague's branch would be touched | Not yours to change |

## What to record each round

Hint hash, number of runs, exact rates for both arms, failure classes, hypothesis (no values), expected regressions, and the name and class of every regressing document. Put it in the case notes and in the form's knowledge file. A round that is not written down will be tried again.

## Key takeaways

1. Enter the loop only after the second lane, higher DPI and two hints have failed; at most 3 rounds, with the user told at the start of each.
2. View the model's own listing, write one hypothesis, change one thing, then test without the viewing aid.
3. The viewing aid changes behaviour (observer effect): never ship it, and test for it with both arms.
4. A pass on the reported document is a hypothesis; the release documents decide, and drift means you compare only within one session.
5. After 3 rounds or when the cause is outside wording, write the negative result and ask the owner. Stopping is an outcome.

---

Related: [[5. Prompts and Hints: What Works and What Does Not]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[6. Post-Processing Rules: The Deterministic Lever]] | [[Home]] | Next: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Levers That Worked, Failed or Shipped Nothing

# 8. Case Studies: Levers That Worked, Failed or Shipped Nothing

Navigation: Previous: [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Home]] | Next: [[9. Live Demo: The Lever Simulator Demo Repo]]

---

**Time:** 10 minutes (pick three cases for a short talk: G, B and L cover config, a stop and a shipped-nothing).
**Say this:** "Eleven stories, each with the symptom, the layer that owned it, what was tried and what happened. Some shipped, some shipped nothing, and one was stopped on purpose. Notice what decided the outcome: almost never the wording. It was the layer, the per-document list, and a rule for stopping."

Every case is anonymised: letters only, generic field descriptions, no document values. Numbers come from the project's own records, are labelled as one case, and are not a promise for the next one. The case index at the end of this page covers every letter used in this document.

Overview of the eleven cases (AC and AD share one section):

| Case | Outcome class | Lever that decided it |
|---|---|---|
| G | Config was enough | Crop band edge |
| AE | Code was needed | Merge rule |
| F | Code and config, contract | Shaping at the API boundary |
| B | Model limit, stopped | Nothing allowed worked |
| L | Shipped nothing | A newer model made the bug vanish |
| U | Trade-off accepted by the owner | Hint on a whole-page prompt |
| J | Contagion; crop beat wording | Second lane crop |
| A | Pin copied from a wrong ground truth | Removing a rule |
| AC and AD | Geometry beat wording | Resolution, one coordinate |
| W | Validator model, passed the gates | Model at the validator |

## Case G: config was enough (crop miss on a layout variant)

**Symptom:** three table fields came back empty with HIGH confidence in a production job. **Layer:** crop. The second lane's band missed a layout where the table sits higher, and the second lane's null replaced a correct whole-page value. **Lever:** the band's top edge moved from 0.66 to 0.55 of the page height; the crop grew from 733 to 1540 pixels. **Result:** in that experiment the table cells improved slightly, no other cell got worse out of thousands compared, and the reported document read correctly. The profile came from the database, so no build was needed. A parity test now asserts that both known layouts fall inside the band. **Lessons:** a crop calibrated on one layout is a latent bug. Empty with HIGH plus a crop that shows only other sections means look at the crop first. (Page 4.)

## Case AE: code was needed (the merge)

**Symptom:** a small mark was wrong on a customer image and false values appeared on blank documents. **Layer:** the merge. A second lane with a 300 DPI crop existed and returned nothing for the mark, but the older merge applied only non-null overlay values, so the wrong whole-page value stayed. No hint, crop or model change could reach that. **Lever:** a merge change in code so that the trusted reader's value, null included, replaces the first lane's value, with protection for crops that failed. **Result (qualitative):** in the experiment that tested it, accuracy on the three mark fields rose clearly and blank false positives fell to zero. The older numbers were measured with the old merge and are not comparable with new runs, so only the direction is stated here. The owner accepted a small increase in mean latency; one combined-type document got worse while several improved. **Lessons:** config alone was not enough; before changing hints, ask which layer drops the value. (Page 3.)

## Case F: the value was right, the consumer needed a list

**Symptom:** a disease-name field held newline-separated text; the consumer needed a list. **Layer:** contract. **Options weighed:** a list type in the schema plus a split rule in the bundle plus a shared-code change (rejected: wide blast radius, and the confidence step compares text), against shaping at the API boundary behind a feature-config key (chosen). **Result:** on 44 documents the value was a list in 44 of 44 outputs against 0 of 44 before, in 3 of 3 interleaved repeats; exact match to ground truth stayed at 42 or 43 of 44. About 440 confidence cells flipped between repeats within each variant, and only 6 flipped the same way in all three repeats; they were reviewed. **Lessons:** reshape at the boundary, keep the pipeline in text, and ask the owner the consumer-facing questions (empty is `[]` or null, stored jobs keep text) and record the answers.

## Case B: a model limit stopped the work

**Symptom:** a handwritten institution name came back one character short (a narrow middle character). **Everything tried:** a Lane A hint, a Lane B crop (worse on release documents than the whole page), hint variants, a character-listing diagnostic field (the observer effect, page 7), and a model switch. The model switch read the reported document 3 of 3 but made the target field worse on 7 of 13 release documents (4 went from 3 of 3 to 0 of 3), HIGH-wrong rose and p95 rose. **Result:** the gate failed; nothing shipped; the field stays LOW and goes to review. Later, a primary model change on `develop`, made for another ticket, made the reported document read correctly. **Lessons:** a perception limit of the model family is information for the owner. The probe made the stopping evidence credible: five hint variants, none good on both the reported and the release documents.

## Case L: shipped nothing, and that was right

**Symptom:** hospitalisation dates came out with the wrong decade at HIGH confidence, because a handwritten era letter was read as a digit. **Prepared fix (on the old model):** a generic hint on two raw fields plus an opt-in parameter for the era rule. On the old model the reported document went from 0 of 8 to 8 of 8, a full 3-plus-3 run showed no cell worse. **What happened next:** `develop` moved. A newer, stronger primary model landed. Rerun on the rebased branch, the unchanged `develop` already read the era 8 of 8. The owner decided not to ship. The fix commits were kept under a tag. **Lessons:** reproduce the bug on the current base and its current model before spending A/B runs. Era conversion cannot repair a raw year that lost its marker. Three other production reports in that period were also already fixed on `develop`; they shipped nothing too. (Page 6.)

## Case U: a trade-off accepted by the owner

**Symptom:** handwritten bank boxes: a code one digit off, an account number short by one digit (two neighbouring identical digits merged). **Layer:** a whole-page prompt, so every edit touches every field. **Lever:** two hint rewrites. The first fixed the code and left the account at 0 of 8; the second asked the model to count digits and fixed all five target fields, 8 of 8 and 16 of 16 on replication. **Result:** across the other cells of the main set, 4 were lost and 2 gained out of 270 (1 baseline and 2 candidate runs; the same six cells moved in both candidate runs; no A/A control); the BU pack had no case worse. The owner accepted a net of minus 2 cells as a recorded decision. Only two documents carried handwritten bank values, so recall was not proven. **Lessons:** an accepted regression is a written decision with numbers, not a silent drop; a small sample cannot prove recall.

## Case J: contagion, and the crop was the lever

**Symptom:** a hand-drawn ring mark came back null although the ring was visible (3 of 3). **Ladder:** a schema-description change fixed the reported document and added blank false positives and lowered accuracy; a mild prompt row did nothing; a literal-mark row fixed it and made four unrelated fields worse; a combination lowered accuracy and flipped another field from 3 of 3 to 0 of 3. Every Lane A edit was either ineffective or contagious (page 5; the A/A in Case AB showed how big plain noise is). **Lever:** a second lane crop for the mark. **Result:** the reported image read right 3 of 3 with HIGH confidence, accuracy stayed within the baseline range, and p95 rose by about 18 percent, which was accepted. **Lessons:** when edits to a shared prompt move other fields, stop editing it; give the field its own reader.

## Case A: a pin copied from a wrong ground truth

**Symptom:** a title field was LOW on every local result for the form (1638 of 1638). **Cause:** the ground truth had a typo on every row; a `pin_by_pattern` rule rewrote the extracted title to that wrong canonical value, while the validator read the image and returned the right title. **Lever:** remove the pin. **Result:** in the A/B on 44 documents, the field went from HIGH 0 of 44 to 44 of 44 in 3 of 3 repeats, with no document worse. Then the business said the title was not needed, and the field was removed from the forms. **Lessons:** a rule can create the LOW it was meant to prevent; never copy a pin from ground truth you have not confirmed. (Page 6.)

## Case AC and Case AD: geometry beat wording

**Case AC:** a cursive digit in a date of birth was misread in about half of the runs on the whole-page lane. Hint-only rounds were worse than baseline (2 of 8 against 5 of 8 on one comparison). A second lane with one 300 DPI crop read it 20 of 20. A first version returned null for a document without the expected era name, so the hint had to define the null branch. **Case AD:** a claimant name was one character wrong and LOW because the crop cut the top of the helper line that the hint steps depend on. One number moved, the crop's top edge from 0.29 to 0.26. The full pipeline went from 0 of 5 to 24 of 25 in that test; no field got worse. **Lessons:** when a hint fails, look at what the crop shows, and check that the crop contains what the hint refers to. (Page 4.)

## Case W: the lever at the validator

**Symptom:** a large share of LOW flags were false alarms: the validator model was wrong where the primary was right. **Lever:** a change of the validator model only, with staged repeats (1 plus 1, then 3 plus 3). **Result:** the LOW rate fell from about 9.7 to about 3.5 percent and the false-alarm LOW cells from 179 to about 9 or 10, with HIGH precision not lower and all gates passing. **Lessons:** a lever at the validator changes the review queue without touching extraction; format-only fixes would have explained only a small part of it. The metrics belong to "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk".

## Patterns across the cases

| Pattern | Cases |
|---|---|
| The layer decided it, not the wording | G, AE, F, AC, AD |
| A crop or a second reader beat a prompt edit | J, AC, AD, G |
| Shared-prompt edits moved other fields | J, AA, AB, U |
| A rule created or removed the problem | A, M, X, AI, K |
| Stopped or shipped nothing, by evidence | B, D, L, E, H |
| The owner accepted a trade-off in writing | U, AG, B |
| Reproduce on the base first | L, E, H |

## Case index

Letters are shared with the other presentations in this series. "Told in" gives the page of this document where the story is told; "series" means the story is told in another presentation and used here as a reference only. The column lists the pages where the story is told, not every page that mentions the letter.

| Case | One-line story | Lever | Result | Told in |
|---|---|---|---|---|
| A | Wrong ground-truth label copied into a pin rule produced the LOW it measured | Postprocess (remove the pin) | HIGH 0 of 44 to 44 of 44 | 6, 8 |
| B | Handwritten name one character short; model switch fixed the reported document and hurt release documents | Model (rejected), probe loop | Gate failed; shipped nothing; LOW kept | 1, 2, 7, 8 |
| C | A regression case scored zero fields because the policy skipped them | Evaluator policy | Fields scored after un-skipping | series |
| D | Handwriting limit; single-field changes could not beat the human baseline | Stop by decision | Deferred to a verifier idea; LOW routes to review | 1, 7 |
| E | Not reproducible on current `develop` | None | Shipped nothing; documented negative result | 8 |
| F | Value right, consumer needs a list | Shape at the API boundary behind a config key | List in 44 of 44 against 0 of 44 | 8 |
| G | Table band missed one layout variant | Crop (config) | Empty HIGH fixed, no cell worse | 0, 4, 8 |
| H | Wrong job id from the reporter; not reproduced | Free check | Retest requested; nothing shipped | 8 (index) |
| I | Intermittent validator-only suffix; local runs could not show it | Shared prompt rows; real-job check | 3 of 40 before (2 of 30 in the development environment), 0 of 60 after | 7 |
| J | Hand-drawn ring mark null; Lane A edits ineffective or contagious | Second lane crop | Reported image 3 of 3 HIGH | 5, 8 |
| K | Validator did not run the bundle's rules like the primary lane | Code (run rules in the validator) | Primary unchanged; format-induced LOW removed | 6 |
| L | Era year misread; newer model made it vanish | Hint plus rule parameter (not shipped) | Shipped nothing | 6, 8 |
| M | Field never null: tick box with consumer default | New generic rule (code plus config) | 6 to 44 of 44 expected (reasoned, not run); 3 real DEV jobs confirmed | 6 |
| N | One ticket with two bugs; split by owner | Ticket split | Two cases | series |
| O | Ground-truth columns added through a ledger | Dataset governance | New frozen version | series |
| P | No OCR defect; the form has no such field | Contract change request | Owner asked whether a new output is wanted | series |
| Q | AppConfig read once per warm container; every arm needs a model check | Check the effective model | Model checked per arm | series |
| R | Frozen ground truth and reviewed truth disagree on one document | Record a decision | Owner truth recorded; ground truth not edited | series |
| S | Width-only difference already equal after normalisation; real LOW cause was recognition | Diagnosis | Rule not needed | series |
| T | Model change for dates created a list-separator format regression and a zero-day wording problem | Per-field `char_map`, hint wording judged on repeats | Separator fixed by rule | 6 |
| U | Handwritten digit boxes; hint rewrite on a whole-page prompt | Hint (Lane A) | Targets 8 of 8; net minus 2 cells accepted by the owner | 8 |
| V | Lane B invented a name from leftover ink of an erased name; crop covered form art | Crop scope and hint on form art | Fixed on both layouts | 4 |
| W | Validator model upgrade | Model at the validator, staged repeats | LOW rate about 9.7 to about 3.5 percent; gates passed | 8 |
| X | Full-width versus half-width characters fixed by rule, not prompt | `char_map` | Deterministic, no side effects | 6 |
| Y | Validator returned null for all fields: reasoning truncation swallowed by a silent error | Explicit reasoning effort | Fixed | series |
| Z | Region boundary tuned on one layout failed on another | Crop (band edge 0.42 to 0.30) | Exact accuracy 90.1 to 91.3 percent | 4 |
| AA | Crossed-out date: whole-page rule failed; overfit wording replaced by generic rules | Hint (rejected), then generic wording | 0 of 5 with about 74 cells shifted; generic version shipped | 1, 5 |
| AB | A/A control: rewording an unrelated row moved HIGH-wrong | A/A control | 14, 14, 17 against 12, 13, 13 | 1, 5 |
| AC | Cursive digit fixed by a 300 DPI crop | Second lane crop | 20 of 20 | 1, 4, 8 |
| AD | Crop top edge moved from 0.29 to 0.26 | Crop coordinate | 24 of 25 against 0 of 5 | 4, 8 |
| AE | Lane B null did not replace a wrong Lane A value | Merge code change | Direction only (old numbers not comparable) | 1, 3, 8 |
| AF | A hint step conflicted with the description: a kana name was converted instead of kept | Hint (config) | 3 of 3 HIGH, was 3 of 3 LOW | 5 |
| AG | The aggregate gain hid one printed-layout regression | Per-document list | Regression accepted in writing | 2 |
| AH | Fixed-ratio crop failed on a different page shape | Narrow the crop scope | Second lane kept to the fields that need it | 4 |
| AI | "Leave the other layout empty" had no effect; the layout could be computed from another field | `conditional_null` | Exact accuracy 83.0 to 86.4 percent in that experiment | 6 |

Letters from the series that this document does not use may still appear in the companion presentations.

## Key takeaways

1. Ask which layer drops or changes the value before you choose a lever: the merge, the crop, the model and a rule are different owners.
2. Geometry and a second reader beat wording for perception problems; wording fails there.
3. A model switch can fix the reported document and still fail the gate; the per-document list is what shows it.
4. Reproduce on the current base and model first: sometimes the right result is to ship nothing.
5. Write every accepted trade-off and every stop as a decision with its numbers.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[4. Regions, Crops and Resolution]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[9. Live Demo: The Lever Simulator Demo Repo]]

Navigation: Previous: [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Home]] | Next: [[9. Live Demo: The Lever Simulator Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Lever Simulator Demo Repo

# 9. Live Demo: The Lever Simulator Demo Repo

Navigation: Previous: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (5 minutes in the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and 40 invented documents. I will pull one lever at a time: rules, a second lane, a crop edge, a hint. Each time you will see the form score move, the per-document list say who got worse, and the verdict say what we are allowed to claim. Nothing here is real data, and every effect size is invented. The lessons are in the shape of the result, not in the numbers."

> Before presenting: everything in the demo is synthetic. Documents are invented, field values come from small invented word lists, and the noise is seeded. **SIMULATION: every effect size in this demo is invented.** The tools print that sentence themselves. Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12, from the demo folder, and `python3 -B tools/capture_expected.py --check` confirmed that the shipped `EXPECTED_OUTPUT.md` equals what the commands print. Where this page trims an output, it says so with a "[... trimmed ...]" line; numbers are never changed. In the A/B blocks the blank lines and the fixed sentence "Same frozen documents; only the reader noise is redrawn per repeat." are also left out. Layout and mapping to the production code are in [[Appendix H: Demo Repo Location and Mapping to Production]].

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages) that makes the idea of [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] runnable. A seeded generator makes 40 invented documents in three layouts, with 8 scored fields. Two noisy readers stand in for Lane A (whole page) and Lane B (crops). Six levers change the configuration. A rule engine, a merge and a validator mirror the service's behaviour. An A/B tool runs seeded repeats and says PASS, FAIL or INCONCLUSIVE.

| Tool | Job | Section in this series |
|---|---|---|
| `tools/world.py` | The 40 documents, 3 layouts, 8 fields and the two noisy readers | [[4. Regions, Crops and Resolution]] |
| `tools/levers.py` | The six levers as functions and 16 named scenarios | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] |
| `tools/rules.py` | A re-implementation of 17 of the 23 rule types the service registers | [[6. Post-Processing Rules: The Deterministic Lever]] |
| `tools/merge.py` | The two merges: inside a lane and across lanes | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] |
| `tools/evaluate.py` | One simulated run, measured per field, per document and per layout | [[7. The Escalation Loop: Seeing What the Model Sees]] |
| `tools/ab.py` | A/A and A/B with seeded repeats, noise band, gates, staged repeats | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] |
| `tools/ladder.py` | Symptom to lever order and cost; the escalation loop | [[7. The Escalation Loop: Seeing What the Model Sees]] |
| `tools/run_demo.py` | The single entry point with eight subcommands | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
lever_simulator_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 28 commands, with exit codes
  tools/
    run_demo.py             entry: world | levers | rules | merge | evaluate | ab | ladder | traps
    world.py  levers.py  rules.py  merge.py  evaluate.py  ab.py  ladder.py  common.py
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    check_parity.py         optional: compare with a real service checkout
  tests/test_demo.py        98 unittest tests
```

```mermaid
flowchart LR
  W[world.py: 40 documents, 8 fields, noisy readers] --> A[Lane A: whole page]
  W --> B[Lane B: crops]
  A --> RA[Lane A rules]
  B --> RB[Lane B rules]
  RA --> M[merge.py: override fields, failed crops]
  RB --> M
  M --> V[validator: same bundle, same rules]
  V --> E[evaluate.py: exact, LOW, per document, per layout]
  E --> AB[ab.py: repeats, noise band, gates, verdict]
```

## Setup (1 minute)

Open a terminal at least 220 columns wide (the widest gate lines are about 200 characters). From the `lever_simulator_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 98 tests ... OK` followed by a `PASS` line for the tests, and `PASS` for the check (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Both commands were run for this page and printed exactly that. Do not edit the demo folder; for changes, copy it to `/tmp` and edit the copy.

## Moment 1: the world (30 seconds)

```
$ python3 -B tools/run_demo.py world
WORLD: synthetic documents, layouts and noisy readers
SIMULATION: effect sizes are invented
40 documents (data seed 7): layout A 22, layout B 12, layout C 6; 8 scored fields plus the meta field formTitle (used by trap 3 only).
Reported document: D005 (layout A, flagged hard for witnessName: the reader misses it most of the time).
Readers: Lane A = whole page (also the validator); Lane B = crops. Every cell draws from its own stream seeded by (noise seed, document, lane, field), so runs are reproducible and a rate change moves a cell only where it crosses its draw.

Fields and invented reader profiles  (fmt = right characters in the reader's own wrong format, a rule can fix it; wrong = misread, a rule cannot; empty = nothing read)
field          kind                                     printed on  Lane A fmt/wrong/empty  Lane B fmt/wrong/empty
-------------  ---------------------------------------  ----------  ----------------------  ----------------------
holderName     name with an ideographic space           A B C       0.60 / 0.03 / 0.01      0.60 / 0.02 / 0.01
birthDate      date printed with an era (ISO expected)  A B C       0.30 / 0.06 / 0.01      0.30 / 0.04 / 0.01
tickMark       checkbox (Yes / No)                      A B C       0.50 / 0.00 / 0.25      0.50 / 0.00 / 0.03
amount         amount, digits only expected             A B C       0.55 / 0.05 / 0.01      0.55 / 0.03 / 0.01
diagnoses      list field ('a / b / c' expected)        A B C       0.55 / 0.05 / 0.02      0.55 / 0.03 / 0.01
witnessName    handwriting-like, noisy                  A B         0.20 / 0.35 / 0.03      0.20 / 0.15 / 0.02
admissionDays  table region on layouts A and B only     A B         0.30 / 0.06 / 0.02      0.30 / 0.03 / 0.01
remarks        blank expected on most documents         A B C       0.00 / 0.05 / 0.05      0.00 / 0.03 / 0.03

Row position of the crop-able fields (fraction of page height); the crops are calibrated on layout A
field          layout A   layout B   layout C
-------------  ---------  ---------  ---------
tickMark       0.28-0.32  0.28-0.32  0.28-0.32
admissionDays  0.58-0.66  0.44-0.52  absent
witnessName    0.78-0.84  0.78-0.84  absent

Default Lane B crops (top-bottom, DPI 300): tickCrop 0.26-0.34 -> tickMark; tableCrop 0.55-0.70 -> admissionDays; signCrop 0.76-0.86 -> witnessName
A crop taller than 0.28 of the page includes neighbouring rows (+0.15 misread chance); a row only partly inside the crop is read clipped (wrong, not empty); a row fully outside is read empty.
[... trimmed: 10 line(s) ...]
```

Exit code 0.

(Trimmed: the list of the first six documents with their invented truth values.) Eight fields, three layouts, two readers. Each field has an invented error profile: `fmt` means the right characters in a wrong format (a rule can fix it), `wrong` means a misread (a rule cannot), `empty` means nothing was read. The handwriting-like field, `witnessName`, has the highest misread chance of the eight. The table field, `admissionDays`, sits at a different height on layout B. Both facts matter later.

**Say:** "Two numbers per field decide which lever is even allowed to help. A format error belongs to a rule. A misread does not."

## Moment 2: rules fix formats, and one regression needs a decision

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules
A/B: baseline 'baseline' vs candidate 'shipping_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%
Target 'form': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  ------
[... trimmed: 9 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE
Regressing cells (1): D009:witnessName
Improving cells (43): admissionDays 2, amount 8, diagnoses 4, holderName 10, remarks 2, tickMark 16, witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
```

Exit code 3.

The form score goes from a band of 50.9 to 56.9 percent to a band of 86.6 to 90.0 percent. No hint, no model change, no second lane: eleven deterministic rules on Lane A. The target says "improved". The verdict is still INCONCLUSIVE, with exit code 3: one document, `D009`, got worse on `witnessName`, in every candidate repeat. One regression is the allowance of this demo; it is a question for a person, not for the tool.

Now the same command with the owner's written acceptance of that one cell:

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules --accept D009:witnessName
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS    1 accepted in writing

Regressing cells (1): D009:witnessName [accepted]
Improving cells (43): admissionDays 2, amount 8, diagnoses 4, holderName 10, remarks 2, tickMark 16, witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

The verdict is PASS, exit code 0, and the output says what a PASS is not: approval. Look at the A/A control in moment 4: the same cell regresses there too, where nothing changed. At the level of one cell and three repeats, some of it is noise; a person decides, and the acceptance is written down.

**Say:** "The cheapest lever won by more than 30 points and the tool still did not let it through on its own. That is the per-document list doing its job."

**What it teaches.** Rules are the only lever with no variance ([[6. Post-Processing Rules: The Deterministic Lever]]), and the per-document gate is separate from the score ([[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]]). Page 8 has the real-world counterparts.

## Moment 3: rule order is semantics

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate rules_wrong_order
A/B: baseline 'baseline' vs candidate 'rules_wrong_order'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  74.7%  78.1%  3.4 pts
Candidate pooled target: 76.0%
Target 'form': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  -----------------
[... trimmed: 1 per-field gate row(s) that PASS ...]
field holderName                  0.0%  worst baseline 22.5%, spread 20.0 pts  FAIL    worse by 22.5 pts
[... trimmed: 7 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  2 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (2): D009:witnessName, D021:holderName
Improving cells (33): admissionDays 2, amount 8, diagnoses 4, remarks 2, tickMark 16, witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field holderName; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
```

Exit code 1.

Same eleven rules, two of them swapped: ideographic spacing runs before whitespace normalisation, so the second rule destroys the first rule's work. The form score still "improves" against the raw baseline (a pooled 76.0 percent), and the name field is at 0.0 percent, worse than the raw reader's worst run of 22.5 percent. Two documents regress, FAIL, exit code 1. The `rules` subcommand shows the same effect on one input:

```
$ python3 -B tools/run_demo.py rules
Order is semantics (same two rules, same input Aoki<IS> Mina)
  normalize_whitespace then ideographic_spacing -> Aoki<IS>Mina
  ideographic_spacing then normalize_whitespace -> Aoki Mina   (the second rule destroys the first rule's work)
A rule that reads another field sees the CURRENT value of that field (trigger 'self', then a value_map renames it to S)
  conditional_null first, value_map after  -> s=<null>
  value_map first, conditional_null after -> s=sig   (the trigger no longer matches)

A typo in a rule type is loud: ValueError: Unsupported postprocess rule type 'strip_whitspace'
[... trimmed: 3 line(s) ...]
```

Exit code 0.

**Say:** "A list of rules is a program, not a set. Swap two lines and a field goes to zero, and the form score hides it."

## Moment 4: the A/A control

```
python3 -B tools/run_demo.py ab --candidate shipping_rules
```

(No `--baseline`: the default baseline is `shipping_rules`, so this compares a configuration with itself.)

```
$ python3 -B tools/run_demo.py ab --candidate shipping_rules
A/B: baseline 'shipping_rules' vs candidate 'shipping_rules' (A/A control: the same configuration on both sides)
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%
Target 'form': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  --------------------------------------------
[... trimmed: 9 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE
Regressing cells (1): D009:witnessName
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 3.

Nothing changed on either side, and the verdict is still not PASS. The noise band is printed: the same configuration scored 88.1 to 89.4 percent on one side and 86.6 to 90.0 percent on the other, purely from redrawn reader noise. Any gain smaller than the band is not evidence. The one regressing cell, `D009:witnessName`, is the same cell as in moment 2.

The command `ab --candidate dpi_lane_a` gives the same result, because DPI on a whole-page profile is not wired in this world (see "Other commands" below).

**Say:** "Before you believe a number, run the control that cannot improve and see how much it moves."

## Moment 5: staged repeats, 1 + 1 first, then 3 + 3

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName --repeats 1
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..101 | candidate seeds 201..201 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   75.0%  75.0%  0.0 pts
candidate  80.0%  80.0%  0.0 pts
Candidate pooled target: 80.0%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                               value  limit                                 status  detail
---------------------------------  -----  ------------------------------------  ------  --------------------------------------------------------------------------------------------------
[... trimmed: 2 per-field gate row(s) that PASS ...]
field birthDate                    90.0%  worst baseline 97.5%, spread 0.0 pts  CHECK   worse by 7.5 pts (one repeat: look at it in the audit)
[... trimmed: 2 per-field gate row(s) that PASS ...]
field diagnoses                    77.5%  worst baseline 80.0%, spread 0.0 pts  CHECK   worse by 2.5 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
[... trimmed: 1 per-field gate row(s) that PASS ...]
field remarks                      95.0%  worst baseline 97.5%, spread 0.0 pts  CHECK   worse by 2.5 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
blank false positives               4.3%  worst baseline 2.1%, spread 0.0 pts   CHECK   worse by 2.1 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
per-document regressions (listed)     27  0 unaccepted at 3 + 3                 LISTED  right became wrong on one repeat; one repeat cannot tell noise from a regression
Regressing cells (27): D001:amount, D001:birthDate, D001:witnessName, D005:holderName, D006:remarks, D007:tickMark, D007:witnessName, D008:birthDate, D008:diagnoses, D011:admissionDays, D012:remarks, D013:admissionDays ...
Improving cells (31): admissionDays 4, amount 3, diagnoses 7, holderName 2, remarks 1, tickMark 6, witnessName 8
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE: audit the listed documents and outputs, then run 3 + 3 (never automatically).
```

Exit code 3.

One repeat per side is a screen. The target went from 75.0 to 80.0 percent; the tool lists 27 regressing cells and four CHECK gates, and it says INCONCLUSIVE with a first-pass hint: CONTINUE, audit the listed documents, then run 3 + 3, never automatically. One repeat has no spread, so it can never be PASS or FAIL. Now the full run:

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  80.0%  87.5%   7.5 pts
Candidate pooled target: 84.2%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 8 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

With 3 + 3 the baseline band is 57.5 to 75.0 percent and the candidate band 80.0 to 87.5 percent: the whole candidate band is above the whole baseline band, no cell regresses, and the verdict is PASS. The 27 "regressions" of the first pass were single-repeat noise.

**Say:** "The first pass told us where to look. It could not tell us what happened. That is why we do not spend six runs on a candidate that failed its screen, and why we do not trust a screen that looks good."

**What it teaches.** Staged repeats are the rule of the BU bug-fix procedure ([[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]], [[7. The Escalation Loop: Seeing What the Model Sees]]). The 2-point first-pass gain is a demo choice, not a repository threshold.

## Moment 6: a second lane without its own rules

```
$ python3 -B tools/run_demo.py ab --candidate second_lane
A/B: baseline 'shipping_rules' vs candidate 'second_lane'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  73.1%  78.8%  5.6 pts
Candidate pooled target: 75.6%
Target 'form': worse
Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  75.6%  worst baseline 88.1%, spread 1.3 pts   FAIL    worse by 12.5 pts
[... trimmed: 2 per-field gate row(s) that PASS ...]
field tickMark                    25.0%  worst baseline 85.0%, spread 7.5 pts   FAIL    worse by 60.0 pts
[... trimmed: 3 per-field gate row(s) that PASS ...]
field admissionDays               50.0%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 40.0 pts
[... trimmed: 1 per-field gate row(s) that PASS ...]
blank false positives              5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  22 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (22): D001:tickMark, D002:tickMark, D004:admissionDays, D004:tickMark, D005:tickMark, D006:tickMark, D008:admissionDays, D020:tickMark, D021:tickMark, D022:admissionDays, D023:admissionDays, D023:tickMark ...
Improving cells (1): witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field tickMark; field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is worse and the bands do not overlap. Rule: a worse target is a failure.
```

Exit code 1.

The second lane has three crops and override fields, but its profile has no rules. Lane B's raw values arrive unmapped, undefaulted and uncleaned, and replace Lane A's clean ones. The form score drops from about 88 to 75.6 percent, `tickMark` falls to 25.0 percent, 22 cells regress, FAIL, exit code 1. The only improvement is one `witnessName` cell. The `merge` subcommand states the reason: each lane applies its own rules before the merge.

**Say:** "A second lane is a second pipeline. If it has no rules, it has none of the format fixes you already paid for."

## Moment 7: a crop calibrated on one layout

```
$ python3 -B tools/run_demo.py ab --candidate second_lane_rules
A/B: baseline 'shipping_rules' vs candidate 'second_lane_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.9%  90.3%  3.4 pts
Candidate pooled target: 88.9%
Target 'form': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 7 per-field gate row(s) that PASS ...]
field admissionDays              68.3%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 21.7 pts
[... trimmed: 1 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  7 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (7): D004:admissionDays, D008:admissionDays, D022:admissionDays, D023:admissionDays, D027:admissionDays, D031:admissionDays, D040:admissionDays
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 1.

Now the second lane has its own rules, and the form score is flat (88.9 percent against a baseline band of 88.1 to 89.4). One field is far worse: `admissionDays` at 68.3 percent, seven documents regressed, all on that field, FAIL. The cause is geometry. The crops were calibrated on layout A; on layout B the table row sits higher. Trace one document of layout B through the two lanes:

```
$ python3 -B tools/run_demo.py merge --doc D004 --scenario second_lane_failures
MERGE: the two merges of the two-lane design
SIMULATION: effect sizes are invented
Trace of D004 (layout B) under scenario second_lane_failures, noise seed 101

field          truth                 A raw               A after A-rules       B crops merged  B after B-rules  final
-------------  --------------------  ------------------  --------------------  --------------  ---------------  --------------------
holderName     Baba<IS>Riko          Baba<IS>Riko        Baba<IS>Riko          (absent)        (absent)         Baba<IS>Riko
birthDate      1954-01-20            1954-01-20          1954-01-20            (absent)        (absent)         1954-01-20
tickMark       No                    <null>              No                    <null>          No               No
amount         45700                 ４５７００               45700                 (absent)        (absent)         45700
diagnoses      migraine / arthritis  migraine/arthritis  migraine / arthritis  (absent)        (absent)         migraine / arthritis
witnessName    Maeda Kaito           Maeda Kaito         Maeda Kaito           Maeda Kaito     Maeda Kaito      Maeda Kaito
admissionDays  12                    12                  12                    <null>          <null>           <null>
remarks        <null>                <null>              <null>                (absent)        (absent)         <null>
birthDateRaw   <null>                S29年1月20日           (absent)              (absent)        (absent)         (absent)

Crop calls: tickCrop: tickMark=<null>; tableCrop: admissionDays=<null>; signCrop: witnessName=Maeda Kaito
Override scope: tickMark, admissionDays, witnessName; protected (failed crops): none
```

Exit code 0.

Read the `admissionDays` row. (The trace uses `second_lane_failures`: the same configuration with 15 percent of crop calls failing, an invented rate; no call failed for this document.) Lane A read `12`, which is the truth. Lane B's crop did not contain the row and returned null. The merged value is null, and so is the final value: Lane B is the trusted reader for its override fields, so its null replaces Lane A's correct value. The crop call did not fail (the "protected (failed crops)" list is empty), so the merge cannot tell a missed row from an empty cell.

The `traps` subcommand cross-tabulates this by layout (trap 4):

```
$ python3 -B tools/run_demo.py traps
TRAP 4: empty vs wrong by layout (field admissionDays: its row sits higher on layout B than the crops assume)
scenario           layout  cells  exact  empty  wrong  false fill
-----------------  ------  -----  -----  -----  -----  ----------
second_lane_rules  A          66     62      1      3           0
second_lane_rules  B          36      0     36      0           0
second_lane_rules  C          18     18      0      0           0
[... trimmed: 7 line(s) ...]
scenario           admissionDays exact (all layouts)  form exact (all fields)  Lane B time    wall
-----------------  ---------------------------------  -----------------------  -----------  ------
second_lane_rules                     80/120 (66.7%)          858/960 (89.4%)        3.9 s  12.0 s
crop_margin                          102/120 (85.0%)          863/960 (89.9%)        5.2 s  12.0 s
crop_edge                            115/120 (95.8%)          893/960 (93.0%)        4.7 s  12.0 s
  Wrong reads scatter; EMPTY reads cluster on one layout: in second_lane_rules admissionDays is 36/36 empty on layout B and fine elsewhere, yet the all-layout figure (80/120 (66.7%)) only looks mediocre. crop_margin reaches layout B but its taller crops add distractors (wrong on layout A rises) and Lane B time; crop_edge moves one edge, reads layout B and keeps the crop under the distractor height. Wall time stays the same while Lane B is faster than Lane A: concurrency hides the cost until it does not.
  Rule: after adding or moving a crop, cross-tabulate empty vs wrong by layout, and render the crop for one document of every layout.
```

Exit code 0.

**Say:** "Wrong reads scatter. Empty reads cluster on one layout. 36 of 36 empty on layout B is a geometry problem, and the all-layout figure of 66.7 percent only looks mediocre."

**What it teaches.** [[4. Regions, Crops and Resolution]] (the empty-versus-wrong signature) and [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] (null replaces). Case G and Case AE on page 8 are the real counterparts.

## Moment 8: one edge, not a margin

```
$ python3 -B tools/run_demo.py ab --candidate crop_margin
A/B: baseline 'shipping_rules' vs candidate 'crop_margin'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  88.1%  90.6%  2.5 pts
Candidate pooled target: 89.5%
Target 'form': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 7 per-field gate row(s) that PASS ...]
field admissionDays              82.5%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 7.5 pts
[... trimmed: 1 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field admissionDays. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 1.

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  90.3%  93.4%  3.1 pts
Candidate pooled target: 92.3%
Target 'form': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 9 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

A uniform crop margin of 0.11 reaches layout B but makes every crop taller than 0.28 of the page, which adds neighbouring rows (distractors). The table field recovers to 82.5 percent, still worse than the baseline's worst run by 7.5 points; FAIL, exit code 1. Moving one edge (the table crop starts at 0.42) reads layout B, keeps the crop under the distractor height, and passes: form 92.3 percent, no regressing cell. In the `traps` cross-tab (a different seed set, 101 to 103) the same field reads 115 of 120 (95.8 percent) with the edge move and 102 of 120 (85.0 percent) with the margin. Both candidates show the same simulated wall time per document because the lanes run concurrently; the Lane B time is in the `traps` output (3.9 s, 5.2 s and 4.7 s for the three crop scenarios).

**Say:** "Fix the one edge that is wrong. A bigger margin is a bigger blast radius, and it only looks cheaper."

## Moment 9: contagion through a shared prompt

```
$ python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_shared_a'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  77.5%  90.0%  12.5 pts
Candidate pooled target: 85.0%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  84.4%  worst baseline 90.7%, spread 3.2 pts   FAIL    worse by 6.3 pts
field holderName                  78.3%  worst baseline 92.5%, spread 7.5 pts   FAIL    worse by 14.2 pts
field birthDate                   66.7%  worst baseline 95.0%, spread 5.0 pts   FAIL    worse by 28.3 pts
[... trimmed: 5 per-field gate row(s) that PASS ...]
blank false positives              6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  17 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (17): D001:birthDate, D002:holderName, D004:birthDate, D007:birthDate, D007:holderName, D010:birthDate, D011:birthDate, D012:birthDate, D016:birthDate, D016:holderName, D021:holderName, D026:holderName ...
Improving cells (1): witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field holderName; field birthDate; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
```

Exit code 1.

```
$ python3 -B tools/run_demo.py ab --candidate hint_shared_b --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_shared_b'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  77.5%  90.0%  12.5 pts
Candidate pooled target: 85.0%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 8 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (1): witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

Two wordings of the same general hint, on the shared whole-page prompt, for the same field. Both lift `witnessName` to a pooled 85.0 percent. Wording A also flips two other fields (`holderName`, `birthDate`) on a set of documents: 17 cells regress, FAIL. Wording B flips nothing and passes. The flips are deterministic: the same cells move in every repeat. In this world, 3 of the 4 wordings do it, and the split is set by the hint id; the real case that inspired this is one documented case, not a rate.

**Say:** "You cannot tell a safe wording from an unsafe one by reading it. You can tell by the whole-form numbers."

**What it teaches.** [[5. Prompts and Hints: What Works and What Does Not]] (shared-prompt contagion). The crop-based lane for one sparse field is the lever that avoids the problem: `traps` shows it passing at 84.2 percent with no flips. Case J and Case U on page 8.

## Moment 10: fix the reported document

```
$ python3 -B tools/run_demo.py ab --candidate hint_overfit --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_overfit'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  62.5%  72.5%  10.0 pts
Candidate pooled target: 65.8%
Target 'witnessName': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 8 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  3 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (3): D001:witnessName, D007:witnessName, D009:witnessName
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 1.

A hint that uses the reported document's own characters fixes the reported document (1 of 3 reads right before, 3 of 3 after, according to the `traps` output; the lines that show those invented values are left out of the block below). On the whole set the target is within noise (62.5 to 72.5 percent against 57.5 to 75.0), and three other documents regress in every repeat: FAIL. The trap output shows the verdict and leaves the invented values out here:

```
$ python3 -B tools/run_demo.py traps
TRAP 1: fix the reported document (a hint that uses its own characters)
[... trimmed: 3 line(s) ...]
  On the reported document alone the hint looks like a clean fix. Now the whole set, every document:
[... trimmed: 5 line(s) ...]
  Documents that regressed in every repeat: 3. Target accuracy 57.5%..75.0% (baseline band) vs 62.5%..72.5% (candidate band): within noise.
  A/B verdict on the whole set: FAIL (3 documents regressed in every repeat; the per-document regression gate is FAIL).
  Rule: a pass on the reported document is a hypothesis; the other documents decide. A hint that names this document's characters is overfitting.
[... trimmed: 43 line(s) ...]
```

Exit code 0.

(The page leaves out the three victim documents' invented values; run `traps` to see them. The demo picks the first three documents that the rules read correctly in every baseline repeat so that the regression is attributable. A real over-specific hint does not announce its victims.)

**Say:** "Fixing the reported document is a hypothesis. The other 39 documents decide."

## Moment 11: the escalation ladder

```
$ python3 -B tools/run_demo.py ladder --symptom handwriting_limit
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
Symptom: Handwriting is misread after crop, DPI and two hint attempts
Owning layer: Model limit
Recommended order (stop as soon as it works for every document; measure every document):
step  lever  name               why                                                                              undo             simulated latency
----  -----  -----------------  -------------------------------------------------------------------------------  ---------------  -----------------------------------------
1     3      Crop, margin, DPI  crop and resolution first                                                        config push      crop height dependent (see crop_margin)
2     4      Second lane        second lane for the field                                                        remove two keys  +0.0 s wall (lanes run concurrently)
3     1      Hint or prompt     two hint attempts, general wording                                               config push      0 s (no extra call)
4     E      Escalation loop    escalation loop: at most 3 rounds, user told at the start of each                n/a              8 runs per arm, about 2 minutes per batch
5     5      Model or effort    a different model only with the owner's approval and a full-set run              config push      +9.6 s wall (every call slower)
6     STOP   Stop and ask       negative result: keep as known failure with LOW, change lever, or ask the owner  n/a              n/a
```

Exit code 0.

The ladder is the lever order of page 2 for a given symptom, with undo cost and a simulated latency. For a handwriting field misread after crop, DPI and two hint attempts, the demo lists: crop and resolution, a second lane, two general hints, the escalation loop, a model change only with the owner's approval, and then STOP. Other symptoms give other orders (`ladder --symptom format` starts with a rule). The measured version starts from a field:

```
$ python3 -B tools/run_demo.py ladder --field tickMark
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
Field tickMark under scenario baseline: error classes over seeds 101..103: empty 52, exact 29, format_only 12, wrong 27
Empty reads per layout: A 24/66, B 18/36, C 10/18
Diagnosis: format (a rule-only candidate removes 77 of 91 errors; 14 remain for the next lever)
After the rule lever (scenario shipping_rules) the field reads: exact 106, wrong 14
Re-measured diagnosis: mark_empty (100% of the errors are 'wrong' values of a checkbox: ticked marks that were read empty and then defaulted to No); the next lever follows that symptom: python3 tools/run_demo.py ladder --symptom mark_empty
[... trimmed: 9 line(s) ...]
```

Exit code 0.

Measured from the baseline, a rule-only candidate removes most of the checkbox errors first. After the rules, what is left is missed marks (empty reads that a default turned into "No"): a crop problem, not a rule problem.

Then the loop itself:

```
$ python3 -B tools/run_demo.py ladder --escalate
ESCALATION LOOP on D005 (reported document, hard for witnessName), signCrop, 8 runs per arm; at most 3 rounds, the user is told at the start of each round. A probe pass is a hypothesis, not a fix.

Step 1. View: control arm and diagnostic arm (the extra viewing field), same session
  control    : 2/8 exact, classes {'exact': 2, 'wrong': 6}
  diagnostic : 8/8 exact, classes {'exact': 8}
  Fisher exact p = 0.0070  ->  observer effect: the viewing aid itself changes behaviour (p < 0.10 with 8+ runs per arm)
  release documents, 8 runs each, control vs diagnostic: D001 6->0, D002 8->0, D004 5->5, D006 6->6, D007 6->6
  The diagnostic arm explains where to look; it never scores and is never shipped (it broke release documents).

Round 1: hint change 'positional wording' (strength 0.25, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 3/8 vs same-session baseline 2/8, Fisher p = 1.0000; clearly better (>= +3 exact and p < 0.1): no
  Outcome: dropped after the single pass: not clearly better than the same-session baseline; written down
Round 2: hint change 'step order' (strength 0.40, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 4/8 vs same-session baseline 2/8, Fisher p = 0.6084; clearly better (>= +3 exact and p < 0.1): no
  Outcome: dropped after the single pass: not clearly better than the same-session baseline; written down
Round 3: hint change 'scope wording' (strength 0.70, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 8/8 vs same-session baseline 2/8, Fisher p = 0.0070; clearly better (>= +3 exact and p < 0.1): yes
  Step 4. Audit, then 5 release documents x 8 runs, baseline -> candidate: D001 6->0, D002 8->8, D004 5->7, D006 6->7, D007 6->8
  Outcome: not effective: release document(s) D001 regressed

STOP after 3 round(s): negative result. Ask the owner: keep as a known failure with LOW confidence, change the lever, or ask about a model change.
Record each round: hint hash, n, exact rates, failure classes, hypothesis (no values), regressing documents.
```

Exit code 0.

Step 1 shows the observer effect: the extra viewing field changes behaviour (2 of 8 against 8 of 8, Fisher p = 0.0070), and it broke release documents, so it is never shipped. Rounds 1 and 2 are dropped after one pass. Round 3 looks clearly better on the reported document (8 of 8 against 2 of 8) and then regresses release document `D001` from 6 to 0. The loop ends after 3 rounds with a negative result and a question for the owner. In the repository the probe procedure is the same shape; the "clearly better" test (at least 3 more exact reads and p below 0.1) is a demo choice. Case B on page 7 and 8.

**Say:** "Stopping is an outcome. Three rounds, a written negative result, and a question for the owner."

## Moment 12: the pin copied from wrong ground truth

```
python3 -B tools/run_demo.py traps
```

The full `traps` run prints all four traps (reported document, contagion, pin, empty-versus-wrong by layout). The pin trap:

```
$ python3 -B tools/run_demo.py traps
TRAP 3: a pin copied from wrong ground truth (formTitle; the ground truth file has the same typo on every row)
configuration                                 exact vs ground truth file  exact vs the real form  HIGH rows  HIGH and wrong vs the real form
--------------------------------------------  --------------------------  ----------------------  ---------  -------------------------------
no pin                                                       0/40 (0.0%)          40/40 (100.0%)      40/40                             0/40
pin copied from the ground truth                          40/40 (100.0%)             0/40 (0.0%)      40/40                            40/40
same pin, older validator that skipped rules              40/40 (100.0%)             0/40 (0.0%)       0/40                             0/40
  Ground-truth audit on the no-pin run: primary and validator agree with each other and differ from the ground truth on 40/40 rows: suspect ground truth = True.
  The pin raises the score to 100 percent against the ground truth while the real form is now wrong on every row; with the current service the validator runs the same rules, so it agrees and the wrong title is HIGH.
  With a validator that skipped the rules (the older behaviour page 6 describes) the same pin made every row LOW. Either way: check the reference before copying a value out of it.
[... trimmed: 21 line(s) ...]
```

Exit code 0.

The ground truth file has the same typo on every row. A pin rule copied from it scores 40 of 40 against the file and 0 of 40 against the real form, and every wrong title is HIGH, because the validator runs the same rules and agrees. With a validator that skipped the rules (the older behaviour page 6 describes), the same pin made every row LOW. The tool's ground-truth audit flags it before the pin: primary and validator agree with each other and differ from the ground truth on 40 of 40 rows.

**Say:** "A pin is the strongest rule you can write, so check the reference before you copy a value out of it."

## Other commands (each was run; all verdicts are in `EXPECTED_OUTPUT.md`)

| Command | What it shows | Verdict | Exit code |
|---|---|---|---|
| `ab --candidate rules_default_remarks` | A default turns blanks into values: `remarks` 10.8 percent, blank false positives 75.9 percent, 31 cells regress | FAIL | 1 |
| `ab --candidate dpi_lane_a` | DPI on a whole-page profile is not wired: the result is the A/A | INCONCLUSIVE | 3 |
| `ab --candidate strong_model` | A stronger model passes (form 93.8 percent) at a simulated 21.6 s wall time per document against 12.0 s | PASS | 0 |
| `ab --baseline second_lane_legacy --candidate second_lane_failures` | The older non-null-only merge hid crop misses; the current null-replaces rule makes them loud: `admissionDays` 73.3 percent, 5 cells regress | FAIL | 1 |
| `ab --candidate nope` | An unknown scenario names the valid ones | usage error | 2 |
| `merge --doc D999` | An unknown document | usage error | 2 |

The model row is the lesson of the lever ladder: it can pass the gates and still cost 80 percent more time on every call (21.6 against 12.0 seconds in this world), and a PASS is not approval.

## The three-command version (core path)

| # | Command | One sentence |
|---|---|---|
| 1 | `python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules` | "Rules fix formats: a big gain, and one document that got worse still needs a person." |
| 2 | `python3 -B tools/run_demo.py ab --candidate second_lane_rules` | "A second lane with a crop calibrated on one layout loses a whole field on another, and the form score hides it." |
| 3 | `python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName` | "The target improves, other fields flip, and only the per-document list shows it." |

## How to run it live in 10 minutes

| Minute | Moment | Command | Land this |
|---|---|---|---|
| 0:00 | Setup | `python3 -B -m unittest discover -s tests` and `python3 -B tools/capture_expected.py --check` (before the audience arrives) | It is real code with tests |
| 0:00 | 1. World | `python3 -B tools/run_demo.py world` | Two numbers per field decide the lever |
| 0:30 | 2. Rules, one regression | `ab --baseline baseline --candidate shipping_rules`, then `--accept D009:witnessName` | Big gain, one cell for a person |
| 2:00 | 3. Rule order | `ab --baseline baseline --candidate rules_wrong_order` | Order is semantics |
| 3:00 | 4. A/A | `ab --candidate shipping_rules` | The noise band |
| 4:00 | 5. Staged repeats | `ab --candidate crop_edge --target witnessName --repeats 1`, then without `--repeats` | A screen is not a result |
| 5:30 | 6 and 7. Second lane | `ab --candidate second_lane`, `ab --candidate second_lane_rules`, `merge --doc D004 --scenario second_lane_failures` | Rules per lane; empty reads cluster by layout |
| 7:00 | 8. Edge or margin | `ab --candidate crop_margin`, `ab --candidate crop_edge` | One edge, not a margin |
| 7:45 | 9. Contagion | `ab --candidate hint_shared_a --target witnessName` | Whole-form numbers or nothing |
| 8:30 | 10 and 11. Reported document, ladder | `traps` (trap 1), `ladder --escalate` | The other documents decide; stopping is an outcome |
| 10:00 | Close | Ask: "Which of these would your last fix have failed?" | The A/A and the list |

Tips for the stage:

- Run each command once before the audience arrives, so the terminal history holds them. Press the up arrow instead of typing.
- Use a wide terminal (220 columns) or pipe a command to `less -S` to avoid wrapped tables.
- Skip the per-field gate rows when you are short on time; the target line, the regressing cells and the verdict carry the story.
- Say "simulation" each time an effect size appears.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers differ from this page | A different Python minor version can change the random streams (the demo was tested on 3.12 only), or someone edited a tool | Run `python3 -B tools/capture_expected.py --check`; use `EXPECTED_OUTPUT.md` as the reference |
| `capture_expected.py --check` prints FAIL and exits 1 | The shipped `EXPECTED_OUTPUT.md` differs from what the commands print now (another Python version or an edit) | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` |
| Tables are wrapped and unreadable | Terminal narrower than about 200 columns | Widen the window, reduce the font, or pipe to `less -S` |
| `error: ...` and exit code 2 | An unknown scenario, symptom or document (the message lists the valid choices) | Read the message; exit code 2 means "usage", never a verdict |
| Exit code 1 or 3 looks like a crash | It is the lesson: 1 is FAIL, 3 is INCONCLUSIVE | Run `echo $?` and say what the code means |
| `ModuleNotFoundError` from `check_parity.py` | It imports the real service code and needs the service's own Python | Skip it on stage; it is optional (see [[Appendix H: Demo Repo Location and Mapping to Production]]) |
| A command shows no output | A pipe to `head` or `grep` that matched nothing | Run it without the pipe |
| `python3: command not found` | Python 3 is not installed or not on the path | Use `EXPECTED_OUTPUT.md`; do not install on stage |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show how the levers behave, not how our forms perform. Page 8 has the one-case numbers." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| Any real document, image, tokenisation, retries or provider drift | The two lanes read the same simulated page; each session here is perfectly reproducible, real sessions drift | [[7. The Escalation Loop: Seeing What the Model Sees]] |
| Real effect sizes | Every rate, latency and contamination share is invented: **SIMULATION** | Page 8 for one-case numbers |
| 6 of the 23 rule types: `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` | Product-line specific or dependent on today's date; era boundaries inside a year are ignored by the world's era printer | [[Appendix D: Post-Processing Rule Catalogue]] |
| The validator's full comparator | The demo uses a normalised equality, HIGH or LOW only; the service has more tiers | The confidence economics series |
| The regression gate's thresholds | One cell of allowance, floors of 2 and 5 points, a 2-point first-pass gain are demo choices, not repository thresholds | [[Appendix E: Lever Decision Rules]] |
| The release set, the BU pack, a latency budget, an owner | A PASS here is never approval | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] |
| Hint drift between sessions | Real hint scores swing with trivial wording | [[5. Prompts and Hints: What Works and What Does Not]] |
| The real merge of segments inside a lane in all its shapes | Mirrored and checked, but on small cases | [[Appendix H: Demo Repo Location and Mapping to Production]] |

Two smaller limits. Forty documents and eight fields is a small sample on purpose: it makes the noise visible, and with 3 + 3 repeats an A/A can still separate by chance (the seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds). And the first three victims of trap 1 are chosen by the demo so that the damage is attributable.

## Key takeaways

1. One folder, eight subcommands, 40 invented documents: every claim on pages 2 to 7 is a command you can run, with the exit code as part of the answer.
2. Rules are the cheapest and quietest lever; their order is semantics; each lane has its own.
3. Geometry problems show as empty reads that cluster on one layout; move the one wrong edge, do not widen every crop.
4. A shared-prompt hint can lift its target and flip other fields; only the per-document list and an A/A control show it.
5. A first pass is a screen; INCONCLUSIVE (exit code 3) and STOP are legitimate answers; a PASS is not approval.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[4. Regions, Crops and Resolution]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need a tool to start. You need seven rules and one page. Tomorrow, when someone reports a wrong field, write down the owning layer, pull the cheapest lever that can reach it, change one thing, look at every document, and stop by a rule. A text file and a table in a spreadsheet are enough."

## The seven rules

1. **Do the free checks first.** Read the logs. Compare the deployed config with git. Check that the document the report names really shows the field the report describes. Reproduce the value on the current base, with the current model, before you change anything. Several cases in this document shipped nothing because the bug was already gone or never existed (Case L, Case E, Case H).
2. **Name the owning layer before you touch anything.** Use the symptom table on page 2: format, resolution, crop, merge, hint, contract, model limit, or data. A lever in the wrong layer does nothing or does damage (Case AE).
3. **Pull the cheapest lever that can reach the cause.** The order is hint, rule, crop or DPI, second lane, model or effort, code. If the right answer can be computed from what the model already returned, write a rule. If the model cannot see it, change what it sees; do not reword (Case AC, Case AD).
4. **Change one thing per attempt, in general wording, and keep a record.** One change, a hint file, its hash, the result. No digits or names copied from the reported document. Check that the description, the hint and the crop do not contradict each other (Case AF).
5. **Measure every document, not the reported one.** Run a baseline twice to learn the noise. After the change, read the target field, then the whole form, then list every document that got worse and name it. An average hides a regression (Case AG, Case B).
6. **Stop by a rule.** At most 3 rounds in the escalation loop. Run one baseline and one candidate first, and only repeat if the first pass improved. When the cause is outside wording, write a negative result and ask the owner (Case D). Stopping is an outcome.
7. **Write down decisions.** Anything the consumer or the BU will see (empty value, a type change, an accepted regression, which branch continues) is the owner's choice, and you record it with the numbers (Case U, Case F).

## The one-page lever checklist

Copy this into the ticket, one block per field. No tooling needed.

| Step | Question | Your answer |
|---|---|---|
| 0 | Does the report match the image and the form? Does it reproduce on the current base and model? | |
| 1 | What is the symptom class: format, resolution, crop, merge, hint, contract, model limit, data? | |
| 2 | Which layer owns it, and which lever is the cheapest that can reach it? | |
| 3 | Which lanes and validators does the change touch? Is it config or code? | |
| 4 | What did I try, in what order, with which hint hash? | |
| 5 | What is the baseline spread (at least two baseline runs)? | |
| 6 | Result on the target field, on the whole form, on every other document? Which documents got worse, by name? | |
| 7 | Is any result resting on one or two documents? | |
| 8 | Rounds used (at most 3). Stop condition met? | |
| 9 | Decisions the owner must take (accepted regression, consumer-facing choice) | |
| 10 | Verdict: ship, drop, or ask the owner | |

Appendix A has the filled templates: lever plan, hint record with hash, probe round log, per-document regression table and verdict.

## What not to do first

| Do not start with | Why | Do this instead |
|---|---|---|
| Rewording the shared prompt | It moves every field of that call and is the least repeatable lever | Check for a rule, a crop or a second lane first |
| A new model | It moves every field and needs an owner and a full-set run | Try levers 1 to 4, and then measure every document |
| Code | Slowest to deploy and widest blast radius | Confirm that config cannot reach the cause |
| A third wording of the same hint | Wording is judged on one run and one run is noise | Look at what the model sees (page 7) |
| Judging on the reported document | One document is a hypothesis | The whole set, with every regression named |
| Fixing the symptom in your layer | The cause may be in the merge or the data | The symptom table, then the free checks |

## What this approach is not

- **Not a tool or a platform.** The method works with a text file, a table and the habit of listing every document. The repository's scripts and the demo make it faster; they are not required.
- **Not a promise that every field can be fixed.** Some fields hit a perception limit of the model; the method tells you so, with evidence, and routes the field to review instead of burning weeks.
- **Not a replacement for evaluation gates.** The lever order tells you what to try. The gates, frozen datasets and staged repeats in "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" tell you whether it counts.
- **Not an excuse to go slowly.** Most fields are fixed at the first or second lever. The ladder stops as soon as a lever works for every document.
- **Not a decision maker.** Consumer-facing choices, accepted regressions and model changes belong to the owner.
- **Not model-specific.** The numbers in this document come from specific models and forms. Never carry a number into your own project without measuring it there.

## When this is overkill

| Situation | Smaller version |
|---|---|
| A throwaway prototype with one test image | Just iterate; keep the rule "do not generalise from one document" |
| A cosmetic format fix with an obvious rule | Write the rule, run the whole set once, list the changed cells |
| A typo in a config value | Fix it, verify on the deployed config |
| A new form with no baseline yet | Establish a baseline first; the ladder starts when there is something to protect |
| A question where the owner has already decided to accept the risk | Record the decision; skip the loop |

What you should never skip, even in the small version: the free checks, the list of every document that changed, and a written decision when a result is accepted with a regression.

## Key takeaways

1. Seven rules cover it: free checks, owning layer, cheapest lever, one change with a record, every document, a stop rule, written decisions.
2. A one-page checklist per field is enough to start; nothing needs to be installed.
3. Do not start with the shared prompt, a new model or code; start with the free checks and the symptom table.
4. The method does not promise a fix; it promises a reason, a record and a stop.
5. Even the smallest version keeps the per-document list and the written decision.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to plan a lever, record a hint attempt, log a probe round, list per-document regressions, write a lever verdict or work out which layer owns a symptom. Fill every `<placeholder>`. Never invent a value: a number that comes from a measured run is marked `[MEASURED]`, a limit that comes from a repository gate is marked `[ENGINEERING GATE]`, a choice that only the owner can make is marked `[OWNER]`, and an invented example is marked `[ILLUSTRATIVE]`. A template filled with illustrative numbers is a demonstration, not a decision. Never put document values, job ids, ticket ids, customer names, account ids, host names or secrets into a filled template; field names, counts, document codes (D001, D002 ...), layout letters and hashes are fine. The simulator effect sizes (Chapter 9) are invented and must never be copied into a filled template as evidence. Rules for gates and stops are in [[Appendix E: Lever Decision Rules]]; rule types are in [[Appendix D: Post-Processing Rule Catalogue]].

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A number computed from a run, with its counts and the session it came from | The AI engineer or QA, with the denominator printed |
| `[ENGINEERING GATE]` | A limit written in the BU Bugfix procedure (the agent file) or in a project's gate block | Copy it from [[Appendix E: Lever Decision Rules]]; do not edit it |
| `[OWNER]` | A decision that belongs to the workflow or form owner: an accepted trade-off, a model change, a consumer-facing choice | The named owner. Leave empty until given |
| `[ILLUSTRATIVE]` | An invented value that shows how a template is filled | Anyone, but never use it as evidence |
| `<placeholder>` | Text to replace | The author |

Order of work: worksheet (6) names the owning layer, the lever plan (1) fixes the order and the stop rule, the hint record (2) and rule change record (7) describe each change, the probe round log (3) records the escalation loop, the regression table (4) and the verdict (5) close the change. The negative result record (8) is the other way to close it.

Keep filled templates next to the ticket or the experiment notes, not in a shared prompt or in a public page. Local notes may hold counts and hashes; they never hold document values.

## 1. Lever plan

Write it before the first change, show it to the owner, and update it when a lever fails. One plan per field or per symptom.

```markdown
# Lever plan: <form>, field <fieldName>

Prepared by: <name>      Date: <YYYY-MM-DD>      Version: <n>
Status: DRAFT until the owner has seen the stop rule.
Symptom (one sentence, no values): <e.g. "the field is empty with HIGH confidence on one layout">
Owning layer (worksheet 6): <hint | rule | crop | second lane | model | merge or contract (code) | data | out of scope>
Track: <accuracy | contract | defect>
Dataset version and ground-truth hash: <dataset:version, gt hash>     Documents run: <n of N>, with a target value: <k>
Free checks done (logs, config diff against the deployed one, is the image the right one, one-document smoke): <yes/no, one line each>

## Levers, cheapest first

| # | Lever | Tried? | Entry condition met? | Planned change (one thing) | Blast radius | Undo | Result |
|---|---|---|---|---|---|---|---|
| 1 | Hint or prompt | <yes/no> | <why now> | <one change, general wording> | <whole prompt | one crop> | config push | <pending> |
| 2 | Postprocess rule | | | <rule type, fields, lanes, validators> | <named fields> | config push | |
| 3 | Crop, region, DPI | | | <one edge, one margin or one DPI> | <that region> | config push | |
| 4 | Second lane | | | <fields in `secondary_override_fields`, crop, its own rules> | <override fields only> | remove two keys | |
| 5 | Model or effort | | | <needs owner approval> | every field of the lane | config push | |
| 6 | Code | | | <merge, contract, new rule type> | every form on the path | revert and redeploy | |

## Experiment

| Item | Value |
|---|---|
| Baseline and candidate | <same dataset version, same session, interleaved> |
| First pass | 1 baseline + 1 candidate [ENGINEERING GATE: staged, never 3 + 3 automatically] |
| Extra repeats | 3 + 3 in total, only if the first pass improves and was audited |
| Gates | <list from Appendix E; name any that cannot be checked> |
| Per-document list | required before any PASS |
| A/A or spread of baseline repeats used as noise | <yes/no, from which runs> |

## Stop rule (written before the first run)

- Escalation loop only after: Lane B (second lane), higher DPI and two hint attempts have failed. At most 3 rounds, user told at the start of each.
- Stop after the first pass if it shows no improvement or an obvious gate failure.
- Stop when the cause lies outside wording (merge, validator, a different model): negative result, ask the owner.
- Stop and ask list of Appendix E applies.

## Decisions needed from the owner

| Question | Options | Recommendation | Answer [OWNER] | Date |
|---|---|---|---|---|
| <consumer-facing or trade-off question> | <a, b> | <x, why> | | |

Approval to run: <name, date>      Open items: <list>
```

Rules of use: one change per variant; a variant that changes two things is split. If the plan says "hint" and the symptom table (Chapter 2) says "crop miss", resolve the conflict before running.

## 2. Hint record with hash

One record per hint attempt, kept in a local note or file next to the hint text. A tried-and-failed wording must be findable so that it is not tried again. The hint text itself lives in a file; the record holds the hash, not the text. Hints use general wording and name no real characters, names or digits from a real document.

```markdown
# Hint record: <form>, <fieldName>, attempt <n>

Date and session: <YYYY-MM-DD, session label>      Author: <name>
Where the hint lives: <profile id, segment id or "whole-page user prompt", field key>
Hint file: <path of the scratch file>      SHA-256 of the file: <64 hex>   (compute: shasum -a 256 <file>)
Previous hint hash (the baseline in this session): <64 hex or "no hint">
Change made, in one sentence: <e.g. "added a null branch: 'if no year is written, return nothing'">

## Checks before any run

| Check | Result |
|---|---|
| General wording: no characters, names or digits from the reported document | <yes/no> |
| One change only compared with the previous hash | <yes/no> |
| Consistent with the schema description of the field (same wording, same format) | <yes/no> |
| Consistent with the other sentences of the same hint and the system prompt (no step the crop cannot satisfy) | <yes/no> |
| A defined answer for blank: what to return when nothing is written | <yes/no> |
| The hint states where, not only what (positional) when the layout varies | <yes/no/n.a.> |
| Hint residue from an earlier fix reviewed (old steps that now conflict) | <yes/no> |
| Where it will be judged: Lane A whole page (every field moves) or a crop (only that crop) | <which> |

## Outcome (fill after the runs, same session as the baseline)

| Arm | Runs | Exact | Failure classes | Notes |
|---|---|---|---|---|
| Baseline hash <first 8 hex> | <n> | <k> | <class counts> | [MEASURED] |
| This hint <first 8 hex> | <n> | <k> | <class counts> | [MEASURED] |

Verdict: <dropped | candidate for the audit>      Reason: <one sentence>
Never edit this hint file after the first run. A new wording is a new record with a new hash.
```

Rules of use: a hint judged on one run is a lottery ticket. Judge on a repeated probe, in one session, back to back with its baseline. Appending one sentence to a winning hint is a new attempt, not an edit.

## 3. Probe round log

One log per escalation loop, one block per round. The loop is described in Chapter 7. The log holds counts, classes and hashes, never values from the raw file. The raw file stays local, outside the workspace repository, and is never pasted.

```markdown
# Probe round log: <form>, <fieldName>, profile <profile id>

Opened by: <name>      Date: <YYYY-MM-DD>      Trigger met: <Lane B + higher DPI + two hint attempts, each failed: yes/no>
Told the user at the start of each round: <round 1 yes/no, round 2 ..., round 3 ...>
Reported document: <code>      Release documents used: <D0xx, D0xx, D0xx, D0xx, D0xx>
Expected value confirmed by: <owner name or "owner rule">  (a probe never freezes ground truth)

## Round <n> of at most 3

| Step | Entry |
|---|---|
| 1. View | Arms: control and diagnostic, runs per arm: <n, at least 8>. Failure class of the control arm: <exact / whitespace_only / dropped_chars / extra_chars / substituted / empty / mixed>. Observer effect flag: <true/false, Fisher p>. Control stability: <as shown in the summary> |
| Hypothesis (no values) | <e.g. "the characters are listed correctly; the loss happens when the name is assembled"> |
| 2. Adjust | Hint attempt id: <n>      Hint SHA-256: <64 hex>      One change: <sentence> |
| 3. Predict without the field | Control arm only, scratch copy of the profile with the new hint under a new profile id; one batch of <8> runs on the reported document. Baseline in the same session: <k/n>. This hint: <k/n>. Clearly better? <yes/no> |
| Elapsed | <minutes>. A run with no result after about three times the normal time is killed |
| Decision | <drop and go to round n+1 | audit and extras> |
| 4. Audit (only if improved) | Raw outputs of the improved runs read: <real gain, not empty or shifted: yes/no>. Hint reviewed for document-specific wording and for conflicts: <yes/no>. Expected regressions written down: <list of document codes or fields> |
| 4b. Extra runs (only after the audit) | Reported document: <k/16>. Release documents: <table below> |
| 5. Repeat or stop | <back to step 1 with the new hint | stop: negative result | candidate for the normal plan> |

### Release documents, round <n> [MEASURED]

| Document | Layout | Baseline (k/8) | This hint (k/8) | Failure class if worse | Regression? |
|---|---|---|---|---|---|
| D0xx | <A/B/C> | | | | |

## Closing entry

Rounds used: <n of 3>      Outcome: <candidate | negative result>      Cause outside wording? <merge | validator | model | none>
Question for the owner: <keep as a known failure with LOW | change lever | ask about a model change>      Answer [OWNER]: <...>
A probe pass is a hypothesis, not a fix: any shipped change still needs the plan, the frozen-dataset A/B, the gates and the case pack.
```

Rules of use: the diagnostic field changes behaviour, so say in the log that the hypothesis says where to look and does not prove what the control run does. A candidate and its baseline are comparable only in the same session. A pass on the reported document with a regressing release document is not effective.

## 4. Per-document regression table

Fill this before any PASS verdict, even when the aggregate improved. List every document where the target field got worse and every document where it got better. Document codes only.

```markdown
# Per-document regression table: <form>, target <fieldName>

Baseline runs: <n>      Candidate runs: <n>      Same dataset version: <dataset:version>      Same session: <yes/no>

| Document | Layout | Baseline correct (of n) | Candidate correct (of n) | Change | Class of the difference | Other fields on this document that moved | Decision |
|---|---|---|---|---|---|---|---|
| D001 | A | <k> | <k> | <better / worse / same> | <whitespace_only / dropped / substituted / extra / empty> | <field names> | <accepted by owner, fix, investigate> |

Totals [MEASURED]: better <n>, worse <n>, same <n>.      Documents worse in every candidate run and right in every baseline run: <list>
Blank-expected cells that became non-empty (false positives): <n, field names>
Empty versus wrong cross-tab by layout: <layout A: empty n, wrong n; layout B: ...>
Spread of the baseline repeats for the target field: <min to max>      Candidate band: <min to max>
```

Filled example `[ILLUSTRATIVE]` (invented numbers; the aggregate improved and one document paid for it):

| Document | Layout | Baseline correct (of 3) | Candidate correct (of 3) | Change | Class | Decision |
|---|---|---|---|---|---|---|
| D007 | A | 0 | 3 | better | empty | none |
| D011 | A | 1 | 3 | better | substituted | none |
| D019 | B | 3 | 0 | worse | empty | name it in the verdict; ask the owner |
| D023 | C | 3 | 3 | same | | none |

Totals `[ILLUSTRATIVE]`: better 2, worse 1. The aggregate of this table is positive and still not a PASS until D019 is explained or accepted in writing.

Rules of use: a document that was right in every baseline repeat and is wrong in every candidate repeat is a regression, not noise. One regression is "look at it"; two or more is a failed per-document gate unless the owner accepts them in writing. An accepted regression is a recorded decision with its numbers, repeated in the PR description and in the message to the reporter, in calm factual wording.

## 5. Lever verdict

One verdict per variant, after the first pass or after 3 + 3. The verdict names what it does not prove.

```markdown
# Lever verdict: <form>, <fieldName>, variant <name>

Date: <YYYY-MM-DD>      Author: <name>      Reviewer: <name>
Variant: <what changed, one sentence, one thing>      Lever: <1 hint | 2 rule | 3 crop | 4 second lane | 5 model | 6 code>
Pass of the staged protocol: <first pass 1 + 1 | 3 + 3>      Sessions: <same session, interleaved: yes/no>
Dataset version and ground-truth hash: <...>      BU or case pack rerun separately: <yes/no, n cases>

## Result in the reading order of the procedure

| Order | Question | Baseline (worst run) | Candidate | Gate | Result |
|---|---|---|---|---|---|
| 1 | Target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips | <x> | <x> | target recall not lost; blank false positives not higher | <ok / fail / not checked> |
| 2 | Whole form: canonical accuracy, escaped HIGH-wrong | <x> | <x> | accuracy and HIGH precision not lower; overall delta at least -0.2 points; escaped HIGH-wrong not higher | |
| 3 | Collateral against the spread of the baseline repeats | <band> | <band> | regressions within noise | |
| 4 | HIGH coverage | <x> | <x> | drop at most 2 points | |
| 5 | Latency mean and p95, retries, failures | <x> | <x> | p95 at most +25 percent; retries at most 5 percent; no failed documents | |
| 6 | Case pack (earlier cases of this form, confirmed fields) | | | no promoted case worse | |

## Verdict

Outcome: <PASS | FAIL | INCONCLUSIVE | STOP after first pass (negative result)>
Named regressions (document code, class): <list, or "none">      Accepted by owner in writing: <yes/no, decision id>
What this does NOT prove: <e.g. "only 2 documents carry a value for this field, so recall is not proven"; "latency of a local run is not comparable with production">
A PASS is not approval for DEV, UAT or production.

Next lever or next step: <...>
```

Reading the outcomes: PASS means every gate that could be checked passed and every regression is named or accepted. FAIL means a gate failed: choose the next lever, or the owner accepts the trade-off in writing. INCONCLUSIVE means measure more, not ship. A first pass of 1 + 1 can only screen: it never gives PASS or FAIL on its own.

## 6. Symptom-to-layer worksheet

Fill it before choosing a lever. It forces the questions that decide the layer: where the value is lost, and whether the right characters ever existed.

```markdown
# Symptom-to-layer worksheet: <form>, field <fieldName>

Observed by: <name>      Date: <YYYY-MM-DD>      Source of the report: <BU report | our run | review>

## 1. What exactly is wrong (no values)

| Question | Answer |
|---|---|
| Is the field empty, wrong, or right but in the wrong shape? | <empty / wrong characters / wrong format / wrong type> |
| Which class (probe vocabulary): exact, empty, whitespace_only, dropped_chars, extra_chars, substituted, mixed? | <class> |
| Confidence on the wrong cell: HIGH or LOW? | <HIGH = both readers agree on the wrong value | LOW = they disagree> |
| Is the image the one the report describes, and does the form really have this field? | <yes/no; if no: data or scope, stop and ask> |
| Does it happen on every layout variant or only one? | <layouts affected> |
| Is the wrong value random across runs (scatter) or the same each time (cluster)? | <scatter / cluster> |

## 2. Where is the value lost? (use the traces, not a guess)

| Stage | Value correct here? | How I know |
|---|---|---|
| Lane A raw output | <yes/no> | <lane output in the job metadata or a local run> |
| Lane A after its own rules | <yes/no> | |
| Lane B raw output (if a second lane exists) | <yes/no/n.a.> | |
| Lane B after its own rules | <yes/no/n.a.> | |
| After the merge (Lane B replaces Lane A for override fields, null included, except failed crops) | <yes/no> | |
| Validator reading after the same bundle's rules | <yes/no> | |
| Final response shape | <yes/no> | |

First stage where it is wrong: <stage>

## 3. Decision

| First wrong stage | Likely owner | First lever |
|---|---|---|
| Lane A raw, right characters in the wrong format | Postprocess | Rule (lever 2) |
| Lane A raw, characters wrong, empty only on one layout, or a crop lacks the region | Crop | Move an edge or add DPI; check every layout (lever 3) |
| Lane A raw, characters wrong, a hard mark or stroke | Resolution or second lane | Lever 3 or 4 |
| Lane A raw, wrong place or wrong field | Hint | Positional hint (lever 1) |
| Lane B right, merge wrong | Merge (code) | Lever 6, tests first |
| Raw right, the rule made it wrong | Rule | Fix or remove the rule (lever 2) |
| Primary right, validator wrong | Validator or model | Validator model, with staged repeats (lever 5) |
| Everything right, consumer needs another shape | Contract | API boundary behind a config key (lever 6) |
| Handwriting misread after crop, DPI and two hints | Model limit | Escalation loop, then stop and ask |
| Report does not match the image, or ground truth wrong | Data or scope | Stop and ask |

Chosen bucket: <bucket>      First lever: <number and name>      Confidence in this diagnosis: <high / low, and what would change it>
```

Rules of use: "empty with HIGH confidence" means look at the crop and the merge first. A cluster of empty reads on one layout is a crop signature; a scatter of wrong reads is a perception signature. If the first wrong stage is "after the merge", no hint can fix it.

## 7. Rule change record

Use it for every new or changed postprocess rule. A rule can create the problem it measures, so it needs more than a green run.

```markdown
# Rule change record: <form>, rule <type>

Date: <YYYY-MM-DD>      Author: <name>      Profile(s) edited: <profile ids>
Rule entry (JSON, no values copied from ground truth you have not confirmed): <type, fields, params>
Position in the list: <index>, after <rule>, before <rule>      Reason for the position: <rules run in order>

| Check | Result |
|---|---|
| Fields it targets, and whether `fields` is null (null means every key) | <list> |
| Lanes and validators that must carry the same rule (each lane and the validator run the rules of their own bundle before the merge) | <Lane A / Lane B / validator> |
| Does the rule read another field that an earlier or later rule changes? | <yes/no> |
| Pattern or parameter values copied from ground truth? Confirmed by the owner? | <no / yes, who> |
| Whole set run, every changed cell listed | <n cells changed, all expected: yes/no> |
| Blank-expected documents checked (false positives) | <n new non-empty cells> |
| Time-dependent or product-specific rule (uses today's date, a hard-coded field name)? | <yes/no> |
| Config only, or a new rule type (code, tests, build, deployment order)? | <config | code> |

Verdict: <ship | revise | drop>      Reviewer: <name>
```

## 8. Negative result record

Stopping is an outcome. Write it so that nobody repeats the work.

```markdown
# Negative result: <form>, <fieldName>

Date: <YYYY-MM-DD>      Author: <name>
Symptom and owning layer: <...>
Levers tried, in order, with the one-line result of each: <1 hint x<n>, 2 rule, 3 crop or DPI, 4 second lane, probe rounds <n of 3>, 5 model if allowed>
Hint hashes tried: <list of first 8 hex, in the order tried>
Why it stops: <3 rounds used | cause outside wording: merge, validator or model | first pass showed no improvement | gate failed: which>
What the evidence cannot say: <e.g. "one reported document; five release documents">
What the field does now: <stays LOW and goes to review | known failure | deferred to a verifier idea>
Question put to the owner and the answer [OWNER]: <keep as a known failure with LOW confidence | change lever | ask about a model change>
Where to look if the model family changes: <date, model, what to rerun first>
```

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix E: Lever Decision Rules]]

Back to [[Home]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a PM or BU liaison, a QA engineer, a reviewer manager or a director asks about tuning a document-extraction pipeline. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION" or "not verified", keep that wording: the answer depends on the state of the repository on 2026-11-27, counts change, and the demo effect sizes are invented. If a term or question is not here, say so, and point to the chapter that covers it. Rule types and their parameters are in [[Appendix D: Post-Processing Rule Catalogue]]; the lever order and the stop rules are in [[Appendix E: Lever Decision Rules]].

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The pipeline

| Term | Meaning |
|---|---|
| Bundled profile | One self-contained JSON file in the service repository that describes one reading of a form: nine top-level keys (`profile`, `runtime`, `postprocess`, `schema`, `postprocess_rules`, `layout`, `hints`, `prompt`, `features`). At the time of writing there are 25 (Chapter 3) |
| Config versus code | Config is a value in a profile or a feature config (a hint, a rule entry, a crop box, a DPI, a model name, the two second-lane keys); it is reverted by a push. Code is the merge, the rule engine, the response shaping or a new rule type; it needs a pull request, tests, a build and a deployment |
| Failed-crop protection | In the lane merge, the fields of a crop whose model call raised an error are protected: only a non-null Lane B value is applied to them, and a null never clears Lane A. A failed call is not "the cell is empty" |
| Feature config | A JSON per country and form per feature (extraction, confidence validation). It names the profile, the model, the effort and optionally the second lane |
| Lane | One run of the extraction service over the whole input, driven by one bundled profile. Lane A and Lane B are the same service class built twice with different bundles |
| Lane A (primary) | The form's main profile. Whole-page for most forms; some forms are segmented into regions |
| Lane B (secondary) | An optional second profile of the same class that reads a few high-resolution crops for a few fields. Switched on by `secondary_profile_id` and `secondary_override_fields` in both feature configs |
| Lane merge | The step after both lanes: for each field in the override scope, Lane B's value replaces Lane A's value even when it is null, except for fields of failed crops. Keys outside the scope are never touched |
| Layout | The profile key that holds the grid or the custom regions with normalised boxes and the DPI. Empty for whole-page profiles |
| Layout variant | A different printed arrangement of the same form (for example a table that sits higher on one variant). A crop calibrated on one variant can miss another |
| Override fields | The list in `secondary_override_fields` (the same list in both feature configs). If absent, all schema fields of the second profile |
| Postprocess rule | One entry `{type, fields, params}` in the ordered `postprocess_rules` list of a profile. The engine runs the list top to bottom on a copy of the fields |
| Region, band, crop | A part of the page that is rendered at a chosen DPI and sent to the model as one segment. A crop is a region of Lane B; a band is a wide strip of the page |
| Segment merge | Inside one lane, several segments are combined: the first non-null value in segment order wins; a field is null only if every segment returned null |
| Segmented profile | A profile that asks the model per region, with hints per segment and per field. The keys under `hints` decide which fields a segment is asked for |
| Validator | A second reader that re-reads the document with the same bundle (its own model) and feeds the HIGH and LOW decision. It runs the bundle's postprocess rules before the comparison |
| Whole-page profile | A profile with no segment hints and a prebuilt user prompt; one model call per page. The per-field text lives inside that prompt |

### The levers

| Term | Meaning |
|---|---|
| Blast radius | The set of fields and forms a change can move: every field of a whole-page prompt, only the named fields of a rule, only the override fields of a second lane, every form on a code path |
| Hint | The per-field text of a segmented profile, or a row of the whole-page prompt. The cheapest lever to write and the least repeatable one |
| Lever | One kind of change: hint or prompt, postprocess rule, crop or region or DPI, second lane, model or effort, code |
| Lever ladder | The order in which the BU Bugfix procedure pulls levers: hint, rule, crop, second lane, model, code; after free checks. A default, not a law |
| Pin | A rule that forces a canonical value when a pattern matches (`pin_by_pattern`), or an unconditional constant (`set_constant`). A pin copied from unconfirmed ground truth creates the problem it measures |
| Schema description | The text next to a field in the schema. It is sent to the model, so it is a third place where a field is described, next to the hint and the system prompt |
| Shared prompt | A prompt whose text is regenerated for every field of the call (a whole-page prompt). An edit moves cells that have nothing to do with the target |

### Measurement and stopping

| Term | Meaning |
|---|---|
| A/A control | A baseline against a harmless edit or a repeat of itself. It shows the size of "no real change" |
| Baseline | The current deployed behaviour, run on the same frozen set in the same session as the candidate |
| Blank false positive | A cell whose ground truth is blank and that the pipeline filled. A default rule or a contaminating hint creates them |
| BU pack (case pack) | The cases already promoted from earlier business-unit reports of a form, with their confirmed fields. The matrix reruns them separately; no promoted case may get worse on its confirmed fields |
| Candidate | The variant under test: exactly one change compared with the baseline |
| Contagion | A change to a shared prompt that moves other fields, often reproducibly (the same cells flip each time) |
| Control arm | In the probe: the profile as it is, without the diagnostic field. Pass rates always come from this arm |
| Convergence rule (form onboarding) | At the time of writing, per the project's notes (not re-verified in the repository files for this page), iteration stops when exact accuracy exceeds 95 percent, or when 3 consecutive iterations, each using a genuinely different approach, each gain less than 2 percentage points |
| Diagnostic probe | `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`: runs a control arm and a diagnostic arm interleaved, at least 8 runs per arm, on one document and one profile. Method in `ocr_eval_mlflow/docs/field-diagnostic-probe.md` |
| Empty-versus-wrong signature | Wrong reads scatter across documents; empty reads cluster on one layout variant. A cluster of empty cells points at a crop edge or a lane merge, not at perception |
| Escalation loop | The loop for a field that still fails after Lane B, higher DPI and two hint attempts: view, adjust, predict without the field, audit, repeat or stop. At most 3 rounds |
| Escaped HIGH-wrong | A cell that is wrong and HIGH (both readers agree on a wrong value). The gate says it must not be higher than the baseline |
| Failure class | The probe's label for how a read differs from the expected value: `exact`, `empty`, `whitespace_only`, `dropped_chars`, `extra_chars`, `substituted`, `mixed`, `unknown` |
| Fisher exact test | The two-sided test the probe uses to compare control and diagnostic arms. The flag `diagnostic_changes_behaviour` is set when each arm has at least 8 runs and p is below 0.10 |
| Frozen dataset | A dataset version that is immutable; baseline and candidate use the same version. New business-unit cases go to a separate pack |
| Gate | A rule in the procedure that guards against a regression relative to the worst baseline run (for example: p95 latency at most +25 percent). A gate is not a business threshold |
| Hint drift | The same hint text scoring differently in different sessions. A candidate and its baseline are comparable only in the same session, back to back |
| Negative result | A written outcome that a lever did not work, with the levers tried and the question put to the owner. An outcome, not a failure |
| Observer effect | The diagnostic field changes what the model reads. The reported-document gain of the viewing aid is not a gain of the control |
| Overfitting (hint) | A hint that passes only because it contains characters, names or digits from the reported document |
| Per-document regression | A cell (document, field) that was right in every baseline repeat and is wrong in every candidate repeat. Listed before any PASS |
| Spread of the baseline repeats | The minimum to maximum of a metric across the baseline repeats. It is the noise band against which a candidate is judged |
| Staged repeats | Run baseline once and candidate once first (1 + 1). Only if the first pass improves and was audited, run the extra repeats for 3 + 3 in total. Never launch 3 + 3 automatically |
| Stop-and-ask list | The conditions in the BU Bugfix agent file under which the agent stops and asks the user (Appendix E) |

---

## Frequently asked questions

### Levers and order

**1. Which lever do I pull first?** Run the free checks first (logs, a diff of the deployed config against git, whether the image shows the field, one document as a smoke test). Then follow the ladder: hint or prompt, rule, crop or region or DPI, second lane, model or effort, code. If the symptom is clearly a format problem, go straight to a rule. The symptom table in Chapter 2 names the owning layer.

**2. Why is a hint on a whole-page prompt not "cheap"?** It is cheap to write and wide in effect: the model regenerates every field of the call from the whole text, so an edit can move unrelated cells, and the same cells can flip each time. A crop hint touches only the crop's fields. A second-lane crop leaves the whole-page prompt alone.

**3. When is a rule better than a hint?** When the right output can be computed from what the model already returned or from another field: a format, a width, a separator, a constant, an exclusive layout, a default the consumer requires. A hint is a request that the model follows some of the time; a rule is a function with no variance.

**4. Why can a rule not fix a misread character?** A rule works on text and cannot see the image. If the characters are wrong, a rule cannot make them right. Likewise an era conversion cannot repair a year that lost its era marker.

**5. When do I need a second lane?** When one sparse field needs a different view (a higher DPI, a tighter crop) and edits to the whole-page prompt are ineffective or contagious. It is config: two keys in both feature configs plus a second profile. Give it its own postprocess rules and a hint review.

**6. Is changing the model a normal lever?** It is lever 5, after levers 1 to 4. It moves every field of the lane, needs owner approval and a full-set run. In one documented case a switch fixed the reported document and regressed 7 of 13 release documents.

### Pipeline and merge

**7. Does each lane run its own postprocess rules?** Yes. Each lane applies the rules of its own bundle to its own raw values before the merge, and the validator applies the rules of its bundle before the comparison. A rule that exists only in Lane A's profile does nothing for a Lane B value.

**8. What happens when Lane B returns null for an override field?** The null replaces Lane A's value. The trusted reader wins even when it returns nothing, so a Lane A value that Lane B did not confirm is not kept. Only the fields of crops that failed with an error are protected: for them only a non-null Lane B value is applied.

**9. Is an older measurement of the merge still valid?** Not for comparison. An older merge applied only non-null overlay values. Results measured before the change were produced with the old rule and are not comparable with new runs; only the direction is stated in Chapter 8.

**10. How many rule types exist and which are unused?** At the time of writing the registry holds 23 rule types. 21 are used by at least one of the 25 bundled profiles; `pin_by_pattern` and `set_constant` are used by none. Re-count before you quote it (Appendix D shows how).

**11. Is there a rule that splits a comma separated list into a list?** No. The only splitting rule is `slash_split_value_map`: it splits a string on a separator (default `/`), maps each token through a lookup and rejoins it into a string. List shaping is not a rule: the API shapes the listed fields into a list at the result endpoint, driven by `response_list_fields` in the feature config. Inside the pipeline everything stays text.

**12. Does a DPI change always help?** No. DPI belongs to the layout. A whole-page profile has an empty layout, so a DPI value on it has no region to apply to (Chapter 4). A higher DPI on a crop costs image size and latency, and a taller crop can bring in distractors.

### Measuring and stopping

**13. How many runs do I need before I believe a hint?** The probe needs at least 8 runs per arm, and the procedure replicates to 16 before believing a pass. The A/B is staged: 1 baseline and 1 candidate first, 3 plus 3 only after an improvement and an audit. One run is a lottery ticket.

**14. What is an A/A control and why do I need one?** It runs the baseline against a harmless edit. In one case rewording an unrelated row moved the count of wrong-but-HIGH values from 12, 13 and 13 to 14, 14 and 17. Without the spread you would reject a change that did nothing.

**15. Why does the same hint score well on Monday and badly on Wednesday?** Results drift between sessions: in one case the same hint scored 15 of 16 and later 6 of 16. Compare a candidate with its baseline in the same session, back to back, and keep every hint file with its hash.

**16. Why does "leave this empty if ..." not work?** The model fills what it can read. In a measured case, on a form with two exclusive layouts, the instruction changed nothing. Compute the exclusivity with a rule that reads another field.

**17. Can I ship the diagnostic field of the probe?** No. It is a viewing aid, never part of a prediction, schema or profile file. It changes behaviour (observer effect). In one case it fixed the reported document and broke the release documents.

**18. Is a pass in the probe an approval?** No. A probe pass is a hypothesis. A shipped change still needs the plan, the frozen-dataset A/B, the gates and the BU pack. A smoke, one document or a local run is never DEV, UAT or production approval.

**19. How many escalation rounds are allowed?** At most 3, with the user told at the start of each. Stop earlier when the cause lies outside wording (the merge, the validator, a different model). Then record a negative result and ask: keep as a known failure with LOW confidence, change the lever, or ask the owner about a model change.

**20. What does a per-document regression list add to an aggregate?** It shows who paid for the gain. In one case +7 documents hid 2 printed-layout documents that regressed or stayed empty. Name every regressing document and its class; an accepted regression is a written decision.

**21. Can a result from a local run prove the production behaviour?** Not always. A rare, validator-only effect (3 of 40 real jobs in one case) did not appear in local runs; the proof was real jobs after the deploy. Latency of a sequential probe is not comparable with a matrix run.

**22. What if I cannot reproduce the bug on the current base?** Reproduce on the current base and its current model first. In one case the unchanged base already read the document correctly, the owner decided not to ship, and the fix commits were kept under a tag. Shipping nothing can be the right result.

### Hints, rules and the demo

**23. How do I word a hint?** Use general wording and one change at a time. State where (positional), define the blank answer, never copy characters, names or digits from a real document, and check the description and the other sentences for conflicts. Appendix A has the hint record.

**24. Why do I need the hash of a hint?** A profile edited during a run contaminates it, a harness that reads a modified worktree profile can mislabel arms, and a tried wording must be findable. Hash the file with the same method every time (for example `shasum -a 256 <file>`).

**25. Can I trust the numbers of the lever simulator?** No for effect sizes. **SIMULATION: effect sizes are invented.** The demo shows how levers, rules, the merge and the verdict logic behave. Its thresholds (one cell of allowance, floors of 2 and 5 points) are demo choices, not repository thresholds. 17 of the 23 rule types are implemented in it.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix E: Lever Decision Rules]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Post-Processing Rule Catalogue]]

> AI reader note: this page lists the real production commands that matter for lever experiments (the field diagnostic probe, the smoke matrix, configuration comparison and profile checks) and every command of the lever simulator demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified by reading their argument parsers and docstrings on 2026-11-27; none was run against a cloud service for this page. Demo commands were all run. Several production commands call a model provider or read cloud resources: read the "Changes anything?" column before you run one, and ask the user before any command that writes to a cloud resource.

---

## Conventions

- Production paths are relative to the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. Scripts in the service repository (`OCR_AWS/vision-document-ocr-service`) are run with that repository's own virtual environment.
- Exit codes: `0` success. A script that ends with an exception or `SystemExit("message")` exits `1`. `argparse` errors exit `2`. Where a tool uses another convention, the entry says so.
- "Changes anything?" answers one question: does the command write a file, a run record or a cloud resource? "Read-only" means it only reads.
- Commands that read AWS need a valid SSO session (`aws sso login --profile <sso-profile> --no-browser`; the user opens the URL). Profile names, regions and table names come from the project profile or the script's defaults; they are not repeated here.
- Never paste raw probe output (`raw.txt`) or document values into chat, tickets or documents.
- Do not confuse two meanings of "lane". In the service, Lane A and Lane B are the two extraction passes (whole page and crops, see [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]]). In the smoke matrix, "lane" is an execution target: `ocr_eval_local`, `ocr_aws_local`, `ocr_aws_dev` or `ocr_aws_uat`.

### Which command, when

| You want to know | Run | Changes anything? |
|---|---|---|
| How a handwritten field is misread (dropped character, joined groups) without trusting one run | `field_diagnostic_probe.py` | Writes a local folder; calls the model provider |
| Whether a hint or profile change helps on the frozen set | the smoke matrix (`run_smoke_matrix.py`), dry run first | Dry run writes a plan file; a real run calls the endpoint or model |
| Whether the configuration an experiment uses is the deployed one | `compare_deployed_config.py` | Read-only (reads the deployed tables) |
| What a config push changed | `config_snapshot.py backup` before and after, then `diff` | Writes local backup folders; reads the deployed tables |
| Whether the deployed profile payload equals the repository file | `check_dynamodb.py --compare-local` | Read-only (reads one table) |
| Whether every bundled profile is structurally valid | `validate_all_profiles.py` | Read-only |
| Whether the evaluation mirror equals the service config | `sync_ocr_aws_config_mirror.py --check` | Read-only without `--manifest` |
| Whether a rule or merge change behaves as the demo says | `check_parity.py` (demo) | Read-only |
| What a lever does to every document, with no cloud and no cost | `run_demo.py ab ...` (demo) | Read-only |

## Production commands

### A. The field diagnostic probe

#### `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`

Purpose: find out how a field is read wrongly, with an in-memory copy of a bundled profile that has one extra "diagnostic" text field placed before the target. Two arms run interleaved: `control` (profile as is) and `diagnostic` (with the field). The arms are compared with Fisher's exact test. The profile files are never edited. Method and limits: [[7. The Escalation Loop: Seeing What the Model Sees]].

Run it from the service checkout under test, with that checkout's Python (the script imports the service code). Method text in the repository's probe document:

```
cd OCR_AWS/_worktrees/<ticket>
env -u AWS_PROFILE ./.venv/bin/python ../../../ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py \
  --tag <tag> --profile-id <profile_id> --target <fieldName> \
  --image <doc> --gt-csv <two-header-row ground truth csv> [--repeats 8] [--hint-file hint.txt]
```

| Option | Meaning | Default |
|---|---|---|
| `--tag` | Label of the run; names the output folder (required) | none |
| `--profile-id` | Bundled profile to load (required) | none |
| `--target` | Field whose reading is diagnosed (required) | none |
| `--image` | Image to read; repeatable (required) | none |
| `--gt-csv` | Two-header-row ground truth CSV (row 0 labels, row 1 keys); repeatable. Needs a column keyed with the target name | none |
| `--repeats` | Runs per image per arm; fewer than 8 is refused unless `--allow-small-n` | 8 |
| `--allow-small-n` | Wiring check only; the result must not be quoted | off |
| `--arms` | `both`, `control` or `diagnostic` (use `control` for a single-arm "predict without the field" pass) | `both` |
| `--hint-file` | Text file replacing the default diagnostic hint; report its hash and never edit it between arms | built-in text |
| `--segment-id` | Limit injection to these segments; repeatable | all segments with a hint for the target |
| `--out-dir` | Output folder; must be under `/tmp` or `~/ocr_runtime` and outside the workspace git repository (the tool refuses anything else) | `~/ocr_runtime/diagnostic_probe/<tag>` |
| `--country`, `--channel` | Used to resolve the model provider key | `jp`, `batch` |

Changes anything? Writes `summary.json` (masked: lengths, difference classes, short fingerprints, image hash prefix, checkout head and dirty flag, model, hint hash, observer-effect result) and `raw.txt` (mode 0600; contains expected values, read values and the model's text) to the output folder. Calls the model provider once per run: sequential, no concurrency, so latency is not comparable with matrix runs. Exit: `0` when done; a missing ground-truth column or too few repeats stops with a message (exit `1`); argument errors exit `2`.

A probe finds candidates. It never replaces the A/B on the frozen set ([[Appendix E: Lever Decision Rules]]).

### B. The smoke matrix

#### `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py`

A thin entry point to `ocr_eval_mlflow.experiments.matrix.main`: it plans and runs a matrix of forms by execution lane. Use it for profile or hint experiments on the frozen set and for comparing the local evaluation lane with a deployed one. The options below are the ones relevant to lever experiments; the parser has more (timeouts, polling, retries), see `--help`.

| Option | Meaning | Default |
|---|---|---|
| `--input-root` | Folder holding the input documents per form (required) | none |
| `--project-config` | Project configuration file | none |
| `--config-root` | Local configuration root (forms, policies, bundles) | none |
| `--ocr-aws-config-root` | Mirrored service config containing `feature_configs/` and `bundled_profiles/` | none |
| `--ocr-aws-config-backend` | `file` or `dynamodb` | `file` |
| `--ocr-aws-config-bootstrap` | `none` or `appconfig` | `appconfig` |
| `--ocr-aws-root` | Path of the service checkout | none |
| `--forms` | One or more forms | all registered forms |
| `--lane` | Execution lane, repeatable: `all`, `ocr_eval_local`, `ocr_aws_local`, `ocr_aws_dev`, `ocr_aws_uat` (`all` cannot be combined with another) | all |
| `--environment` | `all`, `local`, `dev` or `uat`; keeps only lanes of that environment | `all` |
| `--documents-per-form` | Documents per form | 5 |
| `--all-documents` | Use every document | off |
| `--document-concurrency` | Documents in flight | 1 |
| `--ground-truth-map` | JSON mapping form names to two-row ground truth CSVs | none |
| `--dataset-version` | Dataset version label | `smoke-v1` |
| `--bu-cases` | `auto` runs the newest BU-reported cases after the run and scores only confirmed fields; `off` skips; never with `--official-snapshot` | `auto` |
| `--dry-run` | Write the plan and stop | off |
| `--confirm-uat` | Required to run the `ocr_aws_uat` lane for real | off |
| `--out-dir` | Output folder | derived |

Changes anything? `--dry-run` writes only `matrix_plan.json` and prints its path. A real run calls the model or the selected endpoint, writes `matrix_summary.json` and per-run artefacts, and accepts a tracking URI (`--mlflow-tracking-uri`). The UAT lane needs `--confirm-uat`; ask the user first. Exit: `0` when no outcome failed, `1` when at least one outcome is `FAILED` or a validation error stops the run (the message is printed); `2` for argument errors. Always dry-run first and read the plan.

### C. Configuration comparison and snapshots

#### `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py`

Purpose: read-only check that the configs an experiment will use are the deployed ones. Compares the feature configs of one `country#doc_type` and every bundled profile they reference (`profile_id`, `secondary_profile_id`) between the local repository and the deployed tables. Run it before trusting any metric as "production behaviour".

```
python scripts/compare_deployed_config.py --profile <sso-profile> --country <cc> --doc-type <doc_type> [--git-ref HEAD]
```

| Option | Meaning |
|---|---|
| `--profile` | AWS SSO profile (required) |
| `--country`, `--doc-type` | The feature config to compare (required) |
| `--git-ref` | Read the local side from this git ref instead of the working tree (`HEAD` ignores uncommitted edits) |
| `--region`, `--feature-table`, `--profile-table` | Overrides of the defaults |

Changes anything? Read-only; nothing is written to the deployed tables. Long text is shown as length and hash. Exit: `0` identical, `1` differences, `2` cannot read.

#### `ocr_eval_projects/scripts/bugfix/config_snapshot.py`

Purpose: back up and compare deployed pipeline config (the profile and feature-config tables). Use it for before and after of a push: `backup`, push, `backup` again, `diff`.

```
python ocr_eval_projects/scripts/bugfix/config_snapshot.py [--project <project>] backup --env {dev,uat,prod} --ticket <ticket> --filter <substring> [--label before]
python ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left folder> <right folder>
```

| Option | Meaning |
|---|---|
| `--project` (before the subcommand) | Project to read the environment profile from |
| `backup --env` | `dev`, `uat` or `prod` (required) |
| `backup --ticket` | Case that receives the evidence folder (required) |
| `backup --filter` | Substring that must appear in the item JSON, for example a profile id (required) |
| `backup --label` | Folder label (default `before`) |
| `diff left right` | Two backup folders |

Changes anything? `backup` reads DynamoDB and writes JSON files to the case's evidence folder (local, git-ignored). `diff` is read-only: it reports added, removed and changed keys, never values. Exit: `diff` returns `0` when nothing differs and `1` when something does.

#### `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py`

Purpose: validate that the bundled profile item in DynamoDB exists, is valid JSON and, with `--compare-local`, matches the local files. Options: `--table-name`, `--region`, `--profile-id`, `--config-root` (default `app/pipeline/resources`), `--compare-local`. Read-only. Exit: `1` with the list of errors when a check fails; otherwise it prints PASSED.

### D. Rule and profile checks

| Command | What it checks | Changes anything? | Exit |
|---|---|---|---|
| `OCR_AWS/vision-document-ocr-service/scripts/validate_all_profiles.py` (no options) | Every bundled profile: JSON structure, schema presence and completeness, postprocess rules presence, extraction-mode compatibility, completeness score | Read-only | `0` ok, `1` when a profile needs action |
| `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --source-root <service resources> --mirror-root <mirror> --check` | The evaluation mirror equals the service's `bundled_profiles` and `feature_configs` byte for byte | Read-only; `--manifest <file>` writes a report. `--write` (instead of `--check`) copies files into the mirror | `0` PASS, `1` differences |
| `ocr_eval_mlflow/scripts/audit/validate_bundles.py [--root config/bundles]` | Inventories and validates the unified JSON bundles | Read-only (prints JSON) | `0` |
| `ocr_eval_mlflow/scripts/audit/validate_feature_config_profiles.py --matrix-root <dir> --form <f> --lane <l> --output <file>` | Profile identity configured for each selected form and lane (`--form` and `--lane` repeatable; `--config-root`, `--country` optional) | Writes the output file | `0` PASS, `1` otherwise |
| Service tests `tests/test_postprocess_engine.py`, `tests/test_service_merge_strategy.py`, `tests/test_validator_postprocess_parity.py` | The rule engine, the lane merge and the validator-runs-rules behaviour | Run with the service's own Python and pytest | pytest codes |

The three service test files are where the behaviour described on pages 3 and 6 is pinned. Run them, with the service's Python, after any change to the rule engine or the merge.

### What this page could not verify

- The probe and the matrix were not run for this page (they call a model or endpoint). Their options come from the argument parsers and the repository's probe document.
- Whether the matrix's real run records MLflow runs in every mode was not traced end to end; it has a tracking-URI option.
- Default table names, region and profile ids are intentionally not listed; read them from `--help` or the project profile.

## Demo commands

All demo commands run from the `lever_simulator_demo/` folder with the standard library only. Use `python3 -B` so that no `__pycache__` folders are written. Every output block prints the sentence "SIMULATION: effect sizes are invented" where it shows an effect size. Seeds are fixed; nothing depends on the date.

Exit codes of `run_demo.py`: `0` ok or PASS, `1` FAIL, `2` bad usage (unknown scenario, symptom, document or target; `--repeats` below 1), `3` INCONCLUSIVE. Only `ab` returns `1` or `3`.

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The documents, layouts and error profiles | `run_demo.py world` | 0 |
| The six levers and the 16 scenarios | `run_demo.py levers` | 0 |
| The rule engine, order and traps | `run_demo.py rules` | 0 |
| The two merges, or one document through both lanes | `run_demo.py merge [--doc D004 --scenario second_lane_failures]` | 0, 2 |
| One scenario measured | `run_demo.py evaluate --scenario <name>` | 0, 2 |
| A candidate against a baseline with a verdict | `run_demo.py ab --candidate <name> [--baseline <name>] [--target <field>]` | 0, 1, 2, 3 |
| The lever order for a symptom, or the escalation loop | `run_demo.py ladder --symptom <key>` or `--field <name>` or `--escalate` | 0, 2 |
| The four traps | `run_demo.py traps` | 0 |

### `tools/run_demo.py world`

`--show N`: how many documents to list (default 6). Prints the 40 documents (data seed 7: layout A 22, B 12, C 6), the 8 scored fields with their invented reader profiles (`fmt`, `wrong`, `empty` rates for Lane A and Lane B), the row position of each crop-able field per layout, the default Lane B crops and the reported document. Read-only. Exit `0`.

### `tools/run_demo.py levers`

`--scenario <name>`: describe one scenario in detail. Without it: the six levers (hint, rule, crop or margin or DPI, second lane, model, code), their blast radius, undo and cost, then the 16 scenario names: `baseline`, `shipping_rules`, `hint_shared_a`, `hint_shared_b`, `hint_overfit`, `rules_wrong_order`, `rules_default_remarks`, `dpi_lane_a`, `second_lane`, `second_lane_rules`, `second_lane_failures`, `second_lane_legacy`, `crop_margin`, `crop_edge`, `strong_model`, `pin_gt_typo`. Exit `0`, or `2` for an unknown scenario.

### `tools/run_demo.py rules`

No options. Prints the 17 implemented rule types with parameters, worked examples on invented data, the order-is-semantics example, the "a rule sees the current value of another field" example, the loud failure on an unknown type, and the two rule sets of the demo. Exit `0`. See [[Appendix D: Post-Processing Rule Catalogue]].

### `tools/run_demo.py merge`

| Option | Meaning | Default |
|---|---|---|
| `--doc` | Trace one document through both lanes (for example `D004`) | none (print the merge semantics) |
| `--scenario` | Scenario for the trace | `second_lane_rules` |
| `--seed` | Noise seed for the trace | 101 |

Exit `0`; `2` for an unknown document or scenario.

### `tools/run_demo.py evaluate`

| Option | Meaning | Default |
|---|---|---|
| `--scenario` | Scenario to measure | `baseline` |
| `--repeats` | Repeats with seeds 101 and up | 3 |
| `--seed` | One single run with this seed | none |
| `--against` | List per-document regressions and improvements against this scenario | none |

Prints exact rate per field, per layout, blank false positives, confidence counts, cell classes, the five lowest documents and the simulated wall time. Exit `0`; `2` for an unknown scenario.

### `tools/run_demo.py ab`

| Option | Meaning | Default |
|---|---|---|
| `--candidate` | Candidate scenario (required) | none |
| `--baseline` | Baseline scenario | `shipping_rules` |
| `--target` | `form` or a field name | `form` |
| `--repeats` | 1 = first-pass screen; 3 = full run; below 1 is a usage error | 3 |
| `--accept DOC:FIELD` | A regression the owner accepted in writing; repeatable | none |

Baseline repeats use seeds 101, 102, 103; candidate repeats use 201, 202, 203. Verdict rules (the docstring of `tools/ab.py` has the full list): the noise band is the minimum to the maximum over baseline repeats; the target is "improved" only if the whole candidate band lies above the whole baseline band; gates compare the pooled candidate with the worst baseline run; a cell that was right in every baseline repeat and wrong in every candidate repeat is a regression (none = PASS, one = WITHIN_NOISE, two or more = FAIL); fewer than 3 repeats can never be PASS or FAIL. Exit: `0` PASS, `1` FAIL, `2` bad usage, `3` INCONCLUSIVE.

### `tools/run_demo.py ladder`

At most one of `--symptom <key>`, `--field <name>` or `--escalate` (mutually exclusive); with none of them it prints the table of symptoms with their owning layer and first lever. `--scenario` (default `baseline`) is the scenario measured with `--field`. Symptom keys: `contract_shape`, `empty_one_layout`, `era`, `format`, `handwriting_limit`, `layout_contradiction`, `mark_empty`, `report_mismatch`, `wrong_after_lane`, `wrong_place`. Exit `0`; `2` for an unknown symptom. An unknown `--field` name does not fail: it prints "Nothing to pull." and exits `0`.

### `tools/run_demo.py traps`

No options. Prints the four traps with the verdict and the rule each one teaches. Exit `0`.

### Helpers

| Command | What it does | Exit |
|---|---|---|
| `python3 -B tools/capture_expected.py` | Re-runs every command in `EXPECTED_OUTPUT.md` and rewrites the file (this is the only demo command that writes a file) | 0 |
| `python3 -B tools/capture_expected.py --check` | Prints PASS or FAIL without writing | 0 PASS, 1 out of date |
| `python3 -B tools/check_parity.py --service-root <checkout>` | Compares the demo's rule engine and merges with the real service code; needs the service's own Python | 0 identical, 1 differences, 2 usage or import error |

The parity check, run for this page with the service's own Python, compared 185 rule cases and 374 merge cases and printed "0 difference(s)" (exit `0`). The same command with a Python that lacked the service's dependencies stopped with an import error and exit `2`.

### The tests

```
python3 -B -m unittest discover -s tests
```

98 tests, about 7 seconds, exit `0` when all pass.

### Small oddities of the demo

- `ab --accept` ignores an entry that is not in the form `DOC:FIELD` instead of reporting a usage error: the verdict is simply computed without it.
- `ladder --field` accepts any name; only the output ("Nothing to pull.") shows that it matched nothing.

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[9. Live Demo: The Lever Simulator Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Post-Processing Rule Catalogue]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Post-Processing Rule Catalogue

# Appendix D: Post-Processing Rule Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Lever Decision Rules]]

> AI reader note: this is the single list of the postprocess rule types that the service registers, with their parameters, what each does, an invented example, lane placement notes, traps and how many bundled profiles use it. Everything was read in `OCR_AWS/vision-document-ocr-service/app/pipeline/postprocess_engine.py` and in the bundled profiles on 2026-11-27, and every example was run against that engine (the outputs shown are the real ones; the data is invented). Counts change: re-count before you quote them (section 3 shows how). Parameter names and defaults are exactly as in the code; do not invent others. A rule can never repair a misread character: it works on the text the model already returned. Chapter 6 explains when to choose a rule; [[Appendix E: Lever Decision Rules]] says when a rule is the next lever. Never copy a real value into a rule: parameters copied from unconfirmed ground truth create the problem they measure (Case A).

---

## 1. How the engine behaves

| Behaviour | What the code does |
|---|---|
| Entry point | `run_postprocess_rules(fields, rules)` returns a new dictionary; the input is not changed |
| Order is semantics | Rules run strictly in list order. A later rule sees what an earlier rule produced |
| `type`, `fields`, `params` | A rule is `{type, fields, params}`. `fields` is a list of names; `null` means every key present. `params` depends on the type |
| Unknown type | Raises `ValueError("Unsupported postprocess rule type ...")`. A typo is loud |
| No new keys | A rule touches only keys that already exist in the dictionary. A named field that is absent is skipped, never created. Two types write a key on purpose: `era_date_convert` (its target field) and `fna_objectives` (its output field) |
| Rules that ignore `fields` | `era_date_convert` (uses `mappings`), `policy_backdating` (uses `policy_field` and `dob_field`) and `fna_objectives` (uses `options`). Setting `fields` on them does nothing |
| Non-string values | Most rules touch only `str` values and skip `None`, numbers, booleans and lists. Exceptions are listed per rule (`normalize_whitespace` and `presence_to_label` coerce) |
| Where it runs | Each lane runs the rules of its own bundle on its own raw values before the merge; the validator runs the rules of its bundle before the comparison (Chapter 3 and 6) |
| Config versus code | A rule entry is config (a push). A new rule type is code: a `_rule_<type>` function with the signature `(fields, rule) -> dict` plus one line in `_RULE_HANDLERS`, then tests, a build and a deployment |
| Tests | `tests/test_postprocess_engine.py` in the service repository |
| Database numbers | Config values loaded from the database can arrive as decimals; `era_date_convert` casts the base years to integers where it uses them, and any new rule needs the same care |

## 2. The registry at a glance

At the time of writing `_RULE_HANDLERS` holds 23 types. 21 are used by at least one of the 25 bundled profiles; `pin_by_pattern` and `set_constant` are used by none. 23 profiles carry rules (120 rule entries in total); 2 carry none. All 3 second-lane (Lane B) profiles carry at least one rule.

| # | Type | Family | Key parameters | Profiles using it | Rule entries |
|---|---|---|---|---|---|
| 1 | `strip_whitespace` | Whitespace | none | 3 | 3 |
| 2 | `normalize_whitespace` | Whitespace | none | 2 | 2 |
| 3 | `ideographic_spacing` | Whitespace | none | 3 | 4 |
| 4 | `strip_cjk_inner_spaces` | Whitespace | none | 1 | 2 |
| 5 | `strip_trailing_cjk_note` | Whitespace | none | 2 | 2 |
| 6 | `char_map` | Characters | `map` | 16 | 19 |
| 7 | `unicode_normalize` | Characters | `form` | 1 | 1 |
| 8 | `value_map` | Lookup | `map`, `case_insensitive` | 5 | 31 |
| 9 | `slash_split_value_map` | Lookup | `map`, `separator`, `join_with` | 2 | 2 |
| 10 | `null_if_in` | Lookup | `values`, `case_insensitive` | 2 | 4 |
| 11 | `code_normalize` | Lookup | `strip_chars_pattern`, `uppercase` | 2 | 2 |
| 12 | `regex_replace` | Pattern | `pattern`, `repl` | 6 | 27 |
| 13 | `pin_by_pattern` | Pattern | `pattern`, `canonical`, `branches` | none today | 0 |
| 14 | `era_date_convert` | Dates | `mappings`, `era_base_years`, `drop_source_fields` | 3 | 3 |
| 15 | `pad_slash_date` | Dates | `pattern` | 1 | 1 |
| 16 | `confusable_date_normalize` | Dates | none | 2 | 2 |
| 17 | `conditional_null` | Cross-field | `when_field`, `when_values_in` or `when_present`, `case_insensitive` | 4 | 6 |
| 18 | `presence_to_label` | Cross-field | `true_label`, `false_values` | 2 | 2 |
| 19 | `policy_backdating` | Cross-field | `policy_field`, `dob_field` | 2 | 2 |
| 20 | `fna_objectives` | Cross-field | `options`, `investment_suboptions`, `output_field` | 2 | 2 |
| 21 | `default_if_empty` | Defaults | `value` | 1 | 1 |
| 22 | `set_constant` | Defaults | `value` | none today | 0 |
| 23 | `hk_id_normalize` | ID repair | none | 2 | 2 |

Pairs that look related and are not the same: `value_map` and `slash_split_value_map` (the second one lower-cases tokens and has no `case_insensitive` switch); `pin_by_pattern` and `set_constant` (a pin fires only when a pattern matches, a constant always fires); `default_if_empty` and `set_constant` (the first fills only blanks); `pad_slash_date` and `regex_replace` (a static replacement string cannot zero-pad).

## 3. How to count (and re-count) usage

Read the registry: count the keys of `_RULE_HANDLERS` in `postprocess_engine.py`. Count usage: for each file in `app/pipeline/resources/bundled_profiles/`, read the top-level key `postprocess_rules` (a list of `{type, fields, params}`; it can be empty) and count `type` values per file and in total. A rule entry with only a `type` (no `fields`, no `params`) is valid. Do not search the files for the type name as text: a description can contain the word.

```python
import json, glob, collections
usage = collections.defaultdict(set); entries = collections.Counter()
for path in sorted(glob.glob("app/pipeline/resources/bundled_profiles/*.json")):
    for rule in json.load(open(path)).get("postprocess_rules") or []:
        usage[rule["type"]].add(path); entries[rule["type"]] += 1
for rule_type in sorted(usage):
    print(rule_type, len(usage[rule_type]), entries[rule_type])
```

Run it from the service repository root. It only reads files. Types missing from its output are the ones no bundled profile uses today.

## 4. The catalogue

Notation: `U+3000` is the ideographic (full-width) space. Examples show a rule and the effect on invented data; `->` means "becomes". Every output below was produced by the real engine.

### Whitespace and spacing

#### 1. `strip_whitespace`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Strips leading and trailing whitespace from string values. Touches no other value |
| Invented example | `{"type": "strip_whitespace", "fields": ["name"]}`: "  Ab Cd \n" -> "Ab Cd"; a number in another field is untouched |
| Lane placement | Put it in the lane that produces the padded value, and in the validator's bundle (the same bundle) so the comparison sees the same text |
| Traps | It does not touch inner whitespace, including an ideographic space inside a value (an ideographic space at either end is stripped, because Python counts it as whitespace; tested). Numbers, booleans and lists are skipped |
| Bundled profiles | 3 profiles, 3 entries |

#### 2. `normalize_whitespace`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Coerces every non-null value to a string, replaces U+3000 with a space, collapses every whitespace run to one space and strips |
| Invented example | `{"type": "normalize_whitespace", "fields": ["note", "count"]}`: note "a" + U+3000 + " b" + tab + " c" -> "a b c"; count 5 -> "5" |
| Lane placement | Per lane, as for any rule. Use `fields` to list the text fields |
| Traps | With `fields` null it hits every key: a boolean `true` becomes the string "True" and a list `["x", "y"]` becomes the string "['x', 'y']". It also removes the ideographic space that `ideographic_spacing` writes, so it must not run after it on the same field |
| Bundled profiles | 2 profiles, 2 entries (both without `fields`, so every key is touched) |

#### 3. `ideographic_spacing`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Splits a string on ASCII spaces; if there is more than one token, joins them with U+3000. A single token is left unchanged |
| Invented example | `{"type": "ideographic_spacing", "fields": ["nm"]}`: "ab cd" -> "ab" + U+3000 + "cd" |
| Lane placement | If Lane B owns a name field and Lane A's profile joins name parts with U+3000, Lane B's profile needs the same rule, or the values arrive in a different format (Chapter 6) |
| Traps | Only ASCII spaces are split: a tab or a value that already holds U+3000 is not normalised. Repeated spaces collapse to one separator. It fires on every multi-token value of the field, including free text |
| Bundled profiles | 3 profiles, 4 entries (one of them a second-lane profile) |

#### 4. `strip_cjk_inner_spaces`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Removes whitespace that sits between two CJK or full-width characters (ranges U+3000 to U+9FFF and U+FF00 to U+FFEF). The ideographic space itself is whitespace and is removed too |
| Invented example | `{"type": "strip_cjk_inner_spaces", "fields": ["nm"]}`: two ideographs separated by a space -> the two ideographs joined |
| Lane placement | Per lane and validator, like every rule |
| Traps | It removes the separator that `ideographic_spacing` creates between two CJK name parts: the two rules do opposite things, so never put both on the same field. A space between a Latin letter and a CJK character is kept |
| Bundled profiles | 1 profile, 2 entries |

#### 5. `strip_trailing_cjk_note`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Removes whitespace followed by a block of CJK or full-width characters at the end of a string (U+4E00 to U+9FFF, U+3000 to U+303F, U+FF00 to U+FFEF), then strips |
| Invented example | `{"type": "strip_trailing_cjk_note", "fields": ["place"]}`: "Tokyo " + two ideographs -> "Tokyo" |
| Lane placement | Per lane and validator |
| Traps | It cannot tell an annotation from data: a legitimate value that ends with a space and ideographs loses them (a given name written in ideographs after a space would be cut). Hiragana and katakana are outside its ranges, so a trailing kana note stays. Apply it only to fields where a trailing CJK block is known to be a note |
| Bundled profiles | 2 profiles, 2 entries (both without `fields`) |

### Characters and width

#### 6. `char_map`

| Item | Entry |
|---|---|
| Parameters | `map`: single character to replacement string |
| What it does | Replaces individual characters 1:1 in string values. A single compiled pattern is applied, so replacements are not chained |
| Invented example | `{"type": "char_map", "fields": ["nm"], "params": {"map": {"（": "(", "）": ")"}}}`: "（ab）" -> "(ab)". The reverse map restores full-width brackets (Case X) |
| Lane placement | The most common rule: 16 profiles. A model swap in the primary lane can create a new separator in list fields; a per-field `char_map` in that lane's bundle removes it (Case T). The second lane needs its own copy |
| Traps | Keys must be single characters: a key with two characters puts both characters in the match set and the lookup then fails with a `KeyError` at run time (tested: key "ab", value "a" raised an error). An empty `map` returns the fields unchanged. It does not fold width in general: that is `unicode_normalize` |
| Bundled profiles | 16 profiles, 19 entries (including 1 second-lane profile) |

#### 7. `unicode_normalize`

| Item | Entry |
|---|---|
| Parameters | `form` (default "NFKC") |
| What it does | Applies Python's `unicodedata.normalize` to string values |
| Invented example | `{"type": "unicode_normalize", "fields": ["a", "b"]}`: full-width "ABC12" -> "ABC12"; half-width "ｶ" + voiced mark -> the single full-width katakana |
| Lane placement | Same as other rules; put it before value maps and lookups so they see one width |
| Traps | NFKC changes more than width: full-width brackets become ASCII brackets and compatibility characters are rewritten. If a later `char_map` restores full-width characters, order the two deliberately. It is the opposite of what a consumer wants if the consumer needs full-width output |
| Bundled profiles | 1 profile, 1 entry |

### Lookups

#### 8. `value_map`

| Item | Entry |
|---|---|
| Parameters | `map`: string to value (the value may be any JSON type); `case_insensitive` (default true) |
| What it does | Exact-match substitution: tries the stripped value as is, then (if case-insensitive) its lower-cased form. No match leaves the value unchanged |
| Invented example | `{"type": "value_map", "fields": ["ans"], "params": {"map": {"yes": "Y", "no": "N"}}}`: "Yes" -> "Y"; "maybe" unchanged |
| Lane placement | Put one per field group; the validator runs the same map, so both readings land on the same label |
| Traps | The lower-cased lookup finds only lower-case keys: with the map `{"Yes": "Y"}` the value "yes" is not mapped (tested: stays "yes"). Matching is on the whole value, so "Yes, signed" is not matched. A mapped value is not re-checked by a later map unless that map is placed after it. The map is the cheapest place to copy a ground-truth wording that has a typo |
| Bundled profiles | 5 profiles, 31 entries (the most entries of any type) |

#### 9. `slash_split_value_map`

| Item | Entry |
|---|---|
| Parameters | `map`: lower-case token to replacement; `separator` (default "/"); `join_with` (default " / ") |
| What it does | Splits a string on the separator, strips each token, maps each token through `map` using the lower-cased token (an unmapped token stays as it is), and rejoins with `join_with` into one string |
| Invented example | `{"type": "slash_split_value_map", "fields": ["doc"], "params": {"map": {"passport": "PP", "id card": "ID"}}}`: "Passport/ID Card" -> "PP / ID" |
| Lane placement | Per lane and validator |
| Traps | This is the only splitting rule and its output is a string, not a list. There is no general comma-split rule and no rule that produces a list. A list shape comes from the API (the `response_list_fields` key of the feature config shapes listed fields into a list at the result endpoint), and inside the pipeline everything stays text (Case F). There is no `case_insensitive` switch: the token is always lower-cased, so map keys must be lower case (tested: key "Passport" does not match, and the value comes back as "Passport / ID Card" with only the separator changed). Rejoining changes "a/b" into "a / b" |
| Bundled profiles | 2 profiles, 2 entries (both use the default separator) |

#### 10. `null_if_in`

| Item | Entry |
|---|---|
| Parameters | `values`: list of strings; `case_insensitive` (default true) |
| What it does | Sets a string value to `None` when its stripped (and lower-cased) form is in the set |
| Invented example | `{"type": "null_if_in", "fields": ["a"], "params": {"values": ["n/a", "-"]}}`: "N/A " -> null |
| Lane placement | Per lane and validator. For an override field, a null in Lane B replaces a Lane A value (Chapter 3) |
| Traps | Whole-value match only. Turning a filler into null changes blank statistics: a blank false positive can become a correct blank, or the reverse if the ground truth keeps the filler |
| Bundled profiles | 2 profiles, 4 entries |

#### 11. `code_normalize`

| Item | Entry |
|---|---|
| Parameters | `strip_chars_pattern` (default whitespace and hyphen: `[\s-]+`); `uppercase` (default true) |
| What it does | Removes the matched characters and upper-cases the result |
| Invented example | `{"type": "code_normalize", "fields": ["c"]}`: "ab-12 34" -> "AB1234". With `uppercase` false and pattern `\s+`: "ab-12 34" -> "ab-1234" |
| Lane placement | Per lane and validator |
| Traps | It removes hyphens by default: a code that must keep its hyphen is damaged. It upper-cases by default: a code that is case-sensitive is damaged |
| Bundled profiles | 2 profiles, 2 entries |

### Patterns

#### 12. `regex_replace`

| Item | Entry |
|---|---|
| Parameters | `pattern` (required); `repl` (default empty string; may use backreferences) |
| What it does | Applies `re.sub(pattern, repl, value)` to string values |
| Invented example | pattern `^(\d{1,2})[/\-\s]+(\d{1,2})[/\-\s]+(\d{2,4})$`, repl `\1/\2/\3`: "12 - 3 - 2025" -> "12/3/2025" |
| Lane placement | Per lane and validator. It is the workhorse: 27 entries in 6 profiles |
| Traps | `pattern` is required: a missing key raises a `KeyError`. With `fields` null the pattern hits every string key. There is no flags parameter: use inline flags in the pattern. In JSON, backslashes are doubled (`\\1`). A static replacement cannot zero-pad (use `pad_slash_date`). The pattern is not anchored unless you anchor it: it can rewrite part of a longer value |
| Bundled profiles | 6 profiles, 27 entries |

#### 13. `pin_by_pattern`

| Item | Entry |
|---|---|
| Parameters | `pattern` (required regex, searched); `canonical`; `branches`: list of `{contains, value}` tried in order |
| What it does | If the regex is found in a non-empty string, sets the value to the first branch whose `contains` text is in the value; if none matches, to `canonical` (when given) |
| Invented example | pattern `^Form`, canonical "Form A", one branch `{"contains": "(2)", "value": "Form A2"}`: "Form A (2)" -> "Form A2"; "Form x" -> "Form A"; "Other" unchanged |
| Lane placement | A pin must exist in every lane and in the validator's bundle, or the readings disagree. Since the validator runs the bundle's rules, today both readers receive the same pin and agree on the pinned value |
| Traps | A pin copied from ground truth that has a typo writes the wrong title on every document (Case A). Before the validator ran the bundle's rules this made every document LOW; today both readers would agree on the wrong title and the cell would be HIGH and wrong. It replaces what the model read, so it hides a genuine variant. With neither a matching branch nor `canonical` the value is unchanged |
| Bundled profiles | none today |

### Dates

#### 14. `era_date_convert`

| Item | Entry |
|---|---|
| Parameters | `mappings`: list of `{raw_field, target_field}`; `era_base_years`: era marker to base year (Gregorian year = base + N, and base + 1 for "year one"); `drop_source_fields` (default true) |
| What it does | Reads era text that the model returned verbatim in the raw field (full era name, single-letter abbreviation or short kanji, followed by year, month and day in kanji), converts it to an ISO date and writes it into the target field. A plain four-digit year date is also accepted. If parsing fails, the target keeps whatever the model already put there |
| Invented example | `era_base_years` `{"R": 2018, "H": 1988}`: raw "R7" + year-month-day markers for 3 / 5 -> target "2025-03-05"; raw for "H" + "year one" 4 / 1 -> "1989-04-01" |
| Lane placement | The extractor is asked for the verbatim era text in the raw field because model arithmetic is unreliable; the rule removes the arithmetic from the critical path. The second lane that reads the raw date needs the rule too |
| Traps | It always removes the raw field when `drop_source_fields` is true, even when parsing failed (tested: the raw field was gone and the target kept its old value). It cannot repair a lost era marker: a handwritten letter read as a digit leaves nothing to parse (Case L). It checks the day only as 1 to 31, so "February 31" becomes "2025-02-31". It ignores `fields`. It writes a key that may not have existed |
| Bundled profiles | 3 profiles, 3 entries |

#### 15. `pad_slash_date`

| Item | Entry |
|---|---|
| Parameters | `pattern` (default `(\d{4})/(\d{1,2})/(\d{1,2})`; must keep three groups in year, month, day order) |
| What it does | Rewrites a slash date to zero-padded ISO text |
| Invented example | "2025/2/7" -> "2025-02-07" |
| Lane placement | Per lane and validator |
| Traps | There is no validity check: "2025/13/45 10:30" -> "2025-13-45 10:30". The pattern is searched, not anchored, so a date inside a longer string is rewritten in place |
| Bundled profiles | 1 profile, 1 entry |

#### 16. `confusable_date_normalize`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | For a day-first slash date (`d/m/yyyy`), tries single-digit replacements from a fixed look-alike table and accepts a candidate only if it is a valid date in a plausible year range (1900 to next year). An already valid, plausible date is never changed |
| Invented example | "30/02/1990" (no such day) -> "30/07/1990"; "31/12/1990" unchanged |
| Lane placement | Per lane and validator |
| Traps | It guesses: the repaired date is plausible, not known. The year range uses today's date, so the same input can behave differently in a later year. Only slash-separated day-first dates with a four-digit year are considered. It is product-specific (it replaced a former per-form function) |
| Bundled profiles | 2 profiles, 2 entries |

### Cross-field

#### 17. `conditional_null`

| Item | Entry |
|---|---|
| Parameters | `when_field` (required); either `when_values_in` (list) or `when_present` (true or false); `case_insensitive` (default true, only for `when_values_in`) |
| What it does | Sets the target fields to `None` when the trigger field matches: `when_present` true means "has a non-empty string"; false means "is missing, empty or not a string"; `when_values_in` means the stripped (lower-cased) value is in the list |
| Invented example | `{"type": "conditional_null", "fields": ["old_a", "old_b"], "params": {"when_field": "new_tel", "when_present": true}}`: with `new_tel` "555", `old_a` and `old_b` -> null. Another entry: when `relation` is "self", null `sig` |
| Lane placement | The trigger must be in the same dictionary as the target, so the rule belongs where both fields are read. A Lane A rule cannot see a Lane B value that replaces its trigger later |
| Traps | It reads the current value of the trigger: a `char_map` or `value_map` that runs after it changes what it would have seen. With `when_present` false it nulls the targets when the trigger key is absent altogether (tested), so a field that is not extracted by that lane triggers it. Only string triggers count as "present". When `when_present` is set, `when_values_in` is ignored. This is how Case AI computed layout exclusivity |
| Bundled profiles | 4 profiles, 6 entries |

#### 18. `presence_to_label`

| Item | Entry |
|---|---|
| Parameters | `true_label` (default "Signed"); `false_values` (default `["false", "no", "n", ""]`, matched case-insensitively) |
| What it does | A string in the false set becomes `None`; any other non-empty string becomes the label; an empty string becomes `None`; any non-string value becomes `None` |
| Invented example | "Yes" -> "Signed"; "no" -> null; "" -> null; the boolean `true` -> null |
| Lane placement | Per lane and validator. Put it after anything that normalises ticks |
| Traps | A real boolean `true` becomes null, because only strings are inspected (tested). A cell that the model fills with an explanatory sentence becomes "Signed". It is deliberately lossy: it throws away what the model read |
| Bundled profiles | 2 profiles, 2 entries |

#### 19. `policy_backdating`

| Item | Entry |
|---|---|
| Parameters | `policy_field` (default `policyBackdating`); `dob_field` (default `applicantDateOfBirth`) |
| What it does | When the policy field holds a tick-like word (true, yes, y, 1, checked, selected, ticked), writes "Y," plus the day before the applicant's birthday in the current year as `dd/mm/yyyy`; or just "Y" when the date of birth cannot be read. An explicit date or a clearly negative word leaves the field as it is |
| Invented example | field "Yes", date of birth "15/06/1990" -> "Y,14/06/" + the current year; date of birth empty -> "Y"; field already "12/05/2025" -> unchanged |
| Lane placement | Both fields must be in the same dictionary. It ignores `fields` |
| Traps | The output depends on the calendar year in which it runs, so the same input gives a different output next year, and a local run in a different year than a baseline is not comparable. The default field names are product-specific. It is a derivation, not a read: ground truth and the rule must agree on the convention |
| Bundled profiles | 2 profiles, 2 entries |

#### 20. `fna_objectives`

| Item | Entry |
|---|---|
| Parameters | `options`: list of `{field, label}`; `investment_suboptions`: list of `{field, label}`; `output_field` (default `objectivesForSeekingInsurance`) |
| What it does | Builds one string from tick-box fields: each ticked option's label, joined with "; ". When the ticked option's field is named `investment`, ticked sub-options are appended in brackets |
| Invented example | options saving and investment, one sub-option "Funds": ticks on all three -> "Saving; Investment [Funds]"; nothing ticked -> null |
| Lane placement | Reads the checkbox fields of its own dictionary. It ignores `fields` |
| Traps | It always writes the output key, even when no option field exists in the dictionary (the output is then null). The field name `investment` is hard-coded. A tick is a recognised word or a check mark: other marks are not ticks. It is product-specific |
| Bundled profiles | 2 profiles, 2 entries |

### Defaults and constants

#### 21. `default_if_empty`

| Item | Entry |
|---|---|
| Parameters | `value`: the literal to assign |
| What it does | Replaces `None` or a whitespace-only string in a target field with the literal; non-empty values are untouched |
| Invented example | `{"type": "default_if_empty", "fields": ["flag"], "params": {"value": "No"}}`: null -> "No"; "  " -> "No"; "Yes" unchanged. If `flag` is absent from the dictionary it stays absent |
| Lane placement | Think about the lane first. If it sits in Lane B's profile on an override field, Lane B's null becomes the default before the merge, and the default then replaces Lane A's real value (this follows from the merge order in the code; it was not tested here). Put it in the lane that owns the final value, or in a profile with no override |
| Traps | Fills blanks: if the ground truth keeps those cells blank, every filled blank is a false positive (Case M required a business agreement). Because it does not create absent keys, a model that omits the key keeps the key missing. A new default is a decision for the owner |
| Bundled profiles | 1 profile, 1 entry |

#### 22. `set_constant`

| Item | Entry |
|---|---|
| Parameters | `value`: the literal |
| What it does | Overwrites every target field with the literal, regardless of its current value, provided the key exists |
| Invented example | `{"type": "set_constant", "fields": ["docType"], "params": {"value": "FORM-A"}}`: "Forn A" -> "FORM-A"; the named absent key is not created |
| Lane placement | Constants belong in the rule list, not in the prompt (Chapter 5). Put it in every bundle that returns the field |
| Traps | It destroys information: a wrong constant copied from ground truth is applied to every document. A constant that reaches the validator through the same bundle is agreed by both readers, so a wrong constant is HIGH and wrong |
| Bundled profiles | none today |

### ID repair

#### 23. `hk_id_normalize`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Keeps the leading one or two letters and replaces look-alike letters in the rest with digits (O or o to 0, I or l to 1, Z z Y y to 2, S to 5, B to 8, G to 6). The repaired value is used only if it matches an ID pattern (one or two letters, six or seven digits, optional bracketed digit or A) |
| Invented example | "XY12O456" -> "XY120456"; "XY12O45" (five digits after repair) -> unchanged |
| Lane placement | Per lane and validator |
| Traps | It can only change a value into a valid-looking one: it cannot tell which digit was misread, so it can make a wrong value look right and HIGH. The letter table is fixed. It is product-specific |
| Bundled profiles | 2 profiles, 2 entries |

## 5. Lane placement notes

| Situation | What to do |
|---|---|
| A rule fixes a format of a value that Lane B overrides | Add the same rule to the second profile; Lane A's rule does not run on Lane B's value |
| The primary reading and the validator reading differ in format only | Both run the rules of their own bundle, so check that the rule exists in the bundle the validator uses; the primary and validator format then agree |
| A rule reads a trigger field | Keep trigger and target in one lane; the merge happens after the rules |
| A rule that fills or nulls an override field in Lane B | Remember the merge: Lane B's value, null included, replaces Lane A's value unless the crop failed |
| A rule that is only needed in one layout variant | Make it conditional on a field that exists only in that variant (`conditional_null`), not on a hint |
| A rule that uses today's date | Mark the run date in the notes (`confusable_date_normalize`, `policy_backdating`) |

## 6. Common ordering patterns

| Pattern | Why |
|---|---|
| Spacing and width first, then lookups | Maps and regexes then see one form of the text |
| `unicode_normalize` before `char_map` that restores full-width | The restoring map must be last |
| `value_map` after any case or width change | The map key must match the text it sees |
| Cross-field rules after the rules that finalise their trigger | The trigger value is read at that moment |
| Date conversion before any rule that reads the date | The target field is only written when parsing works |
| Defaults last | A default must see the final null or blank |

## 7. Repository rule versus demo choice

| Item | Repository (verified) | Lever simulator demo |
|---|---|---|
| Types registered | 23 | Implements 17 of them with the same semantics (order, `fields` null, no new keys, unknown type raises) |
| Not in the demo | | `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` |
| Rules before the merge | Each lane and the validator run their own bundle's rules | The same |
| Gate numbers for a rule experiment | Those in [[Appendix E: Lever Decision Rules]] | Demo floors and allowances are demo choices, not repository thresholds |
| Effect sizes | Measured on real forms in the cases of Chapter 8 | **SIMULATION: effect sizes are invented** |

## 8. Adding a new rule type

1. Prefer a generic type over a form-specific hack; for a derivation across fields (for example "earliest of two dates") design a generic type with a per-form switch, default off.
2. Write `_rule_<type>(fields, rule) -> dict` that returns a new dictionary and does not mutate the input; resolve targets with the same helper as the others so that no new keys appear unless that is the point.
3. Register it in `_RULE_HANDLERS`; add unit tests next to the existing engine tests.
4. Remember that it is code: pull request, build, deployment order, then the config that uses it.
5. Run the whole set, list every changed cell, check blank-expected documents, and record it with the rule change record of [[Appendix A: Templates]].

---

Related: [[6. Post-Processing Rules: The Deterministic Lever]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix E: Lever Decision Rules]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Lever Decision Rules

# Appendix E: Lever Decision Rules

Navigation: Previous: [[Appendix D: Post-Processing Rule Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "which lever next", "may I start the escalation loop", "when do I stop", "is this change allowed to ship" and "who decides this number". It separates three kinds of statement: rules written in the repository (the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md`, the probe procedure `ocr_eval_mlflow/docs/field-diagnostic-probe.md`, the service code), guidance of this series (an interpretation, marked as such) and choices of the lever simulator demo (not repository thresholds). The wording of the gates and of the stop-and-ask list follows the agent file as read on 2026-11-27; the agent file wins if it differs. Entry and exit conditions in section 4 combine a repository rule with a short reading of it; where a condition is this series' reading, the table says so. A pass on one document, one run or a local probe is not approval for DEV, UAT or production, and the effect sizes of the simulator are invented (SIMULATION).

---

## 1. The one-paragraph version

Pull the cheapest lever that could own the symptom, one change at a time, and judge it on every document, not on the reported one. Run the free checks first, then a one-document smoke, then the full set. Run baseline and candidate once each; only an improvement that survives an audit earns the extra repeats (3 plus 3), and never automatically. If a field still fails after the second lane, a higher DPI and two hint attempts, run the escalation loop for at most 3 rounds. Stop when a gate fails, when the cause lies outside wording, or when the rounds are used; write the stop down and ask the owner. Stopping is an outcome.

## 2. Where each statement comes from

| Statement | Source | Status |
|---|---|---|
| Lever order: prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code | BU Bugfix agent, Phase 1 | Repository rule |
| Free checks first (logs, config diff), then a one-document smoke, then the full set | BU Bugfix agent, Phase 1 | Repository rule |
| Bundle tickets on the same form into one experiment; code changes never ride in a config PR | BU Bugfix agent, Phase 1 | Repository rule |
| Escalation loop trigger: the field still fails after Lane B, higher DPI and two hint attempts | BU Bugfix agent, Phase 1 | Repository rule |
| At most 3 rounds, user told at the start of each; diagnostic field never shipped | BU Bugfix agent, Phase 1 | Repository rule |
| At least 8 runs per arm; Fisher exact test; observer-effect flag when p is below 0.10 | Probe code and probe doc | Repository rule (tool default) |
| One batch of 8 first; replicate to 16 and 5 release documents x 8 runs only for an improved candidate | BU Bugfix agent, Phase 1 | Repository rule |
| A stuck run (no result after about three times the normal time, about 12 seconds per call) is killed | BU Bugfix agent, Phase 1 | Repository rule |
| Staged repeats: 1 + 1 first; 3 + 3 in total only after improvement and audit; never automatic | BU Bugfix agent, Phases 1 and 2 | Repository rule |
| The gate list against the worst baseline run | BU Bugfix agent, Phase 2; the same list is in `docs/guide/metrics-and-privacy.md` | Repository rule (eKYC gates in its bugfix profile) |
| Per-document check before any PASS; an accepted regression is a recorded decision | BU Bugfix agent, Phase 2 | Repository rule |
| The stop-and-ask list | BU Bugfix agent, last section | Repository rule |
| Baseline and candidate use the same dataset version; a draft is never gate evidence | BU Bugfix agent, Phase 2 | Repository rule |
| Convergence for onboarding a form: more than 95 percent exact accuracy, or 3 different approaches in a row each gaining less than 2 points | Project notes on form onboarding; not found in the agent file or the guide files read for this page, so not re-verified | Unverified here; applies to onboarding a form, not to BU tickets |
| "Cheapest" means cheapest to try and to undo with the least collateral | This series (Chapter 2) | Guidance |
| The entry and exit sentences in section 4 beyond the rules above | This series | Guidance |
| One cell of regression allowance, floors of 2 and 5 points, a 2-point first-pass gain, the noise band as minimum to maximum | The demo (`tools/ab.py`) | Demo choice, not a repository threshold |
| Business thresholds (an acceptable LOW rate, minutes per reviewed row) | Not in the repository | Owner's decision |

## 3. Decision flow

```mermaid
flowchart TD
  S["Symptom reported"] --> F["Free checks: logs, config diff, image shows the field, one-document smoke"]
  F --> OK{"Report matches the image and the form?"}
  OK -->|no| Q1["Stop: ask the reporter or the owner"]
  OK -->|yes| W["Worksheet: first stage where the value is wrong"]
  W --> B{"Which layer owns it?"}
  B -->|format| R["Lever 2: postprocess rule"]
  B -->|wrong place| H["Lever 1: hint"]
  B -->|crop or layout| C["Lever 3: crop, region, DPI"]
  B -->|sparse field, Lane A edits contagious| L["Lever 4: second lane"]
  B -->|merge, contract| K["Lever 6: code plus tests"]
  B -->|perception, model| M["Lever 5: model or effort, owner approval"]
  R --> T["Staged test: 1 + 1"]
  H --> T
  C --> T
  L --> T
  K --> T
  M --> T
  T --> G{"First pass improves, no obvious gate failure?"}
  G -->|no| N["Negative result, next lever"]
  G -->|yes| A["Audit, then 3 + 3 and per-document list"]
  A --> P{"All gates pass, every regression named or accepted?"}
  P -->|yes| V["Verdict PASS: not an approval"]
  P -->|no| N
  N --> E{"Lane B, higher DPI and two hints failed?"}
  E -->|yes| X["Escalation loop, at most 3 rounds"]
  E -->|no| B
  X --> Z["Candidate or stop and ask the owner"]
```

The second diagram shows the escalation loop and its stop rule.

```mermaid
flowchart TD
  T["Trigger met, user told"] --> V["1. View: control and diagnostic, 8 or more runs each"]
  V --> H["2. Adjust: one general hint change, file and hash"]
  H --> P["3. Predict without the field: one batch of 8"]
  P --> Q{"Clearly better than the same-session baseline?"}
  Q -->|no| D["Drop it, write the round down"]
  Q -->|yes| A["4. Audit, then 16 runs and 5 release documents x 8 runs"]
  A --> R{"Any release document worse?"}
  R -->|yes| D
  R -->|no| C["Candidate: normal plan, staged A/B, gates, BU pack"]
  D --> N{"Round 3 done, or cause outside wording?"}
  N -->|no| V
  N -->|yes| S["Stop: negative result, ask the owner"]
```

## 4. Entry and exit conditions per lever

"Entry" says when the lever is the right next step. "Exit: stop here" says when the change is accepted for the staged test. "Exit: next" says what to do when it does not work. Rows marked (series) are this series' reading of the repository rules.

| Lever | Entry condition | What to run | Exit: stop here | Exit: next lever |
|---|---|---|---|---|
| Free checks | Always first | Logs, a diff of the deployed config against git, is the image the right one, one document as a smoke test | The report does not match the image or the form has no such field: stop and ask | The report is real: worksheet, then a lever |
| 1. Hint or prompt | The model sees the field but reads another place, or lacks a defined null branch, or a step is missing (series) | One general-wording change, kept in a file with its hash; control run; judge on repeats in one session | The candidate improves the target on every document in the set and the A/A spread explains the rest | Whole-page prompt contagion or no gain: a crop hint, a rule, or a second lane. After two failed hint attempts: next |
| 2. Postprocess rule | The right output can be computed from the model's own output or from another field (format, width, separator, constant, exclusive layout, required default) | Write the entry, list every cell it changes on the whole set, check blank documents | Only the expected cells change; no blank-expected cell is filled | The characters themselves are wrong: a rule cannot fix them; go to a crop, DPI or second lane |
| 3. Crop, region, DPI | Empty reads cluster on one layout variant, a mark or stroke is resolution-bound, or the crop cuts what the hint refers to (series) | One edge, one margin or one DPI at a time; render the crop for every layout; cross-tabulate empty against wrong by layout | The reported document and every layout variant read; latency cost accepted | The model still cannot read it, or Lane A edits are contagious: second lane |
| 4. Second lane | One or a few sparse fields need a separate high-DPI reader and Lane A edits are ineffective or contagious (series) | `secondary_profile_id` and `secondary_override_fields` in both feature configs (same list), the second profile with its own hints and rules | Target fixed, other fields unchanged by construction, p95 within the gate | The failure persists after Lane B, higher DPI and two hints: escalation loop |
| 5. Model or effort | Perception is the cause and levers 1 to 4 were tried; owner approves | A full-set run against the baseline, the per-document list, the gates | Every gate passes and the per-document list is clean or accepted in writing | A gate fails: stop and ask the owner; the field stays LOW if that is the decision |
| 6. Code | The cause is the merge, the response shape, decoding or a new rule type; no JSON change can reach it | Reproduce first (a failing test on the base), design options with blast radius, tests, then a PR | Failing test now passes, the regression sample and the A/B pass | Shared pipeline code needed: stop and ask (owner decision) |
| Escalation loop | The field still fails after Lane B, higher DPI and two hint attempts | The diagnostic probe, at most 3 rounds | A candidate that wins the single pass and the audit and does not regress a release document | After 3 rounds or a cause outside wording: negative result, ask the owner |

## 5. Staged repeats

| Step | Rule |
|---|---|
| First pass | Run baseline once and candidate once (1 + 1), same session, interleaved, same dataset version |
| Read it | Target field (accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips), then the whole form, then collateral, then latency |
| No improvement, or an obvious gate failure | Stop. Record a negative result and go to the next lever. Do not spend the remaining repeats |
| Improvement | Audit it: outputs are real (not empty or shifted), no document-specific wording, expected regressions written down |
| Extra repeats | Run the 2 extra repeats each for 3 + 3 in total. Never launch 3 + 3 automatically |
| After the extra repeats | Compare with the worst baseline run and with the spread of the baseline repeats (the A/A check) |
| Screening limit | With fewer than 3 repeats per side the spread is unknown, so a first pass can screen but never give PASS or FAIL (the demo enforces this; in the repository the first pass is a go or stop decision) |

## 6. Gates against the worst baseline run

Quoted from the agent file (`gates` in the eKYC bugfix profile). They guard against regression; they are engineering gates, not business thresholds.

| Gate | Limit |
|---|---|
| Target recall | Not lost |
| Blank false positives | Not higher |
| Accuracy and HIGH precision | Not lower |
| HIGH coverage | Drop at most 2 points |
| Overall delta | At least -0.2 points |
| Escaped HIGH-wrong | Not higher |
| Regressions | Within noise |
| p95 latency | At most +25 percent |
| Retries | At most 5 percent |
| Failed documents | None |
| BU pack | No promoted case worse on its confirmed fields |
| Per-document list | Every document whose target got worse is named, even when the aggregate improved |

A failed gate means the next lever, or an owner-accepted trade-off in writing. Inconclusive means measure more. An accepted regression is a recorded decision with its numbers, written into the PR description and the message to the reporter in calm, factual wording.

## 7. The escalation loop in rules

| Rule | Value |
|---|---|
| Trigger | Still failing after Lane B (second lane), higher DPI and two hint attempts |
| Applies to | The accuracy track and segmented profiles (a whole-page profile has no per-segment hints to inject into; Chapter 7) |
| Rounds | At most 3. The user is told at the start of each round |
| Runs | At least 8 per arm on the reported document; the probe refuses fewer unless `--allow-small-n` (wiring only, never quote) |
| One change per round | One hint or prompt change, general wording only, text in a file with its hash |
| First pass | The control arm only, one batch of 8 on the reported document, compared with the same-session baseline; a result that is not clearly better is dropped |
| Extras | Only for an improved candidate: audit, then 16 runs on the reported document and 5 release documents of the same form, 8 runs each, compared per document |
| Not effective | A pass on the reported document with a regressing release document |
| Stop | After 3 rounds, or when the cause is outside wording (merge, validator, a different model) |
| Outcome of a stop | A negative result; ask the user: keep as a known failure with LOW confidence, change the lever, or ask the owner about a model change |
| What a pass is | A hypothesis; a shipped change still needs the plan, the frozen-dataset A/B, the gates and the BU pack |
| Record each round | Hint hash, number of runs, exact rates, failure classes, regressing documents; no values from the raw file |

## 8. The stop-and-ask list

The conditions under which the agent stops and asks the user, from the agent file, in plain words:

| Stop and ask when | Why |
|---|---|
| Hashes differ from the manifest | The inputs are not the ones the plan names |
| A variant changes more than one thing | You will not know which change worked |
| A gate is unverified | You cannot call it a pass |
| The fix needs shared pipeline code | Wide blast radius: an owner decision |
| A result rests on one or two documents | One document is a hypothesis |
| The job is in no environment | There is nothing to reproduce against |
| A colleague's branch would be touched | Not yours to change |
| A consumer-facing decision is unrecorded | The choice (empty is null or a list, a type change, stored jobs) is the owner's |
| The checklist shows an approval step | The step needs a human |
| Anything would write to the database, a shared branch, an issue tracker or email | Needs confirmation |
| A newer dataset version exists than the one the plan names | Ask which one; arms must use one version |
| `dataset_version.py verify` fails | The dataset is not verified |
| Two arms would use different dataset versions | They are not comparable |
| A ground-truth change collides with another ticket's change on the same field | Needs an owner |

Two further stops from the same file: a reused worktree with modified tracked files, and a worktree or branch that another session owns. Never stash, restore, reset or clean work you did not create.

## 9. Stop rules at a glance

| Rule | Where |
|---|---|
| First pass shows no improvement or an obvious gate failure: stop | Staged repeats |
| 3 escalation rounds used: stop | Escalation loop |
| Cause outside wording: stop | Escalation loop |
| A gate fails: next lever or an owner-accepted trade-off | Gates |
| Inconclusive: measure more, do not ship | Gates |
| Bug does not reproduce on the current base and model: ship nothing, record it | Chapter 8 (Cases E, H, L) |
| Onboarding a form: more than 95 percent exact accuracy, or 3 different approaches in a row each under 2 points (not re-verified, see section 2) | Project notes on form onboarding |
| Report does not match the image, or the form has no such field | Free checks |

## 10. Who decides

| Decision | Owner |
|---|---|
| Accepting a regression or a trade-off | The workflow or form owner, in writing (a recorded decision) |
| Consumer-facing choices (empty value, type change, behaviour for stored jobs) | The user, recorded; if the user is unavailable, the safer default is recorded as a default and listed as an open item |
| Changing a model | The owner, after a full-set run |
| Changing a gate | A decision with an owner; an agent never changes a gate alone |
| A business threshold (acceptable LOW rate, cost of a wrong value) | The business owner; not in the repository |
| Push, PR, database write, deploy, Jira or email actions | Ask first; the user confirms |

## 11. Demo choices that must not be read as repository rules

| Demo choice | Repository fact |
|---|---|
| One regression cell is tolerated as "look at it"; two or more fail | The repository says every regression is named and an accepted one is a written decision; it sets no count |
| Floors of 2 points (rest of the form) and 5 points (one field, blank false positives) | The repository gates are those of section 6 |
| First pass continues on a gain of at least 2 points | The repository says: continue only if the first pass improves and survives the audit |
| Noise band is minimum to maximum of baseline repeats | The repository says to compare with the worst baseline run and with the spread of the baseline repeats |
| Effect sizes | **SIMULATION: effect sizes are invented** |

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix F: Demo Repo Exercise]]

The gates and staged repeats are defined in the companion presentation "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

Back to [[Home]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Lever Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the lever simulator demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number in the key was produced by running the command on 2026-11-27 with Python 3.12. Every effect size in the demo is invented (SIMULATION): never quote one as evidence about a real form or model. If the user's numbers differ, first check the Python minor version and whether a tool was edited; do not "correct" the user's output to match the key.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `lever_simulator_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 60 minutes for all five exercises, 10 to 15 minutes each.

Work in the `lever_simulator_demo/` folder. The tools write nothing while you run them (only `capture_expected.py` writes, and you do not need it). Exercise 3 edits a parameter: do it in a copy under `/tmp`, never in the original.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 98 tests ... OK`, then `PASS` lines. If the baseline is not green, stop and fix that first. Use a terminal at least 220 columns wide; the A/B gate tables are wide. To see an exit code, run `echo $?` right after a command.

All numbers are SIMULATION: invented effect sizes. The lesson is the shape of each result.

## Exercise 1: predict, then measure, what rules can and cannot fix

**Goal.** Practice the idea of page 6: rules are the deterministic lever. They fix formats; they cannot fix a misread. You commit to a prediction before you look.

**Steps.**

1. Run the world and read the invented reader profiles: for each field, the `fmt`, `wrong` and `empty` rates of Lane A.

```
python3 -B tools/run_demo.py world
```

2. On paper, predict which of the eight fields gains the most when the shipping rule set (11 rules on Lane A) is added, and which gains the least.
3. Measure the raw baseline and the rules scenario (same seeds, 101 to 103):

```
python3 -B tools/run_demo.py evaluate --scenario baseline
python3 -B tools/run_demo.py evaluate --scenario shipping_rules
```

4. Write down, for each, the overall exact rate, the `HIGH-wrong rows` total, and the field with the smallest gain.
5. Now ask the tool for a verdict, with different seeds on the candidate side, and note the exit code:

```
python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules
echo $?
```

6. Repeat with the owner's written acceptance of the listed regression and compare:

```
python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules --accept D009:witnessName
echo $?
```

**Questions.**

- Which field gained the least, and what in step 1 predicted it?
- What happened to the escaped HIGH-wrong rows? Why does the form score understate this?
- Why is the verdict not PASS in step 5 although the target improved? What changed in step 6, and what did not?

## Exercise 2: order and lanes: two ways to lose a field with correct rules

**Goal.** See that order is semantics and that each lane has its own rules.

**Steps.**

1. Read the order examples:

```
python3 -B tools/run_demo.py rules
```

Find the "Order is semantics" block and the one about a rule that reads another field.

2. Run the candidate that swaps two rules:

```
python3 -B tools/run_demo.py ab --baseline baseline --candidate rules_wrong_order
```

3. Read the third section of the merge output:

```
python3 -B tools/run_demo.py merge
```

4. Run a second lane that has no rules of its own, and list the regressions against the rules-only scenario:

```
python3 -B tools/run_demo.py ab --candidate second_lane
python3 -B tools/run_demo.py evaluate --scenario second_lane --against shipping_rules
```

**Questions.**

- In step 2, the form score is better than the raw baseline. Which field is at 0.0 percent, and which gate said so?
- In step 4, which two fields regress, and what do they have in common?
- Which production file holds the rule engine, and where does the real service apply Lane B's rules? (See [[Appendix H: Demo Repo Location and Mapping to Production]].)

## Exercise 3: empty versus wrong by layout, and moving one edge

**Goal.** Read the empty-versus-wrong signature and see that one coordinate decides the cell.

**Steps.**

1. Run the crop scenarios and the cross-tab:

```
python3 -B tools/run_demo.py ab --candidate second_lane_rules
python3 -B tools/run_demo.py merge --doc D004 --scenario second_lane_failures
python3 -B tools/run_demo.py traps
```

In the output of `traps`, read trap 4: for each scenario, the layout A, B and C rows with the columns `exact`, `empty`, `wrong`.

2. Copy the demo and change the edge:

```
cp -R lever_simulator_demo /tmp/lsd_copy
```

Open `/tmp/lsd_copy/tools/levers.py`, find the function `_crop_edge` and the value `top=0.42`. Predict, for each of the values 0.58, 0.50 and 0.30, what layout B will look like (exact, empty or wrong). Then change the value, run these two commands in `/tmp/lsd_copy`, and read the `crop_edge` rows of trap 4 and the verdict:

```
python3 -B tools/run_demo.py traps
python3 -B tools/run_demo.py ab --candidate crop_edge
```

3. Delete the copy: `rm -r /tmp/lsd_copy`.

The geometry, from `world`: on layout B the table row sits at 0.44 to 0.52 of the page height; on layout A at 0.58 to 0.66. A row fully outside a crop is read empty; partly inside it is read clipped (wrong, not empty); a crop taller than 0.28 of the page adds distractors.

**Questions.**

- In `second_lane_rules`, how many layout B cells are empty? What does that cluster tell you that the all-layout rate (66.7 percent) does not?
- For each of 0.58, 0.50 and 0.30: empty, clipped or distractors, and which of them looks like the margin scenario?
- Why does `merge --doc D004` show a null in the final value although Lane A read the right one?

## Exercise 4: the A/A control and the staged repeats

**Goal.** Know how much the same configuration moves, and why one repeat per side is a screen.

**Steps.**

1. Predict the verdict and the exit code of a configuration compared with itself, then run:

```
python3 -B tools/run_demo.py ab --candidate shipping_rules
echo $?
```

2. Run a candidate whose DPI change is "not wired" and compare its numbers with step 1:

```
python3 -B tools/run_demo.py ab --candidate dpi_lane_a
```

3. Run the one-edge candidate as a first pass, then as a full run:

```
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName --repeats 1
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
```

**Questions.**

- What are the noise bands of the two sides in step 1? What does "within noise" mean for a gain of one point?
- In step 3, the first pass lists 27 regressing cells and four CHECK gates. In the full run, how many? What does that tell you about a single repeat?
- Why can a first pass never be PASS or FAIL, and what does the first-pass hint tell you to do?

## Exercise 5: choose between three candidates that all pass, and decide when to stop

**Goal.** Use the lever order, the cost columns and the stop rule on a realistic choice. Fill a verdict note (the template is in [[Appendix A: Templates]]).

The reported problem: the handwriting-like field `witnessName` is wrong on the reported document `D005`.

**Steps.**

1. Run the three candidates for the same target:

```
python3 -B tools/run_demo.py ab --candidate hint_shared_b --target witnessName
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
python3 -B tools/run_demo.py ab --candidate strong_model --target witnessName
```

2. Run the two that look the same but are not:

```
python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName
python3 -B tools/run_demo.py ab --candidate hint_overfit --target witnessName
```

3. Read the lever order and the loop:

```
python3 -B tools/run_demo.py ladder --symptom handwriting_limit
python3 -B tools/run_demo.py ladder --escalate
```

4. Write a half-page verdict note: which candidate you would take to the owner, which two you reject and why, what you would still check on real documents, and the stop rule if the candidate fails there.

**Questions.**

- Three of the five candidates in steps 1 and 2 pass and two fail. What does `hint_shared_b` have that `hint_shared_a` lacks, and can you tell from the wording?
- What does each of the passing candidates cost (see the simulated wall time lines), and who has to approve it?
- In the escalation loop, which round "looked clearly better", and why did it not ship?

## Answer key

All values were produced by the commands above (SIMULATION).

### Exercise 1

- Overall exact, seeds 101 to 103: baseline 514/960 (53.5 percent); shipping rules 853/960 (88.9 percent).
- Per field, baseline to rules: `holderName` 35.8 to 95.8, `birthDate` 78.3 to 97.5, `tickMark` 24.2 to 88.3, `amount` 45.0 to 92.5, `diagnoses` 50.8 to 85.0, `witnessName` 60.0 to 67.5, `admissionDays` 70.0 to 90.8, `remarks` 64.2 to 93.3. The smallest gain is `witnessName` (7.5 points): its errors are mostly misreads (`wrong` 0.35 against `fmt` 0.20 in the world table), and a rule cannot repair a misread.
- HIGH-wrong rows: 214 of 960 (22.3 percent) to 17 of 960 (1.8 percent). The form score understates the change because most of the silent errors were format-only errors (cell class `format_only`: 169 of 960 raw, 5 after the rules), and the rules remove them.
- Step 5: the form band goes from 50.9 to 56.9 percent to 86.6 to 90.0 percent; verdict INCONCLUSIVE, exit code 3, because one cell (`D009:witnessName`) regressed in every candidate repeat and one is the allowance that needs a person. Step 6: PASS, exit code 0, with "1 accepted in writing". The cell did not improve and the PASS is not approval; only the decision was recorded. The same cell regresses in the A/A control of Exercise 4: it is partly noise.

### Exercise 2

- Step 2: `holderName` is 0.0 percent against a worst baseline run of 22.5 percent; the gate "field holderName" says FAIL, "worse by 22.5 pts"; two cells regress (`D009:witnessName`, `D021:holderName`); verdict FAIL, exit code 1. The form score is 76.0 percent pooled, better than the raw baseline, which is why the per-field gate matters.
- Step 4: `tickMark` and `admissionDays` regress (22 cells; the form score falls to 75.6 percent, `tickMark` to 25.0 percent); one `witnessName` cell improves. Both are fields whose Lane B values need the Lane B rules (the value map and the default for the mark, the cleaning rule for the table value): they arrive raw and override Lane A's clean values. Each lane runs its own rules before the merge.
- The rule engine of the service is `app/pipeline/postprocess_engine.py`. Lane B's rules are applied in the extraction feature before the override merge (`GenAIExtractionFeature.execute` in `app/pipeline/features/extraction.py`).

### Exercise 3

- `second_lane_rules`: layout B is 0 exact, 36 empty, 0 wrong of 36 cells. The all-layout figure is 80/120 (66.7 percent). The cluster says the crop misses the row on one layout; wrong reads would scatter across layouts and documents. Layout A is 62 exact, 1 empty, 3 wrong.
- Edge at 0.58 (crop 0.58 to 0.70): layout B 0 exact, 36 empty; same as the starting point; FAIL. Edge at 0.50 (crop 0.50 to 0.70): the row (0.44 to 0.52) is partly inside, so it is read clipped: layout B 0 exact, 3 empty, 33 wrong; form 89.4 percent in the `traps` seeds; FAIL, 7 regressions in the A/B run. Edge at 0.30 (crop 0.30 to 0.70, taller than 0.28): layout B 31 exact, 5 wrong, but layout A drops to 53 exact, 12 wrong because of distractors; this is the same result as the `crop_margin` scenario (admissionDays 85.0 percent in the `traps` seeds); FAIL, 0 regressions listed, gate on the field fails. The original 0.42 gives layout B 35 exact, 1 wrong, layout A 62 exact, and PASS.
- The crop for the table field returned null on layout B (the row is outside the crop). Lane B is the trusted reader for its override fields; its null replaces Lane A's correct value, because the crop call did not fail (a failed call would have protected the field).

### Exercise 4

- Step 1: INCONCLUSIVE, exit code 3. Baseline band 88.1 to 89.4 percent (spread 1.3 points), candidate band 86.6 to 90.0 percent (3.4 points). "Within noise" means the whole difference fits in the spread of identical configurations; a one-point gain is not evidence.
- Step 2: `dpi_lane_a` prints the same numbers as step 1 (bands, pooled 87.9 percent, the same regressing cell): DPI on a whole-page profile is not wired in this world, so the change is an A/A. Check that a parameter is wired before you read its result.
- Step 3: the first pass: the target goes from 75.0 to 80.0 percent; 27 cells listed, four CHECK gates; INCONCLUSIVE, exit code 3, hint CONTINUE. The full run: baseline band 57.5 to 75.0 percent, candidate band 80.0 to 87.5 percent, no regressing cell, PASS, exit code 0. One repeat on each side cannot separate a change from noise: the listed regressions of the first pass were noise. A first pass is a screen; with fewer than 3 repeats the spread is unknown. The hint says audit the listed documents first, then run 3 + 3, never automatically.

### Exercise 5

- Step 1: `hint_shared_b`: PASS (target pooled 85.0 percent, no regression). `crop_edge`: PASS (pooled 84.2 percent, no regression; the one second-lane call per crop does not add wall time here because the lanes run concurrently). `strong_model`: PASS (pooled 90.0 percent), at 21.6 s against 12.0 s simulated wall time per document. Step 2: `hint_shared_a` FAIL (17 cells regress and the gates on `holderName` and `birthDate` fail; the same field gains as in `hint_shared_b`); `hint_overfit` FAIL (3 documents regress in every repeat; the target is within noise).
- `hint_shared_b` is the same kind of hint as `hint_shared_a` on the same shared prompt; the difference is that, in this world, its wording does not flip other fields. That is set by the hint id in the simulation; you could not know it without the whole-form run. It remains the riskiest to maintain (every later edit of the shared prompt needs the same check).
- Costs: the hint is free per call but carries contagion risk; the crop edge is config only, touches the three override fields only, and the second lane can be undone by removing two keys; the model change adds 9.6 s to every call, moves every field, needs owner approval and a full-set run. A reasonable verdict: take the crop edge to the owner first (cheapest lever whose blast radius is the target), keep the hint as an alternative only after an A/A control, and do not take the model without a reason that the cheaper levers cannot meet.
- Escalation loop: step 1 shows the observer effect (control 2 of 8, diagnostic 8 of 8, p = 0.0070; it broke release documents, so the extra field is never shipped). Rounds 1 and 2 are dropped after one pass. Round 3 (8 of 8 against 2 of 8) looks clearly better, then release document `D001` goes from 6 to 0: not effective; negative result after 3 rounds; the owner is asked. Note that the loop starts only after the second lane, DPI and two hint attempts.

---

Related: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix E: Lever Decision Rules]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[Appendix E: Lever Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (Chapters 1 to 8, told by letter, without ticket ids, job ids or values), from the BU Bugfix agent file, from the probe procedure and from reading the rule engine and the merge code on 2026-11-27. Where a row rests on one case, it says "one case" or names the case letter; where it follows from reading the code and was not run as a case, it says so. Counts and numbers change: re-count before you quote them. The simulator effect sizes are invented (SIMULATION) and are never evidence. The templates are in [[Appendix A: Templates]], the rule types in [[Appendix D: Post-Processing Rule Catalogue]], the stop and gate rules in [[Appendix E: Lever Decision Rules]].

---

## Diagnosis and choice of layer

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing a lever before asking which layer drops or changes the value | The merge, the crop, the model and a rule are different owners; wording cannot reach a merge (Case AE) | Fill the symptom-to-layer worksheet: find the first stage where the value is wrong |
| Reading "empty with HIGH confidence" as a perception problem | It is usually a crop miss on a layout variant or a lane merge that let a null replace a correct value (Case G) | Look at the crop and the merge first; cross-tabulate empty against wrong by layout |
| Believing the report without checking the image | A wrong job id or a form without that field wastes the whole experiment (Case H) | Free checks first: logs, config diff, is the image the right one, one-document smoke |
| Skipping the free checks and running the full set | Hours of model calls for something a log line or a config diff would have shown | Free checks, then a one-document smoke, then the full set |
| Not reproducing on the current base and its current model | In one case the unchanged base already read the document correctly after a model change; the prepared fix shipped nothing (Case L) | Reproduce on the current base first; shipping nothing is a result |
| Reproducing on a different config than the deployed one | You tune a problem that production does not have | Reproduce the reported value on the deployed config before changing anything; send the original bytes and the production page size |
| Fixing the reported document and calling it done | Other documents regress; the aggregate can hide who paid | Judge on every document and list each one that got worse |

## Hints and prompts

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| A hint that contains characters, names or digits from the reported document | It passes the reported case and fails the next one: overfitting (Case AA) | General wording only; ask whether the hint would make sense on a document you have not seen |
| Editing a whole-page prompt to fix one sparse field | The model regenerates every field of the call; unrelated cells move, often the same cells each time (Case J) | Give the field its own reader: a second-lane crop |
| Writing "leave this empty if ..." | The model fills what it can read; in one measured case the instruction changed nothing | Compute the exclusivity with a rule that reads another field (Case AI) |
| Changing more than one thing in a variant | You cannot tell which change worked, and a stop-and-ask condition fires | One change per variant and per round |
| Judging a hint on one run | The same hint scored 15 of 16 in one session and 6 of 16 in another (one case) | At least 8 runs on the reported document, then release documents, in one session back to back with the baseline |
| Appending one sentence to a winning hint | One case lost the win this way | Treat it as a new attempt with a new hash; keep every hint file |
| Not keeping hint files and hashes | A tried wording is tried again; a profile edited during a run contaminates it | One file per attempt, its SHA-256 in the hint record, never edit after the first run |
| Leaving old hint residue in place | An earlier fix added a step that conflicted with the schema description; a kana name was converted instead of kept (Case AF) | Review description, steps and blank branch together; review the Lane B hint with every change to that lane |
| A hint step that depends on something the crop does not contain | The crop cut the helper line and the step could not work (Case AD) | Check that the crop contains what the hint refers to; move the edge before rewriting the text |
| Using a hint on a perception problem | If the model cannot see a stroke, no sentence makes it see | Crop, DPI, second lane or model (levers 3 to 5) |
| Giving no defined answer for "nothing is written" | The model guesses; a first version returned null for a document without the expected marker (Case AC) | State the null branch in the hint |
| Putting a constant or metadata in the prompt | The model sometimes normalises or copies the wrong text | Set it by rule |

## Postprocess rules

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing a rule for a misread character | A rule works on text and cannot see the image | Crop, DPI or a second lane; use a rule only for form |
| Copying a pin from ground truth that has a typo | The rule writes the wrong value on every document (Case A) | Confirm the value with the owner; prefer removing the pin; check that no parameter was copied from unconfirmed ground truth |
| Adding a rule only to Lane A when Lane B produces the value | The rule never runs on Lane B's value, which replaces Lane A's (Case K) | Each lane and the validator run the rules of their own bundle: add it to every bundle that returns the field |
| Putting a cross-field rule before the rule that finalises its trigger | `conditional_null` reads the current trigger value; a later map changes what it would have seen | Order: normalise first, cross-field after, defaults last |
| Leaving `fields` null on a broad rule | `regex_replace` rewrites every string key; `normalize_whitespace` turns booleans into "True" and lists into text (read from the code, tested) | List the target fields |
| Using `ideographic_spacing` and `strip_cjk_inner_spaces` on the same field | They do opposite things to the space between two CJK name parts | Pick one convention per field |
| Adding `default_if_empty` without the owner's decision | Every filled blank is a false positive if the ground truth keeps blanks (Case M) | Owner decision recorded; check blank-expected documents |
| Putting a default in Lane B's profile on an override field | Lane B's null becomes the default before the merge and then replaces Lane A's value (follows from the merge order; not run as a case) | Put the default where the final value is owned; test on the merged result |
| Expecting a rule to split a comma separated value into a list | There is no such rule: `slash_split_value_map` rejoins into a string, and a list shape comes from the API (`response_list_fields`) | Shape at the API boundary behind a config key (Case F) |
| Mixed-case keys in `value_map` or `slash_split_value_map` | `value_map` lower-cases the value for the second try, so a key with capitals is missed when the case differs; `slash_split_value_map` always lower-cases tokens (tested) | Use lower-case keys |
| Multi-character keys in `char_map` | The lookup fails with a `KeyError` at run time when a character matches (tested) | One key per character |
| Expecting `era_date_convert` to repair a lost marker or an impossible day | It converts only text the model read verbatim; the day check is 1 to 31 (February 31 passes); the raw field is dropped even when parsing fails (Case L) | Read the raw output first; fix perception with a crop |
| Comparing runs of date-dependent rules across years | `confusable_date_normalize` and `policy_backdating` use today's date | Note the run date; rerun the baseline in the same year |
| Assuming a typo in a rule type is skipped | An unknown type raises an error at run time | Run the whole set after any rule edit; the failure is loud on purpose |

## Crops, lanes, merge and config versus code

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calibrating a crop on one layout variant | It fails silently on the others: empty cells cluster on one variant (Cases G and Z) | Render the crop for every known variant; add a parity test; cross-tabulate empty against wrong by layout |
| Widening a margin instead of moving one edge | A taller crop reaches the other layout but brings in distractors (demo, SIMULATION; Case AD moved one coordinate) | Change one edge, one margin or one DPI at a time |
| Raising the DPI of a whole-page profile | The profile has no layout region for it to apply to | Use a crop or a second lane |
| Switching on a second lane without its own rules and hint review | Unformatted Lane B values replace clean Lane A values | Give the second profile its own rules, review its hints, and run the validator on the same bundle |
| Using a second lane for many fields | More model calls and latency; wider blast radius (Case AH) | Keep the scope to the fields that need it |
| Different `secondary_override_fields` in the two feature configs | Extraction and validation disagree on what Lane B owns | Keep the list identical in both |
| Expecting a config push for a merge, response-shape or new-rule-type change | Those are code: pull request, tests, build and deployment | Decide config or code first (Chapter 3); a new rule type follows the deployment order |
| Editing the bundled file when the database serves the profile | A database profile item overrides the bundled file; the change does not reach the environment | Push the profile to each environment and verify the effective config |
| Comparing a run measured with the older merge against new runs | The older merge applied only non-null overlay values; the numbers are not comparable (Case AE) | Rerun the baseline on the current merge |

## Measurement and evidence

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Judging on the average | An aggregate gain hid one printed-layout document that got worse (Case AG) | Per-document list before any PASS; name every regressing document and its class |
| No A/A control or baseline spread | A change that did nothing moved wrong-but-HIGH from 12, 13, 13 to 14, 14, 17 (Case AB) | Repeat the baseline; compare against the worst baseline run and the spread |
| Baseline and candidate in different sessions | Results drift between sessions | Interleave them in one session, back to back |
| Arms on different dataset versions | They are not comparable; a draft is never gate evidence | Pin one version in the plan; record its ground-truth hash |
| Launching 3 + 3 automatically | Spends repeats on a candidate that already failed | Run 1 + 1; extra repeats only after an improvement and an audit |
| Quoting a probe pass as a fix | A probe has one document, one profile and a confirmed expected value | Treat it as a hypothesis; run the normal plan, the A/B, the gates and the BU pack |
| Trusting a local run for a rare validator-only effect | One case showed 3 of 40 real jobs and nothing locally; the proof was real jobs after the deploy | Say what a local run cannot show; verify with real jobs |
| Running every input file when only some have ground truth | Unlabelled documents say nothing about accuracy | Run only documents with ground-truth rows; state n of N and the count with a target value |
| Judging a model swap on the reported document only | It read the reported document and regressed 7 of 13 release documents (Case B) | Full-set run and the per-document list |
| Skipping the BU pack | An earlier case of the same form can get worse unnoticed | Read the pack pass separately; no promoted case worse on its confirmed fields |

## The escalation loop

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Entering the loop before Lane B, higher DPI and two hint attempts | Cheaper levers were not tried | Meet the trigger, then tell the user at the start of each round |
| Shipping the diagnostic field | It changes behaviour; in one case it fixed the reported document and broke release documents (Case B) | It is a viewing aid: never in a prediction, schema or profile file |
| Running more than 3 rounds | There is no stop rule left | After 3 rounds, or when the cause is outside wording, write a negative result and ask |
| Pasting or committing values from `raw.txt` | It holds the expected and got values | Keep it local, outside the workspace git repository; record counts, classes and hashes |
| Comparing probe latency with matrix latency | The probe runs sequential calls | Do not quote probe latency |
| Editing a profile while a run uses it | A harness that reads a modified worktree profile can mislabel arms | Use a scratch copy under a new profile id and delete it afterwards, even if the run is killed |
| Waiting for a stuck run | A run with no result after about three times the normal time is stuck | Kill it and record it |
| Taking the viewing aid's explanation as proof | It is the model's own text, written before the answer | Use it to decide where to look; test without the field |

## Stops, decisions and communication

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Letting a regression go without a written decision | Nobody knows who paid for the gain | A recorded decision with numbers, repeated in the PR description and the message to the reporter |
| Reading PASS as approval for DEV, UAT or production | A smoke, one document or a local run proves none of them | Say what the verdict does not prove |
| Deciding a consumer-facing choice alone | Empty value, type change and stored-job behaviour belong to the owner | Ask, record the answer; if nobody answers, record the safer default and list it as open |
| Not recording a negative result | The next engineer repeats the same levers | Use the negative result record; keep hint hashes and the question put to the owner |
| Quoting counts (rules, profiles, crops) from notes | They change per ticket; the registry and the profiles are the source | Re-count in the current profiles; avoid the number if you cannot |
| Treating the simulator's numbers as evidence | **SIMULATION: effect sizes are invented**; its thresholds are demo choices | Use the demo to learn behaviour; use the repository's gates and your own measurements for decisions |

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix E: Lever Decision Rules]]

Back to [[Home]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the lever simulator demo lives, which demo file mirrors which production code, and where the demo is NOT faithful to production. Use it to answer "does the demo prove X about the real service?" The answer is almost always no: it shows how levers, rules and merges behave; every effect size is invented (SIMULATION). The mapping was verified by reading the files named below on 2026-11-27, and the rule and merge parity was re-checked by running the demo's parity tool with the service's own Python. Re-verify after any change to the service's rule engine or merge.

---

## Where it is

The demo is the folder `lever_simulator_demo/` inside the folder of this series (`notion/extraction-pipeline-patterns/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except `tools/check_parity.py`, which reads a service checkout when you ask it to.

## What you need

- Python 3 (tested on 3.12). Only the standard library; no `pip install`, no network, no cloud login, no credentials.
- A terminal at least 220 columns wide for the A/B gate tables.
- Use `python3 -B` to avoid writing `__pycache__` folders. Run all commands from the `lever_simulator_demo/` folder.

## Layout

```
lever_simulator_demo/
  README.md                 quick start, key moments, mapping, limits (97 lines)
  EXPECTED_OUTPUT.md        real captured output of 28 commands with exit codes
  tools/
    run_demo.py             entry point, 8 subcommands
    world.py                documents, layouts, noisy readers, crop geometry
    levers.py               Config, the six levers, 16 named scenarios, simulated latency
    rules.py                17 of the 23 rule types of the real engine
    merge.py                merge_segments, override_fields, fields_of_failed_crops, legacy merge
    evaluate.py             one simulated run, measures, regression listing, ground-truth audit
    ab.py                   A/A and A/B, noise band, gates, staged repeats, verdict
    ladder.py               symptom to lever order; field diagnosis; escalation loop
    common.py               exit codes, table rendering, the SIMULATION sentence
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    check_parity.py         optional: compare with a real service checkout
  tests/test_demo.py        98 unittest tests
```

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 98 tests ... OK` and `PASS` lines, exit code 0. `EXPECTED_OUTPUT.md` was captured on Python 3.12; another minor version could change the random streams. If `--check` prints FAIL after you changed nothing, say which Python version you use rather than regenerating the file.

The optional parity check needs the service's own Python (the service's dependencies are imported):

```
<service checkout>/.venv/bin/python -B tools/check_parity.py --service-root <service checkout>
```

Run with the service's Python on 2026-11-27 it compared 185 rule cases (every worked example of `run_demo.py rules` plus the shipping rule sets applied to simulated readings) and 374 merge cases (an exhaustive grid and random cases) and printed "0 difference(s)", exit code 0. It also prints that the real engine registers 23 types and the demo implements 17. With a Python that lacks the service's dependencies it stops with an import error and exit code 2.

## How the demo maps to production

| Demo | Production | How faithful |
|---|---|---|
| `tools/rules.py` | `app/pipeline/postprocess_engine.py` of the service repository (`_RULE_HANDLERS`, `run_postprocess_rules`) | 17 of 23 rule types re-implemented, same semantics for what exists: strict list order, `fields` null means every key present, no new keys, an unknown type raises. Verified by the parity check against the real code |
| `tools/merge.py` `override_fields` | `ConfigurableSegmentedGeminiV3Service.override_fields` in `app/pipeline/service.py` | Re-implemented; the parity check compares them on 72 combinations of Lane A value, Lane B value, scope, protection and key presence |
| `tools/merge.py` `merge_segments` | `ConfigurableSegmentedGeminiV3Service.merge_results` in `app/pipeline/service.py` (first non-null wins; concatenated fields) | Re-implemented; compared on 300 random cases. The demo's runs use it for the segments of one lane only |
| `tools/merge.py` `fields_of_failed_crops` | `_fields_of_failed_crops` in `app/pipeline/features/extraction.py` | Re-implemented; compared on two mappings |
| Lane A rules, Lane B rules, then the override merge | `GenAIExtractionFeature.execute` in `app/pipeline/features/extraction.py` (reads `secondary_override_fields` from the feature config) | The order is mirrored; the demo has no real model calls |
| The validator re-reads with the same bundle and rules | `_run_validator` in `app/pipeline/features/confidence.py`, which calls `run_postprocess_rules` with the bundle's rules | Mirrored; the comparison is a plain normalised equality (HIGH or LOW only) |
| `levers.py` `Config` | A bundled profile plus a feature config (`secondary_profile_id`, `secondary_override_fields`) | A simplification of nine profile keys and a feature config to the few that the levers touch |
| `levers.py` lever table and `ladder.py` lever order | The bug-fix procedure in the BU Bugfix agent file (hint or prompt, postprocess, crop or region or DPI, second lane, model or effort, code) | The order is the repository's; the symptom table is the demo's own wording |
| `ladder.py` `escalate` | `ocr_eval_mlflow/docs/field-diagnostic-probe.md` and the agent file's escalation loop; Fisher's test is in `ocr_eval_mlflow/src/ocr_eval_mlflow/diagnostics/field_probe.py` | The shape of the loop is mirrored: two arms, 8 runs per arm, Fisher's exact test, at most 3 rounds, release documents decide. The "clearly better" test and the effect of each round are invented |
| `ab.py` staged repeats | The agent file, "Staged repeats": one baseline and one candidate first, then 3 + 3 only after improvement and audit, never automatic | The staging is mirrored; the gates and floors are demo choices |

Full paths of the production files are relative to `OCR_AWS/vision-document-ocr-service/` for the service and to the workspace root for the others.

## Differences and limits of the demo

| Topic | Demo | Production | Consequence |
|---|---|---|---|
| Rule types | 17 of 23 | 23 registered. Not in the demo: `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` (product-line specific or dependent on today's date) | Do not claim a demo result for these six. See [[Appendix D: Post-Processing Rule Catalogue]] |
| Era dates | Boundaries inside a year are ignored by the world's era printer | The real rule has boundary handling | The demo cannot show an era-boundary bug |
| Reader noise | Seeded draws from invented rates per field, layout and lane | Real model behaviour, correlated failures, drift between sessions | Rates and effect sizes are invented. The shape is the lesson |
| Images | None; the two lanes read the same simulated page | Real images, rendering, DPI | DPI on a whole-page profile is simply "not wired" in the demo; a real profile may differ |
| Hint effects | A scale on the misread chance; a shared-prompt hint contaminates 2 other fields in 3 of 4 wordings, chosen by hash | One documented case, not a rate | Do not quote "3 of 4" |
| Validator comparison | Normalised equality | More tiers | HIGH or LOW only; see the confidence economics series |
| Latency | Invented numbers; the lanes are concurrent | Real latency, retries, failed calls | A latency gate is not modelled; "wall time unchanged" is a property of the simulation |
| Gates | One regression of allowance; floors of 2 points (rest of the form) and 5 points (a field, blank false positives); 2-point first-pass gain | The repository's gates and the owner's decision | These are demo choices, not repository thresholds. A PASS is never approval |
| Data | 40 documents, 8 fields, 3 layouts, data seed 7 | Real forms | Small on purpose, so noise is visible |
| Ground truth | Correct, except in trap 3 | May be wrong | Trap 3 shows the consequence of a wrong reference |
| Trap 1 victims | Chosen by the demo so the damage is attributable | A real over-specific hint does not announce its victims | The per-document list is what finds them in real life |

## How to adapt it to your own data

The point of adapting is to ask "what would this lever do on a form shaped like mine?", never to produce an estimate to quote.

1. **Copy the folder** and work in the copy.
2. **Measure, do not guess.** From a real baseline run, count per field and per layout: exact, format-only (right characters, wrong format), wrong, empty. These counts, as rates, replace the invented `fmt`, `wrong` and `empty` values in `RATES_A` (and `RATES_B` if you have a second lane) in `tools/world.py`. Put in only counts and rates; never document values.
3. **Describe your layouts.** Replace `LAYOUT_COUNTS`, the row positions in `ROWS` (fractions of the page height) and `FIELD_KIND` with your form's fields and layout variants. Keep one field with a layout-dependent position if you want to rehearse a crop miss.
4. **Describe your configuration.** In `tools/levers.py`, set the default crops (`CROPS_A`), the override fields (`OVERRIDE`), and the rule sets (`RULES_A`, `RULES_B`) to those of your profiles. Use only rule types that `tools/rules.py` implements; for another rule type, add it to `rules.py` and prove it against the real engine with `check_parity.py`.
5. **Write the scenarios** as named functions in `levers.py` (one per candidate change), and run `ab` as in the exercises: A/A first, then the staged repeats.
6. **Update the tests and the expected output deliberately.** Many of the 98 tests assert the invented numbers of the original world; they will fail when you change the world. Rewrite the assertions you need, then regenerate `EXPECTED_OUTPUT.md` with `python3 -B tools/capture_expected.py` and keep the SIMULATION sentence.
7. **Label everything.** Keep "SIMULATION" in every output that shows an effect size, and say in any page that quotes it that the rates were measured on a baseline run and the effects of the levers are invented.

## Never load real documents

The demo needs counts, not documents. Do not put document values, ground truth rows, job ids, customer data or credentials into the demo folder, its tests or its expected output. If you measure rates from a real run, compute the counts elsewhere and type only the numbers. Keep the adapted copy out of version control if it contains rates that you do not want to publish.

## Data note

All data in the demo is synthetic. Names, dates, amounts and list terms come from small invented word lists; document ids (`D001` and so on) are invented; the "reported document" is a fixed invented document. No real form, customer or ticket is represented.

---

Related: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[6. Post-Processing Rules: The Deterministic Lever]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 4, 6, 7, 9 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
