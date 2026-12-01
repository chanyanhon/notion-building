# 2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes

Navigation: Previous: [[1. Why Model Choice Becomes Guesswork]] | [[Home]] | Next: [[3. The Model Roles in the Pipeline]]

---

**Time:** 5 minutes.
**Say this:** "There is no best model. There is the best model for one role, on our forms, measured on four things at once: how often it is right, how stable it is, how long it takes, and what it costs. A candidate has to pass all four against a baseline we also measured, and it has to be easy to take back. If we cannot measure an axis, we say so and we do not pretend."

## The idea

Two sentences carry the whole series.
1. A model is chosen for a **role** (reader, second reader, box drawer, classifier), not for a leaderboard.
2. A change is judged on **four axes** against a measured baseline, with gates written before the run and a rollback written before the deploy.

## Why role-fit

The same model can be good in one role and poor in another. The confidence step in this service is a binary agreement of two readers. When a field's two values agree (match type exact, canonical or normalized) the cell is HIGH; fuzzy or no match gives LOW. So a validator is judged by how well it reads, but also by how its mistakes relate to the primary's mistakes, and by habits such as filling a default into a blank box (Case CO).

| Role | What it needs from a model | What a poor fit looks like |
|---|---|---|
| Primary extraction | Best reading of the whole form or its regions, consistent output conventions | Format drift (separators, widths), dropped characters, many blank false positives |
| Second lane (focused crops) | Good reading of small, dense regions | Inventing text from leftover ink; a boundary tuned on one layout failing on another |
| Validator | Independent, accurate second reading; no invented defaults | False alarms (primary right, validator wrong); correlated mistakes that hide errors as HIGH |
| Box drawing for review images | Reliable boxes from a strict schema | Silent empty result, so no review image |
| Classification | Decisive layout cues; honest confidence | A wrong call with high confidence; a rare look-alike class lost |

In the recorded validator study, about two thirds of LOW cells in the old setup were "primary right, validator wrong". The lever was the validator model, not the comparison rules. Format-only comparison fixes covered about 10 of 573 disagreeing pairs.

## The four axes

| Axis | What you measure | Repository key or evidence | Noise and trap |
|---|---|---|---|
| Accuracy | Canonical accuracy against frozen ground truth; HIGH coverage and precision; escaped HIGH-wrong; LOW rate with its LOW count | `quality.primary_canonical_micro`, `quality.validator_canonical_micro`, `confidence.*` keys | Small frozen sets: with 12 marked documents one document is 8 points |
| Stability | Cells whose value changes across repeats of the same setup; A/A spread | Repeat runs; per-cell majority | Cheap models flip many cells; one run ranks noise (Case CN) |
| Latency | Mean and p95 per document, retries, failed documents | `latency.total.mean_s`, `latency.total.p95_s`, `reliability.retry_total` | Only comparable with the same execution contract (page 7) |
| Cost | Calls per document times price per call | No committed producer; derived by hand (page 6) | No cost per document is recorded; any figure is ILLUSTRATIVE |

Stability is the axis teams forget. In the recorded study the most stable model changed 17 of about 2662 cells between repeats; a cheap fast model changed 228 (Case CN). A difference of a point or two between two models is inside that noise unless you repeat and take a per-cell majority.

## The decision picture

```mermaid
flowchart TD
  R["Name the role and the problem"] --> S["Screen cheaply: validator-only run on frozen documents"]
  S --> P["Pair offline: predict LOW and HIGH-wrong"]
  P --> G["Full arm: baseline vs candidate, gates written first"]
  G --> Q{"First pass improves and an audit says it is real?"}
  Q -->|no| N["Record a negative result"]
  Q -->|yes| T["Staged repeats, A/A noise band, per-document list"]
  T --> V["Deploy: prove the served model from logs"]
  V --> B["Rollback note ready: config revert, backup restore"]
```

Read it from the top: each step is more expensive than the one before, so a weak candidate should die early. Page 5 gives the ladder in detail and says which steps are committed tools and which were scratch work.

## A model change is rarely the first lever

The bug-fix procedure orders levers cheapest first: prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, then code. A model change sits near the end because it moves everything at once. It is the right lever when the cause is reader quality (Case W) and the wrong one when it is a format or scoring artefact.

## Worked example (ILLUSTRATIVE)

Invented numbers for a candidate validator, compared with the worst baseline run.

| Axis | Baseline (worst repeat) | Candidate | Gate (repository text) | Verdict |
|---|---|---|---|---|
| Canonical accuracy | 94.0% | 95.5% | not lower | pass |
| LOW rate | 9.5% | 4.0% | lower (series guidance) | pass |
| Escaped HIGH-wrong | 55 cells | 52 cells | not higher | pass |
| p95 per document | 20 s | 29 s | at most +25 percent | FAIL (+45 percent) |
| Cost per document | 1.0 (index) | 1.6 (index) | none recorded | owner decision |

One failed gate means the next lever or a written trade-off accepted by the owner. It does not mean "ship, because accuracy went up". An earlier recorded arm between two validators failed exactly this gate (the slower one was about +45 percent on p95) while lowering escaped HIGH-wrong slightly.

## A recorded pass and a recorded fail

- Case W (recorded, three runs of the candidate against one baseline run, on pinned frozen data): the LOW rate went from 9.73 percent to 3.45 percent, HIGH precision stayed equal or rose (97.62 to about 98.0 percent), escaped HIGH-wrong did not rise, there were no failed documents, and all gates passed. The baseline was a single run, which the record lists as a limit.
- Case B (told in the earlier series): a model switch fixed one reported document and failed the gate on the others. Nothing shipped.

## What this idea is not

It is not a model ranking and it does not say that the strong model should be primary everywhere. It does not replace a human judgement on trade-offs: consumer-facing choices stay with the owner. It is overkill for a throwaway experiment with no consumer; the minimum version is on page 10.

## Key takeaways

1. Choose a model for a role, and test the role's habits (blank boxes, separators, boxes drawn), not just overall accuracy.
2. Measure four axes: accuracy, stability, latency and cost, against a baseline that was also measured.
3. Repeat before you compare: stability differences between models are larger than most accuracy gaps.
4. Write the gates and the rollback before the run; one failed gate means a written decision, not a quiet ship.
5. Where an axis is not measured (cost, production latency), say so and label estimates ILLUSTRATIVE.

---

Related: [[1. Why Model Choice Becomes Guesswork]] | [[5. Evaluating a Model Change]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[1. Why Model Choice Becomes Guesswork]] | [[Home]] | Next: [[3. The Model Roles in the Pipeline]]
