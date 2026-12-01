# 7. Comparators, Scorers and the Noise Rules

Navigation: Previous: [[6. The Experiment Protocol]] | [[Home]] | Next: [[8. Case Studies: Numbers That Lied]]

---

**Time:** 8 minutes. Spend three minutes on the three comparisons (the table), three on the noise rules (A/A, contract, concurrency), two on reuse before rerun.
**Say this:** "Before two numbers can be compared, three things must be equal: what the word 'match' meant, how much the baseline moves by itself, and the conditions the runs ran under. If any of the three is unknown, the honest answer is 'not comparable', and that is a result, not a failure."

## Why a separate page

Page 5 defined the metrics and page 6 the order of work. Both quietly assume that a "match" means one thing and that two runs can be put side by side. Neither is automatic. This page lists the places where the assumption breaks and the rule for each.

## Three comparisons that all say "match"

| # | What is compared | Where it runs | Rule for a match | Used for |
|---|---|---|---|---|
| 1 | Primary reading against validator reading of the same document, in the **deployed service** | `app/pipeline/confidence/comparison.py` in the service repository | exact, canonical or normalised = HIGH; fuzzy (token-sort ratio at or above 85) or no match = LOW; both empty = HIGH | The HIGH/LOW label customers see |
| 2 | The same two readings, in the **experiment confidence scorer** | `confidence/scorer.py` in the experiment package | exact or canonical = HIGH; everything else = LOW (no normalised tier, no kana folding, no time-of-day rules) | HIGH/LOW labels in experiment runs |
| 3 | Prediction against **ground truth**, in the evaluation policy | `evaluation/policies.py` | Reports exact, canonical, normalised and fuzzy flags; the decision metric counts **canonical** | Correctness: `quality.canonical_micro`, `confidence.high_precision`, escaped HIGH-wrong |

Two consequences:

1. **Canonical decides correctness in an experiment.** Exact, normalised and fuzzy are diagnostics. The guide says never to call a field wrong from an exact mismatch alone.
2. **The service and the experiment scorer disagree on one tier.** A pair that differs only in case, spacing or listed punctuation is HIGH in the deployed service and LOW in the experiment scorer. Until the two are reconciled, write down which comparator produced the labels and never compare labels from one against labels from the other. The full story, with synthetic pairs, is on page 3 and page 4 of the package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk". This package only keeps the rule.

An older sentence in our notes said that all three match types count as correct (Case HA). That is true of the service comparator (row 1) and false of the experiment scorer and of ground-truth correctness (rows 2 and 3). The code wins.

### What canonical means is a policy, not a constant

The evaluation policy for a form carries the settings that change what "canonical" accepts: `canonical_name_fields` (internal whitespace ignored), `canonical_middledot_fields` (middle-dot variants unified), `gt_skip_columns` (fields never scored), and the fuzzy thresholds. A different policy is a different scorer. That is why the policy hash is one of the comparability checks below.

### Lists are compared as items

If the API returns a field as a list, the scorer splits both the prediction and the ground truth with the service separators before comparing, so a list is never wrong only because of its shape (Case AQ: list fields returned correctly but scored as text). When a field looks wrong, rule out a scoring artifact before touching the pipeline. The same habit saves time for width-only differences: both readings are already equal after normalisation, so the real cause of that LOW was elsewhere, in recognition (Case S).

## The noise band and the A/A control

Two runs of the same configuration on the same data differ. The size of that difference is the **noise band**, and a change smaller than the band is not a result.

| Term | Meaning | How to get it |
|---|---|---|
| Baseline spread | The range of a metric across the baseline repeats (for example escaped HIGH-wrong 12, 13, 13) | Stage 2 of page 6: 3 baseline repeats |
| A/A check | Judging collateral changes against that spread | Read after stage 2 |
| A/A control | A candidate arm that should change nothing, for example an edit to an unrelated row | Run when you doubt the noise level or when the candidate is a wording edit |
| Cell consistency | Per cell across repeats: share of repeats that agree with the majority value | `scripts/run/run_variance.py` |

**Case AB (one case).** An A/A control on a whole-page prompt, a reword of an unrelated row, gave escaped HIGH-wrong of 14, 14 and 17 against 12, 13 and 13 for the three baseline repeats. Any prompt edit moved HIGH-wrong into that range, so prompt-only gates on this form need an A/A control next to them. The notes of the same form add that unrelated fields flipped in 3 of 4 prompt variants (at temperature 0), and that baseline repeats differed on 5 fields without any change. Lesson: judge a change against 3 baseline repeats, never against one.

`run_variance.py` takes one run JSON per repeat (`--run-json`, repeatable; each file needs a run id and a documents object), optional `--field` names and an output folder. It writes `variance_report.json`, `variance_summary.json` and three CSVs (detail, per field, per document). A cell is graded by consistency: 100 percent agreement is HIGH, 80 percent or more MEDIUM, lower LOW. Do not confuse this grade with the service's HIGH/LOW: it measures agreement between repeats, not between two readers. `repeat_condition.py` plans and runs repeats of one condition (`--repeat-count`, default 3; `--skip-repeats`; `--dry-run`; `--aggregate`).

## The execution contract and the two kinds of "no verdict"

Two runs are comparable only when the conditions that change results are equal. The metrics guide lists the execution contract: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort. Latency is comparable only with an identical contract; otherwise report **not comparable**. The matrix plan records four of these items in its metadata (parallel, document concurrency, request timeout, maximum retries). Check the rest in the run's configuration; do not assume them.

The workbench checks a pair of runs on six identities and returns one of three statuses:

| Check | What must be equal |
|---|---|
| `form` | Same form |
| `dataset_release` | Same dataset release (with `form`, this is the identity scope) |
| `evaluation_hash` | Same evaluation definition |
| `document_set_hash` | Same documents |
| `field_policy_hash` | Same field policy |
| `execution_contract_hash` | Same execution contract |

| Status | When | What you may say |
|---|---|---|
| `PASS` | All six present and equal | The pair can be compared |
| `NOT_COMPARABLE` | All present, at least one differs | The numbers measure different things. Say so; do not subtract them |
| `UNAVAILABLE` | At least one is missing or empty | We cannot tell. A missing identity is never treated as equal |

`UNAVAILABLE` wins when both apply: a missing check hides a mismatch, so the status stays "cannot tell". The same idea runs through the metrics: missing ground truth is unavailable, never zero.

**Case Q (one case).** A model or settings change on another service was read once per warm container, so the arm never ran the new model. The effective value in the runtime log, not the intended value, goes into the identity. **Case AU** is the input twin: the evaluation harness rendered images larger than production did, so a gain on the harness was not a gain on the service. Parity of inputs belongs to the contract too.

## The concurrency rule

| Setting | Rule | Source |
|---|---|---|
| Baseline document concurrency | 1. The controlled manager matrix refuses any other value | Experiment guide; `run_factor_matrix.py` |
| Concurrency above 1 | Load evidence, not a baseline: record it beside the latency | Experiment guide |
| Validator-only runs | Cap at 3; 6 hung once | Project note (Case CS) |

**Case CS (one case).** A validator-only run hung at concurrency 6. The working rule became a cap of 3. A cap is a safety setting, not a speed claim: a latency measured at 3 is not comparable with one measured at 1.

## The per-document check

An aggregate hides who paid for it. After every comparison, list the documents whose target field got worse, with a class (whitespace, dropped, substituted, extra, empty). The paired analysis keeps outcome counts per field and per document for exactly this reason. **Case AG (one case):** correct reads on the main test rose from 12 or 13 to 19 of 21, and one printed-layout document got worse; the release shipped with that regression accepted in writing. Page 6 holds the rule; this page holds the habit: no verdict without the list.

## Reuse before rerun

Runs cost time and provider load, and a rerun in a different session is a different experiment (Case HN, page 6). Before launching any arm, look for an existing one:

1. Find the run ids in the case record, or list runs by the ticket tag with the tracking client (never open the tracking database file directly) or with `ticket_runs_summary.py`.
2. Arms are told apart by the dataset-version label and the role tag (baseline or candidate). Per-document results and `field_summary.json` are artifacts of the run: read them there for per-cell comparisons.
3. Rerun only when no arm exists, or when its dataset version, code commit or configuration differs from what the comparison needs. Say why in the case.
4. Never search scratch folders: they are cleaned, and they hold nothing after a day.

**Case HP (one case, from our working notes).** A comparison needed an older arm. The search went to scratch folders, which are cleaned, and a small arm was rerun although the tracking store already held it. The rerun was wasted work. Look in the store first, and label every new run so it can be found later.

## Key takeaways

1. Write down which comparator made the labels: the service accepts exact, canonical and normalised as HIGH; the experiment scorer accepts exact and canonical; correctness against ground truth counts canonical.
2. Judge a change against the baseline's own spread, and add an A/A control when the candidate is a wording edit.
3. Compare runs only when all six identities are present and equal: `NOT_COMPARABLE` means different, `UNAVAILABLE` means unknown, and neither is a pass.
4. Treat concurrency above 1 as load evidence, cap validator runs at 3, and never compare latencies across contracts.
5. List every worse document, and look in the tracking store before you rerun anything.

---

Related: [[6. The Experiment Protocol]] | [[5. Metrics and Denominators]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Gate and Decision Rules]] | package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (pages 3 and 4) | package "Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing"

Navigation: Previous: [[6. The Experiment Protocol]] | [[Home]] | Next: [[8. Case Studies: Numbers That Lied]]
