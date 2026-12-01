# Appendix D: Metric Dictionary

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Gate and Decision Rules]]

> AI reader note: this is the single list of metric names, definitions, denominators and sources used on the earlier pages. Quote the denominator whenever you quote a rate. Do not invent metric names. The authoritative text is `docs/guide/metrics-and-privacy.md`; the code is `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` and the catalogue in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/contracts.py`. If this page and the code disagree, the code wins and the page has a bug. The deployed service uses a different, wider comparator to decide HIGH than the experiment scorer; the HIGH and LOW definitions are owned by the presentation "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4).

---

## How to read this page

- Names are the metric keys stored on each tracked run. "Denominator" is the population the rate is divided by. A rate without its denominator is incomplete.
- **Source** names the function that computes the value: `aggregate_documents` and `evaluate_confidence_rows` in `metrics.py`, `build_smoke_report` in `tracking/smoke_report.py` (which stores them on the run), or the workbench analysis `paired_analysis.py`.
- **Reported** means stored on the run as a key. **Derived** means computed later from stored counts or rows, in an analysis or report, and not stored as a run key.
- **Catalogue** says whether the key is listed in the contract catalogue `iter_metric_definitions()` (`contracts.py`). A key can be stored without being catalogued; say so rather than guessing.
- Correctness in every row below means correctness against ground truth under the form's evaluation policy: **canonical decides**, exact, normalised and fuzzy are diagnostics. Never call a field wrong from an exact mismatch alone.

## Quality (correctness)

| Metric | Definition | Denominator | Source | Status | Catalogue | Use |
|---|---|---|---|---|---|---|
| `quality.canonical_micro` | Canonical matches over all evaluated fields | Evaluated fields | `aggregate_documents` | Reported | Yes | The decision metric |
| `quality.canonical_macro` | Mean of per-document canonical accuracy | Documents | `aggregate_documents` | Reported | No | Weights every document equally |
| `quality.primary_canonical_micro` | Canonical matches of the primary extraction (the same aggregate, stored under the primary name) | Evaluated fields | `build_smoke_report` | Reported | Yes | Extraction quality before the validator |
| `quality.exact_micro` | Exact matches over all evaluated fields | Evaluated fields | `aggregate_documents` | Reported | Yes | Diagnostic |
| `quality.exact_macro` | Mean of per-document exact accuracy | Documents | `aggregate_documents` | Reported | Yes | Diagnostic |
| `quality.normalized_micro`, `quality.normalized_macro` | Normalised matches (NFKC plus trim) over all fields, or averaged per document | Evaluated fields; documents | `aggregate_documents` | Reported | micro: Yes; macro: No | Diagnostic in the experiment scorer |
| `quality.fuzzy_micro`, `quality.fuzzy_macro` | Fuzzy-threshold matches (token-sort ratio at or above the policy threshold, default 90) | Evaluated fields; documents | `aggregate_documents` | Reported | micro: Yes; macro: No | Diagnostic, a near miss |
| `quality.avg_fuzzy_score` | Mean fuzzy score, 0 to 100 | Evaluated fields | `aggregate_documents` | Reported | Yes | Diagnostic |
| `quality.exact_micro_ci_lower`, `quality.exact_micro_ci_upper` | Wilson 95 percent interval for the exact micro rate | Evaluated fields | `aggregate_documents` | Reported | No | Judge small samples |
| `quality.exact_doc_std` | Standard deviation of per-document exact accuracy (population form, divides by the number of documents; 0 for fewer than 2 documents) | Documents | `aggregate_documents` | Reported | No | Spread across documents. Exact only, not canonical |
| `quality.validator_canonical_micro`, `_exact_micro`, `_normalized_micro`, `_fuzzy_micro`, `quality.validator_avg_fuzzy_score` | The same measures for the validator output | Validator-measured fields | `build_smoke_report` | Reported | Yes | Validator quality |
| `evaluation.documents_evaluated`, `evaluation.fields_evaluated` | Documents and cells that were actually scored | Documents; cells | `build_smoke_report` | Reported | No | After a BU promotion, `fields_evaluated` must equal the confirmed fields |
| `evaluation.validator_documents_evaluated`, `evaluation.validator_fields_evaluated` | The same counts for the validator | Validator-evaluated documents and fields | `build_smoke_report` | Reported | Yes | Validator coverage |

Rule: canonical decides. The same pair of values can be exact-wrong and canonical-right (a width-only difference), so an exact mismatch alone is never "wrong".

## Presence and coverage

| Metric | Definition | Denominator | Source | Status | Catalogue |
|---|---|---|---|---|---|
| `coverage.non_null_prediction` | Predicted non-null fields | Evaluated fields | `aggregate_documents` | Reported | Yes |
| `coverage.gt_non_null` | Ground-truth non-null fields | Evaluated fields | `aggregate_documents` | Reported | No |
| `coverage.missing_prediction` | Ground truth has a value, prediction empty | Cells whose ground truth is non-empty | `aggregate_documents` | Reported | No |
| `coverage.hallucinated_non_null` | Ground truth blank, prediction has a value (blank false positive) | Cells whose ground truth is blank | `aggregate_documents` | Reported | No |
| `coverage.empty_document` | Documents with no usable predicted value | Evaluated documents | `aggregate_documents` | Reported | Yes |
| `presence.precision`, `presence.recall`, `presence.f1` | Non-null presence: true positives over predicted non-null, over truth non-null, and F1 | Standard definitions over cell presence | `aggregate_documents` | Reported | No |
| `count.non_null_predictions`, `count.non_null_ground_truth`, `count.missing_predictions`, `count.hallucinated_non_null`, `count.empty_documents`, `count.presence_tp`, `count.presence_fp`, `count.presence_fn`, `count.presence_tn` | The underlying counts | Cells or documents | `aggregate_documents` | Reported | No |
| `coverage.validator_*`, `presence.validator_*`, `count.validator_*` | The same set for the validator output | Validator-evaluated cells | `build_smoke_report` | Reported | Validator rates: Yes |

## Confidence routing

Correctness here is canonical correctness against ground truth, joined to the HIGH or LOW label that the lane produced. The label comes from the comparison the lane used (the deployed service comparator in service lanes; the experiment confidence scorer in standalone runs): say which. A cell can be HIGH and wrong, or LOW and right.

| Metric | Definition | Denominator | Source | Status | Catalogue |
|---|---|---|---|---|---|
| `confidence.rows` | Rows that carry a HIGH or LOW label and were scored | n/a (the count) | `evaluate_confidence_rows` | Reported | No |
| `confidence.high_coverage` | HIGH rows | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.low_coverage` | LOW rows | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.high_precision` | Canonical-correct HIGH rows | HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.high_precision_non_null` | Correct HIGH rows with non-null predictions | Non-null HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.high_null_correctness` | Correct HIGH rows with null predictions | Null HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.escaped_high_wrong` | Canonical-wrong HIGH rows | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.low_error_recall` | Canonical-wrong LOW rows | All canonical-wrong rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.low_false_positive_rate` | Canonical-correct LOW rows: the share of LOW cells that were not errors | LOW rows | `evaluate_confidence_rows` | Reported | No |
| `confidence.exact_high_precision` | Exact-correct HIGH rows (diagnostic) | HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.exact_escaped_high_wrong` | Exact-wrong HIGH rows (diagnostic) | All confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `confidence.exact_low_error_recall` | Exact-wrong LOW rows (diagnostic) | All exact-wrong rows | `evaluate_confidence_rows` | Reported | Yes |
| `count.high_correct`, `count.high_wrong` | Canonical-correct and canonical-wrong HIGH rows | HIGH rows; confidence rows | `evaluate_confidence_rows` | Reported | Yes |
| `count.high_non_null_total`, `count.high_non_null_correct`, `count.high_null_total`, `count.high_null_correct` | The null and non-null splits of the HIGH rows | HIGH rows | `evaluate_confidence_rows` | Reported | Yes |
| `count.low_total`, `count.low_correct`, `count.low_wrong`, `count.total_wrong` | LOW rows, correct and wrong LOW rows, all canonical-wrong rows | Rows | `evaluate_confidence_rows` | Reported | Yes |

Derived figures (not stored as run keys):

| Figure | Definition | Denominator | Where computed | Status |
|---|---|---|---|---|
| LOW percentage in reports | `LOW / (HIGH + LOW) * 100` per form-field pair; show the LOW count next to it | HIGH plus LOW rows of that pair | The confidence analysis scripts (for example `scripts/uat/analyze_uat_confidence.py`), `docs/guide/metrics-and-privacy.md` | Derived |
| Escaped HIGH-wrong over all rows | HIGH-wrong rows over all HIGH and LOW rows (equal to the key `confidence.escaped_high_wrong`) | All confidence rows | `paired_analysis.py` (`escaped_high_wrong_all_rows`) | Derived |
| Escaped HIGH-wrong over HIGH rows | HIGH-wrong rows over HIGH rows | HIGH rows | `paired_analysis.py` (`escaped_high_wrong_high_rows`) | Derived |

State which denominator you use: with 6 wrong cells among 80 HIGH rows out of 100, the two variants are 0.06 and 0.075 (ILLUSTRATIVE). A LOW row is not an error until a reviewer or a ground-truth comparison says so.

### The comparator statement, corrected

- Experiment scoring and ground-truth correctness: **canonical decides**. `canonical_match` is true when the symmetric, field-aware clean-up makes prediction and ground truth equal, so an exact match is also canonical. `normalized_match` (NFKC plus trim) is a separate diagnostic flag, not a correctness tier.
- The deployed service comparator: exact, canonical **or normalised** gives HIGH; fuzzy or no match gives LOW. Its normalised tier is wider than the experiment diagnostic of the same name.
- The experiment confidence scorer (`confidence/scorer.py`): exact or canonical gives HIGH, everything else LOW.
- An older note said that all three match types count as correct. That is true only of the deployed service comparator (Case HA).

## Run and reliability

| Metric | Definition | Denominator | Status | Catalogue |
|---|---|---|---|---|
| `run.documents_requested`, `run.documents_processed`, `run.documents_succeeded`, `run.documents_failed` | Document counts | Requested or processed documents | Reported | Yes |
| `run.document_concurrency` | Maximum concurrent documents used by the lane adapter | Configured value | Reported | Yes |
| `run.fields_extracted` | Mean extracted field slots per processed document | Processed documents | Reported | Yes |
| `response.logical_documents_requested`, `_succeeded`, `_failed` | Documents that satisfied the logical endpoint response contract | Requested documents | Reported | Yes |
| `reliability.retry_total`, `reliability.docs_with_retry` | Retry attempts, documents with a retry | Timed documents; documents | Reported | Yes |
| `reliability.error_count`, `reliability.docs_with_error` | Normalised lane errors, documents with an error | Run errors; documents | Reported | Yes |

The retry rate gate (at most 5 percent) is a derived figure: documents with a retry over documents run.

## Latency

| Metric | Definition | Denominator |
|---|---|---|
| `latency.total.mean_s` | Mean end-to-end time per evaluated document | Timed documents |
| `latency.total.p95_s` | 95th percentile (nearest rank) | Timed documents |
| `latency.primary.median_s`, `latency.primary.p95_s` | Primary extraction time | Primary-timed documents |
| `latency.validator.median_s`, `latency.validator.p95_s` | Validator extraction time | Validator-timed documents |

All are reported and catalogued. Comparable only under an identical execution contract (parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort). Otherwise report "not comparable". Concurrency above 1 is load evidence.

## Run identity tags (not metrics)

`ocr_eval.gt_sha256`, `ocr_eval.gt_scope_sha256`, `ocr_eval.dataset_kind`, `ocr_eval.bu_snapshot_id`, `ocr_eval.bu_snapshot_hash`, `ocr_eval.ticket`, `ocr_eval.role`. The matrix `dataset_hash` covers the inputs only; the ground-truth identity is `gt_sha256`.

## Comparability identities (derived by the workbench)

`form`, `dataset_release`, `evaluation_hash`, `document_set_hash`, `field_policy_hash`, `execution_contract_hash`. All present and equal: `PASS`. All present and one differs: `NOT_COMPARABLE`. One or more missing: `UNAVAILABLE`, which wins over a mismatch.

## Sample-size cheat sheet

| Population | One unit moves a rate by |
|---|---|
| 12 documents | about 8 points |
| 44 documents | about 2.3 points |
| 300 cells (demo) | about 0.33 points |
| 20 blank cells | 5 points |

---

Related: [[5. Metrics and Denominators]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix B: Glossary and FAQ]] | [[Appendix E: Gate and Decision Rules]]

Back to [[Home]]
