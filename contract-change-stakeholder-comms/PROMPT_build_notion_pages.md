# PROMPT: Build the "Contract Changes and Stakeholder Communication" Notion pages

> How to use: copy EVERYTHING below the line "=== START OF PROMPT ===" down to "=== END OF PROMPT ===" and paste it into the other LLM. The prompt is self-contained: it holds the instructions and the full text of all 19 pages.

=== START OF PROMPT ===

# ROLE

You are a meticulous technical documentation engineer and Notion workspace builder. You build clean, consistent, well-linked Notion page hierarchies from supplied text. You follow instructions literally, you do not invent content, and you report honestly what you did and did not do.

# GOAL

Create a set of 19 linked Notion pages (1 Home page, 10 numbered content pages, 8 appendix pages) for an internal company presentation titled "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message". The presentation is for AI engineers who fix tickets about API output, PMs and BU liaisons who relay the answer, the director who owns the risk of a breaking change, QA engineers and auditors who read what was promised, and new engineers who meet their first "the value is right but BU says it is wrong" ticket. It explains why right values still get rejected, the three ideas (shape at the boundary, record the decision, say only what is proven), how to choose between the accuracy, contract and defect tracks, design options and their blast radius, the mechanics of how a list field reaches the consumer, the decisions to record and who makes them, the message set (Jira comment, PM comment, BU message, manager email), case studies, a workshop of six paper exercises with an answer key, and a minimum version a team can adopt tomorrow. It has no demo repository: the workshop works on paper, and every message, value and number in the workshop is invented and labelled SIMULATION or ILLUSTRATIVE.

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
Home: Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message
  1. Why Right Values Still Get Rejected
  2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven
  3. Accuracy, Contract or Defect: Choosing the Track
  4. Design Options and Blast Radius
  5. Mechanics: How a List Field Reaches the Consumer
  6. Decisions to Record and Who Makes Them
  7. The Message Set: Jira, PM, BU, Manager
  8. Case Studies: Contract and Communication Cases
  9. Workshop: Paper Exercises
  10. Minimum Version You Can Adopt Tomorrow
  Appendix A: Templates
  Appendix B: Glossary and FAQ
  Appendix C: Command Reference
  Appendix D: Decision Catalogue
  Appendix E: Wording and Approval Rules
  Appendix F: Workshop Exercise Answer Key
  Appendix G: Common Mistakes
  Appendix H: Source Map and Where to Look in the Repository
```

The exact Notion titles to use (these are the link targets):

| Page | Exact Notion title |
|---|---|
| Home | Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message |
| 1 | 1. Why Right Values Still Get Rejected |
| 2 | 2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven |
| 3 | 3. Accuracy, Contract or Defect: Choosing the Track |
| 4 | 4. Design Options and Blast Radius |
| 5 | 5. Mechanics: How a List Field Reaches the Consumer |
| 6 | 6. Decisions to Record and Who Makes Them |
| 7 | 7. The Message Set: Jira, PM, BU, Manager |
| 8 | 8. Case Studies: Contract and Communication Cases |
| 9 | 9. Workshop: Paper Exercises |
| 10 | 10. Minimum Version You Can Adopt Tomorrow |
| A1 | Appendix A: Templates |
| A2 | Appendix B: Glossary and FAQ |
| A3 | Appendix C: Command Reference |
| A4 | Appendix D: Decision Catalogue |
| A5 | Appendix E: Wording and Approval Rules |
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
- Tags (only if properties are supported): `OCR`, `API contract`, `Stakeholder communication`, `Jira`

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
4. Mermaid code blocks exist on pages 2, 3, 5, 6 and A5, with language set to Mermaid.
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
4. A "Paste procedure" of at most 10 numbered steps for building this in Notion by hand, including: create Home and child pages first, paste each body, set code-block language to Mermaid for the diagrams (pages 2, 3, 5, 6 and A5), turn `@Page Title` into page mentions, and how to verify backlinks.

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
Notion title: Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message

# Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message

> Home page. Sub-pages are listed in the contents table below.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who fix tickets about API output, PMs and BU liaisons who relay the answer, the director who owns the risk of a breaking change, QA and auditors who read what was promised, and new engineers who meet their first "the value is right but BU says it is wrong" ticket
**Length:** 30 minutes (core path) or about 69 minutes (extended path, including the full 20-minute workshop, planned time, ILLUSTRATIVE)

---

## The idea in one sentence

When an extracted value is right but the consumer rejects it, the defect is often the shape (a string where a list is needed, `null` where `[]` is expected), so change the shape at the API boundary behind a per-form switch, record every consumer-facing decision with the name of who made it, and write each message (Jira, PM, BU, manager) with only what the evidence proves.

## Who this is for

You may recognise these problems:
- BU reports a field as wrong, and when you compare it with the document the value is correct; only its type or structure does not fit the consumer.
- A breaking type change reached consumers without a dated notice, or the notice did not say what happens to jobs that were already stored.
- Nobody wrote down who chose `null` or `[]`, so the choice was made silently by whoever coded it.
- A message said "approved" after a local run, or "BU is wrong" after a correct output.
- A fix was claimed, BU repeated the test, and the answer was "still wrong"; the thread turned into blame.
- A rollback note said "remove the key and everything returns to text", and that was only partly true.
- The documentation page for the field names did not change, so consumers learned the new type from the first failing call.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, one exercise from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, with the full workshop on page 9 (answer key in Appendix F) | about 69 minutes (ILLUSTRATIVE planning figure) |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (5 min), page 4 (5 min), page 5 (5 min), page 9 one exercise only (5 min), page 10 (3 min). That is 30 minutes. The extended path adds page 6 (6 min), page 7 (8 min), page 8 (10 min) and the other 15 minutes of the workshop on page 9, which is 39 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director | When is a change to what we return a breaking change, and who accepts it? | [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[6. Decisions to Record and Who Makes Them]], [[8. Case Studies: Contract and Communication Cases]] |
| PM or BU liaison | What do I tell BU, and what must never be in the message? | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix E: Wording and Approval Rules]], [[1. Why Right Values Still Get Rejected]] |
| AI engineer | How do I choose the track and the design with the smallest blast radius? | [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[4. Design Options and Blast Radius]], [[5. Mechanics: How a List Field Reaches the Consumer]], [[Appendix C: Command Reference]] |
| QA or auditor | What evidence backs each sentence in a message? | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix D: Decision Catalogue]], [[Appendix E: Wording and Approval Rules]] |
| SRE or DevOps | What happens to stored jobs and to a rollback? | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[4. Design Options and Blast Radius]], [[Appendix H: Source Map and Where to Look in the Repository]] |
| New engineer | What do I do on my first contract ticket? | [[10. Minimum Version You Can Adopt Tomorrow]] | [[9. Workshop: Paper Exercises]], [[Appendix A: Templates]], [[Appendix G: Common Mistakes]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Right Values Still Get Rejected]] | Five rejection vignettes (type, structure, empty value, separator, scorer) and the three questions behind them | 3 min |
| 2 | [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | The three ideas, a diagram of where each lives, what the approach is not | 4 min |
| 3 | [[3. Accuracy, Contract or Defect: Choosing the Track]] | The triage table, a decision tree, the neighbouring scenarios that look like contract tickets | 5 min |
| 4 | [[4. Design Options and Blast Radius]] | Five design options, a blast-radius table, how to write the options sheet | 5 min |
| 5 | [[5. Mechanics: How a List Field Reaches the Consumer]] | The verified path from config key to `GET /v1/result`, the effect on confidence, stored jobs and rollback, the splitter | 5 min |
| 6 | [[6. Decisions to Record and Who Makes Them]] | The four contract decisions, the expected-value levels, defaults, how a decision is recorded and what the validator checks | 6 min |
| 7 | [[7. The Message Set: Jira, PM, BU, Manager]] | Structure and limits of the four messages, status gates, the field-name page, the consumer notice | 8 min |
| 8 | [[8. Case Studies: Contract and Communication Cases]] | At least eight contract and communication cases and the case index | 10 min |
| 9 | [[9. Workshop: Paper Exercises]] | Six paper exercises with invented data tables | about 20 min, estimate (5 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set that needs no tooling, what this approach is not, when it is overkill | 3 min |
| A | [[Appendix A: Templates]] | Four message templates, decision record, consumer notice, field-doc row, design options sheet | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Verified commands, marked read-only or writing | reference |
| D | [[Appendix D: Decision Catalogue]] | Each decision key with options, default, owner and effect | reference |
| E | [[Appendix E: Wording and Approval Rules]] | Correct and incorrect wording pairs, the ask-before list, status gates | reference |
| F | [[Appendix F: Workshop Exercise Answer Key]] | Answers to the six exercises | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Source Map and Where to Look in the Repository]] | Where each fact lives in the repository | reference |

## Three kinds of statement

This document separates three kinds of statement.
- **Repository rule**: written in a shared-rules file, an agent file, a template, a script or the service code, and checkable there. Pages name the file or the script.
- **Series guidance**: our advice in this series. It is labelled "guidance" or "series analysis". The decision tree, the blast-radius table and the safer defaults are guidance.
- **Workshop choice**: invented data for the paper exercises. It is labelled SIMULATION. No sample message in this document is a real message.

## Honest limits, up front

- The shaping mechanism described here fits one kind of change: a field that the pipeline keeps as text and that the API returns as a list. Other contract changes (a new field, a rename) need other code.
- The decision validator only refuses an empty decision list on the contract track. It does not check that the four named decisions exist. The discipline is manual.
- The tool that compares a baseline and a candidate is tied to one form's folder and one default field. Its list check splits on line breaks only, while the service splits on more separators.
- The shape marker is stored with each job, so removing the config key reverts new jobs only.
- There is no automatic consumer notice in the repository. A breaking change is announced by a person.
- No page measures how many consumers a type change breaks. This series gives no such number.

## Ground rule for this document

This document contains no customer data and no real message text. Only folder names, script names, field-name patterns, counts and synthetic values appear. Do not add document values, ticket or job identifiers, comment or page identifiers, pull request numbers, commit hashes, account identifiers, host names, URLs, profile names, person names or secrets when you edit it. Cases are told as letters (Case F and so on) with generic descriptions. Every sample message is invented and marked SIMULATION. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository. Counts that change with time are marked "at the time of writing".

## Companion presentations

- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket workflow, the phases and the Jira statuses that page 7 relies on.
- "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" explains the checklist, the decision record and the hooks that make the decisions on page 6 auditable.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains the deploy order that decides what you may tell BU about an environment.
- "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" explains the stored-original rule and the parity proof used in the "still wrong" protocol.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains why the confidence step compares text, which is the reason for the design on pages 4 and 5.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains expected-value ownership and the gates referred to on page 6.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the wording pairs in [[Appendix E: Wording and Approval Rules]]. If you are about to answer BU, read page 7 and fill in the Jira comment template in [[Appendix A: Templates]]. If you teach this, run page 9 with the answer key hidden.

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. For commands, prefer [[Appendix C: Command Reference]]; for decisions, [[Appendix D: Decision Catalogue]]; for wording and approvals, [[Appendix E: Wording and Approval Rules]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `.github/copilot-instructions.md` (shared rules), `.github/agents/bu-bugfix.agent.md` (the workflow), `ocr_eval_projects/scripts/bugfix/case.py` with `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (decisions and checklist), the scenario and evidence templates under the project's `cases/_templates` folder, and, in the service repository, `app/pipeline/response_shape.py`, `app/pipeline/executor.py`, `app/pipeline/context.py` and `app/routers/ocr.py`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent commands, options, thresholds, status names or step names. Never write a document value, a real message, an identifier of a ticket, job, comment or page, or a secret into any page.
<<<PAGE 0 END>>>

<<<PAGE 1 START>>>
Notion title: 1. Why Right Values Still Get Rejected

# 1. Why Right Values Still Get Rejected

Navigation: Previous: [[Home]] | [[Home]] | Next: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]]

---

**Time:** 3 minutes.
**Say this:** "A value can match the document and still be rejected, because the consumer does not read documents. It reads a JSON field with a type. If the type or the structure does not fit, the value is wrong for them. The second failure follows the first: when we answer, we often overclaim or blame. This series fixes both: change the shape in the cheapest safe place, and say only what the evidence proves."

## The gap between "right" and "accepted"

An extraction pipeline is judged against a document. A consumer of the API is judged against its own code. The two judges can disagree while the pipeline is correct.

| Judge | Question it asks | A typical failure |
|---|---|---|
| The document | Does the value equal what is printed? | Wrong text, blank, wrong digit (accuracy or defect) |
| The consumer's code | Is the field the type and structure I parse? | A string where an array is needed; `null` where `[]` is needed |
| The reviewer in BU | Does the output match what I expected to see? | A convention (spacing, notation) that was never agreed |
| The scorer inside the workspace | Is the prediction comparable with the stored ground truth? | A list scored as wrong because the ground truth is text |

All four can say "wrong" about the same output. Only the first is about extraction accuracy. The first question of every ticket is therefore not "how do we make the model read better" but "which judge is complaining".

## Five rejection vignettes

All five are generic and told without values. Form names, field names and numbers are invented and labelled SIMULATION where they appear.

### Vignette 1: a string where the consumer needs an array (Case F)

SIMULATION. A field holds several items. The pipeline returns them as one text with a line break between items. The consumer's code loops over an array. Every document returns the right items; every call fails in the consumer. In Case F the fix was to shape the field as a list at the API boundary, behind a per-form switch, and leave the pipeline alone. The track was `contract`, not `accuracy`.

### Vignette 2: "not recognised" that was only a shape problem (Case F again)

The ticket said a field was "not recognised". Nobody had compared the stored value with the document image. When they did, the value was correct. The consumer needed one element per item. Lesson: when a ticket says "not recognised", compare the stored value with the image first, then choose the track.

### Vignette 3: `null` versus `[]` (Case M)

A tick box had a consumer-side default: the consumer never wanted `null`. The question "what do we return when nothing is found" was a product decision, not an extraction question. Case M ended in a new generic rule. The point for this series: an empty value is a decision that belongs to the owner and must be written down, as page 6 shows.

### Vignette 4: an item that contains the separator (Case EP)

SIMULATION. An item name contains a comma, for example "Item A, type 2". The shaping helper splits on commas and returns two elements. The data is right and the structure is wrong for that item. Case EP recorded the heuristic and its known failure class as a stated trade-off, in the Jira comment and in the consumer notice, instead of claiming the split is exact.

### Vignette 5: a scorer that scored lists as text (Case AQ)

The consumer was inside the workspace: the evaluation scorer. Deployed endpoints returned lists; the ground truth kept text; correct outputs scored wrong. Case AQ is the reminder to rule out a scoring artefact before concluding that a regression is real. A contract change has consumers you do not see in the ticket.

## The second failure: the message

After the change, a second round of rejection starts, this time about the message.

| Message failure | What it sounds like (SIMULATION) | Why it hurts |
|---|---|---|
| Approval claim | "Approved for production after a local smoke." | A smoke, one document or a local run is not approval |
| Blame | "BU is wrong, our output is correct." | The expectation may be legitimate and only unagreed |
| Silent decision | "Empty value now returns `[]`." with no record of who chose | The consumer did not choose; nobody can find the decision later |
| Half-true rollback | "Remove the key and all jobs return text." | Jobs stored while the key was on keep the list (page 5) |
| Premature status | "Moved to Dev Done." with no UAT retest of our own | The status is a promise to the PM and BU |

## Three questions behind every vignette

1. Which judge is complaining: the document, the consumer's code, the reviewer's expectation or a scorer?
2. Who decides what the consumer receives, and where is that decision recorded?
3. What exactly does our evidence prove, and which sentence would go beyond it?

The rest of the series answers these in order: page 2 gives the idea, page 3 the track, page 4 the design, page 5 the mechanics, page 6 the decisions, page 7 the messages.

## What this series does not claim

It does not say contract tickets are common or rare. No page measures how many consumers a type change breaks. It does not say a boundary change is always the best design: page 4 shows five options, including "do nothing and let the consumer split", which is sometimes right.

## Key takeaways

1. Right against the document is not the same as right for the consumer; four judges can call the same output wrong.
2. Ask which judge is complaining before you touch the model, a prompt or a profile.
3. Shape, empty value, separator and stored-job behaviour are the usual contract questions; each needs a named decision.
4. The scorer and other internal readers are consumers too.
5. After the change, the message can fail in its own way: overclaim, blame, silent decision, half-true rollback, premature status.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Home]] | [[Home]] | Next: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]]
<<<PAGE 1 END>>>

<<<PAGE 2 START>>>
Notion title: 2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven

# 2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven

Navigation: Previous: [[1. Why Right Values Still Get Rejected]] | [[Home]] | Next: [[3. Accuracy, Contract or Defect: Choosing the Track]]

---

**Time:** 4 minutes.
**Say this:** "Three ideas. First, shape at the boundary: the pipeline keeps text, and the API router turns text into the shape the consumer needs, behind a switch per form. Second, record the decision: every choice the consumer will feel gets a name, an answer and the name of who answered. Third, say only what is proven: each sentence in each message has a piece of evidence behind it, and the words approved and wrong are reserved."

## The three ideas

| # | Idea | In one line | Where it lives |
|---|---|---|---|
| 1 | Shape at the boundary | The pipeline compares and stores text; the router changes the shape only when the result is built | Service code and one per-form config key |
| 2 | Record the decision | Empty value, type change, stored jobs and transition field (series reading, page 6) are written down with who decided | The case record (`decide`), `handoff.md` |
| 3 | Say only what is proven | Four messages with fixed structure; evidence labels; no values; no blame | Templates and the approval rules |

The ideas are separate on purpose. A good shape with an unrecorded decision still leaves the owner unaware. A recorded decision with an overclaiming message still misleads BU.

## Idea 1: shape at the boundary

The confidence step compares `str(value)` of the primary and the validator values. If a list travelled through the pipeline, the text of a Python list would be compared, not the text a validator returns, so the labels could flip (a consequence read from the code, not a measured rate). The repository therefore keeps these fields as text inside the pipeline and converts them only when `GET /v1/result` is built.

Series analogy (an analogy, not a repository rule): the warehouse counts the goods in their boxes (text); the shipping desk (the router) repacks them in the shape the customer asked for. Repacking at the desk does not disturb the count in the warehouse.

```mermaid
flowchart LR
  P["Pipeline: values kept as text"] --> C["Confidence step compares str(value)"]
  C --> M["Executor notes the field names from the config key as a marker"]
  M --> S["Job stored with its result and the marker"]
  S --> R["Router builds the result: shape listed fields"]
  R --> U["Consumer receives a list for those fields"]
  K["Per-form config key: response_list_fields"] -.-> M
  D["Decision record: empty value, stored jobs, type change"] -.-> K
  N["Message set: Jira, PM, BU, manager"] -.-> U
```

Read the diagram from left to right. The only change to behaviour for a form is the dotted arrow from the config key. The decision record sits next to the key because the key should not be switched on before the decisions exist. The messages sit next to the consumer because they describe what the consumer will see.

## Idea 2: record the decision

A consumer-facing choice is not an engineering detail. The repository rule (shared rules file) says consumer- or BU-facing choices, such as an empty value of `null` or `[]`, a type change, behaviour for stored jobs and which branch continues, are asked with the question tool and recorded. If the user is unavailable, the agent takes the safer default, records it as a default and lists it as an open item.

| Property | What it means |
|---|---|
| Named | A stable key per question: `empty_value`, `type_change`, `stored_jobs`, `transition_field` |
| Answered | A choice, in words |
| Attributed | `decided_by` is one of `user`, `default`, `bu`, `owner` |
| Replaceable | Recording the same key again replaces the earlier record |
| Visible | The record is part of the case, and the Jira comment says what was decided |

Honest limit: the case validator only refuses a done decisions step with an empty list on the contract track. It does not check that the four keys exist, and the label of who decided is self-declared. Page 6 covers this.

## Idea 3: say only what is proven

The workspace has four message kinds with different readers.

| Message | Reader | Fixed structure? | Who sends |
|---|---|---|---|
| Jira technical comment | Engineers, PM, BU (view only) | Yes (template headings) | Posted after approval |
| PM comment | PM | Outcome, environments, what to expect | Posted after approval |
| BU message | BU | Draft only | The user, for an official escalation |
| Manager email | Manager | Six short lines | The user, draft only from us |

Two rules sit above all four. Never publish document values or patient or customer data. And a smoke, one document or a local run is never approval. The single documented exception to the first rule (the UAT audit comment in the ticket) is explained on page 7; it is not a general licence.

## What the three ideas rule out

| If you see this | It breaks idea |
|---|---|
| A list type added to the shared schema so every form gets it | 1 (wide blast radius, confidence affected) |
| A choice of `[]` made inside a code review comment | 2 |
| "Fixed and approved" after a run on the local lane | 3 |
| A new key switched on in DEV before anyone decided what stored jobs return | 2 and 1 |
| "BU should have asked for a list" in a reply | 3 (blame) |

## When the approach is overkill

- A wrong value is an accuracy problem, not a contract one: use the accuracy track (page 3).
- A change that affects a single internal script and no consumer needs only a note in the handoff.
- If the consumer can split on its side at no cost and the owner agrees, option "do nothing" on page 4 is cheaper than any code.

## What this approach is not

It is not a versioned API. There is no consumer registry, no deprecation header and no machine-readable type for these fields in the schema (the value fields are typed as any value). It is not an automatic notice. The owner sends the notice. It is a disciplined, small change plus a written trail.

## Key takeaways

1. Keep the pipeline in text and shape at the router; the confidence step compares text.
2. A per-form config key makes the change small, switchable and limited to one form.
3. Every consumer-facing choice gets a stable name, an answer and a decider label, recorded before the key goes live.
4. Each message states only what its evidence proves; approval, blame and values are off limits.
5. Know the limits: no consumer registry, no automatic notice, a weak validator on decisions.

---

Related: [[1. Why Right Values Still Get Rejected]] | [[4. Design Options and Blast Radius]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]]

Navigation: Previous: [[1. Why Right Values Still Get Rejected]] | [[Home]] | Next: [[3. Accuracy, Contract or Defect: Choosing the Track]]
<<<PAGE 2 END>>>

<<<PAGE 3 START>>>
Notion title: 3. Accuracy, Contract or Defect: Choosing the Track

# 3. Accuracy, Contract or Defect: Choosing the Track

Navigation: Previous: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[Home]] | Next: [[4. Design Options and Blast Radius]]

---

**Time:** 5 minutes.
**Say this:** "Before any design, name the track. Accuracy means the value is wrong against the document. Defect means deterministic code is wrong. Contract means the value is right and the shape or type is wrong for the consumer. The test is one question: compare the stored value with the original document first. If you cannot answer, ask; do not classify by guess."

## The three tracks

The case record allows exactly three tracks (`accuracy`, `contract`, `defect`). The bug-triage table in the bug-fix agent maps a symptom to a bucket and a track.

| Symptom (repository triage table) | Bucket | Where the fix lives | Track |
|---|---|---|---|
| Value wrong, config or postprocess can fix it | config, postprocess | Bundled profile, feature config | accuracy |
| Deterministic code is wrong | code | Service or pipeline code | defect (or accuracy when it changes extraction quality) |
| Value right, shape or type wrong for consumers | code (contract) | API boundary plus a feature-config switch | contract |
| Ground truth wrong, model limit, infrastructure | data_gt, model, infra | Not a code ship | none |

Track is set with `case.py update <TICKET> --root-cause <bucket> --track accuracy|contract|defect`; the checklist step is `p0_classify`.

## A decision tree (series analysis, not a repository rule)

```mermaid
flowchart TD
  A["Ticket: the field is wrong"] --> B{"Does the stored value equal the S3 original?"}
  B -->|no| C["Accuracy or defect: stop here"]
  B -->|yes| D{"What does the consumer say?"}
  D -->|"Needs another JSON type or structure"| E["Contract track"]
  D -->|"Expects another format convention"| F["Works as designed: ask BU to confirm the expectation"]
  D -->|"Value right, confidence LOW"| G["Known validator limit: not a contract issue"]
  D -->|"Passed before, fails now, same inputs"| H["Parity proof: not a contract issue"]
  D -->|"Unclear"| I["Ask the question first: waiting for BU"]
  E --> J["Write 2 or 3 design options with blast radius"]
```

Four rules sit behind the tree.
1. The S3 original is the golden source. BU may crop or edit the screenshot they attach. All analysis uses the original, recorded by file name, size and hash.
2. A different convention (spacing, era notation) is a requirement, not a contract defect. If BU confirms a new rule, the ticket becomes accuracy or contract by what changes.
3. "Not recognised" is not a track. Compare the stored value with the image (Case F).
4. When unsure which track, ask BU one specific question. Do not fill an expected value from pipeline output.

## Neighbouring scenarios that look like contract tickets

The workspace keeps a scenario library for ticket types. These are the ones that are often confused with a contract change.

| Scenario | What it is | Why it is not a contract change |
|---|---|---|
| Output actually correct | Trace and original show the returned value equals the form; complaint is a different expectation | Nothing to ship; calm wording "works as designed", never "BU is wrong" |
| Value correct but confidence LOW | The validator reads it differently | Relaxing the comparison raises the risk of a wrong value labelled HIGH |
| Waiting for BU clarification | Two behaviours, expected value unclear | One specific question in Jira; later steps stay open |
| Feature request or refactor | No job; new field, schema change, model change | Can still be contract when it changes shape or schema |
| Reopened ticket, check drift | Closed ticket reported again | Compare build, profile, configs and input |
| Pass in UAT, later failure with identical inputs | Parity question | Proof matrix, not a shape change |

If BU changes the expectation after "output actually correct", the ticket becomes contract or accuracy: open a new case or continue the same one with a recorded decision.

## What a contract case looks like in the record

For the contract scenario the case fields are `track=contract`, `root_cause=code` and `expected_value_status=bu_confirmed`. The status path is the standard full flow, with these differences.

| Step | Difference for contract |
|---|---|
| `p0_classify` | Write 2 or 3 design options with blast radius before coding; record them in `handoff.md` |
| `p1_decisions` | Ask and record every consumer-facing choice |
| `p2_baseline` and `p2_candidate` | Shape probe first, then the compare tool, then the A/B on the official release |
| `p3` | Two commits when both exist: code with tests (off by default), then the config that switches it on |
| `p5_confluence` | Done, not skipped: update the form's field-name page |
| `p7_uat_test` | Read the retest job through the API result, not the stored record |

A ticket with no job can still be contract. Then the trace and document steps are `n_a`, and the field-name page is updated whenever a field is added, removed or renamed or an output type changes.

## SIMULATION: three triage lines

| Ticket text (invented) | Stored value vs original | Track |
|---|---|---|
| "Name list field not recognised" | Equal; consumer needs one element per name | contract |
| "Date is wrong" | Differs from the original | accuracy |
| "Field should show the other spacing" | Equal; BU prefers another convention | works as designed until BU confirms the rule |

## Honest limits

The tree is guidance. The repository enforces only that the track is one of three values. Nothing checks that you compared the stored value with the original before choosing; the agent text asks for it, and the record can only show the evidence you attach.

## Key takeaways

1. Three tracks exist: accuracy, defect and contract; the contract test is "value right, shape or type wrong for the consumer".
2. Compare the stored value with the S3 original before choosing; "not recognised" can be a shape problem.
3. A convention difference, a LOW label and a parity failure are not contract changes.
4. A contract ticket changes the checklist: options first, decisions recorded, probe and compare, the field-name page, and a UAT read through the API.
5. When the track is unclear, ask one specific question instead of guessing.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]]

Navigation: Previous: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[Home]] | Next: [[4. Design Options and Blast Radius]]
<<<PAGE 3 END>>>

<<<PAGE 4 START>>>
Notion title: 4. Design Options and Blast Radius

# 4. Design Options and Blast Radius

Navigation: Previous: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[Home]] | Next: [[5. Mechanics: How a List Field Reaches the Consumer]]

---

**Time:** 5 minutes.
**Say this:** "Write two or three options before you write any code, and next to each option write the blast radius: which code is shared, which other forms are touched, what the confidence step sees, how you revert, what happens to jobs already stored. The repository rule is to prefer shaping at the API boundary behind a per-form key. This page shows why, and when another option is better."

## Why options come first

The bug-fix agent says that on the contract track you write 2 or 3 design options with blast radius before coding, and record them in `handoff.md`. The reason is a pattern seen in Case EN: a first attempt put list types inside the pipeline (a new schema type, a split postprocess in the bundle, validator-side postprocess in the confidence code, a map in the router). It touched shared code for every form, and the confidence step compares text. It was rejected before any controlled experiment and the work restarted on the boundary design. The rejected design was written down, so the choice could be explained later. That written-down rejection is the point.

## The five options

Blast-radius cells are series analysis built from the code and the agent text. They are not measured.

| Option | Where the change lives | Shared code touched | Confidence step affected | Other forms affected | Revert | Stored jobs |
|---|---|---|---|---|---|---|
| A. Shape at the API boundary behind a per-form key (the repository's preferred pattern) | Router result builder, executor marker, one config key | Small, off unless the key exists | No: the pipeline keeps text | No, unless they add the key | Remove the key: new jobs revert; jobs stored while it was on keep a list | Storage unchanged; presentation follows the marker stored with the job |
| B. List type inside the pipeline | Schema builder, postprocess, confidence, router | Wide | Yes: confidence must learn lists | Yes, any form on the shared code | Code revert and redeploy | Stored jobs would hold lists |
| C. Postprocess in the profile only (normalise the text to one delimiter) | Bundled profile rules | None | No | No | Profile rollback | Text stays text |
| D. A second field: a list field next to the old text field (read in this series as the "transition field"; the agent text does not define the term) | Schema, profile, router | Medium | The new field needs its own confidence | No | Remove the new field | The old field remains |
| E. Do nothing; the consumer splits | None | None | None | None | Not applicable | Not applicable |

Notes on the table.
- Option C does not satisfy a consumer that needs a JSON array. It only makes the text cleaner.
- Option D is the only one that gives both shapes at once. It is a design choice that needs new code or schema: no router code today returns an old text field next to a new list field.
- Option E is a legitimate answer to bring to the owner when the consumer can split on its side. The cost moves to the consumer.
- Option B is not forbidden. It is the most expensive and the one that needs the strongest reason.

## One example per option (SIMULATION)

Field `riderNames` on an invented form "Policy Rider Notice": text with one name per line.

| Option | What you would say to the owner (invented) |
|---|---|
| A | "We add one key to this form's config; the router returns a list for this field; other forms do not change." |
| B | "We add a list type to the shared schema; every form using the shared code is in scope; confidence needs a change." |
| C | "We normalise line breaks; the consumer still receives one string." |
| D | "We return both `riderNames` (text) and a new list field for a period; two confidence columns to maintain." |
| E | "The consumer splits on line breaks; no change on our side." |

## How to compare options in five questions

1. Does the option give the consumer the shape it asked for?
2. Which shared code does it touch, and which other forms use that code?
3. What does the confidence step see after the change?
4. What does the revert do, and to which jobs?
5. What must the consumer do, and by when?

Fill the answers into the options sheet in [[Appendix A: Templates]] and keep it in `handoff.md`.

## The preferred pattern and its price

Option A is the repository's preferred pattern. The code ships off by default; a one-key config change switches it on for one form. Reuse is cheap: in Case EW the same mechanism was applied later to a second and a third set of fields by adding names to the same key, with no new code.

The price of option A:
- The shaping is a heuristic splitter (page 5). An item that contains a separator is split (Case EP).
- The API type of the field is not pinned: the value is typed as any value, so one job can return text and another a list.
- Removing the key does not revert jobs that were stored while it was on.
- The scorer in the workspace is also a consumer; it needed the same separators to compare lists with text ground truth (Case AQ).

## When another option is better

| Situation | Better choice | Why |
|---|---|---|
| Two consumers, one cannot move | D or a notice with a date | Gives both shapes for a period |
| Consumer can split at no cost and the owner agrees | E | No code, no risk |
| The real issue is stray characters in the text | C | A profile change, no shape change |
| The change must apply to every form | B, with a strong reason and a wide test | Shared code is the point |

## Honest limits

The table is a thinking tool. It has no numbers because none were measured. The blast radius of a type change on consumers (how many break, how often) is not measured anywhere in the repository, and this series gives no such figure.

## Key takeaways

1. Write 2 or 3 options with blast radius before coding, and record them in the handoff.
2. Prefer shaping at the API boundary behind a per-form key: small shared code, confidence untouched, one form affected.
3. Name the price: heuristic splitting, an unpinned type, a partial revert, other readers of the field.
4. Doing nothing, a profile postprocess and a second field are real options; pick by who must change what.
5. Keep the rejected option in the record with the reason.

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix A: Templates]]

Navigation: Previous: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[Home]] | Next: [[5. Mechanics: How a List Field Reaches the Consumer]]
<<<PAGE 4 END>>>

<<<PAGE 5 START>>>
Notion title: 5. Mechanics: How a List Field Reaches the Consumer

# 5. Mechanics: How a List Field Reaches the Consumer

Navigation: Previous: [[4. Design Options and Blast Radius]] | [[Home]] | Next: [[6. Decisions to Record and Who Makes Them]]

---

**Time:** 5 minutes.
**Say this:** "Follow one field from the config file to the consumer. A key in the extraction feature config names the field. The executor copies the names into a marker. The marker is stored with the job. When the consumer calls the result endpoint, the router reads the marker from the stored job and turns those fields into lists. Two consequences matter for the people who talk to BU: the shape depends on the job, not on today's config; and removing the key does not change jobs that already exist."

All statements on this page were read in the service code at the time of writing. Service paths are relative to the service repository.

## The path in six steps

| # | Step | Where (service repository) | What happens |
|---|---|---|---|
| 1 | Config key | The extraction feature config of the form (`<country>#<form>/*#general_genai_extraction.json`) | `response_list_fields` is a JSON array of field names; a comment key next to it says to remove the key to revert to text |
| 2 | Executor | `app/pipeline/executor.py` | When it resolves a feature it reads `response_list_fields` and appends each name, without duplicates, to the context metadata under `responseListFields` |
| 3 | Result object | `app/pipeline/context.py` | `to_dict` adds a `responseListFields` key only when the list is not empty |
| 4 | Worker | `app/worker/tasks.py` | Stores the `to_dict` result with the job when it is done |
| 5 | Router | `app/routers/ocr.py` (`check_result`) | For a completed job, builds the set of list fields from the stored result and shapes those fields |
| 6 | Helper | `app/pipeline/response_shape.py` (`to_response_list`) | Turns text or a list into a de-duplicated list of trimmed, non-empty strings |

```mermaid
sequenceDiagram
  participant Cfg as Feature config
  participant Ex as Executor
  participant Pl as Pipeline and confidence
  participant St as Job store
  participant Rt as Result endpoint
  participant Co as Consumer
  Cfg->>Ex: response_list_fields names
  Ex->>Pl: run, values kept as text
  Ex->>St: result plus responseListFields marker
  Co->>Rt: GET result for a job
  Rt->>St: read stored result and marker
  Rt->>Rt: shape marked fields with to_response_list
  Rt-->>Co: list for marked fields, text for the rest
```

## What the router does, exactly

For each document field that is not one of the two top-level fields (`imageQuality`, `isBlankPhoto`, which are never shaped):
- If confidence results exist for the field, `value` and `validator_value` are each passed through the helper when the field is in the marker set. The confidence label, the match type and the fuzzy score are copied unchanged.
- If no confidence results exist, the raw value is shaped.

The response schema types `value` and `validator_value` as any value (or none) and the confidence label as HIGH, LOW or none. That is why one field can be text in one job and a list in another without a schema error. A consumer with strict types must handle both during a transition. There is no machine-readable type for these fields in the schema, so the field-name page (page 7) is the only place where consumers learn the type.

## The confidence step stays on text

In the confidence code, the primary and the validator values are converted with `str(value)` (empty string for none) before they are compared. If a list travelled through the pipeline, `str` of a list is the text of the list as the language prints it, not the text a validator returns. That would shift the comparison. This is a consequence read from the code, not a measured rate. The helper's own docstring states the design: the pipeline keeps these fields as text, so the conversion happens only when the result is built.

## The splitter

The helper splits text on these separators: carriage return, line feed, comma, semicolon, the full-width and ideographic commas, middle dots, the full-width semicolon, the ideographic and full-width full stops, and an ASCII full stop only when neither neighbouring character is a digit (so a decimal number stays whole). It then trims, drops empty items and removes duplicates while keeping the order. `None`, blank text and an empty list all give `[]`.

| Input (SIMULATION) | Output |
|---|---|
| `"Rider X\nRider Y"` | `["Rider X", "Rider Y"]` |
| `"A, B; A"` | `["A", "B"]` (duplicate removed) |
| `"2.5"` | `["2.5"]` (decimal kept) |
| `""`, none or `[]` | `[]` |
| `"Item A, type 2"` | `["Item A", "type 2"]` (an item that contains a separator is split; Case EP) |

The last row is a class of failure, not a bug report: a splitter cannot know whether a separator belongs to an item. The accuracy of the split on real data was checked on a small ground-truth sample only, at the time of writing.

## Stored jobs and rollback

Because the router reads the marker stored with the job (step 5), the shape of the answer for a stored job follows the marker, not the config at request time. This is an inference from reading the three code paths, stated in series words.

| Job | Marker | What the consumer gets |
|---|---|---|
| Completed before the key existed | none | Text |
| Completed while the key was on | present | A list, even if the key is removed later |
| Completed after the key was removed | none | Text |

So removing the key reverts new jobs only. The config comment "remove this key to revert to text" reads as a full revert; for stored jobs it is misleading. To change stored jobs you would need code or reprocessing, and neither is designed. This is why `stored_jobs` is a named decision on page 6, and why the notice to consumers on page 7 says what stored jobs return (Case EQ: stored jobs keep their stored shape).

## Other readers of the same field

| Reader | What it does |
|---|---|
| The audit comment | Must be built from the API result, because the stored record holds the pipeline format (text); Case BM built one from the stored record and had to post a correction |
| The local pipeline lane | Returns text, because shaping lives in the router; it cannot show a contract change (Case EV) |
| The evaluation scorer | Copies the separator expression and joins both sides after splitting, so a list is not scored wrong because of its shape (Case AQ) |

The separator expression exists twice, in the service and in the scorer. A comment says they must match. No test asserting equality was found in the files read, at the time of writing; treat a change to one as a change to both.

## Tools that prove the shape

| Tool | Use | Limit |
|---|---|---|
| Shape probe (`api_result_shape_probe.py`) | Calls the real result endpoint of a checkout with fake job records built from stored pipeline outputs | Output holds document values: keep it local |
| Compare tool (`list_contract_compare.py`) | Counts markers, value kinds, list sizes, confidence labels, exact match | Hard-coded to one form's folder; default field is one field; its split check uses line breaks only |

Both are covered in [[Appendix C: Command Reference]].

## Key takeaways

1. A config key names the fields; the executor stores the names as a marker with the job; the router shapes the marked fields when the result is built.
2. The confidence step compares text, so the pipeline never holds lists; this is why the change sits at the boundary.
3. The shape of a stored job follows its marker: removing the key reverts new jobs only.
4. The splitter is a heuristic; an item that contains a separator is split, and the type is not pinned in the schema.
5. Check the other readers: the audit comment, the local lane and the scorer.

---

Related: [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix H: Source Map and Where to Look in the Repository]]

Navigation: Previous: [[4. Design Options and Blast Radius]] | [[Home]] | Next: [[6. Decisions to Record and Who Makes Them]]
<<<PAGE 5 END>>>

<<<PAGE 6 START>>>
Notion title: 6. Decisions to Record and Who Makes Them

# 6. Decisions to Record and Who Makes Them

Navigation: Previous: [[5. Mechanics: How a List Field Reaches the Consumer]] | [[Home]] | Next: [[7. The Message Set: Jira, PM, BU, Manager]]

---

**Time:** 6 minutes.
**Say this:** "A contract change makes choices that the consumer will feel: null or an empty list, a breaking type change, what old jobs return. Those choices are not engineering details and not ours to make silently. We ask the owner, we write the answer down with a stable key, and if nobody answers we take the safer default and say that it is a default."

Facts in this page come from the agent text, the case tool and the case templates at the time of writing. Recommended defaults are series guidance, not repository rules.

## Why decisions get their own record

On a contract change the code is small. The risk is in what the consumer receives. If the choice is made inside a pull request, nobody outside the PR knows it was a choice. Later, when a consumer says "you changed our data", there is nothing to point to.

The workspace rule is short: consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is not available, take the safer default, record it as a default and list it as an open item.

## The four contract decisions

Names are free text in the case template; the series keeps them stable per form.

| Key | Question to the owner | Options | Safer default (series guidance) | Why it matters |
|---|---|---|---|---|
| `empty_value` | When nothing was found, return `null` or `[]`? | `null`, `[]` | `[]` for a list field | A consumer that checks for null and a consumer that iterates break in different ways |
| `type_change` | Is a breaking type change accepted, from which date, and in place or beside the old field? | change in place, add a second field, do nothing | in place only together with a consumer notice (page 7) | A strictly typed client fails when a string becomes a list |
| `stored_jobs` | What do jobs that were stored earlier return? | keep what they hold, reprocess, migrate stored records | keep what they hold (no migration) | The same endpoint can return two shapes during a transition (page 5) |
| `transition_field` | Keep the old text field next to the list for a period? | yes (needs new code), no | no, unless a consumer asks | It is a design option, not an existing feature; it costs code and a second confidence column |

Two points from the code, so the owner is not asked a question the code already answers:

- For a field that is shaped as a list, the helper returns `[]` for `None`, blank text and an empty list. So for a shaped field the `empty_value` choice is in practice already `[]`; asking is still right, because a different answer would need a code change (page 5).
- The meaning of `transition_field` is not stated in the agent text. In this series it is read as "keep the old text field next to the new list". If the owner uses the words differently, ask.

## Process decisions that also appear

| Key | Phase | What it records |
|---|---|---|
| `dataset_version` | experiments | Which frozen dataset version is pinned, when a newer one exists |
| `dataset_feeding` | closing | Whether the case feeds the dataset or the regression pack |
| `bu_expected_value` | dataset | The level of the expected value (see next section) |
| `bu_audit_sensitive_in_jira` | UAT evidence | Once per ticket: the user agrees that the audit comment may carry values (page 7) |
| `responsibility_conclusion` | parity cases | Who owns the outcome after a parity proof (Case AO) |

## Who owns the expected value

| Level | Meaning | Who states it | How it is recorded | Reports must say |
|---|---|---|---|---|
| `bu_confirmed` | BU gave the value in the ticket | BU | `case.py update ... --expected-value-status bu_confirmed` | BU-confirmed |
| `owner_confirmed` | The workspace owner states the ground truth; BU confirmation not needed | The owner (the user) | `decide bu_expected_value ... --decided-by user`, status `owner_confirmed` | owner-confirmed, not BU-confirmed |
| `pending_bu` | Derived by an explicit owner rule (for example the same output in every pinned local run) | Nobody yet | status stays `pending_bu` until the user confirms | pending |

The agent never fills a cell from system output on its own. If neither BU nor the user gave a value, the record says "not now" and what is needed.

## Who decides

| Decider (`--decided-by`) | Used when | Notes |
|---|---|---|
| `user` | The owner of the workspace answers a question | Consumer- and BU-facing choices are the user's |
| `default` | No answer; the safer default was taken | Must be listed as an open item |
| `bu` | BU stated the choice in the ticket | Quote only the decision, never values |
| `owner` | Accepted by the code | The code does not say how it differs from `user`; agree the meaning in your team before using it |

## How a decision is recorded

The command is `case.py decide <TICKET> <key> --question ... --choice ... --decided-by user|default|bu|owner`. All three options after the key are required. Recording the same key again replaces the earlier record, so a changed mind leaves no history in the record; put the reason in the handoff notes.

SIMULATION (invented key values, no real case):

| Field | Entry |
|---|---|
| key | `empty_value` |
| question | When no item is found for `riderNames`, `null` or `[]`? |
| choice | `[]` |
| decided_by | `user` |

At the start of a session the agent's first reply has four lines (workflow, files, decisions for you with a recommendation each, approvals needed). That reply is where these questions first appear.

```mermaid
flowchart TD
  A[Contract track chosen] --> B[Write options and blast radius]
  B --> C[Ask the four decisions with a recommendation each]
  C --> D{Answer given?}
  D -->|yes| E[Record: decided_by user or bu]
  D -->|no| F[Take safer default, record decided_by default]
  F --> G[List as open item]
  E --> H[Approve plan]
  G --> H
```

## What the tool checks, and what it does not

`case.py validate` rejects a decision without a choice or with a decider outside the four values. On the contract track it also fails when the decisions step is marked done and the list is empty. It does not check that the four keys above exist. If `stored_jobs` was never asked, nothing fails. The discipline is manual: the plan review is the place to count the four keys.

## Cases

- **Case F.** The value was right and the consumer needed a list. The shape was changed at the API boundary behind a config key; the decisions are the ones above.
- **Case EN.** An earlier design put list types inside the pipeline. Writing options and blast radius first is what made the owner see that it touched shared code; see page 8.
- **Case EQ.** A comment said "remove the key to revert". The comment reads like a full revert; `stored_jobs` exists to make the stored-job behaviour visible; see page 8.
- **Case ET.** The owner sent the consumer notice after the change was live and verified; see page 8.

## Key takeaways

1. Four choices belong to the owner: `empty_value`, `type_change`, `stored_jobs`, `transition_field`.
2. Ask with a recommendation; if there is no answer, take the safer default and record it as `default`.
3. Say who confirmed the expected value: BU, the owner, or nobody yet.
4. The tool only catches an empty decision list; counting the four keys is a human step.
5. A decision record holds the choice, not the data: no values, no ids of real documents.

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[4. Design Options and Blast Radius]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[Appendix D: Decision Catalogue]]

Navigation: Previous: [[5. Mechanics: How a List Field Reaches the Consumer]] | [[Home]] | Next: [[7. The Message Set: Jira, PM, BU, Manager]]
<<<PAGE 6 END>>>

<<<PAGE 7 START>>>
Notion title: 7. The Message Set: Jira, PM, BU, Manager

# 7. The Message Set: Jira, PM, BU, Manager

Navigation: Previous: [[6. Decisions to Record and Who Makes Them]] | [[Home]] | Next: [[8. Case Studies: Contract and Communication Cases]]

---

**Time:** 8 minutes.
**Say this:** "One change, four readers, four messages. The Jira comment is for engineers and has a fixed shape. The PM comment says what to expect. The BU message says what to re-test. The manager email says what we need decided. All four say only what the evidence proves, and none of them carries document values."

All sample text on this page is INVENTED and labelled SIMULATION. There is no real message text here, no ticket id, no job id and no site id. Structures come from the case templates and the agent text at the time of writing.

## The four messages at a glance

| Message | Reader | Who sends | Template in the repository | Document values? | Approval |
|---|---|---|---|---|---|
| Jira technical comment | Engineers, PM | Posted by the agent after approval | Yes: fixed headings | No (one exception below) | User approves before posting |
| PM comment (after `Dev Done`) | PM | Posted by the agent after approval | Only the outline: outcome, environments, what to expect | No | User approves |
| BU message | BU | Draft only; the user sends it for an official escalation | Yes: seven lines | No | Never sent by the agent |
| Manager email | Manager, director | Draft only; the user sends it | Yes: six lines | No | Never sent by the agent |

Drafts are saved under the case's `evidence/` folder. The agent does not ask the user to confirm the drafts and does not chase dates or contacts; it uses placeholders.

## Rules that apply to every message

| Rule | Why |
|---|---|
| Field names, counts, hashes and run ids are fine in local records. Values, patient or customer data, tokens and credentials never go into chat, Jira, PRs, email, knowledge, docs or git | Shared workspace rule |
| Job ids and account ids stay out of tracked docs and agent files; in a Jira comment a job id is how the reader finds the run | Shared workspace rule; template |
| Local evidence is labelled "local, not production approval" | A smoke, one document or a local run is not approval |
| Each environment gets its own state: DEV, UAT, PROD | "In UAT" is true only after the push and our own retest |
| Calm and factual; no blame | "Works as designed" is allowed, "BU is wrong" is not |
| Say what is not proven | The parity manager email has a line for it |

## 1. The Jira technical comment

Headings in order: `## Implementation update`, `### Root cause`, `### Fix`, `### Evidence`, `### <Env> status`, `### Validation`, `### Next steps`; the last line is "No status transition was made". It is posted when the fix is developed and verified on DEV; the agent does not wait for the batched UAT deploy and says so in the comment.

SIMULATION (invented field and numbers):

> ## Implementation update
> The `riderNames` field now returns a list on DEV for the new config. UAT: pending batched deploy.
>
> ### Root cause
> Contract: the extracted value was correct; the API returned text where the consumer needs a list.
>
> ### Fix
> One config key adds the field to the boundary shaping; code is off by default. PR: draft.
>
> ### Evidence
> Local A/B on a SIMULATION set: list marker 20 of 20 (baseline 0 of 20); exact match 17 of 20 in both. Local, not production approval.
>
> ### DEV status
> Verified with a real job: `<job id>`. UAT: pending. PROD: no change.
>
> ### Validation
> Read through the real result endpoint, 3 repeats (staged: 1 baseline and 1 candidate first, then 3 and 3 only after an audited improvement).
>
> ### Next steps
> Needs approval: merge, UAT promotion, field-name page update, consumer notice.
>
> No status transition was made.

Variants exist for: cannot reproduce, model limit, waiting for BU, output correct, parity proven, and correction. A wrong comment is never deleted: a new comment states what was wrong and gives the corrected content (Case EO).

## 2. The PM comment

Posted after `Dev Done`. It has an outline, not a template: outcome, environments, what to expect. No values. It is also not the place for audit values.

SIMULATION:

> Outcome: the list shape for `riderNames` is live on DEV and UAT; PROD not yet.
> What to expect: consumers will see a list instead of text for new jobs; stored jobs keep their old shape.
> BU re-test: owned by you; our own UAT job is recorded in the case.

## 3. The BU message

Seven lines: case id, what was fixed (or the question), document to re-test (file name and job), expected result, environment, deadline, contact. The expected-result line says "`<field>` returns the value BU gave; no values written here".

SIMULATION:

> - Case: `<case id>`
> - What was fixed: `riderNames` now returns a list in UAT.
> - Document to re-test: `<file name>` (job `<job id>`)
> - Expected result: `riderNames` returns the items BU gave; no values written here.
> - Environment: UAT. Deadline: `<date>`. Contact: `<name>`

## 4. The manager email

Six short lines: what was wrong, what changed (or why nothing changed), two numbers plus the regression (or the parity proof), risk, decision needed, dates.

SIMULATION:

1. Was wrong: consumers received text for a list field (no accuracy defect).
2. Changed: the API now shapes the field as a list for new jobs.
3. Numbers: exact match 17 of 20 before and after (SIMULATION); no regression on the release set.
4. Risk: breaking type change for strictly typed consumers; stored jobs keep text.
5. Decision needed: approve the consumer notice and the PROD date.
6. Dates: DEV `<date>`, UAT `<date>`, PROD `<date>`.

## Status gates: when a message may say a status

| Statement | Only true when | Jira status |
|---|---|---|
| Work started | The user confirmed at the start | `In Progress` (ask first) |
| Verified on DEV | Code and config both deployed, read-back diff clean, a real job passed | no change |
| Comment posted | The Jira comment is posted | `Dev Test` (ask first) |
| In UAT and retested | We ran our own real job in UAT | `Dev Done` (ask first) |

Jira enforces `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`; one step at a time, each with its own confirmation; no jumping; never `To Do`, `Done` or `Cancel`. The BU retest is not part of this workflow: the PM handles BU and closes the ticket.

## One documented exception: UAT audit evidence

BU can only view Jira. After our own UAT retest, the agent posts a comment that shows the UAT response as proof. This is the single place where real values may appear, and it is documented in the agent text and templates, not in the shared rules. Rules in short: only in that Jira comment; never in git, knowledge, docs, chat summaries or the PM comment; our retest job, not BU's job; only the fields BU reported; no draft review is requested for this comment; the decision is recorded once per ticket. The shared rules otherwise say to ask before a Jira comment and never to publish values in Jira, so state the exception whenever you cite it. For a shape change, the table is built from the result endpoint, not from the stored record (Case EO).

## The field-name documentation page (generic procedure)

When a field is added, removed or renamed, or its type changes, the form's "OCR field names" page is updated. One page per form; a form with no page yet is asked about first.

1. Read the page as HTML.
2. Draft only the affected rows as HTML; show them to the user.
3. After approval, write the page as HTML. Markdown is refused because the page holds macros.
4. Refetch and compare: only those rows changed.
5. Keep the previous version number in the case evidence; the page history is the rollback.

Row convention: keep the old description, add a paragraph `[YYYYMMDD-<TICKET>]`, then the new behaviour, for example "Returned as a list of strings (list[str]); an empty list when nothing is found". Evidence files: draft rows, version before, diff.

## The consumer notice (series guidance)

The repository has no automatic consumer notification, no consumer list and no deprecation header (none found at the time of writing). The notice is a manual message that the owner sends after the change is live and verified (Case ET). Content:

| Item | Example (SIMULATION) |
|---|---|
| Field names | `riderNames` |
| Old and new type | text, then list of strings |
| Empty value rule | `[]` |
| Separator rule and known limit | items split on line breaks, commas and similar marks; an item that contains one is split |
| Effective date per environment | DEV `<date>`, UAT `<date>`, PROD `<date>` |
| Stored jobs | older jobs keep their stored shape |
| How to cope | check the type, handle both during the transition |
| Contact | `<name>` |

## Key takeaways

1. Four messages, four readers: Jira (structure), PM (expect), BU (re-test), manager (decide).
2. Never a value in a message; the one audit exception lives in one Jira comment and nowhere else.
3. A status is a promise: say DEV, UAT and PROD separately and move a Jira status only after the evidence step.
4. A wrong comment is corrected by a new comment, not by deleting.
5. The documentation page and the consumer notice are part of the change, not an afterthought.

---

Related: [[6. Decisions to Record and Who Makes Them]] | [[8. Case Studies: Contract and Communication Cases]] | [[Appendix A: Templates]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[6. Decisions to Record and Who Makes Them]] | [[Home]] | Next: [[8. Case Studies: Contract and Communication Cases]]
<<<PAGE 7 END>>>

<<<PAGE 8 START>>>
Notion title: 8. Case Studies: Contract and Communication Cases

# 8. Case Studies: Contract and Communication Cases

Navigation: Previous: [[7. The Message Set: Jira, PM, BU, Manager]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]

---

**Time:** 10 minutes. Tell four cases in full (F, EN, EO and EQ make a good set) and point to the index for the rest.
**Say this:** "Every case here is either a shape that was wrong for the consumer or a message that was wrong for the reader. Each one has a symptom, a cause, what we did, a rule, and the check that would have caught it. None of them needed a clever tool."

Cases are told by letter, without tickets, hosts or values. Stories come from the repository, its templates and the project notes at the time of writing. Where a story rests only on a note and not on code, it says "according to the notes". Numbers are left out unless the code shows them.

## Case F: right value, wrong shape

- **Symptom.** A consumer said the field was wrong. The stored value matched the document.
- **Cause.** The value was one text with the items separated by line breaks; the consumer needed one list element per item.
- **What we did.** Contract track. The shape is changed at the API boundary, behind a per-form config key; the pipeline keeps text.
- **Rule.** Compare the stored value with the document first, then choose the track (page 3).
- **What would have caught it.** The first question of the track decision: is the value right?

## Case P: no OCR defect

- **Symptom.** A report looked like an extraction defect.
- **Cause.** The form has no such field. The request was a new requirement, not a bug.
- **What we did.** The report was treated as a contract change request, not an accuracy fix.
- **Rule.** A requirement change is decided by the owner and recorded (page 6); it is not "fixed" by tuning.
- **What would have caught it.** Reading the form before opening an experiment.

## Case AQ: lists scored as text

- **Symptom.** Several regression results looked wrong after list fields were introduced.
- **Cause.** Endpoint lanes return lists of strings while the ground truth keeps text. The comparison treated a list as one text.
- **Fix.** The policy scorer splits both sides with the same separators as the service (the code comments say so).
- **Open.** The same regular expression exists in two places; no test that keeps them equal was found at the time of writing.
- **Rule.** A contract change has consumers inside the workspace too: the scorer is one. Check them.
- **What would have caught it.** Asking "which readers of this field exist?" in the design options (page 4).

## Case EN: the design that put lists inside the pipeline

- **Symptom (avoided).** A first design added a list type to the schema, a split step in the bundle, a validator-side step in the confidence code and a hard-coded map in the router.
- **Cause.** It looked complete on a unit-test level. It touched shared code for every form and put lists where the confidence step compares `str(value)`.
- **What happened.** According to the notes, it was rejected before any controlled experiment and kept as a reference branch only. The work restarted at the boundary.
- **Rule.** Write two or three options with blast radius before coding, and write the rejected one down with its reason.
- **What would have caught it.** The options table of page 4.

## Case EO: the audit table built from the stored record

- **Symptom.** An audit comment showed text where the API returns a list.
- **Cause.** The table was built from the stored job record, which is in pipeline format. The shaping happens only when the result endpoint answers.
- **Fix.** A corrected comment was posted as a new comment, stating what was wrong; the old one was not deleted.
- **Rule.** For a shape change, read the result endpoint. A correction is a new comment.
- **What would have caught it.** The template note on the S02 scenario: read the retest through the API.

## Case EP: the item that contains a separator

- **Symptom.** According to the notes, one compound entry with a bracketed qualifier became two list elements; the qualifier stayed with the next item.
- **Cause.** The shaper splits on line breaks, commas, semicolons, several full-width and middle-dot marks and an ASCII full stop only when neither neighbouring character is a digit. It cannot know whether a mark belongs to an item.
- **What we did.** State the limit as a trade-off in the Jira comment and in the consumer notice; do not call the split exact.
- **Open.** How often this happens on real data is only known from a small sample.
- **Rule.** Name the failure class of a heuristic to the consumer.
- **What would have caught it.** A line in the notice template: "known limit".

## Case EQ: "remove the key to revert"

- **Symptom (risk).** A comment next to the config key says that removing the key reverts the field to text. It reads like a clean switch.
- **Cause.** The marker that says which fields are lists is stored with each job when the job completes. The result endpoint reads it from the stored job.
- **Finding.** Removing the key reverts new jobs only. A job completed while the key was on keeps returning a list. A job completed before the key existed keeps text.
- **Fix.** Say it in wording: "new jobs return text; stored jobs keep their stored shape". A full revert for stored jobs would need new code or reprocessing; it is not designed.
- **Rule.** Ask `stored_jobs` before the change (page 6); state the revert limit in the Jira comment.
- **What would have caught it.** Reading the router code, not the comment (see also Case AT in the config package).

## Case ER: two facts in one string

- **Symptom.** According to the notes, a field mixed a date with a "not scheduled" text, so one value carried two meanings.
- **Cause.** The consumer wanted them apart; a type change on the one field could not do that.
- **What we did.** A new field was added next to the corrected one; the ground truth and the documentation page changed with it.
- **Rule.** Sometimes the contract fix is a second field (option D of page 4), not a type change. It needs its own confidence and its own documentation row.
- **What would have caught it.** Asking in the options sheet: does one field carry two facts?

## Case ES: exact match unchanged, a few confidence cells moved

- **Symptom.** After the boundary change an A/B showed exact match unchanged within repeat noise, and a few confidence cells flipped the same way in every repeat.
- **Cause.** Not established in the notes; the point is the wording.
- **What we did.** Reported as an open item to the owner, not as an approval.
- **Rule.** Report a systematic flip honestly: "no accuracy regression" and "no confidence change" are two claims.
- **What would have caught it.** The wording rule: say what is not proven (Appendix E).

## Case ET: notice after evidence

- **Situation.** A breaking type change needed a notice. The question was when.
- **What we did.** According to the notes, the owner sent the notice after the change was live and verified. It said that the value changes from text to a list and that older stored jobs keep text. The case closed after BU confirmed.
- **Rule.** The notice follows the evidence and is sent by the owner; our part is the draft and the dates.
- **What would have caught a mistake.** A notice checklist (page 7) with the dates per environment.

## Case EV: the local lane cannot show it

- **Symptom (in principle).** A local run through the pipeline lane shows text, never a list, whatever the config key says.
- **Cause.** The shaping lives in the router (read in the code). According to the notes, the local lane does not go through it.
- **What we did.** Use the shape probe, which calls the real result endpoint of the checkout under test, then the compare tool.
- **Limits.** The compare tool is tied to one form's folder and one default field, and its "list matches raw text split" column splits only on line breaks while the service splits on many marks. Use it as a smoke check for newline-delimited fields.
- **Rule.** A green local run proves no accuracy regression, not a contract change.
- **What would have caught it.** Page 5: where the shaping happens.

## Case EW: the same key, more field sets

- **Situation.** After the first form went live, the same mechanism was needed for a second and a third set of fields.
- **What we did.** The field names were added to the same per-form config key. No new code was written.
- **Rule.** A boundary design with a config key is cheap to reuse; each reuse still needs its own shape probe and its own `stored_jobs` answer.
- **What would have caught a mistake.** The options table of page 4 (the price and the reuse of option A).

## Case AO: told elsewhere

A ticket that had passed UAT failed again with the same image, config and input; the cause was not identified. It is told in the config and observability packages. Here it matters for wording: the parity proof allows "it is not our change" only when the proof matrix is complete, and the manager email says what is not proven.

## Case index

| Case | One-line story | Lesson | Pages |
|---|---|---|---|
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key | Compare value with document first; then choose the track | Home, 1, 3, 6, 8, 9, 10, A6, A7 |
| M | Field never null: tick box with a consumer default; new generic rule | An empty value is the owner's decision | 1, A4 |
| P | No OCR defect; the form has no such field | A requirement change is a contract request | 8, 10, A7 |
| AQ | List fields returned as lists but scored as text | Rule out a scoring artifact; check in-workspace consumers | 1, 4, 5, 8, 9, 10, A6, A7 |
| EN | First design put lists inside the pipeline; rejected before experiments | Write options and blast radius first | 4, 6, 8, 10, A7 |
| EO | Audit table built from the stored record showed text where the API returns a list | Read the result endpoint; correct with a new comment | 7, 8, 9, 10, A1, A2, A5, A6, A7 |
| EP | A compound item split into two list elements | Name the failure class of a heuristic | 1, 4, 5, 8, 9, 10, A2, A7 |
| EQ | "Remove the key to revert" holds for new jobs only | Say how stored jobs behave | 5, 6, 8, 9, 10, A4, A6, A7 |
| ER | Two facts in one string; a second field was added | Option D: a new field, not a type change | 8, A4, A7 |
| ES | Exact match unchanged but a few confidence cells flipped | Report the flip; no approval claim | 8, 9, 10, A6, A7 |
| ET | The owner sent the notice after the change was live and verified | Notice follows evidence | 6, 7, 8, 9, 10, A1, A2, A6, A7 |
| EV | A local run could not show a router-level change | Use the shape probe against the real endpoint | 5, 8, 10, A2, A6, A7 |
| EW | The same config key was reused for more field sets with no new code | Reuse is cheap; each reuse still needs a probe and a stored-jobs answer | 4, 8 |
| AO | A closed ticket failed again with identical inputs; cause not identified | Parity proof first; write "not identified" | 6, 8, 9, A6, A7 |
| AT | Notes disagreed with the code, and the code was right | Read the code, not the comment | 8, A7 |
| BM | A comment built from a stored record showed the wrong response shape | Read through the API for shape-changing tickets | 5, A7 |

Pages come from a grep of `Case X` mentions on pages 1 to 10 and the appendices; A-numbers are appendix pages.

## What the cases share

| Control | Cases it would have caught |
|---|---|
| Compare the stored value with the document before choosing the track | F, P |
| Options with blast radius, including who else reads the field | EN, AQ, ER |
| Read through the real result endpoint | EO, EV |
| State what happens to stored jobs | EQ, ET |
| Name known limits and what is not proven | EP, ES, AO |

## Key takeaways

1. Most contract trouble is an unstated assumption about the consumer or about stored jobs.
2. The cheapest control is a written options page and a recorded decision.
3. Read the result endpoint, not the stored record, for a shape change.
4. State limits: the separator heuristic, the revert for new jobs only, the unproven confidence flip.
5. Notice and wording follow evidence; an unexplained cause stays "not identified".

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[4. Design Options and Blast Radius]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[9. Workshop: Paper Exercises]]

Navigation: Previous: [[7. The Message Set: Jira, PM, BU, Manager]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]
<<<PAGE 8 END>>>

<<<PAGE 9 START>>>
Notion title: 9. Workshop: Paper Exercises

# 9. Workshop: Paper Exercises

Navigation: Previous: [[8. Case Studies: Contract and Communication Cases]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** about 20 minutes (workshop; times per exercise are estimates); 5 minutes on the core path: run Exercise 1 only.
**Say this:** "Everything on this page is on paper. The forms, fields, numbers and messages are invented. You will make the same choices as on a real contract ticket: pick a design, write the comment, spot the overclaim, plan the notice, answer a rejection, record the defaults. Write your answer first. The key is in Appendix F, and nobody opens it before the attempt."

All data on this page is SIMULATION: an invented form "Policy Rider Notice" and an invented field `riderNames`. Day numbers and counts are ILLUSTRATIVE. Nothing here is a real message, a real value or a real identifier; job ids appear only as placeholders. The mechanics you need are on [[5. Mechanics: How a List Field Reaches the Consumer]]; the messages on [[7. The Message Set: Jira, PM, BU, Manager]]. No tool is run in this workshop.

## Schedule

| # | Exercise | Skill | Time (estimate) |
|---|---|---|---|
| 1 | Choose among design options | Blast radius, decisions, evidence | 5 min (the core-path exercise) |
| 2 | Write a Jira comment from evidence | Fixed structure, honest status | 4 min |
| 3 | Spot unsafe wording | Overclaim, blame, values, status | 3 min |
| 4 | Plan a consumer notice | Notice content, order, stored jobs | 3 min |
| 5 | Handle a BU rejection after a claimed fix | Parity, original, expected-value owner | 3 min |
| 6 | Decide defaults for the four contract keys | Decider, default, open item | 2 min |

## Exercise 1: choose among design options (5 min)

**Goal.** Pick the option with the smallest justified blast radius, name the four decisions and the evidence you need.
**Materials.** The two tables below and the options sheet in [[Appendix A: Templates]].

| Fact (SIMULATION) | Value |
|---|---|
| Field today | `riderNames` returns one text, one name per line |
| Consumer team 1 | Needs a JSON array; wants it in 3 weeks |
| Consumer team 2 | Strict-typed client reads `riderNames` as a string; can move in 6 weeks |
| Other readers | The evaluation scorer, whose ground truth stores text |
| Other forms | 3 more forms use the same shared confidence code; none has a list field |
| Owner constraint | Exact-match numbers must not change; avoid touching shared code if possible |
| Sample set | 40 documents; `riderNames` filled in 30; in 4 of those 30 a name contains a comma |
| Stored jobs | 12 jobs from last week that consumers may read again |
| Existing code | The boundary shaping exists and is off unless the form's config has the key |

| Option | What it would mean here |
|---|---|
| A | Add the field name to the form's list key; shape at the result endpoint |
| B | New list type in the shared schema, split step, confidence changes |
| C | Normalise line breaks in the profile; consumers still get a string |
| D | Add a second field with the list, keep `riderNames` as text for a period |
| E | Do nothing; team 1 splits on its side |

**Steps.**
1. For each option write: shared code touched, forms affected, confidence effect, revert, stored jobs.
2. Choose one option and one rejected option, with a reason for each.
3. Write the four decisions (`empty_value`, `type_change`, `stored_jobs`, `transition_field`): answer and decider.
4. List the evidence you need before the pull request and the known limit you must state; say in two sentences what you tell team 2.

**Time.** 5 minutes alone or in pairs.
**Think about.** Which team is hurt by the change, and who has to say yes? What does the comma in 4 of 30 documents do to your choice? Which sentence about revert is true for the 12 stored jobs (Cases EQ, AQ)?

## Exercise 2: write a Jira comment from evidence (4 min)

**Goal.** Turn raw evidence into the fixed comment structure, with an honest status and no values.
**Materials.** The evidence table; the headings from page 7.

| Evidence (SIMULATION) | Value |
|---|---|
| Track and cause | Contract: the stored value equals the document; the API returned text |
| Change | `riderNames` added to the form's list key; code off by default; pull request in draft |
| Local A/B (3 repeats each, shape probe; staged: 1 and 1 first, 3 and 3 only after an audited improvement) | List marker: 30 of 30 populated documents candidate, 0 of 30 baseline |
| Scored set | 20 of the 40 documents have ground truth rows (SIMULATION) |
| Exact match | 17 of 20 scored documents in both arms (repeat noise inside 1 document) |
| Confidence | 2 cells moved from HIGH to LOW in every candidate repeat; cause not established |
| Split check | 4 of 30 documents had a name with a comma split into two elements |
| DEV | A real job read through the result endpoint returned a list: `<dev job id>` |
| UAT | Not deployed; the batched deploy is later |
| PROD | No change |
| Stored jobs | Jobs stored before the change keep text |

**Steps.**
1. Write the comment with the seven headings in order and the final line.
2. Give each environment its own state.
3. Put the two limits (comma split, confidence flip) where a reader will see them; check there are no values, no approval claim and no number outside the table.

**Time.** 4 minutes.
**Think about.** Is "no regression" one claim or two? Which headings need an approval in Next steps (Cases EO, ES)?

## Exercise 3: spot unsafe wording (3 min)

**Goal.** Find what is wrong in each line and write a safe replacement.
**Materials.** The invented draft below. Mark each line OK or unsafe and give the class of the problem.

| Line | Text (SIMULATION) | Where it appears |
|---|---|---|
| 1 | "Approved for production after a local smoke on one document." | Jira comment |
| 2 | "BU is wrong; our output matches the form." | Reply to BU |
| 3 | "Remove the key and every job returns text again." | Rollback note |
| 4 | "The model is at fault; we changed nothing." | Manager email |
| 5 | "Status moved to Dev Done." (our own UAT retest not yet run) | Jira |
| 6 | "`riderNames` returned Rider X and Rider Y for the BU document." | PM comment |
| 7 | "No accuracy change and no confidence change." (2 cells flipped in every repeat) | Manager email |
| 8 | "Local evidence, not production approval: list marker 30 of 30 on the simulation set." | Jira comment |

**Steps.**
1. Mark each line; name the class (approval claim, blame, false rollback, unproven cause, early status, value leak, overclaim, or fine).
2. Rewrite each unsafe line with the evidence you would need; say which line, if any, could carry a value and under which rule.

**Time.** 3 minutes.
**Think about.** Which lines are about wording and which are about order of work? Does a correct sentence need a label as well (Cases EQ, ES)?

## Exercise 4: plan a consumer notice (3 min)

**Goal.** Fill the notice, put the steps in order and say who sends what.
**Materials.** The facts below and the notice table on page 7.

| Fact (SIMULATION, ILLUSTRATIVE days) | Value |
|---|---|
| Change | `riderNames`: text to list of strings |
| Environments | DEV live day 1; UAT day 8; PROD day 22 |
| Empty value | `[]` (decision recorded) |
| Stored jobs | Jobs stored before the change keep text |
| Known limit | A name that contains a comma is split into two elements |
| Readers | Team 1 (wants the array), team 2 (string client), the field-names page for the form |
| Contact | `<name>`; no automatic notice exists |

Steps to order: A send the notice; B update the field-names page row; C verify DEV with a real job; D our own UAT retest; E PROD push; F draft the notice.

**Steps.**
1. Put A to F in order and say who does each.
2. Fill the notice: fields, old and new type, empty rule, separator rule and limit, date per environment, stored jobs, how to cope, contact.
3. Write the one sentence about stored jobs and the one about the limit.
4. Say what the notice must not contain.

**Time.** 3 minutes.
**Think about.** Who is allowed to send it? What would team 2 do on day 8 if the notice arrived on day 21 (Cases ET, EP)?

## Exercise 5: handle a BU rejection (3 min)

**Goal.** Respond to "still wrong" without blame, using the original, the parity idea and expected-value ownership.
**Materials.** The timeline and the reduced matrix. The repository matrix has ten dimensions; this one is cut down.

| Time (SIMULATION) | Event |
|---|---|
| Day -2 | BU submitted a document in UAT; that job completed (before the UAT deploy and config push) |
| Day 0 | UAT deploy and config push; our UAT retest job returned a list; build, profile and config backup recorded; document hash prefix `h1` |
| Day 2 | BU reads its day -2 job: "still wrong, I still get text; also the third name should be in the list" |

| Dimension | Our day 0 | BU's job |
|---|---|---|
| Code build | `b1` | `b1` today; build at completion time unknown |
| Bundled profile and feature configs | `c1` | Same today; at completion time unknown |
| Input hash prefix | `h1` | `h2` |
| Job completed before the key was pushed | no | yes |
| Repeats of our document today | 5 of 5 list | not applicable |

**Steps.**
1. Say what you check first, and what each unknown would change.
2. Give the verdict for each dimension and the overall conclusion you can and cannot draw.
3. For "the third name should be in the list": who owns the expected value, and which status is it?
4. Outline the reply in three lines with no blame, and name the drafts (BU message, manager email) and who sends them.

**Time.** 3 minutes.
**Think about.** Which sentence needs a complete matrix before you may write it? What would you say if BU's document hash equalled yours (Cases AO, F)?

## Exercise 6: decide defaults for the four keys (2 min)

**Goal.** Record each decision with the right decider, and know which defaults become open items.
**Materials.** The table; the decision table on page 6.

| Key | Context (SIMULATION) |
|---|---|
| `empty_value` | Owner not reachable; team 1 iterates over the field |
| `type_change` | Owner answered: in place, with a notice |
| `stored_jobs` | Owner not reachable; no migration tool exists |
| `transition_field` | Neither consumer asked for it; the ticket text from BU says the expected output is a list only |

**Steps.**
1. For each key write the choice, the `--decided-by` value and whether it goes on the open-item list.
2. Write the recording command for one key (options only; see [[Appendix C: Command Reference]]).
3. Say what the validator would catch if you skipped all four.

**Time.** 2 minutes.
**Think about.** Is an unreachable owner a reason to guess? Which row would be a mistake to record as `bu`?

## Facilitation notes

| Topic | Note |
|---|---|
| Format and answers | Pairs; one writes, the other challenges. The core path runs Exercise 1 only. Answers are in [[Appendix F: Workshop Exercise Answer Key]]; hand them out after each attempt, not before |
| Debrief | Ask for disagreements before showing the key; there are two defensible answers in Exercise 1 and one in Exercise 6 |
| Limits | Paper only: no command is run, no number is measured. Do not quote the invented numbers outside the room |

## Key takeaways

1. A design choice is a table of blast radii, not a preference; write it before the code.
2. A comment is a fixed structure with an honest state per environment and each limit visible.
3. Unsafe wording falls into a few classes: approval claim, blame, false revert, unproven cause, early status, value leak.
4. A notice has content, order and a sender; stored jobs and known limits belong in it.
5. "Still wrong" starts with the original, the job's age and the owner of the expected value, not with an argument.

---

Related: [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[8. Case Studies: Contract and Communication Cases]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
<<<PAGE 9 END>>>

<<<PAGE 10 START>>>
Notion title: 10. Minimum Version You Can Adopt Tomorrow

# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need a new tool. You need six rules, a written options page, four recorded decisions and one honest sentence in every message. Do it by hand for a month, then decide what to automate."

## The six rules

1. **Compare first.** Before choosing a track, compare the stored value with the document. Right value, wrong shape is a contract case (page 3).
2. **Options before code.** Write two or three options with their blast radius, including who else reads the field (Cases EN, AQ).
3. **Shape at the boundary.** Prefer the API boundary behind a per-form switch; the pipeline keeps text (page 5).
4. **Four decisions, recorded.** `empty_value`, `type_change`, `stored_jobs`, `transition_field`, each with a decider; no answer means a default, written as a default (page 6).
5. **Read the real endpoint.** Prove the shape through the result endpoint, never from a local run or the stored record (Cases EO, EV).
6. **No claim without evidence.** Local is not approval; each environment has its own state; unknown stays "not identified" (page 7).

## The one-page change note

Copy this into the ticket or the case handoff before any code. A longer template is in [[Appendix A: Templates]].

| Line | Fill in |
|---|---|
| Symptom and track | One sentence, and the track |
| Value right? | Yes or no, compared with the stored original |
| Options | Two or three, with blast radius each |
| Chosen | Which one, and why the others were rejected |
| Decisions | Four keys, answer, decider |
| Readers of the field | Consumers, the scorer, any other service |
| Stored jobs | What they return after the change |
| Revert | What the revert does for new jobs and for stored jobs (Case EQ) |
| Known limit | The separator rule, or the equivalent for your heuristic (Case EP) |
| Messages | Jira comment, PM comment, BU message, manager email (drafts) and the notice |

## Seven things to do this week

| Who | Action |
|---|---|
| Everyone | Replace "approved" and "validated" in drafts with "local, not production approval" where it is true |
| AI engineer | Write the options page for the next contract ticket before touching code |
| AI engineer | Ask `stored_jobs` and `empty_value` explicitly, with a recommendation |
| QA | List every reader of a changed field, including the scorer (Case AQ) |
| PM or BU liaison | Agree who sends the consumer notice and on which date per environment (Case ET) |
| Director | Ask for one past type change and the record of who decided it |
| Auditor | Ask for one Jira comment, one decision record and the field-name page version before and after |

## The cheapest checks, in order of value

| Check | Cost (guidance, not measured) | Catches |
|---|---|---|
| Compare the stored value with the document | Minutes | Wrong track (Cases F, P) |
| Count the four decision keys in the plan | A minute | An unasked choice; the tool does not check it |
| Read the result endpoint for one real job | Minutes | A table built from the stored record (Case EO) |
| Write the revert sentence | A minute | The "remove the key" illusion (Case EQ) |
| Name the known limit in the notice | A minute | A surprised consumer (Case EP) |
| Say what is not proven | A minute | Overclaim (Case ES) |

## A month later: what to automate first

Guidance, not repository rules. A check that the four decision keys exist before the plan is approved (the tool only rejects an empty list today); a test that keeps the two copies of the separator expression equal (none was found at the time of writing); a script for the compare step that is not tied to one form. Do not automate the notice: it needs the owner.

## What this approach is not

- It is not a versioning system. The API schema does not pin the type of these fields, so there is no machine-readable contract; consumers learn the type from the documentation page.
- It is not an automatic notice. Nothing tells consumers; a person does.
- It does not revert stored jobs. Removing the switch changes new jobs only.
- It does not make the split exact. A heuristic splitter can cut an item that contains a separator.
- It does not prove the effect on consumers. No client breakage was measured; the series gives no numbers on it.
- It is not an approval process. People approve; the record shows what they approved.

## When this is overkill

| Situation | A lighter version |
|---|---|
| A field no consumer reads yet and no stored job exists | Options sentence and the revert sentence; skip the notice |
| A private test profile you created today | Prove the shape through the endpoint once |
| A pure accuracy fix with no change in shape or type | The accuracy track; none of the four decisions apply |

It is not overkill for a field that a consumer already parses, and never for a breaking type change on a shared environment.

## Key takeaways

1. Six rules and a one-page change note give most of the safety.
2. Compare the value with the document, then write options before code.
3. Four decisions, recorded with a decider; a default is written as a default.
4. Prove the shape through the real endpoint and say how stored jobs and revert behave.
5. Automate the checks only after doing them by hand; the notice stays with the owner.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix A: Templates]]

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]
<<<PAGE 10 END>>>

<<<PAGE 11 START>>>
Notion title: Appendix A: Templates

# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write the Jira comment, the PM comment, the BU message or the manager email for a contract change, to record a consumer-facing decision, to write the consumer notice, to draft the row for the field-name documentation page, or to compare design options before coding. Fill every `<placeholder>`. Every filled example on this page is INVENTED and labelled SIMULATION: the form "Policy Rider Notice", the field `riderNames`, all counts and all dates are made up and are not evidence. Tags: `[REPOSITORY RULE]` marks structure that comes from the BU Bugfix agent file, the shared rules file or the case templates folder (copy it, do not edit it); `[GUIDANCE]` marks advice of this series (a team may change it); `[SIMULATION]` marks an invented example. The repository has its own templates for the Jira comment, the BU message and the manager email (in the project's case templates, evidence folder); the PM comment has only an outline in the agent text; the decision record, the consumer notice, the field-doc row wording and the options sheet are series guidance built to sit beside the repository templates, not to replace them. Never put document values, ticket ids, job ids, comment or page ids, account ids, bucket, table or log-group names, host names, URLs, person names or secrets into a filled template that leaves your machine. Field names, counts and placeholders are fine.

---

## How to use the templates

| Tag | Meaning | Who may change it |
|---|---|---|
| `[REPOSITORY RULE]` | Heading order, fixed ending lines, line counts of the drafts | Nobody; copy it and fill the content |
| `[GUIDANCE]` | Our advice: notice items, options sheet columns, decision record layout | The team that owns the change |
| `[SIMULATION]` | An invented example that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one contract change: the options sheet (8) before any code; the decision record (5) when each answer arrives; the Jira comment (1) when the fix is verified on DEV; the field-doc row (7) before the page is written; the PM comment (2) after `Dev Done`; the BU message (3) and the manager email (4) only if the owner needs them; the consumer notice (6) after the change is live and verified. Drafts of the BU message and the manager email are saved in the case's `evidence` folder and are never sent by the agent `[REPOSITORY RULE]`.

Shared limits for every template. Local evidence is labelled "local, not production approval". Each environment has its own state: DEV, UAT, PROD. A status is not written until the evidence step for it is done. No blame. No document values.

## 1. Jira technical comment

`[REPOSITORY RULE]` Headings in this order; English; no document values; no tokens; posted only after the user approves. The last line is "No status transition was made". Update Jira as soon as the fix is developed and verified on DEV; do not wait for the batched UAT deploy, and say so.

```markdown
## Implementation update
<Honest status in two sentences. "UAT: pending batched deploy" when UAT is later.>

### Root cause
<Bucket and one-line evidence: field names and counts, no values. For a contract change:
the stored value matched the original; the API returned <type> where the consumer needs <type>.>

### Fix
<What changed: code (off by default), config key, profile. Pull request state.>

### Evidence
<Local runs, counts, dataset version. "Local, not production approval.">
<What is NOT proven, in one line.>

### DEV status
DEV: <state, job reference>. UAT: <state>. PROD: <state>.

### Validation
<How it was checked: read through the real result endpoint, repeat counts.>
<What a revert does: new jobs return <shape>; stored jobs keep their stored shape.>

### Next steps
<Items that need an approval or an answer: merge, UAT promotion, field-name page, consumer notice.>

No status transition was made.
```

Filled example. `[SIMULATION]` (invented field and numbers):

```markdown
## Implementation update
The `riderNames` list shape is verified on DEV for the new config. UAT: pending batched deploy.

### Root cause
Contract: the extracted value matched the original; the API returned text where the consumer needs a list.

### Fix
One config key adds the field to the boundary shaping; the code is off by default. Pull request: draft.

### Evidence
Local A/B on a SIMULATION set: list marker 20 of 20 documents (baseline 0 of 20); exact match 17 of 20 in both.
Local, not production approval. Not proven: any effect on a consumer, and the confidence label on every document.

### DEV status
DEV: verified with a real job (reference in the case). UAT: pending. PROD: no change.

### Validation
Read through the real result endpoint, 3 repeats (staged: 1 baseline and 1 candidate first, then 3 and 3 only after an audited improvement). Revert: new jobs return text; stored jobs keep their stored shape.

### Next steps
Needs approval: merge, UAT promotion, field-name page update, consumer notice.

No status transition was made.
```

Variants `[REPOSITORY RULE]` (the template lists them): cannot reproduce, model limit, waiting for BU, output correct, UAT regression with parity proven, correction. A wrong comment is never deleted: a new comment states what was wrong and gives the corrected content (Case EO).

## 2. PM comment (after `Dev Done`)

`[REPOSITORY RULE]` The agent text gives an outline only: outcome, environments, what to expect; no document values. It is not the place for audit values. Posted after approval. The layout below is `[GUIDANCE]`.

```markdown
Outcome: <one sentence, field names only>.
Environments: DEV <state>. UAT <state>. PROD <state>.
What to expect: <what a consumer sees for new jobs; what stored jobs return>.
BU re-test: owned by the PM; our own UAT job is recorded in the case.
Open items: <approvals or decisions still open, including any recorded as default>.
```

`[SIMULATION]`:

```markdown
Outcome: the list shape for `riderNames` is live on DEV and UAT.
Environments: DEV verified. UAT verified with our own job. PROD not yet.
What to expect: consumers see a list instead of text for new jobs; stored jobs keep their old shape.
BU re-test: owned by the PM; our own UAT job is recorded in the case.
Open items: consumer notice date (owner); the empty-value choice was recorded as default.
```

## 3. BU message (draft only)

`[REPOSITORY RULE]` Seven lines. The agent never sends it and never asks the user to confirm it; the user sends it only for an official escalation. Use placeholders for dates and contacts.

```markdown
- Case ID: <case id>
- What was fixed (or the question we need answered): <one sentence, no values>
- Document to re-test: <file name> (job <job reference>)
- Expected result: <field name> returns the value BU gave; no values written here
- Environment: <UAT>
- Deadline: <date>
- Contact: <name>
```

`[SIMULATION]`:

```markdown
- Case ID: <case id>
- What was fixed: `riderNames` now returns a list in UAT; the items are unchanged.
- Document to re-test: <file name> (job <job reference>)
- Expected result: `riderNames` returns the items BU gave; no values written here
- Environment: UAT
- Deadline: <date>
- Contact: <name>
```

Wording rules for the BU message are in [[Appendix E: Wording and Approval Rules]].

## 4. Manager email (draft only)

`[REPOSITORY RULE]` Six short lines: what was wrong; what changed (or why nothing changed); two numbers plus the regression (or the parity proof); risk; decision needed; dates. Draft only; never sent by the agent.

```markdown
1. What was wrong: <one sentence>
2. What changed (or why nothing changed): <one sentence>
3. Two numbers plus the regression: <number 1>, <number 2>, <regression result>
4. Risk: <who is affected and how>
5. Decision needed: <the decision and who makes it>
6. Dates: DEV <date>, UAT <date>, PROD <date>
```

`[SIMULATION]` (numbers invented):

```markdown
1. What was wrong: consumers received text for a list field; there was no accuracy defect.
2. What changed: the API now shapes the field as a list for new jobs.
3. Numbers: exact match 17 of 20 before and after; list marker 20 of 20; no regression on the release set.
4. Risk: breaking type change for strictly typed consumers; stored jobs keep text.
5. Decision needed: approve the consumer notice and the PROD date.
6. Dates: DEV <date>, UAT <date>, PROD <date>.
```

For the parity case the repository template replaces line 3 with the timeline, the statement that controlled inputs are identical (hash prefixes), the repeat counts, who was asked and what is not proven.

## 5. Decision record

`[REPOSITORY RULE]` Recorded with `case.py decide <TICKET> <key> --question ... --choice ... --decided-by user|default|bu|owner`. All three options are required; the tool also stores the date. Recording the same key again replaces the earlier entry, so put the reason in the handoff note. The layout below is `[GUIDANCE]`.

| Field | What to write |
|---|---|
| key | A stable name: `empty_value`, `type_change`, `stored_jobs`, `transition_field` (series reading, page 6) |
| question | The question as the owner saw it, with the options |
| choice | The answer in words |
| decided_by | `user`, `default`, `bu` or `owner` |
| reason (handoff note, not stored by the tool) | One sentence; if `default`, say why nobody answered |
| open item | Yes when `default` |

`[SIMULATION]` four records for the invented form:

| key | question | choice | decided_by |
|---|---|---|---|
| `empty_value` | When no item is found for `riderNames`, `null` or `[]`? | `[]` | `user` |
| `type_change` | Accept a breaking type change in place, from which date? | In place, with a consumer notice; dates in the notice | `user` |
| `stored_jobs` | What do already stored jobs return? | They keep their stored shape; no migration | `default` |
| `transition_field` (series reading, page 6) | Keep the old text field next to the list for a period? | No | `default` |

Command form `[SIMULATION]` (placeholders only):

```bash
case.py decide <TICKET> stored_jobs --question "What do stored jobs return?" --choice "Keep stored shape" --decided-by default
```

Two `default` rows must appear in the Jira comment's next steps and in the handoff as open items.

## 6. Consumer notice

`[GUIDANCE]` The repository has no automatic notice, no consumer list and no deprecation header (none found at the time of writing). The owner sends the notice after the change is live and verified (Case ET); we write the draft and leave dates and contacts as placeholders.

```markdown
Subject: Change to the type of <field name(s)> on <form name>

What changes: the field(s) <field names> change from <old type> to <new type>.
Why: <one sentence, no blame>.
Empty value: <[] or null>.
Separator rule: <how the list is made>. Known limit: <the failure class, for example an item that contains a separator is split>.
Effective date: DEV <date>. UAT <date>. PROD <date>.
Stored jobs: jobs completed before the change keep <old type>; jobs completed while the switch was on keep <new type>.
How to cope: check the type of the field in the response and accept both during the transition.
Documentation: the field-name page for <form name> is updated on <date>.
Contact: <name>
```

`[SIMULATION]`:

```markdown
Subject: Change to the type of `riderNames` on the Policy Rider Notice form

What changes: `riderNames` changes from text to a list of strings.
Why: consumers asked for one element per item.
Empty value: [].
Separator rule: items are split on line breaks, commas, semicolons and similar marks. Known limit: an item that itself contains one of these marks is split into two elements.
Effective date: DEV <date>. UAT <date>. PROD <date>.
Stored jobs: jobs completed before the change keep text; jobs completed while the switch was on keep a list.
How to cope: check the type of the field in the response and accept both during the transition.
Documentation: the field-name page for the form is updated on <date>.
Contact: <name>
```

Checklist before sending `[GUIDANCE]`: dates are per environment; the stored-job sentence is present; the known limit is named; no value, id or link is in the text; the owner sends it, not the agent.

## 7. Field-doc row (the form's "OCR field names" page)

`[REPOSITORY RULE]` When a field is added, removed or renamed, or its output type changes, update the form's field-name page. One page per form. Read the page as HTML; draft only the affected rows as HTML and show them to the user; after approval write the page as HTML (Markdown is refused because the page holds macros); refetch and compare so that only those rows changed; keep the previous version number in the case evidence. Row convention: keep the old description paragraph, add a paragraph tagged `[YYYYMMDD-<TICKET>]`, then a paragraph with the new behaviour.

Evidence files named by the repository template: the draft rows, the version before, the diff.

Row skeleton `[GUIDANCE]` (HTML shown as text; adapt to the page's real markup):

```html
<tr>
  <td>riderNames</td>
  <td><p>Old description paragraph, unchanged.</p>
      <p>[YYYYMMDD-<TICKET>]</p>
      <p>New behaviour in one or two sentences.</p></td>
</tr>
```

`[SIMULATION]` new-behaviour paragraph: "Returned as a list of strings (list[str]); an empty list when nothing is found. Older stored jobs keep their stored shape (text)."

| Check before writing | Why |
|---|---|
| The user saw the new rows | An external write needs approval |
| The page has a mapping for this form | A form with no page yet is asked about first |
| The previous version number is saved | The page history is the rollback |
| After the write only the intended rows differ | Proven by refetch and compare, not by a test |

## 8. Design options sheet

`[GUIDANCE]` (the agent requires 2 or 3 options with blast radius before coding, recorded in `handoff.md`). One row per option; keep the rejected options with the reason.

| Question | Option A | Option B | Option C |
|---|---|---|---|
| Where does the change live? | | | |
| Does it give the consumer the shape asked for? | | | |
| Which shared code does it touch? | | | |
| Which other forms use that code? | | | |
| What does the confidence step see? | | | |
| What does a revert do, and to which jobs? | | | |
| What must the consumer do, and by when? | | | |
| Who else reads the field (scorer, local lane, audit comment)? | | | |
| Cost in code and test | | | |
| Chosen? Reason if not | | | |

`[SIMULATION]` filled for the invented field:

| Question | A: boundary shaping behind a per-form key | D: second list field next to the text field | E: do nothing, consumer splits |
|---|---|---|---|
| Where | Router and one config key | Schema, profile, router | Consumer code |
| Shape asked for | Yes | Yes, plus the old text | No change on our side |
| Shared code | Small, off unless the key exists | Medium | None |
| Other forms | No, unless they add the key | No | No |
| Confidence step | Unchanged; the pipeline keeps text | New field needs its own confidence | Unchanged |
| Revert | Removing the key reverts new jobs only | Remove the new field | Not applicable |
| Consumer action | Handle both types during the transition | None until it moves | Split on its side |
| Other readers | The scorer must split the same way | Needs a row in the field-name page | None |
| Chosen | Yes, if the owner accepts a breaking change | Only if a consumer cannot move | Only if the owner agrees |

---

Related: [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
<<<PAGE 11 END>>>

<<<PAGE 12 START>>>
Notion title: Appendix B: Glossary and FAQ

# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a PM or BU liaison, a director, a QA engineer, an auditor or a new engineer asks about a contract change (a field whose value is right but whose type or structure is wrong for the consumer) and the messages around it. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "as read from the code", "series guidance" or "not verified", keep that wording: the limit is part of the answer. The code facts were read on 2026-11-27 in the service repository (`app/pipeline/response_shape.py`, `app/pipeline/executor.py`, `app/pipeline/context.py`, `app/routers/ocr.py`), in the case tool (`ocr_eval_projects/scripts/bugfix/case.py` and `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py`), in the BU Bugfix agent file and in the shared rules file; the code was read, not run, and no deployed environment was queried. Never add document values, ticket ids, job ids, comment or page ids, account ids, bucket, table or log-group names, host names, URLs, person names or secrets to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Tracks and triage

| Term | Meaning |
|---|---|
| Accuracy track | A case in which the value is wrong against the document and the fix is config, prompt or postprocess. One of three values of the case's `track` (`accuracy`, `contract`, `defect`) |
| Blast radius | Series term: how much code, how many forms, how many jobs and which readers a change touches, and what a revert does. Written next to each design option; not a number the repository measures |
| Contract track | A case in which the value is right and the shape or type is wrong for the consumer. Its checklist differs from the standard flow: options first, decisions recorded, shape probe, field-name page, UAT read through the API |
| Defect track | A case in which deterministic code is wrong |
| Golden source | The stored original document (the S3 original). The copy BU attaches to a ticket may be cropped or edited, so analysis uses the original |
| Root cause bucket | A value of the case's `root_cause` field: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`. A contract change is bucket `code` with track `contract` |
| Works as designed | Calm wording for a case where the output equals the document and the complaint is a different convention; never "BU is wrong" |

### Shape and mechanics

| Term | Meaning |
|---|---|
| API boundary | The place where the result endpoint builds the response from the stored job. The shaping of listed fields happens here, not inside the pipeline |
| Boundary shaping | The repository's preferred pattern for a list field: the pipeline keeps text; the router converts the marked fields to lists when the result is built, behind a per-form feature-config key |
| `check_result` | The router function in the service that answers the result request. It reads the stored job, builds the set of list fields from the stored marker and shapes those fields |
| Confidence step | The step that labels each field HIGH or LOW by comparing the text of the primary value with the validator value (`str(value)`). It is the reason lists are not kept inside the pipeline |
| Empty value | What a list field returns when nothing is found. For a shaped field the helper returns `[]` for none, blank text and an empty list |
| `response_list_fields` | The per-form feature-config key: a JSON array of field names to be returned as lists. The executor copies the names into the stored marker |
| Separator expression | The regular expression the helper uses to split text into items: line breaks, commas, semicolons, several full-width and middle-dot marks, full stops, and an ASCII full stop only when neither neighbour is a digit. A copy exists in the scorer |
| Shape marker | The `responseListFields` entry that the executor stores with the job's result when the key is on. The router reads it for each job, so the shape follows the job, not today's config |
| Shape probe | `api_result_shape_probe.py`: calls the real result endpoint of a checkout with fake job records built from stored pipeline outputs. Its output holds document values, so keep it local |
| Stored job | A job record that already holds its result. Its response shape follows the marker stored with it |
| `to_response_list` | The helper that turns text or a list into a de-duplicated list of trimmed, non-empty strings |
| Transition field | Series reading: an old text field kept next to the new list for a period. It is a design option only; no router code returns both. The meaning is not stated in the agent text |

### Decisions

| Term | Meaning |
|---|---|
| Decision key | A stable name for a consumer-facing question: `empty_value`, `type_change`, `stored_jobs`, `transition_field`. Names are free text in the template; keep them stable per form |
| `decided_by` | Who answered: `user`, `default`, `bu` or `owner`. The tool accepts only these four values |
| Default (decision) | The safer choice taken when the user cannot answer; recorded with `decided_by` `default` and listed as an open item |
| Expected-value level | How the expected value is confirmed: `bu_confirmed`, `owner_confirmed`, `pending_bu` (and `unknown`). Reports must say which |
| Owner | The workspace owner, who decides consumer- and BU-facing choices and sends the consumer notice. The code does not say how the decider value `owner` differs from `user` |
| Safer default | Series guidance: the choice with the smaller blast radius when nobody answers, for example `[]` for an empty list field. Not a repository rule |

### Communication

| Term | Meaning |
|---|---|
| Approval claim | A sentence that says a change is approved or production ready when the evidence is a smoke, one document or a local run. The shared rules forbid it |
| Audit evidence exception | The one documented, user-approved place where real values may appear: the UAT audit comment in the ticket. Not in git, knowledge, docs, chat summaries or the PM comment |
| BU message | A seven-line draft for BU; draft only, sent by the user for an official escalation |
| Consumer notice | A manual message from the owner that tells consumers about a type change, with dates per environment. There is no automatic notice in the repository |
| Field-name page | The form's "OCR field names" documentation page. It is the only place where consumers learn the type of these fields; updated as HTML after approval |
| Manager email | A six-line draft: what was wrong, what changed, two numbers plus the regression, risk, decision needed, dates; draft only |
| Status gate | The condition under which a Jira status may be proposed: `In Progress`, `Dev Test`, `Dev Done`, each one step at a time with its own confirmation |

### Evidence

| Term | Meaning |
|---|---|
| ILLUSTRATIVE, SIMULATION | Marks of this series: ILLUSTRATIVE for an invented number, SIMULATION for an invented value or message |
| Local, not production approval | The label for any local or smoke evidence |
| Parity proof | The matrix that shows controlled inputs are identical, used before saying "it is not our change"; see the observability package |
| Stored original | The unchanged downloaded original, recorded by file name, size and SHA-256 |

## FAQ

### Concepts

**1. What is a contract change?**
A change to what the consumer receives, while the extracted value stays right: a type (text to list), a structure, or an empty-value rule. The test is page 3: compare the stored value with the original first. If it matches and the consumer needs another shape, the track is `contract`.

**2. Is a contract change an accuracy fix?**
No. Accuracy means the value is wrong against the document. A contract change can leave exact match unchanged. The A/B on a contract change checks that accuracy did not regress, not that it improved.

**3. Why not keep lists inside the pipeline?**
The confidence step compares `str(value)`. For a list that is the text of the list as the language prints it, not the text a validator returns, so labels could shift. That is a consequence read from the code, not a measured rate. So the pipeline keeps text and the router converts.

**4. Where exactly does the shape change?**
In the result endpoint, when a completed job is read. The executor stores the field names as a marker with the job; the router shapes the marked fields. The local pipeline lane does not go through the router, so it cannot show the change (Case EV).

**5. Is boundary shaping always the best design?**
No. Page 4 lists five options. Doing nothing (the consumer splits) can be right, and a second field can be right when two consumers cannot move together. The repository prefers boundary shaping; the choice is the owner's.

### Decisions

**6. Who decides `null` versus `[]`?**
The owner (the user). The shared rules say consumer- or BU-facing choices are asked and recorded. For a shaped list field the helper already returns `[]` for none, blank and empty list, so a different answer would need a code change.

**7. What if the owner does not answer?**
Take the safer default, record it with `decided_by` `default`, and list it as an open item. Never record a default as `user`.

**8. What does `decided_by` `owner` mean?**
The tool accepts it, but the code does not say how it differs from `user`. Agree the meaning in your team before using it, or use `user`.

**9. Does the tool check that I asked all four decisions?**
No. On the contract track `case.py validate` fails only when the decisions step is done and the decisions list is empty (and for a decision without a choice or with a decider outside the four values). Counting the four keys in the plan review is a human step.

**10. Can I change a recorded decision?**
Recording the same key again replaces the earlier entry; the tool stores the new date. It keeps no history, so write the reason in the handoff.

### Mechanics and stored jobs

**11. If I remove the config key, does everything return to text?**
No. New jobs return text. A job completed while the key was on keeps a list, because the marker is stored with the job and the router reads it from the stored job. This was read from the code; the comment next to the key reads like a full revert and is misleading for stored jobs.

**12. Can I convert stored jobs?**
Not by design. It would need new code or reprocessing. That is why `stored_jobs` is a named decision.

**13. Can one endpoint return two shapes?**
Yes, during a transition: the response schema types the value fields as any value, so a job without the marker returns text and a job with it returns a list. Consumers must handle both until the old jobs age out; the repository states no retention period for stored jobs in the files read for this series.

**14. How is a list split?**
On line breaks, commas, semicolons, several full-width and middle-dot marks, full stops, and an ASCII full stop only when neither neighbour is a digit. Items are trimmed, empty items dropped and duplicates removed in order. An item that itself contains a separator is split (Case EP).

**15. Is the separator expression tested for equality with the scorer's copy?**
No such test was found in the files read, at the time of writing. A comment says they must match; treat a change to one as a change to both.

### Messages and approvals

**16. May I say "approved" after a local run?**
No. The shared rules say a smoke, one document or a local run is not DEV, UAT or production approval. Write "local, not production approval".

**17. May I post a Jira comment without asking?**
No. The shared rules list a Jira comment and a Jira status change as ask-before actions. The agent proposes, the user approves. The one documented exception to the no-values rule, the UAT audit comment, is described in [[Appendix E: Wording and Approval Rules]].

**18. May the agent send the BU message or the manager email?**
No. Both are drafts saved in the case's evidence folder. The user sends them, only for an official escalation. Use placeholders for dates and contacts.

**19. Which Jira statuses may I use?**
The sequence `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`, one step at a time, each with its own confirmation. Never `To Do`, `Done` or `Cancel` in this workflow, and never backwards without an explicit instruction.

**20. Who closes the ticket and retests for BU?**
The BU retest is not part of the workflow: the PM handles BU and closes the ticket. We retest in UAT ourselves with one real job and record it.

**21. A wrong comment is already posted. Can I edit or delete it?**
The repository template says to correct it with a new comment that states what was wrong and gives the corrected content, and to add a dated note in the case (Case EO).

**22. How do I tell BU their expectation is not a defect?**
State what the document shows and what the service returned, and ask BU to confirm the expectation. Say "works as designed", never "BU is wrong".

### Limits

**23. Does the series measure how many consumers a type change breaks?**
No. Nothing in the repository measures it, and no page gives such a number.

**24. Is there an automatic consumer notice or a deprecation header?**
None was found at the time of writing. The owner sends the notice after the change is live and verified (Case ET).

**25. When is this approach overkill?**
For a field that no consumer reads yet and no stored job holds, or for a pure accuracy fix. It is not overkill for a field a consumer already parses, and never for a breaking type change on a shared environment.

**26. What can this approach not do?**
It is not a versioned API, it does not pin the type in the schema, it does not make the split exact, and it does not revert stored jobs.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
<<<PAGE 12 END>>>

<<<PAGE 13 START>>>
Notion title: Appendix C: Command Reference

# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Decision Catalogue]]

> AI reader note: this appendix lists only commands and options that were read in the scripts' argument parsers at the time of writing. Run every command from the workspace root with the workspace interpreter (`ocr_eval_mlflow/.venv/bin/python`) unless a row says otherwise. Placeholders in angle brackets are yours to fill; `<TICKET>` is the case folder name, which this document never spells out. Never paste a document value, a job id or a ticket id into a page that quotes these commands. If a command here disagrees with the script, the script wins: re-read its argument parser and fix this page.

---

## How to read this page

| Column or mark | Meaning |
|---|---|
| Reads | Reads files or code only; changes nothing |
| Writes local | Changes a local, git-ignored case file (`cases/<TICKET>/case.json`) |
| Writes output | Writes a file you name with an output option |
| External write | Changes a shared system (Jira, a page, DynamoDB, git remote). None of the commands on this page does that |

All commands here are local. Jira, page and deploy actions go through the agent with the user's approval, not through these scripts.

## 1. `case.py`: the case record and the checklist

Path: `ocr_eval_projects/scripts/bugfix/case.py`. Form: `python ocr_eval_projects/scripts/bugfix/case.py [--project <id>] <command> ...`. The `--project` option comes before the command and defaults to `vision_document_ocr`.

| Command | Purpose | Effect | Notes |
|---|---|---|---|
| `next <TICKET>` | Print the checklist, the recorded decisions, the Jira status gate and the next mandatory step | Reads | Prints `STOP: ask the user for approval first` when the next step needs approval |
| `decide <TICKET> <key> --question "..." --choice "..." --decided-by user\|default\|bu\|owner` | Record one consumer- or BU-facing decision | Writes local | All three options are required; the same key replaces the earlier record; then prints the checklist |
| `plan <TICKET> [--variants ...] [--documents ...] [--repeats N] [--gates ...] [--approver ...] [--approved-by ...] [--dataset-version <dataset>:<version>]` | Write or approve the plan | Writes local | `--approved-by` prints a reminder to also run the `step` command for `p1_approval`; `--dataset-version` also reads the frozen dataset versions and warns about a newer one |
| `update <TICKET> [--track accuracy\|contract\|defect] [--root-cause <bucket>] [--expected-value-status <level>] [--status <status>] [--note ...] [--run <id>] [--pr <id>]` | Update fields of the case | Writes local | Notes, runs and pull-request references are appended; other fields are replaced |
| `step <TICKET> <step> <status> [--reason ...] [--evidence ...]` | Mark a checklist step | Writes local | Status is one of `pending`, `done`, `skipped`, `n_a`; a `skipped` or `n_a` step needs a reason (`validate` complains otherwise); evidence is a run id, job id, commit or path, never a value |
| `checklist <TICKET> [--init]` | Print the checklist; `--init` adds one to a legacy case | Reads (Writes local with `--init`) | |
| `show <TICKET>` | Print the whole record | Reads | Keep the output out of tracked pages |
| `list` | One line per case | Reads | |
| `validate` | Check every case | Reads | Prints `PASS` or `FAIL`; exit code 1 on `FAIL` |

Allowed values read from the code at the time of writing:

| Option | Values |
|---|---|
| `--decided-by` | `user`, `default`, `bu`, `owner` |
| `--track` | `accuracy`, `contract`, `defect` |
| `--expected-value-status` | `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed` |
| `--root-cause` | `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` |
| `--status` (case) | `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix` |
| Step ids used on the contract track on these pages | `p0_classify`, `p1_decisions`, `p1_plan`, `p1_approval`, `p2_baseline`, `p2_candidate`, `p5_confluence`, `p5_jira`, `p5_comms`, `p4_dev_test`, `p7_uat_test`, `p8_dev_done`, `p8_notify` (the full list is `case_workflow.PHASE_STEPS`) |

Exit codes: `0` on success; `2` when the case does not exist for a command that needs one (the message shows how to create it) and when the parser rejects an option value; `1` from `validate` when it prints `FAIL`.

SIMULATION examples (invented key values; no real case):

```text
python ocr_eval_projects/scripts/bugfix/case.py update <TICKET> --root-cause code --track contract
python ocr_eval_projects/scripts/bugfix/case.py decide <TICKET> empty_value --question "Empty value for riderNames: null or []?" --choice "[]" --decided-by user
python ocr_eval_projects/scripts/bugfix/case.py decide <TICKET> stored_jobs --question "What do stored jobs return?" --choice "keep stored shape, no migration" --decided-by default
python ocr_eval_projects/scripts/bugfix/case.py step <TICKET> p5_confluence done --evidence "page version before: <n>"
python ocr_eval_projects/scripts/bugfix/case.py next <TICKET>
python ocr_eval_projects/scripts/bugfix/case.py validate
```

### What `validate` checks for decisions, and what it does not

| Checked | Not checked |
|---|---|
| A decision has a non-empty choice and a decider from the four values | That the four named keys exist |
| On the contract track, `p1_decisions` marked `done` with an empty decision list fails | That `stored_jobs` or `empty_value` was asked |
| The track is one of three values | That you compared the stored value with the original before choosing the track |

A `default` decision is accepted by the validator. Nothing forces you to list it as an open item; that is a manual duty (see [[6. Decisions to Record and Who Makes Them]]).

## 2. `api_result_shape_probe.py`: what the consumer would receive

Path: `ocr_eval_mlflow/scripts/run/api_result_shape_probe.py`. Use it to prove the response shape through the real result route of one checkout.

| Item | Detail |
|---|---|
| Run with | The service's own Python environment, with the current directory set to the service checkout under test: the base checkout for the baseline, the fix branch for the candidate. The script adds the current directory to the import path and imports the service application |
| Options | `--pipeline-dir <dir>` (required), `--doc-type <type>` (default: one medical form's type), `--fields <name> [<name> ...]` (default: one field), `--out <file>` (required) |
| Input | Every `*.json` file in `--pipeline-dir` that holds a `fields` key; each becomes a fake completed job in an in-memory store |
| Output | One JSON file: for each input file, `http_status`, `pipeline_has_marker` and, for status 200, the requested fields as the response gives them |
| Effect | Reads the input folder; writes the `--out` file; prints `ok <count>`; does not touch a real job store, DynamoDB or a deployed service |

SIMULATION call (placeholders):

```text
cd <service checkout>
<service python> <workspace>/ocr_eval_mlflow/scripts/run/api_result_shape_probe.py --pipeline-dir <dir of pipeline outputs> --doc-type <type> --fields riderNames --out <runtime dir>/api_riderNames.json
```

Limits, read from the script:

| Limit | Consequence |
|---|---|
| The marker comes from the stored pipeline output (`pipeline_has_marker` is true when the file holds `responseListFields`) | The probe tests the router, not the config: the input outputs must have been produced by a checkout whose config has the key |
| Defaults are one form type and one field | Pass `--doc-type` and `--fields` for anything else |
| The token it builds carries fixed claims (country, channel, scope) | It does not test authorisation rules |
| Files without a `fields` key or that are not valid JSON are skipped silently | A short `ok <count>` can hide skipped files; compare the count with the folder |
| The output holds document values | Keep it in the runtime folder outside git; never paste it into Jira, chat or a page |
| Fake store, no worker, no confidence step | It cannot show how a real job is stored; use a real DEV job for that |

## 3. `list_contract_compare.py`: baseline against candidate

Path: `ocr_eval_projects/scripts/bugfix/list_contract_compare.py`. Use it after the probe to count what changed.

| Item | Detail |
|---|---|
| Options | `--runs-dir <dir>` (required), `--gt <csv>` (required), `--field <name>` (default: one field), `--out-dir <dir>` (required) |
| Input | Folders in `--runs-dir` whose names match `*_r<digits>` (for example a baseline and a candidate with a repeat number), each holding `api_<field>.json` from the probe; a ground-truth CSV with two header rows (labels, then keys) that has a `FileName` column and the field column |
| Output | `contract_comparison.json` and `contract_comparison.md` in `--out-dir`, and the Markdown table on screen; aggregates only |
| Counted per run | Documents, HTTP 200, documents with the list marker, value kinds, validator kinds, confidence histogram, list-size histogram, invalid list items, the "list equals raw split" ratio, scored and unscored documents, exact match, populated exact, blank correctly empty |
| Effect | Reads inputs; writes only the two files in `--out-dir` |

Limits, read from the script:

| Limit | Consequence |
|---|---|
| The pipeline subfolder is hard-coded (`ocr_aws_local/medical_certificate_simplified` under each run folder) and is read for every document whose value is a list | For another form the script fails or reads the wrong folder until it is edited |
| The default field is one field | Always pass `--field` |
| The "list equals raw split" check splits the raw text on line breaks only; the service splits on many separators | A correct split can count as a mismatch when the raw text has commas or full stops; use the column as a smoke check for newline-delimited fields |
| Scoring joins list items with line breaks and compares with the ground-truth text | A field whose ground truth uses another separator scores wrong |
| Documents without a ground-truth row are counted as unscored | A good "exact" ratio can rest on few documents; read the scored count |
| It counts shapes and text equality, not meaning | It does not replace the A/B gate on the release set |

## 4. Order of use and what each step proves

| Step | Command | Proves | Does not prove |
|---|---|---|---|
| 1 | Probe on the base checkout, then on the candidate checkout | The shape that the route returns for the same stored outputs | That the pipeline wrote the marker in a real run |
| 2 | Compare tool on the run folders | Counts of kinds, sizes, confidence labels and exact match | Anything outside the folder names it reads |
| 3 | `case.py step ... done --evidence "<run id or path>"` | That you recorded the step | That the step passed; the evidence file shows that |
| 4 | `case.py validate` | The record is internally consistent | That the decisions are right or complete |

## 5. Other scripts named in the agent text (not documented here)

`trace_job.py`, `uat_promote_check.py`, `config_snapshot.py`, `open_pr.py`, `service_worktree.py` and `ticket_runs_summary.py` sit next to `case.py`. They are covered in the bug-fix workflow package; their options were not re-read for this appendix, so do not copy options from this page for them.

## What is not here

- No command sends a Jira comment, a message or an email. Those are actions of the agent after approval, and the drafts are saved as files.
- No command updates a field-names page; that is done through the page tools with the user's approval.
- There is no command that checks the four decision keys, the separator expression in both places, or a consumer's reading of the field.

---

Related: [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]] | [[Appendix H: Source Map and Where to Look in the Repository]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Decision Catalogue]]
<<<PAGE 13 END>>>

<<<PAGE 14 START>>>
Notion title: Appendix D: Decision Catalogue

# Appendix D: Decision Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Wording and Approval Rules]]

> AI reader note: use this page to answer "which decisions must I ask on a contract change", "what are the options for each", "what is the safer default", "who decides", "how is it recorded", "what does the tool check" and "which other decision keys appear in the workflow". It separates three kinds of statement: repository rules (the shared rules file, the BU Bugfix agent file, the contract-change scenario template, `case.py` and `case_workflow.py`), series guidance (the recommended safer defaults and the effect columns, which are series analysis and not rules) and SIMULATION (invented example records). The code and files were read on 2026-11-27. The decision key names are free text in the repository: `case.py decide` accepts any key, so a team that spells a key differently still passes validation. Real case records exist locally and use these key names; they are local and git-ignored and are not quoted here. Never add document values, ticket ids, job ids, account ids, host names or person names when you record or quote a decision: a record holds the choice, not data.

---

## 1. What a decision is, in the repository

| Item | What the repository says | Source |
|---|---|---|
| Rule | Consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is unavailable, take the safer default, record it as a default and list it as an open item | Shared rules, "Decisions are the user's" |
| First reply | Four lines: workflow, files, "decisions for you" with a recommendation each, approvals needed | BU Bugfix agent, "Start" |
| Where recorded | The case record's `decisions` list, written with `case.py decide <TICKET> <key> --question ... --choice ... --decided-by <who>` | `case.py` |
| What is stored per decision | key, question, choice, decided_by and the date | `case_workflow.add_decision` |
| Allowed `decided_by` | `user`, `default`, `bu`, `owner` | `case_workflow.DECIDERS` |
| Replacing | The same key replaces the earlier entry; no history is kept | `case_workflow.add_decision` |
| Checklist step | `p1_decisions` ("Record every consumer/BU-facing decision"); then `p1_approval`, where the user approves the plan and the decisions | `case_workflow.py` step list |

## 2. The four contract decisions

The scenario template for a contract change lists exactly these four keys and says names are free text, kept stable per form. The "safer default" and "effect" columns are series guidance.

| Key | Question to the owner | Options | Safer default (series guidance) | Decider | Effect |
|---|---|---|---|---|---|
| `empty_value` | When nothing was found, return `null` or `[]`? | `null`; `[]` | `[]` for a list field | The owner (`user`); the consumer's stated need counts as input | A consumer that checks for null and one that iterates break in different ways; for a shaped field the helper already returns `[]` |
| `type_change` | Is a breaking type change accepted, from which date, in place or beside the old field? | Change in place; add a second field; do nothing | In place, only together with a consumer notice | The owner (`user`); consumers are informed, not asked | A strictly typed client fails when text becomes a list |
| `stored_jobs` | What do jobs that were stored earlier return? | Keep what they hold; reprocess; migrate stored records | Keep what they hold; no migration | The owner (`user`) | The same endpoint can return two shapes during a transition; removing the key does not revert them |
| `transition_field` | Keep the old text field next to the list for a period? | Yes (needs new code); no | No, unless a consumer asks | The owner (`user`) | A design option, not an existing feature; costs code and a second confidence entry |

### 2.1 `empty_value`

| Property | Content |
|---|---|
| Why it is asked | An empty result is a product decision. A consumer may have a default or may check for null |
| What the code does today | `to_response_list` returns `[]` for none, blank text and an empty list. So for a shaped field `[]` is already the behaviour |
| When asking still matters | A different answer (`null`) needs a code change, and a non-shaped field keeps whatever the pipeline returns |
| How to record | `case.py decide <TICKET> empty_value --question "..." --choice "[]" --decided-by user` |
| What to say in the Jira comment | "Empty value: `[]`; recorded by the owner" |
| Case | Case M: a tick box where the consumer never wanted `null`; the point was that the choice belongs to the owner and must be written down |

### 2.2 `type_change`

| Property | Content |
|---|---|
| Why it is asked | A change from text to a list is breaking for a strictly typed consumer |
| Options in detail | In place: one field, new type; notice with dates. Second field: both shapes for a period; needs schema, profile and router code and its own confidence. Do nothing: the consumer splits |
| Safer default | In place with a notice, because boundary shaping is small and switchable; a second field only when a consumer cannot move |
| How to record | The choice includes the effective dates as placeholders until the owner fixes them |
| Related page | The consumer notice in [[Appendix A: Templates]] (template 6) |
| Case | Case ER: two facts in one string; the contract fix was a second field, not a type change |

### 2.3 `stored_jobs`

| Property | Content |
|---|---|
| Why it is asked | The shape of an answer follows the marker stored with the job (read from the code), so stored jobs behave differently from new ones |
| Behaviour by job | Completed before the key existed: text. Completed while the key was on: a list, even after the key is removed. Completed after removal: text |
| Options in detail | Keep what they hold (no change); reprocess (new code or manual runs; not designed); migrate stored records (not designed) |
| Safer default | Keep what they hold |
| Where to say it | The Jira comment's validation line, the consumer notice, the PM comment |
| Case | Case EQ: "remove the key to revert" holds for new jobs only |

### 2.4 `transition_field`

| Property | Content |
|---|---|
| Meaning | Series reading: keep the old text field next to the new list. The agent text names the key but does not define it; the only definition found is a one-line note in an archived handoff. If the owner uses the words differently, ask |
| Safer default | No, unless a consumer asks |
| If yes | Treat it as option D of page 4: new schema field, profile change, router code, its own confidence column, its own documentation row |
| Not in the code | No router code returns an old text field next to a new list field |

## 3. Process decisions that also appear

These keys appear in the agent text or the templates. They are not contract keys; they are listed so a reader does not mistake them for one.

| Key | Phase | What it records | Checked by code? |
|---|---|---|---|
| `dataset_version` | Experiments | The pinned frozen dataset version when a newer one exists | Yes: `validate` reports a problem when the plan pins a dataset version, a newer frozen version exists and no `dataset_version` decision is recorded |
| `dataset_feeding` | Closing | Whether the case feeds the dataset or the regression pack (the case record also has a `dataset_feeding` field with its own allowed values) | Only the case field's status values |
| `bu_expected_value` | Dataset step | The level of the expected value (section 4) | No |
| `bu_audit_sensitive_in_jira` | UAT evidence | Once per ticket: the user agrees that the audit comment may carry values | No |
| `responsibility_conclusion` | Parity cases | The question "is the UAT failure caused by a change on our side?", the verdict row, `decided_by user` | No |

## 4. Who owns the expected value

| Status (`--expected-value-status`) | Meaning | Who states it | Record | Reports must say |
|---|---|---|---|---|
| `bu_confirmed` | BU gave the value in the ticket | BU | `case.py update <TICKET> --expected-value-status bu_confirmed` | BU-confirmed |
| `owner_confirmed` | The workspace owner states the ground truth | The owner (`user`) | `decide bu_expected_value ... --decided-by user` and the status `owner_confirmed` | owner-confirmed, not BU-confirmed |
| `pending_bu` | Derived by an explicit owner rule | Nobody yet | The status stays `pending_bu` until the user confirms | pending |
| `unknown` | Not yet set | Nobody | Default value | unknown |

The agent never fills a cell from pipeline output on its own. If neither BU nor the user gave a value, the record says "not now" and what is needed.

## 5. Who decides, in one table

| `decided_by` | Use when | Notes |
|---|---|---|
| `user` | The workspace owner answers | Consumer- and BU-facing choices are the user's |
| `default` | No answer; the safer default was taken | Must appear as an open item in the handoff and the Jira next steps |
| `bu` | BU stated the choice in the ticket | Quote only the decision, never values |
| `owner` | Accepted by the tool | The code does not define how it differs from `user`; agree the meaning first, or use `user` |

## 6. What the tool checks and what it does not

| Check | Done by `case.py validate`? |
|---|---|
| A decision has a non-empty choice | Yes |
| `decided_by` is one of the four values | Yes |
| On the contract track, `p1_decisions` is done and the list is not empty | Yes |
| The four contract keys exist | No |
| The key spelling matches the template | No |
| A `default` decision is listed as an open item | No |
| The choice makes sense for the consumer | No |

The plan review is where the four keys are counted. A team that wants a check can add one; the repository does not have it at the time of writing.

## 7. Example records (SIMULATION)

Invented form "Policy Rider Notice", field `riderNames`:

| key | question | choice | decided_by | Open item? |
|---|---|---|---|---|
| `empty_value` | When no item is found, `null` or `[]`? | `[]` | `user` | No |
| `type_change` | Accept a breaking type change in place? | In place; notice dates to be set by the owner | `user` | No |
| `stored_jobs` | What do stored jobs return? | Keep their stored shape | `default` | Yes |
| `transition_field` | Keep the old text field for a period? | No | `default` | Yes |

A reviewer reads this table and asks: who confirmed the two `default` rows, and when will the owner answer?

## 8. Decisions this catalogue does not cover

- Which branch continues and whether to ship at all: named in the shared rules as owner decisions, with no fixed key.
- Approvals (push, pull request, deploy, DynamoDB write, Jira comment or status change, email, deletion): these are approvals, not decisions; see [[Appendix E: Wording and Approval Rules]].

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix A: Templates]] | [[Appendix E: Wording and Approval Rules]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Wording and Approval Rules]]
<<<PAGE 14 END>>>

<<<PAGE 15 START>>>
Notion title: Appendix E: Wording and Approval Rules

# Appendix E: Wording and Approval Rules

Navigation: Previous: [[Appendix D: Decision Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]

> AI reader note: use this page to answer "may I write this sentence", "which wording is safe", "what must I ask before doing", "which Jira status may I propose now", "may a value appear in this message" and "how do I cite the audit-evidence exception". It separates three kinds of statement: repository rules (the shared rules file `.github/copilot-instructions.md`, the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md` and the case templates), series guidance (the wording pairs and the sentence tests) and SIMULATION (every sample sentence here is invented; no real message text is quoted). The files were read on 2026-11-27. The shared rules are workspace rules, not an automatic check: hooks enforce some risky commands and session end, not wording, so a reviewer has to read the message. Never add document values, ticket ids, job ids, comment or page ids, account ids, host names, URLs, person names or secrets to a message, a note or this page.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in the shared rules, the agent file or a template, and checkable there | "the shared rules say", "the agent says" |
| Series guidance | Our advice for wording and review | `[GUIDANCE]` |
| Simulation | An invented sentence that shows the pattern | SIMULATION |

## 2. The ask-before list (quoted from the shared rules)

The shared rules say, in the "Rules" section:

> Ask before push, PR create/abandon, DynamoDB write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers. Draft first, act after confirmation.

| Action | What "ask" means in practice for a contract change |
|---|---|
| push | Show the branch and what it contains; push after approval |
| PR create or abandon | Show the title and description; create after approval |
| DynamoDB write | The config key goes live only through an approved push, after the PR is merged and never from a fix branch or ticket worktree; back up, dry-run, push, read back, compare |
| deploy | Code deploy covers API and worker together; ask before each environment |
| delete | Never delete a posted comment; correct it with a new one |
| Jira comment or status change | Draft first; post after approval; one status step at a time |
| email | Draft only; the user sends it |
| loading or unloading schedulers | Not part of a contract change |

Two more rules from the same section apply to every message:

> Never publish document values, patient/customer data, tokens or credentials (chat, Jira, PRs, email, knowledge, docs, git).

> No approval claims. A smoke, one document or a local run is not DEV/UAT/production approval.

The agent adds, at the start of a ticket, an "approvals needed" line in its four-line first reply, and a "stop and ask" list that includes: anything that would write to DynamoDB, a shared branch, Jira or email, and a consumer-facing decision that is unrecorded. The Confluence field-name page write also needs the user's approval, because it is an external write.

## 3. Correct and incorrect wording pairs

All sentences are SIMULATION. The form is the invented "Policy Rider Notice" and the field is `riderNames`. Each pair says which rule it protects.

### 3.1 Approval and evidence

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 1 | "Approved for production after a local smoke." | "Local smoke on one document passed. Local, not production approval." | No approval claims |
| 2 | "Validated: all fields are fine." | "List marker present on 20 of 20 documents of a SIMULATION set; exact match 17 of 20 before and after." | Say what was compared, with counts |
| 3 | "Fixed in UAT." (before our own retest) | "Deployed to UAT; our own UAT retest job is pending." | Each environment has its own state |
| 4 | "Verified on DEV." (only the code is deployed) | "Code is on DEV; the config is not yet pushed, so the list shape is not live." | A real-job verification needs both code and config |
| 5 | "No regression." | "Local, not production approval: no exact-match regression on the release set; a few confidence labels changed the same way in every repeat; cause not established." | Say what is not proven |
| 6 | "Production ready." | "Not approved for production. Open items: merge, UAT promotion, consumer notice." | No approval claims |

### 3.2 Blame and responsibility

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 7 | "BU is wrong; our output is correct." | "After comparing with the stored original, the service returned what the document shows. Please confirm the expectation." | Works as designed, no blame |
| 8 | "BU should have asked for a list." | "The consumer needs a list; the previous output was text. We changed the shape for new jobs." | Facts, not fault |
| 9 | "The model is at fault; we changed nothing." | "We reran the document 5 of 5 times with the same result. Model-side evidence is not complete." | No responsibility claim without a complete proof matrix |
| 10 | "It is not our change." (with part of the matrix missing) | "Controlled inputs we checked are identical; the remaining rows are not checked, so the cause is not identified." | Parity wording needs a complete matrix |
| 11 | "Same file, you tested wrong." | "The input hash differs from the stored original; please send the original file unchanged." | Compare hashes, do not accuse |

### 3.3 Revert, stored jobs and type

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 12 | "Rollback: remove the key and all jobs return text." | "Rollback: new jobs return text; jobs stored while the key was on keep their list." | The marker is stored with the job |
| 13 | "The field is now a list." (no date, no scope) | "`riderNames` is a list of strings for new jobs on DEV from <date>; UAT and PROD follow." | Dates per environment |
| 14 | "Empty value now returns `[]`." (no record) | "Empty value `[]`, recorded by the owner as a decision." | A silent decision is not a decision |
| 15 | "Separator splitting is exact." | "Items are split on common separators; an item that itself contains one is split. Known limit." | Name the failure class |
| 16 | "No consumer is affected." | "No consumer breakage was measured; the repository has no consumer list." | No invented numbers |
| 17 | "Consumers were notified." (by an assumed process) | "The owner sends the consumer notice after the change is live and verified; the draft is ready." | There is no automatic notice |

### 3.4 Status and process

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 18 | "Moved to Dev Done." (no UAT retest of our own) | "UAT retest not yet done; status stays at its current step." | Status gate |
| 19 | "Moved to Dev Test and Dev Done." | "Proposing `Dev Test` now; `Dev Done` after our UAT retest, each with its own confirmation." | One step at a time |
| 20 | "Closing; BU confirmed." (no PM message) | "Our UAT job is recorded; the PM handles BU's re-test and closes the ticket." | The BU retest is not part of the workflow |
| 21 | (silently deleting a wrong comment) | "Correction: the earlier comment said <X>; that was wrong because <Y>; the corrected content follows." | Correct with a new comment |
| 22 | "We will send BU the message today." (by the agent) | "Draft saved; the user sends it only for an official escalation." | Drafts are never sent by the agent |

### 3.5 Values and identifiers

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 23 | "The name returned was <the value>." in a PM comment | "`riderNames` returned the items BU gave; no values written here." | No values outside the one exception |
| 24 | A screenshot with values pasted into chat | A field name and a count | Never publish values |
| 25 | A job id or ticket id in a tracked document | A placeholder: `<job reference>` | Ids stay out of tracked docs |

## 4. Sentence tests (series guidance)

| Test | Question | Fail example |
|---|---|---|
| Evidence | Which counted evidence backs this sentence? | "It works." |
| Scope | Which environment and which jobs? | "It is fixed." |
| Reserved words | Does it use "approved", "validated", "production ready", "wrong" about BU? | Rows 1, 2, 6, 7 |
| Not proven | Does it say what is not proven? | Row 5 |
| Reader | Would the reader find a value, an id or a link? | Rows 23 to 25 |
| Reversibility | Does it say what a revert does for stored jobs? | Row 12 |

## 5. Jira status gates

Rules from the agent file, section "Jira status for DEV and UAT". Jira enforces a fixed sequence that cannot be skipped: `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`. Move one step at a time, each with the user's confirmation. Read the current status and check the available transitions before proposing. Never use `To Do`, `Done`, `Cancel` or another transition for this workflow, and never go backwards without an explicit instruction. Only the status is changed, no labels.

| Situation | Checklist step | Jira status |
|---|---|---|
| Work on the ticket starts | `p0_jira` done | `In Progress` (ask first) |
| Code and config both deployed to DEV, read-back diff clean | `p4_dev` done | no change |
| A real job verified on DEV | `p4_dev_test` done | no change |
| The Jira comment is posted | `p5_jira` done (with the two above) | `Dev Test` (ask first) |
| We retested the ticket ourselves in UAT with a real job and Phase 8 is reached | `p7_uat_test` and `p8_dev_done` done | `Dev Done` (ask first) |
| Only code or only config deployed, or a test failed | the step is not done | no change; say what is missing |

`Dev Test` only when the ticket is already `In Progress`; `Dev Done` only when it is already `Dev Test`, and never for DEV alone. The agent file notes that the transition named `Dev Testing` leads to the status `Dev Test`; use the status name in messages.

```mermaid
flowchart LR
  R["REQUIREMENT DONE"] -->|"work starts; ask first"| P["In Progress"]
  P -->|"DEV verified with a real job and comment posted; ask first"| T["Dev Test"]
  T -->|"our own UAT retest done; ask first"| D["Dev Done"]
  D --> N["PM handles BU and closes the ticket"]
```

A message may state a status only after the matching row is true. Say DEV, UAT and PROD separately.

## 6. The single audit-evidence exception

The shared rules say to ask before a Jira comment and never to publish values in Jira. The agent file and the case templates document one exception, approved by the user: BU can only view Jira, so after our own UAT retest the UAT response is shown in the ticket comment as proof. No draft review is requested for this comment; the decision is recorded once per ticket.

| Point | Statement |
|---|---|
| Where | Only in that Jira comment |
| Where never | Git, knowledge notes, docs, chat summaries, the PM comment, any other message |
| Whose job | Our own UAT retest job, not BU's original job |
| Which fields | Only the fields BU reported; with their confidence and validator values; nothing else |
| Approval | Recorded once per ticket as the decision `bu_audit_sensitive_in_jira` |
| Where it is documented | In the agent file and the templates, not in the shared rules |
| For a shape change | The table is built from the result endpoint, not from the stored record (Case EO) |

State the exception whenever you cite it; never present it as a general licence. Nothing on this page, in the templates of [[Appendix A: Templates]] or in any other message may carry values.

## 7. What never goes into any message

| Never | Instead |
|---|---|
| Document values, patient or customer data | Field names, counts, hashes |
| Tokens, credentials, secrets | Nothing |
| Job ids, account ids, host names in tracked docs or agent files | A placeholder |
| A claim of approval from local, DEV-only or one-document evidence | "Local, not production approval" |
| Blame on BU, the model or a person | What was compared and what the result was |
| A guess about cause | "Not identified", with the list of what was checked |

## 8. Language

The shared rules say: chat in the user's language; tickets, PRs, emails and docs in English.

## 9. What this page could not verify

- The wording pairs are series guidance; the repository has the rules and the templates, not these sentences.
- No automatic check reads a message for the reserved words.
- Whether the Jira project allows more transitions than the four-step sequence was not verified; the agent says to check the available transitions first.

---

Related: [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix A: Templates]] | [[Appendix D: Decision Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Decision Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]
<<<PAGE 15 END>>>

<<<PAGE 16 START>>>
Notion title: Appendix F: Workshop Exercise Answer Key

# Appendix F: Workshop Exercise Answer Key

Navigation: Previous: [[Appendix E: Wording and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: this appendix answers the six exercises on [[9. Workshop: Paper Exercises]]. All data (form, field, counts, days, messages) is invented and labelled SIMULATION or ILLUSTRATIVE; none of it comes from a real ticket, document or message. Model answers are one defensible answer, not the only one; where two answers are defensible the key says so. Repository rules are marked "rule"; series advice is marked "guidance". Keep this appendix away from participants until they have written their own answer. Do not copy the model texts into a real ticket: write yours from your own evidence.

---

## How to use the key

| Step | Action |
|---|---|
| 1 | Participants write first. Compare with the model answer and the marking points |
| 2 | Ask for a reason before showing the answer; the reasoning is the exercise |
| 3 | Where the key lists two answers, accept either with a reason that names the blast radius or the owner |
| 4 | Mark an answer wrong if it breaks a rule: a value in a message, an approval claim, a decision recorded under the wrong decider |

## Exercise 1: choose among design options

### Blast-radius table (model)

| Option | Shared code touched | Forms affected | Confidence step | Revert | Stored jobs |
|---|---|---|---|---|---|
| A. Key on the form, shape at the result endpoint | None new: the shaping code exists and is off without the key | Only this form | Unchanged: the pipeline keeps text | Remove the key: new jobs return text; jobs stored while the key was on keep a list | The 12 stored jobs keep text (no marker) |
| B. List type inside the pipeline | Shared schema, split step, confidence | All 3 other forms are exposed | Must learn lists; `str` of a list is not the text a validator returns | Code revert and redeploy | Stored jobs would hold lists |
| C. Normalise text in the profile | None | This form | Unchanged | Profile rollback | Text |
| D. Second field next to the old one | Schema, profile and router: new code | This form | A new field needs its own confidence | Remove the new field | Old field remains |
| E. Do nothing | None | None | None | Not applicable | Not applicable |

### Model answer

1. **Chosen: A**, with the PROD date set by the owner after the consumer conflict is resolved (see below). Reasons: it gives team 1 the array; it touches no shared code (the owner's constraint); confidence keeps comparing text, so exact-match and the confidence labels are not changed by design; the other three forms are not affected unless they add the key; the revert is one key for new jobs.
2. **Rejected: B** (shared code and confidence change; breaks the owner's constraint). **C** does not deliver an array. **D** is the only option that serves both consumers at once, but it needs new code and a second confidence column; hold it unless team 2 cannot move at all. **E** is legitimate and the cheapest, but the cost moves to team 1.
3. **The conflict.** Team 1 wants the list in 3 weeks; team 2 can move in 6 weeks. Option A changes the type in place, so a PROD date before team 2 moves breaks team 2 for the gap. This is a `type_change` decision for the owner, not an engineering default. Two defensible answers (series guidance):
   - A with the PROD date after team 2's move date, and team 1 splitting on its side meanwhile (E as a bridge);
   - D if the owner cannot delay team 1 and team 2 cannot move.
4. **The comma.** In 4 of the 30 populated documents a name contains a comma; the splitter would cut those names into more elements (class of failure, page 5). On this sample that is up to 4 of 30 documents (ILLUSTRATIVE; the sample is small). The splitter's separator set is shared code, so changing it would need approval (the agent stops and asks when a fix needs shared pipeline code, per the agent's stop-and-ask list). State the limit in the comment and in the notice. If the owner finds 4 of 30 unacceptable, E or a code change to the splitter are the choices; do not claim the split is exact.

### Decisions to record (model)

| Key | Choice | Decider | Reasoning |
|---|---|---|---|
| `empty_value` | `[]` | `user` | Team 1 iterates over the field; the helper already maps none, blank and an empty list to `[]` (rule: read in the service code) |
| `type_change` | In place, with a dated notice, PROD date not before team 2's move | `user` | Consumer-facing; team 2 is strict-typed |
| `stored_jobs` | Keep the stored shape; no migration | `user` | The router follows the marker stored with each job |
| `transition_field` | No, unless the owner picks D | `user` | Not an existing feature; costs code and a confidence column |

Recording form (rule: the options come from the argument parser): `case.py decide <TICKET> stored_jobs --question "..." --choice "keep stored shape, no migration" --decided-by user`. Deciders are `user` only when the user answered; if the owner is unavailable the rows become `default` and open items (Exercise 6).

### Evidence before the pull request (guidance)

| Evidence | Why |
|---|---|
| Shape probe on the base checkout and on the candidate with the same stored outputs | Proves the router's shape; a local pipeline run cannot (Case EV) |
| Compare tool on the run folders | Counts and exact match; note that the tool is tied to one form's folder and defaults to one field, so for this invented form it would have to be adapted first (Appendix C) |
| Staged A/B on the release set: 1 baseline and 1 candidate first, 3 and 3 only if the first pass improves | Rule in the agent text for the contract track; shows exact match unchanged |
| Confidence labels per document, side by side | The confidence step is not touched, but a flip would have to be reported (Case ES) |
| Existing unit tests for the helper and the executor marker, plus a real DEV job read through the result endpoint | A shape claim is proven on the real route |
| A list of readers: both consumer teams, the scorer, the audit table | Case AQ and Case EO are the two cases where a reader was missed |

### What to tell team 2 (model)

"The field `riderNames` becomes a list of strings on `<date>` in PROD; before that, DEV and UAT show it from `<date>` and `<date>`. Jobs stored before the change keep text, so handle both types; a name that contains a comma is split into two elements." (guidance; the notice sender is the owner; page 7.)

### Marking points

| Point | Check |
|---|---|
| Names option A and gives a reason about blast radius, not preference | Yes or no |
| Spots the team 1 and team 2 date conflict and sends it to the owner | Yes or no |
| Names the comma limit | Yes or no |
| Four decisions with a decider each; none by a guess | Yes or no |
| Evidence list includes the shape probe, not only a local run | Yes or no |

## Exercise 2: write a Jira comment from evidence

### Model answer (SIMULATION; no values, placeholder job id)

> ## Implementation update
> The `riderNames` list shape is verified on DEV with a real job. UAT: pending batched deploy. PROD: no change.
>
> ### Root cause
> Contract: the stored value equals the document; the API returned text where consumers need a list. Not an accuracy defect.
>
> ### Fix
> `riderNames` is added to the form's list key; the code is off by default. PR: draft.
>
> ### Evidence
> Local A/B, 3 repeats each (staged: 1 and 1 first, 3 and 3 only after an audited improvement), through the shape probe: list marker on 30 of 30 populated documents (baseline 0 of 30). Exact match 17 of 20 scored documents in both arms, within repeat noise. Two confidence cells moved from HIGH to LOW in every candidate repeat; the cause is not established and is an open item. In 4 of 30 documents a name with a comma was split into two elements (known limit of the splitter). Local, not production approval.
>
> ### DEV status
> Verified: a real job read through the result endpoint returned a list (`<dev job id>`). UAT: not deployed. PROD: no change.
>
> ### Validation
> Shape probe on the base and the candidate checkout, 3 repeats each (staged: 1 and 1 first, then 3 and 3 only after an audited improvement); one real DEV job through the result endpoint. Removing the key returns text for new jobs only; jobs stored while it was on keep a list; jobs stored before the change keep text.
>
> ### Next steps
> Needs approval: merge; DynamoDB config push after the merge; field-names page row; UAT promotion; the consumer notice (sent by the owner). Needs an owner answer: the confidence flip and the comma limit.
>
> No status transition was made.

### Marking points

| Point | Why |
|---|---|
| Seven headings in the stated order and the final line | Rule: the template and the agent text |
| Separate state for DEV, UAT and PROD | "In UAT" is true only after the push and our own retest |
| "Local, not production approval" on the local evidence | Rule: a smoke or a local run is not approval |
| The flip and the comma split stated, not buried | "No accuracy regression" and "no confidence change" are two claims (Case ES) |
| No document values; a placeholder for the job id | Rule: never publish values; this comment has no need for the exception |
| The revert sentence covers new and stored jobs | Case EQ |
| Next steps lists approvals, not actions already done | The agent asks before merge, push and writes |

### Common errors

| Error | Fix |
|---|---|
| "No regression" with two flipped cells | Say what moved and that the cause is not established |
| "Deployed to UAT" | Say UAT is pending the batched deploy |
| Pasting the list that the probe returned | Counts only |
| Writing "Dev Done" or proposing it | Status moves are proposed separately; the comment ends "No status transition was made" |

## Exercise 3: spot unsafe wording

| Line | Class | Why it is unsafe | Safe replacement (SIMULATION) |
|---|---|---|---|
| 1 | Approval claim | A smoke on one document is not approval; no environment is named | "Local evidence, not production approval: list marker on 30 of 30 documents of the simulation set; DEV verification pending." |
| 2 | Blame | The expectation may be legitimate and unagreed; the comparison with the stored original is not stated | "The returned list equals what the stored original shows. Please confirm the expected format; until then this works as designed." (only after comparing with the original) |
| 3 | False revert | Jobs stored while the key was on keep a list | "Removing the key returns text for new jobs; jobs stored while it was on keep a list." |
| 4 | Unproven cause | "Not our change" needs a complete proof matrix with identical controlled inputs; no model-side evidence is given | "Between the two dates we compared build, profile, configs and input: `<result>`. Not proven: `<what remains>`." |
| 5 | Early status | `Dev Done` only after our own UAT retest and only from `Dev Test`; each step needs the user's confirmation | "UAT retest pending; Jira status unchanged." |
| 6 | Value leak | A PM comment never carries values; values are allowed only in the one audit comment under its own rules | "The BU document returns the items BU gave on UAT; our retest job is recorded in the case." |
| 7 | Overclaim | Two claims; the second is false for 2 cells | "Exact match is unchanged (17 of 20 in both arms); 2 confidence cells moved from HIGH to LOW in every repeat; cause not established." |
| 8 | Fine | States the label, the count and the set | Keep; check that the count is traceable |

Which line could carry a value? None of the eight. Values are allowed only in the UAT audit-evidence comment (rule: one documented, user-approved exception): our own retest job, only the fields BU reported, never in git, docs, chat summaries or the PM comment.

### Marking points

| Point | Check |
|---|---|
| Lines 1, 2, 3, 4, 5, 6, 7 marked unsafe, line 8 marked fine | Yes or no |
| Each class named (approval claim, blame, false revert, unproven cause, early status, value leak, overclaim) | Yes or no |
| Rewrites contain a number or an environment, not an adjective | Yes or no |
| States the single value exception correctly | Yes or no |

Wording lines 1, 5 and 6 are about the order of work as much as words: the safe sentence is only available after the evidence step.

## Exercise 4: plan a consumer notice

### Order and owners (model)

| Order | Step | Who | Why here |
|---|---|---|---|
| 1 | F Draft the notice with placeholders | Agent drafts; the owner edits | Costs nothing; the draft can start once the decisions are recorded |
| 2 | C Verify DEV with a real job (day 1) | Engineer | Evidence before any claim |
| 3 | B Update the field-names page row | Engineer drafts the row, user approves, page tools write | The checklist step follows the DEV verification; see the note below |
| 4 | D Our own UAT retest (day 8) | Engineer | A promise about UAT needs our job |
| 5 | A Send the notice | The owner | After the change is live and verified in an environment, and before the PROD date (Case ET) |
| 6 | E PROD push (day 22) | Engineer, after approval | Not before the notice |

Note on B (guidance): the agent's checklist places the field-names page after the DEV verification, which is before UAT and PROD. The row convention only carries a date-and-ticket tag. If the row is written at once, state the environment dates in it, or consumers will read it as live everywhere. Writing it on the PROD date is the other option; the owner decides.

Note on A: sending after the UAT retest on day 8 leaves 14 days before PROD day 22 (ILLUSTRATIVE). If a consumer cannot move by day 22 the answer is not to send a notice earlier: it is to go back to the owner for the `type_change` date.

### Notice (model, SIMULATION)

| Item | Entry |
|---|---|
| Field | `riderNames` on the form "Policy Rider Notice" |
| Old and new type | Text (one name per line), then list of strings |
| Empty value | `[]` |
| Separator rule and limit | Items are split on line breaks, commas, semicolons and similar marks; a name that contains one is split into two elements |
| Effective date | DEV `<date>`, UAT `<date>`, PROD `<date>` |
| Stored jobs | Jobs stored before the change keep text; jobs stored after it return a list |
| How to cope | Check the type of the value and handle text and list during the transition |
| Contact | `<name>` |

Sentence on stored jobs: "Jobs stored before `<date>` keep returning text; read the type of each value." Sentence on the limit: "A name that contains a comma, semicolon or similar mark is split into more than one element; the split is a heuristic and not exact."

### What the notice must not contain

| Never | Reason |
|---|---|
| Document values or sample names from real documents | Rule |
| Job ids, ticket ids, comment or page ids, hostnames, account ids | Rule; privacy |
| "Approved", "production ready" | Approval claims |
| A date that is not confirmed | Use `<date>` until the deploy is approved |
| Blame of a consumer team | Calm and factual |

The agent only drafts; the owner sends. No tool in the repository sends a consumer notice or lists consumers (none found at the time of writing).

### Marking points

| Point | Check |
|---|---|
| Notice is sent by the owner, after evidence, before PROD | Yes or no |
| Stored jobs and the comma limit both appear | Yes or no |
| Page row and notice are separate steps | Yes or no |
| No values and no ids | Yes or no |

## Exercise 5: handle a BU rejection

### Step 1: what to check first

| Check | What each answer changes |
|---|---|
| When did BU's job complete compared with the UAT config push? | Day -2 against push on day 0: the marker is stored with the job, so a job completed before the key existed keeps text. This explains "still text" without any regression |
| The S3 original of BU's job: hash against ours | `h2` against `h1`: not the same file, so our day 0 job and BU's job are not like for like. The golden source is the stored original, not a screenshot |
| The build and configs at the time of BU's job | Unknown: record that it is unknown; do not fill it by assumption |

### Step 2: verdicts (reduced matrix)

| Dimension | Verdict |
|---|---|
| Code build | Same today; at completion time unknown, so not proven identical |
| Bundled profile and feature configs | Same today; at completion time unknown |
| Input hash | Differs: not like for like |
| Job completed before the key was pushed | Differs: the reason BU sees text |
| Repeats of our document today | 5 of 5 list: the current UAT shape works for our document |

Conclusion you can draw: the current UAT build and config return a list for new jobs on our document; BU's job predates the change and keeps its stored shape (rule: read from the router and the stored marker). Conclusion you cannot draw: anything about BU's document on today's build until we run the stored original now with a new job; and "it is not our change", which needs a complete matrix with identical controlled inputs (Case AO). This is not a pass-then-fail with identical inputs, so the full parity procedure is not the first tool.

### Step 3: the third name

Compare the S3 original first. If the form shows three names and the service returns two, the value is wrong: that is an accuracy case, not this contract change. If the form shows two, the third name is a new expectation: ask one specific question in Jira (names expected, which document, no values) and keep the later steps open. Who owns the value: BU states it in the ticket, which would make the status `bu_confirmed`; the owner (the user) may state it, which would be `owner_confirmed` and reported as owner-confirmed; until then `pending_bu`. The agent never fills the expected value from system output.

### Step 4: reply outline (SIMULATION)

1. "Your job from day -2 was stored before the list shape went live in UAT on day 0, so it still returns text. New jobs return a list; our own UAT retest job on day 0 did."
2. "Please send the file name again, or tell us which job to rerun; we will rerun the stored original on today's build and report what we see."
3. "For the third name: which names do you expect for this document? Please write them in the ticket; we do not write them here."

| Message | Who sends it |
|---|---|
| Jira comment (variant: waiting for BU, one question) | Agent posts after the user approves |
| BU message (seven lines, placeholders) | Draft only; the user sends it for an official escalation |
| Manager email (six lines) | Draft only; the user sends it |
| `responsibility_conclusion` decision | Only for a parity case; not recorded here |

### If the hashes were equal

If BU's document hash equalled ours and BU's job had completed after the push yet still returned text, the stored-job explanation would not apply. Then compare the build and the config of that job (UAT release state, API and worker builds, feature configs), repeat on UAT and on a pinned local run, and use the parity matrix. A verdict follows the matrix; the wording stays factual and says what is not proven (Case F is the shape-change case; Case AO the unresolved parity case).

### Marking points

| Point | Check |
|---|---|
| Checks the job's completion time against the push | Yes or no |
| Treats the hash difference as "not like for like" | Yes or no |
| Refuses "not our change" without a complete matrix | Yes or no |
| Separates the third-name question: original first, then owner of the expected value | Yes or no |
| Reply has no blame, no value, no promise beyond evidence | Yes or no |

## Exercise 6: decide defaults for the four keys

| Key | Choice | `--decided-by` | Open item? | Reasoning |
|---|---|---|---|---|
| `empty_value` | `[]` | `default` | Yes | Owner not reachable; team 1 iterates; the helper returns `[]` for none and blank |
| `type_change` | In place, with a notice | `user` | No | The owner answered; a default would misrecord who decided |
| `stored_jobs` | Keep the stored shape; no migration | `default` | Yes | No migration tool exists; the router follows the stored marker |
| `transition_field` | No | `default` | Yes (weak) | Nobody decided; BU's text states the expected output, not a decision about a second field |

Recording form for one row (SIMULATION):

```text
python ocr_eval_projects/scripts/bugfix/case.py decide <TICKET> empty_value --question "Empty value for riderNames: null or []?" --choice "[]" --decided-by default
```

Reasoning on the traps:
- `type_change` must be `user`: the user answered. Recording an answer as `default` hides who decided.
- `transition_field` must not be `bu`: BU did not decide about a second field. Note BU's text in the handoff and keep the key `default`.
- An unreachable owner is not a reason to guess: rule: take the safer default, record it as a default and list it as an open item. The first reply of the session is where the questions go; the plan review is where the open items are counted.
- Do not use `owner` unless your team has agreed what it means: the code accepts it and does not say how it differs from `user`.

What the validator would catch if you skipped all four: only if `p1_decisions` is marked `done` with an empty list on the contract track (`FAIL`). If you marked nothing, or recorded one of the four, `validate` prints `PASS`. The count of four keys is a human check (rule: read in `case_workflow.py`).

### Marking points

| Point | Check |
|---|---|
| Three defaults, one `user`; open items listed | Yes or no |
| No row recorded as `bu` | Yes or no |
| Knows the validator's single check | Yes or no |

## Debrief questions

| Question | Where it leads |
|---|---|
| Which choice in Exercise 1 would you want written in the ticket before the code? | Pages 4 and 6 |
| Which sentence in Exercise 3 would you most likely have written yourself? | Appendix E |
| What would change in Exercise 5 if the ticket were three weeks old? | Stored jobs, parity T0 record |
| What is the cheapest control that would have prevented most of these? | Page 10 |

---

Related: [[9. Workshop: Paper Exercises]] | [[Appendix C: Command Reference]] | [[Appendix D: Decision Catalogue]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[Appendix E: Wording and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
<<<PAGE 16 END>>>

<<<PAGE 17 START>>>
Notion title: Appendix G: Common Mistakes

# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe on a contract change or on the messages around it. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket ids, job ids or values), from the BU Bugfix agent, the shared rules and the case templates, from reading the service code that shapes the result (page 5) and from the workshop (page 9). A row that rests on a statement we could not verify says so. Case letters refer to [[8. Case Studies: Contract and Communication Cases]]; sample sentences are SIMULATION. Never add document values, ticket ids, job ids, comment or page ids, account ids, host names or person names when you use these rows in a ticket or a message.

---

## Choosing the track

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Starting from "the field is not recognised" and tuning the prompt | The stored value may be right and only the shape wrong (Case F) | Compare the stored value with the original first; then choose the track |
| Comparing with the screenshot BU attached | The screenshot may be cropped or edited | Use the stored original, recorded by name, size and hash |
| Calling a different convention a contract defect | Nobody agreed the convention; it is a requirement | "Works as designed"; ask BU to confirm the expectation |
| Treating a LOW label on a right value as a shape problem | Relaxing the match risks a wrong value labelled HIGH | Known validator limit; not a contract change |
| Calling a regression a shape change when it passed before | It may be a parity question | Run the parity proof; do not guess |
| Treating a new-field request as a bug | It is a requirement change decided by the owner (Case P) | Record it as a contract request with a decision |
| Skipping the track because "it is only config" | The contract checklist differs: options, decisions, field-name page, UAT through the API | Set the track with `case.py update <TICKET> --track contract` |
| Asking BU several vague questions | The answer cannot be recorded | One specific question; the later steps stay open |

## Design

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Coding before writing options | The expensive design looks complete in a unit test (Case EN) | Write 2 or 3 options with blast radius first; record them in the handoff |
| Putting list types inside the pipeline | The confidence step compares text, and shared code touches every form | Prefer boundary shaping behind a per-form key |
| Forgetting "do nothing" and "second field" as options | The owner sees only your preferred option | List them; say who must change what |
| Not naming who else reads the field | The scorer, the local lane and the audit comment are readers too (Cases AQ, EV, EO) | Add a "readers of the field" row to the options sheet |
| Deleting the rejected option from the notes | The reason is lost; it comes back later | Keep it with the reason |
| Assuming one type change fits every field | A field that carries two facts needs a second field (Case ER) | Ask: does one field carry two facts? |
| Assuming the heuristic is exact | An item that contains a separator is split (Case EP) | State the failure class to the consumer |
| Reusing the splitter for a field whose items contain commas by design | Every item is cut | Choose another design for that field; ask the owner |

## Decisions

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Deciding `null` or `[]` inside a review comment | Nobody outside the review knows it was a choice | Ask the owner and record `empty_value` |
| Not asking `stored_jobs` | The owner learns later that stored jobs keep their shape (Case EQ) | Ask it with a recommendation |
| Recording a default as `user` | The record claims an answer nobody gave | Use `default` and list the open item |
| Using `owner` without agreeing what it means | The code does not define how it differs from `user` | Use `user`, or agree the meaning in the team |
| Believing `case.py validate` checks the four keys | It checks only a non-empty list on the contract track | Count the four keys in the plan review |
| Recording the same key twice and expecting history | The later record replaces the earlier one | Put the reason in the handoff |
| Putting values or real ids into a decision record | The record becomes a leak | Choice only: no data |
| Filling an expected value from pipeline output | The ground truth becomes circular | State the level (BU-confirmed, owner-confirmed, pending); never fill from output |
| Spelling the keys differently per ticket | A reader cannot find them | Keep key names stable per form |

## Mechanics and stored jobs

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "remove the key to revert" as a full rollback | Jobs stored while the key was on keep a list (Case EQ) | "New jobs return text; stored jobs keep their stored shape" |
| Proving the shape with a local pipeline run | The shaping lives in the router, which the local lane does not use (Case EV) | Use the shape probe against the real result endpoint |
| Building the audit table from the stored record | The stored record is in pipeline format and shows text (Cases EO, BM) | Read the result endpoint |
| Treating the compare tool as a general contract diff | It is tied to one form's folder and one default field | Use it as a smoke check and read its limits |
| Trusting its "list matches raw text split" column | It splits on line breaks only; the service splits on more marks | Read the service's separator rule; do not use the column as proof |
| Changing one copy of the separator expression | The scorer's copy then disagrees (Case AQ) | Treat a change to one as a change to both; no equality test was found at the time of writing |
| Expecting the schema to pin the type | The value fields are typed as any value, so there is no machine-readable contract | Tell consumers through the field-name page and the notice |
| Switching the key on before the decisions exist | The change is live with unanswered questions | Record the four decisions first |
| Putting code and config in one pull request | The code is no longer off by default | Two commits: code with tests (off), then the config that switches it on |

## Messages and wording

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| "Approved" or "validated" after a local run | A smoke, one document or a local run is not approval | "Local, not production approval" |
| "BU is wrong" | The expectation may be legitimate and unagreed | "After comparing with the stored original, the service returned what the document shows. Please confirm the expectation." |
| "Fixed in UAT" before our own retest | The status is a promise | Say what is deployed and what is pending |
| One sentence for DEV, UAT and PROD | The reader assumes the best state | Give each environment its own state |
| "No regression" with no counts | Cannot be checked | Numbers, set and "not proven" line (Case ES) |
| Leaving out what is not proven | The reader fills the gap with hope | Add the not-proven line |
| Putting values in the PM comment or the BU message | Values outside the one exception leak | Field names and counts only |
| Treating the audit-evidence exception as a general licence | It is one documented, user-approved place | Cite it as a single exception; only in that Jira comment |
| Deleting a wrong comment | History is lost | Post a correction as a new comment |

## Jira status and approvals

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Moving the status after the DEV trace only | `Dev Done` needs our own UAT retest | Check the gate table in [[Appendix E: Wording and Approval Rules]] |
| Jumping two statuses in one step | Jira enforces a fixed sequence | One step at a time, each with its own confirmation |
| Using `Done`, `To Do` or `Cancel` | The workflow forbids them | Use the four-step sequence only |
| Posting the comment without approval | A Jira comment is an ask-before action | Draft first; post after confirmation |
| Waiting for the batched UAT deploy before updating Jira | The update is due when DEV is verified | Post when verified on DEV and write "UAT: pending batched deploy" |
| The agent sends the BU message or manager email | They are drafts only | Save drafts; the user sends them for an official escalation |
| Expecting BU to retest for us | The BU retest is not part of the workflow | We retest in UAT with our own job; the PM handles BU |

## Documentation page and consumer notice

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Not updating the field-name page | Consumers learn the new type from the first failing call | Update the affected rows as HTML after approval |
| Writing the page as Markdown | The page holds macros; a Markdown replacement is refused | HTML only |
| Skipping the refetch and compare | You cannot show that only those rows changed | Refetch and keep the diff and the previous version number |
| Sending the notice before the evidence | The notice may say something that turns out false | The owner sends it after the change is live and verified (Case ET) |
| A notice with no stored-job line | Consumers do not know the transition has two shapes | Say what jobs stored before and during the switch return |
| A notice with no dates per environment | Consumers cannot plan | Dates for DEV, UAT and PROD |
| Assuming consumers are notified automatically | No automatic notice was found at the time of writing | A person sends it |

## Evidence and privacy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Saving scratch files in the case's data folder | The data folder holds only the original and the one-row ground truth | Use a scratch folder under `/tmp` and keep values out of tracked files |
| Copying a real message into a series page | Real text carries ids and values | Invent a SIMULATION message |
| Quoting a number with no source | Nobody can check it | Mark ILLUSTRATIVE or omit |
| Claiming how many consumers a type change breaks | Nothing measures it | Say "not measured" |
| Claiming "not our change" with an incomplete proof matrix | The claim cannot be defended (Case AO) | Write "not identified" and list what was checked |
| Treating a note as proof when it disagrees with the code | The code wins (Case AT) | Read the code and report the stale note |

---

Related: [[1. Why Right Values Still Get Rejected]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix D: Decision Catalogue]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]
<<<PAGE 17 END>>>

<<<PAGE 18 START>>>
Notion title: Appendix H: Source Map and Where to Look in the Repository

# Appendix H: Source Map and Where to Look in the Repository

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this appendix says where each fact of this package lives in the workspace, who owns that place, and whether the file is tracked in git or only on a local disk. Paths were checked at the time of writing; the repository wins when a path or a fact has moved. Read a file before you quote it. Never copy a document value, a ticket id, a job id, a comment or page id, a site name, a host name or an account id from the local folders into a page; this appendix names folders, not their contents. The service repository is independent: its paths are relative to `OCR_AWS/vision-document-ocr-service`, written as `SVC:` below.

---

## Legend

| Mark | Meaning |
|---|---|
| Tracked | In the workspace git repository (one branch, no remote unless the user adds one) |
| Template tracked, content local | The folder's contents are git-ignored; a README or `_templates/` folder is tracked |
| Local | Git-ignored, no history, not backed up by git; do not delete |
| Service repo | An independent repository with its own remote; change only on a fix or feature branch with the user's approval; not part of the workspace git |
| Docs only | Generated or written outside the repository (this package lives in `notion/`, which is not tracked) |

Owners (from `.github/copilot-instructions.md`): the service repository owns deployed pipeline code and JSON config; `ocr_eval_mlflow` runs experiments and owns forms, policies and bundles; `ocr_eval_projects` registers projects and keeps the bug-fix tooling and the case templates; `ocr_eval_workbench` snapshots, compares and reports; the user owns every consumer-facing decision.

## Map by chapter

| Chapter | What to read | Path | Status | Owner |
|---|---|---|---|---|
| 1 Why right values still get rejected | Scenario library: contract change, output actually correct | `ocr_eval_projects/projects/vision_document_ocr/cases/_templates/scenarios/S02_contract_change.md`, `S16_output_actually_correct.md` | Template tracked | `ocr_eval_projects` |
| 1 | Symptom-to-scenario table | `docs/guide/tickets-and-cases.md` | Tracked | Workspace docs |
| 2 Core idea | The shared rules on decisions, values and approvals | `.github/copilot-instructions.md` | Tracked | Workspace |
| 2 | The docstring that states the design | `SVC: app/pipeline/response_shape.py` | Service repo | Service |
| 3 Choosing the track | Triage table and Phase 0 contract line | `.github/agents/bu-bugfix.agent.md` (Phase 0) | Tracked | Workspace |
| 3 | The three tracks and the classify step | `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (`TRACKS`, `PHASE_STEPS`) | Tracked | `ocr_eval_projects` |
| 3 | Neighbouring scenarios: waiting for BU, feature request, LOW confidence, reopened, parity | `.../cases/_templates/scenarios/S07`, `S12`, `S17`, `S18`, `S25` (file names start with that id) | Template tracked | `ocr_eval_projects` |
| 4 Design options | Phase 0 contract line (options, blast radius, boundary preference) | `.github/agents/bu-bugfix.agent.md` | Tracked | Workspace |
| 4 | Where the confidence step converts values to text | `SVC: app/pipeline/features/confidence.py` (search `str(`) | Service repo | Service |
| 4 | A rejected alternative and its reasons, per form | `ocr_eval_projects/projects/vision_document_ocr/knowledge/forms/<form>.md` | Local | `ocr_eval_projects` |
| 5 Mechanics | The key | `SVC: app/pipeline/resources/feature_configs/<country>#<form>/*#general_genai_extraction.json` (`response_list_fields`) | Service repo | Service |
| 5 | Executor collects the names into metadata | `SVC: app/pipeline/executor.py` | Service repo | Service |
| 5 | The marker in the result object | `SVC: app/pipeline/context.py` (`to_dict`) | Service repo | Service |
| 5 | The worker stores the result | `SVC: app/worker/tasks.py` | Service repo | Service |
| 5 | The router shapes the stored result | `SVC: app/routers/ocr.py` (`check_result`) | Service repo | Service |
| 5 | The helper and its separator expression | `SVC: app/pipeline/response_shape.py` | Service repo | Service |
| 5 | The response schema (value typed as any value) | `SVC: app/schemas/ocr.py` (`FieldDetail`) | Service repo | Service |
| 5 | The scorer's copy of the separators | `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/policies.py` | Tracked | `ocr_eval_mlflow` |
| 5 | Tests of the helper, the marker and the config | `SVC: tests/test_response_list_fields.py`, `tests/test_feature_config.py` | Service repo | Service |
| 5 and Appendix C | The shape probe | `ocr_eval_mlflow/scripts/run/api_result_shape_probe.py` | Tracked | `ocr_eval_mlflow` |
| 5 and Appendix C | The compare tool | `ocr_eval_projects/scripts/bugfix/list_contract_compare.py` | Tracked | `ocr_eval_projects` |
| 6 Decisions | Argument parser, deciders, replace-on-repeat | `ocr_eval_projects/scripts/bugfix/case.py`, `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (`DECIDERS`, `add_decision`) | Tracked | `ocr_eval_projects` |
| 6 | What `validate` checks on the contract track | `case_workflow.py` (`validate_workflow`) | Tracked | `ocr_eval_projects` |
| 6 | The four keys and the expected-value levels | `.../scenarios/S02_contract_change.md`, `.github/agents/bu-bugfix.agent.md` (Phases 1 and 6); `ocr_eval_projects/src/ocr_eval_projects/cases.py` (`EXPECTED_VALUE_STATUS`) | Template tracked | `ocr_eval_projects` |
| 6 | The first reply of a session and "Stop and ask when" | `.github/agents/bu-bugfix.agent.md` | Tracked | Workspace |
| 7 Message set | Jira comment template and variants | `.../cases/_templates/evidence/jira_comment_draft.md` | Template tracked | `ocr_eval_projects` |
| 7 | BU message and manager email drafts | `.../evidence/bu_message_and_manager_email_draft.md` | Template tracked | `ocr_eval_projects` |
| 7 | The audit-evidence exception | `.../evidence/jira_comment_uat_audit.md`; `.github/agents/bu-bugfix.agent.md` (Phase 9); `docs/local-data-map.md` (rule 1) | Tracked and template tracked | Workspace |
| 7 | Field-names page procedure | `.../evidence/confluence_page_update.md`; agent Phase 5; the `confluence` key of the project profile | Template tracked; the profile is local | `ocr_eval_projects` |
| 7 | Status flow and gates | agent Phase 4 and Phase 8; `case_workflow.py` (`JIRA_STATUS_SEQUENCE`, `jira_gate`) | Tracked | Workspace |
| 7 | Correcting a published comment | `.../scenarios/S19_correct_published_record.md` | Template tracked | `ocr_eval_projects` |
| 8 Case studies | Parity proof, wording and matrix | `.../scenarios/S25_uat_regression_parity_proof.md`; `.../evidence/parity_proof_report.md` | Template tracked | `ocr_eval_projects` |
| 8 | Form-level stories (attempts, gotchas) | `ocr_eval_projects/projects/vision_document_ocr/knowledge/` | Local | `ocr_eval_projects` |
| 9 and Appendix F | Nothing from the repository: the data is invented. Read page 5 and page 7 for the mechanics and structures used | this package | Docs only | You |
| 10 Minimum version | The checklist steps the six rules map to | `case_workflow.py` (`PHASE_STEPS`); `docs/guide/tickets-and-cases.md` | Tracked | `ocr_eval_projects` |

## Local-only places and what to do with them

| Place | What it holds | Rule |
|---|---|---|
| `ocr_eval_projects/projects/vision_document_ocr/cases/<TICKET>/` | The case record, handoff and evidence of one ticket | Local; not published; do not read or quote a real case in a series page |
| `.../knowledge/` | Lessons per project and form | Local; written after each ticket; a source of leads, not proof; verify against code |
| `.../bugfix_profile.json` | Site, page and job-environment settings, including the field-names page mapping | Local; its example file is tracked; never copy identifiers |
| `.../deployments/`, `.../releases/` | Releases and their evidence | Template tracked, content local |
| `~/ocr_runtime/<project_id>/` | Runtime data and run outputs, including probe output | Outside git and the synced folder; holds document values; never publish |
| `/tmp/<ticket>_scratch/` | Scratch scripts and value notes | Disposable; never the case folder |

Where each index lives: `docs/local-data-map.md` explains every git-ignored folder; `.github/workspace-map.json` is the source of truth for folders and owners (markdown can be stale).

## How to verify a claim in five minutes

| Claim to check | Open | Look for |
|---|---|---|
| Removing the key reverts new jobs only | `SVC: app/routers/ocr.py` | The set of list fields is built from the stored result (`responseListFields`), not from the config |
| Confidence compares text | `SVC: app/pipeline/features/confidence.py` | `str(` on the primary and the validator value before the comparison |
| The validator checks only an empty decision list | `case_workflow.py`, `validate_workflow` | The contract-track rule that fires only when `p1_decisions` is done and the list is empty |
| The four keys are free text | `.../scenarios/S02_contract_change.md` | "names are free text" |
| The compare tool is tied to one form | `list_contract_compare.py`, `analyse_run` | The hard-coded pipeline subfolder |
| The two separator expressions | `response_shape.py` and `policies.py` | The comment "same separators"; search the tests for an equality check (none found at the time of writing) |
| A Jira comment ends with a fixed line | `.../evidence/jira_comment_draft.md` | "No status transition was made" |
| The audit exception is documented in the agent only | Agent Phase 9 against `.github/copilot-instructions.md` | The shared rules list "Jira comment" under ask-before and say never publish values in Jira |
| Meaning of the "transition field" | The agent text | It is named, not defined; ask the owner |

## Known gaps in this map

- The shared rules and the agent text word the Jira audit exception differently; both are cited so the reader sees the tension.
- Paths inside the service repository can move with a refactor; search for the symbol names given above if a path fails.
- Real case folders and the worked-example handoff named in the agent file were not read for this package.

---

Related: [[Appendix C: Command Reference]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
<<<PAGE 18 END>>>

# FINAL REMINDER

- Create all 19 pages before writing content, so every link target exists.
- Convert every `[[Title]]` to a real page link (or `@Title` in Situation B). Zero literal `[[` or `]]` may remain.
- Mermaid blocks on pages 2, 3, 5, 6 and A5 must be set to the Mermaid language.
- Do not add, remove or reword content. Do not make anything public.
- Finish with the REPORTING section, honestly.

=== END OF PROMPT ===
