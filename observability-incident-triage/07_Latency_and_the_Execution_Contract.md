# 7. Latency and the Execution Contract

Navigation: Previous: [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Home]] | Next: [[8. Case Studies: Incidents and What the Evidence Showed]]

---

**Time:** 8 minutes.
**Say this:** "A latency number is the answer to a question that includes its setup: how many documents ran at once, which provider route, which reasoning effort, how many retries were allowed. Leave the setup out and two numbers look comparable when they are not. The repository's rule is blunt: if the setup is missing, the answer is 'not comparable', not a number. I will show where each stage time comes from, how the p95 is computed, why five documents give a maximum and not a percentile, and what differs between the evaluation harness and production."

## Where each stage time comes from

All of these are written at completion (page 5). Production timings come from the service events; evaluation timings come from the harness.

| Question | Source | Note |
|---|---|---|
| Waiting for a worker | `worker_started.queue_wait_s` | Job creation to pick-up; a backlog, not the model |
| Submit call | `api_submit_completed.duration_s` | Upload, record, dispatch |
| Render and split | `pdf_segment_completed` (`streaming=True`), once per lane, validator and review pass | In extraction its duration spans that lane's model calls (about the lane's wall time), so it is not a render cost and must not be added to the lane time; `pdf_render_completed` appears only where a whole PDF is rendered at once |
| One model attempt | `llm_call_completed.duration_s` | Includes `rate_limiter_wait_s` and `semaphore_wait_s`; covers only the final attempt |
| Whole lane | `lane_extraction_completed`, `lane_validator_completed` | `retry_count` is cumulative per lane |
| Whole pipeline | `pipeline_completed.duration_s`, with `primary_elapsed_s`, `validator_elapsed_s`, `parallel_extract_wall_s`, `failed_step_count` | Also copied into the stored result as `pipelineTimings` |
| Worker wall time | `worker_completed.duration_s`, `worker_overhead_s` | Overhead is worker minus pipeline |
| What the caller waited | Not logged by the service | Derived from the client's own polling record |

Series arithmetic (guidance, not a service field): provider time of one attempt is about `duration_s` minus `rate_limiter_wait_s` minus `semaphore_wait_s`. The provider time itself is not logged. A retried call costs its failed attempts and `retry_delay_s` on top of the final `duration_s`.

```mermaid
flowchart LR
  A["Client-visible total"] --> B["Queue wait"]
  A --> C["Worker wall time"]
  A --> P["Client polling"]
  C --> D["Pipeline time"]
  C --> O["Worker overhead"]
  D --> E["Extraction feature"]
  D --> F["Confidence feature"]
  E --> G["Lane A, Lane B, validator in parallel"]
  G --> H["Segments: semaphore wait, rate-limit wait, provider time, retries"]
```

## The per-process limits that create queueing

The service reads its model-call limits from the environment. At the time of writing the code documents these defaults: up to 5 in-flight model requests per process (`LLM_MAX_CONCURRENT`), a per-process request budget of 60 per minute (`LLM_RATE_LIMIT_RPM`), 3 attempts per call (`LLM_MAX_RETRIES`), a base retry delay of 2.0 seconds and a maximum of 60.0 (`LLM_BASE_DELAY`, `LLM_MAX_DELAY`). Deployed values can differ; the defaults are the code's, not proof of what runs. Only rate-limit, timeout, connection and server errors are retried.

Consequence: a lane with many segments, plus validator calls, can have more calls ready than the semaphore allows. The extra calls wait, `semaphore_wait_s` grows, and `duration_s` grows with it, though the provider was not slow. That is queueing, and a comparison of two runs that differ in concurrency compares queueing, not models.

## Nearest-rank p95

The evaluation code computes a percentile as the value at index `max(0, ceil(p/100 * n) - 1)` of the sorted per-document values (`nearest_rank` in `ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py`). The timing family is `<prefix>.documents`, `.mean_s`, `.median_s`, `.p90_s`, `.p95_s`, `.p99_s`, `.max_s` and `.std_s`; the headline pair in the metric contract is `latency.total.mean_s` and `latency.total.p95_s`, over timed documents. Retries are counted separately: `reliability.retry_total` and `reliability.docs_with_retry`.

ILLUSTRATIVE values, to show the formula only:

| n | `ceil(0.95 * n)` | Index | Which value is p95 |
|---|---|---|---|
| 5 | 5 | 4 | The largest: p95 equals the maximum |
| 10 | 10 | 9 | The largest |
| 20 | 19 | 18 | The second largest |
| 100 | 95 | 94 | The 95th smallest |

With five documents, one slow document is both the p95 and the max. The workspace documents say so: "Five documents per form is directional". A p95 from five documents is a worst-case marker, not a tail estimate.

ILLUSTRATIVE example, five documents in seconds: 18.2, 19.5, 21.0, 22.4, 41.0. The p95 is 41.0 and the mean is 24.4. Re-run the same set and swap the 41.0 for 22.9: the p95 falls to 22.9 with no change in code. A gate on that number is noise.

## The execution contract

The guide defines the execution contract as the settings that shape wall time without changing the code: primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort (`docs/guide/experiments.md` and `docs/guide/metrics-and-privacy.md`). Matrix runs record four of them at the time of writing: `parallel`, `document_concurrency`, `request_timeout_s` and `max_retries` (`ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py`). The rest are named in the rule but not in that record, so a reader has to carry them in the run notes.

| Rule as written | Meaning in practice |
|---|---|
| Latency is comparable only with an identical execution contract; otherwise report "not comparable" | Do not print a delta across different setups |
| If any execution-contract value is missing in the baseline, latency is not comparable | A missing value is never read as equal |
| Concurrency above one is load evidence, not a baseline | A run with parallel documents measures how the system behaves under load |
| Latency evidence needs the execution contract beside it | The number and the setup travel together |

The workbench applies the same idea in code (`ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py`). It compares six identity items between two runs: form, dataset release, evaluation hash, document-set hash, field-policy hash and execution-contract hash. A missing item is `UNAVAILABLE`; a different item is `FAIL` for that item and `NOT_COMPARABLE` overall; all equal is `PASS`. The unavailable status wins if both occur. The code also computes a seventh, derived entry, `identity_scope`: `PASS` only when both the form and the dataset release check passed, otherwise `FAIL`. It is not one of the six compared items and adds no line to the mismatch list; it records that the two runs are about the same form and the same dataset release.

| Verdict | Meaning | What to write |
|---|---|---|
| `PASS` | All six items present and equal | A delta, with the contract beside it |
| `NOT_COMPARABLE` | At least one item differs | "Not comparable", and name the differing item |
| `UNAVAILABLE` | At least one item missing | "Cannot compare: the contract was not recorded" |

## Gates that use latency

The workspace gate text asks, among other checks: p95 at most +25 percent against the worst baseline run, retry rate at most 5 percent, no failed documents. Baseline and candidate are meant to be run in the same session, interleaved, because results drift between sessions. Both numbers inherit the n=5 problem above; they are a screen, not a proof.

## Harness versus production

| Aspect | Evaluation harness | Production service |
|---|---|---|
| Documents in flight | Chosen by the run (`document_concurrency`) | Whatever arrives; per-process semaphore and request budget |
| Retries | `max_retries` recorded for matrix runs | Up to 3 attempts per call by default; not recorded per job |
| Provider route | A named run setting, not in the record | Not an emitted dimension |
| Input | Must be the original bytes at production page size (Case AU) | Raw uploaded bytes at the production page size |
| Model family and effort | As configured; check the family in the events | Chosen by model-name prefix; a model outside the prefix list takes the non-reasoning path (Case AY) |
| Network path | A laptop through a development gateway is not production | The deployed path |
| What is measured | End-to-end elapsed per document | Events per stage; the caller's wait is not logged |

A local latency is therefore a local number. It is evidence about relative cost under the recorded setup, never a production figure.

## A worked comparison (ILLUSTRATIVE)

Two runs of the same five documents. Baseline: document concurrency 1, 3 attempts. Candidate: document concurrency 4, 3 attempts. Baseline p95 22.0 s, candidate p95 31.0 s, so the candidate is 41 percent slower. Verdict: the document concurrency differs, so the result is `NOT_COMPARABLE`; the extra 9 s may be semaphore wait. The honest next step is to rerun the candidate at concurrency 1 in the same session, and to report the 31.0 s as load evidence.

## Key takeaways

1. A model-call `duration_s` includes the two waits and only the final attempt; a retried call costs more than its event says.
2. The p95 is nearest-rank: with 5 documents it is the maximum; treat it as directional.
3. Missing contract values mean "not comparable" or "unavailable", never "equal".
4. Concurrency above one measures load, not a baseline; local latency is not production latency.
5. Queueing (`queue_wait_s`, `semaphore_wait_s`, `rate_limiter_wait_s`) is not model speed; read it before blaming a model.

---

Related: [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix D: Event and Field Catalogue]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Home]] | Next: [[8. Case Studies: Incidents and What the Evidence Showed]]
