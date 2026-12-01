# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: use this page to tell a user where the demo repo is, how to run it, how each part relates to the real code, and what it deliberately leaves out. Do not claim the demo is the production code, and do not present its gates as the approval procedure. The mapping below was read from the demo's own `check_parity.py` and the module headers, and the paths were checked to exist at the time of writing; names of real modules are repository paths, not links. All demo data is synthetic (SIMULATION).

---

## Where it is

The demo repo is the folder `eval_trust_demo` next to these pages, in the workspace at `notion/ocr-eval-trust-framework/eval_trust_demo/`. It is a plain folder of files with no dependencies and no network access. To share it, copy the folder. Work in a scratch copy: `W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W`.

## What you need

- Python 3.12 or newer (the tests and every page in this package were run on 3.12.4).
- Nothing else for the demo: standard library only, no packages, no accounts, no data.
- Optional: the real repository next to the demo and the package `pydantic`, for `tools/check_parity.py`. Without them it prints SKIPPED (exit 3) and the related test is skipped.

## Layout

```
eval_trust_demo/
  README.md
  EXPECTED_OUTPUT.md          real output of 79 commands, captured by capture_expected.py
  gates.json                  gate settings
  .gitignore                  generated folders are not versioned
  tools/
    common.py                 hashing, two-row-header CSV I/O, normalisation
    synth.py                  synthetic ground truth, local sources, simulated runs (seeded)
    ledger.py                 the ground-truth version ledger
    pin.py                    the newest-frozen pin check
    comparability.py          NOT_COMPARABLE and UNAVAILABLE rules
    variance.py               run-to-run stability of predicted values
    abgate.py                 score runs against a version, then gate
    capture_expected.py       writes or checks EXPECTED_OUTPUT.md
    check_parity.py           read-only comparison with the real code
  tests/test_demo.py          128 tests
```

Generated when you run the commands (git-ignored): `datasets/`, `runs/`, `cases/`, `local_sources/`, `.synth/`. Delete them to start again.

## Run the checks

```
python3 -B -m unittest discover -s tests       # 128 tests, about 9 seconds
python3 -B tools/capture_expected.py --check   # PASS when EXPECTED_OUTPUT.md is current
python3 -B tools/check_parity.py               # compare with the real code (read-only)
```

Expected: `OK`, `PASS`, and on the last line of the parity check `RESULT: all 187 checks agree` (at the time of writing). The tests work on temporary folders and never touch yours. Time-sensitive counts (tests, checks, commands in `EXPECTED_OUTPUT.md`) are as of 2026-11-27: trust the tools' own output over this page.

## How the demo maps to production

| Demo piece | Production piece (repository path) | Same idea | Difference |
|---|---|---|---|
| `tools/ledger.py` | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` and the lineage module `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py` | Parent plus change records; draft, frozen and legacy status; the same seven operations; exact expected counts; confirmation levels `bu`, `owner_rule`, `pipeline_probe`; linear chain; frozen means final; a probe alone cannot freeze | The public-field allow-list is another, longer-lived list; no created, frozen or decision dates; no input documents or manifest input hashes; `verify` does not check input files |
| `ledger.py decide` (writes `cases/<ticket>.json`) | `case.py decide` in `ocr_eval_projects/scripts/bugfix/case.py`; the ledger reads decisions from the ticket case files | A recorded user decision per change, found by key | The demo's `--decided-by` is a label, as in production; production also records the question and the choice from a real ticket |
| `tools/pin.py` | `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py`, reached through `case.py plan --dataset-version` and the validate rule | A frozen descendant of the pinned version makes an older pin need a `dataset_version` decision; drafts and unrelated branches are ignored | In production the check runs inside the ticket tool with its own wording; the demo is a plain command |
| `tools/comparability.py` and the gate's first step | `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py` | Six items must be present and equal (form, dataset release, evaluation hash, document set, field policy, execution contract); a different item gives `NOT_COMPARABLE`; a missing item gives `UNAVAILABLE`; a missing item wins over a mismatch | Production reads the items from tracked runs and tags; the demo reads `score.json` and `run.json` |
| `tools/common.py` (canonical comparison) and `abgate.py score` | The experiment scorer `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` and the matrix runner `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py` with MLflow tracking | Correctness is the canonical comparison (exact or canonical match); a score is stored with the ground-truth hash | Production stores the hash as run tags in MLflow and has presence, coverage and interval aggregates; the demo computes eight own metrics |
| `tools/variance.py` | `ocr_eval_mlflow/src/ocr_eval_mlflow/variance/analyzer.py` | Majority vote per document and field: HIGH when all repeats agree, MEDIUM from 80 percent, LOW below | The demo prints a short table; production writes reports and CSVs |
| `tools/abgate.py gate` | The experiment protocol of [[6. The Experiment Protocol]] and the gates in the ticket plan | Worst baseline repeat, the baseline's own spread as the noise allowance, every worse document named, the BU pack separately, latency separately | These rules are demo choices that follow the series guidance; the real final call is a recorded human review with the same evidence |
| `bu_reported_cases/<label>/ground_truth/ground_truth_scope.json` | The BU case scope: `case.py snapshot` and `case.py materialize` write a scope file next to the merged ground truth | Only the confirmed cells of a BU case are scored | The demo's three BU cases are generated; production snapshots come from promoted tickets |
| `gates.json` `skip_columns` | The evaluation policy `gt_skip_columns` | A column can be removed from scoring (and then it is not measured) | Production has one policy per form and refuses to promote a case for a skipped field |
| `synth.py runs --concurrency` | The matrix option `--document-concurrency` | More than one worker makes latency load evidence | In the demo the p95 gate is shown as `LOAD (not applied)`, a demo choice |
| `tools/synth.py` | Real pipeline runs | Per-cell predictions with confidence and a latency per run | Cell errors are independent random draws; real errors cluster by document and layout |

Where the demo and the real code were compared, `check_parity.py` runs 187 checks in eight sections (vocabulary, operations, record validation, status rules, pin check, comparability, canonical comparison, variance) and all agree at the time of writing. That is evidence about the rules the demo copies, not about the rest of the real system.

## Honest gaps (not mirrored)

The list is the demo README's "Not mirrored" list; `check_parity.py` prints the full version under `KNOWN DIFFERENCES`.

| Real behaviour | What the demo does instead |
|---|---|
| Public-field allow-list of the real ledger | Values are allowed only for `currency` and `docTitle` |
| Created, frozen and decision dates | None, so that the output is byte-stable |
| Input documents, the tracking manifest with input hashes, `verify` of inputs | A one-line manifest and no inputs |
| Version listing order, no "newest" mark in the real `list` | Numeric sort and a `<- newest frozen` mark; the demo `verify` also reports a non-linear chain, the real `verify` does not (the real `new` refuses a second child) |
| Decisions come from ticket case files | `cases/<ticket>.json` written by `decide` |
| The pin check runs inside the ticket tool and looks only at the key of a recorded decision | A plain command with its own wording |
| The deployed service comparator has a normalised tier (see the package on confidence and review economics) | Exact and canonical only, as in the experiment scorer |
| Evaluation aggregates (presence, coverage, intervals) | Eight own metrics |
| Gate: a recorded human review | A scripted gate with demo thresholds in `gates.json` |
| Staged repeats are a procedure with an audit between stages | Nothing enforces the stages; the demo only shows why one plus one is weak |
| `owner_confirmed` is a status of the expected value in the ticket tooling, not a ledger confirmation kind | Both the real ledger and the demo refuse it as a confirmation kind |

## Known limits of the demo

- Cell errors are independent draws. Real errors cluster, so real noise is lumpier and a real A/A control matters even more.
- The consistent-regression rule ("every baseline repeat right, every candidate repeat wrong") is robust to chance but can miss a real regression that shows in two of three repeats; those documents go to the `watch` list. The gate has no statistical test: it is a guardrail, not proof.
- Latency is simulated. It shows the gate mechanics, not real timing.
- The demo has no security model. It illustrates rules, not a defence: a person with write access can edit any file in the folder, and the demo does not claim otherwise.

## How to extend it

| To do this | Change this |
|---|---|
| Add a scenario | `SCENARIOS` in `tools/synth.py` |
| Change gate settings | `gates.json` |
| Add a ledger operation | `tools/ledger.py` and a test (the parity check compares the operation list with the real one) |
| Add a metric or a gate | `tools/abgate.py` |

After any change that alters output, run `python3 -B tools/capture_expected.py` and commit the new `EXPECTED_OUTPUT.md`; the tests fail while it is out of date. Then run the 128 tests.

## Data note

Every value is generated. Vendor names, amounts and tax ids are invented. Do not replace the synthetic data with real documents or real values, and do not paste real output into this page.

---

Related: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Appendix F: Demo Repo Exercise]]

Back to [[Home]]
