# 6. Cost and Call Counts

Navigation: Previous: [[5. Evaluating a Model Change]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[7. Latency, Concurrency and the Execution Contract]]

---

**Time:** 6 minutes.
**Say this:** "We do not know what a document costs. No file in the repository records a cost per document, a token count per document or a monthly bill. What we can do is count calls, because the structure of the pipeline fixes how many calls a document makes, and multiply by a price if one is recorded. I will show the formula, a worked example with illustrative numbers, and the list of things we cannot say. The honest message is: cost is the fourth axis, and today it is the one we measure least."

## What is recorded and what is not

| Item | Status at the time of writing | Source class |
|---|---|---|
| Price per 1M input and output tokens | Recorded for ten model classes in the project knowledge file, 'as recorded on 2026-11-13' (the day the validator study was written up). Units are written "$ per 1M"; per 1M tokens is the evident reading, the file does not say so | Private project note |
| Price for the models that currently act as primary extraction and as validator on most forms | The strong reasoning class used as primary is in the table. The cheaper validator class and the older primary class have **no recorded price** | Gap |
| Cost per document, per form, per month | **Not recorded anywhere** (searched the service, the harness, the workbench and the docs) | Absence |
| Tokens per call | Logged by the service for reasoning calls only (completion, reasoning and output tokens, in the application log). Not stored in the API response or as a metric | Code |
| A cost metric in the evaluation workbench | The lane publication check looks for a metric named `cost.usd_per_1k_docs` and a `cost_basis` tag and only warns "no cost metric recorded". No script in the three evaluation packages writes that metric (checked by search) | Code |
| Human review cost per LOW field | Not recorded. See the confidence series for how to model it | Gap |

So every cost-per-document number in this series is ILLUSTRATIVE (built from the formula below) or SIMULATION (the demo). None is a measurement.

## The recorded prices, as recorded

These are the only prices the project notes contain. They sit next to the accuracy findings of the validator study. Class labels are used instead of model names; the names are in Appendix D.

| Class (descriptive) | Input / output, $ per 1M, as recorded | Why it is in the study |
|---|---|---|
| Cheapest reasoning-family class | 0.1 / 0.5 | Cheap but slow under load and unstable between repeats |
| Mid-priced class that scored best and most stable | 1 / 5 | Chosen as validator in the study, later used as primary on three forms |
| Mid-priced classic class | 2.5 / 15 | Slow and middling accuracy |
| Premium class | 10 / 50 | Many retries, slow |

Two warnings. First, a price per token is not a price per document: a reasoning call also pays for hidden reasoning tokens, so the same model costs more at a higher effort. Second, the price list was a snapshot. Prices change; re-read the provider's current list before a decision.

## The formula

Calls per document come from the structure (derived from the code; counts drift when a profile changes):

```
calls = extraction calls
      + Lane B extraction calls          (if the form has a second lane)
      + validator calls                  (same number as the Lane A extraction calls)
      + secondary validator calls        (same number as the Lane B extraction calls)
      + bbox calls                       (one per review segment, made speculatively)
      + retries                          (up to 2 extra attempts per failed call)
```

Rules read in the code:

| Rule | Detail |
|---|---|
| Whole-document profile | One call per page (the segmenter default for an empty layout was not read; this is the recorded design statement) |
| Segmented profile | One call per region per page that holds at least `min_fields_per_segment` fields; the value is 1 in every JP profile read, so every region with a field is called |
| Validator | Runs the same bundle through the same service class, so it makes as many calls as the lane it checks |
| Bbox detection | One call per review segment. Single-page A4 forms are reviewed as one segment; one form is an A3 scan reviewed as two. The call starts speculatively and is cancelled if unused, so assume it is paid even when no field is LOW (the cancel may save part of it; how much was not measured) |
| Retries | `LLM_MAX_RETRIES=3` means 3 total attempts, so at most 2 retries. Only rate-limit, timeout, connection and 5xx errors are retried |
| Classification | One call per file; a PDF uses its first page only |

Current region counts (at the time of writing; re-read the profiles): the request form has a whole-document Lane A and 5 Lane B regions; the certificate form has a whole-document Lane A and 7 Lane B regions; the treatment report has 2 Lane A regions and 1 Lane B region; the declaration form has 6 regions and no Lane B.

```mermaid
flowchart LR
  D[One page] --> E[Lane A extraction: 1 call]
  D --> F[Lane B crops: 5 calls]
  E --> V1[Validator A: 1 call]
  F --> V2[Validator B: 5 calls]
  D --> B[Bbox detection: 1 call]
  V1 --> M[Compare and merge]
  V2 --> M
  B --> M
```

## Derived call counts for one page (ILLUSTRATIVE assumptions: one page, every region active, no retries)

| Form shape | Extraction | Lane B | Validators | Bbox | Total |
|---|---|---|---|---|---|
| Whole-document Lane A plus 5 crops | 1 | 5 | 1 + 5 | 1 | **13** |
| Whole-document Lane A plus 7 crops | 1 | 7 | 1 + 7 | 1 | **17** |
| 2 regions plus 1 crop | 2 | 1 | 2 + 1 | 1 | **7** |
| 6 regions, A3 scan, no Lane B | 6 | 0 | 6 | 2 | **14** |
| Classification | 1 | 0 | 0 | 0 | **1** |

The bbox count is the speculative part of the model. Treat the totals as upper-ish planning numbers, not as billing facts.

## A worked example, all numbers ILLUSTRATIVE

Take the 13-call form. Assume (ILLUSTRATIVE, not measured) 3,000 input tokens and 1,500 output tokens per call including hidden reasoning, the same for every call. Cost per call = input tokens x input price + output tokens x output price.

| Role (calls) | Assumed price, $ per 1M in / out | Cost per call | Cost for the role |
|---|---|---|---|
| Extraction + Lane B (6) | 1 / 5 (the recorded mid-priced class) | $0.0105 | $0.063 |
| Validators (6), cheap class | 0.1 / 0.5 (ILLUSTRATIVE stand-in; the real price is not recorded) | $0.00105 | $0.0063 |
| Bbox (1), cheap class | 0.1 / 0.5 (stand-in) | $0.00105 | $0.00105 |
| **Total per document** | | | **about $0.070** |

What the arithmetic teaches, independent of the made-up token counts:

| Alternative (same calls) | Validators priced at | Validators cost | Total | Reading |
|---|---|---|---|---|
| Cheap validator | 0.1 / 0.5 | $0.0063 | about $0.070 | Extraction is about 90 percent of the bill |
| Same price as the extractor | 1 / 5 | $0.063 | about $0.127 | Validators now equal the extractor |
| Premium validator | 10 / 50 | $0.63 | about $0.69 | The validator is about 90 percent of the bill |

A validator is cheap only while its price per call is small, because it makes as many calls as the lane it checks. That is why the validator study (page 5) cared about latency and retries and not only accuracy.

Retries add cost. If 2 percent of calls fail once (ILLUSTRATIVE), 13 calls become about 13.3 attempts per document; the worst case for a call is 3 attempts. A failed attempt that ends in a timeout can also hold a slot for up to the read timeout (page 7).

Throughput ceiling, derived: the per-process limiter defaults to 60 calls per minute, so at 13 calls per document a process can sustain at most about 4.6 documents per minute, and at 17 calls about 3.5. The production values of the limiter were not found in the deployment files of the checkout, so the real ceiling is unknown. This is a latency and capacity limit more than a cost limit (page 7).

## Cost levers, and what we actually decided

| Lever | Effect on calls or price | What the project decided or recorded |
|---|---|---|
| Lower effort | Fewer hidden reasoning tokens; fewer truncations | Effort stays low by owner rule; medium was tried and was no better, about 24 percent slower (Case CW) |
| Cheaper validator | Price per validator call | Only if accuracy and stability hold; the cheapest class was unstable and slow (Case CN) |
| Fewer crops | Fewer Lane B and secondary validator calls | A crop exists to fix a defect; cost is a reason to review old crops, not to drop them blindly |
| Skip bbox | Saves the speculative call | Only through the `llm_bbox_detection` flag; it removes review images, which the reviewers use |
| Third read on disagreeing cells | One extra call on LOW cells | Modelled offline, not adopted: it lowered LOW but raised escaped HIGH-wrong (Case CV) |
| Retry less | Fewer repeated attempts | Retry settings are code and environment; the gate is retry rate at most 5 percent, undefined per call or per document |

None of these levers has a recorded dollar effect. They are decisions on accuracy, latency and risk that happen to change cost.

## What to record from tomorrow

1. Tokens per call (input, output, reasoning) as a metric, not only a log line.
2. The price used, its date and its source, in the same record as the run.
3. A `cost.usd_per_1k_docs` value with a `cost_basis` tag, so the existing publication check stops warning.
4. The number of calls per document that the run really made (count the call events).

## Key takeaways

1. The repository records prices for some model classes and no cost per document; every per-document figure here is illustrative.
2. Calls per document follow from the structure: extraction, crops, validators that mirror the lanes, and one speculative bbox call per review segment.
3. The validator mirrors the lane it checks, so its price per call matters as much as the extractor's.
4. Retries are at most 2 per call and add cost and latency; the limiter caps throughput in calls, not in documents.
5. Start recording tokens, price date and call counts with every run; without them cost stays a guess.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]] | [[Appendix D: Model Role and Setting Catalogue]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[5. Evaluating a Model Change]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[7. Latency, Concurrency and the Execution Contract]]
