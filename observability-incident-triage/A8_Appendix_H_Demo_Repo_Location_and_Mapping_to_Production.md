# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the trace triage demo lives, which demo tool mirrors which production code or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real services?" The answer is almost always no: the demo shows how a triage reads a trace and how a latency number is made honest, on invented data; nothing in it was measured on a real service (SIMULATION). The event and field names, the six trace markers, the nearest-rank formula, the comparability rule and the `root_cause` and track lists are mirrored from real code and can be checked with `tools/check_parity.py`. Everything else (ids, values, timings, thresholds, the PH layout, the exception texts) is invented. Never put a real log line, job id, document value or table name into the demo folder or into this series.

---

## Where it is

The demo is the folder `trace_triage_demo/` inside the folder of this series (`notion/observability-incident-triage/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except two things you ask for. `tools/check_parity.py` reads (by parsing, never importing) the service source under `OCR_AWS/vision-document-ocr-service/app/` and three files of `ocr_eval_projects/src/ocr_eval_projects/`. `tools/run_demo.py gen` writes the folder you name (default `work/demo` inside the demo, git-ignored).

## What you need

- Python 3 (tested on 3.12.4). Only the standard library; no `pip install`, no network, no cloud login, no credentials.
- A wide terminal (200 columns or more); many output lines are long.
- For the optional parity check: the workspace root with the service and `ocr_eval_projects` folders. The tool looks three levels above the demo folder or at `--workspace ROOT`.

## Layout

| Path | What it holds | Lines at the time of writing |
|---|---|---|
| `README.md` | Quick start, the key moments with commands, design decisions and limits | 115 |
| `EXPECTED_OUTPUT.md` | Real captured output of 29 commands, with exit codes | 1051 |
| `tools/run_demo.py` | The entry point: `scenarios`, `gen`, `trace`, `detect`, `report`, `latency`, `matrix`, `triage` | 99 |
| `tools/schema.py` | The event table (name, component, stage, dimensions), the model-family prefixes and reasoning budgets, documented limit defaults, the six trace markers, the `root_cause` and track lists, the evidence each bucket needs, the comparability items and gate numbers | 163 |
| `tools/gen_logs.py` | The seeded generator: 12 scenarios, 9 simulated latency runs | 803 |
| `tools/logio.py`, `tools/sources.py`, `tools/common.py` | Parse and filter, source choice, exit codes and tables | 89, 31, 65 |
| `tools/trace.py` | Timeline reconstruction and the tables; `--markers` | 473 |
| `tools/detect.py` | 14 rules returning hypotheses with evidence, "still needed" and "next checks" | 571 |
| `tools/latency.py` | Nearest-rank, stage tables, contract hash, comparability, gates | 312 |
| `tools/report.py` | The masked report and the `Masker` | 144 |
| `tools/capture_expected.py`, `tools/check_parity.py` | Regenerate or check `EXPECTED_OUTPUT.md`; compare with the real code | 122, 132 |
| `tests/test_demo.py` | 110 unittest tests | 752 |
| `.gitignore` | `work/` and `__pycache__/` | 2 |

Seeds are fixed (default 11) and nothing depends on the date, so output is the same on any day.

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
python3 -B tools/check_parity.py
```

Expected: `Ran 110 tests ... OK`; `PASS`; and `PASS` with an `info:` line that lists five events the service emits and the demo does not generate. `--check` compares what the commands print now with the stored `EXPECTED_OUTPUT.md`; it prints FAIL and exits 1 when someone changed a tool or the Python version prints differently. The tests include one that checks `EXPECTED_OUTPUT.md` holds no document value and no real-looking id, one that compares the demo's `nearest_rank` with the repository function when it is present, and one that runs the parity check when a checkout exists.

## How the demo maps to production

| Demo element | Production counterpart (path in the workspace) | How faithful |
|---|---|---|
| Event records written as CloudWatch-style lines (`timestamp` in milliseconds, `logStreamName`, `message`) | The real trace tool reads events with those three keys (`ocr_eval_projects/scripts/bugfix/trace_job.py`); the JSON record inside the message is built by `_JsonFormatter` in `OCR_AWS/vision-document-ocr-service/app/clients/cloudwatch.py` | The three keys and the millisecond order are real; the record keys (`timestamp` with second resolution, `level`, `logger`, `message`, `job_id` with `-` when unbound, `event`, then the event keys copied up unless already present) follow the formatter; the formatter's `exception` key (a traceback) is never generated; ids and stream names are invented |
| `schema.py` event table (name, component, stage, dimensions) | Call sites of `emit_latency_event` and `LatencyTimer` in `app/core/latency_logging.py` and the modules `app/routers/ocr.py`, `app/worker/tasks.py`, `app/pipeline/executor.py`, `app/pipeline/llm_service.py`, `app/pipeline/pdf_segmenter.py`, `app/pipeline/features/extraction.py`, `app/pipeline/features/confidence.py` (under `OCR_AWS/vision-document-ocr-service/`) | Names, components, stages and dimensions are checked by `check_parity.py`; five emitted events are not generated (object download and upload, the two config-read events, the broker check) |
| Text lines `[Segmenter]`, `[V3]`, `[LLM]`, `[LLM_TRACE]`, `[Confidence]`, `Pipeline completed`, `Validation complete` | `app/pipeline/pdf_segmenter.py`, `app/pipeline/service.py`, `app/pipeline/llm_service.py`, `app/pipeline/features/confidence.py`, `app/pipeline/executor.py` | Wording copied from the code; the numbers in them are invented. Not covered by `check_parity.py` (only the six trace markers are) |
| `trace.py --markers`; the six patterns | `TRACE_MARKERS` and `summarize_trace` in `ocr_eval_projects/src/ocr_eval_projects/bugfix.py` | Identical patterns, compared by `check_parity.py`; the JSON layout (`environment`, `events`, `first_event_utc8`, `markers`) follows `trace_job.py` |
| `[NOT FOUND]` text and "job record not found (records expire in DEV)" | `trace_job.py` | Verbatim; exit code 2 as in the real tool |
| `trace.py` stage, lane and model-call tables, the timeline reconstruction | None: the real tools print marker counts only; a person reads the events file | A series construction on page 5; the real service has no start events and the demo's reconstruction subtracts `duration_s` from the end time |
| Stored-result counts (`--result`) | `save_result` in `trace_job.py` (a job-table read by key) | The real tool prints only `saved`, `path`, `fields` and `non_null` and writes the full result to a scratch file; the demo prints more counts (null, confidence HIGH and LOW, validator values null, pipeline errors) and never writes a result file |
| `detect.py` rules and the candidate values | `ROOT_CAUSES` in `ocr_eval_projects/src/ocr_eval_projects/cases.py` and `TRACKS` in `case_workflow.py`; the proof each bucket needs is page 6 | Lists compared by `check_parity.py`; the rules themselves are the series' reading of the evidence, not a production feature |
| R09 and the PH-shaped logs | `summarize_model_events` in `ocr_eval_projects/src/ocr_eval_projects/ekyc_checks.py` and `scripts/bugfix/ekyc_model_check.py` | Verdict words and the two markers (`primary_model`, `getAppConfig resp content`) are real; the PH log layout and the container names are guessed; the demo's exit code for `MIXED` is 0, the real script's is 2 |
| `llm_call_completed`, `llm_retry` events; retry attempts, delays | `app/pipeline/llm_service.py` | Event names and dimensions checked; the documented defaults (3 attempts, delays of 2.0 and 60.0 seconds, jitter 1.0, 5 requests in flight, 60 per minute) are in that file's docstring |
| Reasoning-model prefixes and budgets (8000, 20000, 40000) | `_REASONING_PREFIXES` and `_REASONING_MAX_COMPLETION_TOKENS` in `app/pipeline/llm_service.py` | Compared by `check_parity.py` |
| Four segments at once | `max_concurrent_segments` default in `app/core/config.py` (its comment says "per job") | The demo's text says "per lane, per job"; the code comment says per job. Whether lanes share the cap was not traced |
| Worker recovery constants (280 s, 900 s, 2 attempts) in `schema.py` | `app/worker/tasks.py` (`STALE_STARTED_THRESHOLD_S`, `MAX_RECOVERY_ATTEMPTS`) and `app/routers/ocr.py` (`_STALE_JOB_THRESHOLD_SECONDS`) | Same values at the time of writing; rule R12 is exercised only by tests on a constructed summary |
| `latency.py` `nearest_rank` | `nearest_rank` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py` | Same formula (`ceil(p/100 * n) - 1`, floor at 0); a test compares the two when the file exists |
| `latency.py` comparability: six identity items, `UNAVAILABLE` over `NOT_COMPARABLE` over `PASS` | `compare_pair_context` in `ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py` | A port of the rule, not of the data: the demo's runs carry invented identity hashes and a four-key contract |
| Gates: p95 at most +25 percent, retries at most 5 percent | The gate text of the bug-fix agent (`.github/agents/bu-bugfix.agent.md`) | The numbers are the agent's; the agent compares against the worst baseline run, the demo against the single baseline you name |
| `report.py` masked report | None: a series construction for what may leave the case folder | The case record and handoff are where the real triage is written (`case.py`, Appendix C) |

## Honest gaps: read before quoting the demo

| Gap | What it means |
|---|---|
| The PH log layout was guessed | The code that emits the PH provider events was not located. Only the two markers the real model check reads are mirrored; container ids, timing and counts are invented |
| Every threshold marked `[demo]` is the demo's | Waiting share 25 percent and largest wait 1.0 second (R07), 3 jobs and 30 percent for a storm (R05), 2 jobs per shape (R08), page-size tolerance 0.02 (R10). The repository documents none of them. Do not quote them as rules |
| Exception text is never printed | A real error text can echo input, so each failure is reduced to a category, and the formatter's `exception` key is not generated. A real triage needs more than a category: read the events file in your own environment and keep the text out of tickets |
| The "older build" shape is invented | The demo says the older build lacks the lane events and has 16 `pipeline_completed` fields against 22. Real older builds may differ in other ways |
| The numbers of segments, fields and the HIGH and LOW arithmetic are invented | 6 segments per grid, 48 fields, HIGH 44 and LOW 4 are chosen to look plausible |
| `field_count` depends on the profile | The demo models both behaviours (page 5) without knowing which profile you have |
| The streaming segmentation event | The statement that its duration includes the segment model calls and that there is no `pdf_render_completed` row on the extraction path was read from the code, not observed in a live run |
| Retention | No numeric retention for DEV or UAT logs and job records is documented; the demo's `expired_logs` is a situation, not a measurement |
| Rules R11 to R15 | No scenario triggers them; they are covered by unit tests on constructed summaries only |
| Single baseline | The demo's gates compare two runs; the workspace gate uses the worst of the baseline repeats |
| One-lane-set world | The generator models one profile shape (two lanes for extraction and validation, a lane merge). Profiles without lanes appear only as the "older build" shape |
| Contract in production logs | Production logs carry no execution contract; the demo says UNAVAILABLE for scenario logs and shows a contract only for the simulated runs, as a matrix run record would |
| Validator role labels | The demo labels the validator roles `validator` and `secondary_validator`; the service writes `primary_validator` and `secondary_validator` |
| Approval | A SUPPORTED hypothesis is a reading order for the evidence. It is not a root cause, not a decision and not an approval |

## Differences and limits of the demo

- **No cloud.** The demo reads local files. Single sign-on expiry, search windows, paging and the permissions of a read-only role are not exercised. The role of the production profile was not verified for this series: production access is read-only by procedure.
- **Completion events only.** The generator writes events at completion and no start events, like the service. A start time in the output is a reconstruction.
- **One job at a time, plus the file.** `detect` reads one job and some fleet facts from the same file (retries, queue waits, build shapes). A real fleet read is a query you would write against your log store.
- **Candidates, not verdicts.** The demo never writes a bucket. It lists what is still needed; the proofs (a reproduction on the deployed config, a failing unit test, a hash of the original) happen outside it.
- **Identifiers.** Job ids are `sim-job-NNNN`, containers have invented 8-character suffixes, the report alias is `job-A`. None of it resembles a real identifier by design.

## How to adapt it to your own process

1. Copy the folder to a scratch location. Never run the generator or the tools against real logs inside this series folder and never commit real logs.
2. Replace the event table in `tools/schema.py` with the events your own service emits: name, component, stage, dimensions. Keep "completion with a duration" if that is what your events are; if you have start events, change the reconstruction in `tools/trace.py`.
3. Replace the text markers in `schema.py` with your own log lines and the patterns of your trace tool.
4. Rewrite the generator scenarios for the failures you have seen (one per case of page 8). A scenario is useful only when the tool can reach the right candidate from the logs alone.
5. Keep the rule shape: evidence lines, "still needed", "next checks", candidate values from your own bucket list. A hypothesis with no evidence must be impossible to build (a test).
6. Set the thresholds from your own data, mark them `[demo]` or equivalent, and say where each came from.
7. Write a parity check against your own code, as `check_parity.py` does, so the demo cannot drift from the service; keep the tests and the expected output captured from real runs (`capture_expected.py --check`).
8. Keep the masking: a test that no field value, real id or exception text survives in any output.

## Never load real data

The demo, its expected output and the pages of this series hold only invented values. Do not paste a real log line, a real job id, a real document value, a stream, table, bucket or log-group name, a host name or a customer record into the demo, into a scenario, into a test or into this series. If you need a case from your own environment, describe its shape and re-create it with the generator. Customer data, inputs, ground truth and ticket cases stay out of git.

## Data note

The seed, the ids, the document values (`SYNVAL-...` placeholders in the simulated job records), the container ids, the timings and every count in the demo are invented. The event and field names mirror the service as read on 2026-11-27 and may change when the service changes; re-run `tools/check_parity.py` after a service change and treat a difference as a reason to update the demo, not as a reason to trust the demo over the code.

---

Related: [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[9. Live Demo: The Trace Triage Demo Repo]] | [[3. What We Can See: Telemetry and Job Records]] | [[7. Latency and the Execution Contract]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
