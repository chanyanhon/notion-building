# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: use this page to tell a user where the demo repo is, how to run it, how it relates to the real tools, and what it deliberately leaves out. Do not claim the demo is the production code, and do not claim that every demo tool has a production counterpart: the economics model, the scenario generator and the A/B verdict tool have none. The production facts on this page come from reading the scripts and their source modules (on 2026-11-27); no production command was executed for this page. Never advise a user to load real documents, real extracted values or real ground truth into the demo folder (see "Never load real documents" below).

---

## Where it is

The demo repo is the folder `confidence_economics_demo` next to these pages, in the workspace at `notion/confidence-and-review-economics/confidence_economics_demo/`. It is a plain folder of files with no dependencies and no network access. To share it, copy the folder. It is not a repository of its own and has no remote.

## What you need

- Python 3. The 112 tests pass on Python 3.12.4, the only version tried. A different minor version could change the random streams and with them the printed numbers (see the demo README).
- A shell. The commands in this series were written for macOS and Linux. The `sed -i ''` used in [[Appendix F: Demo Repo Exercise]] is the macOS form (on Linux write `sed -i`).
- Nothing else. No packages, no accounts, no data. The demo can run from any folder, because it finds its files from its own location.

## Layout

```
confidence_economics_demo/
  README.md                  what it is, how to run it, mapping, limits
  EXPECTED_OUTPUT.md         real output of 24 commands with exit codes, captured by tools/capture_expected.py
  gates.json                 VERIFIED gates (candidate and condition) and ILLUSTRATIVE business thresholds
  economics_params.json      ILLUSTRATIVE and fictional parameters, sensitivity grid, the page 5 worked example
  data/
    baseline_cells.csv         480 cells of the baseline scenario: doc, layout, field, primary, validator, truth
    compare_pairs.csv          15 reading pairs for `compare`
  tools/
    run_demo.py                entry point: scenarios | compare | metrics | economics | gate | ab | traps
    confidence.py              the comparator in two modes (service, experiment) and the correctness rule
    scenarios.py               the seeded generator, the noise model and the seven scenarios
    metrics.py                 confidence metrics, per field, tiny-n flag, Wilson interval, data quality
    economics.py               workload, risk, break-even, sensitivity
    gate.py                    condition gates, candidate gates, ILLUSTRATIVE business thresholds
    ab_noise.py                seeded repeats, noise band, verdict
    report.py  common.py       table and CSV output; paths and exit codes
    generate_data.py           write or --check data/
    capture_expected.py        regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py         112 unittest tests
```

Everything in `data/` is generated: `generate_data.py` reproduces it exactly, and a test fails when it drifts. Nothing is generated when you run the tools, except that Python may leave `__pycache__` folders; set `PYTHONDONTWRITEBYTECODE=1` to avoid them.

## Run the checks

```
python3 -m unittest discover -s tests -v
python3 tools/capture_expected.py --check
python3 tools/generate_data.py --check
```

Expected: `Ran 112 tests ... OK` (about 6 seconds), then `PASS`, then `PASS: data/ is up to date`. One test fails when `EXPECTED_OUTPUT.md` is out of date, so the output shown in [[9. Live Demo: The Confidence Economics Demo Repo]] is checked mechanically.

## How the demo maps to production

The demo is a model of the rules, not a copy of the code. Production paths are relative to the workspace root, or to the service repository where stated.

| Demo | Production | Same idea | Difference |
|---|---|---|---|
| `tools/confidence.py`, mode `service` | `app/pipeline/confidence/comparison.py` in the service repository (`compare_field`, `classify_confidence`, the canonical and normalised helpers) | Order: both empty, exact, canonical, normalised make HIGH; fuzzy at or above 85 and none make LOW; fuzzy never makes HIGH | Production adds a kana fold applied before both tiers, middle-dot and time-of-day rules, a two-digit-year expansion that depends on today's date, and a fixed list of name fields (the demo has one invented name field). Production uses `rapidfuzz` token-sort ratio, the demo `difflib`; the tier decision is the same because fuzzy is LOW either way |
| `tools/confidence.py`, mode `experiment` | `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` (`compare_value`, `canonicalize`, `score_document`) | Exact and canonical make HIGH, everything else is `none` and LOW; no fuzzy score | Production takes the name-field and middle-dot lists from the evaluation policy; the demo hard-codes one name field and no middle-dot rule |
| `score_against_truth` in `tools/confidence.py` | The correctness rule of the evaluation policy: canonical equality of the primary value with ground truth (`docs/guide/metrics-and-privacy.md`) | Correctness never uses the normalised tier, so a value that agrees only through the normalised tier can be HIGH and wrong | Production applies the policy's field rules (name, middle dot, lists); the demo applies the canonical rules of its own comparator |
| `confidence_metrics` in `tools/metrics.py` | `evaluate_confidence_rows` in `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py` | Same keys and denominators: HIGH coverage, LOW coverage, HIGH precision, escaped HIGH-wrong over all rows, LOW error recall over all wrong rows, LOW false positive rate over LOW rows, the HIGH split into non-empty and empty predictions | Production returns `0.0` for an undefined rate (page 4); the demo returns `0.0` too but also lists the undefined names and prints `n/a`. Production also has the `exact_*` variants of precision, escaped rate and recall; the demo does not |
| `summarize` in `tools/metrics.py` (blank-cell and accuracy lines) | `aggregate_documents` in the same file (`coverage.missing_prediction`, `coverage.hallucinated_non_null`, `quality.*`) | Missing prediction over non-empty truth; invented value over blank truth | Production has more (macro averages over documents, normalised and fuzzy accuracy, presence precision, recall and F1, empty-document coverage); the demo prints two coverage figures and accuracy |
| `per_field`, the tiny-n flag and `wilson_interval` | The UAT snapshot's `field_statistics.csv` (LOW over HIGH plus LOW, per form-field pair; `uat-confidence.md`) and the rule "show the count next to the rate" | Per form-field pair, count beside the rate | The star at 30 rows is a demo choice (the repository only says to print the count). Production has a Wilson interval, but for exact accuracy, not for per-field LOW rates |
| `pool_rows` | The pooling of counts across repeats in `build_condition_summary` (`ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/aggregation.py`) | Pool the counts, then divide; never average rates | The demo pools rows; production pools stored run counts from MLflow |
| `gate.py` condition gates | The defaults of `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py` and `build_condition_summary` | The same nine modelled limits: three repeats, mean accuracy at least 0.90, worst repeat at least 0.87, range at most 0.03, HIGH precision at least 0.96, escaped HIGH-wrong at most 0.04, LOW error recall at least 0.20, missing validator output zero, confidence coverage 1.0; statuses eligible, provisional, blocked | Production also gates mean latency (default 8.68 s), retries (default 0) and "all repeats finished"; the demo lists them as SKIP and uses the option names, not the gate names. Production counts missing validator output in cells (rows without a validator reading), the demo counts documents. Production coverage is confidence rows over fields evaluated; the demo's coverage gate is trivially 100 percent. A failed repeat makes production `blocked` even with fewer repeats than required. Exit codes: production `0` only for eligible and `1` otherwise; the demo uses `3` for provisional |
| `gate.py` candidate gates and `tools/ab_noise.py` | `docs/guide/metrics-and-privacy.md` ("Gates for a candidate fix"), the BU Bugfix agent, phase 2 (`.github/agents/bu-bugfix.agent.md`), and the ticket checklist (`case.py plan`, `case.py step`) | Gates against the worst baseline run; staged 1 + 1 then 3 + 3; a failed gate means another lever or an owner-accepted trade-off; inconclusive means measure more | **No production code computes this verdict.** In production the gates are applied by the agent and the owner and recorded in the case. The demo automates the logic and adds rules of its own: the min-to-max band as the noise band, `WITHIN_NOISE` for a violation smaller than the baseline spread, and exit code 3. The repository does not record a numeric noise threshold |
| `tools/economics.py`, `economics_params.json` | **No production equivalent** | The model of page 5: review hours, silent wrong values, break-even | The repository measures rates; minutes, costs and capacity come from the business owner. All demo parameters are ILLUSTRATIVE and fictional. The threshold decision record in [[Appendix A: Templates]] is the production-side artifact |
| `tools/scenarios.py` | **No production equivalent** | Seeded, paired scenarios that change one thing | Production noise is real model non-determinism on real documents, run through `repeat_condition.py` and `run_json_confidence.py` ([[Appendix C: Command Reference]]). The demo's noise is independent per cell and field |
| `run_demo.py traps` | **No production equivalent** | The denominator traps of page 4 | The rule lives in the metrics guide; the UAT snapshot computes the rate per form-field pair |
| `gates.json`, section `business_thresholds_ILLUSTRATIVE` | **No production equivalent** | A form-wide limit and a per-field limit side by side | The repository sets no LOW-rate limit. Business thresholds are an owner decision |
| `data/baseline_cells.csv` | The confidence results of a run (`confidence_results.json`) plus a two-row-header ground-truth CSV | One row per field per document with both readings and the truth | The demo file is flat and synthetic, one row per cell |
| `tests/test_demo.py` | The test suites of `ocr_eval_mlflow` (`docs/maintenance.md`) | Tests pin the rules | The demo tests also check that `EXPECTED_OUTPUT.md` is current. They say nothing about the production code |

Not in the demo at all: the UAT capture, validation and review-queue scripts, the MLflow store, the matrix and factor runners, lane B and its override, review images, the validator on-boarding steps, the config snapshot and model checks. They are in [[Appendix C: Command Reference]] and [[7. Changing Confidence Safely]].

## Differences and limits of the demo

- **All rates come from invented noise.** They show how the formulas behave, not how any real form or model behaves.
- **The comparator omits rules the synthetic fields do not need** (kana folding, middle-dot unification, time of day, two-digit years). Two-digit years are left out because they depend on the date and would break determinism. Real LOW rates on real forms depend on those rules.
- **Escaped HIGH-wrong in service mode comes from two sources.** In the baseline, 7 rows: 3 agree only through the normalised tier (strict mode makes them LOW) and 4 are exact agreements on a wrong value. Whether a case-only difference is "wrong" for the consumer is a business question; the demo follows the repository policy.
- **The per-field table lists only the eight demo fields.** A cells file with other field names scores correctly overall but its per-field table is empty (all `n/a`). See "How to adapt it" below.
- **The economics use one flat cost per wrong value and one flat time per reviewed cell.** Real costs are per field, and reviewers fix less than every error (`share_of_wrong_fixed_by_reviewer`, shipped as 1.0).
- **Eight fields and 60 documents is a small sample on purpose.** An A/A check can separate by chance (about 1 in 10 with 3 + 3 repeats, according to the demo README). The seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds. More repeats widen the min-to-max band; more documents narrow the noise (Exercise 5).
- **A PASS is not approval.** There is no latency, no per-document review and no real-job check in the demo.
- **Input checks are minimal.** `--docs` below 1, a negative `--counts` value, all-zero counts, `economics --comparator` and a cells file with a missing required column (the `layout` column is required) all stop with a one-line message and exit code 2. Beyond those checks the demo trusts its input; a production tool would validate more.

## How to adapt it to your own data

First decide what you want, because the safe paths and the unsafe path differ.

| You want | Safe path | Steps |
|---|---|---|
| The metrics of your own outcome counts | Numbers only. No values enter the demo | Count the four outcomes per form-field pair with the production tools in your private runtime area. Then run `python3 tools/run_demo.py metrics --counts <HIGH-correct> <escaped HIGH-wrong> <false alarm> <caught error>` once per pair. The command prints every rate with its numerator and denominator |
| The price of your own rates | Numbers only | Copy the demo folder to a private place. In the copy, edit the rates under `worked_example` in `economics_params.json` and the parameters under `parameters` with the numbers the business owner gives you. Run `python3 tools/run_demo.py economics --source worked-example` in the copy. The output says ILLUSTRATIVE; do not paste it as a result without the owner's parameters. Record the decision with the template in [[Appendix A: Templates]] |
| The verdict logic on your own run summaries | Numbers only | Not supported by a command: `ab` generates its own cells. Keep the written rules of [[7. Changing Confidence Safely]] and [[Appendix E: Threshold and Gate Rules]] and apply them to your condition summary |
| A cells file with your own field names | Only with values that are not customer data (for example values you invented to mimic the formats) | See below |

**Format of a cells file** (UTF-8 CSV, one header row, one row per cell). All six columns are required, even when you have one layout:

| Column | Content |
|---|---|
| `doc` | An anonymous document id |
| `layout` | A layout label (any text, for example `A`). The reader requires the column; only the built-in `traps` view, which uses generated data, groups by it |
| `field` | The field name |
| `primary` | The primary reading (empty text for a missing value) |
| `validator` | The validator reading |
| `truth` | The ground-truth value (empty text if the field is blank) |

A missing value and an empty value are the same reading. Score it with `python3 tools/run_demo.py metrics --cells-csv <file> [--comparator experiment]`. The command prints counts and rates, never the cell values. A file with 9 cells and three invented field names printed `Four outcomes: HIGH-correct 6 | escaped HIGH-wrong 1 | false alarm (LOW, primary right) 2 | caught error (LOW, primary wrong) 0` in the service mode; its per-field table was empty, which is the limit above.

**Per-field table for your own fields.** The per-field table of `run_demo.py` is fixed to the eight demo fields, and the scenario module refuses field names it has no noise rates for, so editing the field list alone breaks the demo. Use the functions directly, from the demo folder:

```
import sys
sys.path.insert(0, "tools")
from pathlib import Path
from generate_data import read_cells_csv
from metrics import per_field, score_cells

rows = score_cells(read_cells_csv(Path("my_cells.csv")), "service")
for name, s in per_field(rows, ["invoiceNo", "total", "note"]).items():
    print(name, s["confidence.rows"], s["count.low_total"], s["count.high_wrong"], s["count.low_wrong"])
```

Each line prints the field, its rows, LOW rows, escaped HIGH-wrong rows and caught errors. The summary dictionary has every metric key (`confidence.high_precision` and so on).

**Name fields.** The canonical step removes internal whitespace only for the fields in `NAME_FIELDS` in `tools/confidence.py` (one invented field in the shipped file). Put the name fields of your own forms there, in a copy, and keep the rule symmetric (both sides).

Four rules when you adapt it:

1. **Change the demo, not the question.** If a rule of your comparator is missing in the demo, say so next to the number; do not tune the data until the demo agrees with production.
2. **Keep every denominator printed.** A rate without its count is the mistake the demo exists to prevent.
3. **Keep the gates honest.** The verified gates mirror defaults of a tool; if the tool changes, change `gates.json` in your copy and say so. Business thresholds are the owner's: replace the ILLUSTRATIVE ones only with an approved decision record.
4. **Keep the expected-output check.** After an intentional change, run `python3 tools/capture_expected.py` in your copy, read the diff, and keep `--check` in your routine.

## Never load real documents

Do not put real documents, real extracted values, real ground truth, customer identifiers, ticket ids, job ids or secrets into the demo folder, a cells file in it, or a page of this series.

- `compare` prints the reading pairs it is given, in clear (`repr` of each value). Only the synthetic pairs of `data/compare_pairs.csv` belong there.
- A cells file holds the values on disk. The folder is meant to be copied and shared; a real file in it travels with every copy and can be committed by mistake.
- `metrics` and `traps` print counts only, but the file you pass them is still the data.
- Customer data (inputs, ground truth, predictions, evidence) stays in the git-ignored runtime and case folders, and counts, hashes and field names are what leave them. That is the same rule as the rest of the workspace ([[Appendix G: Common Mistakes]]).

When you need numbers from real data, compute the counts in the private area and carry only the counts across.

## Data note

Every value in the demo is invented. Field names, documents, layouts, names, hospital names, amounts and ids are synthetic, generated from small word lists with a fixed seed. Every economics parameter and every business threshold is ILLUSTRATIVE and fictional. The verified gates are defaults of a production tool, labelled as such in `gates.json`. Do not replace them with real data, and do not paste output from your own workspace into the demo or into these pages.

---

Related: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix C: Command Reference]] | [[5. From Metrics to Review Workload and Risk]]

Back to [[Home]]
