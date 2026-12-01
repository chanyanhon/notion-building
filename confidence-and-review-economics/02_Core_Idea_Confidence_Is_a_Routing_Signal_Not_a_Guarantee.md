# 2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee

Navigation: Previous: [[1. Why Confidence Is a Business Question]] | [[Home]] | Next: [[3. How HIGH and LOW Are Decided]]

---

**Time:** 4 minutes.
**Say this:** "HIGH does not mean right and LOW does not mean wrong. HIGH means two independent readers agreed, so we let the value through. LOW means they disagreed, so a person looks. Every confidence number must say which field, which denominator and which ground truth. Without those three, it is an opinion."

## The idea

Confidence in this system is a **routing signal**. It answers one operational question for each field of each document: does this value need a human look before it is used?

- The signal is produced by **agreement between two readers**, not by the model's own opinion of itself.
- The signal is **binary**: HIGH or LOW. There is no score the consumer must interpret. (The service also returns the match type and a fuzzy score for diagnosis, see page 3.)
- The signal is **checked afterwards against ground truth** to learn how good the routing is. That check is a different activity from the routing itself.

## The two-reader design

```mermaid
flowchart LR
  D[Document] --> P[Primary reader: extracts all fields]
  D --> V[Validator: independent second read, same form definition]
  P --> C{Compare per field}
  V --> C
  C -->|agree| H[HIGH: straight through]
  C -->|disagree| L[LOW: person reviews, review image attached]
  H --> O[Consumer]
  L --> R[Reviewer] --> O
```

The validator is a second reading of the same page, not a proof. It is useful because two readers rarely make the identical mistake. It is limited because they sometimes do (see "Agreement is not truth" below).

## The four-quadrant picture

Cross the label with the truth. The truth comes from a ground-truth comparison or from a reviewer, never from the label itself.

| | Value is right | Value is wrong |
|---|---|---|
| **HIGH** | Automation worked (HIGH-correct) | **Escaped HIGH-wrong**: a silent error reaches the consumer |
| **LOW** | **False alarm**: the reviewer confirms what the system already had | Error caught: the review path did its job |

Read the quadrants as costs and benefits:

| Quadrant | Cost or benefit | Typical lever to change it |
|---|---|---|
| HIGH-correct | The benefit we want to maximise (straight-through) | A better validator turns false alarms into this |
| Escaped HIGH-wrong | The expensive error | A stricter comparator, a better primary reader, a fix of ground truth |
| False alarm | Wasted reviewer time | A better validator, a normalisation rule, a field hint |
| Error caught | The reason the review path exists | Keep it; do not tune it away to cut workload |

Page 4 gives the exact formulas for each quadrant and its denominator.

## Two costs and one trade-off

There is no free setting. Making the comparator stricter turns more agreements into disagreements: more LOW rows (more review), fewer escaped HIGH-wrong values. Making it more lenient does the reverse. Page 5 prices that trade-off with illustrative numbers. The repository does not decide the price of a wrong value or of a reviewer minute; the business owner does.

## The three questions every confidence number must answer

| Question | Why it matters | Example of a missing answer |
|---|---|---|
| Which field and which form? | Rates are per form-field pair; a form-wide figure dilutes a bad field | "LOW is 3 percent" with no field named |
| Which denominator and how many rows? | A rate on three rows is weak evidence | "100 percent LOW" on a field with 3 rows |
| Which ground truth? | Correctness is only as good as the label it is compared to | A frozen version that is not the newest, or a ground-truth typo (Case A) |

If a number cannot answer these three, do not decide on it. Put the count next to every rate.

## Agreement is not truth

Two readers can agree and both be wrong. The repository does not split the escaped HIGH-wrong cells into "both readers made the same mistake" and "the ground truth is wrong", so we cannot say how many of each there are (unverified). What the data does show:

- In the validator upgrade (Case W), about 2.4 percent of HIGH rows were wrong before the upgrade (HIGH precision 97.62 percent) and about 2.0 percent after (97.98 to 98.02 percent). HIGH is a good signal, not a clean one.
- Some cells are wrong for every model tried: the knowledge file records about 56 cells wrong for both the cheaper and the stronger validator in the validator-only study. Cells that several models cannot read are where a shared mistake is most likely (our reading, not a measured split). When two readers fail the same way, no comparator can detect it.
- Ground truth can be wrong too. In Case A a typo in the ground truth was copied into a rule, which forced a wrong value and produced a LOW. The measurement and the system were both repeating the same mistake.

Consequence: confidence reduces risk, it does not remove it. Say "the route is automatic only when two readers agree" and never "HIGH values are correct".

## Disagreement is not error either

A LOW row is not an error until a reviewer or a ground-truth comparison says so. In the same study the cheaper validator produced 179 LOW cells in which the primary reader was right (false alarms) against 45 in which both were wrong and 30 in which the validator was right and the primary wrong. LOW was mostly noise, and the fix was in the second reader, not the first (Case W).

## What this means for how we talk

| Say | Do not say |
|---|---|
| "HIGH precision is 97.6 percent on these 2,611 rows" | "Our HIGH values are 97.6 percent accurate" without a population |
| "A LOW row goes to review" | "A LOW row is a wrong row" |
| "Escaped HIGH-wrong is 56 rows out of 2,611" | "The error rate is 2 percent" |
| "Primary accuracy did not change; the false alarms fell" | "Accuracy improved" |

## Key takeaways

1. Confidence is a routing signal produced by agreement between two readers: HIGH goes straight through, LOW goes to a person.
2. Cross the label with the truth to get four outcomes; two of them cost something (escaped HIGH-wrong, false alarm).
3. Stricter comparison means more LOW and fewer silent errors; looser means the opposite. The price of each side is a business decision.
4. Every number needs a field, a denominator with its count, and a named ground truth.
5. Agreement is not truth, and disagreement is not error. Measure both against ground truth before acting.

---

Related: [[1. Why Confidence Is a Business Question]] | [[3. How HIGH and LOW Are Decided]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[1. Why Confidence Is a Business Question]] | [[Home]] | Next: [[3. How HIGH and LOW Are Decided]]
