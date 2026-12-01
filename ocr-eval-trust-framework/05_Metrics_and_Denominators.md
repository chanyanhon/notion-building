# 5. Metrics and Denominators

Navigation: Previous: [[4. Ground Truth Governance]] | [[Home]] | Next: [[6. The Experiment Protocol]]

---

**Time:** 8 minutes.
**Say this:** "Define each metric once, with its denominator. In experiment scoring the canonical match decides what is correct; exact, normalised and fuzzy only diagnose. The deployed service uses a different, wider comparator to decide HIGH, so always say which one produced a label. And every rate comes with its count, because one cell can move a small rate by several points."

## The goal

Define each metric once, with its denominator, so that two people reading the same number mean the same thing. The single copy of the definitions is `docs/guide/metrics-and-privacy.md`; the code is in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/` (`metrics.py`, `policies.py`) and `confidence/scorer.py`. Other pages point here.

## What counts as correct

In experiment scoring, each cell gets four flags from the form's evaluation policy:

| Flag | Rule | Role |
|---|---|---|
| Exact | The strings are equal | Diagnostic |
| Canonical | Equal after a symmetric, field-aware clean-up: Unicode NFKC, dates rewritten to one four-digit-year form, the middle-dot variant unified for listed fields, whitespace removed for listed name fields | **Decides correctness** |
| Normalised | Equal after NFKC and trimming only | Diagnostic |
| Fuzzy | Token-sort similarity at or above the policy threshold (90 by default) | Diagnostic, a near miss |

- **Canonical accuracy is the decision metric** for experiments. The metric `quality.canonical_micro` counts canonical matches only. Exact, normalised and fuzzy accuracy are diagnostics.
- **Never call a field wrong from an exact mismatch alone.** A width-only difference in Japanese text already disappears under NFKC, so an exact mismatch can be a correct cell. Case S: the width difference was already equal after normalisation, and the real cause of the LOW was a recognition error.
- **The policy, not the prompt, holds the conventions.** A ground-truth habit such as a space between name parts is handled by an evaluator rule (the policy's name fields), not by string tricks in post-processing (Case DG).
- **A list is not wrong because of its shape.** The deployed API returns some fields as lists while the ground truth keeps text. The default policy splits both sides with the service separators before comparing, so a list never scores wrong only for its shape (Case AQ).

### Two comparators (corrected fact, Case HA)

An older note said that exact, canonical and normalised matches all count as correct. That is true for the **deployed service comparator**, not for the experiment scorer.

| | Deployed service comparator (decides HIGH in production) | Experiment scorer and ground-truth correctness |
|---|---|---|
| Tiers that count as agreement | Exact, then canonical, then normalised (all HIGH) | Exact and canonical only (exact is a subset of canonical; correctness against ground truth counts canonical) |
| Normalised tier | Aggressive: lower case, whitespace removed, listed punctuation removed | Not a correctness tier; a diagnostic of NFKC plus trimming |
| Fuzzy and none | LOW | Not correct (fuzzy is a diagnostic) |
| Canonical rules | Include time-of-day and kana folding in the service code | Dates, middle dot and name whitespace, from the policy |

Consequences: a pair of values that differ only in case counts as agreement (HIGH) in production but not as a correct match in an experiment; a HIGH-wrong figure from an experiment is computed with canonical correctness; and a report must say which comparator produced a label. Package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4) owns the tier details; page 7 of this presentation covers what to do about the split.

## Micro, macro, spread

- **Micro** pools all cells. **Macro** averages per document. A few documents with many fields move micro; macro treats every document equally. State which one you quote.
- ILLUSTRATIVE: document one has 10 fields and all 10 are correct; document two has 2 fields and none is correct. Micro is 10 of 12, about 0.83. Macro is (1.00 + 0.00) / 2 = 0.50.
- **Spread and interval.** The metric set includes `quality.exact_doc_std` (the standard deviation of per-document exact accuracy, exact only) and a Wilson 95 percent interval for exact micro accuracy (`quality.exact_micro_ci_lower` and `_upper`). ILLUSTRATIVE: 90 of 100 cells gives an interval of about 0.83 to 0.94.
- **Missing ground truth is unavailable, never zero.** Documents without a unique ground-truth row are not scored, but they still count for completion and latency.

## Presence and coverage

| Metric | Meaning | Denominator |
|---|---|---|
| `coverage.missing_prediction` | Ground truth has a value, the prediction is empty | Cells whose ground truth is non-empty |
| `coverage.hallucinated_non_null` (blank false positive) | Ground truth is blank, the prediction has a value | Cells whose ground truth is blank |
| `presence.precision`, `.recall`, `.f1` | Did we output something when we should? | Standard definitions over cell presence |

ILLUSTRATIVE: 50 cells, 40 with a ground-truth value and 10 blank. The prediction is empty on 4 of the 40: missing rate 4 / 40 = 0.10. The prediction has a value on 2 of the 10 blanks: blank false positive rate 2 / 10 = 0.20. Presence precision is 36 / 38, about 0.95, and recall is 36 / 40 = 0.90.

Blank false positives matter because the business treats an invented value as worse than an honest blank.

## Confidence routing (HIGH and LOW)

Our pipeline labels each value HIGH or LOW by comparing the extraction with an independent validator. HIGH is the straight-through path. LOW goes to human review. The experiment metrics below use canonical correctness against the ground truth.

| Metric | Meaning | Denominator |
|---|---|---|
| `confidence.high_coverage` | Share of cells labelled HIGH | All confidence rows |
| `confidence.high_precision` | Share of HIGH cells that are correct | HIGH rows |
| `confidence.escaped_high_wrong` | HIGH but wrong | All confidence rows |
| `confidence.low_error_recall` | Share of all wrong cells that were labelled LOW | All wrong cells |
| `confidence.low_false_positive_rate` | Share of LOW cells that were actually correct | LOW rows |

Worked example (ILLUSTRATIVE): 100 cells, 80 HIGH and 20 LOW. Of the HIGH cells 74 are correct and 6 wrong. Of the LOW cells 8 are correct and 12 wrong. So 18 cells are wrong in total.

| Metric | Computation | Value |
|---|---|---|
| HIGH coverage | 80 / 100 | 0.80 |
| HIGH precision | 74 / 80 | 0.925 |
| Escaped HIGH-wrong over all rows | 6 / 100 | 0.06 |
| Escaped HIGH-wrong over HIGH rows | 6 / 80 | 0.075 |
| LOW error recall | 12 / 18 | about 0.67 |
| LOW false positive rate | 8 / 20 | 0.40 |

**State the denominator every time.** Escaped HIGH-wrong over all rows (0.06) and over HIGH rows (0.075) are different numbers; the metric key above uses all rows. A LOW row is not an error until a reviewer or a ground-truth comparison says so. Because the label is a function of the match type and the correctness is a different test, a cell can be HIGH and wrong, or LOW and right: the four outcomes are the subject of the confidence package.

### The LOW percentage rule

`low_confidence_percentage = LOW / (HIGH + LOW) * 100`, per form-field pair, never over a form-wide denominator. Always show the LOW count next to the rate: a 100 percent rate on three rows is weak evidence.

Keep these separate: confidence coverage, HIGH/LOW, extraction correctness, and data-quality or deployment completeness.

## Operations

Latency mean and p95, primary and validator latency, retry total, documents succeeded and failed. Latency is comparable only under an identical execution contract: parallelism, concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. Otherwise the correct statement is **not comparable** (page 7).

## Sample size and resolution

- With 12 marked documents, one document is 8 points.
- Five documents per form is directional, not a benchmark.
- With a small denominator, one cell moves a rate by several points. Report the count next to the rate.
- A rate of 0.20 on 10 blank cells is 2 cells. Say "2 of 10".

## Evidence classes

| Class | Meaning |
|---|---|
| `configured_environment_snapshot` | Selected configured endpoint evidence |
| `configured_local_evaluation` | Local only |
| Internal baseline | Stays labelled as such |

None of these is a compliance attestation or production approval.

## Privacy rule for reports

Reports contain hashes, counts and IDs. Manager and BU packages are restricted-audience and include approved values by default; use the redaction option for a wider audience. Never put keys, tokens, raw error bodies, images or unapproved documents in any report, ticket, PR or chat.

## Key takeaways

1. In experiment scoring canonical decides; exact, normalised and fuzzy only diagnose. The deployed service accepts exact, canonical and normalised as agreement, so name the comparator behind every label.
2. Every rate needs its denominator and its count: 2 of 10 says more than 0.20.
3. Blank false positives and escaped HIGH-wrong are the expensive errors, and escaped HIGH-wrong over all rows and over HIGH rows are different numbers.
4. Missing ground truth is unavailable, not zero.
5. A small sample has coarse resolution: with 12 marked documents one document is 8 points.

---

Related: [[Appendix D: Metric Dictionary]] | [[Appendix B: Glossary and FAQ]] | [[6. The Experiment Protocol]] | Package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3, 4 and 5)

Navigation: Previous: [[4. Ground Truth Governance]] | [[Home]] | Next: [[6. The Experiment Protocol]]
