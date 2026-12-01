# PROMPT: Build the "Trustworthy Evaluation" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Trustworthy Evaluation: Ground Truth Governance and A/B Gates". The presentation is for AI engineers and data scientists who build, evaluate and ship LLM-based extraction pipelines, QA engineers and auditors who judge the evidence, PMs and BU liaisons who report numbers, and the director who decides on them. It explains why evaluation numbers cannot be trusted by default, why a number needs an identity, the data layers, ground-truth governance (versions, ledgers, confirmations), metrics and denominators, the experiment protocol, comparators, scorers and the noise rules, case studies, and a minimum version a team can adopt tomorrow. It includes a live demo of a synthetic eval trust demo repo; every document, score and number in the demo is invented and labelled SIMULATION.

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
Home: Trustworthy Evaluation: Ground Truth Governance and A/B Gates
  1. Why Our Numbers Cannot Be Trusted
  2. Core Idea: A Number Needs an Identity
  3. The Data Layers
  4. Ground Truth Governance
  5. Metrics and Denominators
  6. The Experiment Protocol
  7. Comparators, Scorers and the Noise Rules
  8. Case Studies: Numbers That Lied
  9. Live Demo: The Eval Trust Demo Repo
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Metric Dictionary
  Appendix E: Gate and Decision Rules
  Appendix F: Demo Repo Exercise
  Appendix G: Common Mistakes
  Appendix H: Demo Repo Location and Mapping to Production
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Trustworthy Evaluation: Ground Truth Governance and A/B Gates |
| 1 | 1. Why Our Numbers Cannot Be Trusted |
| 2 | 2. Core Idea: A Number Needs an Identity |
| 3 | 3. The Data Layers |
| 4 | 4. Ground Truth Governance |
| 5 | 5. Metrics and Denominators |
| 6 | 6. The Experiment Protocol |
| 7 | 7. Comparators, Scorers and the Noise Rules |
| 8 | 8. Case Studies: Numbers That Lied |
| 9 | 9. Live Demo: The Eval Trust Demo Repo |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Metric Dictionary |
| A5 | Appendix E: Gate and Decision Rules |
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
- Tags (only if properties are supported): `OCR`, `Evaluation`, `Ground Truth`, `Governance`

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
4. Mermaid code blocks exist on pages 2, 3, 4 and 6, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 4 and 6), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Trustworthy Evaluation: Ground Truth Governance and A/B Gates

# Trustworthy Evaluation: Ground Truth Governance and A/B Gates

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers and data scientists who build, evaluate and ship LLM-based extraction pipelines, QA and auditors who judge the evidence, PMs and BU liaisons who report numbers, and the director who decides on them
**Length:** 30 minutes (core path) or up to 2 hours (extended path)

---

## The idea in one sentence

A metric is only evidence if you can say what data, which ground-truth version, which comparator, which configuration and how many repeats produced it, so we give every number an identity, we govern ground truth like code, and we gate every change against measured noise.

## Who this is for

You may recognise these problems:
- A change "improved" the target document, but nobody checked the other documents.
- The same configuration gives different numbers on different days, and nobody knows how big the normal spread is.
- Accuracy moved, and nobody can say whether the model, the data or the ground truth changed.
- A wrong ground-truth value was copied into a configuration rule and then produced the very error it was meant to measure.
- A regression test passed because the policy had switched off the very fields it was meant to protect.
- Two reports use the word "correct" and mean different match rules.
- A fix is merged and the same document breaks again a month later.
- Someone compared two runs scored on different versions of the ground truth.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 6 (short), 7 (short), one case from 8, 9 (three commands), 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | up to 2 hours |

Core path timing: page 1 (4 min), page 2 (5 min), page 6 shortened to the staged-repeats rule and the gate table (5 min), page 7 shortened to the scorer split and the A/A control (4 min), one case from page 8 (6 min), page 9 shortened to the three key commands (3 min), page 10 (3 min). That is 30 minutes.

The extended path adds the depth pages 3 (8 min), 4 (10 min) and 5 (8 min): data layers, ground-truth governance and metric definitions. With the full versions of pages 6 to 9 the numbered pages take about 74 minutes, and Appendix F adds a hands-on exercise.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | Can I believe this number, and what would make me stop believing it? | [[1. Why Our Numbers Cannot Be Trusted]] | [[8. Case Studies: Numbers That Lied]], [[10. Minimum Version You Can Adopt Tomorrow]] |
| PM or BU liaison | What does "the case passes" or "accuracy is X" really cover, and what do I tell BU? | [[3. The Data Layers]] | [[5. Metrics and Denominators]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | Which data and gate must I use before I claim an improvement? | [[6. The Experiment Protocol]] | [[4. Ground Truth Governance]], [[Appendix C: Command Reference]] |
| QA or auditor | Which identity, which comparator and which gate stand behind a figure? | [[2. Core Idea: A Number Needs an Identity]] | [[Appendix E: Gate and Decision Rules]], [[Appendix D: Metric Dictionary]] |
| SRE or DevOps | Which load and which execution contract make latency comparable? | [[7. Comparators, Scorers and the Noise Rules]] | [[5. Metrics and Denominators]], [[Appendix E: Gate and Decision Rules]] |
| New engineer | What are the pieces and in which order do I use them? | [[3. The Data Layers]] | [[9. Live Demo: The Eval Trust Demo Repo]], [[Appendix F: Demo Repo Exercise]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Our Numbers Cannot Be Trusted]] | Eight ways an evaluation number misleads, each met in our own work | 4 min |
| 2 | [[2. Core Idea: A Number Needs an Identity]] | The identity of a number, four questions it must answer, the identity line | 5 min |
| 3 | [[3. The Data Layers]] | Frozen versions, BU cases, snapshots, scope, the policy skip list, the newest-frozen pin | 8 min |
| 4 | [[4. Ground Truth Governance]] | Lineage ledger, states, the seven change operations, confirmation levels, enforced rules, a real chain | 10 min |
| 5 | [[5. Metrics and Denominators]] | What counts as correct, presence, HIGH and LOW with a worked example, denominators, sample size | 8 min |
| 6 | [[6. The Experiment Protocol]] | Staged A/B, repeats, gates against the worst baseline, when to stop | 8 min |
| 7 | [[7. Comparators, Scorers and the Noise Rules]] | Comparator tiers, the service versus experiment scorer, A/A noise, execution contract, concurrency, reuse before rerun | 8 min |
| 8 | [[8. Case Studies: Numbers That Lied]] | Eight or more cases where a number misled us, with the cause and the rule | 10 min |
| 9 | [[9. Live Demo: The Eval Trust Demo Repo]] | A runnable synthetic demo of the ledger, the pin and the gate | 10 min |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | Seven rules, no tooling needed, honest limits | 3 min |
| A | [[Appendix A: Templates]] | Plan, verdict, ground-truth change and identity templates | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and statistical questions | reference |
| C | [[Appendix C: Command Reference]] | Production and demo commands, options and exit codes | reference |
| D | [[Appendix D: Metric Dictionary]] | Every metric: definition, denominator, use | reference |
| E | [[Appendix E: Gate and Decision Rules]] | Gates, thresholds, what to do on fail or inconclusive | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on trial with the demo repo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how a habit gets mistaken for a rule.
- **Repository rule**: written in a script, a model or a guide of the workspace and checkable there (for example "a frozen version is never edited"). Pages name the script or the guide.
- **Series guidance**: our advice in this series (for example "log the identity line next to every number"). It is labelled "guidance".
- **Demo choice**: a decision made only for the synthetic demo. It is labelled "SIMULATION".

## Ground rule for this document

This document contains no customer data. Only counts, hashes, field names, script names and synthetic values appear. Do not add document values, screenshots of real documents, job IDs, ticket IDs in any form, pull request numbers, commit hashes, account IDs, table or bucket names, host names, login profile names or secrets when you edit it. Cases are told as letters (Case A and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository, and demo values are SIMULATION.

## Companion presentations

This presentation covers the evaluation layer: the data and the numbers that every other workflow relies on. The other presentations in the series:
- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" covers the per-ticket workflow that uses the data layers and gates described here.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" owns the HIGH and LOW definitions, the comparator tiers and the review economics. Page 5 summarises them and points there.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers whose effect these gates measure.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" uses the regression gate before a release.
- "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing" applies the repeats and gates to model changes.
- "Form and Country Onboarding: From First Document to a Frozen Baseline" starts a new form's ground truth and baseline.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains which artifacts are tracked and which stay local.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains how the pin and plan checks are machine-enforced.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" and "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message" use these numbers when they investigate and when they tell a consumer.
- "Field Notes: Forty Lessons from Building a Traceable OCR Delivery Practice" collects short lessons, several of them about evaluation.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the identity line in it, then the gate table in page 6. If you are about to freeze or pin a dataset today, read pages 3 and 4 first.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question, prefer the appendices: [[Appendix C: Command Reference]] for commands, [[Appendix D: Metric Dictionary]] for metric definitions, [[Appendix E: Gate and Decision Rules]] for thresholds and decisions, [[Appendix F: Demo Repo Exercise]] for guiding a hands-on trial, and [[Appendix G: Common Mistakes]] for warnings. The authoritative sources in the repository are `docs/guide/metrics-and-privacy.md` (definitions, denominators, gates), `docs/guide/forms-datasets.md` (datasets, ground-truth versions, BU cases), the lineage model `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py` with the script `dataset_version.py`, `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py` and the evaluation code in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/`; if this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, options, metric names or thresholds that are not listed in the appendices or the sources. Never write document values, job IDs, ticket IDs or secrets into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Our Numbers Cannot Be Trusted

# 1. Why Our Numbers Cannot Be Trusted

Navigation: Home | Next: [[2. Core Idea: A Number Needs an Identity]]

---

**Time:** 4 minutes.
**Say this:** "An evaluation number can be wrong in eight different ways, and none of them is a modelling mistake. A better model does not fix a wrong label, a skipped field or a comparison across data versions. Before we ask whether a number is good, we ask what produced it."

## The goal of this page

Show that an evaluation number can mislead in eight different ways, and that every one of them happened to us. After this page the audience should ask "what produced this number?" before they ask "is it good?".

## Eight ways a number misleads

| # | Failure | What it looks like | Where we saw it |
|---|---|---|---|
| 1 | One document stands for the whole set | "The fix works" because the reported document now passes | Case B: a candidate read the reported document 3 of 3 with HIGH confidence, but the target field got worse on 7 of 13 release documents |
| 2 | Noise read as signal | A change "moves" a metric that moves anyway | Case AB: in an A/A control, rewording an unrelated prompt row moved HIGH-wrong, so a movement of that size is not a result |
| 3 | Wrong ground truth | The pipeline looks wrong, or looks right, because the label is wrong | Case A: a one-character typo in a title on every row of the ground truth |
| 4 | Ground truth leaks into configuration | A wrong label is copied into a rule, and the rule then creates the error | Case A: a pin rule rewrote the extracted value to the wrong label, so the validator disagreed and confidence went LOW |
| 5 | Scoring silently skips the cell | The regression test passes because it measures nothing | Case C: the evaluation policy skipped the confirmed fields, so the BU pass scored 0 fields on the broken build and on the fix |
| 6 | Arms compared across data versions | Baseline and candidate were scored on different ground truth, or on a copy that lacked later fields | Case AP: the release copy lacked later ground-truth fields, so correct output scored wrong. Case BI: the "newest dataset" was chosen by name or memory |
| 7 | The same word, two rules | "Correct" means one match rule in the service and another in the experiment scorer | Case HA: a note said exact, canonical and normalised all count as correct; that is true only for the deployed comparator |
| 8 | The harness does not see what production sees | The experiment passes on an input that production never gets | Case AU: the evaluation harness rendered images larger than production did |

A ninth habit sits behind all of them: an aggregate hides a loser. Case AG: the aggregate gain hid one printed-layout regression; it was accepted only in writing, document by document.

## What these have in common

None of them is a modelling mistake. They are **measurement** mistakes. A better model does not fix them. Only a better measurement discipline does.

| Failure class | What was missing |
|---|---|
| 1, 2 | A full-set gate and a measured noise band |
| 3, 4 | Ground truth with an author, a reason, a count and a hash |
| 5 | A check of how many fields the test actually scored |
| 6 | A version chain, a pin and a machine check of the pin |
| 7 | One place that says which comparator produced a label |
| 8 | Harness input parity and an execution contract |

## What goes wrong in practice

- People report a metric without the data version behind it.
- People compare two runs that were not produced under the same conditions.
- People edit ground truth by hand, and nobody can say afterwards what changed.
- People trust an aggregate and never look at the documents that got worse.
- People trust a regression test and never look at how many cells it scored.
- People quote "accuracy" without saying which match rule decided it.

## What a wrong number costs

| Who | What goes wrong |
|---|---|
| Director or manager | A release or a model change is approved on a figure that would not survive a second look |
| PM or BU liaison | BU is told "fixed" and the same document breaks again; or BU is told "not reproducible" when the test measured nothing |
| AI engineer | Days spent tuning a prompt against a label that was wrong, or against noise |
| QA or auditor | No way to rebuild the number from its inputs, so the evidence cannot be audited |
| New engineer | Learns the folklore ("latest dataset", "exact match is enough") instead of the rule |

The cost is not only the wrong decision. It is the loss of trust: after one number turns out to be a measurement artefact, every other number needs a second look, and nobody has time for that.

## Five questions to ask about any number today

| Question | If the answer is "I do not know" |
|---|---|
| Which documents, which ground-truth version, which hash? | The number has no identity (page 2) |
| Which cells were scored, and how many? | The scope or the skip list may have removed cells (page 3) |
| Who changed the ground truth, and why? | There is no ledger (page 4) |
| Which comparator decided "correct", and what is the denominator? | Two readers may mean two numbers (pages 5 and 7) |
| How big is the normal spread, and how many repeats were run? | A difference may be noise (pages 6 and 7) |

## What this presentation gives you

| Problem | Mechanism | Page |
|---|---|---|
| Which data produced this number? | Identity of a number | [[2. Core Idea: A Number Needs an Identity]] |
| What data layers exist, and which cells count? | Frozen versions, BU snapshots, scope, skip list, pin | [[3. The Data Layers]] |
| Where does the ground truth come from and who changed it? | Lineage ledger | [[4. Ground Truth Governance]] |
| What exactly was measured? | Metric definitions and denominators | [[5. Metrics and Denominators]] |
| Is the improvement real? | Staged A/B and gates against the worst baseline | [[6. The Experiment Protocol]] |
| Which comparator and which noise band? | Comparator tiers, A/A control, execution contract | [[7. Comparators, Scorers and the Noise Rules]] |

## Note for the speaker

Do not name customers, tickets or documents, and do not show document values. Case letters, field names and counts are enough. Each failure above has a one-line story; save the long stories for [[8. Case Studies: Numbers That Lied]]. For the 30-minute path, pick failures 1, 3 and 5: they are the easiest to follow and the hardest to forget.

## Key takeaways

1. An evaluation number can be wrong in at least eight ways, and all eight happened to us.
2. Every one of them is a measurement mistake, not a modelling mistake, so only measurement discipline fixes it.
3. A pass on the reported document, a pass on a test that scored zero fields, and a gain inside the noise band all prove nothing.
4. Before asking "is the number good?", ask "what produced it, and which cells and comparator are behind it?".
5. The rest of this presentation turns those questions into mechanisms: identity, layers, a ledger, definitions and gates.

---

Related: [[Appendix G: Common Mistakes]] | [[Appendix B: Glossary and FAQ]] | Package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (the HIGH and LOW side of a wrong number)

Navigation: Home | Next: [[2. Core Idea: A Number Needs an Identity]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: A Number Needs an Identity

# 2. Core Idea: A Number Needs an Identity

Navigation: Previous: [[1. Why Our Numbers Cannot Be Trusted]] | [[Home]] | Next: [[3. The Data Layers]]

---

**Time:** 5 minutes.
**Say this:** "An accuracy figure is not a property of the model. It is a function of the data, the labels, the comparator, the configuration and the number of repeats. So every number we publish carries its identity. If two numbers differ in any part of the identity, we do not compare them, we score both arms on the same inputs."

## The idea

An accuracy figure is a function of many inputs, not a property of the model. Two numbers can only be compared when every input except the one you are testing is the same. So every number we publish carries its **identity**: the inputs that produced it.

## The identity of a number

| Part | Question it answers | How we record it |
|---|---|---|
| Dataset and version | Which documents? | Dataset folder name plus version, for example `<dataset>:<version>`. Never "latest". |
| Ground-truth hash | Which labels? | SHA-256 of the ground-truth file, stored as the run tag `ocr_eval.gt_sha256` |
| Scope | Which cells were scored? | For partial ground truth, the run tag `ocr_eval.gt_scope_sha256`: only BU-confirmed fields count |
| BU snapshot | Which BU cases? | Run tags `ocr_eval.bu_snapshot_id` and `ocr_eval.bu_snapshot_hash`, with `ocr_eval.dataset_kind` set to `bu_reported_cases` |
| Code and configuration | What was tested? | Commit, bundle hash, model, reasoning effort |
| Comparator | What counted as correct? | Which match rule decided (canonical in experiment scoring; see page 5 and Case HA) |
| Repeats and session | How many times, when? | Repeat count, run IDs, and a rule that arms run back to back in one session |
| Execution contract | Under what load and input? | Parallelism, timeout, retries, provider route, image detail (needed before any latency comparison; Case AU) |
| Metric definition | Measured how? | Metric name and denominator, defined once in a single place |

The tag names above are written by the run-tagging module of the experiment package (read from the environment of the run). The matrix runner's own `dataset_hash` covers the input files only; the ground-truth identity is the `gt_sha256` tag.

If any part is missing or differs between two runs, the comparison is **not comparable**. We say so, we do not interpret it.

## Four questions every number must answer

1. **Against what?** Dataset version and ground-truth hash.
2. **With what?** Code, configuration, model.
3. **How many times?** Repeats, and the spread between them.
4. **Measured how?** Metric, comparator and denominator.

## The identity line (guidance)

The series asks that every figure in a ticket comment, a report or a slide is followed by one line that can be pasted back into a search. A format that works (ILLUSTRATIVE values, the real hashes are 64 characters, we show eight):

```
dataset=<dataset>:v2.1  gt=3fa91c2e  scope=none  bundle=b81d07aa  model=<model>  effort=<level>
repeats=3+3  comparator=canonical  contract=concurrency1,timeout<value>,retries<value>
```

| Part of the line | Where it comes from |
|---|---|
| `dataset`, `gt` | The plan's pin and the run tag `ocr_eval.gt_sha256` |
| `scope` | `none` when the whole row counts; otherwise the first characters of `ocr_eval.gt_scope_sha256` |
| `bundle`, `model`, `effort` | The profile or bundle that the run used |
| `repeats` | Baseline repeats plus candidate repeats |
| `comparator` | The metric family you quote (for example `quality.canonical_micro`) |
| `contract` | The execution contract of the run (page 7) |

If you cannot fill a part of the line, write "unknown" in it. An unknown part is information: it tells the reader what the number cannot prove.

## Why the hash matters

A version name is a label that someone can reuse. A hash cannot be reused by accident. When a run reports a number, we look at the `gt_sha256` tag, not at the folder name.

A real example of the difference: a release copy of a ground-truth file lacked fields that a later frozen version had added. The folder name looked right. Correct output scored wrong until the plan pinned the newest frozen version with its hash (Case AP).

## What happens when identity differs

```mermaid
flowchart LR
  A[Baseline run: gt hash A] --> C{Same identity?}
  B[Candidate run: gt hash B] --> C
  C -->|yes| D[Compare with gates]
  C -->|no| E[Refuse: not comparable]
  E --> F[Score both arms on each version instead]
```

To see the effect of a ground-truth change, score **both arms on each version**. Never compare an old baseline against a new candidate on new data.

## A small, concrete example

In the demo repo ([[9. Live Demo: The Eval Trust Demo Repo]]) the same set of synthetic predictions scores about 0.77 on ground truth v1.0 and about 0.97 on v1.1 (SIMULATION; the exact values are in the demo's EXPECTED_OUTPUT.md). The pipeline did not change. One wrong title on every row of v1.0 cost about 20 points. Without the ground-truth hash on the run, nobody could tell.

The same pattern in the real work: a wrong title on every row of a form's ground truth made one field LOW on every document, because a rule had been written from that label (Case A). The score changed when the label changed, not when the model changed. The identity would have shown it: a different `gt_sha256`.

## Where the identity breaks in practice

| Situation | Part of the identity that is missing | What to do |
|---|---|---|
| "Accuracy is 91 percent" in a chat message | Everything | Ask for the identity line |
| A baseline from last month against a candidate from today | Session and often version | Rerun the baseline with the candidate |
| A harness run with larger images than production | Execution contract | Align the input first (Case AU) |
| A report quoting "correct" from two sources | Comparator | State which rule decided each number (Case HA) |
| A BU pass that scores the same on broken and fixed builds | Scope and skip list | Read how many fields were scored (page 3) |

## Key takeaways

1. An accuracy figure is a function of the data, the labels, the scope, the code, the comparator, the repeats and the execution contract, not a property of the model.
2. The ground-truth hash, not the folder name, is the identity of the labels.
3. If any part of the identity differs, the answer is "not comparable"; to see the effect of a data change, score both arms on each version.
4. A one-line identity next to every published figure is the cheapest control we have.
5. An unknown part of the identity is information: it names what the number cannot prove.

---

Related: [[3. The Data Layers]] | [[Appendix A: Templates]] | [[Appendix B: Glossary and FAQ]] | Package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" (the same idea for what is deployed)

Navigation: Previous: [[1. Why Our Numbers Cannot Be Trusted]] | [[Home]] | Next: [[3. The Data Layers]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. The Data Layers

# 3. The Data Layers

Navigation: Previous: [[2. Core Idea: A Number Needs an Identity]] | [[Home]] | Next: [[4. Ground Truth Governance]]

---

**Time:** 8 minutes.
**Say this:** "Different data answers different questions, so we keep it in separate layers. The benchmark stays still. BU-reported bugs are captured at once and frozen into snapshots. Two switches decide which cells count: the scope of a case and the policy skip list. And the newest dataset version is found in a chain, never by name or memory."

## Why layers

Different data answers different questions, and mixing them destroys the meaning of both. The benchmark must stay still so that scores are comparable over time. BU-reported bugs must be captured at once so they cannot come back. These two needs conflict, so we keep them in separate layers.

## The layers

| Layer | What it is | Question it answers | Mutable? |
|---|---|---|---|
| Frozen version | A dataset version: inputs plus ground truth | How good are we on the benchmark? | No. A mistake is fixed by a child version. |
| BU reported cases | One folder per BU case: the document, the confirmed value, a reference file | Did we break something a BU already reported? | New cases are added, existing ones are not changed |
| Snapshot | A frozen list of BU cases with references and hashes | Which exact cases did this run use? | No |
| Official release | A published set of approved versions, pointed to by a registry manifest | Which dataset did we show management? | No |
| Evaluation policy | Per-form rules: which columns are scored, name and whitespace conventions | What counts as correct? | Reviewed change only |

## Folder layout

```
datasets/<family>/<country>/<dataset>/
  versions/<version>/
    input/                          customer documents, git-ignored
    ground_truth/                   labels, git-ignored
    lineage.json                    tracked: parent, status, change records
    mlflow_dataset_manifest.json    tracked: hashes
  bu_reported_cases/
    <TICKET>/
      input/                        the BU document, git-ignored
      ground_truth/                 the confirmed row, git-ignored
      case_ref.json                 tracked: hashes and provenance
    snapshots/<YYYYMMDD>[_k].json   tracked: frozen case list and content hash
dataset_registry/<dataset_id>/<release>/manifest.json   official releases
```

Only manifests, hashes and code are tracked in git. Inputs, ground truth, predictions and evidence are customer data and stay out of git. Package "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains the full tracked-versus-local map.

## How the layers connect

```mermaid
flowchart LR
  subgraph DSET[dataset]
    V[versions: frozen inputs and ground truth]
    subgraph BU[bu_reported_cases]
      T[TICKET folders]
      S[snapshots: frozen list and hash]
    end
  end
  V -->|benchmark runs| M1[Runs scored on the frozen set]
  T --> S
  S -->|materialize, hashes verified| M2[Runs scored on the BU pack]
  M1 -. reported separately, never mixed .- M2
```

## The BU pack in five steps

All steps go through one case tool, `ocr_eval_projects/scripts/bugfix/case.py`.

| Step | Command | What it guarantees |
|---|---|---|
| 1. Confirm | `case.py update <T> --expected-value-status bu_confirmed` (or `owner_confirmed`) | Only a confirmed expected value can be promoted |
| 2. Promote | `case.py promote <T> --input <doc> --ground-truth <csv> [--fields a,b] [--tuned-on]` | Refuses duplicates by SHA-256, unconfirmed cases and malformed ground truth |
| 3. Snapshot | `case.py snapshot <form>` | Freezes the list of promoted cases as `snapshots/<YYYYMMDD>`; a second one on the same day gets a suffix |
| 4. Materialize | `case.py materialize <snapshot.json> --out <dir> [--exclude-tuned-on]` | Verifies every hash and builds a runner input root |
| 5. Run | The matrix runner, with 3 repeats and the case role tag | The run records the snapshot id and hash |

Details that matter:
- A snapshot is created on demand, once per batch of promotions, not after each promote. Each snapshot stores a `set_hash` of its case set. If the current set is equal to the newest snapshot, the tool reuses it and writes nothing.
- The matrix runner's default (`--bu-cases auto`) runs the frozen dataset first, then the newest BU snapshot of each form, in a separate output folder. It freezes a new snapshot only when newer promoted cases exist, and never in a dry run. `--bu-cases off` skips the pass; `--official-snapshot` never runs it.
- Never edit or delete a snapshot that a run used. A changed expectation is a new promotion in a new snapshot.
- `--tuned-on` marks a case that drove a fix. Report BU results with and without tuned-on cases, because a case you fixed for will pass.

## Partial ground truth: scope

BU usually confirms one or two fields of a document, not the whole row. So a promoted case carries a **scope**: the list of confirmed fields. `materialize` writes a scope file (schema `ocr-gt-scope/v1`, document to fields) next to the merged ground-truth CSV, and the loader then returns only those fields for that document.

- An empty cell that BU did not confirm is **not** an expected blank. It is "unknown" and is ignored.
- An expected blank that BU did confirm is a real value: a prediction there counts as a blank false positive.
- Without a scope, the whole row counts as confirmed. Use that only for a fully verified row.
- Never fill an unconfirmed cell from system output.

### One document, several tickets (Case HB)

A bug report was split over two tickets on the same document, one per field. The second ticket was promoted with `--fields` for its own fields only. The image is stored once (the reference names the ticket that holds it), the new ticket adds only a ground-truth row, and `materialize` merges the confirmed fields of both tickets into one row, so the document is run and counted once. The tool refuses the cases that would double count: no `--fields` (a duplicate document), a field already confirmed by another ticket, and a document that was promoted as a whole row.

## The evaluation policy can switch scoring off

A form's evaluation policy has a skip list (`gt_skip_columns`). A column in that list is removed from scoring before any metric is computed, and a BU scope does not override it. If a confirmed field is in the skip list, the case can never catch its own bug (Case C: the BU pass scored zero fields, on the broken build and on the fix).

What the tools do about it, and what they do not:

| Check | Where | What it covers |
|---|---|---|
| Promote refuses a confirmed field that the policy skips | `case.py promote` | Only when the confirmed fields are named with `--fields` |
| The ledger refuses a value change on a skipped field | `dataset_version.py add-change` | Every operation except `drop_column`, `add_column` and `keep_documents` |
| You read how many fields the BU pass scored | The run metric `evaluation.fields_evaluated` | Always: it is the only check that sees the whole row |

After every promotion, compare `evaluation.fields_evaluated` of the BU run with the number of confirmed fields. If it is lower, ask the user before un-skipping: un-skipping also changes the scores of frozen releases.

## Choosing a version

- The newest version is never chosen by folder name, sort order, file time or memory (Case BI).
- Versions form a linear parent chain. The newest is the last **frozen** descendant. A legacy version (no ledger) is read-only history and shows as `legacy`.
- A plan pins `<dataset>:<version>`, where `<dataset>` is the dataset folder name. The order matters: a swapped pin once made the "newer version" check blind.
- If a newer frozen version exists than the one the plan names, show it and let the owner choose: the pinned one, the newest frozen, or a draft (a draft is for a probe only and is never gate evidence).

### The pin check is machine-enforced

| Step | What happens |
|---|---|
| `case.py plan <T> ... --dataset-version <dataset>:<version>` | Records the pin and prints a WARNING when a newer frozen version exists |
| `case.py validate` | Fails with a problem when a newer frozen version exists and no decision with the key `dataset_version` is recorded |
| `case.py decide <T> dataset_version --question ... --choice ... --decided-by user` | Records the owner's choice and clears the problem |

How "newer" is decided (`ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py`): a version is newer when it is a frozen descendant of the pinned one through the parent links. Drafts and unrelated branches are ignored, so the check fires only when a real successor exists. Honest limits: the check proves that a decision exists, not that it was wise, and it cannot tell a swapped pin from a pin for a dataset without a ledger.

### The chain today (at the time of writing)

`dataset_version.py list --dataset-dir <dataset>` prints version, status, parent and tickets. Counts of the current datasets:

| Dataset (generic) | Legacy versions (no ledger) | Frozen chain | Newest frozen |
|---|---|---|---|
| A medical certificate form | three | v4.0, v4.1, v4.2, v4.3 | v4.3 |
| A medical treatment report form | one | v2.0, v2.1 | v2.1 |
| A request form | one | v2.0, v2.1 | v2.1 |

Older datasets also exist (legacy versions without a ledger), so this table is not the full list. Run the command; do not trust this table past the date of the page.

## Key takeaways

1. Benchmark and BU pack are separate layers and are reported separately, with and without tuned-on cases.
2. A snapshot makes the BU pack reproducible by hash; an unchanged case set writes no new snapshot.
3. Scope and the policy skip list decide which cells count; always read how many fields were scored.
4. Version selection is a lookup in the chain, not a guess, and a newer frozen version without a recorded decision makes `case.py validate` fail.
5. Several tickets on one document share one stored image and are counted once.

---

Related: [[4. Ground Truth Governance]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | Package "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" (promotion in the ticket flow) | Package "Form and Country Onboarding: From First Document to a Frozen Baseline" (classification data has no versions or snapshots)

Navigation: Previous: [[2. Core Idea: A Number Needs an Identity]] | [[Home]] | Next: [[4. Ground Truth Governance]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. Ground Truth Governance

# 4. Ground Truth Governance

Navigation: Previous: [[3. The Data Layers]] | [[Home]] | Next: [[5. Metrics and Denominators]]

---

**Time:** 10 minutes.
**Say this:** "Ground truth is the reference every score depends on. If it can change silently, every past number becomes unverifiable. So we treat it like source code: a version is its parent plus a list of change records, the file is rebuilt by a tool, nobody edits it by hand, and a frozen version is never touched again. A mistake is fixed by a child version."

## The goal

Ground truth is the reference every score depends on. If it can change silently, every past number becomes unverifiable. So we treat ground truth like source code: versioned, reviewed, rebuilt by a tool, and frozen.

## The model in one paragraph

A version is its **parent's ground truth plus an ordered list of change records**. The ground-truth file is produced by a tool (`apply`) from the parent and the records. Nobody edits it by hand. A version is `draft` while changes are allowed, then `frozen` once approved. A frozen version is never edited: a mistake is fixed by a child version. The model and the only schema are in `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py`; the command line is `ocr_eval_mlflow/scripts/datasets/dataset_version.py`.

## The life of one version

```mermaid
stateDiagram-v2
  [*] --> legacy: old version, no ledger
  [*] --> draft: new
  draft --> draft: add-change, apply
  draft --> frozen: freeze (approval, every change confirmed by BU or owner rule)
  frozen --> [*]: never edited, fixed by a child version
```

| State | Meaning | Changes allowed | Use as gate evidence |
|---|---|---|---|
| `legacy` | Older version with no ledger | No, read-only history | Yes, as a pinned baseline |
| `draft` | Being built | Yes | No. Probe use only. |
| `frozen` | Approved. Ground-truth hash and change-list hash are pinned. | No | Yes |

## A change record

Every change names:

| Field | Meaning |
|---|---|
| `ticket` and `change_id` | Which ticket asked for it; the id starts with the ticket and counts up |
| `trigger` | Why: `bu_rule`, `gt_error`, `schema_change` or `policy_change` |
| `decision` | A recorded user decision that exists in that ticket's case file (read from the case, not typed again) |
| `field` and `op` | What changes and how (the seven operations below) |
| `expect_changed` | The exact number of cells (or documents) the change must touch. A different count stops the build. |
| `confirmation` | Who confirms it: `bu`, `owner_rule` or `pipeline_probe`, with a reference |
| `reason` | A sentence a reviewer can read |

## The seven operations

| Operation | What it does | What it needs | What reaches git |
|---|---|---|---|
| `set_if_blank` | Sets a value in cells of one field that are blank | `--value`; field must be on the public allow-list | The value (public fields only) |
| `replace_exact` | Replaces one exact value with another | `--from-value`, `--to-value`; public field | Both values (public fields only) |
| `drop_column` | Removes a column that is no longer extracted (schema change) | Field name only | The column name |
| `add_column` | Adds a new column, blank in every row | `--label` (the display label) | The column name and label |
| `fill_from_file` | Fills the blank cells of a column from a local two-row-header CSV | `--source` (bare file name) | The file name, its hash and the count |
| `replace_from_file` | Replaces existing cells of a column from such a file | `--source` | The file name, its hash and the count |
| `keep_documents` | Keeps only documents whose `FileName` contains a pattern; the others and their input files are removed from this version | Field `FileName` and `--value` (a name pattern) | The pattern and the count |

The two `_from_file` operations copy the source file into the version's git-ignored `ground_truth/sources/` folder and record its SHA-256. A source that is missing, changed, or has unknown file names stops the build. That is how customer-data columns enter the ground truth without a single value reaching git.

## One change, step by step

| Step | Command (options as in `dataset_version.py --help`) | What it checks |
|---|---|---|
| 1 | `list --dataset-dir <dataset>` | Pick the parent: the newest frozen version |
| 2 | `new --dataset-dir <dataset> --from <parent> --to <child>` | Parent must be frozen or legacy, must have no child yet; copies the parent inputs |
| 3 | `add-change --dataset-dir <dataset> --version <child> --ticket <T> --trigger ... --decision-key ... --field ... --op ... --expect-changed N --confirmation-kind ... --confirmation-ref ... --reason ...` | The decision exists in the case; a skipped field is refused |
| 4 | `apply --dataset-dir <dataset> --version <child>` | Rebuilds the file; the count of each change must match |
| 5 | `verify --dataset-dir <dataset> --version <child>` (or `--all`) | The file is reproducible from parent plus changes; hashes agree |
| 6 | `freeze --dataset-dir <dataset> --version <child> --approved-by <name>` | Needs the user's approval; every confirmation `bu` or `owner_rule`; runs verify |
| 7 | `case.py gt-update <T> --dataset ... --version ... --change-id ...` | Links the case to the change; `case.py validate` checks both directions |

`log --dataset-dir <dataset>` prints the changelog rendered from the ledgers.

## Rules the code enforces

1. **Linear chain.** One child per parent, built only on a frozen or legacy parent. A second child, or a child of a draft, is refused. The number only orders versions; ticket and reason live in the records.
2. **No hand edits.** `apply` writes the file. `verify` rebuilds the file from parent plus changes and compares bytes, so a hand edit is detected. A workspace hook (`agent_hooks.py`) additionally denies an agent's direct write to a dataset version file; that is a workspace rule, not part of the lineage code.
3. **Exact counts.** Each change declares how many cells it will change. This catches a pattern that matched more, or fewer, rows than intended.
4. **A recorded decision.** A change cannot be added without a user decision in the ticket. This is what makes "who decided" auditable.
5. **Freeze needs confirmed changes.** `frozen` requires every confirmation to be `bu` or `owner_rule`, and at least one change. A `pipeline_probe` alone, meaning the system's own output, can never freeze a version. This prevents scoring the system against itself.
6. **Frozen means frozen.** At freeze the ground-truth hash and the hash of the change list are pinned. `verify` fails if either changes afterwards, and if the input files differ from the parent's (only `keep_documents` may remove documents).
7. **Privacy by construction.** Values may enter the ledger only for fields on a short allow-list of public fields (enumerations and fixed titles). Customer-data fields are added as an empty column and filled from a git-ignored source file; the ledger records only the file name, its hash and the number of cells filled.
8. **A skipped field cannot be edited.** A value change on a field that the form's policy skips is refused (it would score nothing); `drop_column`, `add_column` and `keep_documents` are exempt.
9. **Encoding.** The file is always UTF-8 with a byte-order mark, so spreadsheet software shows Japanese correctly. `verify` fails without it.

## One document or many documents?

| Situation | Where it goes |
|---|---|
| One document of one ticket is wrong or newly confirmed | `bu_reported_cases` (promotion) |
| The ground truth of the main set is wrong or stale for many documents (a typo on every row, a BU rule change, a field added or dropped) | A new ground-truth version |

## Confirmation levels

| Level | Source | Can freeze? |
|---|---|---|
| `bu` | The business unit replied with the value | Yes |
| `owner_rule` | The owner states an explicit rule, recorded as a decision | Yes, and every report says the value is derived |
| `pipeline_probe` | The pipeline's own output, for example the same answer in 3 of 3 runs | No |

A disagreement between frozen ground truth and a reviewed truth on one document does not edit the frozen file. The owner's truth is recorded as a decision and the frozen file stays as it is (Case R).

## A real version chain (at the time of writing)

For one medical certificate form, the chain was: a legacy version, then four frozen versions.

| Version | Records | What happened |
|---|---|---|
| v4.0 | 1 (`set_if_blank`, `bu_rule`, 40 cells, confirmed by `bu`) | Blank cells of one field set to the BU default |
| v4.1 | 1 (`replace_exact`, `gt_error`, 44 cells, `owner_rule`) | A title typo corrected on every row (Case A) |
| v4.2 | 1 (`drop_column`, `schema_change`, 44 cells, `owner_rule`) | The title column dropped when the field was no longer extracted |
| v4.3 | 5 (two `add_column` of 44 cells, `fill_from_file` of 5 cells, `drop_column` of 44, `replace_from_file` of 3 cells; all `owner_rule`) | New fields added, filled from a git-ignored file, and corrected (Case O: ground-truth columns added through the ledger) |

Other datasets show the same operations at work: a request form received six new columns and two fills in one version, and a treatment-report dataset kept only the documents whose file name carries a marker with `keep_documents` (8 documents removed). Each step has a ticket, a decision, an exact count and a hash. Counts and field names are public; values are not.

## When the service also forces the field

Sometimes a deployed rule forces the same field that the ground truth describes (a `pin_by_pattern` or `set_constant` rule in the profile). A ground-truth change then makes the two disagree. Check the profile first and fix both under the same ticket. In Case A the chain was: wrong label, wrong rule written from it, forced wrong value, LOW confidence. Fixing the label alone would have left the rule in place; removing the pin (BU later said the field was not needed) and dropping the column finished the job.

## Using a version in an experiment

- Run `list` first. Use the version the plan names, not "latest" (Case BI).
- Baseline and candidate use the same version. The plan records the version and its `ocr_eval.gt_sha256`.
- To see the effect of a ground-truth change, score both arms on each version.
- A draft is never gate evidence.
- The Stop hook of the workspace runs `dataset_version.py verify --all`, so a modified frozen version is found at the end of a session, not at the next audit.

## Key takeaways

1. Ground truth has an author, a reason, a count and a hash; the ledger records all four for every change.
2. A frozen version is immutable; mistakes are fixed forward by a child version, never by an edit.
3. The system's own output never becomes ground truth on its own: `pipeline_probe` cannot freeze.
4. Customer values never reach git: the file-based operations record a file name, a hash and a count.
5. The same tool that builds the file also verifies it, and a wrong label may also sit in a deployed rule, so check both.

---

Related: [[3. The Data Layers]] | [[Appendix A: Templates]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | Package "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" (how the checks are machine-enforced)

Navigation: Previous: [[3. The Data Layers]] | [[Home]] | Next: [[5. Metrics and Denominators]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Metrics and Denominators

# 5. Metrics and Denominators

Navigation: Previous: [[4. Ground Truth Governance]] | [[Home]] | Next: [[6. The Experiment Protocol]]

---

**Time:** 8 minutes.
**Say this:** "Define each metric once, with its denominator. In experiment scoring the canonical match decides what is correct; exact, normalised and fuzzy only diagnose. The deployed service uses a different, wider comparator to decide HIGH, so always say which one produced a label. And every rate comes with its count, because one cell can move a small rate by several points."

## The goal

Define each metric once, with its denominator, so that two people reading the same number mean the same thing. The single copy of the definitions is `docs/guide/metrics-and-privacy.md`; the code is in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/` (`metrics.py`, `policies.py`) and `confidence/scorer.py`. Other pages point here.

## What counts as correct

In experiment scoring, each cell gets four flags from the form's evaluation policy:

| Flag | Rule | Role |
|---|---|---|
| Exact | The strings are equal | Diagnostic |
| Canonical | Equal after a symmetric, field-aware clean-up: Unicode NFKC, dates rewritten to one four-digit-year form, the middle-dot variant unified for listed fields, whitespace removed for listed name fields | **Decides correctness** |
| Normalised | Equal after NFKC and trimming only | Diagnostic |
| Fuzzy | Token-sort similarity at or above the policy threshold (90 by default) | Diagnostic, a near miss |

- **Canonical accuracy is the decision metric** for experiments. The metric `quality.canonical_micro` counts canonical matches only. Exact, normalised and fuzzy accuracy are diagnostics.
- **Never call a field wrong from an exact mismatch alone.** A width-only difference in Japanese text already disappears under NFKC, so an exact mismatch can be a correct cell. Case S: the width difference was already equal after normalisation, and the real cause of the LOW was a recognition error.
- **The policy, not the prompt, holds the conventions.** A ground-truth habit such as a space between name parts is handled by an evaluator rule (the policy's name fields), not by string tricks in post-processing (Case DG).
- **A list is not wrong because of its shape.** The deployed API returns some fields as lists while the ground truth keeps text. The default policy splits both sides with the service separators before comparing, so a list never scores wrong only for its shape (Case AQ).

### Two comparators (corrected fact, Case HA)

An older note said that exact, canonical and normalised matches all count as correct. That is true for the **deployed service comparator**, not for the experiment scorer.

| | Deployed service comparator (decides HIGH in production) | Experiment scorer and ground-truth correctness |
|---|---|---|
| Tiers that count as agreement | Exact, then canonical, then normalised (all HIGH) | Exact and canonical only (exact is a subset of canonical; correctness against ground truth counts canonical) |
| Normalised tier | Aggressive: lower case, whitespace removed, listed punctuation removed | Not a correctness tier; a diagnostic of NFKC plus trimming |
| Fuzzy and none | LOW | Not correct (fuzzy is a diagnostic) |
| Canonical rules | Include time-of-day and kana folding in the service code | Dates, middle dot and name whitespace, from the policy |

Consequences: a pair of values that differ only in case counts as agreement (HIGH) in production but not as a correct match in an experiment; a HIGH-wrong figure from an experiment is computed with canonical correctness; and a report must say which comparator produced a label. Package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4) owns the tier details; page 7 of this presentation covers what to do about the split.

## Micro, macro, spread

- **Micro** pools all cells. **Macro** averages per document. A few documents with many fields move micro; macro treats every document equally. State which one you quote.
- ILLUSTRATIVE: document one has 10 fields and all 10 are correct; document two has 2 fields and none is correct. Micro is 10 of 12, about 0.83. Macro is (1.00 + 0.00) / 2 = 0.50.
- **Spread and interval.** The metric set includes `quality.exact_doc_std` (the standard deviation of per-document exact accuracy, exact only) and a Wilson 95 percent interval for exact micro accuracy (`quality.exact_micro_ci_lower` and `_upper`). ILLUSTRATIVE: 90 of 100 cells gives an interval of about 0.83 to 0.94.
- **Missing ground truth is unavailable, never zero.** Documents without a unique ground-truth row are not scored, but they still count for completion and latency.

## Presence and coverage

| Metric | Meaning | Denominator |
|---|---|---|
| `coverage.missing_prediction` | Ground truth has a value, the prediction is empty | Cells whose ground truth is non-empty |
| `coverage.hallucinated_non_null` (blank false positive) | Ground truth is blank, the prediction has a value | Cells whose ground truth is blank |
| `presence.precision`, `.recall`, `.f1` | Did we output something when we should? | Standard definitions over cell presence |

ILLUSTRATIVE: 50 cells, 40 with a ground-truth value and 10 blank. The prediction is empty on 4 of the 40: missing rate 4 / 40 = 0.10. The prediction has a value on 2 of the 10 blanks: blank false positive rate 2 / 10 = 0.20. Presence precision is 36 / 38, about 0.95, and recall is 36 / 40 = 0.90.

Blank false positives matter because the business treats an invented value as worse than an honest blank.

## Confidence routing (HIGH and LOW)

Our pipeline labels each value HIGH or LOW by comparing the extraction with an independent validator. HIGH is the straight-through path. LOW goes to human review. The experiment metrics below use canonical correctness against the ground truth.

| Metric | Meaning | Denominator |
|---|---|---|
| `confidence.high_coverage` | Share of cells labelled HIGH | All confidence rows |
| `confidence.high_precision` | Share of HIGH cells that are correct | HIGH rows |
| `confidence.escaped_high_wrong` | HIGH but wrong | All confidence rows |
| `confidence.low_error_recall` | Share of all wrong cells that were labelled LOW | All wrong cells |
| `confidence.low_false_positive_rate` | Share of LOW cells that were actually correct | LOW rows |

Worked example (ILLUSTRATIVE): 100 cells, 80 HIGH and 20 LOW. Of the HIGH cells 74 are correct and 6 wrong. Of the LOW cells 8 are correct and 12 wrong. So 18 cells are wrong in total.

| Metric | Computation | Value |
|---|---|---|
| HIGH coverage | 80 / 100 | 0.80 |
| HIGH precision | 74 / 80 | 0.925 |
| Escaped HIGH-wrong over all rows | 6 / 100 | 0.06 |
| Escaped HIGH-wrong over HIGH rows | 6 / 80 | 0.075 |
| LOW error recall | 12 / 18 | about 0.67 |
| LOW false positive rate | 8 / 20 | 0.40 |

**State the denominator every time.** Escaped HIGH-wrong over all rows (0.06) and over HIGH rows (0.075) are different numbers; the metric key above uses all rows. A LOW row is not an error until a reviewer or a ground-truth comparison says so. Because the label is a function of the match type and the correctness is a different test, a cell can be HIGH and wrong, or LOW and right: the four outcomes are the subject of the confidence package.

### The LOW percentage rule

`low_confidence_percentage = LOW / (HIGH + LOW) * 100`, per form-field pair, never over a form-wide denominator. Always show the LOW count next to the rate: a 100 percent rate on three rows is weak evidence.

Keep these separate: confidence coverage, HIGH/LOW, extraction correctness, and data-quality or deployment completeness.

## Operations

Latency mean and p95, primary and validator latency, retry total, documents succeeded and failed. Latency is comparable only under an identical execution contract: parallelism, concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. Otherwise the correct statement is **not comparable** (page 7).

## Sample size and resolution

- With 12 marked documents, one document is 8 points.
- Five documents per form is directional, not a benchmark.
- With a small denominator, one cell moves a rate by several points. Report the count next to the rate.
- A rate of 0.20 on 10 blank cells is 2 cells. Say "2 of 10".

## Evidence classes

| Class | Meaning |
|---|---|
| `configured_environment_snapshot` | Selected configured endpoint evidence |
| `configured_local_evaluation` | Local only |
| Internal baseline | Stays labelled as such |

None of these is a compliance attestation or production approval.

## Privacy rule for reports

Reports contain hashes, counts and IDs. Manager and BU packages are restricted-audience and include approved values by default; use the redaction option for a wider audience. Never put keys, tokens, raw error bodies, images or unapproved documents in any report, ticket, PR or chat.

## Key takeaways

1. In experiment scoring canonical decides; exact, normalised and fuzzy only diagnose. The deployed service accepts exact, canonical and normalised as agreement, so name the comparator behind every label.
2. Every rate needs its denominator and its count: 2 of 10 says more than 0.20.
3. Blank false positives and escaped HIGH-wrong are the expensive errors, and escaped HIGH-wrong over all rows and over HIGH rows are different numbers.
4. Missing ground truth is unavailable, not zero.
5. A small sample has coarse resolution: with 12 marked documents one document is 8 points.

---

Related: [[Appendix D: Metric Dictionary]] | [[Appendix B: Glossary and FAQ]] | [[6. The Experiment Protocol]] | Package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3, 4 and 5)

Navigation: Previous: [[4. Ground Truth Governance]] | [[Home]] | Next: [[6. The Experiment Protocol]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. The Experiment Protocol

# 6. The Experiment Protocol

Navigation: Previous: [[5. Metrics and Denominators]] | [[Home]] | Next: [[7. Comparators, Scorers and the Noise Rules]]

---

**Time:** 8 minutes. Show the diagram, spend two minutes on the staged repeats (steps 4 to 6), then read one gate verdict aloud.
**Say this:** "Most candidates fail, so we find that out with two runs, not six. Only a candidate that improved and passed an audit earns the extra repeats. Then we compare it with the worst baseline run, we name every document that got worse, and we report the pack of old bug cases separately."

## The goal

Decide whether a change is a real improvement, using as few runs as possible, and without being fooled by one document, by noise or by a different data version.

This page is the order of work. The measuring rules behind it (which comparator, how big the noise is, what makes two runs comparable) are on page 7.

## The protocol at a glance

```mermaid
flowchart TD
  A[1. Pin identity: dataset version and ground-truth hash] --> B[2. Check coverage: documents with ground truth, cells with a target value]
  B --> C[3. Parity: reproduce the reported value on the deployed config]
  C --> D[4. Stage 1: 1 baseline + 1 candidate, same session, interleaved]
  D --> E{Improved?}
  E -->|no| F[Negative result: record it, next lever]
  E -->|yes| G[5. Audit, no new runs: real outputs, no document-specific wording, expected regressions written down]
  G --> H[6. Stage 2: 2 more baseline + 2 more candidate = 3 + 3]
  H --> I[7. Read in order, name every worse document]
  I --> J[8. Gates against the worst baseline run, old bug cases reported separately]
  J --> K{Verdict}
  K -->|pass| L[Proceed]
  K -->|fail| M[Next lever, or an owner-accepted trade-off in writing]
  K -->|inconclusive| N[Measure more]
```

## Step by step

### 1. Pin identity
Name the dataset version and record its ground-truth hash in the plan. Baseline and candidate use the same version. Choose the version from the lineage (the newest frozen descendant), never by name, date or memory. The plan can carry the pin as `<dataset>:<version>`, and the case tooling checks it (page 3 and page 4). See [[2. Core Idea: A Number Needs an Identity]].

### 2. Check coverage
The input folder may hold more documents than the ground truth has rows. Run only documents that have ground-truth rows. State how many documents run, and how many ground-truth rows have a value for the target field. If that count is zero, the run proves only "no regression on blanks" and says nothing about recall. Say so. (Case C is the same idea one level down: a pass on zero scored fields proves nothing.)

### 3. Parity
Before changing anything, reproduce the reported value on the deployed configuration using the original document. If you cannot reproduce it, you cannot claim a fix.

### 4. Stage 1: one plus one
Run **one** baseline and **one** candidate, interleaved in the same session. Read the target field, the per-document flips and the gates as far as one run can show them. If there is no improvement, or a gate fails obviously, stop and record a negative result. Do not spend more runs on a candidate that already failed.

One run per arm cannot show noise, so this stage cannot give a verdict. It can only reject.

### 5. Audit (no new runs)
Only a candidate that improved gets this step. Check without new runs: are the improved outputs real, not empty or shifted? Does the change contain document-specific wording? Which regressions do you expect? Write the expectations down before you see the full result.

### 6. Stage 2: the extra repeats
Only after an improvement **and** a passed audit: run two more baseline repeats and two more candidate repeats, so that you have 3 + 3 in total. Never launch all six at the start, and never start stage 2 automatically.

| Stage | Runs | Earned by | Can show |
|---|---|---|---|
| 1 | 1 baseline + 1 candidate | Nothing: always first | A clear failure; a first look at flips |
| Audit | 0 | An improvement in stage 1 | Whether the gain is real |
| 2 | +2 baseline, +2 candidate (3 + 3) | Improvement and a passed audit | The baseline spread, the gates, a verdict |

For a defect that code or a test can show (a rule, a crash), the repository's agent rule uses a lighter plan: a failing-then-passing test, one end-to-end run on the reported document and a small regression sample; repeats only for the parts that depend on the model.

### 7. Read in this order
1. Target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips.
2. Whole form: canonical accuracy and escaped HIGH-wrong.
3. Collateral damage, compared with the **spread of the baseline repeats** (the A/A check, page 7). It exists only after stage 2.
4. Latency mean and p95, retries, failures.
5. Name every document whose target field got worse, even when the aggregate improved.

### 8. Gates
Compare against the **worst** baseline run. Every candidate repeat must pass.

| Gate | Rule |
|---|---|
| Target recall | Not lost |
| Blank false positives | Not higher |
| Accuracy and HIGH precision | Not lower |
| HIGH coverage | Drop at most 2 points |
| Overall delta | At least -0.2 points |
| Escaped HIGH-wrong | Not higher |
| Regressions | Within the baseline noise |
| p95 latency | At most 25 percent higher |
| Retries | At most 5 percent |
| Failed documents | None |

A failed gate means the next lever, or an owner-accepted trade-off recorded in writing. An inconclusive result means measure more. The gate list is a repository rule (single copy in the metrics guide); the eKYC gates are a proposed baseline until a person tunes them.

### 9. The old bug cases, separately
The matrix reruns every promoted BU case after the frozen dataset and scores only the confirmed fields. Report that pass separately. No previously promoted case may get worse on its confirmed fields. After a promotion, read how many fields that pass scored: it must equal the number of confirmed fields (Case C).

## A gate verdict, worked (ILLUSTRATIVE numbers, not from a real run)

A candidate for one field on a form with 12 marked documents (one document is about 8 points). Three baseline and three candidate repeats.

| Check | Worst baseline | Candidate repeats | Result |
|---|---|---|---|
| Target field correct cells | 4 of 12 | 9, 9, 8 of 12 | pass |
| Blank false positives | 1 | 0, 1, 0 | pass (not higher) |
| Whole-form canonical accuracy | 0.938 | 0.945, 0.943, 0.946 | pass |
| HIGH coverage | 0.900 | 0.893, 0.897, 0.895 | pass (drop under 2 points) |
| Escaped HIGH-wrong (cells) | 13 (baseline 12, 13, 13) | 13, 15, 14 | **fail** in repeats 2 and 3 |
| Documents worse on the target field | n/a | 1 named, printed layout | write down |

Reading: the target improved and one gate failed. Before calling the candidate bad, ask whether any wording change moves escaped HIGH-wrong by itself. That is the A/A control of page 7 (Case AB). If the A/A shows the same shift, the failure is noise and the verdict is "inconclusive, measure more"; if not, it is a real cost and the owner decides.

## Why these design choices

| Choice | Reason |
|---|---|
| Worst baseline, not mean | A mean baseline hides a bad run. Beating the worst run is a stricter bar that is easy to explain. |
| Same session, back to back | Results drift between sessions (Case HN: the same hint scored 15 of 16, then 6 of 16 in a later session). |
| One-plus-one first | Most candidates fail. A single pass finds that out for a third of the cost of six runs. |
| Three repeats | Enough to see the spread and take a majority, not enough to estimate a variance well. Treat them as a guardrail. |
| Name every worse document | An aggregate can improve while specific documents break (Case B: the reported document was fixed, 7 of 13 release documents got worse). |
| Interleave arms | Conditions can change during a session. Interleaving spreads that effect over both arms. |
| A probe is not a fix | A probe that shows the model can read the value is a hypothesis (Case HO: 14 of 16 on the reported document, 3 of 5 release documents from 8 of 8 to 0 of 8). |

## Statistical honesty

- The gates are **guardrails**, not hypothesis tests. They are cheap and conservative, and they are tuned to our sample sizes.
- With many cells, some flip by chance. A flip that appears in the majority of repeats is a watch item. A cell that goes from right in every baseline repeat to wrong in every candidate repeat is a regression.
- Prefer effect size and named documents over p-values. Use an exact test only where the sample is a single document with many runs.
- When the failure class or cause is unclear, run a small probe: at least 8 runs per arm on one document, then an exact test (Fisher). A probe pass still needs the frozen-dataset A/B.
- Absence needs numbers. "0 of 60 after against 2 of 30 before" is a one-sided p of about 0.11 (Case I), so say what was shown and what stays open.

## When to stop iterating

Stop when canonical accuracy exceeds 95 percent, or when three consecutive, genuinely different approaches each gain less than 2 points. Repeating the same approach does not advance the streak. The iteration journal and the full rule are in the package "Form and Country Onboarding: From First Document to a Frozen Baseline" (page 6).

## Test levels, in one table

| Level | What | Not enough for |
|---|---|---|
| Contract smoke | One document: configuration, endpoint, response shape | Accuracy, parity, reports |
| Four-form matrix | Five documents per form per lane | Production distribution, approval |
| Controlled experiment | Same environment, immutable baseline, declared factors | DEV/UAT parity |
| Manager snapshot | Selected forms and lanes, then a package | Production approval |

Say which level you ran. A smoke test is not approval.

## Key takeaways

1. Stage the repeats: one baseline and one candidate first; the extra two each only after an improvement and an audit.
2. Compare with the worst baseline run and with the baseline's own spread, never with the mean.
3. Name every document that got worse, and report the old bug cases as their own pass.
4. A probe or a single-document pass is a hypothesis; a failed gate is an owner decision in writing, not a silent override.

---

Related: [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix E: Gate and Decision Rules]] | [[Appendix A: Templates]] | [[9. Live Demo: The Eval Trust Demo Repo]]

Navigation: Previous: [[5. Metrics and Denominators]] | [[Home]] | Next: [[7. Comparators, Scorers and the Noise Rules]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. Comparators, Scorers and the Noise Rules

# 7. Comparators, Scorers and the Noise Rules

Navigation: Previous: [[6. The Experiment Protocol]] | [[Home]] | Next: [[8. Case Studies: Numbers That Lied]]

---

**Time:** 8 minutes. Spend three minutes on the three comparisons (the table), three on the noise rules (A/A, contract, concurrency), two on reuse before rerun.
**Say this:** "Before two numbers can be compared, three things must be equal: what the word 'match' meant, how much the baseline moves by itself, and the conditions the runs ran under. If any of the three is unknown, the honest answer is 'not comparable', and that is a result, not a failure."

## Why a separate page

Page 5 defined the metrics and page 6 the order of work. Both quietly assume that a "match" means one thing and that two runs can be put side by side. Neither is automatic. This page lists the places where the assumption breaks and the rule for each.

## Three comparisons that all say "match"

| # | What is compared | Where it runs | Rule for a match | Used for |
|---|---|---|---|---|
| 1 | Primary reading against validator reading of the same document, in the **deployed service** | `app/pipeline/confidence/comparison.py` in the service repository | exact, canonical or normalised = HIGH; fuzzy (token-sort ratio at or above 85) or no match = LOW; both empty = HIGH | The HIGH/LOW label customers see |
| 2 | The same two readings, in the **experiment confidence scorer** | `confidence/scorer.py` in the experiment package | exact or canonical = HIGH; everything else = LOW (no normalised tier, no kana folding, no time-of-day rules) | HIGH/LOW labels in experiment runs |
| 3 | Prediction against **ground truth**, in the evaluation policy | `evaluation/policies.py` | Reports exact, canonical, normalised and fuzzy flags; the decision metric counts **canonical** | Correctness: `quality.canonical_micro`, `confidence.high_precision`, escaped HIGH-wrong |

Two consequences:

1. **Canonical decides correctness in an experiment.** Exact, normalised and fuzzy are diagnostics. The guide says never to call a field wrong from an exact mismatch alone.
2. **The service and the experiment scorer disagree on one tier.** A pair that differs only in case, spacing or listed punctuation is HIGH in the deployed service and LOW in the experiment scorer. Until the two are reconciled, write down which comparator produced the labels and never compare labels from one against labels from the other. The full story, with synthetic pairs, is on page 3 and page 4 of the package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk". This package only keeps the rule.

An older sentence in our notes said that all three match types count as correct (Case HA). That is true of the service comparator (row 1) and false of the experiment scorer and of ground-truth correctness (rows 2 and 3). The code wins.

### What canonical means is a policy, not a constant

The evaluation policy for a form carries the settings that change what "canonical" accepts: `canonical_name_fields` (internal whitespace ignored), `canonical_middledot_fields` (middle-dot variants unified), `gt_skip_columns` (fields never scored), and the fuzzy thresholds. A different policy is a different scorer. That is why the policy hash is one of the comparability checks below.

### Lists are compared as items

If the API returns a field as a list, the scorer splits both the prediction and the ground truth with the service separators before comparing, so a list is never wrong only because of its shape (Case AQ: list fields returned correctly but scored as text). When a field looks wrong, rule out a scoring artifact before touching the pipeline. The same habit saves time for width-only differences: both readings are already equal after normalisation, so the real cause of that LOW was elsewhere, in recognition (Case S).

## The noise band and the A/A control

Two runs of the same configuration on the same data differ. The size of that difference is the **noise band**, and a change smaller than the band is not a result.

| Term | Meaning | How to get it |
|---|---|---|
| Baseline spread | The range of a metric across the baseline repeats (for example escaped HIGH-wrong 12, 13, 13) | Stage 2 of page 6: 3 baseline repeats |
| A/A check | Judging collateral changes against that spread | Read after stage 2 |
| A/A control | A candidate arm that should change nothing, for example an edit to an unrelated row | Run when you doubt the noise level or when the candidate is a wording edit |
| Cell consistency | Per cell across repeats: share of repeats that agree with the majority value | `scripts/run/run_variance.py` |

**Case AB (one case).** An A/A control on a whole-page prompt, a reword of an unrelated row, gave escaped HIGH-wrong of 14, 14 and 17 against 12, 13 and 13 for the three baseline repeats. Any prompt edit moved HIGH-wrong into that range, so prompt-only gates on this form need an A/A control next to them. The notes of the same form add that unrelated fields flipped in 3 of 4 prompt variants (at temperature 0), and that baseline repeats differed on 5 fields without any change. Lesson: judge a change against 3 baseline repeats, never against one.

`run_variance.py` takes one run JSON per repeat (`--run-json`, repeatable; each file needs a run id and a documents object), optional `--field` names and an output folder. It writes `variance_report.json`, `variance_summary.json` and three CSVs (detail, per field, per document). A cell is graded by consistency: 100 percent agreement is HIGH, 80 percent or more MEDIUM, lower LOW. Do not confuse this grade with the service's HIGH/LOW: it measures agreement between repeats, not between two readers. `repeat_condition.py` plans and runs repeats of one condition (`--repeat-count`, default 3; `--skip-repeats`; `--dry-run`; `--aggregate`).

## The execution contract and the two kinds of "no verdict"

Two runs are comparable only when the conditions that change results are equal. The metrics guide lists the execution contract: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort. Latency is comparable only with an identical contract; otherwise report **not comparable**. The matrix plan records four of these items in its metadata (parallel, document concurrency, request timeout, maximum retries). Check the rest in the run's configuration; do not assume them.

The workbench checks a pair of runs on six identities and returns one of three statuses:

| Check | What must be equal |
|---|---|
| `form` | Same form |
| `dataset_release` | Same dataset release (with `form`, this is the identity scope) |
| `evaluation_hash` | Same evaluation definition |
| `document_set_hash` | Same documents |
| `field_policy_hash` | Same field policy |
| `execution_contract_hash` | Same execution contract |

| Status | When | What you may say |
|---|---|---|
| `PASS` | All six present and equal | The pair can be compared |
| `NOT_COMPARABLE` | All present, at least one differs | The numbers measure different things. Say so; do not subtract them |
| `UNAVAILABLE` | At least one is missing or empty | We cannot tell. A missing identity is never treated as equal |

`UNAVAILABLE` wins when both apply: a missing check hides a mismatch, so the status stays "cannot tell". The same idea runs through the metrics: missing ground truth is unavailable, never zero.

**Case Q (one case).** A model or settings change on another service was read once per warm container, so the arm never ran the new model. The effective value in the runtime log, not the intended value, goes into the identity. **Case AU** is the input twin: the evaluation harness rendered images larger than production did, so a gain on the harness was not a gain on the service. Parity of inputs belongs to the contract too.

## The concurrency rule

| Setting | Rule | Source |
|---|---|---|
| Baseline document concurrency | 1. The controlled manager matrix refuses any other value | Experiment guide; `run_factor_matrix.py` |
| Concurrency above 1 | Load evidence, not a baseline: record it beside the latency | Experiment guide |
| Validator-only runs | Cap at 3; 6 hung once | Project note (Case CS) |

**Case CS (one case).** A validator-only run hung at concurrency 6. The working rule became a cap of 3. A cap is a safety setting, not a speed claim: a latency measured at 3 is not comparable with one measured at 1.

## The per-document check

An aggregate hides who paid for it. After every comparison, list the documents whose target field got worse, with a class (whitespace, dropped, substituted, extra, empty). The paired analysis keeps outcome counts per field and per document for exactly this reason. **Case AG (one case):** correct reads on the main test rose from 12 or 13 to 19 of 21, and one printed-layout document got worse; the release shipped with that regression accepted in writing. Page 6 holds the rule; this page holds the habit: no verdict without the list.

## Reuse before rerun

Runs cost time and provider load, and a rerun in a different session is a different experiment (Case HN, page 6). Before launching any arm, look for an existing one:

1. Find the run ids in the case record, or list runs by the ticket tag with the tracking client (never open the tracking database file directly) or with `ticket_runs_summary.py`.
2. Arms are told apart by the dataset-version label and the role tag (baseline or candidate). Per-document results and `field_summary.json` are artifacts of the run: read them there for per-cell comparisons.
3. Rerun only when no arm exists, or when its dataset version, code commit or configuration differs from what the comparison needs. Say why in the case.
4. Never search scratch folders: they are cleaned, and they hold nothing after a day.

**Case HP (one case, from our working notes).** A comparison needed an older arm. The search went to scratch folders, which are cleaned, and a small arm was rerun although the tracking store already held it. The rerun was wasted work. Look in the store first, and label every new run so it can be found later.

## Key takeaways

1. Write down which comparator made the labels: the service accepts exact, canonical and normalised as HIGH; the experiment scorer accepts exact and canonical; correctness against ground truth counts canonical.
2. Judge a change against the baseline's own spread, and add an A/A control when the candidate is a wording edit.
3. Compare runs only when all six identities are present and equal: `NOT_COMPARABLE` means different, `UNAVAILABLE` means unknown, and neither is a pass.
4. Treat concurrency above 1 as load evidence, cap validator runs at 3, and never compare latencies across contracts.
5. List every worse document, and look in the tracking store before you rerun anything.

---

Related: [[6. The Experiment Protocol]] | [[5. Metrics and Denominators]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Gate and Decision Rules]] | package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4) | package "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing"

Navigation: Previous: [[6. The Experiment Protocol]] | [[Home]] | Next: [[8. Case Studies: Numbers That Lied]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Numbers That Lied

# 8. Case Studies: Numbers That Lied

Navigation: Previous: [[7. Comparators, Scorers and the Noise Rules]] | [[Home]] | Next: [[9. Live Demo: The Eval Trust Demo Repo]]

---

**Time:** 10 minutes. Tell three or four cases in full (A, B, C and AP make a good set) and point to the index for the rest.
**Say this:** "In every case here the number was wrong because the measurement was wrong, not because the model was. Each time one recorded check would have shown it: a ledger, a gate with named documents, a scope count, a pinned version. None of those checks was clever. They were bookkeeping."

Cases are told by letter, without tickets, hosts, document values or job ids. Facts come from the repository, the dataset ledgers and the project notes at the time of writing. Some counts are rounded ("about 40"). Where a figure is from one case only, the case says so.

## Case A: the label that became a rule

- **Symptom.** The form-title field was LOW on every local result of a medical form. The match type was fuzzy every time.
- **Cause.** The ground truth carried a one-character typo in the title on every row. A `pin_by_pattern` rule in the deployed profile had been written from that ground truth and rewrote the extracted title to the wrong label. The validator read the image correctly, so the two values differed by one character, fell to a fuzzy match, and fuzzy is LOW by design.
- **Chain.** wrong ground truth, wrong post-processing rule, forced wrong value, LOW confidence.
- **Fix.** First, a new frozen ground-truth version fixed the label: one `replace_exact` change record, an exact count (44 rows), confirmed by an owner rule while the BU reply was pending. The record names a pipeline probe as evidence; a probe alone cannot freeze a version. Then BU said the title was not needed: the pin was removed and a later version dropped the column (`drop_column`).
- **Result (one case).** The pin removal was tested as an A/B with 3 baseline and 3 candidate repeats over about 40 documents: title HIGH went from 0 to all of them, no document worse.
- **Rule.** A wrong label can propagate into configuration. Check the profile whenever ground truth changes. A fix to ground truth is a new version, not an edit.
- **What would have caught it.** Reading a LOW rate of 100 percent on one field as a question about the label, and checking every rule that carries a literal value against the image rather than against ground truth (series guidance, not a repository rule).

## Case B: the fix that fixed one document

- **Symptom.** A model switch for the second lane read the reported document 3 of 3 times with HIGH confidence.
- **Cause.** On the full release (13 documents, 3 baseline and 3 candidate repeats) the target field got worse on 7 of 13 documents. Four went from 3 of 3 to 0 of 3. Escaped HIGH-wrong rose from a range of 3 to 6 up to 8 to 12, and p95 latency from 27.5 s to 35.6 s.
- **Result.** The gate failed and nothing shipped (the project notes also record that the model change was not permitted).
- **Rule.** A pass on the reported document proves nothing about the rest. Check every document.
- **What would have caught it.** The protocol of page 6: stage 2 and the per-document list show the damage that a run on the reported document alone cannot.
- **Omitted figure.** An older version of this page quoted a canonical accuracy move of 0.91 to 0.90 for this case. We could not source it from the project notes, so it is omitted.

## Case C: the test that measured nothing

- **Symptom.** The BU regression case passed.
- **Cause.** The form's evaluation policy skipped the two fields BU had confirmed. The BU pass scored **zero** fields on the broken build and on the fix. The case could never fail, so it protected nobody.
- **Fix.** The confirmed fields were removed from the skip list, after asking the owner, because that also changes the scoring of the frozen release. The case was then proved to work: on the old build it must show a blank false positive or a miss, on the fix it must not.
- **Rule.** The promotion tool now refuses a confirmed field that the policy skips, with the message that the case would score 0 fields. The ledger refuses a change to such a field for the same reason. After every promotion, read how many fields the BU pass scored: it must equal the number of confirmed fields.
- **What would have caught it.** A regression test needs its own regression test: a run on the known-bad build.

## Case AP: the release copy that was older

- **Symptom.** Correct output was scored wrong for a field.
- **Cause.** The release's copy of the ground truth lacked fields added to the frozen dataset later, so the answer side of that cell was blank.
- **Fix.** Pin the newest frozen version from the lineage, with its hash and counts. The case tooling now warns when a plan pins an older version, and `case.py validate` fails until the owner's choice is recorded as a `dataset_version` decision. The manager snapshot runner stops when a newer frozen version exists, unless `--accept-release-ground-truth` is passed and the reason is written in the review note.
- **Rule.** Never choose a dataset by name, date or memory (Case BI: the same mistake, plus a swapped pin format that blinded the check). Search for stale pins after each new frozen version.

## Case AG: the average that hid one document

- **Symptom.** A second-lane crop with generic hints raised correct reads on the main test from 12 or 13 to 19 of 21. Blank false positives stayed at 0 and the other metrics were unchanged.
- **Cause.** The per-document list showed one document with a different printed layout that got worse: its table sat at a different height than the crop assumed.
- **Result.** The gates passed with an accepted trade-off. The owner accepted the regression in writing; no approval was claimed.
- **Rule.** Print the per-document list before any PASS. Name the document and its failure class.

## Case AQ: lists scored as text

- **Symptom.** Fields that the API returns as lists were scored as text, as the case notes record.
- **Cause.** Ground truth keeps the pipeline text; the API returns a list. Compared as raw values, a correct list is a mismatch.
- **Fix.** The scorer now splits both sides with the service separators before comparing, so shape alone never makes a cell wrong (the comment in the policy code says the same).
- **Rule.** Rule out a scoring artifact first, then touch the pipeline.

## Case O: a ledger that took the new columns

- **Symptom.** A field mixed a date with a "not scheduled" text; ground truth had to gain columns without customer values entering git.
- **Fix (ledger version, frozen on an owner rule).** `add_column` for a new checkbox field (header only); `fill_from_file` for the few documents where the box is marked, from a git-ignored source file whose name, hash and cell count are recorded; `drop_column` and `add_column` to rebuild the old field as date-only; `replace_from_file` for three birth-date cells written in era shorthand and converted to ISO.
- **Rule.** Values live in git-ignored source files. The ledger records names, hashes and counts. Every change needs a user decision in the case and a confirmation level.

## Case I: how much does "zero" prove?

- **Symptom.** An intermittent validator-only suffix appeared on 3 of 40 real jobs (2 of 30 on DEV, 1 of 10 on UAT) and could not be shown by a local run.
- **Fix.** A shared prompt change, checked on real jobs: 0 of 60 in the first environment and 0 of 10 in the next.
- **Reading.** 2 of 30 before against 0 of 60 after is a one-sided p of about 0.11 (computed from those counts). The owner accepted it as sufficient. State the counts and the p-value, and say what stays open.

## Case R: two truths for one document

- **Symptom.** On one release document the frozen ground truth and a human evaluation disagreed on one handwritten character.
- **Fix.** The frozen file was not edited. The owner's reading was recorded as a decision and the document counts as an accepted regression against ground truth, while a second-lane crop read the owner's version in 3 of 3 runs.
- **Rule.** Ground truth changes by a new version with a confirmation; disagreement is recorded as a decision, not fixed in place.

## Smaller stories (one line each)

| Case | Lesson |
|---|---|
| S | A width-only difference is already equal after normalisation, so the real cause of a LOW was recognition. No rule shipped. |
| AB | An A/A control showed escaped HIGH-wrong moving with any prompt edit (14, 14, 17 against 12, 13, 13). Page 7. |
| HN | The same hint scored 15 of 16, then 6 of 16 in a later session on one document. Compare only within one session. Page 6. |
| HO | A diagnostic probe took the reported document from 0 of 16 to 14 of 16 and 3 of 5 release documents from 8 of 8 to 0 of 8. A probe is a hypothesis. Page 6. |
| HP | An older arm was searched for in cleaned scratch folders and rerun although the tracking store held it. Look in the store first. Page 7. |
| HA | A note said exact, canonical and normalised all count as correct; true of the deployed comparator only. Page 7. |
| W | A validator model upgrade lowered the LOW rate with the gates passed. Told in the package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk". |
| X | Full-width against half-width characters were fixed by a deterministic rule, not by wording. See the package "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First". |
| Q | A settings change was read once per warm container: the arm never ran the new model. Check the effective value. Page 7. |
| AU | The harness rendered images larger than production did. Input parity belongs to the contract. Page 7. |
| CS | A validator-only run hung at concurrency 6; the rule is a cap of 3. Page 7. |

## Who should care about which case

| Reader | Cases | Question to ask |
|---|---|---|
| Director or manager | B, AG, AP | "Which documents paid for this gain, and which version is this?" |
| PM or BU liaison | C, A, O | "How many fields did the regression case score, and who confirmed the label?" |
| AI engineer | HN, HO, I | "Was the comparison in one session, and how much does zero prove?" |
| QA or auditor | C, AQ, R | "Can this test fail, is the scorer artefact ruled out, and where is the decision recorded?" |

## Case index

Every letter used on pages 1 to 10, with the one-line story and the pages. Pages are page numbers; Home is `Home`; `A7` is Appendix G. The master registry of letters lives in the series kit.

| Letter | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | 1, 2, 4, 8, 10 |
| AB | An A/A control: rewording an unrelated row moved escaped HIGH-wrong | 1, 6, 7, 8 |
| AG | The aggregate gain hid one printed-layout regression; accepted in writing | 1, 7, 8, 10 |
| AP | The release copy of ground truth lacked later fields; correct output scored wrong | 1, 2, 8, 10 |
| AQ | List fields returned as lists but scored as text | 5, 7, 8 |
| AU | The harness rendered images larger than production | 1, 2, 7, 8 |
| B | A fix passed the reported document and made 7 of 13 release documents worse | 1, 6, 8, 10 |
| BI | The "newest dataset" was chosen by name, date or memory | 1, 3, 4, 8 |
| C | A regression case scored zero fields because the policy skipped them | 1, 3, 6, 8, 10 |
| CS | Validator-only run hung at concurrency 6; cap of 3 | 7, 8 |
| DG | A name-spacing convention of the ground truth was handled by an evaluator rule, not by post-processing (a letter from the onboarding package) | 5 |
| HA | A note said all three match types count as correct; true of the service comparator only | 1, 2, 5, 7, 8 |
| HB | One document reported on two tickets, promoted per field so it is run and counted once | 3 |
| HN | The same hint scored 15 of 16, then 6 of 16 in a later session | 6, 7, 8 |
| HO | A probe fixed the reported document and broke 3 of 5 release documents | 6, 8 |
| HP | An older arm was rerun although the tracking store held it | 7, 8 |
| I | Intermittent suffix; 0 of 60 after against 2 of 30 before | 6, 8 |
| O | Ground-truth columns added through ledger operations | 4, 8 |
| Q | A settings change was read once per warm container; the arm never ran the new model | 7, 8 |
| R | Frozen and reviewed truth disagree on one document; decision recorded | 4, 8 |
| S | A width-only difference was already equal after normalisation | 5, 7, 8 |
| W | A validator model upgrade lowered the LOW rate with the gates passed | 8 |
| X | Width characters fixed by a deterministic rule, not by wording | 8 |

## Key takeaways

1. In every case the measurement was wrong before the model was: a label, a skip list, a stale copy, a scorer, a session.
2. Each failure was caught or would have been caught by a recorded check: a ledger record, a named-document list, a scored-field count, a pinned version.
3. The checks are bookkeeping, not cleverness. The cheapest is to say which version, which comparator and how many repeats next to every number.
4. A passed gate with an accepted trade-off is a decision with a name and a date, not a quiet override.
5. Where a case ends with an unknown, write the unknown.

---

Related: [[1. Why Our Numbers Cannot Be Trusted]] | [[4. Ground Truth Governance]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Comparators, Scorers and the Noise Rules]] | [[Home]] | Next: [[9. Live Demo: The Eval Trust Demo Repo]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Live Demo: The Eval Trust Demo Repo

# 9. Live Demo: The Eval Trust Demo Repo

Navigation: Previous: [[8. Case Studies: Numbers That Lied]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Every claim in this series is one idea: a number needs an identity, and a gate needs to know the noise. Here is that idea as a small folder of Python with no network and no customer data. I will show the same predictions scoring 0.77 and then 0.97 because one label changed, eight shortcuts that the ledger refuses, three reasons the gate refuses to compare two sets of runs, and a candidate that fixes the reported document and still fails because it names every document it hurt. Everything you see is invented."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every document, vendor, amount, ticket id (`TKT-n`), reference, hash and number is invented; nothing talks to a tracker, a cloud account, a model or the real ledger, and there are no dates or random state.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from a scratch copy of the demo folder (no network, standard library only). The first line of every real output, `SIMULATION: every value here is synthetic and invented; nothing is real data.`, is left out below to save space; long outputs say "excerpt" where lines are left out. A line `[exit N]` appears only when the exit code is not 0. The same commands are captured in full in the demo's `EXPECTED_OUTPUT.md`, which the tool `capture_expected.py --check` keeps current.

Three kinds of statement are marked in the demo, as in the rest of the series:
- **Repository rule or behaviour**: copied from the real code that we read: the seven ledger operations, the three confirmation levels the ledger knows (`bu`, `owner_rule`, `pipeline_probe`), the rule that a frozen version never changes and that a `pipeline_probe` alone cannot freeze, the newest-frozen pin rule, the six comparability items and the verdicts `NOT_COMPARABLE` and `UNAVAILABLE`, the canonical comparison used for correctness, and the majority-vote stability classes.
- **Series guidance**: worst-baseline gating, the baseline's own spread as the noise allowance, naming every worse document, the separate BU pack, and the staged repeats (1 plus 1, then 3 plus 3).
- **Demo choice**: the invented invoice form, the allowed public fields, the exit codes, the gate thresholds in `gates.json`, the five scenarios, and the words `LOAD`, `WORSE` and `watch`. In the real procedure the final gate call is a recorded human review with the same evidence.

## What the demo is

A small toolkit (Python standard library only, Python 3.12 or later) that makes four ideas of the framework runnable:

| Idea | Tool | Page of this series |
|---|---|---|
| A ground-truth version is its parent plus recorded change records | `tools/ledger.py` | [[4. Ground Truth Governance]] |
| The newest frozen version is the default pin | `tools/pin.py` | [[4. Ground Truth Governance]] |
| A number carries its identity; a missing item is `UNAVAILABLE`, never "same" | `tools/comparability.py`, `tools/abgate.py score` | [[2. Core Idea: A Number Needs an Identity]], [[7. Comparators, Scorers and the Noise Rules]] |
| Gate against the worst baseline repeat, with the baseline spread as the noise allowance; name every worse document | `tools/abgate.py gate`, `tools/variance.py` | [[6. The Experiment Protocol]], [[7. Comparators, Scorers and the Noise Rules]] |

Supporting tools: `tools/synth.py` (synthetic ground truth, local sources and simulated runs, seeded), `tools/common.py` (hashing, two-row-header CSV, normalisation), `tools/capture_expected.py` (writes or checks `EXPECTED_OUTPUT.md`) and `tools/check_parity.py` (read-only comparison with the real code). The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]]; where each piece sits in production is in [[Appendix H: Demo Repo Location and Mapping to Production]].

## The layout

```
eval_trust_demo/
  README.md
  EXPECTED_OUTPUT.md          real output of 79 commands, captured by capture_expected.py
  gates.json                  gate settings (noise tolerance, coverage drop, latency limit, skip columns)
  .gitignore                  generated folders are not versioned
  tools/
    common.py  synth.py  ledger.py  pin.py  comparability.py
    variance.py  abgate.py  capture_expected.py  check_parity.py
  tests/test_demo.py          128 tests
```

Generated when you run the commands (git-ignored): `datasets/`, `runs/`, `cases/`, `local_sources/`, `.synth/`. The data: 60 invoice documents with five fields, a ground truth `v1.0` with a deliberate typo in `docTitle` on every row, and three scoped BU cases.

## Setup (1 minute, before the audience arrives)

Work in a scratch copy so the package stays clean:

```
W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W
python3 -B -m unittest discover -s tests       # 128 tests, about 9 seconds
python3 -B tools/capture_expected.py --check   # PASS when EXPECTED_OUTPUT.md is current
D=datasets/invoice_demo
```

The two checks print `OK` and `PASS`. Then generate the world:

```
$ python3 -B tools/synth.py data --root .
wrote 60 documents (v1.0 with a typo in docTitle) and 3 scoped BU cases
$ python3 -B tools/synth.py source --root .
wrote local_sources/tax_ids.csv (50 filled, 10 blank) and tax_ids_corrected.csv (5 values)
$ python3 -B tools/ledger.py list --dataset-dir datasets/invoice_demo
version  status   parent   tickets
v1.0     legacy   -        -  <- newest frozen
$ python3 -B tools/synth.py runs --root . --scenario aa_noise
wrote 6 runs under runs/aa_noise (concurrency 1)
```

Say: "Sixty invoices, three BU cases, six simulated runs: three baseline repeats and three candidate repeats that are identical to the baseline, which is the A/A control. Version `v1.0` is a legacy root: it has no ledger, so it is read-only history."

## Moment 1: the same predictions, two scores (2 minutes)

Score one run on the legacy ground truth:

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.0 \
  --run baseline_r1
scored baseline_r1: accuracy 0.7700 on v1.0 (485ec372)
```

Say: "The model did not change. The label is wrong on 60 cells." Now fix the label the governed way. First the ledger refuses a change nobody decided:

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.0 --to v1.1
created draft v1.1 from v1.0
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle \
  --op replace_exact --expect-changed 60 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'typo on every row' --from-value INVOCE \
  --to-value INVOICE
ERROR: no user decision 'title_typo' recorded for TKT-2 (decision not found or not decided by the user; run `decide` first)
[exit 1]
```

Record the user's decision, then the change is accepted. `apply` rebuilds the ground truth from the parent and refuses a count that differs from the expected one, and `freeze` pins both hashes:

```
$ python3 -B tools/ledger.py decide --ticket TKT-2 --key title_typo \
  --choice 'fix the title on every row'
recorded decision 'title_typo' for TKT-2 (decided by user)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle \
  --op replace_exact --expect-changed 60 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'typo on every row' --from-value INVOCE \
  --to-value INVOICE
recorded TKT-2-1 (replace_exact on docTitle, expect 60)
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.1
applied 1 change(s), changed cells per change [60]; gt sha256 67da4ac7124f
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
ok   v1.0 (legacy)
ok   v1.1 (draft)
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.1 \
  --approved-by reviewer
froze v1.1, approved by reviewer
```

Score the same run again, then read the changelog:

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.1 \
  --run baseline_r1
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
$ python3 -B tools/ledger.py log --dataset-dir datasets/invoice_demo
v1.0 [legacy]
v1.1 [frozen] parent=v1.0
  TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo
```

Say: "0.7700 became 0.9667 and the hash in brackets changed. The pipeline did not change. 20 points were a wrong label, and the change has a record: who decided, how many cells, which confirmation. Page 2 quotes these two numbers." The hash prefix is the identity: a score line without it is not a number you can compare.

## Moment 2: the ledger says no (1 minute 30 seconds)

Eight refusals in all, each a rule from page 4 enforced by code instead of by memory: the missing decision was in Moment 1, the customer-data field is in Moment 3, and six are here (four run live, two on disposable copies). Exit code 1 means "a rule was violated".

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op set_if_blank \
  --expect-changed 1 --confirmation-kind owner_rule --confirmation-ref owner-rule \
  --reason 'demo change' --value INVOICE
ERROR: v1.1 is frozen and cannot change; create a child version
[exit 1]
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.0 --to v1.2
ERROR: v1.0 already has child v1.1; the chain is linear, build on the newest version
[exit 1]
```

A decision that the agent recorded does not count (the demo takes a `--decided-by` label; only `user` is accepted; who really typed it is not proved):

```
$ python3 -B tools/ledger.py decide --ticket TKT-3 --key title_typo --choice 'fix it' \
  --decided-by agent
recorded decision 'title_typo' for TKT-3 (decided by agent)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-3 --trigger gt_error --decision-key title_typo --field docTitle \
  --op replace_exact --expect-changed 60 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'demo change' --from-value INVOCE --to-value INVOICE
ERROR: no user decision 'title_typo' recorded for TKT-3 (decision not found or not decided by the user; run `decide` first)
[exit 1]
```

A hand edit to the frozen ground truth is caught, because `verify` rebuilds the file from the parent and the change list and compares three hashes. The demo applies the edit with `printf`; after the undo, `verify` is clean again:

```
$ printf x >> datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv    # a hand edit
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
ok   v1.0 (legacy)
FAIL v1.1 (frozen)
ERROR: verify failed:
  ground truth is not reproducible from parent + changes (hand edit or stale): run apply
  manifest ground-truth hash does not match ground_truth.csv
  frozen ground-truth hash mismatch: the version was modified after freezing
[exit 1]
$ cp datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv.bak datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv    # undo the hand edit
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
ok   v1.0 (legacy)
ok   v1.1 (frozen)
```

Two more refusals need a disposable copy of the legacy root (`cp -R datasets/invoice_demo/versions/v1.0 datasets/probe_demo/versions/v1.0`, then `new`, `add-change`, `apply` or `freeze` with `--dataset-dir datasets/probe_demo`); they are moments 11 and 12 of `EXPECTED_OUTPUT.md`. The lines below were run for this page on such copies:

| Try | Message (real output) |
|---|---|
| A wrong expected count (59 instead of 60), then `apply` | `ERROR: TKT-2-1: expected 59 changed cells, would change 60` (nothing is written) |
| `freeze` when the only confirmation is `pipeline_probe` | `ERROR: cannot freeze: ['TKT-2-1'] rest on pipeline_probe only; need bu or owner_rule confirmation` |

The probe-only line shows the confirmation levels: `bu` and `owner_rule` can freeze; `pipeline_probe` is evidence, not a decision.

## Moment 3: seven operations, one counted change each (1 minute)

The ledger knows seven operations (`set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`). `set_if_blank` appears above only as a refusal: it fills blank cells of a public field. The other five run here. `fill_from_file` records the file NAME and its SHA-256, never the values; the values stay in a local file that is not versioned.

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.1 --to v1.2
created draft v1.2 from v1.1
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field vendorName \
  --op set_if_blank --expect-changed 1 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'demo change' --value X
ERROR: field 'vendorName' is not public: values of customer-data fields must not reach the ledger (allowed: ['currency', 'docTitle']); use add_column plus fill_from_file with a local source file
[exit 1]
```

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 \
  --ticket TKT-2 --trigger schema_change --decision-key title_typo --field taxId --op add_column \
  --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule \
  --reason 'demo change' --label 'Tax id'
recorded TKT-2-1 (add_column on taxId, expect 60)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 \
  --ticket TKT-2 --trigger bu_rule --decision-key title_typo --field taxId --op fill_from_file \
  --expect-changed 50 --confirmation-kind bu --confirmation-ref ref-1 --reason 'demo change' \
  --source local_sources/tax_ids.csv
recorded TKT-2-2 (fill_from_file on taxId, expect 50)
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.2
applied 2 change(s), changed cells per change [60, 50]; gt sha256 1ad78c1fd2df
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.2 \
  --approved-by reviewer
froze v1.2, approved by reviewer
```

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.2 --to v1.3
created draft v1.3 from v1.2
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field taxId \
  --op replace_from_file --expect-changed 5 --confirmation-kind bu --confirmation-ref ref-1 \
  --reason 'demo change' --source local_sources/tax_ids_corrected.csv
recorded TKT-2-1 (replace_from_file on taxId, expect 5)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 \
  --ticket TKT-2 --trigger policy_change --decision-key title_typo --field memo --op drop_column \
  --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule \
  --reason 'demo change'
recorded TKT-2-2 (drop_column on memo, expect 60)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 \
  --ticket TKT-2 --trigger policy_change --decision-key title_typo --field FileName \
  --op keep_documents --expect-changed 51 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'demo change' --value DOC_00
recorded TKT-2-3 (keep_documents on FileName, expect 51)
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.3
applied 3 change(s), changed cells per change [5, 60, 51]; gt sha256 632943f40369
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.3 \
  --approved-by reviewer
froze v1.3, approved by reviewer
```

```
$ python3 -B tools/ledger.py log --dataset-dir datasets/invoice_demo
v1.0 [legacy]
v1.1 [frozen] parent=v1.0
  TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo
v1.2 [frozen] parent=v1.1
  TKT-2-1 schema_change taxId add_column n=60 confirmed=owner_rule(owner-rule) decision=title_typo
  TKT-2-2 bu_rule taxId fill_from_file n=50 confirmed=bu(ref-1) decision=title_typo
v1.3 [frozen] parent=v1.2
  TKT-2-1 gt_error taxId replace_from_file n=5 confirmed=bu(ref-1) decision=title_typo
  TKT-2-2 policy_change memo drop_column n=60 confirmed=owner_rule(owner-rule) decision=title_typo
  TKT-2-3 policy_change FileName keep_documents n=51 confirmed=owner_rule(owner-rule) decision=title_typo
```

Say: "Each line is one change: the ticket, the trigger, the field, the operation, the exact count of cells it touched, the confirmation and the decision key. 60, 50, 5, 60, 51: apply refused anything else."

## Moment 4: the newest-frozen pin check (45 seconds)

Three frozen versions now descend from `v1.0`. A plan that still pins `v1.0` is a problem until the user's decision with the key `dataset_version` is recorded:

```
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.0
PIN PROBLEM: plan pins invoice_demo:v1.0 but newer frozen version(s) exist: v1.1, v1.2, v1.3; show them to the user and record the decision with: ledger.py decide --ticket <T> --key dataset_version ...
[exit 1]
$ python3 -B tools/ledger.py decide --ticket TKT-9 --key dataset_version \
  --choice 'stay on v1.0 for this ticket'
recorded decision 'dataset_version' for TKT-9 (decided by user)
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.0 \
  --ticket TKT-9
PIN OK: invoice_demo:v1.0 is older than v1.1, v1.2, v1.3, and the decision 'dataset_version' is recorded
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.3
PIN OK: no newer frozen version descends from invoice_demo:v1.3
```

Say: "The check proves a decision exists, not what it chose. It fires only for a frozen descendant; drafts and unrelated branches are ignored." In production the check runs from the ticket tool; here it is a plain command.

## Moment 5: three verdicts for "not the same" (1 minute 30 seconds)

The scenarios write three baseline and three candidate repeats, each with an invented execution contract (model label, prompt label, image resolution, concurrency):

```
$ python3 -B tools/synth.py scenarios
good_fix         Candidate fixes the BU document and leaves everything else alone.
bu_only_trap     Candidate fixes the BU document but quietly hurts eight other documents and an older BU case.
aa_noise         Candidate is IDENTICAL to baseline (an A/A control). Shows how much numbers move by chance.
latency_regress  Candidate fixes the BU document but is about 60 percent slower.
contract_drift   Candidate behaves like baseline but ran with a lower image resolution (a different execution contract).
```

First, the candidate ran at a lower image resolution. The scores look fine, the arms were not measured the same way:

```
$ python3 -B tools/synth.py runs --root . --scenario contract_drift
wrote 6 runs under runs/contract_drift (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/contract_drift \
  --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9867 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9633 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9600 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/contract_drift --target vendorName
  baseline_r1: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  baseline_r2: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  baseline_r3: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
NOT COMPARABLE: execution_contract_hash mismatch
[exit 2]
```

Second, three baseline repeats are scored against `v1.0` and the candidate repeats against `v1.1` (generate the `good_fix` scenario, score it on `v1.1`, then score the baseline again on the old version):

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
wrote 6 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.0 \
  --run baseline_r1 --run baseline_r2 --run baseline_r3
scored baseline_r1: accuracy 0.7767 on v1.0 (485ec372)
scored baseline_r2: accuracy 0.7833 on v1.0 (485ec372)
scored baseline_r3: accuracy 0.7733 on v1.0 (485ec372)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
  baseline_r1: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  baseline_r2: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  baseline_r3: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
NOT COMPARABLE: dataset_release mismatch, document_set_hash mismatch; runs were scored against different ground truth; arms are never compared across versions
[exit 2]
```

Third, runs without an execution contract (older runs). The gate does not guess:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix --no-contract
wrote 6 runs under runs/good_fix without an execution contract
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
  baseline_r1: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  baseline_r2: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  baseline_r3: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract unavailable
UNAVAILABLE: execution_contract_hash unavailable; a missing item is never treated as 'same', so the arms cannot be called comparable (score again, or rerun with an execution contract)
[exit 3]
```

Say: "Three lines, three different exit codes. 2 means two things were measured differently. 3 means we cannot tell, because an item is missing; a missing item is never the same as an equal item." The six items compared are the form, the dataset release, the evaluation hash, the document set, the field policy and the execution contract. A missing item wins over a mismatch.

## Moment 6: the gate names the documents (2 minutes)

First the trap: the candidate fixes the reported document, hurts other documents and an older BU case.

```
$ python3 -B tools/synth.py runs --root . --scenario bu_only_trap
wrote 6 runs under runs/bu_only_trap (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/bu_only_trap \
  --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9633 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9433 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9733 on v1.1 (67da4ac7)
```

```
$ python3 -B tools/abgate.py gate --runs runs/bu_only_trap --target vendorName
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                 0.8833       0.05       0.85  PASS
blank_false_positive_not_higher        0.0256     0.0256     0.0256  PASS
accuracy_not_lower                     0.9633       0.02     0.9433  FAIL
high_precision_not_lower                0.996      0.004     0.9925  PASS
high_coverage_drop_le_2pts             0.8433     0.0767       0.86  PASS
escaped_high_wrong_not_higher          0.0033     0.0033     0.0067  PASS
overall_delta_ge_-0.2pts                    -     -0.022    -0.0122  PASS
no_target_doc_consistently_worse            0          0          2  FAIL
bu_pack_no_case_worse                       0          0          1  FAIL
p95_latency_le_+25pct                   16.01      20.01      17.12  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 18 of 300 cells; baseline vs candidate differ on 18.8 cells on average
target field 'vendorName': 2 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 5 on the watch list (worse by majority only), 2 better by majority
  WORSE  DOC_005|vendorName
  WORSE  DOC_008|vendorName
  watch  DOC_001|vendorName
  watch  DOC_002|vendorName
  watch  DOC_003|vendorName
  watch  DOC_004|vendorName
  watch  DOC_007|vendorName
  BU CASE WORSE  BU_002|invoiceTotal
  BU case better BU_001|vendorName

VERDICT: FAIL (accuracy_not_lower, no_target_doc_consistently_worse, bu_pack_no_case_worse)  (evidence on SIMULATION data, not an approval)
[exit 1]
```

Point out two things:
1. **The aggregate hides it.** `overall_delta_ge_-0.2pts` still PASSES, because the baseline's own spread widens the allowance. Only the named-document checks catch the damage: `no_target_doc_consistently_worse` (two documents where every baseline repeat was right and every candidate repeat was wrong) and `bu_pack_no_case_worse` (a case from the older BU pack).
2. **The `watch` lines** are documents worse by majority only; they are not failures, they are the list to look at before you accept.

Then noise is real. The genuine fix passes in the default mode and fails in strict mode (no allowance), although it changes nothing outside the reported document:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
wrote 6 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                    0.9     0.0667     0.8833  PASS
blank_false_positive_not_higher        0.0256     0.0256     0.0256  PASS
accuracy_not_lower                       0.97     0.0067     0.9633  PASS
high_precision_not_lower               0.9924     0.0076     0.9888  PASS
high_coverage_drop_le_2pts               0.84     0.0667     0.8433  PASS
escaped_high_wrong_not_higher          0.0067     0.0067       0.01  PASS
overall_delta_ge_-0.2pts                    -    -0.0087    -0.0011  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                   15.67      19.59      14.62  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 15 of 300 cells; baseline vs candidate differ on 15.7 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 1 on the watch list (worse by majority only), 2 better by majority
  watch  DOC_046|vendorName
  BU case better BU_001|vendorName

VERDICT: PASS  (evidence on SIMULATION data, not an approval)
```

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName --strict
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance OFF (strict)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                    0.9        0.0     0.8833  FAIL
blank_false_positive_not_higher        0.0256        0.0     0.0256  PASS
accuracy_not_lower                       0.97        0.0     0.9633  FAIL
high_precision_not_lower               0.9924        0.0     0.9888  FAIL
high_coverage_drop_le_2pts               0.84       0.02     0.8433  PASS
escaped_high_wrong_not_higher          0.0067        0.0       0.01  FAIL
overall_delta_ge_-0.2pts                    -     -0.002    -0.0011  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                   15.67      19.59      14.62  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 15 of 300 cells; baseline vs candidate differ on 15.7 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 1 on the watch list (worse by majority only), 2 better by majority
  watch  DOC_046|vendorName
  BU case better BU_001|vendorName

VERDICT: FAIL (target_recall_not_lost, accuracy_not_lower, high_precision_not_lower, escaped_high_wrong_not_higher)  (evidence on SIMULATION data, not an approval)
[exit 1]
```

Say: "A gate tighter than the noise raises false alarms. Look at the noise floor line: two repeats of the same baseline already differ on 15 of 300 cells. The baseline's own spread is the honest allowance. The cure for false alarms is more repeats or more cells, not a looser story." The A/A control (`aa_noise`) and the 60 percent slower candidate (`latency_regress`, FAIL on `p95_latency_le_+25pct` only) are in `EXPECTED_OUTPUT.md` moments 17 to 21.

Latency is also evidence with a condition. If the runs used more than one worker (`synth.py runs --concurrency 3`), the quality gates still apply and the p95 gate is shown but not applied, because latency under load is load evidence, not a latency comparison (a demo choice; the real procedure keeps the same distinction, see page 7). Excerpt:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix --concurrency 3
wrote 6 runs under runs/good_fix (concurrency 3)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

...
p95_latency_le_+25pct                    23.5      29.38      21.93  LOAD (not applied)
...
note: the runs used up to 3 workers; latency under load is load evidence, not a latency comparison, so the p95 gate is not applied (demo choice)
...
```

## Moment 7: stability and staged repeats (45 seconds)

`variance.py` measures how often the VALUE repeats across repeats of one arm, not whether it is right. With three repeats any disagreement is below 80 percent, so MEDIUM cannot occur; with five it can:

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise
wrote 6 runs under runs/aa_noise (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9767 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9800 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9833 on v1.1 (67da4ac7)
$ python3 -B tools/variance.py --runs runs/aa_noise --arm baseline
value stability across 3 baseline repeats (63 documents; majority vote: HIGH = identical in every repeat, MEDIUM >= 80 percent, LOW below)
field          avg consistency  always same  HIGH  MEDIUM  LOW
currency                98.41%       95.24%    60       0    3
docTitle                98.41%       95.24%    60       0    3
invoiceTotal            95.24%       85.71%    54       0    9
memo                    99.47%       98.41%    62       0    1
vendorName              94.18%       82.54%    52       0   11
stability is not correctness: a value can repeat identically and be wrong
note: with fewer than 5 repeats any disagreement is below 80 percent, so MEDIUM cannot occur
```

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise --repeats 5
wrote 10 runs under runs/aa_noise (concurrency 1)
$ python3 -B tools/variance.py --runs runs/aa_noise --arm baseline
value stability across 5 baseline repeats (63 documents; majority vote: HIGH = identical in every repeat, MEDIUM >= 80 percent, LOW below)
field          avg consistency  always same  HIGH  MEDIUM  LOW
currency                98.10%       90.48%    57       6    0
docTitle                99.05%       95.24%    60       3    0
invoiceTotal            94.92%       74.60%    47      16    0
memo                    99.68%       98.41%    62       1    0
vendorName              95.56%       79.37%    50      12    1
stability is not correctness: a value can repeat identically and be wrong
```

The demo has no stage logic. What it does show is the arithmetic behind the staged repeats of page 6: one repeat per arm has no spread, so the tolerance is 0.0 and chance alone can fail a good fix. Start clean (`synth.py runs` does not delete older repeat folders, and runs left from another command with other settings mix in and are refused by the contract check):

```
$ rm -rf runs/good_fix
$ python3 -B tools/synth.py runs --root . --scenario good_fix --repeats 1
wrote 2 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x1, candidate x1; noise tolerance ON (baseline spread)
WARNING: fewer than 3 repeats per arm; spread and majority are weak evidence

...
target_recall_not_lost                   0.95        0.0        0.9  FAIL
...
high_precision_not_lower                  1.0        0.0     0.9962  FAIL
...
escaped_high_wrong_not_higher             0.0        0.0     0.0033  FAIL
...
no_target_doc_consistently_worse            0          0          6  FAIL
...
VERDICT: FAIL (target_recall_not_lost, high_precision_not_lower, escaped_high_wrong_not_higher, no_target_doc_consistently_worse)  (evidence on SIMULATION data, not an approval)
[exit 1]
```

The gate output above is an excerpt (the rows that failed and the verdict). Now three plus three:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
wrote 6 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)
...
VERDICT: PASS  (evidence on SIMULATION data, not an approval)
```

Say: "1 plus 1 is a screen: it can tell you a candidate is hopeless, and it can also fail a good fix by chance. The decision comes from 3 plus 3 after the candidate has been audited, and in production the decision is still a human review."

## Moment 8: is the demo the real rules? (30 seconds)

`check_parity.py` loads the real modules read-only (no network, nothing written) and compares vocabulary, the seven operations, record validation, status rules, the pin check, comparability, canonical comparison and variance. It prints the differences it knows about (14 lines under `KNOWN DIFFERENCES`; excerpt):

```
$ python3 -B tools/check_parity.py
PARITY of the demo with the REAL code (SIMULATION data only; real modules loaded read-only, no network)
  section 1 vocabulary: 8 checks, 8 agree, 0 differ
  section 2 ops: 20 checks, 20 agree, 0 differ
  section 3 records: 30 checks, 30 agree, 0 differ
  section 4 status rules: 29 checks, 29 agree, 0 differ
  section 5 pin check: 45 checks, 45 agree, 0 differ
  section 6 comparability: 16 checks, 16 agree, 0 differ
  section 7 canonical compare: 29 checks, 29 agree, 0 differ
  section 8 variance: 10 checks, 10 agree, 0 differ
...
RESULT: all 187 checks agree
```

If the real repository or `pydantic` is missing, the tool prints SKIPPED and exits 3, and the related test is skipped. [[Appendix H: Demo Repo Location and Mapping to Production]] maps each part and lists the differences.

## The three-command version (core path, 3 minutes)

If you have three minutes, prepare the world before the talk (a few seconds; `D` is set as in Setup):

```
python3 -B tools/synth.py data --root .
python3 -B tools/synth.py runs --root . --scenario bu_only_trap
python3 -B tools/synth.py runs --root . --scenario contract_drift
python3 -B tools/ledger.py decide --ticket TKT-2 --key title_typo --choice "fix the title on every row"
python3 -B tools/ledger.py new --dataset-dir $D --from v1.0 --to v1.1
python3 -B tools/ledger.py add-change --dataset-dir $D --version v1.1 --ticket TKT-2 --trigger gt_error \
  --decision-key title_typo --field docTitle --op replace_exact --from-value INVOCE --to-value INVOICE \
  --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason "typo on every row"
python3 -B tools/ledger.py apply  --dataset-dir $D --version v1.1
python3 -B tools/ledger.py freeze --dataset-dir $D --version v1.1 --approved-by reviewer
python3 -B tools/abgate.py score --runs runs/bu_only_trap --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
python3 -B tools/abgate.py score --runs runs/contract_drift --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
```

Then run these three:

```
python3 -B tools/abgate.py gate --runs runs/bu_only_trap  --target vendorName
python3 -B tools/abgate.py gate --runs runs/contract_drift --target vendorName
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.0
```

| Command | One sentence | Exit |
|---|---|---|
| `gate ... bu_only_trap` | "The aggregate passed; two documents and an older BU case did not, and the gate names them." | 1 |
| `gate ... contract_drift` | "Same ground truth, different execution contract: not comparable." | 2 |
| `pin.py check ... v1.0` | "A newer frozen version exists; an older pin needs the user's decision." | 1 |

## How to run it live in 10 minutes

The times are guidance for the presenter, not a measurement.

| Minutes | What | Command (from the scratch copy) |
|---|---|---|
| 0:00 | Setup done before the talk | `unittest`, `capture_expected.py --check`, `synth.py data`, `synth.py runs --scenario aa_noise` |
| 0:00 | Moment 1: the same predictions, two scores | `abgate.py score` (v1.0), the ledger chain, `abgate.py score` (v1.1), `ledger.py log` |
| 2:00 | Moment 2: the ledger says no | `add-change` on a frozen version, `new` (second child), `decide --decided-by agent`, hand edit and `verify` |
| 3:30 | Moment 3: seven operations | `add-change` with `add_column`, `fill_from_file`, `replace_from_file`, `drop_column`, `keep_documents`; `log` |
| 4:30 | Moment 4: the pin check | `pin.py check` three times |
| 5:15 | Moment 5: three verdicts | `gate` on `contract_drift`, mixed ground truth, `--no-contract` runs |
| 6:45 | Moment 6: the gate names the documents | `gate` on `bu_only_trap`, `good_fix`, `good_fix --strict` |
| 8:30 | Moment 7: stability and staged repeats | `variance.py`, `gate` with one repeat per arm |
| 9:15 | Moment 8: parity with the real code | `check_parity.py` |
| 9:45 | Wrap-up: what the demo does not model | none |

If you run late, drop Moments 3 and 8 and keep the three-command version.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| `ERROR: ...` and exit code 1 | That is the lesson: a rule refused the change | Run `echo $?`, read the message, name the rule |
| `NOT COMPARABLE` (exit 2) when you did not expect it | Older run folders left from another command (other concurrency, no contract or other ground truth) | `rm -rf runs/<scenario>`, generate and score again |
| `UNAVAILABLE` (exit 3) | The runs have no execution contract (you ran `--no-contract` earlier) | Regenerate the scenario without that option |
| `ERROR: run `synth.py data` first`, exit code 2 | `synth.py data` was not run in this folder | Run it in the folder you are in |
| `ERROR: baseline_rN has no score.json (run `score` first)`, exit code 2 | A run folder was not scored, or older repeats of another command are left in it | Run `abgate.py score` for the folder, or `rm -rf runs/<scenario>` and regenerate |
| `ERROR: version already exists: <version>` or `already has child` (exit 1) | You ran the ledger chain twice | Start from a fresh scratch copy |
| Accuracy differs from the page | You did not use the commands in this order, or you changed `gates.json` or a seed | Compare with `EXPECTED_OUTPUT.md`; do not regenerate on stage |
| `EXPECTED_OUTPUT.md is out of date` (exit 1) | A tool was edited, or another Python minor version | Show `EXPECTED_OUTPUT.md` as the reference |
| `check_parity.py` prints SKIPPED | The real repository or `pydantic` is not next to the demo | Say so; the 128 tests do not depend on it, one test is skipped |

## What the demo does not model

| Real procedure | In the demo |
|---|---|
| Public-field allow-list of the real ledger | Only `currency` and `docTitle` may carry values |
| Created, frozen and decision dates in the ledger | None (output must be byte-stable) |
| Input documents and the tracking manifest with input hashes; `verify` of input files | A one-line manifest and no inputs |
| Decisions read from ticket case files | `cases/<ticket>.json` written by `decide`; `--decided-by` is a label, not proof |
| The pin check runs inside the ticket tool | A plain `pin.py check` with its own wording |
| The deployed service comparator has a normalised tier | Exact and canonical only (as in the experiment scorer) |
| Evaluation aggregates (presence, coverage, intervals) | Eight own metrics |
| A recorded human review decides, with the same evidence | A scripted gate: worst baseline, spread tolerance, BU pack, p95 limit (demo choices) |
| Real errors cluster by document and layout | Cell errors are independent random draws, so real noise is lumpier |
| Staged repeats are a procedure with an audit between stages | Nothing enforces the stages |
| MLflow runs and tags | Folders with `run.json` and `predictions.csv` |

The simulation is also not a statistical test: the gates are guardrails, not proof. Do not replace the invented data with real documents or paste real output here.

## Key takeaways

1. A wrong label moved the score by 20 points while the pipeline stood still; the ledger turns a ground-truth change into a record with a decision, a count and a hash.
2. Refusals are the feature: no decision, no change; no hand edits; no value for a customer-data field; no freeze on a probe alone.
3. Different item means `NOT_COMPARABLE` (exit 2); a missing item means `UNAVAILABLE` (exit 3); neither is ever "same".
4. A gate that names documents catches what an aggregate hides, and it must know the noise: one repeat per arm is a screen, three plus three is the decision.
5. All of this is evidence on invented data. It is not an approval; the real call is a recorded human review.

---

Related: [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[8. Case Studies: Numbers That Lied]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Numbers That Lied]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our tooling to start. You need seven rules and one page of notes per experiment. Do that for a month, then decide what to automate. And be clear about what it is not: it makes errors visible, it does not make the model better."

## You do not need our tooling to start

The mechanisms on the earlier pages are code, but the ideas are habits. Seven of them cost nothing.

## Seven rules

1. **Give every number an identity.** Write the dataset version, the ground-truth hash, the configuration, the number of repeats and the metric with its denominator next to the number. If you cannot, say "unverified".
2. **Version the ground truth.** Keep it in files, never in someone's spreadsheet. A change is a record with a decision, a reason, a count and a confirmation level. A mistake is fixed by a new version, not by an edit. Choose a version from the chain of parents, never by name, date or memory (Case AP).
3. **Never let the system label itself.** An expected value comes from the business or from an explicit owner rule. The system's own output is a probe, not ground truth (Case A).
4. **Compare like with like.** Same data version, same ground-truth hash, same scorer, same execution contract, same session, arms interleaved. If an identity is missing, write "unavailable"; if one differs, write "not comparable" (page 7). Then stop.
5. **Run the baseline more than once.** Take its spread as the noise floor. Compare the worst baseline run with the candidate, and allow the spread, not more. Start with one run per arm and add repeats only after an improvement (page 6).
6. **Name every document that got worse.** An aggregate that improves proves nothing about the documents that broke (Cases B, AG).
7. **Turn every reported bug into a permanent test, and check that it scores.** After promoting a case, confirm the number of scored cells equals the number of confirmed cells (Case C).

## A one-page starter

| Item | What to create |
|---|---|
| Ground truth | A folder per version, a parent pointer, a change list with counts, a hash |
| Run record | Dataset version, ground-truth hash, code commit, configuration hash, repeats, metric definitions, which comparator made the labels |
| Plan | Baseline, candidate, documents, repeats, gates, approver (see [[Appendix A: Templates]]) |
| Verdict | Gate table, list of worse documents, accepted trade-offs with the decider's name |
| Regression pack | One row per reported bug, confirmed fields only, with a scope |

## A one-hour setup

Guidance, not a repository rule; the times are our estimate and were not measured.

| Step | Do |
|---|---|
| 1 | Pick one form. Copy its ground truth into a folder named for a version and compute its hash |
| 2 | Write the plan template for the next change: dataset version, hash, documents, repeats, gates |
| 3 | Run one baseline and one candidate in the same session. Write down what you see; stop if there is no improvement |
| 4 | Keep a list of the documents that got worse, even if it is empty |
| 5 | Write the run record next to the number in your report |

## What to automate first

In this order:
1. Compute and store the ground-truth hash with every run.
2. Refuse to compare runs with different hashes, and say "unavailable" for a missing one.
3. List the documents that got worse.
4. Rebuild ground truth from a parent plus change records, and verify it.
5. Check that the plan pins the newest frozen version, and fail when an older one is pinned without a recorded decision.

The [[9. Live Demo: The Eval Trust Demo Repo]] shows the ledger and the gate on synthetic data (SIMULATION). The real tools behind it are listed in [[Appendix C: Command Reference]].

## What to ask in your next review

- "Which ground-truth version is this, and is it the newest frozen one?"
- "How many repeats, and how far apart were the baseline repeats?"
- "Which documents got worse?"
- "Which comparator made the confidence labels?"
- "How many cells did the regression pack actually score?"

## Seven things to do this week

| Who | Action |
|---|---|
| Everyone | Put dataset version, ground-truth hash and repeat count next to the next number you report |
| AI engineer | Run stage 1 (one plus one) before any larger run; keep the worse-document list |
| QA or auditor | Pick one regression case and check that it scores at least one field (Case C) |
| PM or BU liaison | Ask for the owner's confirmation level on every ground-truth change request |
| Director or manager | Ask for the worse-document list before accepting any "improved" claim |
| SRE or DevOps | Record the execution contract next to every latency figure |
| New engineer | Read page 2 and page 7, then explain in one sentence why two numbers may not be comparable |

## What this approach is not

- It is not a way to make the model better. It makes errors in the measurement visible.
- It is not an approval process. A passed gate is evidence; the owner approves, and a smoke test or one document is never approval.
- It does not prove accuracy in production. Five documents per form is directional, and ground truth can itself be wrong (Case A).
- It is not statistics. The gates are guardrails tuned to our sample sizes, not hypothesis tests.
- It does not replace the deployment gates of the package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises".
- It does not make the baseline noise go away. Three repeats show a spread; they do not estimate a variance well.

## When this is overkill

| Situation | A lighter version |
|---|---|
| A throw-away experiment that nobody will read again | Write the dataset version and the number of repeats in the file name |
| A first look at a new idea on one document | Run one baseline and one candidate; call it a probe, not a result |
| A single-use script on data you created today | Keep the hash and skip the ledger |

It is not overkill for any number that will be used to decide, to report to the business, or to approve a change.

## Key takeaways

1. Seven rules and a one-page record give most of the trust; no new tool is needed to start.
2. The identity of a number is the dataset version, the ground-truth hash, the configuration, the repeats and the comparator.
3. Automate in order: hash with every run, refuse mismatches, list the worse documents, rebuild ground truth from records, check the pin.
4. Ask the same four questions in every review.
5. This approach makes errors visible; it does not remove them, and it is not approval.

---

Related: [[2. Core Idea: A Number Needs an Identity]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a developer asks to write a plan, a verdict, a run record, an A/A record or a ground-truth change. Fill every field. Use placeholders or synthetic values only; never put document values, job ids, real ticket ids or hashes of real data into a template that leaves the workspace. Every number in a template is ILLUSTRATIVE.

---

## How to use this page

| Template | When | Pages that explain it |
|---|---|---|
| 1. Run identity block | Next to every number you publish | [[2. Core Idea: A Number Needs an Identity]] |
| 2. Experiment plan | Before the first run of a candidate | [[6. The Experiment Protocol]] |
| 3. Ground-truth change record | Before a ledger change is written | [[4. Ground Truth Governance]] |
| 4. Gate verdict | After stage 2 | [[6. The Experiment Protocol]], [[Appendix E: Gate and Decision Rules]] |
| 5. Per-document regression table | Before any PASS | [[7. Comparators, Scorers and the Noise Rules]] |
| 6. A/A record | When the candidate is a wording edit or the noise level is in doubt | [[7. Comparators, Scorers and the Noise Rules]] |
| 7. Execution-contract record | Whenever latency or retries are quoted | [[7. Comparators, Scorers and the Noise Rules]] |
| 8. BU case promotion checklist | Before and after a promotion | [[3. The Data Layers]] |
| 9. Scope-file note | When a case confirms only some fields | [[3. The Data Layers]] |
| 10. Ground-truth version decision | When a label looks wrong | [[4. Ground Truth Governance]] |

## 1. Run identity block

Put this next to every number you publish. The short form (the identity line) is on page 2.

```json
{
  "dataset": "<dataset folder name>",
  "dataset_version": "<version>",
  "gt_sha256": "<64 hex characters>",
  "gt_scope_sha256": "<hash, only for partial BU ground truth, otherwise null>",
  "code_commit": "<git commit of the service or pipeline>",
  "config_hash": "<hash of the bundle or profile>",
  "evaluation_policy": "<policy file name and hash; the policy decides what a match is>",
  "comparator": "experiment scorer (canonical decides) | deployed service (exact, canonical, normalised = HIGH)",
  "model": "<model and reasoning effort>",
  "role": "baseline | candidate",
  "repeat": 1,
  "session": "<date and label; baseline and candidate share it>",
  "document_set": "<n documents, hash of the sorted file names>",
  "execution_contract": "see template 7",
  "metric_definitions": "see Appendix D"
}
```

Run tags the tools write for you: `ocr_eval.gt_sha256`, `ocr_eval.gt_scope_sha256`, `ocr_eval.dataset_kind`, `ocr_eval.bu_snapshot_id`, `ocr_eval.bu_snapshot_hash`, `ocr_eval.ticket`, `ocr_eval.role`. The matrix `dataset_hash` covers the inputs only. The ground-truth identity is `gt_sha256`.

## 2. Experiment plan

```
Ticket: <ID>              Track: accuracy | contract | defect
Goal: <one sentence, one target field>
Dataset pin: <dataset>:<version>    gt_sha256: <hash>
Newer frozen version exists? yes | no   If yes: the owner chose <this one | the newer one> (decision key dataset_version)
Coverage: documents run <n> of <N>; ground-truth rows with a target value <k>
          What this proves: <...>   What it cannot prove: <...>
Skip list: target or confirmed fields in the policy skip list: none | <names, owner asked>
BU pack: promoted cases for this form <list of IDs>; rerun automatically: yes | no (why)
Variants: baseline = <exact config>; candidate = <ONE change>
Repeats: stage 1 = 1 + 1 (same session, interleaved); stage 2 = 3 + 3 only after an improvement and a passed audit
Contract: document concurrency 1 | other (load evidence, say why); provider route <route>
Gates: <list from Appendix E, plus any form-specific gate>
Reuse check: earlier arms found in the tracking store: <run ids | none>; rerun needed because <...>
Decisions needed from the owner: <list>
Approver: <name>    Approved on: <date>
```

## 3. Ground-truth change record

The fields of one change, using synthetic demo values (the ticket `TKT-2` is synthetic).

```json
{
  "change_id": "TKT-2-1",
  "ticket": "TKT-2",
  "trigger": "gt_error",
  "decision": { "case": "TKT-2", "key": "title_typo", "by": "user" },
  "field": "docTitle",
  "op": "replace_exact",
  "from_value": "INVOCE",
  "to_value": "INVOICE",
  "expect_changed": 60,
  "confirmation": { "kind": "owner_rule", "ref": "owner rule" },
  "reason": "typo on every row"
}
```

What each operation needs (from the ledger model; the production tool is `dataset_version.py add-change`):

| `op` | Needs | Never carries | Example use |
|---|---|---|---|
| `set_if_blank` | `value` | `from_value`, `to_value` | Fill a public constant field that is blank |
| `replace_exact` | `from_value`, `to_value` | `value` | Correct a typo that sits on many rows |
| `drop_column` | the field name only | any value | The field is no longer extracted |
| `add_column` | `label` (the display name) | any value | A new field; the column starts blank |
| `fill_from_file` | `source` (a bare file name) and its recorded hash | any value | Fill a few cells from a git-ignored source file |
| `replace_from_file` | `source` and its recorded hash | any value | Overwrite cells from a git-ignored source file |
| `keep_documents` | field `FileName` and `value` (a file-name pattern) | `from_value`, `to_value` | Keep only the documents of one layout |

Rules:
- `trigger` is one of `bu_rule`, `gt_error`, `schema_change`, `policy_change`. `confirmation.kind` is one of `bu`, `owner_rule`, `pipeline_probe`.
- A value may be written to the ledger only for a field on the public allow-list (`set_if_blank`, `replace_exact`). Customer-data columns use `add_column` plus `fill_from_file`: the values stay in a git-ignored source file and the ledger records its name, hash and cell count.
- `expect_changed` must equal the real count. A mismatch stops the build.
- A field in the form's policy skip list is refused by `add-change`, except for the schema operations `drop_column`, `add_column` and `keep_documents`.
- The decision (`by: user`) must already exist in the ticket's case record.
- A version with any `pipeline_probe` confirmation cannot be frozen. Only `bu` and `owner_rule` confirmations can.

## 4. Gate verdict

```
Ticket: <ID>     Dataset: <dataset>:<version>     gt_sha256: <hash>
Runs: baseline <ids>; candidate <ids>; same session: yes | no
Identity check: same ground truth, same documents, same policy, same contract: yes | no
Comparator used for HIGH/LOW labels: <experiment scorer | service>
Noise floor: baseline repeats differ on up to <n> of <N> cells (template 6 if an A/A was run)

| Gate | Worst baseline | Tolerance | Candidate repeat 1 / 2 / 3 | Verdict |
|---|---|---|---|---|
| ... | ... | ... | ... | PASS / FAIL |

Documents worse (target field): see template 5
BU pack: promoted cases worse: <none | IDs>; confirmed fields scored: <n> of <n>
Accepted trade-offs: <each one a recorded decision, with the decider and the date>
Verdict: PASS | FAIL | INCONCLUSIVE | NOT COMPARABLE        Next step: <...>
Statement: local evidence, not production approval
```

## 5. Per-document regression table

Print this before any PASS, even when the aggregate improved. One row per document whose target field got worse.

```
| Document (id or hash) | Baseline correct | Candidate correct | Failure class | Expected? | Decision |
|---|---|---|---|---|---|
| <doc 1> | 3 of 3 | 0 of 3 | substituted | no | owner: next lever |
| <doc 2> | 3 of 3 | 1 of 3 | whitespace only | yes (written in the plan) | owner: accepted, date <...> |
```

- Failure classes: whitespace only, dropped, substituted, extra, empty.
- A document that goes from right in every baseline repeat to wrong in every candidate repeat is a consistent regression. A majority-only flip goes to the watch list: reported, not gated.
- A row with "no" under Expected and no decision means the verdict is not PASS.
- No document values in this table. Ids, counts and classes only.

## 6. A/A record

Use it when the candidate is a wording edit, or when you doubt the noise level.

```
Form: <form>     Field set: <target field and collateral fields>
Dataset pin: <dataset>:<version>     Same session as the baseline: yes | no
Arm A  (baseline repeats): metric = <v1>, <v2>, <v3>    spread = <max - min>
Arm A' (control repeats):  metric = <v1>, <v2>, <v3>    spread = <max - min>
   Control change: <an edit that should change nothing, for example a reworded unrelated row>
Metrics read: escaped HIGH-wrong (cells) | HIGH coverage | accuracy | cells flipped between repeats
Noise band: <lowest to highest value seen in A and A'>
Candidate result inside the band?  yes -> INCONCLUSIVE, measure more | no -> a real effect
Cell consistency (optional): run_variance.py on the repeats
Conclusion: <one sentence>
```

An ILLUSTRATIVE entry: baseline 12, 13, 13 against control 14, 14, 17. A candidate at 14 sits inside the band, so a gate failure at 14 is noise.

## 7. Execution-contract record

Two runs are comparable on latency and retries only when every line is equal.

```
Parallelism (lanes in parallel): <yes | no>
Document concurrency: <1 = baseline | n = load evidence>
Request timeout (s) / maximum retries: <t> / <r>
Provider route: <route name, not a host name>
Image detail and rendering size: <value; same as the deployed service? yes | no>
Temperature: <value>     Reasoning effort: <value>
Effective model value seen in the run log: <value>   (not the intended value)
Environment: local | dev | uat
Contract hash recorded by the tool: <hash | "not recorded">
Comparable with run <id>?  yes | no | cannot tell (UNAVAILABLE)
```

The workbench compares six checks (form, dataset release, evaluation hash, document set hash, field policy hash, execution contract hash) and answers `PASS`, `NOT_COMPARABLE` (all present, at least one differs) or `UNAVAILABLE` (at least one missing). A missing check is never treated as equal.

## 8. BU case promotion checklist

- [ ] The expected value is BU-confirmed, or derived by a recorded owner rule (and every report says it is derived).
- [ ] Only the confirmed fields are listed (`--fields`), unless the whole row was verified.
- [ ] The document is the original from storage, not a copy BU edited.
- [ ] The confirmed field is not in the form's evaluation skip list (the tool refuses it when `--fields` is given).
- [ ] If the same document belongs to another ticket, each ticket confirms its own, different fields. A further document of one ticket uses `--additional-document`.
- [ ] After promotion, a run on the BU pack scored exactly as many fields as were confirmed (`evaluation.fields_evaluated`).
- [ ] On the broken build the case fails; on the fix it passes.
- [ ] A snapshot was frozen once for the batch. An unchanged case set writes no new snapshot.
- [ ] Tuned-on cases are reported separately (with and without).

## 9. Scope-file note

Write this in the case or review note whenever a pack mixes fully and partly confirmed cases.

```
Snapshot id: <id>     set_hash: <hash>     Cases: <n>   Tickets: <n>   Documents: <n>
Scope file: ground_truth_scope.json, schema ocr-gt-scope/v1; gt_scope_sha256 <hash>
Documents with a scope: <n>      Confirmed fields in total: <n>
Shared documents (one document, several tickets): <n>; each ticket confirms its own fields; no field confirmed twice
Fields scored by the BU pass: <n>   (must equal the confirmed fields; none may be in the skip list)
Cases promoted before a schema change: the header is the union by field key; empty cells are not a claim
```

Shape of the scope file (synthetic names): `{"schema": "ocr-gt-scope/v1", "documents": {"doc_a": ["fieldOne"], "doc_b": ["fieldOne", "fieldTwo"]}}`. The tool writes it next to the merged ground truth when a snapshot is materialised; it is not edited by hand.

## 10. Ground-truth version decision

```
Is the problem one document of one ticket?   -> promote to the BU pack
Is it wrong or stale on many documents?      -> new ground-truth version
Does a deployed rule force the same field?   -> fix both under the same ticket
Is the confirmation bu or owner_rule?        -> may freeze
Is it a pipeline probe only?                 -> stays draft
Is the field in the policy skip list?        -> ask the owner before changing the skip list; the ledger refuses the change
Is a newer frozen version available?         -> show it to the owner; record the dataset_version decision
```

---

Related: [[2. Core Idea: A Number Needs an Identity]] | [[4. Ground Truth Governance]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Gate and Decision Rules]]

Back to [[Home]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer common questions. Do not invent definitions that are not here. Where a term is owned by another presentation, the entry says so. Numbers in answers are ILLUSTRATIVE unless the answer says they come from the repository.

---

## Glossary

| Term | Meaning |
|---|---|
| Ground truth (GT) | The reference labels a score is computed against. A two-row-header CSV: row one has labels, row two field keys, then one row per document. |
| Ground-truth version | A parent's ground truth plus an ordered list of change records. |
| Lineage ledger | The `lineage.json` file of a version: parent, status, change records. |
| Legacy version | An older version with no ledger. Read-only history. |
| Draft / frozen | A draft can still change. A frozen version pins its ground-truth hash and change-list hash and is never edited. |
| Newest frozen version | The last frozen descendant of a pinned version in the parent chain. Drafts and unrelated branches do not count. |
| Pin | The statement `<dataset>:<version>` in a plan. The tooling checks it against the chain. |
| Change record | One recorded change: ticket, trigger, decision, field, operation, exact count, confirmation, reason. |
| Operation (`op`) | The kind of change: `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`. |
| Confirmation | Who stands behind a change: `bu`, `owner_rule` or `pipeline_probe`. Only the first two can freeze a version. |
| Public value field | A field whose values may appear in the ledger. Customer-data fields may not. |
| Source file | A git-ignored two-row-header CSV used by `fill_from_file` and `replace_from_file`. The ledger keeps its name, hash and cell count, never its values. |
| Identity (of a number) | Dataset version, ground-truth hash, scope, code, configuration, comparator, repeats and metric definition that produced it. |
| Identity line | The one-line form of the identity that sits next to a figure (page 2). Series guidance, not a tool output. |
| BU reported case | A document and the field values a business unit confirmed, kept next to the frozen benchmark. |
| Scope | The list of confirmed fields of a BU case. Only those cells are scored. Stored in `ground_truth_scope.json`. |
| Snapshot | A frozen manifest of BU cases (references and hashes, no data) with a `set_hash`. |
| Promotion | Adding a BU case to the regression pack. |
| Tuned-on | A BU case that drove the fix. It is reported separately, because it inflates the score. |
| Evaluation policy | Per-form rules for scoring: the skip list, the name and middle-dot fields, the fuzzy thresholds, the plugin. |
| Skip list (`gt_skip_columns`) | Columns the policy never scores. A skipped confirmed field cannot catch a regression. |
| Canonical match | Equal after the form's conventions (Unicode form, dates, middle dot, name whitespace). The decision metric in experiments. |
| Exact match | Byte-for-byte equality. A diagnostic. |
| Normalised match | Equal after NFKC and trimming in the experiment scorer. A diagnostic there; a HIGH tier in the deployed service, where the rule is wider (package "Confidence and Review Economics"). |
| Fuzzy match | Token-sort similarity at or above the policy threshold. A near miss, never "correct". |
| Experiment scorer | The comparison used in experiments: canonical decides correctness; exact or canonical gives HIGH in the confidence scorer. |
| Service comparator | The comparison in the deployed service: exact, canonical or normalised gives HIGH; fuzzy or no match gives LOW. |
| Micro / macro | Micro pools all cells. Macro averages per document. |
| HIGH / LOW | Confidence labels from comparing the extraction with an independent validator. A routing signal, not a correctness claim. |
| Escaped HIGH-wrong | A cell labelled HIGH that is wrong. Quote its denominator (all rows or HIGH rows). |
| LOW false positive rate | Share of LOW cells that were correct (`confidence.low_false_positive_rate`, denominator: LOW rows). |
| Blank false positive | The ground truth is blank and the pipeline output a value. |
| Baseline / candidate | The current configuration, and the one change under test. |
| Repeat | One run of the same configuration over the same documents. |
| Staged repeats | One baseline and one candidate first; the extra two each only after an improvement and a passed audit. |
| Worst baseline | The weakest baseline repeat for a metric. Candidates are compared with it. |
| Spread (noise floor) | Max minus min of a metric across baseline repeats. |
| A/A control | A run where the candidate should change nothing, used to measure the noise band. |
| Noise band | The range of values a metric takes without any real change. |
| Consistent regression | A cell right in every baseline repeat and wrong in every candidate repeat (for example 3 of 3 to 0 of 3). |
| Watch list | Cells that got worse by majority but not in every repeat. Reported, not gated. |
| Execution contract | The conditions that change results: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort. |
| `NOT_COMPARABLE` / `UNAVAILABLE` | Comparability verdicts: all checks present and one differs, or at least one check is missing. Neither is a pass. |
| Parity | Reproducing a reported value on the deployed configuration with the original document. |
| Probe | A small diagnostic experiment (several runs on one document) used to form a hypothesis. |
| Evidence class | The label of how far evidence reaches (for example local evaluation or a configured environment snapshot). None is a production approval. |

## FAQ

### Why compare with the worst baseline and not the average?
The average hides a bad baseline run, which makes a candidate look better than it is. The worst baseline is a stricter bar that is easy to explain. Because the worst of three runs is itself noisy, the regression gate also allows the baseline's own spread.

### Why only three repeats?
Three are enough to see a spread, take a majority and spot a consistent regression. They are not enough to estimate a variance well. The gates are guardrails; the final call uses named documents and judgement.

### Why not a t-test or a significance test?
There are few repeats, many correlated cells and a small number of documents. A p-value would look more precise than the data allows. The protocol uses effect size, named documents and measured noise, and an exact test (Fisher) only when the sample is one document with many runs.

### What about multiple comparisons?
With hundreds of cells some flip by chance. A majority-only flip therefore goes to a watch list, and only a consistent regression fails the gate.

### Why must baseline and candidate run in the same session?
Results drift. In one case from the form notes the same hint scored 15 of 16 and later 6 of 16 on one document (Case HN, page 6). Running the arms back to back and interleaved spreads that drift over both.

### Why does a ground-truth change need an exact cell count?
It catches a pattern that matched more or fewer rows than intended. If the count differs, the build stops.

### Why is the pipeline's own output not allowed to freeze ground truth?
Then the system would be scored against itself. A probe can suggest a value, but a business reply or an explicit owner rule must confirm it. The tool refuses to freeze a version that holds a `pipeline_probe` confirmation.

### When do I make a new version and when do I promote a case?
One document of one ticket goes to the BU pack. A label that is wrong or stale on many documents becomes a new ground-truth version.

### What if the BU never confirms the value?
Record an explicit owner rule as a decision, mark the value as derived, and say so in every report. Never fill a value from the pipeline output alone.

### Why is the file written with a byte-order mark?
So spreadsheet software opens Japanese text correctly. Readers use `utf-8-sig`, and `verify` fails without the mark.

### Can I compare latency between two runs?
Only if the execution contract is identical. Otherwise the answer is "not comparable". Document concurrency above 1 is load evidence, not a baseline.

### What does "one document is 8 points" mean?
With 12 marked documents, one document is one twelfth, about 8 points. Small sets move in large steps, so report counts next to rates.

### Is a passing gate a production approval?
No. It is local evidence. Production needs its own verification.

### Do exact, canonical and normalised matches all count as correct?
It depends on the comparator. In experiment scoring and in ground-truth correctness the canonical match decides, and exact and normalised are diagnostics. The deployed service treats exact, canonical and normalised as agreement (HIGH). Say which comparator produced a label (page 7).

### Why does the metric list have a "LOW false positive rate"?
It tells how much review work was wasted: the share of LOW cells that were actually correct. Its denominator is the LOW rows, so quote the LOW count next to it.

### What is the difference between `NOT_COMPARABLE` and `UNAVAILABLE`?
`NOT_COMPARABLE` means every identity check is present and at least one differs: the numbers measure different things. `UNAVAILABLE` means at least one check is missing, so we cannot tell. When both apply, `UNAVAILABLE` wins.

### Why must the A/A control exist if I already have three baseline repeats?
Repeats give the spread of the baseline. An A/A control shows whether a wording edit alone moves the metric. In one case, rewording an unrelated row moved escaped HIGH-wrong from 12 to 13 up to 14 to 17 (Case AB, page 7).

### How do I know my newest dataset version is really the newest?
Read the chain with `dataset_version.py list` and take the last frozen descendant of your pin. Then record the owner's choice. `case.py plan --dataset-version` warns, and `case.py validate` fails when a newer frozen version exists and no `dataset_version` decision is recorded.

### Does the pin check prove the right version was chosen?
No. It proves that a decision with the key `dataset_version` exists, not what it chose. A pin with dataset and version swapped still parses but finds no successors, so the check goes blind; so does a pin to a dataset without a ledger. Check the format `<dataset>:<version>` by eye.

### Can I use a value from a customer document as a ledger value?
Not unless the field is on the public allow-list. Customer-data columns are added with `add_column` and filled with `fill_from_file`; the ledger keeps the file name, hash and cell count.

### What if a confirmed BU field is in the policy skip list?
The promotion tool refuses it (with `--fields`), and the ledger refuses a change to it. Ask the owner whether the skip list may change, because that also changes the scoring of the frozen release (Case C).

### How do I handle a document that two tickets report?
Promote each ticket with its own, different confirmed fields. The image is stored once, the document runs once and is counted once, and no field may be confirmed twice (Case HB).

### Where do I look for an older run before I rerun it?
In the tracking store, through the client or a ticket summary tool, using the ticket tag, the role tag and the dataset-version label. Scratch folders are cleaned and are not a source (Case HP).

### Which page owns the HIGH and LOW definitions?
The presentation "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4). This presentation keeps the rules for governing and comparing the numbers, and page 5 only summarises the metrics.

---

Related: [[5. Metrics and Denominators]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Gate and Decision Rules]]

Back to [[Home]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Metric Dictionary]]

> AI reader note: this page lists the real production commands that govern ground truth, pin versions, run experiments and measure noise, and then the demo commands. Use only the commands and options listed here. If a developer asks for an option that is not listed, say it is not documented here and point to the tool's `--help` output. Commands marked "writes" change files, ledgers or case records; ask the user before running them (the rule is in the workspace instructions). Never put document values, job ids or ticket ids of real tickets into a command you paste elsewhere.

---

## Conventions

Run from the workspace root. `PY` is the project virtual environment's Python: `ocr_eval_mlflow/.venv/bin/python`. Set `OCR_EVAL_PROJECT_ID` before runs. `<datasets>/<family>/<country>/<dataset>` is the layout of `--dataset-dir`.

"Read-only" means the command does not change tracked or local data (it may print or write to a folder you name). "Writes" means it changes a ledger, a case record, a snapshot or a ground-truth file.

## Production: ground-truth versions (`dataset_version.py`)

Script: `ocr_eval_mlflow/scripts/datasets/dataset_version.py`. Every command takes `--dataset-dir`; the commands on one version also take `--version`; every command takes `--cases-root` (default: the project cases folder) to find the decisions.

| Command | Purpose | Key options | Effect |
|---|---|---|---|
| `list` | Versions, status, parent, tickets | `--dataset-dir` | Read-only |
| `log` | Changelog rendered from the ledgers | `--dataset-dir` | Read-only |
| `verify` | Rebuild and compare hashes, check the chain | `--dataset-dir`, `--version` or `--all` | Read-only; exit 1 when a version fails |
| `new` | Create a draft child version | `--from <parent>`, `--to <version>` (form `v4.1`) | Writes |
| `add-change` | Record one change (the decision is read from the ticket's case file) | `--ticket`, `--trigger {bu_rule,gt_error,schema_change,policy_change}`, `--decision-key`, `--field`, `--op`, `--expect-changed`, `--confirmation-kind {bu,owner_rule,pipeline_probe}`, `--confirmation-ref`, `--reason`; and `--value`, `--from-value`, `--to-value`, `--label`, `--source` as the operation needs | Writes (a source file is copied under the version's git-ignored `ground_truth/sources/`) |
| `apply` | Rebuild ground truth and manifest from parent plus changes | `--version` | Writes |
| `freeze` | Make a version final | `--version`, `--approved-by` | Writes; refuses a `pipeline_probe` confirmation |

Operations (`--op`): `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`. What each needs is in [[Appendix A: Templates]] (template 3).

Typical flow:

```
dataset_version.py list       --dataset-dir D
dataset_version.py new        --dataset-dir D --from <parent> --to <version>
dataset_version.py add-change --dataset-dir D --version <version> --ticket <ID> --trigger <t> --decision-key <k> --field <f> --op <op> --expect-changed <n> --confirmation-kind <kind> --confirmation-ref <ref> --reason <text>
dataset_version.py apply      --dataset-dir D --version <version>
dataset_version.py verify     --dataset-dir D --version <version>
dataset_version.py freeze     --dataset-dir D --version <version> --approved-by <name>
```

`new`, `add-change`, `apply` and `freeze` each need the user's approval. Never edit ground truth, `lineage.json` or manifests by hand. `verify` and `list` are safe to run at any time.

## Production: the pin tools (`case.py plan`, `case.py validate`)

The pin logic is in `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py` (a library, no command of its own). It is reached through `case.py`:

| Command | What it does with the pin | Effect |
|---|---|---|
| `case.py plan <ticket> --dataset-version <dataset>:<version>` | Stores the pin in the plan. Prints a warning when a newer frozen version of that dataset exists in the lineage chain | Writes the case |
| `case.py decide <ticket> dataset_version --question <text> --choice <text> --decided-by user` | Records the owner's choice of version. The key must be exactly `dataset_version` | Writes the case |
| `case.py validate` | Fails when a plan pins a version, a newer frozen descendant exists and no `dataset_version` decision is recorded; also fails a malformed pin | Read-only; exit 1 on a problem |

The rule in the library: a version is "newer" when it is a frozen descendant of the pinned one through parent links. Drafts and unrelated branches are ignored. The check proves a decision exists, not what it chose.

## Production: ticket cases and the BU pack (`case.py`)

Script: `ocr_eval_projects/scripts/bugfix/case.py [--project <id>] <command>`. The default project is the main one.

| Command | Purpose | Key options | Effect |
|---|---|---|---|
| `new <ticket>` | Create a case | `--environment`, `--job-uuid`, `--form`, `--field` | Writes |
| `update <ticket>` | Update a case (PRs, runs, notes are appended) | `--status`, `--root-cause`, `--expected-value-status`, `--run`, `--note`, `--regression-pack`, `--tuned-on`, `--track` and others | Writes |
| `show <ticket>`, `list` | Print one case, or the board | none | Read-only |
| `next <ticket>`, `checklist <ticket>` | Show the phase checklist and the next mandatory step | `checklist --init` adds a checklist to a legacy case | Read-only (except `--init`) |
| `step <ticket> <step> <status>` | Mark a checklist step | `--reason`, `--evidence` (a run id or file path, no document values) | Writes |
| `decide <ticket> <key>` | Record a decision | `--question`, `--choice`, `--decided-by {user,default,bu,owner}` | Writes |
| `plan <ticket>` | Record or approve the experiment plan | `--variants`, `--documents`, `--repeats`, `--gates`, `--approver`, `--approved-by`, `--dataset-version` | Writes |
| `promote <ticket>` | Add a BU case to the regression pack | `--input <document>`, `--ground-truth <csv>`, `--fields a,b`, `--tuned-on`, `--additional-document` | Writes |
| `snapshot <form>` | Freeze the current BU case list | none | Writes; nothing is written when the case set is unchanged |
| `materialize <snapshot>` | Build a runner input root from a snapshot, hashes verified | `--out <dir>`, `--exclude-tuned-on` | Writes to the folder you name |
| `gt-update <ticket>` | Link a ground-truth change to the ticket (checked against the ledger) | `--dataset`, `--version`, `--change-id` | Writes |
| `validate` | Validate every case and every ground-truth link | none | Read-only; exit 1 on a problem |

Notes:
- `promote` refuses duplicates by hash, unconfirmed cases, malformed ground truth, and, when `--fields` is given, a confirmed field that the form's evaluation policy skips.
- Without `--fields`, the whole row counts as confirmed. Use that only for a fully verified row.
- `snapshot` records a `set_hash`; the matrix freezes a new snapshot itself when newer promoted cases exist.
- `materialize` writes `ground_truth_scope.json` (schema `ocr-gt-scope/v1`) next to the merged ground truth when any case has a scope.
- Classification has its own commands (`cls-promote`, `cls-adopt`, `cls-verify`); they are outside this presentation.

## Production: running experiments and repeats

### The matrix (`ocr_eval_mlflow.experiments.matrix`)

Run from `ocr_eval_mlflow` with `PYTHONPATH=src`: `python -m ocr_eval_mlflow.experiments.matrix`. The wrapper `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` calls the same entry point.

| Option | Purpose |
|---|---|
| `--input-root` | The input root (required) |
| `--forms` | Forms to run |
| `--lane {all,ocr_eval_local,ocr_aws_local,ocr_aws_dev,ocr_aws_uat}` | Which lane; repeatable |
| `--environment {all,local,dev,uat}` | Filter lanes by environment |
| `--all-documents` / `--documents-per-form` | How many documents (default 5 per form) |
| `--document-concurrency` | Concurrent documents (default 1; above 1 is load evidence) |
| `--ground-truth-map` | JSON map of form to two-row ground-truth CSV |
| `--dataset-version` | The dataset version label for the run |
| `--bu-cases {auto,off}` | Rerun the newest BU snapshot after the frozen set (default `auto`); never with `--official-snapshot` |
| `--official-snapshot` | Write a governed weekly or monthly snapshot (also `--cadence`, `--snapshot-id`, `--snapshot-date`, `--snapshot-sequence`, `--official-root`) |
| `--dry-run` | Plan without running |
| `--out-dir` | Output folder |
| `--request-timeout-s`, `--max-retries`, `--parallel` / `--no-parallel` | Parts of the execution contract that the plan records |
| `--confirm-uat` | Required to run against UAT |

Tags before a ticket experiment: `OCR_EVAL_TICKET`, `OCR_EVAL_CASE_ROLE=baseline|candidate`, `OCR_EVAL_PROJECT_ID`. Never open the tracking database file directly; use the tracking client or the viewer.

### Repeats and variance

| Tool | Purpose | Key options | Effect |
|---|---|---|---|
| `ocr_eval_mlflow/scripts/run/repeat_condition.py` | Plan or run repeats of one condition and aggregate them | `--input` (required), `--primary-config` or `--project-config`, `--repeat-count` (default 3), `--skip-repeats`, `--dry-run`, `--mlflow` (required unless `--dry-run`), `--dataset-name`, `--dataset-version`, `--gt-csv`, `--evaluate`, `--max-docs`, `--aggregate`, `--output-base-dir` | Runs the pipeline unless `--dry-run`; exit 1 on a failed repeat |
| `ocr_eval_mlflow/scripts/run/run_variance.py` | Cell consistency across repeats from run JSON files | `--run-json` (repeatable, required; each file has `run_id` and a `documents` object), `--field` (repeatable), `--output-dir`, `--project-config` | Writes `variance_report.json`, `variance_summary.json` and three CSVs to the output folder |
| `ocr_eval_mlflow/scripts/run/run_factor_matrix.py` | Controlled same-environment factor conditions (`old_old`, `new_primary`, `new_validator`, `new_pair`) | `--spec` (required), `--condition` (repeatable), `--out-dir`, exactly one of `--dry-run` or `--execute`, `--run-baseline` | Runs the matrix with `--execute` |
| `ocr_eval_workbench/scripts/compare_runs.py` | Compare downloaded run directories under one condition | `--run-dir` (repeatable, required), `--output` (required) | Writes the comparison file |
| `ocr_eval_projects/scripts/bugfix/ticket_runs_summary.py` | Aggregates of the runs tagged for one ticket, through the tracking client | `--ticket`, `--tracking-uri`, `--out` (required) | Writes the summary file; the first stop for reuse before rerun |
| `ocr_eval_workbench/scripts/run_manager_snapshot.py` | Manager snapshot over selected forms and lanes | `--forms`, `--lanes`, `--input-root`, `--ground-truth-map`, `--dataset-version`, `--document-concurrency`, `--documents-per-form`, `--confirm-uat`, `--dry-run`, `--redact-values`, `--accept-release-ground-truth` | Runs and writes a package; stops when a newer frozen dataset version exists unless `--accept-release-ground-truth` is passed and the reason is written in the review note |

The comparability verdict (`PASS`, `NOT_COMPARABLE`, `UNAVAILABLE`) is computed by the workbench module `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py`; it has no command of its own.

### Other tools

| Tool | Purpose | Effect |
|---|---|---|
| `ocr_eval_mlflow/scripts/datasets/validate_release.py` (`--manifest`) | Validate a release manifest (stops on missing, extra, changed or hash-mismatched evidence) | Read-only; exit 1 on failure |
| `ocr_eval_workbench/scripts/audit_gt.py` (`--gt-csv`, `--document-key`, `--expected-document`, `--required-field`) | Metadata-only audit of the two-row ground-truth contract (no values printed) | Read-only |
| `ocr_eval_projects/scripts/sync_project_config.py` (`--write`) | Check that configuration copies and release manifests agree; `--write` overwrites drifted copies from their owners | Read-only without `--write` |
| `ocr_eval_projects/scripts/check_docs.py`, `check_workspace_map.py` | Health checks of the documentation and the workspace map | Read-only |
| `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` | Diagnostic probe for one field on one document (see `ocr_eval_mlflow/docs/field-diagnostic-probe.md`) | Runs model calls |

Run identity tags on tracked runs: `ocr_eval.gt_sha256`, `ocr_eval.gt_scope_sha256`, `ocr_eval.dataset_kind`, `ocr_eval.bu_snapshot_id`, `ocr_eval.bu_snapshot_hash`, `ocr_eval.ticket`, `ocr_eval.role`.

## Demo commands

Folder: `notion/ocr-eval-trust-framework/eval_trust_demo/`. **SIMULATION: every value is invented; the demo is standard-library Python (3.12 or later), has no network access and writes only inside the folder you run it in.** Run from the demo folder, preferably a scratch copy (`W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W`), and use `python3 -B` so no bytecode folders appear. `D` below is `datasets/invoice_demo`. Every option below was read from the tools' `--help` output on 2026-11-27 and every example was run. The demo is not the production tool: where it differs, [[Appendix H: Demo Repo Location and Mapping to Production]] says how.

### Exit codes

| Tool | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| `ledger.py` | ok | a rule was violated (message on stderr) | bad usage | |
| `pin.py check` | pin accepted | a pin problem | bad usage | |
| `abgate.py score` | scored | | bad usage or missing file | |
| `abgate.py gate` | PASS | FAIL (a gate failed) | `NOT_COMPARABLE`, or bad usage | `UNAVAILABLE` |
| `variance.py` | ok | fewer than 2 repeats, or no common documents | bad usage | |
| `synth.py` | ok | | bad usage (missing data, unknown scenario) | |
| `check_parity.py` | all checks agree | a mismatch | | skipped (real code or `pydantic` missing) |
| `capture_expected.py --check` | current | out of date | bad usage | |

### Tests and capture

| Command | Purpose | Effect |
|---|---|---|
| `python3 -B -m unittest discover -s tests` | The 128 tests (about 9 seconds): ledger rules and operations, pin, comparability, variance, scoring, gate, hygiene, capture check and parity (the parity test is skipped when the real code is absent) | Read-only |
| `python3 -B tools/capture_expected.py --check` | PASS when `EXPECTED_OUTPUT.md` is current; exit 1 when out of date | Read-only |
| `python3 -B tools/capture_expected.py` | Regenerate `EXPECTED_OUTPUT.md` by running the demo commands in a temporary folder | Writes `EXPECTED_OUTPUT.md` |
| `python3 -B tools/check_parity.py [--real-root <folder that holds ocr_eval_mlflow>]` | Compare the demo with the real modules, read-only (187 checks at the time of writing) and print the known differences | Read-only |

### Synthetic data and runs (`tools/synth.py`)

| Command | Purpose | Options |
|---|---|---|
| `synth.py data --root .` | 60 documents, ground truth `v1.0` with a typo in `docTitle` on every row, 3 scoped BU cases | `--root` |
| `synth.py source --root .` | Two local source files for `fill_from_file` and `replace_from_file` (50 filled, 10 blank; 5 corrected) | `--root` |
| `synth.py runs --root . --scenario <name>` | Write `runs/<scenario>/{baseline,candidate}_rN/{run.json,predictions.csv}`, each run with an invented execution contract | `--scenario {aa_noise,bu_only_trap,contract_drift,good_fix,latency_regress}` (required), `--repeats` (default 3), `--seed` (default 1), `--concurrency` (workers; above 1 is load evidence), `--no-contract` (legacy runs without a contract) |
| `synth.py scenarios` | List the five scenarios | none |

`runs` does not delete older repeat folders: `rm -rf runs/<scenario>` before regenerating with fewer repeats or other settings.

### Ground-truth ledger (`tools/ledger.py`)

Global options before the command: `--cases-dir` (where `decide` stores decisions, default `./cases`) and `--gates` (policy file with `skip_columns`, default `gates.json`).

| Command | Purpose | Options | Effect |
|---|---|---|---|
| `decide` | Record a decision per ticket and key | `--ticket`, `--key`, `--choice` (required); `--decided-by` (only `user` counts) | Writes `cases/<ticket>.json` |
| `new` | Create a draft child version | `--dataset-dir`, `--from`, `--to` | Writes; refuses a second child of a parent and an existing version |
| `add-change` | Record one change | `--dataset-dir`, `--version`, `--ticket`, `--trigger {bu_rule,gt_error,policy_change,schema_change}`, `--decision-key`, `--field`, `--op`, `--expect-changed`, `--confirmation-kind {bu,owner_rule,pipeline_probe}`, `--confirmation-ref`, `--reason` (all required); `--value`, `--from-value`, `--to-value`, `--label`, `--source` as the operation needs | Writes; refuses a frozen version, a missing user decision and a value for a non-public field |
| `apply` | Rebuild ground truth and manifest from parent plus changes | `--dataset-dir`, `--version` | Writes; refuses when a count differs from `--expect-changed` |
| `verify` | Rebuild and compare hashes, check the chain | `--dataset-dir`; `--version` or `--all` | Read-only; exit 1 when a version fails |
| `freeze` | Make a version final | `--dataset-dir`, `--version`, `--approved-by` | Writes; refuses a change that rests on `pipeline_probe` only |
| `list`, `log` | Versions and status; changelog | `--dataset-dir` | Read-only |

Operations (`--op`): `set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`. What the demo's example commands use: `replace_exact` with `--from-value INVOCE --to-value INVOICE` on `docTitle`; `add_column` with `--label` and `--field`; `fill_from_file` and `replace_from_file` with `--source local_sources/<file>.csv` (the file name and its SHA-256 are recorded, never the values); `drop_column` with `--field memo`; `keep_documents` with `--field FileName --value DOC_00` (keeps documents whose file name contains the pattern); `set_if_blank` with `--value`. In the demo only `currency` and `docTitle` may carry values.

### Pin check (`tools/pin.py`)

| Command | Purpose | Options |
|---|---|---|
| `pin.py check` | Find frozen versions that descend from the pinned one; an older pin needs a recorded decision with the key `dataset_version` | `--dataset-dir`, `--pin <dataset>:<version>` (required), `--ticket` (whose decisions are consulted), global `--cases-dir` |

### Scoring and gating (`tools/abgate.py`) and stability (`tools/variance.py`)

| Command | Purpose | Options | Effect |
|---|---|---|---|
| `abgate.py score` | Score runs against a ground-truth version; stores the metrics and the comparability context next to each run | `--runs`, `--gt` (required); `--bu-gt` (a BU snapshot with a scope file), `--run` (repeatable), `--target` (default `vendorName`), `--gates` | Writes the scores into the run folders |
| `abgate.py gate` | Check comparability of all runs first (`NOT_COMPARABLE` exit 2, `UNAVAILABLE` exit 3), then apply the gates: worst baseline repeat, the baseline spread as the noise allowance, named worse documents, the BU pack, p95 latency | `--runs`, `--target` (required); `--gates`, `--strict` (no allowance), `--json <file>` | Read-only except `--json` |
| `variance.py` | Share of repeats that agree with the most common value per field: HIGH when all agree, MEDIUM from 80 percent, LOW below; needs at least 2 repeats | `--runs` (required), `--arm {baseline,candidate}` | Read-only |

Settings in `gates.json` (a demo choice): `skip_columns`, `noise_tolerant`, `max_high_coverage_drop`, `min_overall_delta`, `max_p95_increase`. The gates are the eleven rows printed by `gate`, from `target_recall_not_lost` to `no_failed_documents`. Latency measured with more than one worker is shown as `LOAD (not applied)`. The comparability contract (six items: form, dataset release, evaluation hash, document set, field policy, execution contract) lives in `tools/comparability.py`, a module with no command of its own.

Typical flow of the demo, in order: `synth.py data`, `synth.py runs`, `ledger.py decide`, `new`, `add-change`, `apply`, `verify`, `freeze`, `abgate.py score`, `abgate.py gate`. The page with real output is [[9. Live Demo: The Eval Trust Demo Repo]]; the exercises are in [[Appendix F: Demo Repo Exercise]].

---

Related: [[4. Ground Truth Governance]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix A: Templates]] | [[Appendix F: Demo Repo Exercise]]

Back to [[Home]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Metric Dictionary

# Appendix D: Metric Dictionary

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Gate and Decision Rules]]

> AI reader note: this is the single list of metric names, definitions, denominators and sources used on the earlier pages. Quote the denominator whenever you quote a rate. Do not invent metric names. The authoritative text is `docs/guide/metrics-and-privacy.md`; the code is `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` and the catalogue in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/contracts.py`. If this page and the code disagree, the code wins and the page has a bug. The deployed service uses a different, wider comparator to decide HIGH than the experiment scorer; the HIGH and LOW definitions are owned by the presentation "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4).

---

## How to read this page

- Names are the metric keys stored on each tracked run. "Denominator" is the population the rate is divided by. A rate without its denominator is incomplete.
- **Source** names the function that computes the value: `aggregate_documents` and `evaluate_confidence_rows` in `metrics.py`, `build_smoke_report` in `tracking/smoke_report.py` (which stores them on the run), or the workbench analysis `paired_analysis.py`.
- **Reported** means stored on the run as a key. **Derived** means computed later from stored counts or rows, in an analysis or report, and not stored as a run key.
- **Catalogue** says whether the key is listed in the contract catalogue `iter_metric_definitions()` (`contracts.py`). A key can be stored without being catalogued; say so rather than guessing.
- Correctness in every row below means correctness against ground truth under the form's evaluation policy: **canonical decides**, exact, normalised and fuzzy are diagnostics. Never call a field wrong from an exact mismatch alone.

## Quality (correctness)

| Metric | Definition | Denominator | Source | Status | Catalogue | Use |
|---|---|---|---|---|---|---|
| `quality.canonical_micro` | Canonical matches over all evaluated fields | Evaluated fields | `aggregate_documents` | Reported | Yes | The decision metric |
| `quality.canonical_macro` | Mean of per-document canonical accuracy | Documents | `aggregate_documents` | Reported | No | Weights every document equally |
| `quality.primary_canonical_micro` | Canonical matches of the primary extraction (the same aggregate, stored under the primary name) | Evaluated fields | `build_smoke_report` | Reported | Yes | Extraction quality before the validator |
| `quality.exact_micro` | Exact matches over all evaluated fields | Evaluated fields | `aggregate_documents` | Reported | Yes | Diagnostic |
| `quality.exact_macro` | Mean of per-document exact accuracy | Documents | `aggregate_documents` | Reported | Yes | Diagnostic |
| `quality.normalized_micro`, `quality.normalized_macro` | Normalised matches (NFKC plus trim) over all fields, or averaged per document | Evaluated fields; documents | `aggregate_documents` | Reported | micro: Yes; macro: No | Diagnostic in the experiment scorer |
| `quality.fuzzy_micro`, `quality.fuzzy_macro` | Fuzzy-threshold matches (token-sort ratio at or above the policy threshold, default 90) | Evaluated fields; documents | `aggregate_documents` | Reported | micro: Yes; macro: No | Diagnostic, a near miss |
| `quality.avg_fuzzy_score` | Mean fuzzy score, 0 to 100 | Evaluated fields | `aggregate_documents` | Reported | Yes | Diagnostic |
| `quality.exact_micro_ci_lower`, `quality.exact_micro_ci_upper` | Wilson 95 percent interval for the exact micro rate | Evaluated fields | `aggregate_documents` | Reported | No | Judge small samples |
| `quality.exact_doc_std` | Standard deviation of per-document exact accuracy (population form, divides by the number of documents; 0 for fewer than 2 documents) | Documents | `aggregate_documents` | Reported | No | Spread across documents. Exact only, not canonical |
| `quality.validator_canonical_micro`, `_exact_micro`, `_normalized_micro`, `_fuzzy_micro`, `quality.validator_avg_fuzzy_score` | The same measures for the validator output | Validator-measured fields | `build_smoke_report` | Reported | Yes | Validator quality |
| `evaluation.documents_evaluated`, `evaluation.fields_evaluated` | Documents and cells that were actually scored | Documents; cells | `build_smoke_report` | Reported | No | After a BU promotion, `fields_evaluated` must equal the confirmed fields |
| `evaluation.validator_documents_evaluated`, `evaluation.validator_fields_evaluated` | The same counts for the validator | Validator-evaluated documents and fields | `build_smoke_report` | Reported | Yes | Validator coverage |

Rule: canonical decides. The same pair of values can be exact-wrong and canonical-right (a width-only difference), so an exact mismatch alone is never "wrong".

## Presence and coverage

| Metric | Definition | Denominator | Source | Status | Catalogue |
|---|---|---|---|---|---|
| `coverage.non_null_prediction` | Predicted non-null fields | Evaluated fields | `aggregate_documents` | Reported | Yes |
| `coverage.gt_non_null` | Ground-truth non-null fields | Evaluated fields | `aggregate_documents` | Reported | No |
| `coverage.missing_prediction` | Ground truth has a value, prediction empty | Cells whose ground truth is non-empty | `aggregate_documents` | Reported | No |
| `coverage.hallucinated_non_null` | Ground truth blank, prediction has a value (blank false positive) | Cells whose ground truth is blank | `aggregate_documents` | Reported | No |
| `coverage.empty_document` | Documents with no usable predicted value | Evaluated documents | `aggregate_documents` | Reported | Yes |
| `presence.precision`, `presence.recall`, `presence.f1` | Non-null presence: true positives over predicted non-null, over truth non-null, and F1 | Standard definitions over cell presence | `aggregate_documents` | Reported | No |
| `count.non_null_predictions`, `count.non_null_ground_truth`, `count.missing_predictions`, `count.hallucinated_non_null`, `count.empty_documents`, `count.presence_tp`, `count.presence_fp`, `count.presence_fn`, `count.presence_tn` | The underlying counts | Cells or documents | `aggregate_documents` | Reported | No |
| `coverage.validator_*`, `presence.validator_*`, `count.validator_*` | The same set for the validator output | Validator-evaluated cells | `build_smoke_report` | Reported | Validator rates: Yes |

## Confidence routing

Correctness here is canonical correctness against ground truth, joined to the HIGH or LOW label that the lane produced. The label comes from the comparison the lane used (the deployed service comparator in service lanes; the experiment confidence scorer in standalone runs): say which. A cell can be HIGH and wrong, or LOW and right.

| Metric | Definition | Denominator | Source | Status | Catalogue |
|---|---|---|---|---|---|
| `confidence.rows` | Rows that carry a HIGH or LOW label and were scored | n/a (the count) | `evaluate_confidence_rows` | Reported | No |
| `confidence.high_coverage` | HIGH rows | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.low_coverage` | LOW rows | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.high_precision` | Canonical-correct HIGH rows | HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.high_precision_non_null` | Correct HIGH rows with non-null predictions | Non-null HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.high_null_correctness` | Correct HIGH rows with null predictions | Null HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.escaped_high_wrong` | Canonical-wrong HIGH rows | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.low_error_recall` | Canonical-wrong LOW rows | All canonical-wrong rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.low_false_positive_rate` | Canonical-correct LOW rows: the share of LOW cells that were not errors | LOW rows | `evaluate_confidence_rows` | Reported | No |
| `confidence.exact_high_precision` | Exact-correct HIGH rows (diagnostic) | HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.exact_escaped_high_wrong` | Exact-wrong HIGH rows (diagnostic) | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.exact_low_error_recall` | Exact-wrong LOW rows (diagnostic) | All exact-wrong rows | `evaluate_confidence_rows` | Reported | Yes |
| `count.high_correct`, `count.high_wrong` | Canonical-correct and canonical-wrong HIGH rows | HIGH rows; confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `count.high_non_null_total`, `count.high_non_null_correct`, `count.high_null_total`, `count.high_null_correct` | The null and non-null splits of the HIGH rows | HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `count.low_total`, `count.low_correct`, `count.low_wrong`, `count.total_wrong` | LOW rows, correct and wrong LOW rows, all canonical-wrong rows | Rows | `evaluate_confidence_rows` | Reported | Yes |

Derived figures (not stored as run keys):

| Figure | Definition | Denominator | Where computed | Status |
|---|---|---|---|---|
| LOW percentage in reports | `LOW / (HIGH + LOW) * 100` per form-field pair; show the LOW count next to it | HIGH plus LOW rows of that pair | The confidence analysis scripts (for example `scripts/uat/analyze_uat_confidence.py`), `docs/guide/metrics-and-privacy.md` | Derived |
| Escaped HIGH-wrong over all rows | HIGH-wrong rows over all HIGH and LOW rows (equal to the key `confidence.escaped_high_wrong`) | All confidence rows | `paired_analysis.py` (`escaped_high_wrong_all_rows`) | Derived |
| Escaped HIGH-wrong over HIGH rows | HIGH-wrong rows over HIGH rows | HIGH rows | `paired_analysis.py` (`escaped_high_wrong_high_rows`) | Derived |

State which denominator you use: with 6 wrong cells among 80 HIGH rows out of 100, the two variants are 0.06 and 0.075 (ILLUSTRATIVE). A LOW row is not an error until a reviewer or a ground-truth comparison says so.

### The comparator statement, corrected

- Experiment scoring and ground-truth correctness: **canonical decides**. `canonical_match` is true when the symmetric, field-aware clean-up makes prediction and ground truth equal, so an exact match is also canonical. `normalized_match` (NFKC plus trim) is a separate diagnostic flag, not a correctness tier.
- The deployed service comparator: exact, canonical **or normalised** gives HIGH; fuzzy or no match gives LOW. Its normalised tier is wider than the experiment diagnostic of the same name.
- The experiment confidence scorer (`confidence/scorer.py`): exact or canonical gives HIGH, everything else LOW.
- An older note said that all three match types count as correct. That is true only of the deployed service comparator (Case HA).

## Run and reliability

| Metric | Definition | Denominator | Status | Catalogue |
|---|---|---|---|---|
| `run.documents_requested`, `run.documents_processed`, `run.documents_succeeded`, `run.documents_failed` | Document counts | Requested or processed documents | Reported | Yes |
| `run.document_concurrency` | Maximum concurrent documents used by the lane adapter | Configured value | Reported | Yes |
| `run.fields_extracted` | Mean extracted field slots per processed document | Processed documents | Reported | Yes |
| `response.logical_documents_requested`, `_succeeded`, `_failed` | Documents that satisfied the logical endpoint response contract | Requested documents | Reported | Yes |
| `reliability.retry_total`, `reliability.docs_with_retry` | Retry attempts, documents with a retry | Timed documents; documents | Reported | Yes |
| `reliability.error_count`, `reliability.docs_with_error` | Normalised lane errors, documents with an error | Run errors; documents | Reported | Yes |

The retry rate gate (at most 5 percent) is a derived figure: documents with a retry over documents run.

## Latency

| Metric | Definition | Denominator |
|---|---|---|
| `latency.total.mean_s` | Mean end-to-end time per evaluated document | Timed documents |
| `latency.total.p95_s` | 95th percentile (nearest rank) | Timed documents |
| `latency.primary.median_s`, `latency.primary.p95_s` | Primary extraction time | Primary-timed documents |
| `latency.validator.median_s`, `latency.validator.p95_s` | Validator extraction time | Validator-timed documents |

All are reported and catalogued. Comparable only under an identical execution contract (parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort). Otherwise report "not comparable". Concurrency above 1 is load evidence.

## Run identity tags (not metrics)

`ocr_eval.gt_sha256`, `ocr_eval.gt_scope_sha256`, `ocr_eval.dataset_kind`, `ocr_eval.bu_snapshot_id`, `ocr_eval.bu_snapshot_hash`, `ocr_eval.ticket`, `ocr_eval.role`. The matrix `dataset_hash` covers the inputs only; the ground-truth identity is `gt_sha256`.

## Comparability identities (derived by the workbench)

`form`, `dataset_release`, `evaluation_hash`, `document_set_hash`, `field_policy_hash`, `execution_contract_hash`. All present and equal: `PASS`. All present and one differs: `NOT_COMPARABLE`. One or more missing: `UNAVAILABLE`, which wins over a mismatch.

## Sample-size cheat sheet

| Population | One unit moves a rate by |
|---|---|
| 12 documents | about 8 points |
| 44 documents | about 2.3 points |
| 300 cells (demo) | about 0.33 points |
| 20 blank cells | 5 points |

---

Related: [[5. Metrics and Denominators]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix B: Glossary and FAQ]] | [[Appendix E: Gate and Decision Rules]]

Back to [[Home]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Gate and Decision Rules

# Appendix E: Gate and Decision Rules

Navigation: Previous: [[Appendix D: Metric Dictionary]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to decide what to do on a pass, a fail or an inconclusive result, and when to ask the user. Do not change thresholds yourself. The authoritative text for the gates is `docs/guide/metrics-and-privacy.md` (section "Gates for a candidate fix"); where this page and that file differ, the file wins and this page has a bug. Every number in an example is ILLUSTRATIVE.

---

## Gates against the worst baseline

Rule from the metrics guide: compare every candidate repeat with the **worst** baseline repeat. Use 3 baseline and 3 candidate repeats, staged: one baseline and one candidate first, and the other two of each only after an audited improvement. Every candidate repeat must pass.

| # | Gate | Rule | Direction |
|---|---|---|---|
| 1 | Target recall | Not lost | Higher is better |
| 2 | Blank false positives | Not higher | Lower is better |
| 3 | Accuracy | Not lower | Higher is better |
| 4 | HIGH precision | Not lower | Higher is better |
| 5 | HIGH coverage | Drop at most 2 points | Higher is better |
| 6 | Overall delta | At least -0.2 points | Higher is better |
| 7 | Escaped HIGH-wrong | Not higher | Lower is better |
| 8 | Regressions | Within the spread of the baseline repeats | Named, not hidden |
| 9 | p95 latency | At most 25 percent higher | Lower is better |
| 10 | Retries | At most 5 percent of documents | Lower is better |
| 11 | Failed documents | None | Lower is better |

Accuracy means canonical accuracy. HIGH precision, HIGH coverage and escaped HIGH-wrong come from the confidence rows; say which comparator produced the HIGH and LOW labels ([[7. Comparators, Scorers and the Noise Rules]]). The metric keys are in [[Appendix D: Metric Dictionary]].

### Where each threshold comes from

| Item | Kind | Source |
|---|---|---|
| The eleven gates above and their thresholds (2 points, -0.2 points, +25 percent, 5 percent) | Repository rule | `docs/guide/metrics-and-privacy.md`; applied by the BU Bugfix agent, phase 2 |
| 3 + 3 repeats, staged | Repository rule | Same file |
| Stop rule (above 95 percent, or three different approaches each under 2 points) | Repository rule | Same file |
| eKYC gates | Proposed baseline, kept in that project's bugfix profile until a human tunes them | Same file |
| "One document is 8 points with 12 marked documents" | Arithmetic from the metrics guide | Same file |
| Five documents per form is directional | Repository rule (evidence classes) | Same file |
| Worst baseline instead of average | Series guidance (the reasoning is on page 6) | This presentation |
| A/A control for a wording edit | Series guidance | Page 7 |
| Consistent regression (right in every baseline repeat, wrong in every candidate repeat) versus watch list | Series guidance | Page 6 |
| The demo's gate set and its tolerances | Demo choice (SIMULATION) | `eval_trust_demo/gates.json`; see [[Appendix H: Demo Repo Location and Mapping to Production]] |

Do not present a series guidance item as a repository rule, and do not present a demo choice as either.

## Outcomes and what to do

| Outcome | Meaning | Next step |
|---|---|---|
| PASS | Every gate passed in every candidate repeat, and no document is unexplainably worse | Proceed to the PR, with the result table and the per-document table |
| FAIL | At least one gate failed | Try the next lever, or get an owner-accepted trade-off recorded in writing |
| INCONCLUSIVE | The difference is inside the noise band | Measure more (repeats, cells, an A/A control), never a looser story |
| NOT COMPARABLE | Different ground truth, dataset version, evaluation policy, document set or execution contract (`NOT_COMPARABLE` from the workbench) | Make the conditions equal, or score both arms on each version |
| UNAVAILABLE | At least one comparability identity is missing; it wins over a mismatch | Record the missing identity, then rerun or recover it. Never treat it as equal |
| BLOCKED | A document is incomplete, identity drifts, the provider stripped images or the response was truncated | Fix the cause. Never turn a blocked result into zeros |

## Per-document check (before any PASS)

List every document whose target field got worse, even when the aggregate improved. Name them in the verdict and give the failure class: whitespace only, dropped, substituted, extra, empty. A document right in every baseline repeat and wrong in every candidate repeat is a consistent regression; a majority-only flip goes to the watch list. The table is template 5 in [[Appendix A: Templates]].

## An accepted trade-off record (ILLUSTRATIVE)

A regression the owner accepts is a recorded decision, not a footnote.

```
Decision key: accept_regression_<field>     Decided by: owner (user)     Date: <date>
Question: the candidate raises the target field from 9 to 12 of 12 documents and one document
          (printed layout) goes from 3 of 3 to 1 of 3. Accept?
Choice: accept, because <reason in one sentence>; follow-up lever <named>
Evidence: run ids <...>; per-document table attached
Where it is written: the PR description and the message to the business unit, in calm, factual wording
```

## Reading the result, in order

1. Target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips.
2. Whole form: canonical accuracy, escaped HIGH-wrong.
3. Collateral damage against the baseline spread (and the A/A control when one exists).
4. Latency, retries, failures, only if the execution contract is equal.

## Stop conditions for iteration

Stop when canonical accuracy exceeds 95 percent, or when three consecutive genuinely different approaches each gain less than 2 points. Repeating the same approach does not advance the streak. A refinement of the same approach after the streak triggers is allowed, but it does not replace trying a new lever.

## Escalation when a field stays wrong

When a field still fails after a second lane, higher resolution and two hint attempts, run at most three rounds of the diagnostic loop: view, adjust, predict without the diagnostic field, audit, repeat or stop. A probe pass is a hypothesis, not a fix (Case HO). After three rounds, or when the cause lies outside wording, record a negative result and ask the owner.

## What to ask the user

Always ask, and record the answer, for:

- Which dataset version to use when a newer frozen version exists (decision key `dataset_version`).
- Widening the document set (it means labelling more documents).
- Removing a field from the evaluation skip list (it changes the scoring of the frozen release).
- Freezing a ground-truth version.
- Accepting a regression or a failed gate as a trade-off.
- Any consumer-facing choice: empty value, type change, behaviour for stored jobs.

If the user is unavailable, take the safer default, record it as a default, and list it as an open item.

## What never to do

- Compare arms across ground-truth versions, or across comparators.
- Use a draft version as gate evidence.
- Fill an expected value from the pipeline's own output.
- Edit a frozen version, a manifest or a snapshot that a run used.
- Loosen a gate after a failure.
- Report a smoke test or a local run as DEV, UAT or production approval.
- Publish document values, keys or tokens.

## Honest limits of the gates

- The gates are guardrails for a small number of repeats, not a significance test. The final call uses named documents and judgement.
- Five documents per form is directional. One document is a large step on small sets, so report counts next to rates.
- A pass is local evidence. Production has its own verification.

---

Related: [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix A: Templates]] | [[Appendix D: Metric Dictionary]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Demo Repo Exercise

# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Gate and Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial. Give the exercises in order, one at a time, because each one builds on the state left by the previous one (the ledger chain and the runs). Wait for the user to run each command. Compare their output with the "Expected" lines and explain any difference; the exact lines and numbers are in the answer key, marked SIMULATION. Everything is synthetic. Do not give the answer key before the user has tried. Never ask the user to replace the invented data with real documents or values.

---

## Before you start

You need Python 3.12 or newer and the demo folder (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Work in a scratch copy and use `python3 -B`. Time: about 45 minutes for all five exercises, about 20 for exercises 1, 2 and 4.

```
W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W
D=datasets/invoice_demo
python3 -B -m unittest discover -s tests       # 128 tests, about 9 seconds
python3 -B tools/capture_expected.py --check   # PASS
python3 -B tools/synth.py data --root .
python3 -B tools/synth.py source --root .
python3 -B tools/synth.py runs --root . --scenario aa_noise
```

Expected: `OK` and `PASS`, then three lines ending `wrote 60 documents ...`, `wrote local_sources/tax_ids.csv ...` and `wrote 6 runs under runs/aa_noise (concurrency 1)`. The tools print a first line `SIMULATION: ...` every time; it is not repeated below. A non-zero exit code is often the lesson: check it with `echo $?` right after the command. The exit codes are listed in [[Appendix C: Command Reference]].

## Exercise 1: the label that costs 20 points

Score one run on the legacy ground truth `v1.0` (it has a typo in `docTitle` on every row):

```
python3 -B tools/ledger.py list --dataset-dir $D
python3 -B tools/abgate.py score --runs runs/aa_noise --gt $D/versions/v1.0 --run baseline_r1
```

Now fix the label through the ledger. Do it in the order: `decide`, `new`, `add-change`, `apply`, `verify`, `freeze`, then score the same run on the new version and read the changelog. The command lines are in [[9. Live Demo: The Eval Trust Demo Repo]], Moment 1 (use `--decision-key title_typo`, field `docTitle`, operation `replace_exact`, `--from-value INVOCE --to-value INVOICE`, `--expect-changed 60`). Before the `decide`, try the `add-change` once and write down what happens.

Questions:
1. Which two accuracy numbers do you see, and what is the number in brackets after the version?
2. The predictions did not change. Where did 20 points go?
3. What does `ledger.py log` show for the change?

## Exercise 2: make the ledger say no

Write down each message and the exit code. Rows 1 to 4 and 7 run on your main chain. Rows 5 and 6 need a disposable copy of the legacy root: `cp -R $D/versions/v1.0 datasets/probe_demo/versions/v1.0`, then `new --dataset-dir datasets/probe_demo --from v1.0 --to v1.1` and `add-change` with `--dataset-dir datasets/probe_demo`.

| # | Try | What to run (outline) |
|---|---|---|
| 1 | A change that nobody decided | `add-change` with a ticket that has no recorded decision |
| 2 | A decision that the agent recorded | `decide --ticket TKT-3 --key title_typo --choice x --decided-by agent`, then `add-change --ticket TKT-3 ...` |
| 3 | An edit to a frozen version | `add-change --version v1.1 --op set_if_blank --field docTitle --value INVOICE --expect-changed 1 ...` |
| 4 | A second child of one parent | `new --from v1.0 --to v1.2` while `v1.1` exists |
| 5 | A wrong expected count | on the copy: `replace_exact` with `--expect-changed 59`, then `apply` |
| 6 | A freeze on a probe alone | on the copy: the right count (60) with `--confirmation-kind pipeline_probe`, `apply`, then `freeze` |
| 7 | A hand edit | `printf x >> $D/versions/v1.1/ground_truth/ground_truth.csv` (make a `.bak` copy first), then `verify --all`; restore the file and verify again |

Then create a draft (`new --from v1.1 --to v1.2`) and try a value change on a customer-data field: `add-change --version v1.2 --field vendorName --op set_if_blank --value X --expect-changed 1 ...` (use a user decision of `TKT-2`). Keep the draft `v1.2` for exercise 3.

Questions:
1. Which rule protects privacy, and which protects against a pattern that matches too many rows?
2. Why is rebuilding from parent plus changes a stronger check than keeping a checksum file only?
3. Why does the `--decided-by agent` decision not count, and what does the demo not prove about a decision that says `user`?

## Exercise 3: the seven operations and the pin

Use the draft `v1.2`. Add the column `taxId` (`add_column`, `--label 'Tax id'`, `--trigger schema_change`, `--expect-changed 60`), fill it (`fill_from_file`, `--source local_sources/tax_ids.csv`, `--trigger bu_rule`, `--confirmation-kind bu --confirmation-ref ref-1`, `--expect-changed 50`), `apply` and `freeze`. Create `v1.3` and add: `replace_from_file` with `local_sources/tax_ids_corrected.csv` (`--expect-changed 5`), `drop_column` on `memo` (60) and `keep_documents` on `FileName` with `--value DOC_00` (51). `apply`, `verify --all`, `freeze`, `log`.

Then run the pin check three ways:

```
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.0
python3 -B tools/ledger.py decide --ticket TKT-9 --key dataset_version --choice 'stay on v1.0 for this ticket'
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.0 --ticket TKT-9
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.3
```

Questions:
1. Which operations ran, and which one of the seven did you only see refused?
2. What does the ledger store for `fill_from_file`, and where do the tax-id values live?
3. When does the pin check fire, and what does it prove when it passes?

## Exercise 4: gate four scenarios, then break the noise

For each scenario run `synth.py runs`, `abgate.py score` (with `--bu-gt`) and `abgate.py gate`, and fill the table.

```
for s in good_fix bu_only_trap aa_noise latency_regress; do
  python3 -B tools/synth.py runs --root . --scenario $s
  python3 -B tools/abgate.py score --runs runs/$s --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
  python3 -B tools/abgate.py gate  --runs runs/$s --target vendorName
done
```

| Scenario | Verdict and exit code | Which gates failed | Named documents |
|---|---|---|---|
| `good_fix` | | | |
| `bu_only_trap` | | | |
| `aa_noise` | | | |
| `latency_regress` | | | |

Then run the strict gate and the staged repeats:

```
python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName --strict
rm -rf runs/good_fix
python3 -B tools/synth.py runs --root . --scenario good_fix --repeats 1
python3 -B tools/abgate.py score --runs runs/good_fix --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
```

Questions:
1. In `bu_only_trap`, `overall_delta_ge_-0.2pts` still passes. Why, and which checks catch the damage?
2. The strict gate fails a candidate that changes nothing outside the reported document. How many cells do two repeats of the same baseline disagree on (the noise floor line)? What would you change to make a strict gate usable?
3. What happens with one repeat per arm, and what is the lesson for staged repeats?

## Exercise 5: three verdicts for "not the same", and a test that measures nothing

Part A: identity. Do each, then regenerate the scenario before the next part (older repeats and scores otherwise stay in the folder).

| Try | What to run (outline) | Expect exit |
|---|---|---|
| A different execution contract | `synth.py runs --scenario contract_drift`, `score` with `--bu-gt`, `gate` | |
| Different ground truth in the two arms | `synth.py runs --scenario good_fix`, `score` on `v1.1`, `score --gt $D/versions/v1.0 --run baseline_r1 --run baseline_r2 --run baseline_r3`, `gate` | |
| A missing item | `synth.py runs --scenario good_fix --no-contract`, `score`, `gate` | |
| Load evidence | `synth.py runs --scenario good_fix --concurrency 3`, `score`, `gate` | |

Part B (stretch): the test that measures nothing. Copy `gates.json` to `gates_skip.json` with `"skip_columns": ["vendorName"]`. Regenerate `bu_only_trap`, then score and gate it with `--gates gates_skip.json` on both commands.

Questions:
1. What is the difference between exit code 2 and exit code 3, and why is a missing item never "same"?
2. Why does the p95 gate show `LOAD (not applied)` in the last row?
3. In Part B, which number should have alerted you that the target field was no longer measured?

## Answer key (SIMULATION)

Every number was produced by running the commands above in a fresh scratch copy on 2026-11-27 with Python 3.12.4. Hashes, document ids and scores are invented. If your numbers differ, you changed a seed, `gates.json` or the order; the reference is `EXPECTED_OUTPUT.md`.

### Exercise 1

| Check | Expected |
|---|---|
| `list` | `v1.0     legacy   -        -  <- newest frozen` |
| Score on `v1.0` | `scored baseline_r1: accuracy 0.7700 on v1.0 (485ec372)` |
| `add-change` before `decide` | exit 1, `ERROR: no user decision 'title_typo' recorded for TKT-2 (decision not found or not decided by the user; run `decide` first)` |
| `apply` | `applied 1 change(s), changed cells per change [60]; gt sha256 67da4ac7124f` |
| Score on `v1.1` | `scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)` |
| `log` | `TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo` |

1. 0.7700 on `v1.0` and 0.9667 on `v1.1`; the number in brackets is the first 8 characters of the ground-truth hash (`485ec372`, then `67da4ac7`): the identity of the number.
2. The pipeline did not change. The ground truth had the title typo on all 60 documents, out of 300 scored cells (60 documents times 5 fields): 0.7700 is 231 of 300 cells and 0.9667 is 290 of 300, a gain of about 20 points.
3. One change with its ticket, trigger, field, operation, count 60, the confirmation and the decision key.

### Exercise 2

| # | Expected (exit 1 unless noted) |
|---|---|
| 1 | `ERROR: no user decision 'title_typo' recorded for TKT-2 ...` |
| 2 | `decide` prints `recorded decision 'title_typo' for TKT-3 (decided by agent)` (exit 0); `add-change` then prints `ERROR: no user decision 'title_typo' recorded for TKT-3 ...` |
| 3 | `ERROR: v1.1 is frozen and cannot change; create a child version` |
| 4 | `ERROR: v1.0 already has child v1.1; the chain is linear, build on the newest version` |
| 5 | `ERROR: TKT-2-1: expected 59 changed cells, would change 60` (nothing is written) |
| 6 | `ERROR: cannot freeze: ['TKT-2-1'] rest on pipeline_probe only; need bu or owner_rule confirmation` |
| 7 | `FAIL v1.1 (frozen)` with three lines: not reproducible from parent + changes; manifest ground-truth hash does not match; frozen ground-truth hash mismatch. After the restore: `ok   v1.1 (frozen)` |
| draft | `ERROR: field 'vendorName' is not public: values of customer-data fields must not reach the ledger (allowed: ['currency', 'docTitle']); use add_column plus fill_from_file with a local source file` |

1. The public-field rule protects privacy (customer values never reach the ledger; they come from a local source file). The expected count protects against a pattern that matches too many or too few rows.
2. A checksum file can be edited together with the data. `verify` rebuilds the ground truth from the parent and the change list and compares it with three hashes, so a hand edit must forge all of them.
3. The demo accepts only decisions whose label is `user`. It does not prove that a person typed it: `--decided-by` is a label. In the real workflow the same weakness exists, and the defence is review of the decision record, not the tool.

### Exercise 3

| Check | Expected |
|---|---|
| `add_column`, then `fill_from_file` | `recorded TKT-2-1 (add_column on taxId, expect 60)`, `recorded TKT-2-2 (fill_from_file on taxId, expect 50)` |
| `apply` on `v1.2` | `applied 2 change(s), changed cells per change [60, 50]; gt sha256 1ad78c1fd2df` |
| `apply` on `v1.3` | `applied 3 change(s), changed cells per change [5, 60, 51]; gt sha256 632943f40369` |
| `verify --all` before freezing `v1.3` | `ok` for `v1.0`, `v1.1`, `v1.2` and `v1.3 (draft)` |
| Pin on `v1.0`, no decision | exit 1, `PIN PROBLEM: plan pins invoice_demo:v1.0 but newer frozen version(s) exist: v1.1, v1.2, v1.3; ...` |
| Pin on `v1.0`, with `--ticket TKT-9` | `PIN OK: invoice_demo:v1.0 is older than v1.1, v1.2, v1.3, and the decision 'dataset_version' is recorded` |
| Pin on `v1.3` | `PIN OK: no newer frozen version descends from invoice_demo:v1.3` |

1. Ran: `replace_exact` (exercise 1), `add_column`, `fill_from_file`, `replace_from_file`, `drop_column`, `keep_documents`. Seen only refused: `set_if_blank` (frozen version, non-public field); the demo's tests cover it filling blank cells of a public field.
2. The file name and its SHA-256, never the values; the values stay in the local file, which is not versioned.
3. It fires when a frozen descendant of the pinned version exists (drafts and unrelated branches are ignored). Passing with a decision proves that a decision with the key `dataset_version` exists, not what it chose or who made it.

### Exercise 4

| Scenario | Verdict and exit | Gates that failed | Named documents |
|---|---|---|---|
| `good_fix` | PASS, 0 | none | none worse; one on the watch list |
| `bu_only_trap` | FAIL, 1 | `accuracy_not_lower`, `no_target_doc_consistently_worse`, `bu_pack_no_case_worse` | WORSE `DOC_005`, `DOC_008`; watch `DOC_001`, `DOC_002`, `DOC_003`, `DOC_004`, `DOC_007`; BU case worse `BU_002|invoiceTotal` |
| `aa_noise` | PASS, 0 | none | none |
| `latency_regress` | FAIL, 1 | `p95_latency_le_+25pct` only | none |

Strict on `good_fix`: FAIL on four gates (`target_recall_not_lost`, `accuracy_not_lower`, `high_precision_not_lower`, `escaped_high_wrong_not_higher`). Noise floor line for `good_fix`: two repeats of the same baseline differ on up to 15 of 300 cells. One repeat per arm: a warning `fewer than 3 repeats per arm; spread and majority are weak evidence`, tolerance 0.0, and FAIL on four gates including `no_target_doc_consistently_worse` (6 documents), although the same fix passed with three plus three.

1. The aggregate is dominated by the many untouched cells, and the allowance includes the baseline's own spread. Only the named-document checks (`no_target_doc_consistently_worse`, `bu_pack_no_case_worse`) catch the damage.
2. More repeats or more cells, not a looser story: a gate tighter than the noise raises false alarms.
3. With one repeat there is no spread to learn the noise from, so chance can fail a good fix. One plus one is a screen; the decision comes from three plus three after an audit.

### Exercise 5

| Try | Expected |
|---|---|
| Different contract | exit 2, `NOT COMPARABLE: execution_contract_hash mismatch` (two contract hashes listed) |
| Different ground truth | exit 2, `NOT COMPARABLE: dataset_release mismatch, document_set_hash mismatch; runs were scored against different ground truth; arms are never compared across versions` |
| Missing item | exit 3, `UNAVAILABLE: execution_contract_hash unavailable; a missing item is never treated as 'same', ...` |
| Load evidence | exit 0, `PASS`; the p95 row shows `LOAD (not applied)` and a note about 3 workers |

1. Exit 2: the items exist and differ. Exit 3: an item is missing, so nobody can say whether the arms were measured the same way; "unknown" is never "same". A missing item wins over a mismatch.
2. Latency under load is load evidence, not a latency comparison; the demo shows the row but does not apply it.
3. (Part B) The count of scored cells (300 to 240) and the missing named documents. A test that measures nothing looks like a pass on the target field. Delete `gates_skip.json` afterwards and score again with the normal gates.

Part B result: with `vendorName` skipped, the scored cells drop from 300 to 240 (the noise floor line says `of 240 cells`), the target gates show 0.0 against 0.0 and PASS, and no `vendorName` document is listed as WORSE. The verdict is still FAIL, but only because of `accuracy_not_lower` and the BU case `BU_002|invoiceTotal`: the damage that the normal run names (`DOC_005`, `DOC_008`) is invisible.

## Stretch ideas

- Add a scenario to `SCENARIOS` in `tools/synth.py`, for example a candidate that fills blank cells with values, and see which gate names it; run `capture_expected.py` and the tests afterwards (the capture check fails while `EXPECTED_OUTPUT.md` is out of date).
- Raise `--repeats` to 5 and watch the spread, the watch list, the strict-mode verdict and `variance.py --runs runs/aa_noise --arm baseline` (MEDIUM exists only from five repeats).
- Run `check_parity.py` and read the `KNOWN DIFFERENCES`; pick one and decide whether it matters for your own evaluation.

---

Related: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake, and to diagnose a problem they describe. Each row has what went wrong, why it hurts, and what to do instead. Case letters point to the Case index on page 8. Numbers in rows are ILLUSTRATIVE unless a case says they come from the repository.

---

## Ground-truth mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 1 | Editing the ground-truth file by hand | Nobody can say what changed, when or why. Past scores become unverifiable. | Record a change, rebuild with the tool, verify the hash. |
| 2 | Fixing a mistake inside a frozen version | The pinned hash no longer matches the runs that used it. | Create a child version. |
| 3 | Filling an expected value from the pipeline's own output | You score the system against itself. | Use the BU value, or an explicit owner rule recorded as a decision. Say the value is derived. |
| 4 | Copying a ground-truth value into a configuration rule without checking it | A wrong label becomes a wrong rule that produces the error it was meant to measure (Case A). | Verify the label first. When ground truth changes, check the profile for rules that force the same field. |
| 5 | Treating an unconfirmed empty cell as an expected blank | Correct predictions on unknown cells are scored as false positives. | Use a scope: only confirmed fields count. |
| 6 | Putting customer values in a ledger, a ticket or a note | Data leak. | Use a git-ignored source file with `add_column` and `fill_from_file`; record its name, hash and count. |
| 7 | Using a self-authored pseudo-ground truth without re-checking it | It carries your own mistakes. | Re-verify it visually, like model output. |
| 8 | Saving the file without the byte-order mark | Spreadsheet software shows Japanese text as garbage. | Let the tool write the file. `verify` fails without the mark. |
| 9 | Freezing a version that holds a `pipeline_probe` confirmation | The system would be scored against itself. | Get a `bu` or `owner_rule` confirmation first; the tool refuses otherwise. |
| 10 | Guessing `--expect-changed` | The count exists to catch a pattern that matched more or fewer rows than intended. | Count first, then record. A mismatch stops the build. |
| 11 | Changing a confirmed field that sits in the policy skip list | The field was never scored, so the change proves nothing, and the ledger refuses it. | Ask the owner whether the skip list may change; it also changes the frozen release's scoring (Case C). |
| 12 | Believing frozen and reviewed truth must agree | A reviewer may find a label the frozen version got wrong (Case R). | Record the disagreement as a decision, then fix through a new version if many rows are affected. |

## Version and identity mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 13 | Choosing the "newest" version by folder name, sort order or memory | You may compare against the wrong data (Case BI). | Read the chain with `dataset_version.py list`: the newest is the last frozen descendant of the pin. |
| 14 | Swapping dataset and version in a pin, or pinning a dataset without a ledger | The newer-version check goes blind. | Pin `<dataset folder>:<version>` and read it by eye. |
| 15 | Comparing arms scored on different ground truth | The difference is the label, not the change. | Score both arms on each version. |
| 16 | Comparing runs from different sessions | Results drift (Case HN). | Run baseline and candidate back to back, interleaved. |
| 17 | Using a draft version as gate evidence | A draft can still change. | Freeze first, or label the run a probe. |
| 18 | Leaving stale pins in profiles and documents after a new version | People keep using the old set for weeks. | After a new frozen version, update the active-version setting and search for the old name. |
| 19 | Using a release copy of ground truth that lacks later fields | Correct output is scored wrong (Case AP). | Compare the copy with the newest frozen version before scoring. |
| 20 | Assuming the pin check proves the right choice | It proves a `dataset_version` decision exists, not what it chose. | Read the recorded choice. |
| 21 | Quoting a score without its identity | Nobody can reproduce or reject it. | Print the identity line next to the number (page 2). |

## Experiment mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 22 | Trusting the reported document | Other documents may break (Case B). | Run the release set and name every document that got worse. |
| 23 | Launching all six runs at once | You spend six runs on a candidate that fails in one. | One baseline and one candidate first, then the rest after an audited improvement. |
| 24 | Changing more than one thing in a variant | You cannot tell which change caused the effect. | One change per variant. |
| 25 | Document-specific wording in a hint | It overfits to one document. | General wording only. |
| 26 | Running every document in the input folder | Documents without ground truth prove nothing. | Run only documents with ground-truth rows. State how many have a target value. |
| 27 | Reading only the aggregate | Aggregates hide named regressions (Case AG). | Read the target field, then the whole form, then the collateral, then name the documents. |
| 28 | Believing a probe pass is a fix | A probe changes behaviour (Case HO). | Treat it as a hypothesis. Run the frozen-dataset A/B. |
| 29 | Iterating the same approach again and again | The same approach does not advance the stop rule. | Try a genuinely different lever. |
| 30 | Expecting a stochastic model to give the same counts after a fix | HIGH and LOW counts move even at temperature 0 (Case AB). | Diff the targeted fields only, and judge against the baseline spread. |
| 31 | Skipping the A/A control for a wording edit | Any edit may move HIGH-wrong into the noise band. | Run an A/A control and read the band first. |
| 32 | Rerunning an arm that already exists | Time and provider load are wasted (Case HP). | Look in the tracking store by ticket tag, role tag and dataset-version label before any rerun. |
| 33 | Searching scratch folders for older runs | They are cleaned and hold nothing after a day. | Use the tracking client or `ticket_runs_summary.py`. |
| 34 | Using intended settings instead of the effective ones | The arm may never have run the new model (Case Q). | Read the effective value from the run log and put it in the identity. |
| 35 | Using a harness that renders larger images than production | A gain on the harness is not a gain on the service (Case AU). | Match input size and image detail to the deployed service. |

## Metric and reporting mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 36 | Saying "exact, canonical and normalised all count as correct" | True only of the deployed service comparator (Case HA). In experiment scoring and ground-truth correctness, canonical decides; exact and normalised are diagnostics. | Say which comparator made the label, and use canonical for correctness. |
| 37 | Deciding correctness by exact mismatch alone | A width-only difference is exact-wrong and canonical-right (Case S). | Canonical decides; exact only diagnoses. |
| 38 | Comparing HIGH and LOW labels from the service with labels from the experiment scorer | The two accept different tiers. | Compare only labels made by one comparator. |
| 39 | Quoting a rate without its denominator or count | A 100 percent rate on three rows is weak evidence. | Show the count and the denominator. |
| 40 | Computing the LOW rate over a form-wide denominator | It is diluted by other fields. | `LOW / (HIGH + LOW)` per form-field pair, with the LOW count beside it. |
| 41 | Treating a LOW row as an error | LOW is a routing signal; it is not an error until a reviewer or ground truth says so. | Quote the LOW false positive rate and its LOW denominator. |
| 42 | Mixing the two escaped HIGH-wrong denominators | Over all rows and over HIGH rows give different numbers. | State which denominator you use. |
| 43 | Treating missing ground truth as zero | It makes the score look worse than it is. | Missing is unavailable. |
| 44 | Comparing latency under different execution contracts | The numbers measure the contract. | Say "not comparable"; treat concurrency above 1 as load evidence. |
| 45 | Treating `UNAVAILABLE` as equal, or as a pass | A missing identity hides a mismatch. | Record the missing identity; `UNAVAILABLE` wins over `NOT_COMPARABLE`. |
| 46 | Blaming the pipeline when a list field looks wrong | The scorer may have compared the list as text (Case AQ). | Rule out a scoring artifact first. |
| 47 | Calling a smoke test or a local run approval | BU and production test elsewhere. | Say what was verified and where. Say "not production approval". |

## BU pack mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 48 | Promoting a case without reading how many fields the BU pass scored | A confirmed field in the skip list is never scored, so the case scores nothing (Case C). | After promotion, `evaluation.fields_evaluated` must equal the number of confirmed fields. |
| 49 | Promoting without `--fields` when BU confirmed only some fields | The whole row counts, with unknown cells scored as blanks. | Always pass the confirmed fields unless the whole row is verified. |
| 50 | Editing or deleting a snapshot that a run used | The run can no longer be reproduced. | A changed expectation is a new promotion in a new snapshot. |
| 51 | Mixing the BU pack and the benchmark in one number | Tuned-on cases inflate the score. | Report them separately, with and without tuned-on cases. |
| 52 | Never checking that the regression case can fail | The case protects nobody. | On the broken build it must fail; on the fix it must pass. |
| 53 | Confirming the same field twice for one shared document | The field counts twice and its owner is unclear (Case HB). | Each ticket confirms its own fields; the document runs once. |
| 54 | Promoting a copy that BU edited instead of the original | The input is not what production saw. | Take the original from storage. |

## Decision and communication mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 55 | Accepting a regression silently | It reappears as a surprise later. | Record it as a decision and write it in the PR and the BU message in calm, factual wording. |
| 56 | Looser gates after a fail | You hide the signal. | Measure more, or get an owner-accepted trade-off in writing. |
| 57 | Reporting only the good case | Peers cannot trust the result. | Report negative results too, with evidence. |
| 58 | Deciding a consumer-facing choice alone | Empty value, type change or stored-job behaviour belongs to the owner. | Ask, record, and list unanswered items as open. |
| 59 | Editing frozen ground truth in place to add columns | A frozen version never changes (Case O). | Add the columns through ledger operations, each with a confirmation level. |
| 60 | Chasing an intermittent bug with one run | One run cannot show a rate (Case I). | Compare counts over enough runs, for example 0 of 60 against 2 of 30, and say it is a rate. |

---

Related: [[Appendix E: Gate and Decision Rules]] | [[8. Case Studies: Numbers That Lied]] | [[5. Metrics and Denominators]] | [[7. Comparators, Scorers and the Noise Rules]]

Back to [[Home]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Demo Repo Location and Mapping to Production

# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: use this page to tell a user where the demo repo is, how to run it, how each part relates to the real code, and what it deliberately leaves out. Do not claim the demo is the production code, and do not present its gates as the approval procedure. The mapping below was read from the demo's own `check_parity.py` and the module headers, and the paths were checked to exist at the time of writing; names of real modules are repository paths, not links. All demo data is synthetic (SIMULATION).

---

## Where it is

The demo repo is the folder `eval_trust_demo` next to these pages, in the workspace at `notion/ocr-eval-trust-framework/eval_trust_demo/`. It is a plain folder of files with no dependencies and no network access. To share it, copy the folder. Work in a scratch copy: `W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W`.

## What you need

- Python 3.12 or newer (the tests and every page in this package were run on 3.12.4).
- Nothing else for the demo: standard library only, no packages, no accounts, no data.
- Optional: the real repository next to the demo and the package `pydantic`, for `tools/check_parity.py`. Without them it prints SKIPPED (exit 3) and the related test is skipped.

## Layout

```
eval_trust_demo/
  README.md
  EXPECTED_OUTPUT.md          real output of 79 commands, captured by capture_expected.py
  gates.json                  gate settings
  .gitignore                  generated folders are not versioned
  tools/
    common.py                 hashing, two-row-header CSV I/O, normalisation
    synth.py                  synthetic ground truth, local sources, simulated runs (seeded)
    ledger.py                 the ground-truth version ledger
    pin.py                    the newest-frozen pin check
    comparability.py          NOT_COMPARABLE and UNAVAILABLE rules
    variance.py               run-to-run stability of predicted values
    abgate.py                 score runs against a version, then gate
    capture_expected.py       writes or checks EXPECTED_OUTPUT.md
    check_parity.py           read-only comparison with the real code
  tests/test_demo.py          128 tests
```

Generated when you run the commands (git-ignored): `datasets/`, `runs/`, `cases/`, `local_sources/`, `.synth/`. Delete them to start again.

## Run the checks

```
python3 -B -m unittest discover -s tests       # 128 tests, about 9 seconds
python3 -B tools/capture_expected.py --check   # PASS when EXPECTED_OUTPUT.md is current
python3 -B tools/check_parity.py               # compare with the real code (read-only)
```

Expected: `OK`, `PASS`, and on the last line of the parity check `RESULT: all 187 checks agree` (at the time of writing). The tests work on temporary folders and never touch yours. Time-sensitive counts (tests, checks, commands in `EXPECTED_OUTPUT.md`) are as of 2026-11-27: trust the tools' own output over this page.

## How the demo maps to production

| Demo piece | Production piece (repository path) | Same idea | Difference |
|---|---|---|---|
| `tools/ledger.py` | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` and the lineage module `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py` | Parent plus change records; draft, frozen and legacy status; the same seven operations; exact expected counts; confirmation levels `bu`, `owner_rule`, `pipeline_probe`; linear chain; frozen means final; a probe alone cannot freeze | The public-field allow-list is another, longer-lived list; no created, frozen or decision dates; no input documents or manifest input hashes; `verify` does not check input files |
| `ledger.py decide` (writes `cases/<ticket>.json`) | `case.py decide` in `ocr_eval_projects/scripts/bugfix/case.py`; the ledger reads decisions from the ticket case files | A recorded user decision per change, found by key | The demo's `--decided-by` is a label, as in production; production also records the question and the choice from a real ticket |
| `tools/pin.py` | `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py`, reached through `case.py plan --dataset-version` and the validate rule | A frozen descendant of the pinned version makes an older pin need a `dataset_version` decision; drafts and unrelated branches are ignored | In production the check runs inside the ticket tool with its own wording; the demo is a plain command |
| `tools/comparability.py` and the gate's first step | `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py` | Six items must be present and equal (form, dataset release, evaluation hash, document set, field policy, execution contract); a different item gives `NOT_COMPARABLE`; a missing item gives `UNAVAILABLE`; a missing item wins over a mismatch | Production reads the items from tracked runs and tags; the demo reads `score.json` and `run.json` |
| `tools/common.py` (canonical comparison) and `abgate.py score` | The experiment scorer `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` and the matrix runner `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py` with MLflow tracking | Correctness is the canonical comparison (exact or canonical match); a score is stored with the ground-truth hash | Production stores the hash as run tags in MLflow and has presence, coverage and interval aggregates; the demo computes eight own metrics |
| `tools/variance.py` | `ocr_eval_mlflow/src/ocr_eval_mlflow/variance/analyzer.py` | Majority vote per document and field: HIGH when all repeats agree, MEDIUM from 80 percent, LOW below | The demo prints a short table; production writes reports and CSVs |
| `tools/abgate.py gate` | The experiment protocol of [[6. The Experiment Protocol]] and the gates in the ticket plan | Worst baseline repeat, the baseline's own spread as the noise allowance, every worse document named, the BU pack separately, latency separately | These rules are demo choices that follow the series guidance; the real final call is a recorded human review with the same evidence |
| `bu_reported_cases/<label>/ground_truth/ground_truth_scope.json` | The BU case scope: `case.py snapshot` and `case.py materialize` write a scope file next to the merged ground truth | Only the confirmed cells of a BU case are scored | The demo's three BU cases are generated; production snapshots come from promoted tickets |
| `gates.json` `skip_columns` | The evaluation policy `gt_skip_columns` | A column can be removed from scoring (and then it is not measured) | Production has one policy per form and refuses to promote a case for a skipped field |
| `synth.py runs --concurrency` | The matrix option `--document-concurrency` | More than one worker makes latency load evidence | In the demo the p95 gate is shown as `LOAD (not applied)`, a demo choice |
| `tools/synth.py` | Real pipeline runs | Per-cell predictions with confidence and a latency per run | Cell errors are independent random draws; real errors cluster by document and layout |

Where the demo and the real code were compared, `check_parity.py` runs 187 checks in eight sections (vocabulary, operations, record validation, status rules, pin check, comparability, canonical comparison, variance) and all agree at the time of writing. That is evidence about the rules the demo copies, not about the rest of the real system.

## Honest gaps (not mirrored)

The list is the demo README's "Not mirrored" list; `check_parity.py` prints the full version under `KNOWN DIFFERENCES`.

| Real behaviour | What the demo does instead |
|---|---|
| Public-field allow-list of the real ledger | Values are allowed only for `currency` and `docTitle` |
| Created, frozen and decision dates | None, so that the output is byte-stable |
| Input documents, the tracking manifest with input hashes, `verify` of inputs | A one-line manifest and no inputs |
| Version listing order, no "newest" mark in the real `list` | Numeric sort and a `<- newest frozen` mark; the demo `verify` also reports a non-linear chain, the real `verify` does not (the real `new` refuses a second child) |
| Decisions come from ticket case files | `cases/<ticket>.json` written by `decide` |
| The pin check runs inside the ticket tool and looks only at the key of a recorded decision | A plain command with its own wording |
| The deployed service comparator has a normalised tier (see the package on confidence and review economics) | Exact and canonical only, as in the experiment scorer |
| Evaluation aggregates (presence, coverage, intervals) | Eight own metrics |
| Gate: a recorded human review | A scripted gate with demo thresholds in `gates.json` |
| Staged repeats are a procedure with an audit between stages | Nothing enforces the stages; the demo only shows why one plus one is weak |
| `owner_confirmed` is a status of the expected value in the ticket tooling, not a ledger confirmation kind | Both the real ledger and the demo refuse it as a confirmation kind |

## Known limits of the demo

- Cell errors are independent draws. Real errors cluster, so real noise is lumpier and a real A/A control matters even more.
- The consistent-regression rule ("every baseline repeat right, every candidate repeat wrong") is robust to chance but can miss a real regression that shows in two of three repeats; those documents go to the `watch` list. The gate has no statistical test: it is a guardrail, not proof.
- Latency is simulated. It shows the gate mechanics, not real timing.
- The demo has no security model. It illustrates rules, not a defence: a person with write access can edit any file in the folder, and the demo does not claim otherwise.

## How to extend it

| To do this | Change this |
|---|---|
| Add a scenario | `SCENARIOS` in `tools/synth.py` |
| Change gate settings | `gates.json` |
| Add a ledger operation | `tools/ledger.py` and a test (the parity check compares the operation list with the real one) |
| Add a metric or a gate | `tools/abgate.py` |

After any change that alters output, run `python3 -B tools/capture_expected.py` and commit the new `EXPECTED_OUTPUT.md`; the tests fail while it is out of date. Then run the 128 tests.

## Data note

Every value is generated. Vendor names, amounts and tax ids are invented. Do not replace the synthetic data with real documents or real values, and do not paste real output into this page.

---

Related: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Appendix F: Demo Repo Exercise]]

Back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 4 and 6 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
