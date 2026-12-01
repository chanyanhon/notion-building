# Appendix E: Threshold and Gate Rules

Navigation: Previous: [[Appendix D: Metric Dictionary]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "is this change allowed to ship", "what does this gate say" and "who decides this number". It separates three things that are often mixed up: engineering gates (rules in the repository that guard against regressions), code-default limits of two tools, and business thresholds (decisions that belong to the business owner and that the repository does not contain). The gate wording is quoted from `docs/guide/metrics-and-privacy.md` and `.github/agents/bu-bugfix.agent.md`, and the defaults were read in the tools' source on 2026-11-27. Every number that is labelled ILLUSTRATIVE is invented to show arithmetic; it is not a target and not a repository fact. Do not state that a gate "means" a business tolerance. Do not change a gate after you have seen a result. For metric definitions use [[Appendix D: Metric Dictionary]]; for the templates that record a decision use [[Appendix A: Templates]].

---

## The one-paragraph version

The repository holds gates. A gate protects against a regression relative to a baseline, or checks a finished condition against fixed engineering defaults. A gate never says "a LOW rate of X percent is acceptable": that depends on how many reviewer hours exist and what a wrong value costs, and only the business owner knows. When a gate fails, you choose another lever or the owner accepts the trade-off in writing. When a result is inconclusive, you measure more. A pass on one document, one run or one gate list is not approval.

## 1. Engineering gates versus business thresholds

| | Engineering gates | Business thresholds |
|---|---|---|
| What it protects | The pipeline against regressions and unmeasured side effects | Reviewer capacity, the cost of wrong values, the service level |
| Examples | HIGH precision not lower than the worst baseline run; HIGH coverage drop at most 2 points; p95 latency at most +25 percent | Acceptable LOW rate per field; acceptable escaped HIGH-wrong per field; minutes per reviewed row; cost of one wrong value |
| Reference point | A baseline run (relative), or a fixed default of a tool (absolute) | The owner's budget and risk appetite |
| Where it lives | `docs/guide/metrics-and-privacy.md`, the BU Bugfix agent (Phase 2), `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`, `ocr_eval_workbench/src/ocr_eval_workbench/catalog/ranking.py`, the `gates` block of a project's `bugfix_profile.json` | Nowhere in the repository. Record it in a threshold decision record ([[Appendix A: Templates]]) |
| Who sets it | The workflow owner. The numbers were chosen by the engineers; the rationale is not recorded in the repository (unverified) | The business owner, with the BU and the reviewer manager |
| What a pass means | "No regression was detected by this list" | Nothing: a business threshold is not a test |
| What a fail means | Choose another lever, or the owner accepts the trade-off in writing | The owner re-balances review capacity, cost or the target |
| May an agent or engineer change it alone | No. A gate change is a decision with an owner; a tuned eKYC gate needs a human (metrics guide) | No. It is the owner's decision |

If someone asks "what is our LOW rate target", the correct answer is "the repository has none; here is the template to record the owner's decision, and here is the model that prices it" (page 5).

## 2. Candidate-fix gates (relative to the worst baseline run)

### Exact wording

From `docs/guide/metrics-and-privacy.md`, section "Gates for a candidate fix (versus the worst baseline run)":

> Target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents. Use 3 baseline plus 3 changed repeats, staged: one baseline and one candidate first, the other two each only after an audited improvement. With 12 marked documents one document is 8 points. Stop iterating when accuracy exceeds 95 percent, or three different approaches in a row each gain under 2 points (repeating the same approach does not advance the streak).

From `.github/agents/bu-bugfix.agent.md`, Phase 2 (the record step and the meaning of a failed or inconclusive gate):

> A failed gate means the next lever or an owner-accepted trade-off in writing; inconclusive means measure more.

The agent also asks you to read, in order: the target field (accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips); the whole form (canonical accuracy, escaped HIGH-wrong); the collateral against the spread of the baseline repeats (the A/A check, available after the extra repeats); latency mean and p95, retries, failures; and to name every regressing document.

### The gates, one by one

"Worst baseline run" means the lowest value for a higher-is-better metric and the highest value for a lower-is-better metric, over the baseline repeats.

| Gate | Statement | Metric (Appendix D) | What a FAIL usually means | First thing to check |
|---|---|---|---|---|
| Target recall | Target recall not lost | `coverage.missing_prediction` on the target field, per-document flips | The fix lost a value it used to read | The per-document flips of the target field |
| Blank false positives | Not higher | `coverage.hallucinated_non_null` | The change invents values on blank cells | Blank boxes; a prompt or validator that fills a default (page 6, cause 5) |
| Accuracy | Not lower | `quality.canonical_micro` | Collateral damage on other fields | Which fields moved (page 6, cause 9) |
| HIGH precision | Not lower | `confidence.high_precision` | More wrong values pass as HIGH | The comparator and the validator; read the escaped cells |
| HIGH coverage | Drop at most 2 points | `confidence.high_coverage` | More rows go to review | The LOW rows that appeared: who was right (page 6) |
| Overall delta | At least -0.2 points | `quality.canonical_micro` versus the pooled baseline | The whole form got slightly worse | Name the regressing documents |
| Escaped HIGH-wrong | Not higher | `confidence.escaped_high_wrong` | More silent errors | Read page 2 "agreement is not truth" |
| Collateral | Regressions within baseline noise | Spread of the baseline repeats (max minus min) | A field moved by more than the noise | The A/A check, per-cell majority |
| Latency | p95 at most +25 percent | `latency.total.p95_s` | The change slows the service | The execution contract (page 7, rule 5) |
| Retries | Retry rate at most 5 percent | `reliability.retry_total`, `reliability.docs_with_retry` | Provider instability or timeouts | The provider route and concurrency |
| Failed documents | None | `run.documents_failed` | A document fails | The error body; never publish raw error bodies |

Other rules of the same workflow:

| Rule | Source | Note |
|---|---|---|
| Staged repeats: 1 baseline plus 1 candidate first, the other two each only after an audited improvement | Metrics guide | Never start the extra repeats automatically |
| A first pass that does not improve, or that obviously fails a gate, stops here; record a negative result | BU Bugfix agent, UAT workflow | A negative result with run identifiers is a deliverable |
| Read the regression pass for earlier BU-reported cases separately | Page 7 | No promoted case may get worse on its confirmed fields |
| Stop rule | Metrics guide | Accuracy above 95 percent, or three different approaches in a row each gaining under 2 points |
| Latency comparable only with an identical execution contract | Metrics guide | Otherwise report "not comparable" |

### Vocabulary: what the repository says and what the demo adds

| Word | In the repository | In the demo of this package |
|---|---|---|
| FAIL | "A failed gate" (agent, Phase 2) | A gate violated beyond the baseline spread, or a target that got worse beyond the noise band |
| INCONCLUSIVE | "Inconclusive means measure more" (agent, Phase 2) | No failure, but the target or a gate is within noise, or fewer than 3 repeats ran |
| WITHIN_NOISE | Not a status in the tools. The gate wording is "regressions within baseline noise". The repository records no numeric noise threshold (unverified for other forms) | A gate violation smaller than the baseline spread (max minus min over baseline repeats) |
| PASS | Not a status word of the gate list; the condition tool uses `eligible` | Every modelled gate passed and the target improved beyond the noise band. "A PASS is not approval" |

Use the repository's words in the record, and the demo's words only when you talk about the demo.

## 3. Condition-summary defaults (absolute, per finished condition)

Source: `build_condition_summary` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`; every default is an option of `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`. Counts are pooled across the repeats. These are limits for one finished condition, not for a change against a baseline.

| Gate name | Option | Default | Comparison | Reads from (Appendix D) |
|---|---|---|---|---|
| `minimum_repeats` | `--required-repeats` | 3 | successful repeats at least the required number | repeat count |
| `all_repeats_finished` | (follows the repeats) | all required repeats finished | no failed, none missing | run status |
| `mean_canonical_accuracy` | `--min-mean-canonical-accuracy` | 0.90 | at least | pooled canonical accuracy |
| `minimum_canonical_accuracy` | `--min-canonical-accuracy` | 0.87 | at least, the worst single repeat | per-repeat accuracy |
| `canonical_accuracy_range` | `--max-canonical-range` | 0.03 | at most, max minus min | per-repeat accuracy |
| `high_precision` | `--min-high-precision` | 0.96 | at least | pooled HIGH precision |
| `escaped_high_wrong` | `--max-escaped-high-wrong` | 0.04 | at most, over all rows | pooled escaped HIGH-wrong |
| `low_error_recall` | `--min-low-error-recall` | 0.20 | at least | pooled LOW error recall |
| `latency_total_mean_s` | `--max-latency-mean-s` | 8.68 | at most, seconds | mean latency of the repeats |
| `retry_total_mean` | `--max-retry-total-mean` | 0.0 | at most | mean retries |
| `missing_validator_output` | `--max-missing-validator-output` | 0 | at most | `count.validator_missing` |
| `confidence_coverage` | `--min-confidence-coverage` | 1.0 | at least | `confidence.coverage.mean` |

How the status is decided (read from the code): any non-finished repeat gives `blocked`; fewer successful repeats than required gives `provisional`; all gates passing gives `eligible`; otherwise `blocked`. The summary lists the failed gate names under `block_reasons`. The script exits `0` only for `eligible` and `1` otherwise.

Cautions:

- These numbers are defaults in a tool. The repository does not record why these values were chosen (unverified). Confirm them before you cite them as targets, and never present them as business thresholds.
- `provisional` is decided before the gates are read: a condition with two repeats shows `provisional` even if a gate would already fail. Read the gate table, not only the status.
- The default of 0.20 for LOW error recall is far below the recall derived for Case W (about three fifths, page 4). The signal cannot see errors that both readers share (page 2), so recall is limited by the share of errors that both readers share. Do not read the default as an expectation.
- The latency default of 8.68 seconds is an absolute figure that depends on the execution contract; compare it only with the same contract.

## 4. Pair-eligibility defaults (the analysis layer)

Source: `PairThresholds` and `evaluate_pair` in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/ranking.py`. They decide whether a pair of extraction and confidence pipelines is eligible to be ranked and compared in a catalogue.

| Threshold | Default | Direction |
|---|---|---|
| `min_primary_canonical` | 0.80 | at least |
| `min_validator_canonical` | 0.80 | at least |
| `min_high_precision` | 0.90 | at least |
| `max_escaped_high_wrong` | 0.05 | at most |
| `min_confidence_observed_rate` | 0.95 | at least |
| `max_error_rate` | 0.05 | at most |

Further blockers read in the code: publication validation not `PASS`; no evaluation hash (the pair is not comparable); comparability status not `PASS`; a missing pair identity (dataset release, lane, environment, confidence pipeline id, extraction pipeline id). Status: `BLOCKED` if any blocker, `REVIEW` if only warnings (a metric is unavailable), otherwise `ELIGIBLE`.

Do not mix this family with the condition defaults. The escaped HIGH-wrong limit here is 0.05 and in the condition summary 0.04; the two serve different purposes (catalogue eligibility and condition promotion). Neither is a business tolerance.

## 5. Project gate blocks (structure only)

Each project's `bugfix_profile.json` holds a `gates` block. This page records its structure only, as read on 2026-11-27, because values belong to the project owner.

| Project | Keys of the `gates` block | Reading |
|---|---|---|
| Japanese insurance forms (`vision_document_ocr`) | `status`, `regression_pack_repeats` | Points to the Phase 2 gate list of the agent |
| Philippine eKYC (`ekyc_id_card_ph`) | `status`, `note`, `eval_set`, `repeats`, `compare_against`, `hard`, `review_not_blocking`, `target_field_not_lost`, `bu_case_regressions_allowed`, `baseline`, `stop_rule` | A hard-gate block, a review-not-blocking block, a target-field rule, a BU-regression rule and a stop rule. The metrics guide calls the eKYC gates "a proposed baseline" until a human tunes them; read the `status` key of the file before you quote them |

## 6. Business thresholds: owner decisions

Every row below is a decision that the repository does not make. Write the answer in a threshold decision record ([[Appendix A: Templates]]), with the owner, the parameters, the date and the rationale. Where the owner has not yet decided, write "not decided" and leave the cell empty.

| Threshold or parameter | Who decides | Evidence they need | Repository value |
|---|---|---|---|
| Acceptable LOW rate, per form-field pair | Business owner with the reviewer manager | LOW count and rate per pair (page 4), reviewer capacity, queue turnaround | None |
| Acceptable escaped HIGH-wrong, per form-field pair | Business owner with the BU | Escaped HIGH-wrong over all rows, the field's criticality class, a measured sample against reviewed truth | None. The condition default (0.04) is an engineering limit |
| Cost of one wrong value, per field | Business owner | Impact on claims, payments, compliance or customer outcome | None |
| Minutes per reviewed row | Reviewer manager | A time study or an estimate, per field type | None |
| Cost per reviewer hour, productive hours per reviewer | Reviewer manager, director | Staffing data | None |
| Share of wrong values a reviewer fixes (q) | Reviewer manager | A sample of reviewed LOW rows | None |
| Review turnaround and queue size limit | Director, PM | The service-level commitment | None |
| Field criticality class and whether a field is in the KPI | Business owner and the BU | `business_critical`, `business_useful`, `conditional`, `metadata_or_constant`, `needs_bu_review` (UAT workflow); BU confirmation before exclusion | None. The class is a decision; telemetry cannot make it |
| Whether a LOW rate is acceptable for a field that is "useful" | Business owner | The workflow records `field_usefulness` and `confidence_acceptability` as separate decisions | None |
| Which trade-off to accept when a gate fails | Business owner, on the engineer's proposal and QA's verification | The gate table with named regressions | None |
| Which truth wins when reviewed truth and frozen truth differ (Case R) | Business owner | The image, the reviewed reading, the frozen version | None. Frozen ground truth is not edited |

ILLUSTRATIVE only, for the shape of a business threshold: the demo of this package uses a per-field LOW-rate limit with a minimum row count to show that a form-wide limit can pass while one field fails. Its values (in `gates.json`, section `business_thresholds_ILLUSTRATIVE`) are invented, are labelled as such in the file, and must not be used as targets.

## 7. What to do on each result

Read the verdict, then take the actions in the row. In all rows: write the verdict, the run identifiers, the counts and the named regressions in the change verdict ([[Appendix A: Templates]]); never claim approval from a local run, a smoke or one document.

| Verdict | Meaning | What to do | What not to do |
|---|---|---|---|
| PASS (all modelled gates passed, target improved beyond the noise band) | The candidate is a candidate for the next step, not approved | Run the per-document check and name every document that got worse; take latency and retry gates from the full arms; run the regression pass for earlier BU cases; verify in UAT before production; ask the owner to accept any trade-off | Do not ship on a pass of a screening or on one run; do not skip the per-document check |
| FAIL (a gate violated beyond the baseline spread, or the target worse beyond the band) | A real regression or no gain | Choose one: (1) the next lever, one change at a time; (2) ask the owner to accept the trade-off in writing, with the gate, the size of the violation and what was gained in the record; (3) stop and record a negative result with run identifiers | Do not loosen the gate; do not re-run until a repeat passes; do not stack a second change to compensate |
| INCONCLUSIVE, first pass (fewer than 3 repeats per side) | Noise unknown; neither PASS nor FAIL is possible | Audit the first pass (outputs are real, no document-specific wording, expected regressions written down); then run the extra repeats so there are 3 baseline and 3 candidate runs | Do not start the extra repeats automatically; do not report the first pass as a result |
| INCONCLUSIVE, within noise (no failure, but the target or a gate is within the baseline spread) | The change is smaller than the measured noise | Measure more: more repeats, a larger frozen sample, per-cell majority, per-field view; list the cells that flip; if it stays inconclusive, treat it as no evidence | Do not call it a pass; do not call it a fail; do not ship on "probably better" |
| Gate violated within baseline noise (the demo calls it WITHIN_NOISE) | A violation smaller than the baseline spread | Treat it as "not proven": check whether the flipping cells are the same in every baseline repeat; run an A/A check; record that it was not proven to be noise or signal (the Case F wording) | Do not dismiss it as noise without an A/A run; do not accept it silently |
| Latency "not comparable" | The execution contracts differ | Compare only with an identical contract (parallelism, concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort) | Do not quote a latency ratio across contracts; do not use screening latency for the gate |
| Condition `blocked` | A repeat failed, or a gate failed | Read `block_reasons`; fix the cause; re-run the missing repeat | Do not change a default to make it pass |
| Condition `provisional` | Fewer successful repeats than required | Finish the repeats; read the gate table meanwhile | Do not treat it as passed |
| Condition `eligible` | All condition gates passed | It is a statement about this condition and these defaults, not about business tolerance | Do not quote it as a target or as approval |

## 8. Decision flow

```mermaid
flowchart TD
  S[Candidate change with one hypothesis] --> I{Is the change really in effect?}
  I -->|no| S
  I -->|yes| F[First pass: 1 baseline and 1 candidate, same session]
  F --> G{Target improved and no obvious gate failure?}
  G -->|no| N[Record a negative result with run ids, next lever]
  G -->|yes| A[Audit: outputs real, no document-specific wording, expected regressions written down]
  A --> R[Extra repeats: 3 baseline and 3 candidate in total]
  R --> B[Noise band: min to max over the baseline repeats]
  B --> V{Gates against the worst baseline run}
  V -->|violation beyond the spread| X[FAIL]
  V -->|violation within the spread, or target within the band| M[INCONCLUSIVE: measure more]
  V -->|all gates pass, target beyond the band| P[PASS: candidate only]
  X --> X1{Owner accepts the trade-off in writing?}
  X1 -->|yes| D[Record the decision, then per-document check]
  X1 -->|no| N
  M --> R
  P --> D
  D --> U[Regression pass for BU cases, UAT validation, then owner approval]
  U --> W{Does the result fit the business thresholds the owner set?}
  W -->|owner decides| O[Business decision: record it]
```

The last diamond is outside the gates on purpose. The gates tell you whether the change is safe to propose. Whether the resulting LOW rate and silent-error rate are acceptable is the owner's decision.

## 9. Worked examples (ILLUSTRATIVE)

All numbers are invented. They use the verdict rules of the demo (violation compared with the baseline spread) and the gate list of the repository.

| # | Situation | Arithmetic | Verdict | Next step |
|---|---|---|---|---|
| 1 | HIGH precision. Three baseline repeats: 97.0, 97.2, 97.4 percent. Pooled candidate: 96.8 percent | Worst baseline 97.0; violation 0.2 points; baseline spread 0.4 points | Violation within the spread: INCONCLUSIVE (WITHIN_NOISE on that gate) | Run an A/A check and more repeats; list the flipping cells |
| 2 | Escaped HIGH-wrong. Baseline repeats 1.8, 2.0, 2.1 percent; pooled candidate 2.6 percent | Worst baseline 2.1 (highest); violation 0.5 points; spread 0.3 points | Violation beyond the spread: FAIL | Next lever, or the owner accepts the extra silent errors in writing |
| 3 | HIGH coverage. Baseline repeats 96.0, 96.2, 96.4 percent; pooled candidate 93.5 percent | Allowed floor: worst baseline 96.0 minus 2 points = 94.0; violation 0.5 points; spread 0.4 points | Beyond the spread: FAIL | Look at the new LOW rows: who was right (page 6) |
| 4 | All engineering gates pass and the target improved beyond the band. One field has 20 LOW rows out of 50 | Gate list does not contain a per-field LOW limit | PASS (candidate only) | The owner decides whether a LOW rate of 40 percent on that field is acceptable; record it |
| 5 | Latency. Candidate p95 is 30 percent higher, measured with six documents in parallel on a shared proxy; the baseline used three | Contracts differ | "Not comparable" | Re-measure with an identical contract in the full arms |
| 6 | Only one baseline and one candidate ran | Spread unknown | INCONCLUSIVE, first pass | Audit, then 3 + 3 |

## 10. Rules for how to talk about a gate

| Say | Do not say |
|---|---|
| "The candidate passes the engineering gates; the owner has not yet accepted the LOW rate" | "The change is approved" |
| "The violation is smaller than the baseline spread; not proven either way" | "It is just noise" |
| "The condition default is 0.04 for escaped HIGH-wrong; the repository does not record why" | "Our target for silent errors is 4 percent" |
| "Fewer than three repeats: inconclusive" | "No effect" |
| "Not comparable, the execution contracts differ" | "Latency is 20 percent worse" without a contract |

## Key points

1. The repository has gates, not business thresholds. Gates compare a candidate with the worst baseline run, or a finished condition with fixed tool defaults; neither says what LOW rate or silent-error rate is acceptable.
2. FAIL means another lever or an owner-accepted trade-off in writing; INCONCLUSIVE means measure more; a pass is a candidate, never approval.
3. The noise band is the min-to-max spread of at least three baseline repeats; a violation inside it is not proven either way. The repository records no numeric noise threshold.
4. Condition defaults (0.90, 0.87, 0.03, 0.96, 0.04, 0.20, 8.68 seconds, 0 retries, 0 missing validator output, coverage 1.0) have no recorded rationale. The pair-eligibility defaults of the analysis layer are a third, separate list.
5. Write every business threshold as a decision with an owner, parameters, a date and a rationale.

---

Related: [[5. From Metrics to Review Workload and Risk]] | [[7. Changing Confidence Safely]] | [[Appendix A: Templates]] | [[Appendix D: Metric Dictionary]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
