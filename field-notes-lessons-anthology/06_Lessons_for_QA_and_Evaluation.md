# 6. Lessons for QA and Evaluation

Navigation: Previous: [[5. Lessons for AI Engineers]] | [[Home]] | Next: [[7. Lessons for SRE, DevOps and Security]]

---

**Time:** 5 minutes.
**Say this:** "If you evaluate, your job is to say whether a number can be trusted. Six lessons do most of the work: a number carries its identity, ground truth is versioned and never labelled by the system, a regression test must score something, every rate shows its denominator, the harness must feed the model what production feeds it, and the newest dataset version comes from a chain, never from memory. Each one is a control you can start tomorrow, and each one has a case behind it."

## Who this chapter is for

Main reader: QA and evaluators (perspective Q). Secondary readers: directors and auditors who must decide whether to believe a number, and AI engineers who read the experiment results. The cards follow the five-field format of [[1. How to Use This Anthology]]. Cards L28 to L33 are in this chapter; L34 to L40 are in [[7. Lessons for SRE, DevOps and Security]].

Two evaluation habits that also concern engineers (compare with the worst baseline run, name every document that got worse) are lessons L23 and L24 in [[5. Lessons for AI Engineers]].

## The six cards at a glance

| Id | Lesson in one line | Control layer | Case |
|---|---|---|---|
| L28 | A number carries its identity or it is "unverified" | template, script | none |
| L29 | Ground truth is versioned and frozen; the system never labels itself | script, review | DN, R |
| L30 | A regression test that scores zero fields can never fail | script, habit | C |
| L31 | Every rate shows its denominator and its count | template, habit | DQ, W |
| L32 | The harness input must equal the production input | habit, script | AU |
| L33 | The newest dataset version is a lookup in the chain, not a memory | script, template | AP, BI, DP |

## L28. A number needs an identity

- **Lesson.** An accuracy figure is not evidence until it names its dataset version, ground-truth hash, configuration, repeats and metric with its denominator; otherwise write "unverified".
- **Why.** Two runs differ in many inputs. In the demo of the cited package (SIMULATION) the same predictions score 0.77 on one ground-truth version and 0.9667 on the next, because one title was wrong on every row; without the hash nobody could tell.
- **Control (template, then script).** Write the identity line next to every number (a run record). The first thing to automate is to store the ground-truth hash with every run and to refuse to compare runs whose hashes differ.
- **Evidence.** Package "Trustworthy Evaluation", page "2. Core Idea: A Number Needs an Identity" (identity table); page "9. Minimum Version You Can Adopt Tomorrow", rule 1 and the list "What to automate first".
- **Perspective.** Q (main); D, A.

## L29. Ground truth is versioned; the system never labels itself

- **Lesson.** A frozen ground-truth version is never edited (fix forward with a child version), and the system's own output never becomes ground truth.
- **Why.** If ground truth can change silently, every past number is unverifiable. A ground truth written from the documents by a reviewer is a model of the document: in one form the few mismatches were its own errors (Case DN, from an older note). When frozen and reviewed truth disagree on one document, the owner's truth is recorded and the frozen file stays untouched (Case R).
- **Control (script, review).** A tool rebuilds the file from the parent plus change records with an exact cell count per change; a version can freeze only when every change is confirmed by the business or by an owner rule, never by the pipeline's own answer. Then reopen the source image for every mismatch before deciding which side is wrong.
- **Evidence.** Package "Trustworthy Evaluation", page "4. Ground Truth Governance" (rules the code enforces, key takeaways) and page "9. Minimum Version You Can Adopt Tomorrow", rules 2 and 3; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", Case DN (the page notes it comes from an older note and is not re-verified); the repository lessons file, section on reporting and evaluation semantics (pseudo ground truth needs the same visual check). Case R is in the one-line stories of "7. Case Studies: Three Numbers That Lied" of the same Trustworthy Evaluation package.
- **Perspective.** Q (main); A, E.

## L30. A regression test that scores zero fields can never fail

- **Lesson.** After every promotion of a reported case, the number of scored cells must equal the number of confirmed cells.
- **Why.** In Case C the form's evaluation policy skipped the two fields the business had confirmed, so the case passed on the broken build and on the fix while scoring zero fields. It could never fail, so it protected nobody.
- **Control (script, habit).** The promotion tool refuses a confirmed field that the policy skips; the release procedure checks the number of fields evaluated; and the reviewer reads the scored count in every pass. A regression test needs its own regression test: it must show a miss on the old build.
- **Evidence.** Package "Trustworthy Evaluation", page "7. Case Studies: Three Numbers That Lied" (the third case) and page "9. Minimum Version You Can Adopt Tomorrow", rule 7; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 30 (evidence class Test); package "Config and Release Governance", page "5. The Release Workflow: Gates from Scope to Close". Case C.
- **Perspective.** Q (main); A, E.

## L31. Every rate shows its denominator and its count

- **Lesson.** State the denominator every time; a rate on a zero denominator is "not defined", and missing ground truth is "unavailable", never zero.
- **Why.** Escaped HIGH-wrong over all rows and over HIGH rows are different numbers. On a small set one document moves a percentage a lot: with 12 marked documents one document is 8 points. In Case W the false-alarm share of the review queue fell from about 70 to about 10 percent while HIGH precision stayed flat, a result that accuracy alone could not show.
- **Control (template, habit).** Keep one metric dictionary with the denominator beside each definition, put the set size next to every percentage, and compute the LOW rate per form-field pair with the LOW count shown. Small strata (Case DQ) make gates coarse: say so.
- **Evidence.** Package "Trustworthy Evaluation", page "5. Metrics and Denominators"; package "Confidence and Review Economics", page "4. The Four Outcomes and the Metrics That Describe Them", takeaways 2, 3, 4 and 5; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", takeaway 5.
- **Perspective.** Q (main); D, P.

## L32. The harness input must equal the production input

- **Lesson.** Before a score from the evaluation harness is believed, compare what the harness fed the model with what production feeds it.
- **Why.** In Case AU a small mark was read as null in the harness and correctly in production. The harness wrapped images as 72-dpi PDF and production passes the raw uploaded bytes, so the harness rendered pages about 1.33 times larger. Scores did not transfer.
- **Control (habit, then code).** Compare the page-size line in both traces first; then fix the harness to send the original bytes at the production page size. List "harness parity" as an audit line when a form is onboarded.
- **Evidence.** Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Case AU; package "Form and Country Onboarding", page "5. Auditing for Hardcodings" (the harness-parity row and the Case AU note); package "Model, Cost and Latency Playbook", pages "5. Evaluating a Model Change" and "7. Latency, Concurrency and the Execution Contract" (rows on image bytes); the repository lessons file, section on the evaluation harness and image input.
- **Perspective.** Q (main); E, S.

## L33. The newest dataset version is a lookup, not a memory

- **Lesson.** Ask the version chain which dataset is newest; never choose it by folder name, date, sort order or recollection, and pin it in the plan with its hash.
- **Why.** After a new frozen version, pins and constants named the older set for weeks (Case DP). A release copy of the ground truth lacked later fields, so correct output scored wrong (Case AP). A swapped pin format blinded the check that should have caught it (Case BI).
- **Control (script, template).** List the chain with the dataset-version tool and run the newer-frozen check before a plan is accepted; record `<dataset>:<version>` and the hash in the plan; after each new frozen version search for the old name. A pinned older version needs a recorded decision.
- **Evidence.** Package "Trustworthy Evaluation", page "3. The Data Layers" (newest version rules); package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 6 and 7; package "Form and Country Onboarding", page "8. Case Studies: Onboarding Surprises", Case DP; package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AP; the repository lessons file, section on which dataset version is the newest.
- **Perspective.** Q (main); E, A.

## How the six fit together

```mermaid
flowchart LR
  A["L33 Pick the dataset from the chain"] --> B["L29 Ground truth frozen, confirmed by business"]
  B --> C["L32 Harness input equals production input"]
  C --> D["L28 Run record with identity"]
  D --> E["L31 Rates with denominator and count"]
  E --> F["L30 Regression pack scores what it confirms"]
```

Read it from left to right when you prepare an evaluation, and from right to left when a number surprises you: did the pack score anything, which denominator is this, what is the identity, did the harness differ, is the truth confirmed, was this the newest set.

## What to ask in your next review

| Question | Lesson |
|---|---|
| Which ground-truth version and hash is this? | L28, L33 |
| Who confirmed the expected value: the business, an owner rule, or the system? | L29 |
| How many cells did the regression pack score? | L30 |
| Over which denominator, and how many rows? | L31 |
| Did the harness feed the model what production feeds it? | L32 |

## Key takeaways

1. A number without its identity is "unverified"; store the ground-truth hash with every run and refuse to compare different hashes.
2. Ground truth is versioned, frozen versions are fixed forward, and the system's own output is a probe, not truth.
3. A pass must score what it claims to protect: scored cells equal confirmed cells.
4. Put the denominator and the count next to every rate; small sets need the set size.
5. Harness parity and dataset pins are lookups and comparisons, not memories.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[7. Lessons for SRE, DevOps and Security]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix D: Lesson Catalogue]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[5. Lessons for AI Engineers]] | [[Home]] | Next: [[7. Lessons for SRE, DevOps and Security]]
