# 6. What Drives LOW: A Root-Cause Taxonomy

Navigation: Previous: [[5. From Metrics to Review Workload and Risk]] | [[Home]] | Next: [[7. Changing Confidence Safely]]

---

**Time:** 8 minutes.
**Say this:** "A high LOW rate is a symptom, not a diagnosis. Before anyone proposes a lever, we split the LOW rows by who was right: the primary reader, the validator, both, or neither. That split, read from three columns per cell, usually tells us which lever to pull, and which levers will do nothing."

> This page gives no frequencies. The share of each cause differs by form, by field and by validator, and the repository documents only a few measured splits. Where a count appears, it is labelled as one case.

## Counts first, then cells

Do these in order. Each step is cheap and each one removes whole families of causes.

1. **Count per form-field pair, not per form** (page 4). Rank pairs by LOW count and LOW rate, and keep the sample size next to the rate.
2. **Check data quality before quality.** Missing validator output, missing confidence rows, and a changed model or configuration are not reading problems.
3. **Split every LOW row by truth.** Read three columns per cell: primary value, validator value, ground truth (or reviewed truth). The split has four classes.

| Class | Primary vs truth | Validator vs truth | What it means |
|---|---|---|---|
| Validator misread | right | wrong | A false alarm. The extraction was fine; the second reader let it down |
| Caught error | wrong | right | The review path worked; the reviewer has the right candidate in front of them |
| Both wrong, different | wrong | wrong | Real difficulty, or a region the readers cannot see; LOW is justified |
| Both right, still LOW | right | right | The comparator does not treat the two spellings as equal: formatting, script or blank handling |

4. **Only then** look at the images and pick a lever. Values stay in the restricted review package; tracked notes keep counts and field names.

The fifth class is invisible here: **both wrong and equal** is HIGH, not LOW. It is the escaped HIGH-wrong of page 4, and no change to the LOW rate will find it. Look for it with ground truth, not with confidence.

## The taxonomy

| Cause | Symptom pattern | How to diagnose | Typical lever | Trap |
|---|---|---|---|---|
| **1. Validator misread (primary right)** | Many LOW rows where primary equals truth; concentrated in handwriting, long names, hospital or institution names | Three-column split; count the "right, wrong" class; run the validator alone against ground truth, with the same bundle and no primary | Validator model or reasoning effort (Case W) | Scoring a validator at an effort level the production call does not use |
| **2. Primary misread (validator right)** | LOW rows where the validator equals truth and the primary does not | Same split, "wrong, right" class; look for one field or one layout | Improve the primary: hint, second lane crop, model | Treating the LOW as a defect of confidence; it is the signal working |
| **3. Genuine ambiguity (both wrong)** | LOW on small, cramped or overwritten handwriting; same cells LOW in every repeat | "Wrong, wrong" class; view the image; check whether both readers fail the same way in every repeat | Second lane at higher resolution; accept the field as a review field | Spending iterations on prompts; wording changes swing results without a real gain |
| **4. Formatting and script differences** | Differences of spacing, punctuation, width, date notation, kana script; fuzzy match with a high score | "Right, right" class plus match type `fuzzy`; apply the canonical rules by hand to both values | Deterministic post-processing in both lanes; a comparator rule only when the business agrees the two spellings are equal | Width-only differences are already equal after NFKC (Case S); the experiment scorer and the service comparator differ (page 3) |
| **5. Blank and default handling** | LOW where one reader leaves a box empty and the other fills it; blank yes/no boxes | Compare empty-ness first: primary empty, validator non-empty, and the reverse; check truth is blank | Validator model or a prompt rule for blank fields; never infer a default | Ground truth never fills a blank box with a default, so a filled default is a false LOW |
| **6. Region or crop miss** | Empty predictions that cluster on one layout variant or one form edition | Cross-tabulate empty vs wrong by layout; read the run log for the region used | Widen region overlap; test boundaries on every variant (Case Z) | If both readers use the same crop, both read empty: HIGH and wrong, not LOW |
| **7. Missing or truncated validator output** | Every non-empty value of a document is LOW; the validator value is empty for all fields | Count documents with no validator output (a tracked data-quality count); read the run log for the finish reason | Set reasoning effort explicitly; use schema-constrained output (Case Y) | Reading it as "the extraction failed"; the primary values were fine |
| **8. Second-lane clash** | A field owned by the second lane is correct against truth but LOW | Check which validator reads the lane B value; compare the lane B value with its own validator, not with the lane A validator | Validator settings for the second lane; review the override list | Judging the field by accuracy only; accuracy and confidence are separate questions |
| **9. Hint or prompt side effects** | After a prompt edit, unrelated fields flip LOW or wrong | Compare flips against the spread of baseline repeats; list every field that moved | A second-lane crop for one sparse field; leave the whole-page prompt alone | A prompt edit regenerates the whole output; one pass is not evidence |
| **10. Configuration not in effect** | A change that "did nothing", or a model that differs from the one you think ran | Check the run log and the deployed configuration; probe the parameter on a tiny prompt | Wire the parameter; add a unit test for the routing | A zero difference is a result only after you prove the change was applied |
| **11. Ground-truth or label problem** | A "wrong" primary that looks right on the image; a pin rule copied from a wrong label | Image check against truth; ask the owner; never edit a frozen version | New dataset version; reviewed-truth decision (Case R) | Counting a caught error or false alarm against a wrong label |

Reading rules for the table:

- Causes 1 to 3 are about **who read well**. Causes 4 and 5 are about **how we compare**. Causes 6 to 8 are about **what the readers were given**. Causes 9 and 10 are **self-inflicted**. Cause 11 is about **truth**.
- One field can have several causes at once. Fix the cause that moves the most rows and measure again; do not stack changes (page 7).

## A diagnostic decision tree

```mermaid
flowchart TD
  S[LOW rows for one form-field pair, with counts] --> V{Validator output present for these documents?}
  V -->|no| Q7[Cause 7 or 10: data quality or configuration]
  V -->|yes| T{Truth available and trusted?}
  T -->|no| Q11[Cause 11: get reviewed truth, record the decision]
  T -->|yes| P{Primary equals truth?}
  P -->|yes| VV{Validator equals truth?}
  VV -->|no| B{One side blank?}
  B -->|yes| Q5[Cause 5: blank or default handling]
  B -->|no| Q1[Cause 1: validator misread or lane clash 8]
  VV -->|yes| Q4[Cause 4: compare after canonical rules, check match type]
  P -->|no| VW{Validator equals truth?}
  VW -->|yes| Q2[Cause 2: caught error, improve the primary]
  VW -->|no| E{Primary empty, clustered on a layout?}
  E -->|yes| Q6[Cause 6: region or crop]
  E -->|no| D{Differs only in format?}
  D -->|yes| Q4b[Cause 4: post-processing rule]
  D -->|no| Q3[Cause 3: real ambiguity, second lane or accept]
```

If the tree ends in cause 9 or 10, stop and re-check what changed in the last edit before using any other branch.

## One documented split (Case W, one baseline run)

On 2,611 confidence rows with the cheaper validator, about 254 rows were LOW (9.73 percent). The knowledge file splits them as follows; the sum is our arithmetic.

| Class | Rows | Share of LOW (derived) |
|---|---|---|
| Primary right, validator wrong (cause 1) | 179 | about 70 percent |
| Both wrong (cause 3) | 45 | about 18 percent |
| Validator right, primary wrong (cause 2) | 30 | about 12 percent |

In a separate snapshot of production-like LOW rows (573 in-scope pairs with both values) only about 10 could be fixed by formatting rules, so cause 4 was not the lever in that case. This is one case on one set of fields: do not reuse these shares for another form.

## How the reviewer classes map to the causes

The UAT workflow asks a reviewer to classify each LOW cluster (page 5 and the UAT confidence guide). The classes line up with the causes.

| Reviewer class | Causes |
|---|---|
| `genuine_extraction_error` | 2, 3, 6 |
| `validator_disagreement_extraction_acceptable` | 1, 5, 8 |
| `formatting_or_normalization` | 4 |
| `conditional_or_expected_blank` | 5 (and fields that apply to one layout only) |
| `useless_or_metadata_field` | none: a field decision, not a cause |
| `data_quality_or_deployment_issue` | 7, 10 |
| `undecided` | 11 until truth is settled |

## LOW is not always bad

| Situation | Why LOW is the right output |
|---|---|
| Primary wrong, validator right | The review path caught a real error; this is the benefit of the review queue |
| Both wrong and different | Nobody knows the value; a person should look |
| Handwriting that people also read differently | The system is honest about the ceiling; routing it to review is the control |
| A field that is blank on the form, read differently by the two readers | Review is cheap and removes a silent invention |

A reviewer's time is wasted only on the false-alarm share (cause 1 and parts of 4 and 5). Cutting LOW across the board by loosening the comparator also removes the caught errors (page 5). A LOW rate that falls because the validator improved is progress; a LOW rate that falls because a rule was loosened needs the escaped HIGH-wrong rate next to it.

## Key takeaways

1. Split LOW rows by who was right (primary, validator, both, neither) before choosing a lever; the split needs three columns per cell and counts per form-field pair.
2. Rule out data quality and configuration first: missing validator output, a parameter that was never sent, a region that missed a layout variant.
3. Validator misreads are fixed in the validator; formatting differences in post-processing; real ambiguity needs a better crop or a person.
4. Both-wrong-and-equal never shows as LOW; measure it with ground truth, not with confidence.
5. A correct LOW is the system working. Judge a change by false alarms removed without escaped errors added.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[7. Changing Confidence Safely]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[5. From Metrics to Review Workload and Risk]] | [[Home]] | Next: [[7. Changing Confidence Safely]]
