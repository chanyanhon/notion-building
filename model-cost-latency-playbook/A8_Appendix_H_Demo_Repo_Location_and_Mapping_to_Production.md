# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the model selection demo lives, which demo tool mirrors which production code or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real models or services?" The answer is almost always no: the demo shows how a model change is reviewed (routing, call counts, screening, pairing, gates, noise, comparability, silent failures) on six invented models; nothing in it was measured on a real model or service (SIMULATION). The family rule, effort values, completion budgets, retry constants, timeouts, the four recorded contract keys, the six comparability items, the verdict order, the nearest-rank formula, the 2x2 pairing counts and the PH model verdicts are mirrored from real code and can be checked with `tools/check_parity.py`. Everything else (the models, accuracies, prices, token counts, latencies, failure rates, the cost gate, the definitions of retry rate and failed document) is invented or a demo choice. Never put a real model name, a real price, a document value or an identifier into the demo folder or into this series.

---

## Where it is

The demo is the folder `model_selection_demo/` inside the folder of this series (`notion/model-cost-latency-playbook/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except what you ask for: `tools/check_parity.py` reads (never writes) the service source under `OCR_AWS/vision-document-ocr-service/` and three folders of the evaluation repositories; it exits 2 when no checkout is found.

## What you need

- Python 3 (tested on 3.12.4). Only the standard library; no `pip install`, no network, no cloud login, no credentials, no model calls.
- A wide terminal (about 200 columns); several tables are wide.
- For the optional parity check: the workspace root with `OCR_AWS`, `ocr_eval_mlflow`, `ocr_eval_workbench` and `ocr_eval_projects`. The tool looks three levels above the demo folder, or at `--workspace ROOT`.

## Layout

| Path | What it holds | Lines at the time of writing |
|---|---|---|
| `README.md` | Quick start, the key moments with commands, design table, mapping and limits | 141 |
| `EXPECTED_OUTPUT.md` | Real captured output of 29 commands, with exit codes | 1065 |
| `gates.json` | The gate limits copied from the repository text (VERIFIED), the demo choices (cost gate, minimum repeats) and the seeds | 33 |
| `tools/run_demo.py` | The entry point: `catalogue`, `route`, `audit`, `calc`, `screen`, `pair`, `select`, `decision`, `ab`, `contract`, `p95`, `failures` | 398 |
| `tools/catalogue.py` | The six invented models, effort profiles, field classes, call kinds, form templates (`form_w` to `form_s`) | 226 |
| `tools/routing.py` | Family by prefix, effort and budgets, request parameters, retry and backoff, token bucket, semaphore, timeouts (virtual time) | 260 |
| `tools/simulate.py`, `tools/arms.py` | Synthetic cells with shared hardness and keyed noise; a full-pipeline arm with HIGH and LOW, calls, cost, latency, retries | 96, 171 |
| `tools/pipeline_calc.py` | Calls per document by role, cost, latency with overlap, limiter ceiling | 238 |
| `tools/screening.py`, `tools/pairing.py` | Validator-only and effort screening; offline pairing with the 2x2 counts and the prediction check | 129, 223 |
| `tools/selection.py`, `tools/ab_noise.py` | Gates against the worst baseline run, scorecard, Pareto; seeded repeats, noise band, A/A, verdicts | 200, 185 |
| `tools/contract.py`, `tools/p95.py` | Contract tagging and comparability verdicts; nearest rank and the queue simulation | 157, 107 |
| `tools/failures.py`, `tools/report.py`, `tools/common.py` | Six silent-failure scenarios; text tables; exit codes, keyed random streams, nearest rank | 237, 287, 105 |
| `tools/check_parity.py`, `tools/capture_expected.py` | Compare the demo with the real code (read-only); regenerate or `--check` the expected output | 287, 130 |
| `tests/test_demo.py` | 110 unittest tests | 720 |
| `.gitignore` | `work/`, `__pycache__/`, `*.pyc` | 3 |

Seeds are fixed (`gates.json` holds the A/B seeds) and nothing depends on the date, so output is the same on any day. The module that applies the gates is `selection.py`: a file named `select.py` would shadow the standard-library module.

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
python3 -B tools/check_parity.py
```

Expected: `Ran 110 tests ... OK`; `PASS`; and `PASS` with seven `info:` lines (retryable classes, family rule probes, comparability scenarios, the recorded contract, the paired analysis, nearest rank, the model verdicts). `--check` compares what the commands print now with the stored `EXPECTED_OUTPUT.md`; it prints FAIL and exits 1 when someone changed a tool or another Python version prints differently. The unit tests include one that runs the same check, so a stale expected output fails the tests too.

## How the demo maps to production

Paths are relative to the workspace root; the service lives under `OCR_AWS/vision-document-ocr-service/`.

| Demo element | Production counterpart | How faithful |
|---|---|---|
| Family by prefix: lower-case, keep the part after the last `/`, first matching prefix; unknown means the default family | `_model_family` and `_REASONING_PREFIXES` in `app/pipeline/llm_service.py` | Same logic, read in code. The real list is longer and mixes dash, dot and series prefixes; the demo has 7 synthetic prefixes (`rx-small`, `rx-tiny`, `rx.`, `rx-chat`, `rz`, `ro1`, `ro3`) plus `gx` for the JSON family. `check_parity.py` feeds the demo's rule the real prefixes and compares the two on 38 probes. The service labels the three families with internal strings (the default and the JSON-mode families carry vendor-flavoured labels; the third is `reasoning`); the demo calls them `default`, `reasoning`, `jsonmode` |
| Effort values `low`, `medium`, `high`; budgets 8000, 20000, 40000; fallback budget | `_VALID_REASONING_EFFORTS` and `_REASONING_MAX_COMPLETION_TOKENS` in the same file | Compared by `check_parity.py`; temperature omitted for the reasoning family and `max_completion_tokens` and `reasoning_effort` sent: read in `_call_reasoning` |
| Request parameters per family (parse with temperature; strict JSON schema with effort; JSON mode with a schema hint) | The three per-family call methods and the dispatcher `generate_response` in `app/pipeline/llm_service.py` | The parameter sets were read by the demo author; `check_parity.py` does not compare them. The demo's JSON-mode style (schema as a text hint) was not re-read for this page |
| A truncated reasoning call raises and is not retried; the segment returns empty fields | `_call_reasoning` (`finish_reason` length), the retry decorator, the segment catch in `app/pipeline/service.py` | Raise and "no retry" read in the decorator (only the four retryable classes retry); the segment catch is a finding of this package's research notes, read in `service.py` |
| Retry: 3 means 3 attempts in total; backoff `min(2 x 2^(attempt-1), 60)` plus jitter up to 1 s; `Retry-After` replaces the backoff | `_llm_retry`, `_compute_delay` in `llm_service.py` | Constants compared by `check_parity.py`; loop and propagate-at-once rule read in code |
| Token bucket (60 per minute) and semaphore (5 in flight), per process; the limiter acquires before the semaphore; every attempt takes a token | `_TokenBucket`, `_CrossLoopSemaphore`, `generate_response` | Order and defaults read in code (the defaults are the docstring's; the deployed values are not known). The queue simulation is virtual time and separate from the arms |
| Timeouts: read 300 s in the service, 120 s request timeout in the harness | `LLM_READ_TIMEOUT` docstring; `--request-timeout-s` in `experiments/matrix.py` | Compared by `check_parity.py` |
| Calls per document: primary, secondary, validator, secondary validator, box | `app/pipeline/features/extraction.py`, `features/confidence.py`, `confidence/bbox_detection.py` | Derived formula (page 6). Region counts drift with every profile; the box call count per form is a derived guess, not measured |
| Box model in the reasoning family: speculative detection is not started; later no review images | `features/confidence.py` (`_start_bbox_detection`; the later path logs a warning and skips) | Read in code. The code takes the box model from the box setting or, when empty, the validator model. The demo's note says "SKIPPED silently"; the service logs a warning in the later path only |
| `contract.py` verdicts: six items, `UNAVAILABLE` over `NOT_COMPARABLE` over `PASS` | `compare_pair_context` in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py` | Compared by `check_parity.py` on all seven scenarios. In the workbench sources searched the two-run function has no caller outside tests; the catalogue script uses the single-run form |
| The four recorded contract keys: parallel, document concurrency, request timeout, retries | The matrix runner `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py` (argparse and plan metadata) | Compared by `check_parity.py`; the four documented-but-not-recorded attributes are from `docs/guide/experiments.md` |
| `pairing.py` counts, rescue, Jaccard, phi | `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py` | Compared on a demo arm by `check_parity.py`. The demo adds a LOW-rate prediction and a comparison with full arms; the committed analysis is the correctness analysis only |
| `common.nearest_rank` | `nearest_rank` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py` | Compared for n = 1 to 40 and several percentiles |
| `failures stale_cache` verdicts `MODEL_CONFIRMED`, `MIXED`, `OTHER_MODEL`, `NO_EVENTS` | `ocr_eval_projects/src/ocr_eval_projects/ekyc_checks.py` and `scripts/bugfix/ekyc_model_check.py` | Compared on 4 windows by `check_parity.py`. The PH log layout and the container counts are invented. The real script exits 2 for every verdict except `MODEL_CONFIRMED`; the demo prints the verdicts and exits 0 |
| `selection.py` gates against the worst baseline run | `docs/guide/metrics-and-privacy.md` and the bug-fix agent, phase 2 | The limits (2 points, -0.2 points, +25 percent, 5 percent) are the written ones; the definitions of retry rate and failed document, and the cost gate, are the demo's |
| `screening.py` and the staged `ab_noise.py` rule | No committed code for the screening scripts; the staged-repeats rule is a convention of the bug-fix procedure | A reconstruction of a method; see the gaps below |
| Prices, token counts, accuracies, latencies, failure rates | None | Invented. The repository records no cost per document |

## Honest gaps: read before quoting the demo

| Gap | What it means |
|---|---|
| The cost gate is a demo choice | The repository has no cost gate and records no cost per document. The demo's limit (a candidate may cost at most 30 percent more per document than the baseline) lives in `gates.json` under demo choices and is labelled `DEMO CHOICE` in every gate table. Owners set real cost limits |
| The `d_AA` and `d_PU` rule is not built | The post-deploy rule of the release procedure (production disagreement against the UAT repeat noise) and the rollback drill are not simulated. The demo's `decision` record only names them as "Rollback" and "Verify after" lines |
| One document at a time | The arms process one document at a time, like the harness default. The limiter and the semaphore appear only in `p95`, which ignores retries and the fleet (the limiter is per process, so more pods raise the ceiling). The deployed limiter and concurrency values are not known |
| The prefixes are synthetic | `gx`, `rx-small`, `rx.`, `rz` and the others are invented so that no real model name appears. The real list has 11 entries; an unknown real name behaves like an unknown synthetic one, which is the lesson, but the demo cannot tell you which real names are listed |
| Cells are independent readings | The primary and the validator read each cell on their own; lane B and box calls cost money and time but read no cells; a failed call empties all cells of its role for the document, while real segments fail one by one |
| Agreement is plain equality | The service also treats canonical and normalised equality as HIGH. The invented values have no formatting noise |
| Shared hardness is a modelling choice | Some cells are hard for every model and wrong readings come from one confuser, so errors correlate. The real correlation is an empirical question per form (the pairing analysis measures it) |
| The comparability check has no pipeline-identity hash | The demo mirrors the six items. Whether another identity hash in production covers the reasoning effort is not confirmed here; the `blind_spot` scenario shows only that the four recorded keys do not contain it |
| Screening and staged repeats have no committed code | The validator-only screening scripts and the LOW/HIGH simulation of the recorded study were scratch files outside the repository. `screening.py` and `ab_noise.py` rebuild the ideas on invented data; they are not those scripts |
| Not simulated | Provider variance by time of day, image-input differences between the harness and production, per-document flips, proxy payload guards beyond the `primary_outage` scenario, the PH log layout, config pushes and restores |
| Approval | A gate pass or a PASS verdict is not approval. Real jobs, per-document checks and UAT repeats are outside the demo |

## Demo oddities (found while writing the series)

| Oddity | Where | Effect |
|---|---|---|
| The note under the truncation table says "the retry column stays 0", but the `Retries` column shows 5, 2, 20, 10 and 9 | `failures truncation` | The column is the transient retries of both budget settings together, not the retries of truncated calls; the truncated call itself is not retried (see the retry scenario). The note is misleading and should say so |
| `failures unknown_family` exits 0 although its last block (the config test on the stale table) shows `WRONG` | `failures unknown_family` | The scenario is a demonstration; only `audit --stale` carries the exit 1. Say so when you run it |
| "SKIPPED silently" for the box model | `calc`, `failures bbox_skip` | The service logs a warning in the later path (when review fields exist); the speculative start is skipped without a line. "Silently" means no error and no failed call |
| `contract` without `--scenario` always exits 0 | `run_demo.py contract` | The exit code follows the verdict only when a scenario is named, because the command then prints seven verdicts |
| The demo's `MIXED` and `OTHER_MODEL` do not set a non-zero exit code | `failures stale_cache` | The real model check exits 2 for them; the demo prints the verdicts of four windows in one run |

## Differences and limits of the demo

- **No models, no network.** Single sign-on, rate limits of a real provider, proxy behaviour and the permissions of a read-only role are not exercised.
- **Seeded noise.** A/A runs use different seeds, so the noise is real inside the demo; with other seeds a clean candidate can show `WITHIN_NOISE` on primary accuracy. The seeds in `gates.json` give the printed outcome; they do not make it a law.
- **Candidates, not approvals.** Every record the demo prints ends with "Approval: NOT given".
- **Identifiers.** Models are `M1` to `M6`, API ids are `gx-m1`, `rx-small-m2`, `rx.3-m3`, `rx.4-m4`, `rz-m5` and `sx-m6`. None resembles a real model name by design.

## How to adapt it to your own process

1. Copy the folder to a scratch location. Never run the tools against real outputs inside this series folder and never commit real model names, prices or documents.
2. Replace the six models in `tools/catalogue.py` with your own candidates only in a private copy, and keep the SIMULATION labels on anything you invent.
3. Replace the prefix tuple in `tools/routing.py` with your service's real prefixes in the private copy; the parity check then compares the demo's rule with your code.
4. Rewrite the failure scenarios for the failures you have seen (one per case of page 8); a scenario is useful only when a check can catch it from observable evidence.
5. Set the gates from your own procedure, mark every number that is yours and not the repository's, and say where each came from.
6. Keep the exit codes: they are what lets a script, an agent or a pipeline act on the verdict.
7. Keep the tests and the expected output captured from real runs (`capture_expected.py --check`), so a changed tool cannot leave stale text behind.

## Never load real data

The demo, its expected output and the pages of this series hold only invented values. Do not paste a real model name, a real price, a real latency, a real document value, a job identifier, a bucket, table or log-group name, a host name or a customer record into the demo, into a scenario, into a test or into this series. If you need a case from your own environment, describe its shape and re-create it with the simulator. Customer data, inputs, ground truth and ticket cases stay out of git.

## Data note

The seeds, the models, the cells, the prices and every count in the demo are invented. The rules were read in code on 2026-11-27 and may change when the service or the evaluation code changes; re-run `tools/check_parity.py` after such a change and treat a difference as a reason to update the demo, not as a reason to trust the demo over the code.

---

Related: [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[9. Live Demo: The Model Selection Demo Repo]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[7. Latency, Concurrency and the Execution Contract]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
