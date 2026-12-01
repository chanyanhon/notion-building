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
