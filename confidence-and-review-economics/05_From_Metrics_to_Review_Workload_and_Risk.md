# 5. From Metrics to Review Workload and Risk

Navigation: Previous: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Home]] | Next: [[6. What Drives LOW: A Root-Cause Taxonomy]]

---

**Time:** 6 minutes.
**Say this:** "Two rates turn into two bills. The LOW rate times the minutes per row is a workload. The escaped-error rate times the cost of one wrong value is a risk. The repository measures the rates. It does not know the minutes or the cost; the business owner does. So every number on the economics slide is a placeholder until the owner replaces it."

> **All parameter values on this page are ILLUSTRATIVE and synthetic.** They are not repository facts, not targets, and not recommendations. The only repository numbers are the Case W counts in the last section, and the gate values in the gates section. Real parameters must come from the business owner.

## The model in one picture

```mermaid
flowchart LR
  subgraph Levers
    V[Validator quality]
    K[Comparator strictness]
    R[Rules, hints, regions]
  end
  V --> LR[LOW rate]
  K --> LR
  R --> LR
  V --> E[Escaped HIGH-wrong rate]
  K --> E
  LR --> W[Review volume and hours]
  E --> X[Expected wrong values downstream]
  W --> S[Review cost and queue size]
  X --> Z[Downstream cost and risk]
  S --> D[Owner decision]
  Z --> D
```

Levers on the left change the two rates. The rates, multiplied by volumes and by parameters that the business supplies, give a workload (hours, queue size) and a risk (wrong values, cost). The owner decides how to balance them.

## The formulas

Let N be the confidence rows per period (for example per month).

| Quantity | Formula | Needs from the business |
|---|---|---|
| Review rows | N x LOW rate | none (measured) |
| Review hours | review rows x m / 60, where m is minutes per reviewed row | m |
| Review cost | review hours x h, where h is the cost of a reviewer hour | h |
| Expected silent wrong values | N x escaped HIGH-wrong rate | none (measured) |
| Expected wrong values left after review | optional: N x (LOW-wrong rate) x (1 minus q), where q is the share of wrong values a reviewer fixes | q |
| Downstream cost | wrong values x c, where c is the cost of one wrong value reaching the consumer | c |
| Total | review cost + downstream cost | |
| Reviewers needed | review hours / productive hours per reviewer | productive hours |
| Break-even cost of a wrong value | (extra review cost) / (wrong values avoided) | |

Use "escaped HIGH-wrong over all rows", exactly as the repository defines it (page 4), so the multiplication by N is correct.

## ILLUSTRATIVE worked example

Parameters (synthetic): N = 100,000 rows per month; m = 1 minute per reviewed row; h = 30 cost units per hour (so one reviewed row costs 0.5 units); c = 10 cost units per wrong value; q = 1 (reviewers fix every wrong value they see; real reviewers do not); 140 productive hours per reviewer per month.

Two comparator settings, A (lenient) and B (strict), with invented rates:

| | A: lenient comparator | B: strict comparator | B minus A |
|---|---|---|---|
| LOW rate | 8 percent | 12 percent | +4 points |
| Escaped HIGH-wrong rate | 2.0 percent | 1.5 percent | -0.5 points |
| Review rows per month | 8,000 | 12,000 | +4,000 |
| Review hours per month | 133.3 | 200.0 | +66.7 |
| Reviewers needed | 0.95 | 1.43 | +0.48 |
| Review cost | 4,000 | 6,000 | +2,000 |
| Silent wrong values per month | 2,000 | 1,500 | -500 |
| Downstream cost | 20,000 | 15,000 | -5,000 |
| **Total cost** | **24,000** | **21,000** | **-3,000** |

Reading: with these parameters the strict setting saves 3,000 units, because avoiding 500 wrong values (5,000 units) is worth more than the 2,000 units of extra review. The break-even cost of a wrong value is 2,000 / 500 = 4 units. Below that, lenient wins; above it, strict wins.

Capacity can overrule money. If the team has one reviewer (140 hours), B needs 200 hours and is not feasible, whatever the total says. Then the choices are A, more reviewers, or a better reader (below).

A third option, C, improves the validator instead of moving the comparator (invented rates in the shape of a real validator upgrade): LOW rate 4 percent, escaped rate 1.9 percent. Review rows 4,000 (66.7 hours, 2,000 units); silent wrong values 1,900 (19,000 units); total 21,000. It matches B on cost with half of A's review hours. Moving the comparator moves you along the trade-off; improving a reader shifts the whole trade-off.

## Sensitivity (ILLUSTRATIVE): which parameter flips the decision

Cost of one wrong value c (minutes per row 1, other parameters as above):

| c (units) | Total A | Total B | Cheaper |
|---|---|---|---|
| 2 | 8,000 | 9,000 | A by 1,000 |
| 4 | 12,000 | 12,000 | tie (break-even) |
| 10 | 24,000 | 21,000 | B by 3,000 |
| 25 | 54,000 | 43,500 | B by 10,500 |

Minutes per reviewed row m (c = 10):

| m (minutes) | Total A | Total B | Cheaper |
|---|---|---|---|
| 0.5 | 22,000 | 18,000 | B by 4,000 |
| 1 | 24,000 | 21,000 | B by 3,000 |
| 2 | 28,000 | 27,000 | B by 1,000 |
| 2.5 | 30,000 | 30,000 | tie (break-even) |
| 4 | 36,000 | 39,000 | A by 3,000 |

The point of the tables is not the numbers; it is that the decision flips at a break-even value that anyone can compute, and that a disagreement between a reviewer manager and a director is usually a disagreement about c or m, not about the system.

## Two more lessons from the model

- **Not every reviewed row is waste.** Caught errors are the benefit of the review path. Waste is the false-alarm share (page 4). Cutting LOW by loosening the comparator removes caught errors too. Cutting LOW by improving a reader removes mostly false alarms.
- **Cost is per field, not per form.** A wrong value in a claim-critical field costs far more than a wrong value in a descriptive field. The UAT workflow classifies every form-field pair (business critical, business useful, conditional, metadata or constant, needs BU review) and records "field usefulness" and "confidence acceptability" as separate decisions. A single c for the whole form is a simplification; use a per-field c where the owner can give one.

## Case W through the model (repository counts; our arithmetic)

The reported change: LOW rate from 9.73 to 3.45 percent on 2,611 rows per run, false alarms 179 to 9 or 10, escaped HIGH-wrong 56 to 50 or 51, HIGH precision unchanged. The LOW rate fell by about 6.3 points, which is about 63 rows fewer to review per 1,000 rows. Multiply by your own m and h for hours and cost. The review rows per caught error went from about 3.4 to about 1.1 (page 4), so each hour of review found about three times more errors. The silent errors did not rise (and the arithmetic shows a few fewer). In the model's terms this is option C: the whole trade-off moved.

## Where the repository sets gates, and where the owner decides

The repository holds **gates**: rules a candidate change must pass before it ships. They protect against regressions. They are **not** business thresholds.

| Gate family | Where | What it says (verified list) | Scope |
|---|---|---|---|
| Candidate-fix gates | Metrics guide and the BU Bugfix agent, phase 2 | Compared with the worst baseline run: target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 latency at most +25 percent; retries at most 5 percent; no failed documents. Staged repeats: 1 baseline plus 1 candidate first, then 3 plus 3 | Relative to a baseline |
| Condition-summary gates | `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py` (defaults, each overridable by an option) | Three finished repeats; mean canonical accuracy at least 0.90 and each repeat at least 0.87; range at most 0.03; HIGH precision at least 0.96; escaped HIGH-wrong at most 0.04; LOW error recall at least 0.20; mean latency at most 8.68 s; zero retries; zero missing validator output; confidence coverage 1.0. Status: eligible, provisional or blocked | Absolute, per condition |
| Project gate block | `gates` in a project's `bugfix_profile.json` | Structure only here: the JP project points to the agent's phase 2; the PH eKYC project holds a hard-gate block, a review-not-blocking block, a target-field rule, a BU-regression rule and a stop rule (its status field records an owner approval for one dataset, while the metrics guide still calls it a proposed baseline: a documentation lag to fix) | Per project |

Two cautions. First, the condition-summary values are defaults in a tool; the repository does not record why those numbers were chosen (unverified), so confirm them before you cite them as targets. Second, none of these gates says "LOW rate must be below X". Whether a LOW rate is acceptable depends on reviewer capacity, which only the business knows.

A failed gate means "choose another lever, or the owner accepts the trade-off in writing". An inconclusive result means "measure more". A pass on one document or one run is not approval.

| Decision | Who decides | Evidence they need |
|---|---|---|
| Minutes per row, cost per reviewer hour, reviewer capacity | Reviewer manager and director | Time study or estimate |
| Cost of a wrong value, per field | Business owner, with the BU | Impact on claims, payments, compliance |
| Acceptable escaped HIGH-wrong and LOW rate, per field | Business owner | This page's model and the measured rates |
| Whether a candidate passes the gates | AI engineer proposes, QA verifies, owner approves a trade-off | Staged repeats, per-document check |
| Record of the decision | Whoever decides | Threshold decision record (Appendix A) |

## Key takeaways

1. Review hours = LOW rows x minutes per row; expected silent errors = escaped HIGH-wrong rows x cost per wrong value. The repository measures the rows; the business supplies the minutes and the cost.
2. Stricter comparison trades more review for fewer silent errors; there is a break-even cost of a wrong value that anyone can compute.
3. Improving a reader (the validator) shifts the whole trade-off; moving the comparator only slides along it (Case W is the first kind).
4. Gates in the repository protect against regressions and record staged-repeat discipline; they are not business thresholds, and the condition defaults have no recorded rationale.
5. Write every threshold choice as a decision record with an owner, parameters and a review date.

---

Related: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[7. Changing Confidence Safely]] | [[Appendix A: Templates]] | [[Appendix E: Threshold and Gate Rules]]

Navigation: Previous: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Home]] | Next: [[6. What Drives LOW: A Root-Cause Taxonomy]]
