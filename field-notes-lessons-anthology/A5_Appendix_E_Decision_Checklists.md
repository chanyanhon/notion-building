# Appendix E: Decision Checklists

Navigation: Previous: [[Appendix D: Lesson Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]

> AI reader note: use this page when a user is about to do one of seven things (change a prompt or hint, push config to a shared environment, change a model, tell BU that a fix is done, add a step or a control to an agent, accept a ground-truth or dataset change, or start analysing a reported failure) and wants the checks that the series derived from its failures. Each checklist has 8 to 10 checks; each check has a pointer to the package and page where the evidence is, and the lesson id of this anthology (Appendix D). The checks are guidance of this series that is derived from the source pages; they are not rules of the repository unless the source page says so, and a checklist run is not DEV, UAT or production approval. Pointers are plain text (package by the part of its Home title before the colon; page by number, with the exact titles in the page key of Appendix D). Counts that change with time are left out or marked "at the time of writing". Do not add document values, ticket or job identifiers, URLs or secrets to a filled checklist.

---

## How to use the checklists

| Question | Answer |
|---|---|
| When do I run one? | Before the action, not after. The seven moments are the ones that hurt most in the series |
| How do I answer a check? | Yes, no, or "not checked" with the reason. A check that cannot be answered is a finding, not a blank |
| Can I skip a check? | Yes, with a written reason. This is the habit of the agent checklist (AI Agent Harness Governance p4): a skip needs a reason |
| Who runs it? | The person who will do the action. For a production write the user runs the write; the assistant prepares and verifies read-only (L50) |
| Where is the record? | In the ticket's handoff note or the release record, not in chat. Template: Appendix A, "Lesson record" and "Retro or incident review" |
| What does a pass mean? | That the known failure classes were looked at. It does not mean the change is right; page 9 is the practice, Appendix F the answers |

Perspective codes and layers are those of page 1 and page 2. Case letters are the series letters.

## Checklist 1. Before changing a prompt or a hint

Use when a field is wrong and someone proposes new wording. The cheapest lever is not always the safest (L19).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Name the owning layer of the symptom and the track (accuracy, defect, contract) before choosing a lever | Extraction Pipeline Patterns p1 (takeaway 3), p2 (takeaway 3, the symptom table); Contract Changes and Stakeholder Communication p3 (takeaway 1) | L20, L10 |
| 2 | Reproduce the value on the current base or the deployed config from the stored original; if it does not reproduce, ship nothing (Cases E, H) | Observability and Incident Triage p6 (takeaway 4), p4 (takeaway 5); BU Bugfix Workflow p4 (mechanism 4, "Parity: reproduce before you fix") | L17, L38 |
| 3 | Know where the text lives: a whole-page prompt moves every field, a crop hint only its crop, a schema description is also sent to the model | Extraction Pipeline Patterns p5 (takeaway 1) | L19 |
| 4 | If the answer can be computed from another field, write a rule instead: "leave empty if" had no effect (Case AI) | Extraction Pipeline Patterns p5 (takeaway 4), p6 (takeaway 3) | L45 |
| 5 | Use general wording; a hint that passes only because of the document's own characters is overfitting (Case AA) | Extraction Pipeline Patterns p5 (takeaway 2) | L19 |
| 6 | Check the hint against the field description and the steps for conflicts (Case AF); record each attempt with a hash | Extraction Pipeline Patterns p5 (takeaway 5) | L19 |
| 7 | Run an A/A control and judge against the spread of the baseline repeats, not one run (Case AB) | Extraction Pipeline Patterns p5 (takeaway 3); Confidence and Review Economics p7 (takeaway 2) | L24 |
| 8 | Stage the runs: one baseline and one candidate first, three and three only if it improved | Confidence and Review Economics p7 (takeaway 3); Model, Cost and Latency Playbook p5 (takeaway 2) | L25 |
| 9 | Find the new value in the run log; if the parameter is absent, the record is void (Case DC) | Form and Country Onboarding p5 (takeaway 4), p8 (Case DC) | L48 |
| 10 | List every document whose target field got worse; an accepted regression is a written decision with its numbers (Cases B, AG) | Extraction Pipeline Patterns p2 (takeaway 4); BU Bugfix Workflow p4 (section "A regression, stated calmly") | L23 |

Not covered: this checklist does not say how to design the wording itself, and it does not replace the lever ladder (Extraction Pipeline Patterns p2).

## Checklist 2. Before pushing config to a shared environment

Use before any write to a shared store. Production writes are run by the user (L50).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Which commit: a clean checkout of the merged branch, not a feature branch or a ticket worktree (Case AK) | Config and Release Governance p2 (takeaway 3) | L05 |
| 2 | What is there now: a backup immediately before the push, and a diff of the full payload, not only of new keys | Config and Release Governance p6 (takeaway 2); lessons file, section on the config push and rollback | L36 |
| 3 | How do I go back: the pinned backup; rollback is manual and was not rehearsed | Config and Release Governance p7 (takeaways 1, 5) | L06 |
| 4 | The environment is chosen by the login, never by a script argument; check the login first | Config and Release Governance p4 (takeaway 1) | L36, L05 |
| 5 | Push both stores (profile and feature config) for a form (Case AJ) | Config and Release Governance p3 (takeaway 3), p8 (takeaway 2) | L35 |
| 6 | Deploy the code first, then the config, and verify with a real job | Config and Release Governance p3 (takeaway 4) | L35 |
| 7 | Run the dry run and show the diff for approval before the write | Config and Release Governance p6 (title and takeaways) | L36 |
| 8 | Read back, take a second backup and keep the diff as the proof | Config and Release Governance p6 (takeaway 2) | L36 |
| 9 | Run a real job on that environment; printed success is not evidence | Config and Release Governance p6 (takeaway 4), p10 (takeaway 3) | L36 |
| 10 | The production write is run by the user; tests run with the cloud login unset (Case AN) | Config and Release Governance p2 (takeaway 4), p10 (takeaway 4) | L50, L34 |

Not covered: no lock, no atomicity and no detection of hand edits exist (Config and Release Governance p6, takeaway 5); this checklist cannot add them.

## Checklist 3. Before changing a model

Use before a model, an effort setting or a routing change. A model change is a configuration change (Model, Cost and Latency Playbook p1, takeaway 1).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Name the role, where its value is read and which copy of the config runs | Model, Cost and Latency Playbook p3 (takeaways 1, 4) | L09 |
| 2 | Check the routing spelling: an unknown name takes the default path without a warning (Case AY); re-check every other role after a prefix change (Case CI) | Model, Cost and Latency Playbook p4 (takeaway 1), p8 (takeaway 1) | L58 |
| 3 | Write the gates and the rollback before the run | Model, Cost and Latency Playbook p2 (takeaway 4), p10 (takeaway 4) | L09 |
| 4 | Take three baseline repeats, read the A/A noise band and compare with the worst run | Model, Cost and Latency Playbook p5 (takeaway 4), p10 (takeaway 3) | L24 |
| 5 | Put accuracy, stability, latency and cost in one table; a missing axis is written "not recorded" | Model, Cost and Latency Playbook p2 (takeaways 2, 5), p10 (takeaway 3) | L09, L60 |
| 6 | Prove the served model and the effort from the call events or a probe; force cold starts (Case Q) | Model, Cost and Latency Playbook p5 (takeaway 3), p8 (takeaway 1); Form and Country Onboarding p7 (takeaway 3) | L37 |
| 7 | Assert that the primary lane produced fields and record the count per document (Case CQ) | Model, Cost and Latency Playbook p5 (takeaway 3), p8 (Case CQ) | L27 |
| 8 | Score blank-field behaviour and separators on their own lines (Cases CO, T) | Model, Cost and Latency Playbook p8 (takeaways 2, 4) | L59 |
| 9 | Count truncated or missing output and set the reasoning effort explicitly (Case Y) | Model, Cost and Latency Playbook p4 (takeaways 2, 3); Confidence and Review Economics p8 (takeaway 3) | L26 |
| 10 | State the execution contract (concurrency, retries, route) next to every latency figure; make no ranking claim | Model, Cost and Latency Playbook p7 (takeaways 3, 5), p1 (takeaway 5) | L39, L09 |

Not covered: the repository records no cost per document and no production latency, so checks 5 and 10 can only say "not recorded" (Model, Cost and Latency Playbook p1, takeaway 4).

## Checklist 4. Before telling BU that a fix is done

Use before a Jira comment, a message to the PM or a retest request. A status is a promise (Contract Changes and Stakeholder Communication p7, takeaway 3).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | The BU value was reproduced from the stored original, not from BU's copy (Cases H, AW) | BU Bugfix Workflow p3 (step 2); Observability and Incident Triage p1 (takeaway 4) | L15 |
| 2 | Evidence is labelled "local, not production approval" until it is | BU Bugfix Workflow p4 (mechanism 6, "Honest status in Jira") | L13 |
| 3 | DEV, UAT and PROD are stated separately; a Jira status moves one step at a time, only after the evidence step | Contract Changes and Stakeholder Communication p7 (takeaway 3); BU Bugfix Workflow p3 (section "Jira status moves one step at a time") | L13 |
| 4 | Every document that got worse is named; an accepted regression is recorded with its decider | BU Bugfix Workflow p4 (section "A regression, stated calmly"); Contract Changes and Stakeholder Communication p6 | L23, L12 |
| 5 | The source of the expected value is stated (confirmed by BU, or derived by an owner rule), never filled from system output | BU Bugfix Workflow p4 (mechanism 5); Trustworthy Evaluation p4 | L29 |
| 6 | No document value and no job identifier appears in any message | Contract Changes and Stakeholder Communication p7 (takeaway 2) | L13 |
| 7 | Stored jobs and the limit of the revert are said in words (Case EQ) | Contract Changes and Stakeholder Communication p5 (takeaway 3), p8 (takeaway 4) | L14 |
| 8 | For a shape change the retest was read through the result endpoint, not the stored record (Cases EO, BM) | Contract Changes and Stakeholder Communication p8 (takeaway 3) | L14 |
| 9 | Unproven causes are written "not identified"; words such as "flaky" need proof (Cases AO, BK) | Config and Release Governance p8 (takeaway 5); Observability and Incident Triage p2 (takeaway 5); AI Agent Harness Governance p7 (lesson 28) | L16 |
| 10 | The retest request to BU names the new job to run and what to compare; the documentation page and the consumer notice are part of the change | Contract Changes and Stakeholder Communication p7 (takeaways 1, 5); p8 (takeaway 5) | L13 |

Not covered: the wording templates themselves are in Contract Changes and Stakeholder Communication p7 and its Appendix A.

## Checklist 5. Before adding a step or a control to an agent

Use before a new line in an agent file, a checklist step, a hook rule or a skip rule. Every control in the harness package came from a named failure (AI Agent Harness Governance p1, takeaway 3).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Name the failure (a case letter) that justifies the control; no failure, no control yet | AI Agent Harness Governance p1 (takeaway 3), p10 (takeaway 3) | L21 |
| 2 | Choose the cheapest enforcing layer: withhold a capability, refuse a state, match a command, check a file, pin with a test, or label it advice | AI Agent Harness Governance p2 (takeaway 3) | L07 |
| 3 | If nothing enforces the rule, label it advice | AI Agent Harness Governance p2 (takeaway 5), A4 (takeaway 5) | L07 |
| 4 | Keep the rule in the agent text even when a hook backs it | AI Agent Harness Governance p2 (takeaway 4), p5 (takeaway 3) | L08 |
| 5 | Give a skippable step an id, so that a skip needs a typed reason | AI Agent Harness Governance p4 (takeaway 2), p7 (lessons 1 to 3) | L21 |
| 6 | Add a test, and name the class of text the rule misses (Case BH) | AI Agent Harness Governance p6 (takeaways 1, 3), p5 (takeaway 3) | L08 |
| 7 | Compare the new step text with the agent file and the code (Case BF): instructions rot too | AI Agent Harness Governance p1 (takeaway 5) | L18 |
| 8 | Replay it cold-start on a fixed scorecard, and say that the sample is small | AI Agent Harness Governance p6 (takeaways 1, 2) | L08 |
| 9 | An approval flag is a label; keep evidence that the action was shown (Case BC for protected branches) | AI Agent Harness Governance p4 (takeaway 4) | L08 |
| 10 | No values in the checklist, the handoff or the logs; list which privacy controls are only procedural | AI Agent Harness Governance p5 (takeaway 5), p7 (lesson 23) | L02 |

Not covered: there is no CI for the harness tests; they run when a person runs them (AI Agent Harness Governance p6, takeaway 5).

## Checklist 6. Before accepting a ground-truth or dataset change

Use before a new version of ground truth, a promotion of a BU case or a change of the dataset pin.

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Take the dataset version from the lineage chain, not from a name or memory (Cases BI, DP, AP) | Trustworthy Evaluation p3; Form and Country Onboarding p8 (Case DP) | L33 |
| 2 | The change is a new version with an author, a reason, a count and a hash; frozen versions are not edited | Trustworthy Evaluation p4 (sections "A change record" and "Rules the code enforces") | L29 |
| 3 | The expected value comes from BU or an owner rule, never from the system's output | Trustworthy Evaluation p4, p9 (rule 3) | L29 |
| 4 | Search the profiles and rules for a copy of the wrong label (Case A) | Trustworthy Evaluation p7 (first case); Extraction Pipeline Patterns p6 (takeaway 4) | L22 |
| 5 | Reopen the image for the mismatching documents (Cases DA, DN) | Form and Country Onboarding p8 (takeaway 2), p4 (takeaway 5) | L56, L29 |
| 6 | Reviewed truth that disagrees with frozen truth is recorded as a decision (Case R) | Trustworthy Evaluation p7 (one-line stories); Confidence and Review Economics p8 (takeaway 5) | L29 |
| 7 | After a promotion, scored cells equal confirmed cells (Case C); read the evaluated-field count after every policy change | Trustworthy Evaluation p9 (rule 7); Form and Country Onboarding p4 (takeaway 3) | L30 |
| 8 | After a new frozen version, update the active version and search for the old name | Form and Country Onboarding p8 (Case DP); Trustworthy Evaluation p3 | L33 |
| 9 | Values stay in ignored sources; the tracked ledger holds counts and hashes | Trustworthy Evaluation p4; Repository Architecture and Artifact Management p7 (takeaway 3) | L02 |
| 10 | Rerun all suites and the copy and mirror checks after a config edit (Case BO) | Repository Architecture and Artifact Management p5 (takeaway 5); AI Agent Harness Governance p7 and p8 (Case BO) | L41 |

Not covered: the business owns the meaning of a "confirmed" value; this checklist only checks that the confirmation is recorded.

## Checklist 7. Before starting to analyse a reported failure

Use on the day a report arrives. Every step before classification is read-only (Observability and Incident Triage p4, takeaway 2).

| # | Check | Pointer | Lesson |
|---|---|---|---|
| 1 | Record the job identifier and the environment now; expiry has no documented period | Observability and Incident Triage p1 (takeaway 5); BU Bugfix Workflow p3 (step 1) | L15 |
| 2 | Save the trace for that job (all log records of one job id, API and worker) | Observability and Incident Triage p4 (takeaway 1), p2 (takeaway 1) | L38 |
| 3 | Fetch the stored original, record name, size and hash, and compare the reporter's copy (Cases H, AW) | Observability and Incident Triage p2 (takeaway 1); BU Bugfix Workflow p3 (step 2) | L15 |
| 4 | Snapshot the deployed config before anything changes | Observability and Incident Triage p2 (takeaway 1), p4 (takeaway 1) | L38 |
| 5 | Read the stored result as a separate step; its values stay out of notes, tickets and chat | Observability and Incident Triage p2 (takeaway 4), p3 (takeaway 3) | L38, L02 |
| 6 | Look for a failed-segment line and for short field counts: a job can be done with null fields | Observability and Incident Triage p5 (takeaway 4), p3 (takeaway 4) | L51 |
| 7 | Record the API and the worker builds (Case AS) and the served model (Case Q) | Config and Release Governance p8 (Case AS); Observability and Incident Triage p8 | L37 |
| 8 | Check the harness input and the cache before blaming the model (Cases AU, Q); the page-size line says whether the input path matches | Observability and Incident Triage p8 (takeaway 2), p5 (takeaway 5) | L32, L37 |
| 9 | Write the bucket with its evidence, or "unknown" with the list of what was checked | Observability and Incident Triage p6 (takeaway 2), p2 (takeaway 5) | L16, L38 |
| 10 | Reproduce N of N on the deployed build before any change (Case E) | Observability and Incident Triage p6 (takeaway 4), p4 (takeaway 5) | L17 |

Not covered: no triage time-box is documented in the repository; any target time is ILLUSTRATIVE (Observability and Incident Triage p1, takeaway 2).

## Which checklist for which moment

| Moment | Checklist | Most-used lessons |
|---|---|---|
| A field is wrong and someone says "fix the prompt" | 1 | L19, L20, L23, L24 |
| A config file is merged and must reach a shared store | 2 | L05, L35, L36 |
| Someone proposes a cheaper or newer model | 3 | L09, L37, L58, L27 |
| A comment or a message to BU is about to go out | 4 | L13, L14, L16 |
| The agent skipped a step and someone adds a rule | 5 | L21, L07, L08 |
| A BU case or a new dataset version changes the numbers | 6 | L29, L33, L30 |
| A BU report arrived | 7 | L15, L38, L16 |

## Key takeaways

1. Seven checklists cover the seven moments that hurt most; each check has a pointer and a lesson, and each checklist says what it does not cover.
2. Answer every check with yes, no or "not checked" and a reason; skipping is allowed, silent skipping is the failure.
3. A checklist run is not approval: production writes stay with the user, and local evidence stays "local, not production approval".
4. The checks come from the cited pages; where a page changes, the page wins and the checklist is stale.
5. Move a check up a layer (a script or a hook) only after it has been broken twice (page 2).

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[9. Workshop: Decision Checklists in Practice]] | [[Appendix D: Lesson Catalogue]] | [[Appendix F: Workshop Exercise Answer Key]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Lesson Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]
