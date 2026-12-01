# 4. The Four Outcomes and the Metrics That Describe Them

Navigation: Previous: [[3. How HIGH and LOW Are Decided]] | [[Home]] | Next: [[5. From Metrics to Review Workload and Risk]]

---

**Time:** 6 minutes.
**Say this:** "Four outcomes, five rates, and one rule: every rate names its denominator. Escaped HIGH-wrong over all rows and over HIGH rows are different numbers, and so are a form-wide LOW rate and a field LOW rate. If we agree on the denominator first, we stop arguing about the number."

This page defines the confidence metrics. The general metric rules (canonical accuracy, micro and macro, missing ground truth) are in the chapter on metrics and denominators of "Trustworthy Evaluation: Ground Truth Governance and A/B Gates". Here we stay on confidence.

## The four outcomes

A **confidence row** is one field of one document that has a HIGH or LOW label and a ground-truth value. "Right" and "wrong" mean: the primary value is equal to the ground truth under the evaluation policy (canonical comparison). Each row falls in exactly one cell.

| | Primary right | Primary wrong |
|---|---|---|
| **HIGH** | HIGH-correct (automation worked) | **Escaped HIGH-wrong** (silent error) |
| **LOW** | **False alarm** (reviewer confirms) | **Caught error** (review path worked) |

In the code these are the counts `count.high_correct`, `count.high_wrong`, `count.low_correct` and `count.low_wrong` (see Appendix D).

## The formulas and their denominators

Source: `evaluate_confidence_rows` in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py`. Let N be all confidence rows, H the HIGH rows, L the LOW rows, and W the rows whose primary value is wrong against ground truth.

| Metric | Formula | Denominator | What it answers |
|---|---|---|---|
| HIGH coverage | H / N | all confidence rows | How much goes straight through (automation rate) |
| LOW coverage (LOW rate) | L / N | all confidence rows | How much goes to review |
| HIGH precision | HIGH-correct / H | HIGH rows | Can we trust the straight-through path |
| Escaped HIGH-wrong | HIGH-wrong / N | **all** confidence rows | Silent errors as a share of everything we output |
| LOW error recall | LOW-wrong / W | all wrong rows | Of all errors, how many did the review path catch |
| LOW false positive rate | LOW-correct / L | LOW rows | Of the rows sent to review, how many were needless |

Two identities help to sanity-check a report:

- Escaped HIGH-wrong = (1 minus HIGH precision) times HIGH coverage.
- LOW rate = 1 minus HIGH coverage.

Be careful with the name of the last metric. "LOW false positive rate" is the share of LOW rows whose primary value was right, that is, the false-alarm share of the review queue. It is not a rate over all correct cells.

Related diagnostics in the same function: HIGH precision split into rows where the primary value is non-empty and rows where it is empty (`high_precision_non_null`, `high_null_correctness`), and exact-only variants (`exact_high_precision`, `exact_escaped_high_wrong`, `exact_low_error_recall`). The exact variants are diagnostics; canonical correctness is the decision metric.

## Presence and blank metrics

These describe whether a value is present, not whether it is right. They come from the aggregate function in the same file.

| Metric | Formula | Denominator |
|---|---|---|
| `coverage.missing_prediction` | cells with ground-truth value and empty prediction / non-empty-ground-truth cells | non-empty ground-truth cells |
| `coverage.hallucinated_non_null` | cells with a prediction where ground truth is blank / blank-ground-truth cells | blank-ground-truth cells |
| `presence.precision` | presence TP / (TP + FP) | non-empty predictions |
| `presence.recall` | presence TP / (TP + FN) | non-empty ground-truth cells |
| `presence.f1` | 2 x precision x recall / (precision + recall) | derived |

The business treats an invented value (value where the ground truth is blank) as worse than an honest blank, so hallucinated non-null is a gate in the candidate-fix list (page 5).

## Worked example (synthetic numbers)

One form-field group with 100 confidence rows. The counts are invented to show the arithmetic.

| Outcome | Rows |
|---|---|
| HIGH-correct | 82 |
| HIGH-wrong (escaped) | 3 |
| LOW-correct (false alarm) | 10 |
| LOW-wrong (caught error) | 5 |
| Total N | 100 |

| Metric | Calculation | Value |
|---|---|---|
| HIGH coverage | 85 / 100 | 85.0 percent |
| LOW rate | 15 / 100 | 15.0 percent |
| HIGH precision | 82 / 85 | 96.5 percent |
| Escaped HIGH-wrong | 3 / 100 | 3.0 percent |
| LOW error recall | 5 / (3 + 5) | 62.5 percent |
| LOW false positive rate | 10 / 15 | 66.7 percent |
| Primary accuracy | 92 / 100 | 92.0 percent |
| Review rows per caught error | 15 / 5 | 3.0 |

The last line is not a metric in the code; it is a derived ratio we find useful: how many rows a reviewer opens for every real error found. It is the bridge to page 5.

## The same arithmetic on real counts (Case W)

The project knowledge file reports these counts for the end-to-end validator comparison (2,611 confidence rows per run; the candidate was run three times). The ratios in the right-hand columns are our arithmetic from those counts, not values the file reports.

| Quantity | Cheaper validator | Stronger validator |
|---|---|---|
| Rows N | 2,611 | 2,611 |
| LOW rate (reported) | 9.73 percent (about 254 rows) | 3.45 percent (about 90 rows) |
| LOW, primary right, validator wrong (false alarm) (reported) | 179 | 9 to 10 |
| LOW, both wrong (caught) (reported) | 45 | 13 to 16 |
| LOW, validator right, primary wrong (caught) (reported) | 30 | 65 to 67 |
| Escaped HIGH-wrong (reported) | 56 | 50 to 51 |
| HIGH precision (reported) | 97.62 percent | 97.98 to 98.02 percent |
| Escaped HIGH-wrong over all rows (derived) | about 2.1 percent | about 1.9 percent |
| LOW error recall (derived) | about 57 percent (75 of about 131) | about 61 to 62 percent |
| LOW false positive rate (derived) | about 70 percent (179 of 254) | about 10 to 11 percent |
| Review rows per caught error (derived) | about 3.4 | about 1.1 |

How to read it: the false alarms fell from 179 to about 10, so the review queue is no longer mostly needless work. The caught errors did not fall; they moved from "both readers wrong" to "validator right, primary wrong", where a reviewer has the right candidate in front of them (our reading). Escaped HIGH-wrong did not rise. Recall stays at about three fifths: the wrong values that remain HIGH are, by definition, values on which the two readers agreed (or that the ground truth itself disputes), and this signal cannot see them.

## Denominator traps

| Trap | What happens | Rule |
|---|---|---|
| Form-wide dilution | A form with 40 fields and 50 documents has 2,000 rows. One field with 100 percent LOW (50 rows) and 2 percent LOW elsewhere (40 rows of 1,950) gives a form-wide LOW rate of 4.5 percent. The bad field disappears | Report LOW per form-field pair, with the count (rule in the metrics guide) |
| Tiny n | A field with 3 rows and 3 LOW is "100 percent", which is weak evidence. With 12 marked documents one document is about 8 points | Always print the count; say "directional" under small samples |
| Escaped HIGH-wrong denominator | Over all rows (N) it is a share of output; over HIGH rows it is `1 - precision`. Both are legitimate, they are different numbers | Name the denominator in every sentence |
| Blank-heavy forms | Many fields are empty in both readings: both empty is HIGH, so coverage and precision look excellent while saying nothing about handwriting | Look at the non-empty split (`high_precision_non_null`) |
| Undefined rates printed as zero | HIGH precision with no HIGH rows, and LOW error recall with no wrong rows, are returned as 0.0 by the code | Treat 0.0 with a zero denominator as "not defined" |
| Missing ground truth | Documents with no unique ground-truth row are not scored; only scored fields become confidence rows | Count scored documents; missing is "unavailable", never zero |
| Skipped fields | Fields in the policy skip list are not scored | Know which fields the policy excludes before quoting coverage |
| Averaging rates over repeats | A mean of three rates weights runs equally; the condition summary pools counts across repeats | Pool the counts, then divide |
| Mixed comparators | Labels from the service comparator and the experiment scorer differ (page 3) | Compare like with like |
| Missing rows | A document with no confidence results is not LOW and not HIGH | Count missing separately; it is a data-quality finding, never read as HIGH |

## Key takeaways

1. Four outcomes: HIGH-correct, escaped HIGH-wrong, false alarm, caught error. Everything else is arithmetic on those four counts.
2. Escaped HIGH-wrong is divided by all confidence rows; HIGH precision by HIGH rows; LOW error recall by all wrong rows; LOW false positive rate by LOW rows. Say which one you mean.
3. In Case W the false-alarm share of the review queue fell from about 70 to about 10 percent while HIGH precision stayed flat; that is the real result, and it is invisible in accuracy.
4. Per form-field denominators and visible counts prevent dilution and tiny-n claims.
5. A rate computed on a zero denominator is "not defined", not zero.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[5. From Metrics to Review Workload and Risk]] | [[Appendix D: Metric Dictionary]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[3. How HIGH and LOW Are Decided]] | [[Home]] | Next: [[5. From Metrics to Review Workload and Risk]]
