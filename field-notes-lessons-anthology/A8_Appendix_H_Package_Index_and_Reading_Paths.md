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
