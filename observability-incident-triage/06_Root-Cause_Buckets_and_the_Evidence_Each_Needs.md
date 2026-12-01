# 6. Root-Cause Buckets and the Evidence Each Needs

Navigation: Previous: [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Home]] | Next: [[7. Latency and the Execution Contract]]

---

**Time:** 6 minutes.
**Say this:** "A bucket is a claim about where the cause lives, so it needs evidence before it is written down. The case tool knows ten bucket values; the agent's table groups them into six rows. 'Contract' is not a bucket at all. It is a track, and I will show you the difference in one slide. For each bucket I will tell you what proof it needs and which look-alike it is most often mistaken for."

## Two lists, not one

The case tool (`ocr_eval_projects/scripts/bugfix/case.py`, with the lists in `ocr_eval_projects/src/ocr_eval_projects/cases.py` and `case_workflow.py`) validates two separate fields:

| Field | Allowed values (as coded) | Question it answers |
|---|---|---|
| `root_cause` (the bucket) | `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible` | Where does the cause live? |
| `track` | `accuracy`, `contract`, `defect` (a missing track is read as `accuracy`) | Which workflow fixes it? |

The tool checks each value against its own list. It does not check that a bucket fits a track: that judgement stays with the engineer and is recorded in the case. The only track-specific check at the time of writing is that a contract case with the decisions step marked done must hold at least one recorded decision.

## How the two lists relate to the agent's bucket table

The BU Bugfix agent (`.github/agents/bu-bugfix.agent.md`, Phase 0) shows a shorter table of six rows. Both are correct; they are different views of the same thing.

| Agent table row | Tool values it covers | Track in the agent table |
|---|---|---|
| config | `config`, plus `prompt` and `crop_region` (hint wording and crop bands are config items) | accuracy |
| postprocess | `postprocess` | accuracy |
| code | `code` | defect (deterministic) or accuracy |
| data_gt | `data_gt` | none |
| model, infra | `model`, `infra` | none (ops, not this workflow) |
| code (contract) | `code` | contract |
| not in the table | `unknown`, `not_reproducible` | decided case by case |

Two consequences. First, `prompt` and `crop_region` give a more exact label when the evidence supports it; use `config` when the lever is a general profile or feature-config item. Second, a contract problem is recorded as root cause `code` and track `contract`; there is no `contract` bucket.

```mermaid
flowchart TD
  E["Evidence in hand: trace, original with hash, config snapshot, stored result"] --> Q1{"Original shows the reported field and matches the reporter's copy?"}
  Q1 -->|no| D["data_gt: ask for the file or a correct id"]
  Q1 -->|yes| Q2{"Reproduces on the deployed config, original bytes, production page size?"}
  Q2 -->|"no, N of N pass"| N["not_reproducible: close with our own job id"]
  Q2 -->|yes| Q3{"Raw lane output right, only the format wrong?"}
  Q3 -->|yes| P["postprocess (track accuracy)"]
  Q3 -->|no| Q4{"Value right, but shape or type wrong for the consumer?"}
  Q4 -->|yes| C["code with track contract"]
  Q4 -->|no| Q5{"Step ran, result wrong, a failing unit test is possible?"}
  Q5 -->|yes| K["code with track defect"]
  Q5 -->|no| Q6{"Wording, crop or DPI change fixes it in a controlled A/B?"}
  Q6 -->|yes| G["config, prompt or crop_region (track accuracy)"]
  Q6 -->|no| Q7{"Timeouts, provider, cached config, build skew?"}
  Q7 -->|yes| I["infra: platform owner"]
  Q7 -->|no| M["model, or unknown with the checked list"]
```

The diagram is series guidance built from the agent's table and the scenario templates. It is a reading order for the evidence, not an algorithm: several questions can be answered by the same trace.

## The evidence each bucket needs

| Bucket | Evidence that must exist before the label is written | Fix lives in |
|---|---|---|
| `config`, `prompt`, `crop_region` | Reproduces on the deployed config; the trace shows the crop and page size; a controlled A/B on a frozen set improves the field without regressions | Bundled profile or feature-config JSON |
| `postprocess` | The raw lane output is right and only the format differs; a deterministic rule fixes it on every document checked | `postprocess_rules` |
| `code` | The trace shows the step ran and the result is wrong (for example a crop ran and Lane B returned null, `overlay_non_null_count` 0 of n), plus a failing unit test on the base branch | Python plus a unit test |
| `code` with track `contract` | The value is right; the consumer needs another shape or type; the stored record and the API response are compared | API boundary behind a per-form feature-config key |
| `data_gt` | The original differs from the reporter's copy (hash), or does not show the reported field, or the ground truth is wrong or illegible | Ground truth, or a BU decision |
| `model` | The same document fails with identical inputs both on the deployed build and in a pinned local run, or a diagnostic probe shows the model cannot read the field | An ops or model ticket, not this workflow |
| `infra` | A change in timeouts, provider, proxy, cached config or build skew, shown by events or by the proof matrix | The platform owner |
| `not_reproducible` | N of N repeats on the deployed build return the expected value; the original job is gone or came from an older build | Nothing; close with our own job id |
| `unknown` | A written list of what was checked and what was proven | A human decision |

A failed pipeline step is a code or infra clue, not a verdict. On the current develop branch the stored result carries `pipelineErrors` when a step failed, but the API response does not expose it; the evidence is in the job table, not in what the reporter sees. A failed segment does not even reach `pipelineErrors` (page 5).

## Common misclassifications

| It looked like | It was | What gave it away |
|---|---|---|
| A config bug | Code: a crop ran, Lane B returned null, the old merge kept Lane A (Case AE) | The merge counts in the trace; no profile change could fix it |
| A model failure | A harness input difference: the evaluation wrapped the image at 72 dpi, production passes raw bytes (Case AU) | The `[Segmenter]` page size |
| A worse candidate model | An arm that never ran the new model: config read once per warm container (Case Q) | No log line carried the new model name |
| A comparator problem (null validator values) | Reasoning output truncated, validator segments failed (Case Y) | The TRUNCATED text inside the `[V3] ... FAILED` line, `finish=length`, a short validator field count |
| An accuracy bug | A wrong job id: the original does not show the field (Case H) | The stored original |
| An extraction error | A wrong ground-truth label copied into a pin rule (Case A) | The label itself, not the model output |
| A value problem | A type problem: right value, list needed (Case F) | The stored record against the API response |
| A hard bug | A model limit on handwriting, fix abandoned by decision (Case D) | Probe negative, no lever left |
| A reportable defect | Not reproducible on the current build (Case E) | Repeat counts on the deployed build |
| "Nothing changed, so the model changed" | Cause unknown: image, config and input identical, outcome different (Case AO) | The proof matrix was complete and still silent |

Cases G and X are the clean positives. Case G: a crop band missed the table on one layout variant, and a config-only change fixed it (`crop_region`). Case X: full-width and half-width characters were normalised by a deterministic postprocess rule, not by wording (`postprocess`). In both the evidence order held: reproduce, name the lever, test it on a frozen set.

## Tracks

| Track | What the report is | First proof | Then |
|---|---|---|---|
| `accuracy` | A value is wrong and a config or postprocess change might fix it | Reproduce on the deployed config with the original bytes at the production page size | Levers cheapest first: prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code |
| `contract` | The value is right; the consumer needs another shape or type | Compare the stored record with the API response | Two or three design options with blast radius; shape at the API boundary; consumer-facing choices are asked and recorded |
| `defect` | A deterministic code fault | A failing unit test on the base branch | Fix, one end-to-end run, a small regression sample |

Model and infra findings leave this workflow: the output is a record and a hand-off, not a fix.

## Proof of non-reproduction

"I could not reproduce it" is a finding only with numbers. The not-reproducible template asks for N of N repeats of the reporter's document on the deployed build (for example 5 of 5 or 10 of 10) and a UAT job id of our own, recorded in the case. When a closed ticket fails again with identical inputs, the parity-proof template compares ten dimensions between the earlier pass (T0) and the failure (T1): code build, bundled profile, feature configs, app config, input document, request shape, models actually called, execution health, determinism and provider or platform.

| Rows 1 to 7 | UAT repeats now | Local pinned run | Verdict | Bucket |
|---|---|---|---|---|
| All identical | fail | pass | Path differs from local | `infra` |
| All identical | fail | fail | Model-side behaviour unstable | `model` |
| All identical | pass | pass | Intermittent, not reproduced | `not_reproducible` |
| All identical | pass | not run | Recovered transient outage | `infra` |
| Any row differs | any | any | Something changed on our side | `config` or `code` |
| Input hash differs | any | any | A different file was sent | `data_gt` |

The template requires at least 10 UAT repeats and at least 5 pinned local runs for the determinism row, and allows the sentence "it is not our change" only when the matrix is complete. Wording rule: never write "the model is wrong" or "the provider is at fault" unless confirmed.

## Key takeaways

1. The case tool has ten bucket values and three tracks; the agent's table groups the buckets into six rows. `contract` is a track.
2. A bucket is a claim; write it only with its evidence (the table above), or write `unknown` with the list of what was checked.
3. Most misclassifications swap a harness, a cache, a wrong file or a swallowed failure for "the model".
4. Reproduce before fix: N of N repeats on the deployed build for accuracy and contract, a failing test for a defect.
5. "Not our change" needs the full proof matrix; one passing run proves little because model output is not deterministic.

---

Related: [[4. The Triage Procedure from Job ID to Track]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[7. Latency and the Execution Contract]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[Home]] | Next: [[7. Latency and the Execution Contract]]
