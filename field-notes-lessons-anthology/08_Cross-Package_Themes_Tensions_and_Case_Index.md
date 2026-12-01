# 8. Cross-Package Themes, Tensions and Case Index

Navigation: Previous: [[7. Lessons for SRE, DevOps and Security]] | [[Home]] | Next: [[9. Workshop: Decision Checklists in Practice]]

---

**Time:** 8 minutes.
**Say this:** "Read across the packages and the same fourteen ideas keep coming back, written in different words. Where two packages seem to say opposite things, this page says which reading we use and why. It also says what the repository lessons file knows that no package has covered yet, and ends with the index of every case letter used in this anthology."

## Fourteen themes that recur across packages

Pointers are plain text: the package is named by the part of its Home title before the colon. Cases are in brackets.

| # | Theme | Where it shows |
|---|---|---|
| T1 | One owner, one home, one checker per artifact | Package "Repository Architecture and Artifact Management", page "2. Core Idea: Every Artifact Has One Owner, One Home and One Checker"; package "AI Agent Harness Governance", page "3. The Agent Design: One Agent per Audited Workflow"; package "Trustworthy Evaluation", page "4. Ground Truth Governance" |
| T2 | Measure every document, not the reported one | Package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document", takeaway 4; package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied"; package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 4 (Case B, Case AG) |
| T3 | Evidence before theory | Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory"; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", takeaway 2; package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy", takeaway 1 |
| T4 | Say only what is proven | Package "Contract Changes and Stakeholder Communication", page "2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven", takeaway 4; package "Config and Release Governance", page "5. The Release Workflow: Gates from Scope to Close", takeaway 5; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 28 (Case BK) |
| T5 | Put each rule at the cheapest layer that can enforce it | Package "AI Agent Harness Governance", page "2. Core Idea: Layers of Control and What Each One Can Enforce", takeaway 3; package "Extraction Pipeline Patterns", page "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document"; package "Contract Changes and Stakeholder Communication", page "2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven", takeaway 1 |
| T6 | Notes age faster than code | Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AT; package "Model, Cost and Latency Playbook", page "3. The Model Roles in the Pipeline", takeaway 5; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 24 |
| T7 | Check what actually ran, not what was set | Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Cases Q and AS; package "Model, Cost and Latency Playbook", page "8. Case Studies: Model Changes That Paid Off, Failed or Surprised", takeaway 1; package "Form and Country Onboarding", page "7. A Second Country and Classification: What Changes", takeaway 3 |
| T8 | A pass can be empty or meaningless | Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (Case C); package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30; package "Form and Country Onboarding", page "2. Core Idea: Ground Truth First, Then Schema, Then Levers", takeaway 5 |
| T9 | Name the stop and write the negative result | Package "Extraction Pipeline Patterns", page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 5; package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule"; package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 2 |
| T10 | Decisions belong to the owner and are recorded with a decider | Package "Contract Changes and Stakeholder Communication", page "6. Decisions to Record and Who Makes Them", takeaways 1 and 2; package "Config and Release Governance", page "5. The Release Workflow: Gates from Scope to Close", takeaway 2; package "Extraction Pipeline Patterns", page "8. Case Studies: Levers That Worked, Failed or Shipped Nothing" (Cases U, AG) |
| T11 | Noise before signal | Package "Confidence and Review Economics", page "7. Changing Confidence Safely", takeaways 2 and 3; package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change", takeaway 4; package "Trustworthy Evaluation", page "6. The Experiment Protocol" |
| T12 | Silent failure paths need a named signal | Package "Observability and Incident Triage", page "5. Reading a Trace: Timelines, Latency and Red Flags", takeaway 4, and page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 3 (Case Y); package "Model, Cost and Latency Playbook", page "1. Why Model Choice Becomes Guesswork", takeaway 2 |
| T13 | Honest limits: what it is not, when it is overkill | Package "AI Agent Harness Governance", page "10. Minimum Version You Can Adopt Tomorrow", takeaways 4 and 5; package "Observability and Incident Triage", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 4; package "Repository Architecture and Artifact Management", page "10. Minimum Version You Can Adopt Tomorrow", takeaway 3 |
| T14 | Privacy by layout plus procedure | Package "Repository Architecture and Artifact Management", page "7. Privacy by Layout", takeaways 1 to 3; package "AI Agent Harness Governance", page "5. Hooks, Approvals and Privacy Rules", takeaway 5; package "Trustworthy Evaluation", page "4. Ground Truth Governance", rule 6; package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 3 (Case BG) |

## Tensions between packages and how this anthology resolves them

Each row says which reading this anthology uses. Where a page in another package still words things differently, that page is a documentation item for its owner, and the cited page wins if it is the stricter source.

| # | Tension | Reading used here | Basis |
|---|---|---|---|
| D1 | The stop rule is worded three ways (canonical or exact accuracy; "three different approaches" with or without the minimum record count) | Stop when the newest record's exact accuracy is above 95 percent, or when there are at least 4 records and the last three each gained under 2 points (a drop counts) and come from three different approach categories; the gain is against the previous record. The code governs | The iteration code (decision function) and package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule"; other packages quote a shorter form |
| D2 | Two different "3" rules are easy to conflate | Name the loop: at most 3 rounds of the escalation loop, versus the streak of 3 different approaches in the stop rule | Package "Extraction Pipeline Patterns", page "7. The Escalation Loop: Seeing What the Model Sees", takeaway 1, and D1 |
| D3 | Crop advice reads as opposite: "widen the overlap" and "move one edge, do not widen every crop" | Choose by symptom. Empty reads clustering on one layout variant: find the band edge that cuts the region, adjust that one edge (Case Z, Case AD) and re-check every layout. A uniform margin on every crop adds distractors. Neither page says widen everything | Package "Extraction Pipeline Patterns", page "4. Regions, Crops and Resolution" (Case Z) and page "9. Live Demo: The Lever Simulator Demo Repo", takeaway 3 (SIMULATION); package "Confidence and Review Economics", page "6. What Drives LOW: A Root-Cause Taxonomy" |
| D4 | The two oldest packages still carry ticket-like identifiers in places | Cite them by case letter or section; never copy an identifier or a title that carries one | Rule of this series; owners to anonymise |
| D5 | The two oldest packages have no Time or Key takeaways blocks, no case index and no perspective table | Cite their sections (for example the six mechanisms or the seven rules), not "takeaway n" | Package "BU Bugfix Workflow", page "4. Stopping Repeat Bugs and BU Blame"; package "Trustworthy Evaluation", page "9. Minimum Version You Can Adopt Tomorrow" |
| D6 | An earlier check found no case index in one case chapter | At the time of writing every case chapter of the newer packages has a Case index heading | The case chapters of those packages |
| D7 | Letters used in some pages were missing from the registry | Use the series registry; at the time of writing it lists the letters of the model, onboarding and contract packages. Letter E is one story: not reproducible on the current build, nothing shipped | The case registry of the series |
| D8 | The validator-null story (Case Y) reads as fixed in one place and unverified in another | Older path swallowed the truncation; current code raises on truncation and the per-segment catch turns it into a FAILED line; the project note still says the fix status is unverified | Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Case Y |
| D9 | The repository lessons file still says decimal numbers crash a rule and the check script | The principle (test the real path) stands. For the current state cite the release package: at the time of writing the read code of both stores converts decimals and the check script has a conversion | Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AL; the config client and the check script (read in the code) |
| D10 | The repository lessons file contains ticket-like identifiers, a commit reference and a home-folder path | Use its principles only and never copy those details | The lessons file itself |
| D11 | Minimum-version pages count their rules differently, and one says "run the baseline more than once" while others say three repeats | Do not quote one count for the series: five habits here, five parts in the harness package, five habits in the model package, six, seven or eight rules elsewhere. Use three baseline repeats; the evaluation protocol calls three a guardrail | Package "Trustworthy Evaluation", page "6. The Experiment Protocol" (the repeats row) and the Minimum Version page of each package |
| D12 | Lever order: prompt wording first or deterministic rule first | Hint and rule are the two cheapest levers; if the answer can be computed from the output, write the rule first | Package "Extraction Pipeline Patterns", page "6. Post-Processing Rules: The Deterministic Lever", takeaway 3; package "Form and Country Onboarding", page "2. Core Idea: Ground Truth First, Then Schema, Then Levers", takeaway 3 |
| D13 | The same story is numbered as an incident in one package and lettered in another | Read them as one event: Incident 3 of the layout package is Case BG; the others match by title (Incident 1 and Case BJ, Incident 2 and Case BE, Incident 5 and Case AR, Incident 7 and Case AN) | Package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout"; the case registry |
| D14 | Counts change over time (tests, rules, set sizes, ten-iteration notes) | Quote a count only with "at the time of writing", and prefer the code over a note when they differ (Case DH, Case DO) | Package "Form and Country Onboarding", page "6. Iteration, Journals and the Stop Rule" |

## Not yet covered

The repository lessons file holds lessons that no package describes (or describes only in part). Keyword search of the packages found no match for the first group; the second group is covered in part. This list is a pointer for the next package, not a set of rules.

| Group | Topic in the lessons file | Section of the lessons file |
|---|---|---|
| Not covered | Moving the workspace folder: copy first, compare with a checksum dry run, what embeds absolute paths | Workspace location, OneDrive and moving the folder |
| Not covered | Editor chat history and agent memory are stored per workspace path | Workspace location, OneDrive and moving the folder |
| Not covered | Lint standard and "run the linter before the PR" detail of the service repository | Evaluation harness and image input |
| Not covered | Local run switches and JSON encoding with Japanese text | Deployment and environment; Terminal and tooling quirks |
| Not covered | Service-will-not-start triage: read the traceback first | Deployment and environment |
| Not covered | Optional secret-scanner hardening and the follow-up steps after an exposure | Security and secrets |
| Not covered | Test-suite practicalities: long runs go to a file, not through a pager | Deployment and environment |
| Not covered | Report generator hygiene: fix the shared generator, edit after the last regeneration | Reporting and evaluation semantics |
| Not covered | Service repositories must not track symlinks or paths that leave the repository | Workspace location, OneDrive and moving the folder |
| Not covered | Local smoke-script gotchas (literal country and feature ids, confidence in the features list) | DynamoDB config push and rollback |
| Not covered | Classification-specific lessons (execution log before any pass claim, label quality of two classes; the vision-capable model allowlist appears only in one appendix of the model package) | Classification |
| In part | The corporate proxy and the cloud CLI: packages say never disable TLS verification, not the cause | Deployment and environment |
| In part | The planned but unbuilt rollback design and its alternatives | DynamoDB config push and rollback |
| In part | Branches by purpose, merged in order, and pull requests created without the CLI | Git and branches |
| In part | Deleting old keys after a rename and pager-free CLI use | DynamoDB config push and rollback; Deployment and environment |

## Case index

Every case letter used on pages 1 to 10 of this anthology. A letter names the same story in every package; page numbers are the pages of this anthology.

| Case | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | 3, 5 |
| B | A fix passed the reported document but made other release documents worse; a model switch fixed one document and failed the gate; shipped nothing | 5, 8 |
| C | A regression case scored zero fields because the policy skipped them; a pass on zero fields proves nothing | 2, 3, 6, 8, 10 |
| D | Handwriting limit; single-field changes could not beat the human baseline; stopped by decision | 4 |
| E | Not reproducible on the current build; nothing shipped; documented negative result | 4 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key (contract track) | 4 |
| G | A crop band missed the table on one layout variant; config-only fix | 5 |
| H | Wrong job id from the reporter; the stored original did not show the field; not reproduced; retest requested | 4 |
| L | Era year misread; a newer model made it vanish; the prepared fix shipped nothing | 4 |
| P | No OCR defect; the form has no such field | 4 |
| Q | A model or settings change on another service was read once per warm container; the arm never ran the new model | 7, 8, 10 |
| R | Frozen ground truth and reviewed truth disagree on one document; owner truth recorded, ground truth not edited | 6 |
| S | Width-only difference already equal after normalisation; the real LOW cause was recognition; no change shipped | 3 |
| U | Handwritten digit boxes; hint rewrite on a whole-page prompt; net loss accepted by the owner | 5, 8 |
| W | Validator model upgrade lowered the LOW rate with gates passed | 3, 5, 6, 10 |
| Y | Validator returned null for all fields: reasoning output truncated, silent error | 5, 8 |
| Z | A region boundary tuned on one layout failed on another | 5, 8 |
| AB | A/A control: rewording an unrelated row moved HIGH-wrong | 5 |
| AD | Crop top edge moved slightly and fixed the target | 8 |
| AE | A crop ran, Lane B was null, and the merge kept the wrong Lane A value | 5 |
| AG | The aggregate gain hid one printed-layout regression; accepted in writing | 5, 8 |
| AH | A fixed-ratio crop failed on a different page shape | 5 |
| AJ | New form pushed with the profile script only; first job failed on a missing feature config | 7, 10 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | 1, 2, 3, 7, 10 |
| AL | Decimal numbers crashed a rule only on the real database path | 7, 8 |
| AN | A full test suite run with an exported cloud profile hit the real service | 3, 7, 8 |
| AO | A closed ticket failed again with identical image, config and input; cause not identified | 4, 7, 10 |
| AP | The release copy of the ground truth lacked later fields; correct output scored wrong | 6 |
| AR | Rebase failed falsely on tracked files with a literal `*` in the name | 8 |
| AS | API and worker on different builds; the schema showed a field, the data held null | 7, 8 |
| AT | Notes disagreed with the code, and the code was right | 4, 8 |
| AU | The evaluation harness rendered images larger than production | 6, 7 |
| AW | An edited screenshot misled analysis; the stored original decided | 4 |
| AX | An expired job record; rerun on UAT with a new job id | 4 |
| BA | Two replays of one ticket by two model classes with the same markdown; both skipped routine steps | 3, 5 |
| BD | A login expired, the trace never ran, no reason recorded | 5 |
| BE | A multi-line commit message through the terminal was garbled into the git object | 8 |
| BF | Checklist text pointed to a retired file; repeat count disagreed with the agent file; a built rule listed as not built | 10 |
| BG | A real gateway key was committed in a test config | 3, 7, 8 |
| BH | A text matcher misses other spellings and non-shell tools; a false ask on edits that mention a command | 3, 10 |
| BI | The "newest dataset" was chosen by name, date or memory; a swapped pin format blinded the check | 6 |
| BJ | A cloud-sync client wrote older files over newer ones | 3, 8 |
| BK | A release report with adjectives and unproven causes | 4, 8, 10 |
| BM | A comment built from a stored record showed the wrong response shape | 4 |
| BQ | A private note still held a credential value that the lessons file says it does not record | 4, 7 |
| CQ | A proxy payload guard made primary extraction fail silently; the second lane covered and the arm looked like a model failure | 5 |
| CS | Harness concurrency 6 hung a focused-crop profile; cap of 3 | 7 |
| DH | Ten iterations took one form from about 65 to about 92.5 percent; the note records the streak rule as met below target | 8 |
| DN | A self-authored ground truth: the mismatches were its own errors (older note) | 6 |
| DO | A model swap lowered a form and was reverted; the next delta was measured against the reverted record | 8 |
| DP | After a new frozen dataset version, pins and constants named the older set for weeks | 6 |
| DQ | A frozen PH set replaced a BU-only set; gates re-based for tiny categories | 6 |
| EN | A first design put list types inside the pipeline (schema, bundle, confidence code, router map); rejected before experiments; work restarted at the API boundary | 4 |
| EO | An audit comment table built from the stored job record showed text where the API returns a list; corrected with a new comment | 4 |
| EQ | "Remove the key to revert" holds for new jobs only; stored jobs keep their stored shape | 4 |
| ES | Exact match unchanged within repeat noise but a few confidence cells flipped in every repeat; reported as open, not approved | 4, 10 |

## Key takeaways

1. The same fourteen themes recur across packages: owners, every document, evidence, proof, cheapest layer, notes versus code, what ran, empty passes, stops, owner decisions, noise, silent failures, honest limits, privacy by layout.
2. Where packages disagree, choose by symptom or by the code: the stop rule is computed in code, and crop advice depends on whether a layout variant or a single edge misses.
3. Quote counts only with "at the time of writing", and cite the code over a note.
4. The repository lessons file holds lessons that no package covers yet; treat the list above as the backlog.
5. A letter is the same story everywhere; use the case index to find where a story is told.

---

Related: [[1. How to Use This Anthology]] | [[7. Lessons for SRE, DevOps and Security]] | [[9. Workshop: Decision Checklists in Practice]] | [[Appendix D: Lesson Catalogue]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[7. Lessons for SRE, DevOps and Security]] | [[Home]] | Next: [[9. Workshop: Decision Checklists in Practice]]
