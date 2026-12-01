# 5. Planning and Experiments: Levers, Gates and Staged Repeats

Navigation: Previous: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[Home]] | Next: [[6. Stopping Repeat Bugs and BU Blame]]

---

**Time:** 7 minutes.
**Say this:** "Once we know the cause, we write the plan before we spend a single model call, and a person approves it. We pull the cheapest lever first. We test on a frozen dataset, the same version for both arms. We run one baseline and one candidate first, and only if that first pass improves do we pay for the full repeats. Then ten gates decide, measured against the worst baseline run, and we name every document that got worse even when the average went up."

## Phase 1: decisions, plan, approval

| Step | What it does |
|---|---|
| p1_decisions | Record every consumer-facing or BU-facing choice with `case.py decide` (empty value, type change, stored jobs, which branch continues) |
| p1_plan | Write the plan: `case.py plan <TICKET> --variants ... --documents ... --repeats <n> --gates ... --approver <name>` |
| p1_approval | The user approves: `case.py plan <TICKET> --approved-by <name>`, then `case.py step <TICKET> p1_approval done` (an `[approval]` step) |

The validator reports a problem when MLflow runs are recorded while the plan step is pending and the plan is empty; a separate rule refuses `p1_plan` marked done with an empty plan, and a third refuses an approval step marked done without `approved_by`. The plan states, before any run: documents run (n of N), how many ground-truth rows have a value for the target field (k), which promoted BU cases of the same form exist, repeats, gates and the pinned dataset version.

## Lever order: cheapest first

| Order | Lever | Typical cost of being wrong (series guidance) |
|---|---|---|
| 1 | Prompt or hint wording | Low, but whole-page wording can move other fields |
| 2 | Postprocess rule | Low and deterministic |
| 3 | Crop, region, DPI | Config only, but a band can fail on another layout |
| 4 | Second lane | More latency |
| 5 | Model or effort | Largest blast radius and cost |
| 6 | Code | Needs unit tests and a defect-style review |

Free checks come first (logs, config diff), then a one-document smoke, then the full set. Tickets on the same form are bundled into one experiment. Code changes never ride in a config PR. The series "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the levers.

## The escalation loop (accuracy track)

Trigger: the field still fails after the second lane, a higher DPI and two hint attempts. Stop guessing at wording. The loop runs at most 3 rounds and the user is told at the start of each round.

| Step | What happens |
|---|---|
| View | Run a control arm and a diagnostic arm, at least 8 runs per arm, on the BU document; read the failure class and then the raw listing: where the model's own listing differs from the control answer. Write one hypothesis without values. |
| Adjust | Change one thing in the hint, in general wording only (a hint that names this document is overfitting). Keep the hint in a file and record its hash. |
| Predict, one pass | Run each candidate once, a single batch of 8 runs on the BU document, no replication yet. A result that is not clearly better than the same-session baseline is dropped. |
| Audit, then extras | Only an improved candidate gets this: read the improved runs, check the wording for document-specific text, write down what you expect to regress; then extra repeats and the same arm on 5 release documents of the form, 8 runs each. |
| Repeat or stop | Still failing or regressing: another round. After 3 rounds, or when the cause is outside wording, stop and record a negative result. |

The tool is `field_diagnostic_probe.py` (its minimum repeats per arm is 8, verified in the code). The diagnostic field is a viewing aid: it is injected in memory, never shipped, never part of a prediction or a profile. A probe pass is a hypothesis, not a fix: any shipped change still needs the normal plan, the A/B, the gates and the BU pack.

Three lessons are recorded in the agent file, with counts:
- Case GA: the same hint scored 15 of 16 in one session and 6 of 16 in a later one. A candidate and its baseline are only comparable in the same session, back to back.
- Case GB: appending one sentence to a winning hint removed the win. Change one thing at a time and keep every hint file.
- Case GC: a hint reached 15 of 16 on the BU document while a release document fell from 8 of 8 to 0 of 8 on a whitespace-only difference. A BU pass with a regressing release document is not effective.

## Dataset identity

The plan names a dataset version; it never says "latest".

1. `dataset_version.py list --dataset-dir <dataset>` shows versions, status, parent and tickets.
2. If a newer version exists than the one the plan or the official release pins, ask the user: the pinned one, the newest frozen one, or a draft for a probe only. A draft is never gate evidence.
3. Baseline and candidate use the same version. Pin it with `case.py plan <T> --dataset-version <dataset>:<version>`; the plan is saved, and if a newer frozen version exists the command prints a warning (it does not refuse). `case.py validate` then fails until the choice is recorded with `case.py decide <T> dataset_version ...`, and it fails again if a newer frozen version appears later and no decision exists.
4. A single BU image is a separate case study, not the benchmark.

Case BI is why: the "newest dataset" had been chosen by name, date or memory, and a changed pin format blinded the check. The series "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" covers frozen data.

Two counts go into every plan: documents with ground-truth rows (run only those, not the whole input folder) and rows with a non-empty target value. If that count is 0, the run proves only no regression on blanks and says nothing about recall, and the plan says so.

## Staged repeats

```mermaid
flowchart TD
  A[Plan approved] --> B["Run 1 baseline and 1 candidate, same session, interleaved"]
  B --> C{"First pass improves and no obvious gate failure?"}
  C -->|no| D["Stop: negative result, next lever"]
  C -->|yes| E["Audit: outputs real, no document-specific wording, expected regressions written down"]
  E --> F["2 extra repeats each: 3 and 3 in total"]
  F --> G["Gates against the worst baseline run, per-document check, BU pack pass"]
  G -->|pass| H[Fix branch and PR]
  G -->|fail or inconclusive| I["Next lever, owner-accepted trade-off in writing, or measure more"]
```

The rule applies to all tracks, probe and A/B. Never launch the 3 and 3 automatically. At the time of writing the checklist step titles p2_baseline and p2_candidate still say "3 repeats"; the agent file is the procedure and the titles are older text (the same drift as Case BF).

ILLUSTRATIVE: a candidate that fails an obvious gate in the first pass saves four further runs; one that improves target recall is audited before the other four are bought.

## Running the experiment

| Rule | Why |
|---|---|
| Set the project id, `OCR_EVAL_TICKET=<ticket>` and `OCR_EVAL_CASE_ROLE=baseline` or `candidate` for every run; leave the cloud profile unset | Runs are found by ticket later; a set profile once let a test suite reach the real service (Case AN) |
| Add run ids with `case.py update <T> --run <id>` | The record points to the runs |
| Name the dataset-version label of every new run | The arm can be found later |
| Look in MLflow before rerunning an earlier arm; never in scratch folders | Scratch folders are cleaned; rerun only if the arm is missing or its dataset, code or config differs |
| Send the original bytes at production page size | The harness once rendered larger images than production (Case AU) |
| Service A/B: develop against the fix in a throwaway worktree, through the matrix runner | The same code path as the service |

## The ten gate clauses

Gates are measured against the worst baseline run, so normal noise is not mistaken for improvement. At the time of writing the agent file lists these clauses:

| # | Clause |
|---|---|
| 1 | Target recall not lost |
| 2 | Blank false positives not higher |
| 3 | Accuracy and HIGH precision not lower |
| 4 | HIGH coverage drop at most 2 points |
| 5 | Overall delta at least -0.2 points |
| 6 | Escaped HIGH-wrong not higher |
| 7 | Regressions within noise (the spread of the baseline repeats, an A/A check) |
| 8 | Latency p95 at most 25 percent higher |
| 9 | Retries at most 5 percent |
| 10 | No failed documents |

The values are the team's choices. The PH project keeps its own `gates` in its profile. Record the outcome with `case.py step <T> p2_gates done --reason "<verdict, named regressions>"`. A failed gate means the next lever or an owner-accepted trade-off in writing; inconclusive means measure more.

## Read in this order

1. The target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips.
2. The whole form: canonical accuracy and escaped HIGH-wrong.
3. Collateral against the baseline spread (the A/A check, Case AB: rewording an unrelated row moved a count by itself).
4. Latency mean and p95, retries, failures.
5. The per-document list: name every document whose target field got worse, even when the aggregate improved (Case AG). An accepted regression becomes a recorded decision and is written into the PR description and the BU message in calm, factual wording.
6. The BU-case pass, read separately: no promoted case may get worse on its confirmed fields (page 6).

## The other tracks

Defect track: failing then passing tests, one end-to-end run on the BU document, a small regression sample (5 documents per affected form); repeats only for the model-dependent parts. Contract track: the design options and consumer decisions from page 4, then the A/B on the official release plus a response-shape check against the real result endpoint.

## Key takeaways

1. Decisions and the plan are written and approved before any model call; the validator refuses runs without a plan.
2. Cheapest lever first; free checks, then one document, then the full set.
3. One dataset version for both arms, named in the plan, never "latest" (Case BI).
4. One baseline and one candidate first; the three-and-three only after an audited improvement (Cases GA, GB, GC).
5. Ten gate clauses against the worst baseline run, plus a per-document list and a separate BU-case pass (Case AG).

---

Related: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Appendix E: Decision and Approval Rules]]

Navigation: Previous: [[4. Evidence First: Intake, Trace, Original and Parity]] | [[Home]] | Next: [[6. Stopping Repeat Bugs and BU Blame]]
