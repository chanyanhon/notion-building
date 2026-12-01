# Appendix D: Lesson Catalogue

Navigation: Previous: [[Appendix C: Tool and Command Index]] | [[Home]] | Next: [[Appendix E: Decision Checklists]]

> AI reader note: use this page to answer "which control stops this problem", "which lesson covers this symptom", "where is the proof" and "which case tells the story". It lists all sixty lessons of this anthology in one table set. L01 to L40 are the core cards of pages 3 to 7 with the same wording as the cards; L41 to L60 are catalogue-only lessons that have no card. Every evidence pointer is plain text: the package is named by the part of its Home title before the colon, the page by its number in that package, and the key below gives the exact page title (several packages share titles such as "10. Minimum Version You Can Adopt Tomorrow", so the package name is always part of a pointer). Pointers were re-read in the cited pages on 2026-11-27; the cited page wins if it disagrees with this catalogue. Control layers are the five of page 2 (habit, template, script, hook, review), as the card or the source page names them. A lesson with no case letter rests on a rule, a table row or a takeaway, which is weaker evidence than a story. No ticket identifiers, document values, job identifiers, URLs or secrets appear here; cases are told by letter.

---

## How to read the tables

| Column | Meaning |
|---|---|
| Id | L01 to L40: a card on pages 3 to 7. L41 to L60: catalogue only |
| Lesson | One sentence; for L01 to L40 the wording of the card's Lesson field |
| Persp | Perspective codes of page 1: D director or manager, P PM or BU liaison, E AI engineer, Q QA or evaluator, S SRE or DevOps, A auditor or security, N new engineer. The first code is the main reader |
| Layer | The control layer: habit, template, script, hook, review (page 2). "code" means a change in the service or harness code |
| Evidence | Package, then page number (and takeaway, lesson, section or incident where useful). "Lessons file" is the repository lessons file `docs/lessons.md`, cited by section name only |
| Case | Case letters of the series registry; "none" means no case story is attached |

Package short names and page numbers: see the page key at the end of this page. "p2" means page 2 of the named package. "A5" means its Appendix E, "A4" its Appendix D, "A7" its Appendix G.

## Pointer corrections (four wrong or unusable pointers in the research fact sheet)

The fact sheet that fed this anthology had four pointers that did not hold when the cited pages were read again. This catalogue uses the corrected ones.

| # | Fact-sheet pointer | What the page says | Pointer used here |
|---|---|---|---|
| 1 | Case Q is told on page 3 of Config and Release Governance | That page does not mention Case Q | Case Q is told in Observability and Incident Triage p8, in Model, Cost and Latency Playbook p8 and in Form and Country Onboarding p7 (takeaway 3) |
| 2 | Case AU is told on page 8 of Form and Country Onboarding and of Model, Cost and Latency Playbook | It is not on page 8 of either | Observability and Incident Triage p8 (Case AU); Form and Country Onboarding p5; Model, Cost and Latency Playbook p5 and p7 |
| 3 | "Silent failure paths" cite lesson 21 of page 7 of AI Agent Harness Governance | Lesson 21 is about test fakes that must provide every attribute | Observability and Incident Triage p5, takeaway 4 (a job can be done with null fields) |
| 4 | Trustworthy Evaluation, "page 1 table", for the identity of a number | The page was not re-read for this point | Trustworthy Evaluation p2 (identity table) and p9 (rule 1) |

One further disagreement is not a pointer error but a wording difference between packages: Trustworthy Evaluation p9 rule 5 says "run the baseline more than once", while p6 and other packages say three repeats. Page 8 of this anthology (tension D11) says which reading is used: three repeats.

## Core lessons L01 to L09 (page 3: directors, managers and auditors)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L01 | Every artifact (a config file, a dataset, a note, a mirror) has an owner, a home and a checker. If one of the three is missing, write it down as a known gap. | A, D, N, E | template, script | Repository Architecture and Artifact Management p2 (takeaway 1), p1 (takeaway 3), p8 (Incident 1) | BJ |
| L02 | An ignored path is a private path. Tracked files hold counts, hashes, field names and identifiers; values stay in ignored folders. | A, S, N, D | template, review | Repository Architecture and Artifact Management p7 (takeaways 1, 2, 3, 5), p8 (Incident 3); AI Agent Harness Governance p7 (lesson 25, a Note-class lesson) | BG |
| L03 | HIGH means "straight through" and LOW means "look at it". Agreement between two readers is not truth, and disagreement is not error. | D, P, E | habit, template | Confidence and Review Economics p1 (takeaways 1, 4, 5), p2 (takeaways 1, 4, 5), p6 (takeaway 5) | S, A |
| L04 | Review hours and silent wrong values are two costs. The repository measures the rows; the business supplies the minutes per row and the cost of one wrong value. | D, P | template | Confidence and Review Economics p5 (takeaways 1, 2, 5), p1 (takeaways 2, 3) | W |
| L05 | Which commit, what is there now, and how do I go back. | D, S, A | template, review | Config and Release Governance p2 (takeaways 2 to 4), p10 (takeaway 2), p1 (takeaway 2) | AK |
| L06 | Rollback means restoring a pinned backup (config) or redeploying the previous image (code), by the user. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist. | D, S, A | review | Config and Release Governance p7 (takeaways 1 to 5), p10 (takeaway 5) | none |
| L07 | A rule has two parts: what it says and what stops a breach. Most teams write only the first. | A, D, E | template | AI Agent Harness Governance p2 (takeaways 3 to 5), p1 (takeaway 4) | C, AN |
| L08 | A hook reads command text and fails open, so every hook rule stays in the agent text as well. The checklist's approval flag is advisory, evidence is optional and the deciding label is self-declared: read the record as an attestation log. | A, E, D | script, review | AI Agent Harness Governance p5 (takeaway 3), p4 (takeaways 4, 5), p6 (takeaways 1, 2), p7 (lessons 8, 9, 11) | BA, BH |
| L09 | Choose a model per role (reader, second reader, box drawer, classifier) and measure accuracy, stability, latency and cost against a baseline that was also measured. Every result is "on these forms, this data, at that time", never a ranking. | D, E, P | template | Model, Cost and Latency Playbook p2 (takeaways 1 to 5), p1 (takeaways 3 to 5) | none |

## Core lessons L10 to L18 (page 4: PMs and BU liaisons)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L10 | "Right against the document" is not the same as "right for the consumer". Before touching a model or a prompt, ask which judge is complaining. | P, E, N | habit, template | Contract Changes and Stakeholder Communication p1 (takeaways 1, 2), p3 (takeaways 1, 2, 5) | F, P |
| L11 | A change that affects the consumer gets two or three written options, each with what it touches, and the rejected option stays in the record with its reason. | P, E, D | template | Contract Changes and Stakeholder Communication p4 (takeaways 1, 4, 5), p8 (Case EN) | EN |
| L12 | Four choices belong to the owner: the empty value, a type change, behaviour for stored jobs and which branch continues. Ask with a recommendation, record who decided, and write a default as a default. | P, D, A | template | Contract Changes and Stakeholder Communication p6 (takeaways 1 to 5) | none |
| L13 | Name DEV, UAT and PROD separately, put no document value in a message, call local evidence "local, not production approval", and correct a wrong comment with a new comment. | P, A, D | template, review | Contract Changes and Stakeholder Communication p7 (takeaways 1 to 4), p1 (takeaway 5); BU Bugfix Workflow p4 (section "6. Honest status in Jira"); AI Agent Harness Governance p7 (lesson 28) | BK, ES |
| L14 | "Remove the config key to revert" holds for new jobs only. The shape of a stored job follows the marker stored with it. | P, S, E | habit, template | Contract Changes and Stakeholder Communication p5 (takeaway 3), p8 (takeaways 3, 4) | EQ, EO, BM |
| L15 | Fetch the stored original and compare it with what the reporter sent. Capture the trace and the job identifier the day the report arrives. | P, S, N | habit, template | Observability and Incident Triage p1 (takeaways 4, 5); BU Bugfix Workflow p3 (steps 1, 2) | H, AW, AX |
| L16 | When the cause is unknown, write "not identified" and list what was checked. Do not write "flaky", "model drift" or "not our fault" without proof. | P, A, D | template, review | Config and Release Governance p8 (takeaway 5); Observability and Incident Triage p2 (takeaway 5), p10 (takeaway 3); Contract Changes and Stakeholder Communication p8 (takeaway 5); AI Agent Harness Governance p7 (lesson 28) | AO |
| L17 | A negative result, written with its numbers and sent to the owner, is a finished piece of work. "Ship nothing" can be right. | E, D, P, N | script, template | Form and Country Onboarding p6; Extraction Pipeline Patterns p1, p2, p7 (takeaway 5 of each); BU Bugfix Workflow p4 (section "Negative results are results") | D, E, L |
| L18 | When a note and the code disagree, the code wins and the note gets fixed. Treat any note that names a "current" model or state as a lead. | P, N, A, E, S | habit, review | AI Agent Harness Governance p7 (lessons 23, 24); Model, Cost and Latency Playbook p3 (takeaway 5) | AT, BQ |

For L17 the stop rule is stated once, in full, in tension D1 of page 8 and in Form and Country Onboarding p6: the code stops when the newest record's exact accuracy is strictly above 95 percent, or with at least 4 records when the last three each gain strictly under 2 points (a drop counts) and come from three different approach categories. The escalation loop of Extraction Pipeline Patterns p7 has its own, separate limit of at most 3 rounds (tension D2).

## Core lessons L19 to L27 (page 5: AI engineers)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L19 | The levers, ordered by cost, blast radius and reversibility, are: hint, rule, crop, second lane, model, code. A hint on a shared prompt is cheap to write and wide in effect. | E, D | habit, template | Extraction Pipeline Patterns p2 (takeaways 1, 2), p6 (takeaway 3); BU Bugfix Workflow p3 (step 5) | U |
| L20 | Ask which layer drops or changes the value before choosing a lever: the merge, the crop, the model and a rule have different owners. Empty values that cluster on one layout are the signature of a crop-edge problem. | E, S, Q | template | Extraction Pipeline Patterns p1 (takeaway 3), p4 (takeaways 1, 3, 5), p8 (takeaway 1); Confidence and Review Economics p6 (takeaway 2) | G, Z, AE, AH |
| L21 | Plain-language workflow files did not make agents follow the workflow. The plan lives in a record that a script prints and validates, and each boring step has a name so that a skip needs a written reason. | E, A, N | script, template | AI Agent Harness Governance p1 (takeaways 1, 2), p4 (takeaways 1 to 3), p7 (lessons 1 to 3) | BA, BD |
| L22 | A rule copied from the ground truth can make every document LOW. A post-processing rule cannot see the image: it fixes form, constants, exclusivity and defaults, never a misread character. | E, Q | review | Extraction Pipeline Patterns p6 (takeaways 1, 4, 5); Trustworthy Evaluation p7 (first case); Confidence and Review Economics p1 (takeaway 4) | A |
| L23 | Fixing the reported document is a hypothesis. The proof is every other document staying the same or better, with each regression named. | E, Q, P, D | script, review | Extraction Pipeline Patterns p1 (takeaway 1), p2 (takeaway 4); Config and Release Governance p1 (takeaway 4); AI Agent Harness Governance p7 (lesson 29) | B, AG |
| L24 | Take at least three baseline repeats, read the spread, and judge a candidate against the worst baseline run. Run an A/A control before you believe a prompt edit. | E, Q | template | Confidence and Review Economics p7 (takeaways 2, 3); Model, Cost and Latency Playbook p5 (takeaway 4); Extraction Pipeline Patterns p5 (takeaway 3) | AB |
| L25 | Run one baseline and one candidate first, audit them, and only then run three and three. A candidate that fails the first pass is a recorded negative result, not a reason to spend the other repeats. | E, Q, D | template | Confidence and Review Economics p7 (takeaway 3); Model, Cost and Latency Playbook p5 (takeaways 1, 2); BU Bugfix Workflow p3 (step 6); Extraction Pipeline Patterns p7 (takeaway 4) | |
| L26 | A swallowed failure looks like a reading error or a bad model. Count missing validator output and put it in the gates. | E, S, Q | script | Confidence and Review Economics p8 (takeaway 3); Model, Cost and Latency Playbook p4 (takeaway 3); Observability and Incident Triage p8 (takeaway 3) | Y |
| L27 | Record the number of primary fields per document and require a minimum, so that a lane that failed silently cannot be covered by the other lane. | E, Q, S | script | Model, Cost and Latency Playbook p5 (takeaway 3), p1 (takeaway 2), p8 (Case CQ) | CQ |

## Core lessons L28 to L33 (page 6: QA and evaluation)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L28 | An accuracy figure is not evidence until it names its dataset version, ground-truth hash, configuration, repeats and metric with its denominator; otherwise write "unverified". | Q, D, A | template, script | Trustworthy Evaluation p2 (identity table), p9 (rule 1 and "What to automate first") | none |
| L29 | A frozen ground-truth version is never edited (fix forward with a child version), and the system's own output never becomes ground truth. | Q, A, E | script, review | Trustworthy Evaluation p4, p9 (rules 2, 3), p7 (Case R among the one-line stories); Form and Country Onboarding p8 (Case DN); lessons file, section on reporting and evaluation semantics | DN, R |
| L30 | After every promotion of a reported case, the number of scored cells must equal the number of confirmed cells. | Q, A, E | script, habit | Trustworthy Evaluation p7 (third case), p9 (rule 7); AI Agent Harness Governance p7 (lesson 30); Config and Release Governance p5 | C |
| L31 | State the denominator every time; a rate on a zero denominator is "not defined", and missing ground truth is "unavailable", never zero. | Q, D, P | template, habit | Trustworthy Evaluation p5; Confidence and Review Economics p4 (takeaways 2, 3, 4, 5); Form and Country Onboarding p8 (takeaway 5) | DQ, W |
| L32 | Before a score from the evaluation harness is believed, compare what the harness fed the model with what production feeds it. | Q, E, S | habit, code | Observability and Incident Triage p8 (Case AU); Form and Country Onboarding p5; Model, Cost and Latency Playbook p5, p7; lessons file, section on the evaluation harness and image input | AU |
| L33 | Ask the version chain which dataset is newest; never choose it by folder name, date, sort order or recollection, and pin it in the plan with its hash. | Q, E, A | script, template | Trustworthy Evaluation p3; AI Agent Harness Governance p7 (lessons 6, 7); Form and Country Onboarding p8 (Case DP); Config and Release Governance p8 (Case AP); lessons file, section on which dataset version is the newest | AP, BI, DP |

## Core lessons L34 to L40 (page 7: SRE, DevOps and security)

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L34 | Numbers, logins and deploy order behave differently on the real database and the real environment than in local files, so test on the real path and run test suites in a clean shell. | S, E, Q | habit, script | Config and Release Governance p8 (takeaway 3, Case AL), p10 (takeaway 4); Repository Architecture and Artifact Management p8 (Incident 7); AI Agent Harness Governance p7 (lesson 22) | AL, AN |
| L35 | The running service reads the database copies of the profile and of the feature config; a form is deployed only when both are pushed and a real job has run. | S, E, N | template, habit | Config and Release Governance p3 (takeaways 2 to 4), p8 (Case AJ); lessons file, section on the config push and rollback | AJ |
| L36 | Take a backup immediately before and after the push; the diff of the two plus a real job on that environment is the proof, and printed success is not. | S, A | habit, script | Config and Release Governance p6 (takeaways 1 to 5), p10 (takeaways 3, 5), p8 (Case AK) | AK, AJ |
| L37 | A deployed config version is a permit, not a proof: read the served model from the logs and record the API build and the worker build before you blame code or config. | S, E, Q | script, habit | Observability and Incident Triage p8 (Cases Q, AS); Model, Cost and Latency Playbook p8 (takeaway 1, Case Q); Form and Country Onboarding p7 (takeaway 3); Config and Release Governance p8 (Case AS) | Q, AS |
| L38 | Before you theorise, collect the trace of one job, the original file with its hash, the deployed config snapshot and the stored result; "the model" is the tempting wrong first theory. | S, E, N | template, script | Observability and Incident Triage p2 (takeaways 1, 5), p8 (takeaway 2), p10 (takeaway 5) | Q, AU, AO |
| L39 | Report a latency with its sample size, method, window and execution contract; a missing contract means "not comparable", never "equal". | S, D, E | template, code | Observability and Incident Triage p7 (takeaways 2 to 5); Model, Cost and Latency Playbook p7 (takeaways 3 to 5) | CS |
| L40 | When a key has been committed, record the lesson and the procedure, not the value; keep keys in environment variables. | A, S | habit, review | Repository Architecture and Artifact Management p8 (Incident 3); AI Agent Harness Governance p7 (lessons 23, 25); lessons file, section on security and secrets | BG, BQ |

## Catalogue-only lessons L41 to L60 (no card)

These twenty lessons were selected out of the card set. Each was re-read in the cited page text; where the evidence is a takeaway, the page says it. They are shorter evidence than a card has: they have no "why" and "control" fields here, so the Layer column carries the cheapest layer that fits and the page named is the one to read before adopting the lesson.

| Id | Lesson | Persp | Layer | Evidence | Case |
|---|---|---|---|---|---|
| L41 | A copy is fine, an unchecked copy is not; fix the original and re-sync, never hand-edit a mirror to make a check pass. | E, S, A | script | Repository Architecture and Artifact Management p2 (takeaways 2, 3), p5 (takeaways 1, 5); lessons file, section on the config mirror and project config copies | BO |
| L42 | Know what a checker covers: a PASS speaks only about the pairs the script compares, and a check covers only what it names. Write down what each check does not cover. | Q, A, E | review, template | Repository Architecture and Artifact Management p2 (takeaway 4); Form and Country Onboarding p5 (takeaway 3), p10 (takeaway 4); AI Agent Harness Governance A4 (takeaway 3) | none |
| L43 | Two kinds of repository need two rule sets: the workspace has one branch and milestone commits, service repositories use branches and reviewed pull requests; one worktree per ticket; tag before anything destructive. | S, E | hook, habit | Repository Architecture and Artifact Management p6 (takeaways 1 to 3); lessons file, section on git and branches | BC, AR |
| L44 | Canonical decides, exact only diagnoses; filtering wrong rows on "exact" alone is a known bug pattern. | Q, E | script | Trustworthy Evaluation p5; Confidence and Review Economics A7 (row on calling a field wrong from an exact mismatch alone); lessons file, section on reporting and evaluation semantics | S |
| L45 | If the right answer can be computed from the output, write a rule instead of prompting: "leave empty if" instructions had no effect. | E | script | Extraction Pipeline Patterns p5 (takeaway 4), p6 (takeaway 3); Form and Country Onboarding p2 (takeaway 3) | AI, X, M |
| L46 | For perception problems geometry (a crop, a higher DPI) and a second reader beat wording; one coordinate can beat several hint rounds. | E | template | Extraction Pipeline Patterns p8 (takeaway 2), p4 (takeaway 4) | AC, AD, J |
| L47 | Change one thing at a time; a gain from a bundle of changes cannot be attributed. | E, Q | habit | Confidence and Review Economics p8 (takeaway 4), p7 (takeaway 1); Extraction Pipeline Patterns p7 (takeaway 2) | X |
| L48 | Prove a parameter is in effect (find it in the run log) before reading a zero; a 0.0 delta may be a dead parameter. | E, Q | habit | Form and Country Onboarding p5 (takeaway 4), p8 (Case DC), p6 (takeaway 5); Confidence and Review Economics p7 (takeaway 1), p8 (takeaway 2) | DC |
| L49 | Split LOW by who was right before choosing a lever; improving the weak reader moves the trade-off, loosening the comparator only slides along it. | E, D | template | Confidence and Review Economics p6 (takeaway 1), p5 (takeaway 3), p8 (takeaway 1) | W, S |
| L50 | Production writes belong to the user; the assistant prepares and verifies read-only. | D, A, S | review | Config and Release Governance p2 (takeaway 4), p5 (takeaway 2); AI Agent Harness Governance p7 (lesson 10) | none |
| L51 | A trace is a list of completions, not departures (start is the event time minus its duration); a job can be "done" with null fields after a swallowed segment failure. | S | habit | Observability and Incident Triage p5 (takeaways 1, 4), p9 (takeaway 2) | Y |
| L52 | Do not overwrite evidence: label every output, copy before rerunning, keep scratch files out of the evidence folder. | A, Q, E | habit, template | AI Agent Harness Governance p7 (lesson 31), p8 (Cases BL, BN) | BL, BN |
| L53 | A cloud-sync client can write old file versions over new ones; keep the workspace outside synced folders and commit by explicit path. | S, N, A | habit | Repository Architecture and Artifact Management p8 (Incident 1); AI Agent Harness Governance p7 (lesson 32); lessons file, section on workspace location | BJ |
| L54 | Read the ground truth before writing the schema; a schema derived from the key row cannot hold a field the ground truth lacks. | E, N | habit, script | Form and Country Onboarding p2 (takeaways 1, 2), p4 (takeaway 1) | none |
| L55 | A hardcoding is a default that answers the first project's question: pass every choice explicitly; graduating, renaming or splitting touch many stores, so list the touch points first. | E, N, Q | review, template | Form and Country Onboarding p5 (takeaways 1, 2, 5), p8 (takeaway 4) | DD, DE, DF |
| L56 | Reopen the source image for every mismatch before deciding which side to fix. | E, N, Q | habit | Form and Country Onboarding p8 (takeaways 1, 2), p10 (takeaway 3), p4 (takeaway 5) | DA, DN |
| L57 | The stop rule is computed by code from the journal; read the rule from the code, and a stop that depends on the reading needs a written reason. | E, Q, A | script | Form and Country Onboarding p6 (takeaways 1 to 5), p8 (takeaway 3) | DO, DH |
| L58 | An unknown model name silently takes the default path; verify that effort is applied and re-check every role after a routing change. | E, S | script, habit | Model, Cost and Latency Playbook p4 (takeaways 1, 2, 5), p8 (Cases AY, CI) | AY, CI |
| L59 | Screening ranks noise and retries as well as accuracy; read blank-field behaviour separately; a model swap shifts separators and wording. | E, Q | template | Model, Cost and Latency Playbook p8 (takeaways 2, 4; Cases CN, CO, T) | CN, CO, T |
| L60 | The repository does not record cost per document; count calls per document and label any price figure ILLUSTRATIVE. | D, P | template | Model, Cost and Latency Playbook p1 (takeaway 4), p6 (takeaways 1 to 5) | none |

Notes on the catalogue-only rows:
- L41 and L53 are two sides of the same hazard (a file that is not what you believe it is); L53 is the incident, L41 the control for copies.
- L45 and L19 are linked: the lever ladder says "cheapest first", L45 says that when the answer can be computed, the rule is the cheapest lever (tension D12, page 8).
- L57 is the code reading behind L17; do not quote the shorter stop-rule forms of other packages (tension D1).
- L46 and L20 should be read with the crop guidance of tension D3 on page 8: adjust the one edge that misses, then check every layout.

## Which lessons to read for which symptom

| Symptom | Start with | Then |
|---|---|---|
| A number looks wrong or changed | L28, L31, L33 | L29, L44, L48 |
| A fix passed the reported document | L23 | L24, L25, L30 |
| Many values empty on one layout | L20 | L46, L22 |
| A model change gave a strange result | L37 | L58, L59, L27, L26 |
| A push or deploy is about to happen | L05, L35, L36 | L06, L34, L50 |
| A BU report arrived | L15, L38 | L10, L16, L51 |
| Wording of a message or ticket comment | L13, L12 | L14, L16, L60 |
| A rule is not followed by an agent or a person | L21, L07, L08 | L42, L52 |
| A copy or a note disagrees with the original | L41, L18, L01 | L53, L42 |
| A key, a value or a note may have leaked | L02, L40 | L18, L53 |

## Lessons by control layer

The layer is the cheapest one that can enforce the lesson, as named on the card or here. A lesson may list two layers; it appears under each.

| Layer | Lessons |
|---|---|
| Habit | L03, L10, L14, L15, L18, L19, L30, L31, L32, L34, L35, L36, L37, L40, L43, L47, L48, L51, L52, L53, L54, L56, L58 |
| Template | L01, L02, L03, L04, L05, L07, L09, L10, L11, L12, L13, L14, L15, L16, L17, L19, L20, L21, L24, L25, L28, L31, L33, L35, L38, L39, L42, L46, L49, L52, L55, L59, L60 |
| Script | L01, L08, L17, L21, L23, L26, L27, L28, L29, L30, L33, L34, L36, L37, L38, L41, L44, L45, L54, L57, L58 |
| Hook | L43 |
| Review | L02, L05, L06, L08, L13, L16, L18, L22, L23, L29, L40, L42, L50, L55 |
| Code (service or harness change) | L32, L39 |

Only one catalogue lesson (L43) names a hook as its main layer; the hook layer is mostly a property of the agent harness package (page 2 of this anthology and AI Agent Harness Governance p5).

## Page key: the exact titles behind the page numbers

Package short names are the part of the Home title before the colon. Only the pages cited on this page are listed.

| Package | Page | Exact title |
|---|---|---|
| Repository Architecture and Artifact Management | 1 | 1. Why a Multi-Component Repo Feels Overwhelming |
| | 2 | 2. Core Idea: Every Artifact Has One Owner, One Home and One Checker |
| | 5 | 5. One Source of Truth and Drift Checks |
| | 6 | 6. Git Strategy for Two Kinds of Repositories |
| | 7 | 7. Privacy by Layout |
| | 8 | 8. Case Studies: Incidents That Shaped the Layout |
| Confidence and Review Economics | 1 | 1. Why Confidence Is a Business Question |
| | 2 | 2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee |
| | 4 | 4. The Four Outcomes and the Metrics That Describe Them |
| | 5 | 5. From Metrics to Review Workload and Risk |
| | 6 | 6. What Drives LOW: A Root-Cause Taxonomy |
| | 7 | 7. Changing Confidence Safely |
| | 8 | 8. Case Studies: Numbers That Moved |
| | A7 | Appendix G: Common Mistakes |
| Extraction Pipeline Patterns | 1 | 1. Why Tuning an Extractor Goes Wrong |
| | 2 | 2. Core Idea: Pull the Cheapest Lever First and Measure Every Document |
| | 4 | 4. Regions, Crops and Resolution |
| | 5 | 5. Prompts and Hints: What Works and What Does Not |
| | 6 | 6. Post-Processing Rules: The Deterministic Lever |
| | 7 | 7. The Escalation Loop: Seeing What the Model Sees |
| | 8 | 8. Case Studies: Levers That Worked, Failed or Shipped Nothing |
| Config and Release Governance | 1 | 1. Why Config Changes Hurt More Than Code Changes |
| | 2 | 2. Core Idea: Every Change Has a Source, a Gate and a Way Back |
| | 3 | 3. The Config Layers and What Each One Needs |
| | 5 | 5. The Release Workflow: Gates from Scope to Close |
| | 6 | 6. Pushing Config Safely: Backup, Dry-Run, Read-Back |
| | 7 | 7. Rollback and Its Honest Limits |
| | 8 | 8. Case Studies: Surprises We Met on the Way to Production |
| | 10 | 10. Minimum Version You Can Adopt Tomorrow |
| Observability and Incident Triage | 1 | 1. Why Triage Takes Days When It Should Take Minutes |
| | 2 | 2. Core Idea: Evidence Before Theory |
| | 5 | 5. Reading a Trace: Timelines, Latency and Red Flags |
| | 7 | 7. Latency and the Execution Contract |
| | 8 | 8. Case Studies: Incidents and What the Evidence Showed |
| | 9 | 9. Live Demo: The Trace Triage Demo Repo |
| | 10 | 10. Minimum Version You Can Adopt Tomorrow |
| AI Agent Harness Governance | 1 | 1. Why Instructions Alone Do Not Make an Agent Follow a Workflow |
| | 2 | 2. Core Idea: Layers of Control and What Each One Can Enforce |
| | 4 | 4. The Checklist as a State Machine |
| | 5 | 5. Hooks, Approvals and Privacy Rules |
| | 6 | 6. Testing the Harness Itself |
| | 7 | 7. Lessons from Running Agents on Real Tickets |
| | 8 | 8. Case Studies: When the Agent Took a Shortcut |
| | A4 | Appendix D: Control Catalogue |
| Model, Cost and Latency Playbook | 1 | 1. Why Model Choice Becomes Guesswork |
| | 2 | 2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes |
| | 3 | 3. The Model Roles in the Pipeline |
| | 4 | 4. How Reasoning Models Are Called: Effort, Budgets and Routing |
| | 5 | 5. Evaluating a Model Change |
| | 6 | 6. Cost and Call Counts |
| | 7 | 7. Latency, Concurrency and the Execution Contract |
| | 8 | 8. Case Studies: Model Changes That Paid Off, Failed or Surprised |
| Form and Country Onboarding | 2 | 2. Core Idea: Ground Truth First, Then Schema, Then Levers |
| | 4 | 4. Ground Truth and Schema Derivation |
| | 5 | 5. Auditing for Hardcodings |
| | 6 | 6. Iteration, Journals and the Stop Rule |
| | 7 | 7. A Second Country and Classification: What Changes |
| | 8 | 8. Case Studies: Onboarding Surprises |
| | 10 | 10. Minimum Version You Can Adopt Tomorrow |
| Contract Changes and Stakeholder Communication | 1 | 1. Why Right Values Still Get Rejected |
| | 3 | 3. Accuracy, Contract or Defect: Choosing the Track |
| | 4 | 4. Design Options and Blast Radius |
| | 5 | 5. Mechanics: How a List Field Reaches the Consumer |
| | 6 | 6. Decisions to Record and Who Makes Them |
| | 7 | 7. The Message Set: Jira, PM, BU, Manager |
| | 8 | 8. Case Studies: Contract and Communication Cases |
| BU Bugfix Workflow | 3 | 3. The Ticket Lifecycle |
| | 4 | 4. Stopping Repeat Bugs and BU Blame |
| Trustworthy Evaluation | 2 | 2. Core Idea: A Number Needs an Identity |
| | 3 | 3. The Data Layers |
| | 4 | 4. Ground Truth Governance |
| | 5 | 5. Metrics and Denominators |
| | 6 | 6. The Experiment Protocol |
| | 7 | 7. Case Studies: Three Numbers That Lied |
| | 9 | 9. Minimum Version You Can Adopt Tomorrow |

The two oldest packages (BU Bugfix Workflow and Trustworthy Evaluation) have no Key takeaways lists; their pointers name a step, a section, a rule or a case instead. Time-sensitive counts (tests, steps, rules, set sizes) are not repeated here; read them, with their "at the time of writing" wording, on the cited page.

## Key takeaways

1. Sixty lessons, forty with cards: L01 to L40 keep the card wording; L41 to L60 are shorter and need the cited page.
2. Every lesson has a pointer to a package and page; a case letter means a story exists, "none" means a rule or takeaway only.
3. Four pointers of the research fact sheet were wrong and are corrected above; if a cited page disagrees with this table, the page wins.
4. Use the symptom table to find the lesson, and the layer table to see where a team already has controls and where only habits.
5. The catalogue adds no new evidence and invents no numbers; the stop rule and crop guidance are stated once, on page 8.

---

Related: [[1. How to Use This Anthology]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix E: Decision Checklists]] | [[Appendix H: Package Index and Reading Paths]]

Navigation: Previous: [[Appendix C: Tool and Command Index]] | [[Home]] | Next: [[Appendix E: Decision Checklists]]
