# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our pipeline to start. You need two readings of the same value, a rule for when they agree, a sample with a reviewed answer, and a spreadsheet. Seven rules, one table, one hour."

## Seven rules that need no tooling

1. **Read twice, independently.** A second reader (another model, another pass, a person) sees the same document. Agreement routes straight through; disagreement goes to a person.
2. **Write the agreement rule down, and make it symmetric.** Exact match, then a short list of formatting rules applied to both sides. Never treat a one-character difference as agreement. Fuzzy scores may annotate a near miss but never pass a value.
3. **Treat blank as a reading.** Both empty is agreement; one empty is review. Never fill a default.
4. **Count four outcomes on a reviewed sample:** agreed and right, agreed and wrong (silent error), disagreed and right (false alarm), disagreed and wrong (caught error). Everything else is arithmetic.
5. **Name the denominator in every sentence, and report per field.** A form-wide number hides a bad field; a rate on a handful of rows is a hint, not a result. Show the count next to the rate.
6. **Change one thing at a time, and measure the noise first.** Repeat the baseline at least three times, in the same session, and keep the min-to-max band. A change inside the band is not a result.
7. **Price it with the business owner's numbers.** Review volume = LOW rows times minutes per row. Expected silent errors = silent-error rows times cost per wrong value. The owner supplies the minutes and the cost; you supply the rows.

## The spreadsheet version of the review-workload model

### Sheet 1: rows (one line per field per document, from a reviewed sample)

| Column | Content | Formula or note |
|---|---|---|
| A | Form | text |
| B | Field | text |
| C | Document id | anonymous id, never a name |
| D | Reading 1 | text, kept in a restricted file |
| E | Reading 2 | text |
| F | Reviewed answer | text; blank if the field is really blank |
| G | Label | `=IF(TRIM(LOWER(D2))=TRIM(LOWER(E2)),"HIGH","LOW")` (start simple; add your formatting rules here) |
| H | Reading 1 correct? | `=IF(TRIM(LOWER(D2))=TRIM(LOWER(F2)),"Y","N")` |
| I | Outcome | `=IF(G2="HIGH",IF(H2="Y","HC","HW"),IF(H2="Y","LC","LW"))` |

HC is agreed and right, HW agreed and wrong (silent error), LC disagreed and right (false alarm), LW disagreed and wrong (caught error). Keep one more column for notes about why a LOW is LOW (page 6).

### Sheet 2: summary per form and field

Let `Form` and `Field` be the columns on Sheet 1 and `Out` the outcome column. For one field (put the names in cells):

| Cell | Quantity | Formula |
|---|---|---|
| N | Rows | `=COUNTIFS(Form,x,Field,y)` |
| HC, HW, LC, LW | Counts | `=COUNTIFS(Form,x,Field,y,Out,"HC")` and so on |
| H | HIGH rows | `=HC+HW` |
| L | LOW rows | `=LC+LW` |
| HIGH coverage | H / N | `=IF(N=0,"n/a",H/N)` |
| LOW rate | L / N | `=IF(N=0,"n/a",L/N)` |
| HIGH precision | HC / H | `=IF(H=0,"n/a",HC/H)` |
| Escaped HIGH-wrong | HW / N | `=IF(N=0,"n/a",HW/N)` |
| LOW error recall | LW / (HW + LW) | `=IF(HW+LW=0,"n/a",LW/(HW+LW))` |
| False-alarm share of the queue | LC / L | `=IF(L=0,"n/a",LC/L)` |
| Rows reviewed per caught error | L / LW | `=IF(LW=0,"n/a",L/LW)` |

Print "n/a" for an empty denominator. These are the definitions of page 4; a rate on a zero denominator is "not defined", not zero. Show N next to every rate.

### Sheet 3: workload and risk (all values below are ILLUSTRATIVE)

Leave the parameter cells empty until the business owner fills them. The example values are the synthetic ones of page 5, not repository facts.

| Cell | Meaning | ILLUSTRATIVE value | Formula |
|---|---|---|---|
| P1 | Rows per month | 100,000 | owner |
| P2 | Minutes per reviewed row | 1 | owner |
| P3 | Cost per reviewer hour | 30 units | owner |
| P4 | Cost per wrong value downstream | 10 units | owner, per field if possible |
| P5 | Productive hours per reviewer per month | 140 | owner |
| Q1 | LOW rate | from Sheet 2 | measured |
| Q2 | Escaped HIGH-wrong over all rows | from Sheet 2 | measured |
| R1 | Review hours | | `=P1*Q1*P2/60` |
| R2 | Reviewers needed | | `=R1/P5` |
| R3 | Review cost | | `=R1*P3` |
| R4 | Silent wrong values | | `=P1*Q2` |
| R5 | Downstream cost | | `=R4*P4` |
| R6 | Total | | `=R3+R5` |

Put a second column of Q values for the alternative you want to compare (a better reader, a stricter rule). The break-even cost of a wrong value is `=(R3_alt - R3_base)/(R4_base - R4_alt)`, valid only when the alternative has more review and fewer silent errors.

## One-hour start plan

| Minutes | Step | Result |
|---|---|---|
| 10 | Pick one form and the five fields people care about. Ask the business owner which are claim-critical | A short field list with an owner |
| 15 | Build a reviewed sample: 30 to 50 documents, the five fields, the reviewed answer from a person | A table with a truth column |
| 10 | Get the second reading (a second model call or a second reader) for the same sample | Two readings per cell |
| 10 | Fill Sheet 1 and Sheet 2; read the four counts per field | The first honest confidence table |
| 10 | Split the LOW rows by who was right; write one sentence per field | A first diagnosis (page 6) |
| 5 | Ask the owner for minutes per row and cost per wrong value; fill Sheet 3 | A priced trade-off and a decision to record |

With 30 to 50 documents, one document moves a field rate by 2 to 3 points: treat results as directional.

## What NOT to do first

| Do not start with | Why |
|---|---|
| A new threshold or a gate list | Gates are regression guards; the business threshold is the owner's decision |
| A fuzzy-match rule that auto-accepts near misses | It converts review work into silent errors |
| A model swap for the second reader | First split the LOW rows; the cause may be formatting, blanks or a missing region |
| A form-wide dashboard | It hides the field that is LOW on every document |
| A change to the comparator to lower the LOW rate | It also removes caught errors; measure escaped errors next to it |
| Many changes at once | You cannot attribute the result, and you cannot see noise |
| Real values in the shared sheet | Keep values in a restricted file; share counts and field names |

## What this approach is not

- It is not a guarantee of correctness. A value both readers get wrong in the same way is HIGH and wrong. Only a reviewed sample reveals it.
- It is not a calibrated probability. HIGH and LOW are a routing signal from agreement; HIGH precision is measured, not promised.
- It is not a replacement for a trusted ground truth. Without a reviewed sample you can measure the LOW rate and the workload, but not the silent errors.
- It is not our production system. The pipeline, gates and agents in this document solve our audited workflows; the numbers in the spreadsheet are illustrative until the business owner replaces them.
- It is a snapshot. The repository files win when this page disagrees with them.

## When this approach is overkill

| Situation | Do instead |
|---|---|
| A handful of documents a week and a person already reads everything | Skip the second reader; keep a simple error log |
| Low-stakes fields where a wrong value costs almost nothing | Sample a few documents each month and count errors |
| No reviewer capacity and no plan to add any | Fix the extraction first; routing to nobody gives nothing |
| A single reader with high, stable accuracy on a reviewed sample | Report accuracy per field and revisit when volume grows |
| A short prototype | Use Sheet 1 and the four counts only; skip the pricing |

The cost is real: a reviewed sample and a second reading are work, and the second reading costs money on every document. Pay it where a wrong value has a clear owner and a clear cost.

## Key takeaways

1. Two readings, a symmetric agreement rule and a reviewed sample are enough to start.
2. Count the four outcomes per field, and name the denominator.
3. Split LOW rows by who was right before changing anything; repeat the baseline to see the noise.
4. Price with the owner's minutes and cost; every number in the spreadsheet is illustrative until then.
5. Do not start with thresholds, fuzzy auto-accept or form-wide dashboards.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[5. From Metrics to Review Workload and Risk]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
