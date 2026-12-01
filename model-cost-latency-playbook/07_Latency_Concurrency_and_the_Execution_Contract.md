# 7. Latency, Concurrency and the Execution Contract

Navigation: Previous: [[6. Cost and Call Counts]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]

---

**Time:** 8 minutes.
**Say this:** "A latency number means nothing without its setup. The same model can look fast or slow depending on how many documents run at once, which retry and timeout settings are used, and what the provider was doing that hour. We keep an execution contract next to every latency figure, and the comparison code refuses to compare runs when the contract is missing or different. I will go through where the time goes in one document, what the limiter and the semaphore do, how to read a p95, what the contract really contains in the code, and why every latency number in this series says 'harness only'."

## Where the time goes in one document

```mermaid
flowchart TD
  S[Submit] --> E[Extraction calls: Lane A and Lane B]
  S --> P[Prefetch: validators and bbox start early]
  P --> V[Validator calls: A and B run together]
  E --> C[Compare and merge]
  V --> C
  C --> R[Review image if a LOW field exists]
  R --> O[Result]
```

| Stage | Behaviour read in the code | Consequence |
|---|---|---|
| Extraction | One call per page or region; regions run in batches of at most `max_concurrent_segments` (default 4 in settings; the service class falls back to 3 if none is given) | A form with many crops waits in batches |
| Validator | The executor starts the next feature's prefetch before it awaits the current one, so validators run while extraction runs; the primary and the secondary validator run together | The total is close to the slower path, not the sum |
| Bbox detection | Starts speculatively in the same prefetch and is cancelled if unused | Hides its time behind the other work, costs a call (page 6) |
| Review image | Built only if at least one field is LOW | Extra seconds only on documents with LOW cells |
| Retries | Wait about 2 to 3 s, then 4 to 5 s between attempts, plus the failed attempt's own time | A retried call can add a minute (below) |

Recorded harness numbers (local runs over a shared proxy, three forms, 63 to 71 documents, at the time of writing): total mean about 17 to 20 s, p95 about 20 to 25 s, validator time mean about 15 to 18 s. The validator time dominates, which fits the overlap: the slower of the two paths sets the total. A second lane of focused crops was recorded at mean about 5 s against about 20 s for the main lane, and the combined time stayed close to the main lane because the lanes run in parallel.

**Harness only.** The repository holds no production latency percentiles. The trace and snapshot scripts support DEV and UAT, and production monitoring is assigned to DevOps in the release procedure. Never quote these harness values as the production latency.

## Concurrency: four different limits

People say "concurrency" for several things. Keep them apart.

| Limit | Default | Scope | What it does |
|---|---|---|---|
| Document concurrency in the harness | 1 | One evaluation run | How many documents the run sends at once; above 1 is load evidence, not a baseline |
| Segments per job | 4 in settings | One job | Extra regions wait in batches |
| In-flight model calls | 5 (`llm_max_concurrent`) | One process | A semaphore; the HTTP pool allows this plus 2 connections |
| Call rate | 60 per minute (`llm_rate_limit_rpm`) | One process | A token bucket: starts full, refills rpm/60 per second, one token per attempt, sleeps instead of rejecting |

Order per attempt: limiter, then semaphore, then the call. A retry goes through both again. The logged call duration covers the limiter wait, the semaphore wait and the request itself; the two waits are also logged separately. Each attempt logs its own event with its own duration; the wait fields are on the success event only. So read the separate wait fields to tell queueing from a slow model.

The defaults above are code defaults. The deployed values were not found in the deployment files of the checkout, so say "default" unless you read the running service.

Analogy: the token bucket is the ticket dispenser at a toll plaza and the semaphore is the number of open lanes. Cars do not drive slower when the queue grows; they wait. That is why p95 rises with load while the per-call time stays the same.

## Reading a p95

p95 is the value that 95 percent of documents beat. With 20 documents it is the second-slowest, so one slow document moves it. With 6 documents it is almost the maximum.

| Question | Answer |
|---|---|
| Method | Nearest rank: sort, take the value at rank ceil(0.95 x n). Other tools interpolate; say which you used |
| Sample size | Report n beside p95; below about 20 documents treat it as indicative |
| Gate | In the repository the gate is p95 at most +25 percent against the worst baseline run, and retry rate at most 5 percent (the retry rate has no definition per call or per document in the gate text) |
| Window | Run baseline and candidate interleaved in the same window; two baselines hours apart differed on about 30 unrelated cells, and provider speed changes over a day (recorded in the project notes) |
| Accepted exceptions | An arm with p95 +32 percent was accepted by the owner because the target cells were fixed in every repeat (Case CY). The acceptance is a decision, recorded in the change description |

## Retries and timeouts as latency sources

| Setting | Value | Note |
|---|---|---|
| Attempts | `LLM_MAX_RETRIES` = 3 means 3 total attempts, so 2 retries | The module docstring says "max retry attempts"; the loop shows the total |
| Backoff | min(2 x 2^(attempt-1), 60) s plus 0 to 1 s jitter; a `Retry-After` header replaces the backoff term | |
| Retried errors | Rate limit, timeout, connection, 5xx | A 400, 401, 422 or a truncation error is not retried |
| Service timeouts | Connect 10 s, read 300 s, write 30 s | Environment variables can change them |
| Harness timeout | 120 s request timeout by default | Not the service value; a harness result says nothing about the 300 s |

Derived upper bound for one call that always fails with a timeout: 3 attempts x 300 s plus about 8 s of backoff, about 15 minutes. In screening, the models with 39 and 85 retries were also the slowest (Case CN). Retries and p95 belong in the score.

A truncation is a different failure: a reasoning model that runs out of its completion budget (8,000 tokens at low effort, 20,000 at medium, 40,000 at high) raises an error, is not retried, and the segment returns empty fields with an error string (Case Y is the whole-document form of it).

## The execution contract

The documentation lists what must match before latency is comparable: parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. That is eight items. The code is narrower.

| Layer | What it holds |
|---|---|
| Docs (experiments and metrics guides) | The eight items above; a missing value in the baseline means latency is reported as not comparable |
| Matrix runner (`ocr_eval_mlflow`) | An `execution_contract` with four keys: `parallel` (default true), `document_concurrency` (default 1), `request_timeout_s` (default 120.0), `max_retries` (default 3) |
| Pair comparison (`ocr_eval_workbench`, comparability module) | Six items per pair: form, dataset release, evaluation hash, document-set hash, field-policy hash, execution-contract hash. The contract enters as one hash |

Verdict words in the code, exactly:

| Situation | Check value | Final status |
|---|---|---|
| Item present on both sides and equal | PASS | PASS if every item passes |
| Item present on both sides and different | FAIL | NOT_COMPARABLE |
| Item missing or empty on either side | UNAVAILABLE | UNAVAILABLE |
| One item missing and another different | UNAVAILABLE and FAIL | UNAVAILABLE (missing wins) |

So the documentation's "not comparable when missing" is stricter in words than the code: the code says UNAVAILABLE for a gap and NOT_COMPARABLE for a mismatch, and checks missing first. Two further points: whether provider route, image detail, temperature and effort enter the hash through the pipeline identity was not confirmed, so do not assume the four recorded keys cover all eight; and a condition is BLOCKED, never scored as zero, when a document is incomplete, a lane has logical errors, the provider strips images or the response is truncated.

## Harness versus production

| Difference | Effect | Mitigation |
|---|---|---|
| Document concurrency 1 in the harness; real load is parallel | Harness p95 understates queueing | Run a load arm separately and label it load evidence |
| Timeout 120 s versus 300 s | Slow calls fail in the harness that would finish in production | Say which timeout applied |
| Image bytes: an older runner wrapped images as 72-dpi PDFs, about 1.33 times larger than production; newer lanes send raw bytes (Case AU) | Different image size changes accuracy and latency | Check the input path before comparing |
| Shared proxy, provider load by hour | Latency moves by window | Interleave arms in one window |
| Harness concurrency above 3 | A focused-crop profile hung once at 6 (Case CS) | Keep to the owner's cap of 3 for validator-only and matrix runs |
| Warm containers and cached config (PH) | The arm may not run the intended model | Verify the model from logs first (Case Q) |

Rollback of a latency regression is the rollback of the model change: revert config through the release procedure (the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises").

## Key takeaways

1. Extraction and validation overlap, so total time is close to the slower path; the validator usually sets it.
2. Concurrency has four limits (harness documents, segments per job, in-flight calls, call rate); queueing raises p95 without slowing any call.
3. Report p95 with n, the method, the window and the execution contract; the gate is +25 percent against the worst baseline run.
4. The code distinguishes UNAVAILABLE (missing) from NOT_COMPARABLE (different) and checks missing first; the runner records four of the eight documented items.
5. Every latency number in the repository is harness only; production percentiles are not recorded here.

---

Related: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[5. Evaluating a Model Change]] | [[6. Cost and Call Counts]] | [[Appendix E: Model Decision and Gate Rules]] | the series "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes"

Navigation: Previous: [[6. Cost and Call Counts]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]
