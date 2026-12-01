# Trace Triage Demo

A small, dependency-free toolkit (Python 3 standard library only, no network, tested on Python 3.12) that makes one idea
runnable:

> Start from a job id, rebuild the trace from the evidence, and name candidates for the root cause: never a verdict
> without proof, and "not enough evidence" is a valid answer.

Everything here is **synthetic**: invented job ids, invented values, invented timings, seeded noise.
**SIMULATION: ids, values and timings are invented; event and field names mirror the service.** The demo shows how a
triage reads a trace and how a latency number is made honest; it says nothing about how any real job, form or model
performs. Nothing in this folder is a real log line, a real id, a real table or stream name, or a real document value.

## Quick start

Run from this folder (`trace_triage_demo/`):

```
python3 -B tools/run_demo.py scenarios                       # the 12 injected situations
python3 -B tools/run_demo.py trace --scenario truncated_validator --result
python3 -B tools/run_demo.py detect --scenario truncated_validator
python3 -B tools/run_demo.py report --scenario retry_storm   # masked report
python3 -B tools/run_demo.py matrix                          # detect on every scenario
python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4
python3 -B tools/run_demo.py gen --scenario build_skew --out work/demo   # write the log files, then use --logs work/demo
python3 -B -m unittest discover -s tests                     # the tests
python3 -B tools/capture_expected.py --check                 # EXPECTED_OUTPUT.md is up to date?
python3 -B tools/check_parity.py                             # optional: compare with a real checkout, read-only
```

`EXPECTED_OUTPUT.md` holds the real output of 29 commands (with exit codes), captured by `tools/capture_expected.py`.
Seeds are fixed and nothing depends on the date.

Every tool takes `--scenario NAME` (generated in memory, seed 11) or `--logs FOLDER` (a folder written by `gen`), so the
same commands work on generated files.

Exit codes: `trace` 0 found, 2 not found or bad usage (the real trace tool also exits 2 when nothing is found);
`detect` 0 at least one SUPPORTED hypothesis or no red flags, 3 inconclusive (no trace, or only PARTIAL evidence), 2 bad usage;
`latency compare` 0 comparable and gates pass, 1 comparable and a gate fails, 3 NOT_COMPARABLE or UNAVAILABLE, 2 bad usage;
`report`, `gen`, `matrix`, `scenarios` 0 (2 bad usage).

## The key moments (exact commands)

| Moment | Command | What to notice |
|---|---|---|
| Rebuild a timeline | `python3 -B tools/run_demo.py trace --scenario healthy --result` | Events are written at completion; start = end - `duration_s`. The validator look-ahead ends before extraction, so it costs no wall time. Records with `job_id` `-` are excluded. |
| Healthy is not cleared | `python3 -B tools/run_demo.py detect --scenario healthy` | No rule fires. The conclusion says so and names what is still needed. |
| What the real tool counts | `python3 -B tools/run_demo.py trace --scenario silent_segment_failure --markers` | Six patterns only. The generic `error` marker counts the ERROR-level `[V3] ... FAILED` line without naming it. |
| Done with null fields | `python3 -B tools/run_demo.py detect --scenario silent_segment_failure` | A failed segment is caught, logged, and returns no fields; the job ends done. The lane `field_count` is only a hint. |
| Truncated validator | `python3 -B tools/run_demo.py trace --scenario truncated_validator --result` then `detect` | Every primary validator segment failed with a truncated output, the lane event says success, confidence is LOW. Candidates: `config`, `code`, `model`; not the comparator. |
| Retry storm | `python3 -B tools/run_demo.py detect --scenario retry_storm` | Retries in six of ten jobs. Two hypotheses are supported and they are not exclusive. |
| Not enough evidence | `python3 -B tools/run_demo.py detect --scenario retry_storm --job sim-job-0001` | The window exists, this job has no retry: PARTIAL only, exit 3. |
| Queue, not model | `python3 -B tools/run_demo.py detect --scenario queue_backlog` | `queue_wait_s` beats `pipeline_s`; capacity is platform telemetry, not an application event. |
| Queueing inside the process | `python3 -B tools/run_demo.py detect --scenario high_semaphore_wait` | Waiting is a large share of call time: latency is not model speed. |
| Build skew | `python3 -B tools/run_demo.py detect --scenario build_skew` | Two shapes of events, one change point. The logs show the shape, not the image. |
| Cached config (PH) | `python3 -B tools/run_demo.py detect --scenario cold_start_model_cache` | No job id. Containers that loaded the old config kept serving it: verdict MIXED. |
| Logs expired | `python3 -B tools/run_demo.py trace --scenario expired_logs --result` then `detect` | The real `[NOT FOUND]` text, exit 2, then a list of what could explain it and what to ask. |
| Wrong environment | `python3 -B tools/run_demo.py detect --scenario wrong_environment` | Found in UAT, not DEV: a lookup problem, not a cause. |
| Wrong job id | `python3 -B tools/run_demo.py detect --scenario wrong_job_id` | Only metadata can show it; the original and its hash must confirm. |
| Harness against production | `python3 -B tools/run_demo.py detect --scenario harness_pdf_wrap` | The `[Segmenter]` page size differs by 4/3: not the same pixels, so not (yet) a model difference. |
| Masked report | `python3 -B tools/run_demo.py report --scenario retry_storm` | Aliases for ids, counts only, a checklist of what was not done. |
| The funnel | `python3 -B tools/run_demo.py matrix` | Which rules fire per scenario and which `root_cause` values they name. |
| The n=5 trap | `python3 -B tools/run_demo.py latency p95 --values 18.2 19.5 21.0 22.4 41.0 --swap 41.0 22.9` | With five documents p95 is the maximum; one swapped value halves it. |
| Same setup | `python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_same` | PASS: a delta is allowed, with the contract beside it and two gates. |
| Different setup | `python3 -B tools/run_demo.py latency compare --base base5 --cand cand5_conc4` | NOT_COMPARABLE (document concurrency 4): the verdict comes first, no delta. |
| Missing contract | `python3 -B tools/run_demo.py latency compare --base base5 --cand base5_nocontract` | UNAVAILABLE: a missing value is never read as equal. |
| A gate fails | `python3 -B tools/run_demo.py latency compare --base base30 --cand cand30_slow` | Comparable, p95 beyond +25 percent: exit 1. |

## How the demo is built

| File | What it holds |
|---|---|
| `tools/schema.py` | The event table (name, component, stage, dimensions) for the events the demo generates, the model-family prefix rule and reasoning budgets, the documented limit defaults, the six trace markers, the case tool's `root_cause` and `track` values, the evidence each bucket needs, the comparability items and gate numbers. |
| `tools/gen_logs.py` | The seeded generator. One job is simulated end to end (API submit, queue, worker, segmentation, four lanes, retries, validator look-ahead, confidence, review images, job-store write, client polls) and written as CloudWatch-style events around the real JSON record. 12 scenarios; 9 simulated latency runs. |
| `tools/logio.py` | Parse, sort by the millisecond timestamp, filter by job id (a text match on the id, as the real tool does), count dash records. |
| `tools/trace.py` | `summarise` (plain data, used by every other tool), the stage table, lane table, model-call table, segment and segmenter lines, final status, stored-result counts, and `--markers` (the six regular expressions of the real tool). |
| `tools/detect.py` | 14 rules (13 job rules and the PH model check). Each returns a hypothesis with evidence lines, what is still needed, next checks, candidate `root_cause` values and a track, or nothing. A hypothesis without evidence cannot be built. |
| `tools/latency.py` | `nearest_rank`, the timing family, per-stage tables, contract hash, a port of the comparability check, the p95 and retry gates, the n < 20 warning. |
| `tools/report.py` | The masked report and the `Masker` that is applied to the whole text. |
| `tools/run_demo.py` | The subcommands, plus `matrix`, `scenarios` and `triage` (trace then detect). |
| `tools/sources.py`, `tools/common.py` | Source choice (`--scenario` or `--logs`), exit codes, tables. |
| `tools/capture_expected.py` | Regenerates `EXPECTED_OUTPUT.md` (`--check` for the tests). |
| `tools/check_parity.py` | Optional: parses a real checkout with `ast` and compares event names, components, stages, dimensions, reasoning prefixes and budgets, `TRACE_MARKERS`, `ROOT_CAUSES` and `TRACKS`. Read-only; exit 2 when there is no checkout. |

| Question | Answer |
|---|---|
| What is mirrored exactly? | The JSON record keys and their order, the flattened event keys (a key already present is not overwritten), every event name and dimension the generator uses, the text of the `[Segmenter]`, `[V3]`, `[LLM]`, `[LLM_TRACE]`, `[Confidence]`, executor and worker lines, the six trace markers, the nearest-rank formula, the comparability rule, the model-family prefix rule, the budgets, the `root_cause` and `track` lists. `check_parity.py` checks most of this against the code. |
| What is invented? | Every id, every value, every timing, the number of segments and fields, the HIGH/LOW arithmetic, the PH log layout (the code that emits provider events was not located), the exception texts, the "older build" shape, and every threshold marked `[demo]` in `tools/detect.py`. |
| Why CloudWatch-style events? | The real tool reads events with a millisecond timestamp, a stream name and the message text, and writes only the message to its evidence file. The demo files have the same three keys, so the millisecond order and the stream split are real, while the JSON record inside keeps second resolution. |
| Why do exception texts never print? | A real error text can echo input. The trace reduces each failure to a category (`truncated_output`, `rate_limit`, `timeout`, `connection`, `server_error`, `bad_request`, `other`). |
| Why does `streaming` matter? | In the extraction path the segmentation generator emits `pdf_segment_completed` (streaming) when it is exhausted, after the segment model calls of the lane finished, so its duration is about the lane's wall time and there is no `pdf_render_completed`. This was read from the code, not observed live. |
| Where is the contract? | Production logs carry none, so tables from a scenario say UNAVAILABLE. A simulated run record carries `parallel`, `document_concurrency`, `request_timeout_s`, `max_retries` plus five identity items, as a matrix run does. |

## Design decisions and limits

1. **Candidates, not verdicts.** `detect.py` returns values of the case tool's lists and the proof each still needs
   (page 6). It never writes a bucket. A hypothesis needs evidence or it cannot exist; PARTIAL only means exit 3.
2. **The demo cannot see the original, the config snapshot or the provider.** Every report says so and marks those
   checklist rows NOT DONE.
3. **Thresholds are the demo's.** Waiting share of 25 percent, 3 jobs and 30 percent for a storm, 2 jobs per shape: marked
   `[demo]`. The repository documents none of them. The only repository numbers used are the documented defaults
   (5 in-flight requests, 60 per minute, 3 attempts, 2.0 and 60.0 second delays, 4 segments per lane, budgets 8000, 20000
   and 40000) and the gate text (+25 percent p95, 5 percent retry rate).
4. **Production latency is not a contract.** `latency.total` in a run is `pipeline_completed.duration_s` per document,
   a simplification; the caller's own wait is not logged.
5. **`field_count` depends on the profile.** With contract-model normalisation the lane count stays full when a segment
   fails; without it the count drops. `silent_segment_failure` uses the first kind, `truncated_validator` the second.
6. **Extra scenario.** `wrong_environment` is not in the brief's list; it gives the environment mix-up a command.
7. **Not generated:** object store events, config-read events, the broker check, the classification task, Celery
   autoretry of the whole task, worker recovery after a death (the rule exists and is tested on a constructed summary).

## What this demo is not

It is not a log analyser for production, it does not read any cloud service, it holds no real log line, and it does not
approve anything. A "SUPPORTED" hypothesis is a reading order for the evidence, nothing more.
