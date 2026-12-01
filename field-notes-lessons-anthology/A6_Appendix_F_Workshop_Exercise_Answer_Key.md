# Appendix F: Workshop Exercise Answer Key

Navigation: Previous: [[Appendix E: Decision Checklists]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: this page holds the answers, reasoning and pointers for the five paper exercises of [[9. Workshop: Decision Checklists in Practice]]. The data in the exercises is SIMULATION (invented); the lessons, case letters and package pages in the answers are real and are pointers into the other packages, written as plain text: Package "<Home title before the colon>", page "<exact page title>". If a pointer and a cited page disagree, the cited page wins. Do not read this page aloud before the pairs have written their own answers. Do not add real documents, values, ticket or job identifiers, or customer data when you adapt the exercises. Time estimates are ILLUSTRATIVE. Lesson ids L01 to L40 are the cards of chapters 3 to 7; case letters are defined in the case index of [[8. Cross-Package Themes, Tensions and Case Index]].

---

## How to use this key

- Read an exercise's answer only after every pair has written theirs. Then compare, and ask what each control would not catch.
- Several answers are acceptable. Each section says what a good answer must contain, which choices are acceptable, and which are common wrong turns.
- The layer in an answer (habit, template, script, hook, review) is the cheapest one that can enforce the control, as explained on [[2. Core Idea: A Lesson Is a Control You Can Adopt]]. A higher layer is not wrong if the failure justifies it; a lower one is wrong if it cannot enforce the rule.
- A pointer names a package and a page; open it to check the claim. Takeaway numbers refer to the "Key takeaways" list of that page.

## Exercise 1: Pick the controls for a symptom

| # | Main lesson | Second lesson | Cheapest layer | What the control does not catch |
|---|---|---|---|---|
| S1 | L35: a form needs both config stores and a real job | L36 (proof of a push is a diff and a job) | Template: a checklist line "both scripts run, both read back"; the habit of deploying code first and config second | A template cannot see whether the second store holds the right content; only a read-back and a real job do |
| S2 | L23: a pass on the reported document proves nothing about the rest | L19 (a hint on a shared prompt is wide in effect) | Script plus review: run the release set after the lever and list every document that got worse | Documents outside the release set |
| S3 | L30: a regression test that scores zero fields can never fail | L28 (a number needs an identity) | Script: the promotion step refuses a confirmed field the policy skips; check that scored cells equal confirmed cells | A case that scores a wrong field; the test must also show a miss on the old build |
| S4 | L37: a deployed version is not proof of what ran (the settings said new, the events said old) | L24 (measure the noise before you believe a difference) | Script: a read-only check of the served model from the call events after forcing cold starts; only a confirmed verdict makes an arm count | The check proves which model ran, not that it is better |
| S5 | L39: a latency number is meaningful only with its setup | L28 (the same idea for accuracy: a number carries its identity) | Template: write the contract (concurrency, retries, route, window, n) next to every latency figure | Whether the figure is representative of production: every latency in the repository is harness only |

Reasoning:
- **S1.** The profile loaded, so the profile store was right; the first real job failed on the other store. Package "Config and Release Governance", page "3. The Config Layers and What Each One Needs", takeaways 3 and 4, and page "8. Case Studies: Surprises We Met on the Way to Production" (Case AJ). A "ready" status before any job ran is the second failure: page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back", takeaway 4.
- **S2.** One document fixed, two worse: the lever is a hypothesis until every other document is the same or better. The two worse documents are named; they are either fixed or accepted by the owner in writing, as in Case AG. Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 1, and page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; Package "Config and Release Governance", page "1. Why Config Changes Hurt More Than Code Changes", takeaway 4 (Case B).
- **S3.** Zero scored fields means the case cannot fail (Case C). Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (the third case) and page "9. Minimum Version You Can Adopt Tomorrow", rule 7; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30.
- **S4.** Two facts matter. The new model name never appears in the events, so the arm did not run the new model (Case Q). And 0.84 against 0.85 lies inside the baseline range 0.83 to 0.86, so even a real run would show no difference: judge a difference against the spread and the worst baseline run. Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 2 (Case Q); Package "Model, Cost and Latency Playbook", page "4. How Reasoning Models Are Called: Effort, Budgets and Routing", takeaway 5, and page "5. Evaluating a Model Change", takeaways 3 and 4.
- **S5.** A 95th percentile on 5 documents is the maximum (nearest-rank), and a missing contract means "not comparable", never "equal". Package "Observability and Incident Triage", page "7. Latency and the Execution Contract", takeaways 2 to 5; Package "Model, Cost and Latency Playbook", page "7. Latency, Concurrency and the Execution Contract", takeaways 3 to 5.

A good answer has: a lesson id for each symptom, a layer that can really enforce the control, and one honest limit. Common wrong turns: naming "retest" for S2 (that is not a control), proposing a hook for S5 (a template is enough), and treating S4 as "the new model is no better".

## Exercise 2: Run a checklist on an invented change

Verdict: NO-GO. Nine rows are FAIL, one is UNKNOWN (R5). The checklist is Checklist 2 of Appendix E, "Before pushing config to a shared environment". The rows map to its checks as follows: R1 to check 1, R2 and R3 to check 2, R4 to check 3, R5 to check 4, R6 to check 5, R7 to check 6, R8 to check 7, R9 to checks 8 and 9, R10 to check 10. The source pages are in the package on config and release governance.

| Row | Verdict | Why | Pointer (Package "Config and Release Governance" unless named) |
|---|---|---|---|
| R1 Source | FAIL | The source is a clean checkout of the merged branch, never a feature branch (Case AK) | Page "2. Core Idea: Every Change Has a Source, a Gate and a Way Back", takeaway 3 |
| R2 Backup | FAIL | A backup immediately before the push and a second one after; the diff of the two is the proof | Page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back", takeaway 2 |
| R3 Diff | FAIL | The scripts write whole items, so a list of new keys hides a changed existing value; compare the two backups | Page "1. Why Config Changes Hurt More Than Code Changes", takeaway 3; page 6, takeaway 2 |
| R4 Way back | FAIL | Rollback is manual and was not rehearsed; whether a restore removes items the push created is unknown; plan the manual delete | Page "7. Rollback and Its Honest Limits", takeaways 1, 3 and 5 |
| R5 Environment | UNKNOWN | The environment is chosen by the login, not by the note; show which login is active | Page "4. The Three Environments and the Promotion Path", takeaway 1 |
| R6 Stores | FAIL | A form needs both the profile and the feature configuration (Case AJ) | Page "3. The Config Layers and What Each One Needs", takeaway 3 |
| R7 Order | FAIL | Deploy code first, then config | Page "3. The Config Layers and What Each One Needs", takeaway 4 |
| R8 Dry run and approval | FAIL | Dry run for one store only, and approval is verbal; show the dry run and its diff for both and keep a written approval | Page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back" |
| R9 Proof | FAIL | Printed success is not evidence; a real job on that environment is | Page 6, takeaway 4; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3 |
| R10 Who and where | FAIL | Production writes belong to the user; and an exported login in the shell is how a test suite once hit a real service (Case AN) | Page 2, takeaway 4; page 4, takeaway 4; page 10, takeaway 4 |

The three things to fix first are R1 (merge, then push from a clean checkout), R6 together with R7 (both stores, code first), and R10 (the user runs the push; unset the login in shells that run tests). The note then needs a fresh backup, a full diff and a real job as proof (L05, L35, L36, L06, L34, and L50 for the production write).

Questions the pair should have asked for R5: which login is active in this shell, and does it match PROD? A good answer says UNKNOWN for R5 instead of PASS or FAIL. A common wrong turn is to mark R8 PASS because "a dry run exists", or to mark R5 FAIL or PASS instead of UNKNOWN; another is to propose pushing the profile only to "reduce risk" (which recreates Case AJ).

## Exercise 3: Spot the violated lesson

| # | Main lesson | Second lesson | Control that would have stopped it | Case in the series with the same shape |
|---|---|---|---|---|
| I1 | L16: "not identified" is acceptable, an unproven cause is not | L13 (say only what the evidence proves); L23 | Template: a report line for the bucket and its evidence, with "unknown" allowed beside the list of checks; ban "flaky" and "model drift" without proof (review) | Case AO (a closed ticket failed again, cause not identified); Case BK |
| I2 | L33: the newest dataset version is a lookup, not a memory | L28 (a number needs an identity) | Script: list the version chain and run the newer-frozen check before a plan is accepted; record the dataset and version with its hash in the plan; search for the old name after each new frozen version | Case DP (pins named the older set for weeks); Cases BI and AP |
| I3 | L40: a committed key leaves a lesson, never a value | L02 (privacy is a property of the layout) | Habit and review: keys from environment variables, a tracked example file, the reviewer flags any key; a rotation checklist | Case BG (and Case BQ for a note that still held a credential) |
| I4 | L32: the harness input must equal the production input | L38 (collect the artifacts before any theory) | Habit first: compare the page-size line of the two traces; then fix the harness to send the original input | Case AU |

Reasoning:
- **I1.** One local run, no repeats and an unexamined earlier failure with identical inputs are exactly the situation in which "not identified" with the list of checks is the honest entry. Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", takeaway 5; Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory", takeaway 5; Package "Contract Changes and Stakeholder Communication", page "8. Case Studies: Contract and Communication Cases", takeaway 5.
- **I2.** The drop is a pin problem before it is a model problem. Package "Trustworthy Evaluation", page "3. The Data Layers"; Package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", Case DP; Package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 6 and 7.
- **I3.** "Only development" and "the file is small" are the excuses the lesson names. A scanner is not installed at the time of writing, so the control stays manual. Package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 3 (Case BG); page "7. Privacy by Layout", takeaways 1 and 3.
- **I4.** 1000 against 780 pixels is a different input, so the harness score does not transfer; two days of prompt rewording was the wrong lever. Package "Observability and Incident Triage", page "5. Reading a Trace: Timelines, Latency and Red Flags", takeaway 5 (the page-size line shows whether the input path matches production); page "8. Case Studies: Incidents and What the Evidence Showed" (Case AU).

What the teams did right, if anything: I1 ran a local reproduction; I2 noticed the drop on Monday; I4 had both traces. Credit a pair that says so. Common wrong turns: calling I2 a model regression, and calling I3 "a one-off".

## Exercise 4: Plan to adopt three lessons

The capacity is 3 hours per week for 4 weeks, so 12 hours (SIMULATION). One sample plan follows; it is not the only good one.

| Lesson | Control and layer | Owner role | Lives in | Effort (ILLUSTRATIVE) | Review | What it does not catch |
|---|---|---|---|---|---|---|
| L23: a pass on the reported document proves nothing about the rest | Template in the run plan and verdict (release set run after every lever; every document that got worse is listed), checked in review by a second engineer | Tech lead | The handoff template | 2 hours | End of week 4 | A regression on documents outside the release set |
| L28: a number needs an identity | Template in week 1 (identity line next to every figure); script in week 3 that refuses a comparison when the ground-truth hashes differ, because the rule was broken 3 times | QA lead | The run record, then one small script | 1 hour, then 4 hours | End of week 4 | Differences not captured in the identity (for example a config difference) |
| L05: three written answers before any push | Template: a one-page push note (which commit, what is there now, how to go back); the user runs production writes | DevOps | The release checklist | 1 hour | Monthly meeting | Whether the three answers are true |

Total about 8 hours of 12, which leaves a buffer. Lessons left out and why: L40 (a key found once) is the lowest count but the highest severity, so a 30-minute check that keys come from environment variables is a good fourth item if capacity allows; L16 (an unproven cause, 2 events) is a wording habit that can be labelled advice for now.

Why this plan fits the rules of the exercise:
- It starts at the cheapest layer and moves up only for the rule broken more than twice, as page 2 says, and it uses the one allowed script for the lesson with the second-highest count. The same advice is in the "what to add next" list of [[10. Minimum Version You Can Adopt Tomorrow]] (a script for the first rule broken twice).
- It names an owner, a place and a review date for every control, as the adoption steps on [[1. How to Use This Anthology]] require.
- It marks what is advice: the push note is a template with a human reviewer, so nothing enforces its truth.

Pointers: Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; Package "Trustworthy Evaluation", page "9. Minimum Version You Can Adopt Tomorrow", rule 1 and the list of what to automate first; Package "Config and Release Governance", page "10. Minimum Version You Can Adopt Tomorrow", takeaways 2 and 5; Package "Repository Architecture and Artifact Management", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3.

A good plan: (1) fits within 12 hours, (2) names three lessons tied to events of the log, (3) uses at most one script and only for a rule broken twice or more, (4) gives an owner, a location and a review date, (5) says what each control misses, (6) labels advice. Plans that pick three scripts, or pick lessons with no event in the log, miss the cheapest-layer principle. A plan that swaps L05 for L40 is acceptable if the severity argument is written down.

## Exercise 5: Resolve a tension between two packages

Answer: both pieces of advice apply, in a specific order, and they do not conflict once the symptom is read.

1. **Symptom.** The empty reads cluster on one layout variant: 11 of 18 on V2 and none on V1 and V3. That is the signature of a crop-edge problem, not a prompt problem (L20). Package "Extraction Pipeline Patterns", page "4. Regions, Crops and Resolution", takeaway 3.
2. **Cause.** The band top edge is at 0.50 but the table header row on V2 starts at 0.46, so the edge cuts the header on V2 only.
3. **Change.** Move that one edge just far enough above 0.46 to include the header with a small margin, for example to about 0.44. The new edge must also stay below 0.42 on the page (a value above 0.42), the end of the stamp on V3 (0.32 to 0.42), and below 0.40, the end of the title block on V1 (0.30 to 0.40). The safe range is 0.42 to 0.46. This is Advice B. The same move is also Advice A read narrowly: widen the band, but only where the variant needs it. Package "Extraction Pipeline Patterns", page "9. Live Demo: The Lever Simulator Demo Repo", takeaway 3 (SIMULATION in that demo); Package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 2.
4. **Why not widen generously.** A generous widening, for example up to 0.30, pulls the title block of V1 (0.30 to 0.40) and the stamp of V3 (0.32 to 0.42) into the band as distractors on layouts that were fine. Page 8, tension D3, says a uniform margin on every crop adds distractors.
5. **Check.** Render the band on every layout variant and check the empty-versus-wrong pattern on all of them, not only on V2. Package "Extraction Pipeline Patterns", page "4. Regions, Crops and Resolution", takeaway 5; Package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises" (Case Z).
6. **If no single edge fits all variants:** say so and ask the owner; a documented limit is an outcome (L17). Package "Extraction Pipeline Patterns", page "1. Why Tuning an Extractor Goes Wrong", takeaway 5.

A reconciling sentence that earns full credit: "When empty reads cluster on one layout variant, find the band edge that cuts the region on that variant, move that edge only as far as needed, then check every layout; do not add a uniform margin to every crop."

Common wrong turns: choosing Advice A as written (widen everything), rewording the hint because the page says "empty", and moving the edge on all three variants without checking V1 and V3. Related tensions (D1 for the stop rule, D2 for the two different "3" rules, D12 for the order of levers) are explained on page 8; use them as follow-up questions.

## Debrief questions for the facilitator

| Question | Why it matters |
|---|---|
| Which control would you not have found without a lesson card? | Shows what the cards add |
| Where did a lower layer have to be replaced by a higher one? | Page 2: move up when a rule is broken twice |
| Which answer was UNKNOWN, and what did you ask for? | An honest "unknown" with a list of checks is a result |
| What would you leave as advice? | Labelling what nothing enforces is part of the control register |
| Which lesson did two exercises share? | The same lesson recurs in different words |

## Where to go next

- Run the checklist for the next real change from [[Appendix E: Decision Checklists]] and write what it caught.
- Add the control row of your first lesson to the register in [[Appendix A: Templates]].
- Look up any lesson in [[Appendix D: Lesson Catalogue]] and any tool in [[Appendix C: Tool and Command Index]].
