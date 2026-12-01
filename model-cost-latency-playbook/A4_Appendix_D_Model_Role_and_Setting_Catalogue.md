# Appendix D: Model Role and Setting Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Model Decision and Gate Rules]]

> AI reader note: use this page to answer "which model does this role use", "where is that model set", "which key wins", "what effort does it run at", "what does Model class J mean in the pages", "what price is recorded" and "which note is stale". This is the ONLY page of the series where real model names appear. Every name here is "at the time of writing": the configuration files of the JP service were read on 2026-11-27 on the develop checkout (last commit dated 2026-11-25), read-only; the prices were copied from the project knowledge file; a deployed environment can differ from the git copy (page 3). Re-read the files before you quote any row. Where a row rests on a note and not on a file, it says "recorded". Do not copy a model name from this page into any other page, ticket or message that outlives the next config change, and do not invent a price, a ranking or a cost: for most models no price is recorded. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs when you use this page.

---

## 1. How to read this page

| Kind of statement | Meaning | Marked as |
|---|---|---|
| Verified in a file | Read in code or in a config file on the date above | "verified" |
| Recorded | Written in a project note; the figure was copied, not recomputed | "recorded" |
| Not recorded | Searched for and absent | "no price recorded", "not recorded" |
| Guidance | Advice of this series | "guidance" |

The same three kinds of statement are kept apart in the other pages (see [[Appendix E: Model Decision and Gate Rules]]).

## 2. Class labels and real names, at the time of writing

Pages 1 to 10 use class labels. The four classes that page 3 defines are listed first, with the same definitions; the other classes are used only on this page, for the price table. The letters are labels of this series, not vendor terms.

| Class | Definition used on page 3 (identical) | Real name as written in the configuration | How the name was established |
|---|---|---|---|
| Model class A | A fast, cheap reader on the `gemini` code path (no effort is sent to it) | `gemini/gemini-3.1-flash-lite-preview` | Verified: the primary of one form, the validator of the three forms that have a second lane, and the code default for the primary |
| Model class B | A small reasoning model | `gpt-5.4-mini` | Verified: the validator of one form, one classification profile, the code default for the validator |
| Model class D | A mid-size reasoning model | `gpt-5.6-luna` | Verified: the default classification profile |
| Model class J | The strong reasoning model | `gpt-6.1-terra` | Verified: the primary and the second-lane primary of three forms |

Other classes (not defined on page 3; named here because the price table needs them):

| Class | Real name as written | Where it appears | Status |
|---|---|---|---|
| Model class C | `gpt-5.4` | Validator-only screening table | Recorded |
| Model class E | `gpt-5.6-terra` | Same table | Recorded |
| Model class F | `gpt-5.6-sol` | Same table | Recorded |
| Model class G | `gpt-6-luna` | Same table; also the eKYC main-model arm at default effort | Recorded |
| Model class H | `gpt-6-sol` | Same table | Recorded |
| Model class I | `gpt-6-astra` | Same table | Recorded |
| Model class K | `gpt-6.1-sol` | Same table | Recorded |
| Model class L | `gemini/gemini-3.5-flash-lite` | Main-model experiment, arm 2 of 4 | Recorded |
| Model class M | `gemini/gemini-3.8-flash` | Main-model experiment, arm 3 and 4; and the code default for the box-drawing model | Code default verified; the experiment recorded |
| Model class N | `gemini-4-hydrogen` (a bare id on the proxy) | A hard-image probe on one form | Recorded |
| Model class O | `gpt-4o-241120` | The eKYC baseline model in the evaluation notes | Recorded (the eKYC model itself lives in a remote document, page 3) |

Two more strings appear in code and not as classes: the classification service falls back, when the profile has no model and the environment has none, to a hard-coded classic non-reasoning name (`gpt-4o`), and the classification config class carries a malformed default id that the profile value overrides (do not copy it; Case CT is the story).

## 3. Roles by config key and precedence (verified)

Highest precedence first. A value is used only if the one above is empty. "Settings" are the service settings; a remote overlay (AppConfig) can set them at start-up, so they are only the last fallback after the profile and the feature configs (`app/core/appconfig_loader.py` says so in a comment).

| Role | `feature_role` | Model chain | Effort chain | Temperature chain |
|---|---|---|---|---|
| Primary extraction (Lane A) | `primary` | call config, the extraction feature-config item `model`, the profile's embedded feature block `model`, the profile `runtime.model`, `settings.primary_model`, the code constant | call config, feature config, profile `runtime.reasoning_effort`, `settings.reasoning_effort`, the constant `low` | call config, feature block, profile `runtime.temperature` |
| Secondary extraction (Lane B) | `secondary` | only the Lane B bundle's own `runtime` block, then settings, then the constant | the same, own block only | own block |
| Validator of Lane A | `primary_validator` | call config, confidence feature config `validator_model`, `settings.validator_model`, the constant | call config, feature config `reasoning_effort`, `settings.reasoning_effort`, `low`; the profile `runtime` block is NOT read | not part of the chain read here |
| Secondary validator | `secondary_validator` | only the Lane B bundle's own embedded confidence feature block, then settings, then the constant | the same, own block only | n/a |
| Bbox detection | `bbox_detection` | call config, feature block `bbox_model`, `settings.bbox_model`, the constant | not sent for a `gemini` name; a reasoning-family name makes the speculative detection return nothing (it is not started) | the call uses 0 |
| Classification | `classification` | profile `llm.model`, else the environment variable `LLM_MODEL`, else the hard-coded default | profile `llm.reasoning_effort`, passed to the client | profile `llm.temperature` |

Two switches: `llm_bbox_detection` (call config, feature block, `settings.llm_bbox_detection`, default true) turns box drawing on or off; a bbox model whose name routes to the reasoning family means the detection is not started, so no boxes and no review image (Case CI, page 4).

Rules of thumb that follow (guidance):
- A change of `runtime.model` moves the primary and not the validator.
- A validator change needs the confidence feature-config key (or the profile's feature block) in every place that carries it: the git copy and the deployed copy.
- Lane B has its own bundle: a Lane B model is changed in the Lane B profile, not in the Lane A one.
- The classification model lives in the classification profile only; it is read per job (recorded).

## 4. Current model class and effort by form (verified, develop checkout)

"Effort" is what the file sets. For a class A model the effort key is not sent at all (the `gemini` path never sends it), so an empty cell is correct. Temperature is 0 in the profiles; for a reasoning-family model the service omits it.

| Form (JP) | Primary, Lane A | Validator, Lane A | Second-lane primary | Second-lane validator | Box drawing |
|---|---|---|---|---|---|
| Medical certificate | Class J, effort `low` | Class A, no effort | Class J, effort `low` | Class A, no effort | Code default: class M |
| Medical treatment report | Class J, effort `low` | Class A, no effort | Class J, effort `low` | Class A, no effort | Code default: class M |
| Request form | Class J, effort `low` | Class A, no effort | Class J, effort `low` | Class A, no effort | Code default: class M |
| Contracted physician declaration | Class A, no effort | Class B, effort `low` | none (no second lane) | none | Code default: class M |

| Classification profile | Model class | Effort |
|---|---|---|
| Default profile | Class D | `low` |
| Second classification profile | Class B | `low` |

Reading notes:
- The three forms with a second lane carry the explicit primary effort `low` in the profile `runtime` block and in the extraction feature-config item. The validator blocks carry no effort.
- The contracted physician declaration keeps the older roles (cheap reader as primary, small reasoning model as validator): the swap of page 3 (Case T) did not touch it. Its feature-config items agree with its profile.
- No JP profile or feature config that was read sets `bbox_model`, so the code constant applies on every JP form.
- The same resource folder holds profiles and feature configs of another country. Those that were scanned name class A as primary and class B at effort `low` as validator. They are out of scope for this series; do not read the JP state from them.
- A deployed environment holds its own copy of these items (profile table, feature-config table, classification profile table). The git state above is the source of the deployment, not proof of what runs (Cases Q and CQ).

## 5. Code constants and service settings (verified, defaults only)

| Item | Value | Where | Note |
|---|---|---|---|
| Default primary model | Class A | `app/core/config.py` | Last fallback of the primary chain |
| Default validator model | Class B | same | Last fallback of the validator chain |
| Default bbox model | Class M | same | The constant that applies when no `bbox_model` is set |
| Default effort | `low` | same | |
| `llm_bbox_detection` | true | same | |
| `llm_max_concurrent` | 5 | same | In-flight model calls per process (a semaphore); the connection pool allows this plus 2 |
| `llm_rate_limit_rpm` | 60 | same | Capacity of the per-process token bucket; refill rpm / 60 per second; starts full |
| `max_concurrent_segments` | 4 | same | Segment calls per job at a time; the service class falls back to 3 when none is passed |
| Completion budget by effort | low 8000, medium 20000, high 40000 | `llm_service.py` | `max_completion_tokens`, shared by hidden reasoning and output; an unknown key falls back to 8000 |
| Attempts | 3 total (2 retries) | `LLM_MAX_RETRIES` | The module docstring says "max retry attempts"; the loop shows the total |
| Backoff | min(2 x 2^(attempt-1), 60) s plus 0 to 1 s | `LLM_BASE_DELAY`, `LLM_MAX_DELAY`, `LLM_RETRY_JITTER` | A rate-limit `Retry-After` replaces the backoff term |
| Timeouts | connect 10 s, read 300 s, write 30 s, pool 5 s | `LLM_CONNECT_TIMEOUT`, `LLM_READ_TIMEOUT`, `LLM_WRITE_TIMEOUT` | The first three are overridable by environment variable |
| Certificate verification | on | `LLM_SSL_VERIFY` | The workspace rule is never to turn it off |

These are defaults. Production overrides were not found in the deployment files of the checkout, so say "default" unless you read the running service. The harness uses different values (request timeout 120 s, retries 3, document concurrency 1, page 7).

## 6. Family routing: the names that decide the path (verified)

The service lower-cases the name, keeps the part after the last `/`, and tests in order: starts with `gemini` gives the `gemini` path; starts with an entry of the reasoning prefix tuple gives the `reasoning` path; anything else gives the `gpt4` path.

| Group (as commented in the code) | Prefix strings (eleven in total) |
|---|---|
| Dash-notation small models | `gpt-5-mini`, `gpt-5-nano` |
| Dot-notation versioned family | `gpt-5.` |
| Un-versioned chat | `gpt-5-chat` |
| Next generation family | `gpt-6` |
| o-series | `o1`, `o1-mini`, `o1-preview`, `o3`, `o3-mini`, `o4-mini` |

Class by path, at the time of writing:

| Path | Classes (from section 2) |
|---|---|
| `reasoning` (effort and budget sent, no temperature) | B, C, D, E, F, G, H, I, J, K |
| `gemini` (no effort, temperature sent, schema a text hint unless enforced) | A, L, M, N |
| `gpt4` default (SDK parse, temperature, no effort) | O, and any name that matches nothing above |

A new family that is not in the tuple lands on the `gpt4` path without a warning (Case AY). A unit test in the service repository (`tests/test_llm_reasoning_effort.py`) checks three names of the newest family and one name each of the other paths.

## 7. The eKYC service (verified keys, recorded state)

| Item | State |
|---|---|
| Where the model is set | A remote configuration document, per channel and country; keys include `openaiModel`, `gptTimeout`, `gptRetry` (read in `common/src/services/AppConfigHandler.ts` of the eKYC service tree) |
| When it is read | `initiate()` fetches only when the cached copy is empty, so every warm container keeps its first load (Case Q) |
| Reasoning effort | No `reasoningEffort` key in the handler type of the checked-out tree (main branch) at the time of writing; whether a newer branch has it is not known. The snapshot script reads such a key if it exists |
| Baseline model | Class O (recorded) |
| Proof of the served model | `ekyc_model_check.py` verdicts: MODEL_CONFIRMED, MIXED, OTHER_MODEL, NO_EVENTS ([[Appendix C: Command Reference]]) |

## 8. Prices, as recorded

The only price record in the repository is one table of the project knowledge file for the JP service, inside the validator-comparison section dated 2026-11-13 (the file's own last-reviewed date is 2026-11-24). The column is headed "Price in/out $ per 1M"; per 1M tokens is the evident reading, the file does not say so. The figures below are copied as written, not recomputed and not checked against any vendor list. A price is a snapshot: re-read the provider's current list before a decision.

| Class | Real name | Input / output, "$ per 1M", as recorded |
|---|---|---|
| Model class J | `gpt-6.1-terra` | 1 / 5 |
| Model class H | `gpt-6-sol` | 2 / 10 |
| Model class I | `gpt-6-astra` | 10 / 50 |
| Model class F | `gpt-5.6-sol` | 4 / 20 |
| Model class G | `gpt-6-luna` | 0.1 / 0.5 |
| Model class C | `gpt-5.4` | 2.5 / 15 |
| Model class E | `gpt-5.6-terra` | 2 / 12 |
| Model class B | `gpt-5.4-mini` | 0.75 / 4.5 |
| Model class D | `gpt-5.6-luna` | 0.2 / 1.2 |
| Model class K | `gpt-6.1-sol` | 2 / 10 |

No price is recorded for classes A, L, M, N and O. Class A is the validator on three forms, the primary of one form and the code default of two roles, so for the model that makes the cheaper calls of the current profile the repository has no price at all. No file records a cost per document, per form or per month, a token count per document or a monthly bill. Every cost-per-document figure in this series is ILLUSTRATIVE (page 6) or SIMULATION (page 9).

Reading the price column (guidance): a price per token is not a price per document; a reasoning call also pays for hidden reasoning tokens, so effort moves cost; and the screening table that carries these prices also carries retries and time per document, which matter as much (Case CN).

## 9. Statements in the repository that are stale or contradictory

| Statement (where) | What the code or config shows | Rule |
|---|---|---|
| The main project knowledge file names the older roles as current and the strong model as a candidate | The develop profiles show the swap on three forms (section 4) | Code and config win |
| The same file says the newest family is not routed as reasoning, and gives the `gpt-6` names as running at the default effort | The prefix tuple has `gpt-6` and a unit test covers it (section 6); the text is a correction of an earlier state | Re-read the tuple |
| The same file's table marks the old validator as "(current)" | That was true on the date of the study; the profiles now differ | Date every "current" |
| Lessons notes describe an allowlist of vision-capable reasoning models | It exists only in the retired evaluation repository; the service has no allowlist and no image stripping; `is_reasoning()` and `supports_vision()` exist but no application code calls them | Test with a direct call, not a list |
| The `LLMService` docstring says reasoning models cause a proxy 504 with images | Production sends images to a reasoning primary | Outdated for the production path |
| The classification config docstrings say reasoning models are rejected and effort is unused | The service logs a notice for a reasoning-family name and passes the effort on; the default classification profile uses a reasoning-family model | Service code wins |
| The module docstring of the service calls `LLM_MAX_RETRIES` "max retry attempts" | It is the number of total attempts | Count 3 attempts, 2 retries |
| A note says the whole-document truncation fix is unverified | The code is schema-constrained for reasoning calls and raises on `finish_reason == "length"` (Case Y) | Code wins |

## 10. How to re-verify this page in a few minutes (read-only)

1. Open the profile of each form and read `runtime.model`, `runtime.reasoning_effort` and the confidence feature block's `validator_model` and `reasoning_effort`; do the same for the second-lane profile.
2. Open the two feature-config items per form (`general_genai_extraction`, `general_genai_confidence_validation`) and compare with the profile.
3. Open the classification profiles and read `llm.model` and `llm.reasoning_effort`.
4. Read the prefix tuple and the budget table in `llm_service.py`, and the constants in `config.py`.
5. Read the deployed items with the config snapshot script ([[Appendix C: Command Reference]]), and compare names and keys without printing values that are not model settings.
6. Update the "at the time of writing" date, and write down every row that changed.

## Key points

1. Real model names live only on this page; every page says class labels and "at the time of writing".
2. Each role has its own key chain: the validator ignores the profile `runtime` block, Lane B reads only its own bundle, and the bbox constant applies where no key is set.
3. At the time of writing three forms run the strong class as primary at `low` with the cheap class as validator; one form keeps the older roles.
4. The only price record is one table for ten classes, as recorded; no price exists for class A and no cost per document exists anywhere.
5. The name decides the call path: an unknown family silently takes the default path, so re-read the tuple when a new family arrives.

---

Back to [[Home]] | Related: [[3. The Model Roles in the Pipeline]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[6. Cost and Call Counts]]
