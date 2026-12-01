# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Model Selection Demo Repo]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our evaluation stack to choose a model better. You need five habits: write down the role the model plays, prove which model really ran, compare against the worst of a few baseline repeats, look at accuracy, stability, latency and cost together, and write the rollback before the change. That is a day of work and a spreadsheet. Everything else in this series is what we added when the minimum failed."

## The principle

A model change is a role-fit decision measured on four axes (page 2). Do the cheap checks first, and never believe a result until you have proved the model you named is the model that ran.

## The minimum, in five habits (guidance)

| # | Habit | What to do tomorrow | Why (case) | Time to set up (ILLUSTRATIVE) |
|---|---|---|---|---|
| 1 | Name the role and the setting | One line per role (extraction, validator, classification): the model class, the effort, the temperature, where it is configured. Re-read the config; do not trust a note | Notes go stale (a knowledge file still shows older roles as current) | 1 hour |
| 2 | Prove the served model | For every run, copy the model and effort from the service log or a probe, not from the config you edited. Check that effort is really sent for that family | Case AY (default effort); Case Q (cached config); Case CQ (silent fallback) | 1 to 2 hours |
| 3 | Repeat and compare to the worst baseline | Three baseline repeats on the same documents; the candidate must beat the worst baseline, not the best, and the spread is your noise band | Case CN; Case CR | half a day |
| 4 | Score four axes in one table | Accuracy (and blank-field behaviour), stability (cells that flip between repeats), latency (mean and p95 with the setup written beside it), cost (price, call count, ILLUSTRATIVE per-document figure) | Case CO; Case W | 1 hour for the template |
| 5 | Write the rollback first | The old config value, where it lives, who pushes it, and how you will know it worked. A model change is a config change; revert it through the release procedure | Case CT (config test) | 30 minutes |

The time column is a planning guess for a small team, not a measurement.

## The four-axis scorecard without tooling

Copy this into a sheet (ILLUSTRATIVE values, not recorded results).

```
change:     validator model X -> Y        role: validator        date: <date>
served model proof: log line / probe        effort proof: yes/no
repeats: 3 baseline + 3 candidate           window: same hour, interleaved

axis         baseline (worst)   candidate (worst)   gate
accuracy     90.0               96.0                not lower
blank boxes  ok                 ok                  not worse
stability    180 cells flip     40 cells flip       report
latency p95  21.0 s (n=60)      22.5 s (n=60)       at most +25 percent
cost         price x calls, ILLUSTRATIVE            owner decides
retries      0                  0                   at most 5 percent
decision: <ship / reject / stop>   decided_by: <role>   rollback: <old value, where>
```

Three rules make it work: the worst baseline repeat is the bar; a documented exception (for example p95 above the gate) is a decision with a name, not a quiet pass; and a missing value (no cost, no contract) is written as "not recorded", never as zero.

## The three screening steps before you pay for a full arm

1. Run the candidate as the validator only on frozen documents and score it against ground truth.
2. Pair the saved outputs offline to predict the LOW rate (page 5).
3. Only then run a full arm with the gates, one baseline and one candidate first, the rest only if the first pass is clean.

## What to add next, in order

1. A script that refuses a run without a recorded model proof and an expected model.
2. A cost metric (tokens per call, price date, calls per document) next to every run.
3. A config test that validates model ids and the family routing for every model in the profiles (Case CT, Case AY).
4. A load arm kept separate from the baseline, with the execution contract recorded (page 7).
5. A scheduled re-check of the price list and of the vendor's model list.

## What this approach is not

- **Not a model ranking.** Every result in this series is on these forms, this data, at that time. A model that lost here may win on your documents.
- **Not a cost forecast.** Per-document costs in this series are illustrative; no real cost per document is recorded.
- **Not production latency.** Harness latency over a shared proxy says little about production; production percentiles are not in the repository.
- **Not proof that the model ran.** A config value or a deployed version is a permit; only the log or a probe shows what served the request.
- **Not approval to ship.** A smoke, one document or a local arm is not DEV, UAT or production approval; the release procedure still applies.
- **Not a substitute for human review.** Reviewers still check LOW fields, and a stronger validator does not remove escaped HIGH-wrong values.

## When this is overkill

| Situation | What to do instead |
|---|---|
| A one-off script on ten documents | Try two models side by side and read the outputs; keep the served-model check |
| A prototype with no consumers | Pick a default and revisit when a user depends on it |
| A model that cannot change (contract, region or policy fixes it) | Record the constraint; spend the effort on prompts, crops and rules |
| One role, one form, runs a few times a year | The scorecard sheet and one repeat; no tooling |
| A price difference too small to matter against the review cost | Decide on accuracy and stability; skip the cost model |

The approach pays when several forms share a pipeline, when a model change can move a rate that people act on (the LOW rate), and when someone other than you must trust the result. If none of those holds, keep the served-model check and the rollback line and stop there.

## Key takeaways

1. Name each role's model, effort and config location, and re-read the config instead of trusting a note.
2. Prove which model ran and that effort was applied, from logs or a probe, before any result counts.
3. Compare to the worst of three baseline repeats on four axes in one table; missing values are written "not recorded".
4. Write the rollback before the change; a model change is a config change.
5. This is not a ranking, a cost forecast or production latency; for a one-off, it is overkill.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[5. Evaluating a Model Change]] | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Appendix A: Templates]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[9. Live Demo: The Model Selection Demo Repo]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[Appendix A: Templates]]
