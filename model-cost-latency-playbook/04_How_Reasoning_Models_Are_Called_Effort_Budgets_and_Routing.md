# 4. How Reasoning Models Are Called: Effort, Budgets and Routing

Navigation: Previous: [[3. The Model Roles in the Pipeline]] | [[Home]] | Next: [[5. Evaluating a Model Change]]

---

**Time:** 6 minutes.
**Say this:** "A model name goes into one door, and the service decides by the spelling of that name which of three paths the call takes. On the reasoning path it sends an effort and a token budget and no temperature. On the others it does not. A name the service does not recognise goes down the default path without a warning. So 'we set effort low' is a claim about the service, not about the config file, and you check it in the logs."

## Routing by family

The service lower-cases the model name, keeps the part after the last `/` (so a provider prefix is dropped), and decides in this order (`_model_family` in `app/pipeline/llm_service.py`):

| Step | Test on the name | Family label |
|---|---|---|
| 1 | Starts with `gemini` | `gemini` |
| 2 | Starts with any entry of the reasoning prefix tuple | `reasoning` |
| 3 | Anything else | `gpt4` (the default path) |

At the time of writing the prefix tuple has eleven strings in five commented groups: two dash-notation small models, a dot-notation versioned family, an un-versioned chat entry, the newest generation family, and the o-series. Matching is `startswith`. The newest family was added after the validator study found it on the default path (Case AY); a unit test (`tests/test_llm_reasoning_effort.py`) checks that three names of that family (one with a provider prefix) route as `reasoning`, that a `gpt4`-class name stays `gpt4` and that a `gemini` name stays `gemini`. An older note that says the newest family is not routed as reasoning is stale.

The consequence is a class of silent failure: a model whose name does not match any prefix does not fail. It takes the `gpt4` path, gets a temperature and no effort, and uses the provider's own default depth.

## What each path sends

| | `gpt4` | `reasoning` | `gemini` |
|---|---|---|---|
| Call | SDK `beta.chat.completions.parse` with the Pydantic class | `chat.completions.create` with strict `json_schema` | `chat.completions.create` with `json_object` |
| Structured output | Enforced by the SDK | Enforced by the schema (every object `additionalProperties false`, all properties required, defaults removed) | A schema hint is appended as text to the last user message; not enforced by the provider |
| Effort | Not sent | Sent (`low`, `medium` or `high`) | Not sent |
| Temperature | Sent | Omitted | Sent |
| Token cap | Not set | `max_completion_tokens` by effort | Not set |
| Special | | Truncation raises an error | A one-element list result is unwrapped; `enforce_schema=True` switches to strict `json_schema`, and only bbox detection passes it |

Effort values are checked at construction: anything other than low, medium or high (any case) raises a `ValueError`. The effective effort of a call is the call argument or the instance default; it is ignored outside the `reasoning` path. The constructor default chain is the argument, then settings, then the constant `low`.

## Effort budgets and truncation

The budget covers hidden reasoning tokens plus the answer.

| Effort | `max_completion_tokens` |
|---|---|
| low | 8000 |
| medium | 20000 |
| high | 40000 |

An unknown effort key falls back to 8000. If the provider stops with `finish_reason` equal to `length`, the service raises a `RuntimeError`; it never returns an empty result. Empty content with a schema also raises. `RuntimeError` is not in the retry list, so a truncation is not retried, and the segment comes back with empty fields and an error string (the whole-document segment path catches the exception and records its message). This is the mechanism behind Case Y: a reasoning validator returned nothing for a whole form after its output was cut. The current code is schema-constrained and raises; an older note still lists the status as unverified. Usage lines (effort, budget, completion, reasoning and output tokens, finish reason) go to the application log; no metric stores them.

## Retries, limiter, concurrency and timeouts

| Mechanism | Rule (read in code) | Trap |
|---|---|---|
| Retry count | `LLM_MAX_RETRIES` default 3 is the number of total attempts (a loop of 1 to 3), so at most 2 retries | The module docstring calls it "max retry attempts" |
| Retryable errors | Rate limit, timeout, connection, internal server (5xx) | 400, 401, 422 and `RuntimeError` fail at once |
| Delay | `min(2 * 2^(attempt-1), 60)` plus a random 0 to 1 second; a rate-limit `Retry-After` replaces the backoff term (plus jitter) | Env overrides exist for base, max and jitter |
| Rate limit | One process-wide token bucket, capacity `llm_rate_limit_rpm` (default 60), refill rpm/60 per second, starts full; it sleeps, it does not reject | Per process, not per fleet |
| Concurrency | One process-wide semaphore, default `llm_max_concurrent` = 5; connection pool = concurrency + 2 | |
| Order per attempt | Limiter, then semaphore, then the call; re-acquired on every retry | A retry costs a new token |
| Per-job segments | A per-job cap on concurrent segment calls (setting default 4; the service class falls back to 3 when none is passed) | |
| Timeouts | connect 10 s, read 300 s, write 30 s, pool 5 s; the first three are env-overridable | The harness uses a 120 s request timeout |

Defaults are not deployed values: production overrides were not found in the deploy files of this checkout, so read the deployed environment before you reason about throughput. TLS verification is on by default; the workspace rule is never to turn it off. An illustration of the worst case for one call is three read timeouts plus about 8 seconds of backoff, which is a bound, not an expectation.

## Silent-failure classes

| Class | What happens | How to see it | Case |
|---|---|---|---|
| Unknown family | Default path, no effort, temperature sent | The `llm_call_completed` event has no effort for that model; a reasoning-token probe differs by effort | AY |
| Truncation | Error, empty segment, not retried | Error string in the segment result; count of missing outputs | Y |
| Payload rejection by a proxy | Failed segment, empty fields, the other lane's fields remain | Primary field count of the run | CQ |
| Images dropped by a proxy | The model answers without the image | Direct call through the exact production path; the experiment docs mark such a condition BLOCKED | |
| Bbox model in the reasoning family | Box drawing is skipped; a warning is logged; no review image | Missing review images for LOW cells | CI |
| Effort not settable | The eKYC remote config has no effort key in the handler type on this checkout; the default applies | Probe of reasoning tokens; service version check | CP |
| Config not reloaded | Warm containers keep the first load | Model events in the logs, verdict MODEL_CONFIRMED | Q |

About images: the service sends segment images as base64 PNG with the `detail` value from the profile. It has no allowlist and no image-stripping code; `supports_vision()` exists but nothing calls it. A recorded direct-call study found that ten models returned valid image extractions through the production path with 0 errors; that says nothing about other models or other proxies. On some proxies and models, image stripping has been seen; the test is a direct call, not a belief.

## Gemini-path notes

Effort is never sent on this path, and temperature 0 is sent. A recorded probe by effort setting showed that some models of this kind think by default and others do not, which makes "effort low" mean different things on different models (a single probe, so indicative). Because the schema is only a prompt hint by default, a format mistake from this path shows up as a parse error or a wrong field, not as a provider rejection.

## What to do before a model or effort change

1. Say which family the new name routes to (run the routing rule on the name, or read the unit test).
2. Check the effort path for that family: sent, ignored or not settable.
3. Pick the budget for the effort and check for `length` finishes in a small run.
4. Prove the served model and effort from the call events, not from the config.
5. Record the retry and timeout values of the environment you measured in (page 7).

## Key takeaways

1. The spelling of a model name picks one of three call paths; an unknown name takes the default path without a warning.
2. Effort, temperature and token budget are sent or omitted by family; "effort low" is true only where the service sends it.
3. A truncated reasoning answer raises, is not retried and leaves an empty segment: count missing outputs.
4. `LLM_MAX_RETRIES=3` means three attempts; the rate limit and concurrency defaults (60 per minute, 5 in flight) are per process and may differ in production.
5. Verify the served model, family and effort in the call events before any measurement counts.

---

Related: [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix D: Model Role and Setting Catalogue]]

Navigation: Previous: [[3. The Model Roles in the Pipeline]] | [[Home]] | Next: [[5. Evaluating a Model Change]]
