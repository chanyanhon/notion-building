# Appendix D: Metric Dictionary

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Threshold and Gate Rules]]

> AI reader note: this is the single list of confidence, coverage, presence and quality metrics used on pages 3 to 8, with the definition, the numerator and denominator, the source function or file, when to use the metric and the trap that goes with it. Every key and formula was read in the source on 2026-11-27. Quote the denominator whenever you quote a rate. A metric marked "reported" is emitted by repository code. A metric marked "by hand" or "derived" is not emitted by the repository: it is arithmetic on reported counts, and you must say so when you quote it. Do not invent metric names. If this page and the source disagree, the source wins and the disagreement is a documentation bug. For thresholds and gates that use these metrics, go to [[Appendix E: Threshold and Gate Rules]]; for the arithmetic worked on one small example, go to [[4. The Four Outcomes and the Metrics That Describe Them]].

---

## How to read this page

| Column | Meaning |
|---|---|
| Metric | The key stored on a run (for example `confidence.high_precision`), or a plain name for a derived ratio |
| Definition | What the number says, in one sentence |
| Numerator / denominator | The two counts. A rate without its denominator is incomplete |
| Source | The file and function that produce it. Paths are relative to the workspace root; the service comparator lives in the separate service repository |
| Status | `reported` (emitted by repository code), `derived` (computed by hand from reported counts), `demo` (printed only by the demo of this package) |
| Trap | The usual misreading |

Four words used throughout:

| Word | Meaning here |
|---|---|
| Confidence row | One field of one document that has a HIGH or LOW label and a ground-truth value. Only documents with a unique ground-truth row become confidence rows |
| Correct | The primary value equals the ground truth under the evaluation policy (`canonical_match`: exact, or equal after the canonical rules). The normalised tier of the service comparator is not part of correctness (see the trap in section 2) |
| Escaped HIGH-wrong | A confidence row that is HIGH and not correct |
| Undefined | The denominator is zero. The code returns `0.0` for most rates; the paired analysis returns nothing (`None`). Treat both as "not defined", never as a real zero |

The experiment-side metrics are computed in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` and written to `tracking/metrics.json` of a run by `ocr_eval_mlflow/scripts/run/run_json_confidence.py`. The shipped catalogue of metric names and denominators is `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/contracts.py` (`iter_metric_definitions`).

## 1. The four outcome counts

All four come from `evaluate_confidence_rows` in `evaluation/metrics.py`. They are the base of everything in sections 2 and 13.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `count.high_correct` | HIGH rows whose primary value is correct (automation worked) | A count; its population is the HIGH rows | reported | Do not read it as "accuracy" of the form: it excludes every LOW row |
| `count.high_wrong` | HIGH rows whose primary value is wrong: the escaped HIGH-wrong cells | A count; its rate over all rows is `confidence.escaped_high_wrong` | reported | The count says that the row is wrong and HIGH. It does not say who was at fault: a shared reader mistake, a wrong ground truth, or the normalised tier (section 2) |
| `count.low_correct` | LOW rows whose primary value is correct (false alarms) | A count; its share of LOW is `confidence.low_false_positive_rate` | reported | A false alarm costs reviewer time only; it is not an error |
| `count.low_wrong` | LOW rows whose primary value is wrong (errors caught) | A count; its share of all wrong rows is `confidence.low_error_recall` | reported | A caught error is the benefit of the review path, not waste |
| `count.low_total` | All LOW rows | `low_correct + low_wrong` | reported | |
| `count.total_wrong` | All wrong rows | `high_wrong + low_wrong` | reported | Includes primary errors in rows where the primary was empty |
| `confidence.rows` | Number of confidence rows used for the rates | The population of every rate in sections 2 and 3 | reported | Smaller than the number of fields extracted when documents have no ground truth (section 7) |

The identity to check on every report: `high_correct + high_wrong + low_correct + low_wrong = confidence.rows`.

## 2. Confidence routing rates

Source for all rows of this section: `evaluate_confidence_rows` in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py`. Denominators match the catalogue in `tracking/contracts.py`.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `confidence.high_coverage` | Share of rows that go straight through | HIGH rows / all confidence rows | You quote the automation rate | Both-empty rows are HIGH, so a blank-heavy form shows high coverage that says nothing about reading quality (use `confidence.high_precision_non_null`) | reported |
| `confidence.low_coverage` (LOW rate) | Share of rows that go to a reviewer | LOW rows / all confidence rows | You size the review queue | A form-wide LOW rate hides a field that is LOW on every document. Report per form-field pair, with the LOW count (rule in `docs/guide/metrics-and-privacy.md`) | reported |
| `confidence.high_precision` | Can the straight-through path be trusted | Correct HIGH rows / HIGH rows | You judge the quality of automation | With no HIGH rows the code returns `0.0`: not defined. A high precision on few HIGH rows is weak evidence | reported |
| `confidence.escaped_high_wrong` | Silent errors as a share of everything output | Wrong HIGH rows / all confidence rows | You price the silent-error risk (page 5 multiplies it by N) | Over all rows, not over HIGH rows. Over HIGH rows it is `1 - high_precision`. Name the denominator in every sentence | reported |
| `confidence.low_error_recall` | Of all wrong rows, how many the review path catches | Wrong LOW rows / all wrong rows | You ask "what did the signal see" | With no wrong rows the code returns `0.0`: not defined. It cannot see an error both readers share, so a recall of about three fifths is a property of the design, not of the tuning | reported |
| `confidence.low_false_positive_rate` | Share of the review queue that was needless | Correct LOW rows / LOW rows | You ask how much of the queue is waste (false-alarm share) | It is not a rate over all correct cells. It is a rate over LOW rows only. The key is emitted by the function but is not listed in the catalogue of `contracts.py` (observed on 2026-11-27) | reported |
| `confidence.high_precision_non_null` | HIGH precision on rows where the primary value is non-empty | Correct non-empty HIGH rows / non-empty HIGH rows | A form has many blank fields | Hides the blank rows on purpose: read next to `high_null_correctness` | reported |
| `confidence.high_null_correctness` | How often HIGH with an empty primary value is right | Correct empty HIGH rows / empty HIGH rows | You suspect missed values (an empty cell that should have a value) | A wrong empty HIGH cell is a missed value that both readers missed | reported |

Two identities help you to sanity-check a report: `escaped_high_wrong = (1 - high_precision) x high_coverage`, and `low_coverage = 1 - high_coverage`. Both hold exactly because every row is HIGH or LOW.

Trap that deserves its own paragraph: the service decides HIGH with three tiers (exact, canonical, normalised), while correctness against ground truth (`canonical_match` in `evaluation/policies.py`, class `DefaultEvaluationPolicyPlugin`) keeps the normalised comparison as a separate diagnostic (`normalized_match`). A pair that agrees only after the normalised tier (case, listed punctuation, whitespace) is HIGH in the service, and counts as wrong against ground truth if it differs from the truth by more than the canonical rules remove. That pair is an escaped HIGH-wrong cell. The experiment-side scorer has no normalised tier, so the effect does not occur there. The project knowledge file states the opposite policy in one sentence (all three match types count as agree and correct); the code, read on 2026-11-27, does what this page says. Treat that as a documentation discrepancy and keep both comparators named in every comparison.

## 3. Exact-only variants (diagnostics)

Same function, same denominators; the correctness test is exact equality instead of the canonical rules. Use them to see how much of a difference is formatting.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `confidence.exact_high_precision` | Exact-correct HIGH rows / HIGH rows | as named | reported | Lower than canonical precision by design. Never the decision metric |
| `confidence.exact_escaped_high_wrong` | Exact-wrong HIGH rows / all confidence rows | as named | reported | Counts formatting differences as errors |
| `confidence.exact_low_error_recall` | Exact-wrong LOW rows / all exact-wrong rows | as named | reported | Inflated by formatting-only LOW rows |

Rule from `docs/guide/metrics-and-privacy.md`: canonical decides; never call a field wrong from an exact mismatch alone. The lessons file records a bug pattern of exactly that kind (filtering wrong rows on exact mismatch only).

## 4. Coverage and presence (does a value exist)

These describe whether a value is present, not whether it is right. Source: `aggregate_documents` in `evaluation/metrics.py`. They are computed on the primary reading of the evaluated documents.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `coverage.non_null_prediction` | Share of cells where the primary reading is non-empty | Non-empty predictions / evaluated fields | You look for missing output | Says nothing about correctness | reported |
| `coverage.gt_non_null` | Share of cells where ground truth has a value | Non-empty ground-truth cells / evaluated fields | You describe how blank the form is | A very blank form flatters coverage and precision | reported |
| `coverage.missing_prediction` | Values the reader missed | Cells with ground-truth value and empty prediction / non-empty ground-truth cells | A target field is read as empty | Do not confuse with "LOW": a missed value shared by both readers is HIGH | reported |
| `coverage.hallucinated_non_null` | Values the reader invented on blank cells | Cells with a prediction where ground truth is blank / blank ground-truth cells | Blank false positives (a gate in the candidate list) | The business treats an invented value as worse than an honest blank | reported |
| `coverage.empty_document` | Documents with nothing extracted | Documents with no non-empty predicted value / evaluated documents | You suspect a failed read | Not a per-field metric | reported |
| `presence.precision` | Of the non-empty predictions, how many sit on a cell that has a value | Presence true positives / (true positives + false positives) | Blank discipline | A non-empty prediction can still be the wrong value: presence is not correctness | reported |
| `presence.recall` | Of the cells that have a value, how many were filled | Presence true positives / (true positives + false negatives) | Missing values | Same | reported |
| `presence.f1` | Harmonic mean of the two | 2 x precision x recall / (precision + recall) | One-line summary | Derived inside the function; hides which side is weak | reported |

Validator versions exist for the same family (`coverage.validator_non_null_prediction`, `coverage.validator_missing_prediction`, `coverage.validator_hallucinated_non_null`, `presence.validator_precision`, `presence.validator_recall`, `presence.validator_f1`); the denominators are the validator-evaluated fields (catalogue in `tracking/contracts.py`). Use them for the validator-blank problem (page 6, cause 5).

## 5. Quality (correctness)

Source: `aggregate_documents` in `evaluation/metrics.py`; for the validator, `run_json_confidence.py` evaluates the validator readings with the same function.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `quality.canonical_micro` | Primary canonical accuracy over all fields | Canonical matches / evaluated fields | The decision metric for primary quality | Not a confidence metric: it does not change when only the validator changes (Case W) | reported |
| `quality.primary_canonical_micro` | Same, named for the primary reader | Canonical matches of the primary / evaluated fields | Two-reader reports (2x2 model reports) | `run_json_confidence.py` stores the primary aggregate under `quality.canonical_micro` and the validator aggregate under `quality.validator_canonical_micro`. The key `quality.primary_canonical_micro` is the catalogue name (`tracking/contracts.py`); `tracking/smoke_report.py` writes it and `evaluation/endpoint_parity.py` reads it. Check which key a given run holds before you compare | reported |
| `quality.validator_canonical_micro` | The validator's canonical accuracy against ground truth | Canonical matches of the validator / validator-measured fields | You choose or screen a validator | The denominator is the measured fields: a validator that returned nothing for a document is not "wrong" here, it is missing (section 7) | reported |
| `quality.validator_exact_micro` | Validator exact accuracy | Exact matches / validator-measured fields | Diagnostic | | reported |
| `quality.exact_micro`, `quality.normalized_micro`, `quality.fuzzy_micro` | Exact, normalised and fuzzy-threshold accuracy | Matches / evaluated fields | Diagnostics only | Never call a field wrong from exact mismatch alone | reported |
| `quality.canonical_macro`, `quality.exact_macro` | Mean of per-document accuracy | Documents | You want every document to weigh the same | Differs from micro when documents have different field counts | reported |
| `quality.avg_fuzzy_score` | Mean fuzzy score, 0 to 100 | Evaluated fields | Spotting near misses | A mean hides the shape: a few far misses and many exact hits average high | reported |
| `quality.exact_micro_ci_lower`, `quality.exact_micro_ci_upper` | Wilson 95 percent interval for exact micro accuracy | Exact matches and evaluated fields | A small sample | Exists for exact micro accuracy only. There is no interval in the repository for the confidence rates; for a rate on few rows, show the count and say "directional" | reported |
| `quality.exact_doc_std` | Population standard deviation of per-document exact accuracy | Documents | Spread across documents | Not a measure of run-to-run noise | reported |

Sample-size reading, from the metrics guide: with 12 marked documents one document is about 8 points. Five documents per form is directional.

## 6. Which population: evaluated rows or all rows

`run_json_confidence.py` writes two populations, and a report can quote either. This is the most common source of two people quoting different "confidence" numbers for the same run.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `confidence.high_coverage`, `confidence.low_coverage` | HIGH and LOW share over the rows that have ground truth when a ground-truth file was supplied (the function result overwrites the run script's first value), otherwise over all rows | As in section 2 | reported | The population changes with the ground truth you pass |
| `confidence.all_rows` | All confidence rows of all processed documents | Count | reported | Includes documents with no ground truth |
| `confidence.all_high_coverage`, `confidence.all_low_coverage` | HIGH and LOW share over all rows of all documents, with or without ground truth | HIGH or LOW rows / `confidence.all_rows` | reported | Use these for "what does the reviewer queue look like"; use section 2 for "how good is the routing" |
| `count.confidence_rows`, `count.high_total`, `count.low_total` | The counts behind the evaluated rates | Counts | reported | |
| `count.confidence_rows_all_documents`, `count.high_total_all_documents`, `count.low_total_all_documents` | The counts behind the all-rows rates | Counts | reported | |
| `count.evaluation_missing_documents` | Documents with no unique ground-truth row; not scored | Count | reported | Missing ground truth is "unavailable", never zero. Unscored documents still count for completion and latency |

The report script `ocr_eval_mlflow/scripts/report/summarize_current_confidence.py` names the two populations `all_*` and `evaluated_*`, and adds `confidence_row_coverage_pct` (confidence rows over fields evaluated) and `evaluation_status` (`full`, `partial` or `unavailable`). Quote the status next to any number.

## 7. Data quality of the confidence step

A LOW or HIGH label that is missing is not HIGH and not LOW. Count it.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `count.validator_measured` | Fields for which the validator reading was evaluated against ground truth | Count (the `fields_evaluated` of the validator aggregate) | reported | |
| `count.validator_missing` | Confidence rows with no measured validator reading | `confidence_rows - validator_measured`, floored at zero | reported | A document where the validator returned nothing makes every non-empty primary value LOW (Case Y). Gate at zero |
| `validator_coverage_pct` | Validator-measured fields over evaluated fields | Percent | reported (report layer) | Read next to `count.validator_missing` |
| `confidence.coverage.mean` | Confidence coverage of a condition: how many evaluated fields received a label | Confidence rows / fields evaluated, pooled over repeats | reported (condition summary) | Below 1.0 means some fields have no label: not HIGH, not LOW |
| `confidence.validator_output_coverage.mean` | Share of confidence rows whose validator output exists | (Rows minus missing) / rows, pooled | reported (condition summary) | |
| UAT data-quality rows (`data_quality.csv`) | Per-record issues such as `missing_confidence_results`, `empty_confidence_results`, `missing_doc_type`, `missing_confidence`, `unexpected_confidence`, `invalid_fuzzy_score`, `missing_completed_at`, `out_of_range` | Counts per issue | reported | Track them per snapshot: low confidence coverage is its own finding, and missing rows are never HIGH |

Source for UAT rows: `ocr_eval_mlflow/scripts/uat/analyze_uat_confidence.py` (issue names read in the source). Source for the condition rows: `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`.

## 8. Condition summary (three repeats, pooled)

Source: `build_condition_summary` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`, called by `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py`. Counts are pooled across the finished repeats, then divided. It is not a mean of per-repeat rates.

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `quality.canonical_micro.mean` | Pooled canonical accuracy | Sum of canonical-correct / sum of fields evaluated | reported | A pooled rate weights big runs more |
| `quality.canonical_micro.minimum`, `.range`, `.stddev` | Worst repeat, max minus min, population standard deviation of the per-repeat accuracies | Per-repeat canonical accuracy | reported | The range is the first estimate of noise; three repeats are a small sample |
| `confidence.high_coverage.mean` | Pooled HIGH share | Sum of HIGH rows / sum of confidence rows | reported | |
| `confidence.high_precision.mean` | Pooled HIGH precision | (HIGH rows minus HIGH-wrong) / HIGH rows, summed over repeats | reported | |
| `confidence.escaped_high_wrong.mean` | Pooled escaped HIGH-wrong | Sum of HIGH-wrong / sum of confidence rows | reported | Over all rows |
| `confidence.low_error_recall.mean` | Pooled LOW error recall | Sum of LOW-wrong / sum of wrong rows | reported | |
| `latency.total.mean_s`, `reliability.retry_total.mean`, `reliability.retry_total.sum` | Mean latency of the repeats; mean and sum of retries | Per-repeat values | reported | Comparable only with an identical execution contract |
| `count.high_wrong`, `count.low_wrong`, `count.total_wrong`, `count.validator_missing`, `count.fields_evaluated`, `count.canonical_correct` | Pooled counts | Counts | reported | |
| `promotion_status` | `eligible`, `provisional` or `blocked` | See [[Appendix E: Threshold and Gate Rules]] | reported | `provisional` can hide a gate that would fail: the status is decided by the number of repeats before the gates are read |

## 9. Complementarity of the two readers (paired analysis)

Source: `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` (class `OutcomeCounts`, function that builds the `confidence` block). It classifies every cell by whether the primary and the validator are each correct, and reports the confidence outcome with its own denominators. It returns `None` for an undefined rate, where `evaluate_confidence_rows` returns `0.0`.

| Metric | Definition | Numerator / denominator | Use when | Trap | Status |
|---|---|---|---|---|---|
| `both_correct`, `primary_only_correct`, `validator_only_correct`, `both_wrong` | The 2x2 count of reader correctness, regardless of the label | Counts of cells | You want the "who was right" split of page 6 for all cells, not only the LOW ones | It needs ground truth for both readers | reported |
| `both_wrong_rate` | Share of cells both readers get wrong | `both_wrong` / total cells | Estimating the room for a shared mistake | Both wrong and different is LOW; both wrong and equal is HIGH. The count does not separate them | reported |
| `validator_rescue_rate` | Of the primary's errors, how many the validator reads correctly | `validator_only_correct` / primary errors | Does the second reader add information | Not the same as LOW error recall | reported |
| `primary_rescue_rate` | Of the validator's errors, how many the primary reads correctly | `primary_only_correct` / validator errors | The reverse | | reported |
| `balanced_rescue_rate` | The smaller of the two rescue rates | min of the two | A symmetric summary | Not defined when either reader has no errors | reported |
| `useful_disagreement_rate` | Share of cells where exactly one reader is right | (`primary_only_correct` + `validator_only_correct`) / total | How much the signal can possibly help | | reported |
| `shared_error_jaccard` | Overlap of the two readers' error sets | `both_wrong` / cells where at least one reader is wrong | Honest limit: how correlated the errors are | A high value means confidence cannot see most errors | reported |
| `phi_correlation` | Correlation of the two readers' correctness | Phi coefficient of the 2x2 | Same | Not defined when a margin is zero | reported |
| `confidence.escaped_high_wrong_high_rows` | Wrong HIGH rows over HIGH rows | HIGH-wrong / HIGH rows | The `1 - precision` view | The paired block reports both denominators: `escaped_high_wrong_all_rows` and `escaped_high_wrong_high_rows`. Say which | reported |
| `confidence.agreement_observed_rate` | Share of cells with an observed agreement flag | Cells with an agreement flag / scored cells | A data-quality guard for the paired data | | reported |

## 10. UAT snapshot metrics (no ground truth)

Source: `analyze_uat_confidence.py` and `build_review_queue.py` under `ocr_eval_mlflow/scripts/uat/`. These come from the confidence rows the deployed service already persists. There is no ground truth, so a LOW row is not a confirmed error (rule 6 of `docs/guide/uat-confidence.md`).

| Metric | Definition | Numerator / denominator | Status | Trap |
|---|---|---|---|---|
| `evaluated_count` | Rows with a valid HIGH or LOW label for a form-field pair | Count | reported | Rows with a missing or unexpected label are excluded and counted as quality issues |
| `high_count`, `low_count` | HIGH and LOW rows of the pair | Counts | reported | Show the LOW count next to the rate |
| `low_confidence_percentage` | LOW rate of the pair | LOW / (HIGH + LOW) x 100, per form-field pair | reported | Never a form-wide denominator. A rate of 100 percent on three rows is weak evidence |
| `high_confidence_percentage` | HIGH rate of the pair | HIGH / (HIGH + LOW) x 100 | reported | |
| `match_<type>_count` for exact, canonical, normalized, fuzzy, none | Count of rows by match type | Counts | reported | A pair that is mostly `fuzzy` is a near-miss pair: look for a formatting or one-character cause |
| fuzzy score summary | Distribution of fuzzy scores of the pair | Scores of rows that carry one | reported | |
| `form_statistics.csv` totals | LOW and HIGH totals per form | Weighted totals over all fields of the form | reported | Weighted form totals are not field denominators: they dilute a bad field |
| Review queue rank | Order in which form-field pairs go to a reviewer | Criticality, LOW count, LOW rate, sample size, conditional status and data quality | reported | `build_review_queue.py` includes zero-LOW pairs and keeps a separate view for metadata and constant fields |

## 11. Per-field output of the service (what the consumer sees)

These are fields of the result, not metrics, but every metric above is built on them. Source: the service comparator `app/pipeline/confidence/comparison.py` (service repository), class `FieldComparison`.

| Field | Meaning | Trap |
|---|---|---|
| Label `HIGH` or `LOW` | Decided from the match type only: exact, canonical and normalized are HIGH; fuzzy and none are LOW | A field that did not go through the confidence step has no label. Missing is never HIGH |
| `match_type` | `exact`, `canonical`, `normalized`, `fuzzy` or `none` | `normalized` is HIGH in the service and is not HIGH in the experiment-side scorer (page 3) |
| `fuzzy_score` | Token-sort ratio of the normalised texts, 0 to 100, threshold 85 in the service comparator | Only meaningful for LOW rows. It never makes a value HIGH |

## 12. Latency and reliability (the metrics behind the operational gates)

Source: `tracking/contracts.py` for the catalogue; `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py` (`summarize_timing`, nearest-rank percentiles) for the family of timing keys.

| Metric | Definition | Denominator | Trap |
|---|---|---|---|
| `latency.total.mean_s`, `latency.total.p95_s` | Mean and nearest-rank 95th percentile of end-to-end time per document | Timed documents | Comparable only with an identical execution contract (parallelism, concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort); otherwise report "not comparable" |
| `latency.primary.*`, `latency.validator.*`, `latency.secondary_validator.*`, `latency.parallel_extract.*`, `latency.confidence_compare.*` | The same family per phase (the run script writes mean, median, p90, p95, p99, max and standard deviation) | Documents timed in that phase | Screening latency with several documents in parallel on a shared proxy is rough: take the latency gate from the full arms |
| `reliability.retry_total`, `reliability.docs_with_retry` | Retry attempts; distinct documents with at least one retry | Timed documents | The condition gate default is zero retries; the candidate gate is a retry rate of at most 5 percent |
| `run.documents_processed`, `run.documents_succeeded`, `run.documents_failed` | Documents processed; completed without lane errors; with one or more lane errors | Processed documents | A failed document is not LOW; it is missing. The candidate gate is "no failed documents" |

## 13. Derived ratios (computed by hand unless the table says otherwise)

Use these for a conversation with a manager or director. They are arithmetic on the reported counts of section 1. Label them "derived" when you quote them.

| Ratio | Formula | Which counts | Reported by the repository? | Trap |
|---|---|---|---|---|
| LOW error recall | `low_wrong / total_wrong` | `count.low_wrong`, `count.total_wrong` | Yes: `confidence.low_error_recall` (run), `confidence.low_error_recall.mean` (condition, pooled) | Undefined with no wrong rows |
| LOW false positive rate (false-alarm share of the queue) | `low_correct / low_total` | `count.low_correct`, `count.low_total` | Yes in the run metrics (`confidence.low_false_positive_rate`); not in the condition summary; hand-computed from pooled counts there | It is over LOW rows, not over all correct cells |
| Caught-error share of the queue | `low_wrong / low_total` = `1 - false positive rate` | as above | No (derived) | |
| Missed-error share | `high_wrong / total_wrong` = `1 - low error recall` | `count.high_wrong`, `count.total_wrong` | No (derived) | The share of all errors that passed without review |
| Review rows per caught error | `low_total / low_wrong` | as above | No (derived) | Infinite with no caught error; with few rows it is noisy. It is the bridge from metrics to reviewer hours (page 4) |
| Escaped HIGH-wrong over HIGH rows | `high_wrong / high_total` = `1 - high_precision` | `count.high_wrong`, HIGH rows | Yes in the paired analysis (`escaped_high_wrong_high_rows`); by hand elsewhere | A different number from the all-rows rate. Name the denominator |
| Silent wrong values per 1,000 rows | `1000 x confidence.escaped_high_wrong` | The reported rate | No (derived) | Valid only for a population that looks like the sample |
| Review rows per period | `N x confidence.low_coverage` | N is your volume | No (derived) | N is the business owner's volume, not the sample's |
| Review hours | `review rows x m / 60` | m = minutes per reviewed row | No (derived); `m` is an owner decision | Page 5 and Appendix A |
| Reviewers needed | `review hours / productive hours per reviewer` | | No (derived); productive hours is an owner decision | |
| Expected wrong values left after review | `N x (low_wrong / confidence.rows) x (1 - q)` | q = share of wrong values a reviewer fixes | No (derived); `q` is an owner decision | Real reviewers fix less than all |
| Break-even cost of a wrong value | `extra review cost / wrong values avoided` | Two scenarios | No (derived) | Valid only when the alternative has more review and fewer silent errors |
| Per-field versions of any rate | The same formula on the rows of one form-field pair | Filter the rows first | Not as a shipped experiment report (unverified); the UAT snapshot gives per-pair LOW counts and rates | Always print the row count. Many pairs have too few rows to say anything |

## 14. Identities and sanity checks

Run these before you quote a report.

| Check | Should hold |
|---|---|
| Counts add up | `high_correct + high_wrong + low_correct + low_wrong = confidence.rows` |
| Coverages add up | `high_coverage + low_coverage = 1` |
| Escaped rate | `escaped_high_wrong = (1 - high_precision) x high_coverage` |
| Recall and misses | `low_error_recall + (high_wrong / total_wrong) = 1` |
| Queue split | `low_false_positive_rate + (low_wrong / low_total) = 1` |
| Population is named | Evaluated rows or all rows (section 6); one repeat or pooled repeats (section 8) |
| Comparator is named | Deployed service comparator or experiment-side scorer (page 3). Do not compare labels from one with labels from the other |
| Missing is counted | Missing validator output, missing confidence rows and documents with no ground truth are listed separately |
| Counts are shown | Every rate sits next to its numerator and denominator |

## 15. Which denominator? A one-table cheat sheet

| Question | Metric | Denominator |
|---|---|---|
| How much goes through? | HIGH coverage | All confidence rows |
| How much goes to review? | LOW rate | All confidence rows (per form-field pair for a business statement) |
| Can I trust the straight-through path? | HIGH precision | HIGH rows |
| How many silent errors per row output? | Escaped HIGH-wrong | All confidence rows |
| How many silent errors among automated rows? | `1 - HIGH precision` | HIGH rows |
| Which share of errors did review catch? | LOW error recall | All wrong rows |
| Which share of the queue was waste? | LOW false positive rate | LOW rows |
| Did the reader miss a value? | Missing prediction | Non-empty ground-truth cells |
| Did the reader invent a value? | Hallucinated non-null | Blank ground-truth cells |
| Did a value get filled where truth is blank, how often? | Presence precision (for non-empty predictions) | Non-empty predictions |

## 16. Sample-size cheat sheet

| Population | One row or document moves the rate by | Note |
|---|---|---|
| 2,611 confidence rows (Case W) | about 0.04 points | Enough to see a move of 6 points; not enough to talk about one rare field |
| 12 marked documents | about 8 points | Rule of the metrics guide |
| 30 to 50 documents, one field | about 2 to 3 points | Directional only |
| 3 rows | 33 points | "100 percent LOW on three rows" is not a finding |

Repeat noise in language-model runs is separate from sample size: measure it with at least three baseline repeats (page 7).

## Key points

1. Four counts, five rates, one rule: name the denominator. Escaped HIGH-wrong is over all rows; HIGH precision over HIGH rows; LOW error recall over all wrong rows; LOW false positive rate over LOW rows.
2. LOW error recall and the false positive rate are reported by the repository; review rows per caught error and every workload or cost figure are computed by hand.
3. Two comparators produce labels, and two populations (evaluated and all rows) produce coverage. Say which.
4. Missing is a finding, not a zero and not a HIGH: count missing validator output, missing confidence rows and documents without ground truth.
5. The repository has no interval for confidence rates. Show the counts and say "directional" on small samples.

---

Related: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[5. From Metrics to Review Workload and Risk]] | [[Appendix B: Glossary and FAQ]] | [[Appendix E: Threshold and Gate Rules]]

Back to [[Home]]
