# 1. Why Confidence Is a Business Question

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]]

---

**Time:** 3 minutes.
**Say this:** "When we say 'accuracy is 95 percent' we have said almost nothing a manager can act on. The questions that cost money are different: how many values must a person look at, and how many wrong values reach the consumer without anyone looking. HIGH and LOW are the switch between those two costs."

## The situation in one picture

The service reads each document twice. A primary reader extracts the fields. An independent second reader, the validator, reads the same document again with the same form definition. For every field the service compares the two readings.

| Readers agree? | Label | What happens next |
|---|---|---|
| Yes | HIGH | The value goes straight through to the consumer |
| No | LOW | The value is flagged for a person to check (review image, review queue) |

That is the whole mechanism. Everything else in this presentation is about what that label means, how to measure it without fooling ourselves, and what it costs.

## Two costs, not one

A label can be right or wrong about the value it describes. That gives four outcomes (page 4 defines them in detail). Two of them cost money or trust:

| Outcome | Cost | Who feels it |
|---|---|---|
| HIGH and the value is wrong ("escaped HIGH-wrong") | A wrong value reaches the consumer with no human look | The consumer, the customer, the auditor |
| LOW and the primary value was right ("false alarm") | A reviewer spends time confirming what the system already had right | The review team, the SLA |

The other two outcomes are the good ones: HIGH and right (automation worked), LOW and wrong (the review path caught an error).

Accuracy alone cannot tell these costs apart. Two systems with the same accuracy can have very different review workloads and very different numbers of silent errors.

## Example 1: the number that did not move, and the workload that did (Case W)

A validator upgrade was tested end to end on 63 frozen documents from three forms (44, 6 and 13 documents), with 2,611 confidence rows per run (values from the project knowledge file; the earlier validator-only screening used 71 documents).

| Measure | Before (cheaper validator) | After (stronger validator, 3 runs) |
|---|---|---|
| Primary reader accuracy on those rows | 95.0 percent | 95.0 percent (unchanged by design) |
| LOW rate | 9.73 percent | 3.45 percent |
| LOW cells where the primary was right (false alarms) | 179 | 9 to 10 |
| HIGH precision | 97.62 percent | 97.98 to 98.02 percent |
| Escaped HIGH-wrong cells | 56 | 50 to 51 |

If you only quote accuracy, this change is a non-event: the primary reader did not change. If you quote workload and risk, the change removed about two thirds of the LOW rows (from 9.73 to 3.45 percent, a drop of about 6.3 points, or about 63 fewer cells to review per 1,000 rows) and did not increase the silent errors. Same accuracy, a very different business result.

## Example 2: a LOW that was not about width (Case S)

A business user reported that a name field was LOW although the two readings "only differed in character width". The investigation found that the comparator already normalises width, so width-only differences are HIGH. The field was LOW because the two readings still differed after normalisation (a recognition difference, for example a voiced versus semi-voiced kana mark). On that document 8 of 40 confidence rows were LOW. The owner decided not to relax the comparison, because a looser comparator would turn real disagreements into HIGH and risk escaped wrong values that the consumer cannot see. Lesson: before arguing about a LOW, read the two raw values and the match type.

## Example 3: a LOW produced by our own rule (Case A)

A form-title field was LOW in all 1,638 result files for one form. The cause was not the readers. A post-processing rule rewrote the primary value to a canonical string copied from a ground-truth file that contained a typo. The validator read the image correctly, so the two values differed by one character and fell to the fuzzy tier, which is LOW by design. Removing the rule moved that field from 0 of 44 HIGH to 44 of 44 HIGH in the test set. Lesson: a high LOW rate on one field can be a configuration or ground-truth defect, not a reading problem.

## Arguments that go wrong when only "accuracy" is quoted

| The argument | Why it misleads | What to ask instead |
|---|---|---|
| "The extraction is 95 percent accurate, so review should be small" | Review volume depends on disagreement between readers, not on accuracy alone | What is the LOW rate per form and field, and what is the false-alarm share? |
| "LOW means the value is wrong" | A LOW row is not an error until a reviewer or a ground-truth comparison says so | In how many LOW rows was the primary value right? |
| "HIGH means the value is right" | HIGH only means the two readers agreed | What fraction of HIGH rows is wrong, measured against ground truth? |
| "The form-wide LOW rate is 3 percent, we are fine" | A field with a 100 percent LOW rate can hide inside a large form | What is the LOW count and rate per form-field pair? |
| "The new validator improved things" | It may have moved cost from one side to the other | Did HIGH precision, escaped HIGH-wrong and latency stay within the gates? |
| "We should loosen the comparator to cut LOW" | Fewer LOW means more automation and also more silent errors | How many extra escaped HIGH-wrong values per 1,000 rows does it add? |

## What you will be able to do after this presentation

- Say in one sentence what HIGH and LOW mean, and what they do not mean.
- Read the four outcomes and the metrics that describe them, with the right denominator.
- Turn a LOW rate and an escaped-error rate into reviewer hours and expected wrong values, using parameters that the business owner supplies.
- Explain why a LOW row happens, with one diagnostic step per cause.
- Change the validator, comparator or a rule without guessing: one change, repeated runs, written gates.

## Key takeaways

1. HIGH and LOW are a routing decision: straight through, or look at it. They are not a statement of truth.
2. Confidence turns one quality number into two costs: needless review and silent wrong values.
3. The same accuracy can hide a large change in workload, as the validator upgrade (Case W) showed.
4. A LOW is a symptom. Read the two raw values, the match type and the ground truth before choosing a fix (Cases S and A).
5. Always ask for the form-field denominator and the count, not a form-wide percentage.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix B: Glossary and FAQ]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]]
