# 7. Changing Confidence Safely

Navigation: Previous: [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[Home]] | Next: [[8. Case Studies: Numbers That Moved]]

---

**Time:** 10 minutes.
**Say this:** "A confidence change has two ways to fail: it does not help, or it helps one field and quietly hurts others. The cure for both is the same: one change, a baseline that has a measured spread, a first cheap pass before the expensive one, and gates that are written down before we look at the result. When we change the validator itself, we screen it cheaply before we pay for a full run."

## The flow

```mermaid
flowchart TD
  H[One hypothesis, one lever, one category] --> W{Is the change really in effect?}
  W -->|no| H
  W -->|yes| B[Baseline run and candidate run, same session, same contract]
  B --> F{First pass improves and no obvious gate failure?}
  F -->|no| N[Record a negative result, next lever]
  F -->|yes| A[Audit the first pass: outputs real, no document-specific wording, expected regressions written down]
  A --> R[Extra repeats: 3 baseline and 3 candidate in total]
  R --> G[Gates against the worst baseline run, spread of baseline repeats as noise]
  G --> D[Per-document check: name every field or document that got worse]
  D --> V{Verdict}
  V -->|pass| P[Ship, then verify on real jobs]
  V -->|fail| X[Another lever, or an owner-accepted trade-off in writing]
  V -->|inconclusive| M[Measure more]
```

## Rule 1: one change at a time

The UAT confidence workflow states it as one falsifiable hypothesis, one intervention category and a comparable baseline. The evidence pattern suggests the first lever:

| Evidence pattern | First lever |
|---|---|
| Spacing, punctuation, era representation | Deterministic post-processing |
| Wrong interpretation, unclear location | Field hint or prompt |
| Small handwriting, table, region failure | Segmentation or region |
| Valid only in one form, layout or option | Schema or routing rule |
| Primary and validator systematically disagree | Validator, profile or field scope |
| Missing confidence, document type or validator output | Deployment or data-quality fix |

Two reasons to stay strict. A wording change to a whole-page prompt regenerates the whole output, so unrelated fields can flip (page 6, cause 9). And a configuration change can be silently inactive (cause 10): prove it took effect in the run log or with a probe before you read a zero difference as a result.

## Rule 2: know the noise before you claim a difference

Language-model runs are not deterministic, even at temperature zero. The repository documents the following measurements; none is a rule of nature.

| Measurement | Value | Source and scope |
|---|---|---|
| Cells that change between repeats, validator-only, stronger validator | 17 of 2,662 | One screening, 3 repeats |
| Same, current cheaper validator | 228 of 2,662 | Same screening |
| Same, a cheap model of another family | 201 of 2,662 | Same screening |
| Self-disagreement between repeats, saved arms | about 11.9 percent of cells (cheaper validator), about 5.8 percent (another cheap model) | Offline analysis of earlier arms, a different cell set |
| Fields that differ between two develop repeats | 5 fields on one form | Request-form notes: "judge any change against 3 develop repeats, not one" |
| Disagreeing cells between primary and validator in two baseline repeats | 232 to 252 per repeat (in-scope cells with ground truth, 64 to 65 documents) | Case W handoff |
| LOW rate of the candidate in 3 full runs | 3.45 percent in each | Case W |

The repository does **not** record a numeric noise threshold for LOW rate or escaped HIGH-wrong (unverified for other forms). How to measure it yourself:

1. Run the **baseline** at least three times, in the same session and in the same order as the candidate (interleaved: baseline, candidate, baseline, candidate).
2. For every metric, take the **minimum to maximum across the baseline repeats**. That band is your first estimate of noise.
3. For cells, compare **per-cell majority** across repeats, and list the cells that flip between repeats. A change smaller than the band, or limited to flipping cells, is not evidence.
4. Keep the counts. With about 2,600 rows one row is about 0.04 points; with 12 marked documents one document is 8 points.
5. Without an A/A repeat a change cannot be called noise or signal. One contract-track change showed small shifts in LOW and HIGH-wrong counts across a 4,576-cell run on the fix branch; with no A/A run, the repository states that it was not proven to be noise (Case F).

## Rule 3: stage the repeats (1 + 1, then 3 + 3)

| Stage | What you run | Why |
|---|---|---|
| First pass | One baseline and one candidate, same session, interleaved | Cheap. Stops a candidate that does not help or obviously fails a gate |
| Audit | Read per-document flips; confirm the outputs are real; write down expected regressions; confirm no document-specific wording | Prevents tuning to the test set |
| Extra repeats | Two more of each, so 3 baseline and 3 candidate | Gives the spread for the "within noise" gate. Never start automatically |

If the first pass shows no improvement or an obvious gate failure, stop and record it as a negative result. A negative result with run identifiers is a deliverable: it keeps the next person from repeating it.

## Rule 4: the gates (verified)

The repository applies these gates to a candidate against the **worst baseline run**. They are documented in the metrics guide and applied in the bug-fix workflow.

| Gate | Statement |
|---|---|
| Target | Target recall not lost |
| Blank false positives | Not higher |
| Quality | Accuracy and HIGH precision not lower |
| Automation | HIGH coverage drop at most 2 points |
| Overall | Overall delta at least -0.2 points |
| Silent errors | Escaped HIGH-wrong not higher |
| Collateral | Regressions within baseline noise |
| Latency | p95 at most +25 percent |
| Reliability | Retries at most 5 percent; no failed documents |

Failed gate: choose another lever, or the owner accepts the trade-off in writing. Inconclusive: measure more. Also read the regression pass for earlier BU-reported cases separately: no promoted case may get worse on its confirmed fields. The condition-summary tool has absolute defaults for a finished condition (page 5); the repository does not record why those numbers were chosen.

## Rule 5: an execution contract for latency

Latency is comparable only with an identical contract: primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. Otherwise report "not comparable". Two repository rules follow:

- Concurrency above one is load evidence, not a baseline. In validator-only and matrix runs the owner's rule is concurrency 3 and never 6 (a second-lane profile hung at 6).
- Screening latency (for example 6 documents in parallel on a shared proxy) is rough. Take the latency gate from the full arms.

## Rule 6: on-board a new validator in three steps

A validator change is a configuration change plus, in one case, a small code change. Screen cheaply first.

| Step | What | Output | Decision |
|---|---|---|---|
| 1. Validator-only run | The production validator call, same bundle and service class, no primary, no confidence; frozen documents (71 in Case W); 3 repeats; effort set explicitly | Accuracy against ground truth, self-consistency, pairwise "A right, B wrong" cells, rough latency | Keep the best one or two |
| 2. Offline pairing | Pair existing primary outputs with the validator-only outputs and compute the labels | Predicted LOW rate, HIGH precision, escaped HIGH-wrong | Pass the gates on paper, or stop |
| 3. Full arms | Primary plus validator, 3 baseline and 3 candidate runs, plus the BU-case pass | The real confidence outcome and the latency gate | Gates, then owner decision |

Notes from the validator comparison:

- In Case W the simulation predicted a LOW rate of 3.7 percent, and the full arm gave 3.45 percent. The simulation also reproduced two earlier real arms within noise, so it is a valid cheap screen. It does not replace the full arm for latency and retries.
- The first screening ran the stronger models at their default effort, because the routing list in the service did not know the new model family: the effort parameter was never sent. Check the family routing and the effort before you trust a screening number.
- A validator that fills a default into a blank box creates false LOW rows (page 6, cause 5). Read blank boxes separately in the pairwise comparison.
- After the code is merged, the deployed feature-configuration items must be updated per environment, and a real job must confirm the validator model that ran. The deployed item overrides the bundled profile.

## Rule 7: record everything that makes the number repeatable

| Record | Why |
|---|---|
| Hypothesis, lever, category, expected effect | A result without a hypothesis cannot be interpreted |
| Dataset version, document count, repeats, session | Numbers move with the dataset |
| Validator model, reasoning effort, configuration hash, which comparator produced the labels | The service comparator and the experiment scorer differ (page 3) |
| Run identifiers for baseline and candidate | Look in the experiment tracker before you rerun |
| Counts for every rate, per form-field pair | Denominators and tiny-n |
| Gate table with named regressions | The verdict is auditable |
| Decisions and who accepted which trade-off | Appendix A has the template |
| Execution contract next to every latency number | Otherwise "not comparable" |

## Trade-offs owners accepted (documented examples)

Each was recorded as a decision and written into the change description. None is a recommendation for your project.

| Case | What got worse | What was gained |
|---|---|---|
| Case J (second-lane crop for a hand-drawn mark) | Maximum HIGH-wrong 16 against 15 in the baseline | The target mark read correctly 3 of 3 |
| A second-lane change for two receipt-table fields | p95 latency +32 percent in one arm (gate 25); 7 non-target cells worse against 4 better by majority | The target cells read correctly in every run |
| Case R (reviewed truth against frozen truth) | One release document counts as a regression against the frozen ground truth | A reading the owner confirmed; ground truth not edited |
| A second-lane fix for a checkbox group on a medical certificate form | One document (printed layout) regresses | Target reads improved in the probe; other cells within A/A noise |
| Case I (intermittent suffix defect) | Evidence of 0 of 60 after against 2 of 30 before in the same environment (3 of 40 counting the other environment's jobs), a one-sided p of about 0.11 | The owner accepted it as sufficient |
| Case E (not reproducible on the current build; name field still LOW) | Value correct on the current build; confidence stays LOW because the validator reads one character differently; nothing shipped | Value correct; out of scope until another validator is on-boarded |

## Key takeaways

1. One hypothesis, one lever; prove the change is in effect before you read a zero.
2. Measure the noise: at least three baseline repeats, the min-to-max band, and per-cell majority. The repository documents spreads but no universal threshold.
3. Run 1 + 1 first, audit, and only then 3 + 3; gates compare with the worst baseline run, and a per-document check precedes any pass.
4. Latency needs an execution contract; concurrency above one is load evidence.
5. Onboard a validator in three steps (validator-only, offline pairing, full arms) and record the model, effort, comparator and run identifiers.

---

Related: [[5. From Metrics to Review Workload and Risk]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[8. Case Studies: Numbers That Moved]] | [[Appendix A: Templates]] | [[Appendix E: Threshold and Gate Rules]]

Navigation: Previous: [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[Home]] | Next: [[8. Case Studies: Numbers That Moved]]
