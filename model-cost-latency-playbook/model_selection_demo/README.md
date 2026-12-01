# Model Selection Demo

A small, dependency-free toolkit (Python 3 standard library only, no network, no model calls, tested on Python 3.12) that makes one idea runnable:

> A model is a role-fit decision measured on four axes (accuracy, stability, latency, cost), against a baseline whose noise you have measured, with the silent failures turned into checks.

Everything here is **SIMULATION**. The six models M1 to M6 are invented; their accuracies, stability, latency distributions, prices, token counts and failure rates are made up (prices and costs are **ILLUSTRATIVE**). No real model name appears anywhere: routing uses synthetic prefixes (`gx` for the JSON-object family, `rx-small`, `rx.`, `rz` ... for the reasoning family, anything else is the default family). The RULES are real: family routing by prefix, effort budgets, the retry formula, the token bucket and the semaphore, the comparability verdicts and the 2x2 pairing analysis mirror the service and workbench code (see "Mapping to production"; `tools/check_parity.py` re-checks them against a checkout).

## What is in this repo

```
model_selection_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 29 commands (with exit codes)
  gates.json                repository gates (VERIFIED) and demo choices (DEMO CHOICE: cost gate, seeds)
  tools/
    catalogue.py            the invented models M1..M6, field classes, call kinds, form templates, profiles
    routing.py              family by prefix, effort, budgets, request parameters, retry, token bucket, semaphore
    simulate.py             synthetic cells and keyed-noise readers (shared hardness, stability, default fill)
    pipeline_calc.py        calls per document x roles, cost, latency with overlap, limiter ceiling
    arms.py                 a full-pipeline arm: readings, HIGH/LOW, calls, cost, latency, retries, metrics
    screening.py            validator-only screening with stability over repeats; effort screening
    pairing.py              offline pairing (2x2 counts, rescue, Jaccard, phi, confidence block)
    selection.py            gates vs the worst baseline run, four-axis scorecard, Pareto view
    ab_noise.py             seeded repeats, noise band, A/A check, PASS / FAIL / INCONCLUSIVE
    contract.py             execution-contract tagging, six-item comparability, UNAVAILABLE vs NOT_COMPARABLE
    p95.py                  nearest-rank p95, queue simulation of the limiter and the semaphore
    failures.py             six silent-failure scenarios and the check that catches each
    report.py               plain-text tables
    run_demo.py             the single entry (subcommands below)
    check_parity.py         optional, read-only comparison with a checkout
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    common.py               paths, exit codes, keyed random streams, nearest rank, tables
  tests/test_demo.py        unittest, deterministic
```

The module that applies the gates is `selection.py` (not `select.py`: a file named `select.py` would shadow the standard-library module of the same name for every script in `tools/`).

Run the tests: `python3 -B -m unittest discover -s tests`. Everything below runs from this folder. Output is deterministic (fixed seeds, no timestamps, no absolute paths).

Exit codes: `0` ok / PASS / comparable, `1` FAIL / NOT_COMPARABLE / BLOCKED / routing audit failed / no candidate passes, `2` bad usage, `3` INCONCLUSIVE / UNAVAILABLE.

## Run it (about 20 minutes)

**1. The catalogue and one call.** No column wins every axis. Then one model id through the routing rule.

```
python3 tools/run_demo.py catalogue
python3 tools/run_demo.py route --model rz-m5 --effort low           # reasoning family: effort and budget sent, no temperature
python3 tools/run_demo.py route --model rz-m5 --effort low --stale   # stale table: no effort, temperature sent, nothing raises
python3 tools/run_demo.py audit --stale                              # the config test that catches it: exit 1
```

**2. Calls, cost and latency of a profile.** The formula is printed; the slowest path sets the latency.

```
python3 tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1
python3 tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M5:low   # bbox calls drop to 0, silently
```

**3. The evaluation ladder.** Screen, predict offline, then pay for full arms.

```
python3 tools/run_demo.py screen --repeats-for M4=2
python3 tools/run_demo.py screen --effort M5
python3 tools/run_demo.py pair --check
python3 tools/run_demo.py select
python3 tools/run_demo.py decision
```

**4. Verdicts with noise.** Start with the A/A check: a change that is not a change must not PASS.

```
python3 tools/run_demo.py ab --noise                                 # the same arm 3 times: every metric moves
python3 tools/run_demo.py ab                                         # A/A: INCONCLUSIVE (exit 3)
python3 tools/run_demo.py ab --candidate M5:low                      # PASS (exit 0), not approval
python3 tools/run_demo.py ab --candidate M3:low                      # FAIL (exit 1): same model as the primary, shared errors
python3 tools/run_demo.py ab --candidate M5:low --repeats 1          # first pass only: INCONCLUSIVE (exit 3)
```

**5. Latency and comparability.**

```
python3 tools/run_demo.py contract                                   # seven pairs, real verdict semantics
python3 tools/run_demo.py contract --scenario missing_and_mismatch   # UNAVAILABLE wins (exit 3)
python3 tools/run_demo.py p95 --ranks
python3 tools/run_demo.py p95 --sweep                                # same call latency, rising document p95
python3 tools/run_demo.py p95 --limits                               # which limit binds
```

**6. Silent failures.** Each scenario ends with the check that makes it visible.

```
python3 tools/run_demo.py failures unknown_family
python3 tools/run_demo.py failures primary_outage                    # BLOCKED by the field-count check (exit 1)
python3 tools/run_demo.py failures truncation
python3 tools/run_demo.py failures retry
python3 tools/run_demo.py failures stale_cache
python3 tools/run_demo.py failures bbox_skip
```

Optional: `python3 tools/check_parity.py` compares the demo with a checkout of the service and the evaluation code (exit 2 when no checkout is found; the demo is self-contained).

## How the demo is built

| Question | Answer |
|---|---|
| Where do the cells come from? | `simulate.py`: invented documents of 20 cells (8 printed, 5 numbers, 4 handwritten, 3 boxes whose ground truth is blank), a fixed data seed. Some cells are "hard" for every model, so errors correlate. |
| How can two readers agree on a wrong value? | A wrong reading is the cell's one "confuser" with a model-specific probability, and a blank box is wrongly filled with the same default. Agreement on a wrong value is HIGH-wrong. |
| What is "stability"? | A repeat reuses a cell's first draw with probability `consistency` and redraws otherwise. A stable model changes few cells between repeats, an unstable one many. |
| Why are arms comparable? | Draws are keyed by (seed, role, model, cell, repeat). Changing the validator leaves the primary readings of the same seed exactly as they were. A/A runs use different seeds, so the noise is real. |
| How is a verdict reached? | `ab_noise.py` docstring: noise band = min to max over baseline repeats; target improved only if the whole candidate band lies beyond the baseline band; gates compare the pooled candidate with the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE; fewer than 3 repeats can never be PASS or FAIL. |
| How is latency built? | Each call draws a lognormal latency; calls of one path run in batches of 4; the lanes, the validators and bbox overlap, so the document waits for the slowest path (serial latency is printed for contrast). Retries add backoff and a failed-attempt time. |
| What does the queue simulation add? | `p95.py`: a token bucket and a semaphore in virtual time. It is separate from the arms, which run one document at a time like the harness default. |
| Which gates are real? | `gates.json`, section `candidate_gates`: the repository list and limits. The cost gate and the definitions of "retry rate" and "failed document" are DEMO CHOICES and are labelled in every output. |

## Mapping to production

| Demo | Production |
|---|---|
| `routing.py` family rule, effort values, budgets, retry constants, timeouts, bucket and semaphore defaults | `OCR_AWS/vision-document-ocr-service/app/pipeline/llm_service.py` and `app/core/config.py` (the real prefixes are vendor names; the demo uses 7 synthetic ones) |
| `pipeline_calc.py` call counts (primary, secondary, validators, bbox) | derived from `features/extraction.py`, `features/confidence.py`, `confidence/bbox_detection.py`; region counts drift with every profile |
| `pairing.py` | `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` (the only committed tool of the screening ladder) |
| `contract.py` verdicts | `ocr_eval_workbench/.../catalog/comparability.py`; the four recorded keys come from the matrix runner `ocr_eval_mlflow/.../experiments/matrix.py` |
| `selection.py` gates | `docs/guide/metrics-and-privacy.md` and the BU Bugfix agent, phase 2 (gates against the worst baseline run) |
| `common.nearest_rank` | `ocr_eval_mlflow/.../tracking/metrics.py` `nearest_rank` |
| `failures.py` model verdicts | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` (logic in `ekyc_checks.py`) |
| `screening.py`, `ab_noise.py` staging, `decision` template | no committed code: the screening scripts of the recorded study were scratch files; the staged-repeats rule is a convention of the bug-fix agent |
| prices, token counts, accuracies, latencies | none: invented. The repository records no cost per document |

## Limits (read before you quote a number)

- Every rate, price, latency and accuracy is produced by invented models. They show how the formulas and rules behave, not how any real model behaves. The demo ranks nothing in the real world.
- Cells are read independently by the primary and the validator; lane B and bbox calls cost money and time but read no cells. A failed call empties all cells of its role for the document (the real segments fail one by one).
- Agreement is plain equality: the service also treats canonical and normalised equality as HIGH. The invented values have no formatting noise.
- Arms process one document at a time; the limiter and semaphore appear only in `p95.py`. The queue simulation ignores retries and the fleet (the limiter is per process, so more pods raise the ceiling). The deployed limiter and concurrency values are not known to the demo.
- The retry model treats transient failures as fast (3 s per failed attempt). A timeout holds a slot for up to the read timeout; the worst case for one call is printed by `failures retry`.
- With other seeds a clean candidate can show `WITHIN_NOISE` on primary accuracy: the primary is unchanged, so that is pure A/A noise. The seeds in `gates.json` give the printed outcome; they do not make it a law. A PASS is never approval.
- The comparability check mirrors six items; the demo has no pipeline-identity hash, so the "blind spot" scenario shows only that the four recorded keys do not contain the effort. Whether another hash covers it is not confirmed.
- Not simulated: the d_AA / d_PU post-deploy rule, the rollback drill, provider variance by time of day, image-input differences between harness and production, per-document flips.
- `EXPECTED_OUTPUT.md` was captured on Python 3.12. Another minor version could change the random streams; regenerate with `python3 -B tools/capture_expected.py` (check with `--check`).
