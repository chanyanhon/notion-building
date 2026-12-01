# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that a PM, a reviewer manager, a QA engineer, an auditor, an AI engineer or a director asks about confidence and review workload. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE" or "not verified", keep that wording: the answer depends on the state of the repository on 2026-11-27, and the business numbers are not in the repository. If a term here disagrees with `docs/guide/metrics-and-privacy.md`, `docs/guide/uat-confidence.md`, the comparator `app/pipeline/confidence/comparison.py` or `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/metrics.py`, those files win and the disagreement is a documentation bug. For formulas and denominators use [[Appendix D: Metric Dictionary]]; for gates and thresholds use [[Appendix E: Threshold and Gate Rules]]; for templates use [[Appendix A: Templates]]; for mistakes use [[Appendix G: Common Mistakes]].

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The signal and the two readers

| Term | Meaning |
|---|---|
| Agreement | The condition that makes a field HIGH: the two readings are equal as text under the exact, canonical or normalized tier (page 3). Agreement is not truth |
| Blank (null and empty) | A missing reading is converted to the empty string, so null and empty are the same reading. Both empty is agreement (HIGH); one empty is disagreement (LOW) |
| Comparator | The code that compares the two readings of one field and returns a label, a match type and a fuzzy score. The deployed one is `app/pipeline/confidence/comparison.py` in the service repository |
| Confidence | In this system a binary routing signal, HIGH or LOW, produced by agreement between two readers. It is not a probability and not the model's opinion of itself |
| Experiment-side scorer | The shorter comparator of the experiment package (`confidence/scorer.py`): exact, then canonical, then LOW. It has no normalized tier, no kana folding and no time-of-day rules, so its labels are not interchangeable with the service's |
| HIGH | The two readers agreed. The value goes straight through to the consumer |
| LOW | The two readers disagreed. The value is flagged for a person to check |
| Match type | The tier at which a pair matched, or did not: `exact`, `canonical`, `normalized`, `fuzzy` or `none`. HIGH comes from the first three; LOW from the last two |
| Primary reader (lane A) | The extraction that reads every field of the form. Its value is the one the consumer gets |
| Review image | For a LOW field, an annotated page image for the reviewer, produced when the profile enables it and storage is configured. If region detection fails, no image is produced rather than a guessed box |
| Second lane (lane B) | An optional segmented, high-resolution re-read of a few hard fields, with its own validator. Its comparison replaces the lane A comparison for those fields only |
| Validator | An independent second reading of the same document with the same form definition and the same post-processing rules as the primary. The validator model and its reasoning effort are configuration, not code |

### The four tiers of comparison

| Term | Meaning |
|---|---|
| Canonical | A symmetric comparison after unicode normalisation (NFKC), date separator normalisation, time-of-day padding, internal whitespace removal for a short fixed list of name fields, middle-dot unification for a fixed list of fields, and hiragana-to-katakana folding for reading (kana) fields (service comparator) |
| Exact | The two texts are identical |
| Fuzzy | A token-sort similarity of the normalised texts; threshold 85 in the service comparator. It only labels a LOW as a near miss; it never makes a value HIGH |
| NFKC | A unicode normal form that folds full-width and half-width characters into one form. A width-only difference disappears before comparison |
| Normalized | The most aggressive tier of the service comparator: lower case, no whitespace, a fixed list of punctuation removed. It is HIGH in the service and it can make two different numbers equal when only separators or the decimal point differ |

### Outcomes and metrics

| Term | Meaning |
|---|---|
| Caught error | LOW and the primary value is wrong. The review path worked. In the code: `count.low_wrong` |
| Confidence row | One field of one document that has a HIGH or LOW label and a ground-truth value. Documents without a unique ground-truth row do not produce confidence rows |
| Dilution | A bad field disappearing inside a form-wide rate. The rule against it: report LOW per form-field pair, with the count |
| Escaped HIGH-wrong | HIGH and the primary value is wrong: a silent error. Divided by all confidence rows in the repository's definition. In the code: `count.high_wrong` and `confidence.escaped_high_wrong` |
| False alarm | LOW and the primary value is right. A reviewer confirms what the system already had. In the code: `count.low_correct` |
| Form-field pair | One field of one form type. The unit of rates and of the review queue |
| HIGH coverage | HIGH rows over all confidence rows: the automation rate |
| HIGH-correct | HIGH and the primary value is right. Automation worked. In the code: `count.high_correct` |
| HIGH precision | Correct HIGH rows over HIGH rows. Can the straight-through path be trusted |
| Hallucinated non-null | A value invented where the ground truth is blank. Over blank ground-truth cells. A gate in the candidate-fix list is that it must not be higher |
| LOW error recall | Wrong LOW rows over all wrong rows. Of all errors, how many the review path caught |
| LOW false positive rate | Correct LOW rows over LOW rows: the false-alarm share of the review queue. It is not a rate over all correct cells |
| LOW rate (LOW coverage) | LOW rows over all confidence rows. The share that goes to review. Per form-field pair for a business statement |
| Missing prediction | A ground-truth value with an empty prediction, over the non-empty ground-truth cells |
| Review rows per caught error | LOW rows over wrong LOW rows. A derived ratio, not reported by the repository: how many rows a reviewer opens for every real error found |
| Tiny n | A rate computed on too few rows to say anything. With 12 marked documents one document is about 8 points. The demo flags 30 rows as a demo choice |
| Undefined rate | A rate on a zero denominator. The code returns `0.0` for most; read it as "not defined", never as a real zero |

### Truth and its limits

| Term | Meaning |
|---|---|
| Canonical accuracy | Fields equal to the ground truth under the evaluation policy, over evaluated fields. The decision metric for primary quality. Exact, normalized and fuzzy accuracy are diagnostics |
| Frozen version | A dataset version that is never edited. New cases go to a new version. Use the newest frozen version for a regression; an older pinned version needs a recorded decision |
| Ground truth | The reviewed answer against which correctness is computed. It can be wrong too, and it is never edited in a frozen version |
| Reviewed truth | A reading confirmed by the owner (for example from the image) that differs from the frozen ground truth. It is recorded as a decision (Case R); the frozen file is not edited |
| Shared bias | Both readers make the same mistake, so they agree and the value is HIGH and wrong. No comparator can detect it. The repository does not split the escaped HIGH-wrong cells into "both readers wrong" and "ground truth wrong" (unverified) |

### Change process

| Term | Meaning |
|---|---|
| A/A check | Running the same configuration twice and comparing the result with itself. It shows how much a metric moves when nothing changed |
| Baseline | The current configuration, run in the same session and under the same contract as the candidate, three times |
| Execution contract | Primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature and reasoning effort. Latency is comparable only under an identical contract |
| Gate | A rule a candidate must pass before it ships, relative to the worst baseline run, or an absolute default for a finished condition. Gates protect against regressions; they are not business thresholds |
| Negative result | A candidate that did not help, recorded with run identifiers so nobody repeats it |
| Noise band | The minimum to maximum of a metric over the baseline repeats. A change inside it is not evidence |
| Offline pairing | Pairing existing primary outputs with validator-only outputs and computing the labels, as a cheap screen before a full run |
| Per-document check | Reading the flips of every document, naming every field or document that got worse, before any pass is accepted |
| Staged repeats | Run 1 baseline and 1 candidate first; run the other two of each only after an audited improvement (3 + 3 in total) |
| Validator-only run | The production validator call on frozen documents, with no primary and no confidence step, to measure the validator against ground truth |
| Within noise | A violation or a difference smaller than the baseline spread. Not a pass and not a fail; the repository records no numeric noise threshold (unverified for other forms) |
| Worst baseline run | The lowest value for a higher-is-better metric and the highest for a lower-is-better metric, over the baseline repeats. The reference point of the candidate gates |

### Business and reporting terms

| Term | Meaning |
|---|---|
| Break-even cost of a wrong value | The cost at which two comparator settings or validators cost the same in total: extra review cost divided by wrong values avoided |
| Business threshold | A number only the business owner can decide (acceptable LOW rate, cost of a wrong value, minutes per row). The repository has none |
| Condition | One configuration run for the required number of repeats and summarised together. Its status is `eligible`, `provisional` or `blocked` |
| Criticality class | `business_critical`, `business_useful`, `conditional`, `metadata_or_constant` or `needs_bu_review`: how much a wrong value in the field matters. A decision, not a measurement |
| Engineering gate | A rule in the repository that guards against regressions (page 7, Appendix E) |
| ILLUSTRATIVE | Invented to show arithmetic. Not a measurement, not a target, not a repository fact |
| Review workload | Review rows times minutes per row, in hours; divided by productive hours it gives reviewers needed. The repository measures rows; the business supplies minutes |
| Reviewer class | The classification a reviewer gives to a cluster of LOW rows in the UAT workflow, for example `genuine_extraction_error` or `formatting_or_normalization` (page 6) |

## FAQ

### For PMs and BU liaisons

**1. What does HIGH mean in business terms?**
Two independent readings of the field agreed, so the value goes straight through without a person looking. It does not mean the value is right. Measured against ground truth on one validator comparison, about 98 percent of HIGH rows were right (Case W, HIGH precision 97.98 to 98.02 percent), so about 2 percent of HIGH rows were wrong. Say "the route is automatic only when two readers agree", never "HIGH values are correct".

**2. What does LOW mean for a reviewer?**
The two readings disagree, so a person should look. It is not a statement that the value is wrong: in the cheaper-validator baseline of Case W, 179 of about 254 LOW rows had a right primary value (false alarms), 45 had both readers wrong and 30 had a right validator and a wrong primary. What a reviewer is obliged to do with a LOW row (service level, turnaround) is a business process rule and is not defined in the repository.

**3. A user says "this value is correct, why is it LOW?" What do I answer?**
First read the two raw values and the match type. The usual reasons are: the second reader misread it (a false alarm, the most frequent class in Case W); a formatting difference that the comparator does not treat as equal; one reader left a blank that the other filled; or a configuration problem such as missing validator output. Page 6 has a diagnostic step for each cause. Do not loosen the comparator before you know which one it is.

**4. A user says "a width-only difference should be HIGH". Is that a defect?**
The comparator already applies unicode normalisation to both sides, so a width-only difference is HIGH by the canonical tier (Case S). If the field is LOW, the two readings differ by real characters after normalisation, for example a voiced versus a semi-voiced mark. The owner decided not to relax the comparison, because a looser comparator turns real disagreements into HIGH.

**5. A value was wrong and HIGH. How can that happen?**
The repository defines it as an escaped HIGH-wrong row. There are three ways, and the repository does not split them into counts. (1) Both readers read the same wrong value, so they agree: a shared mistake that no comparator can see. (2) The ground truth is wrong or disputed, so a correct value counts as wrong. (3) In the deployed service the readings agreed only after the normalized tier (case, listed punctuation, whitespace, separators), while correctness against ground truth uses the stricter canonical rules, so the pair is HIGH but not equal to the truth. A specific form of the third way: two numbers that differ only in where the separators or the decimal point sit become equal after normalisation. Report it as a case with the field name and counts, never with the values in the shared channel.

**6. Can we loosen the comparator to reduce the LOW rate?**
Yes, and it removes LOW rows of two kinds: false alarms and caught errors. The fewer rows go to review, the more silent errors pass. Measure the escaped HIGH-wrong rate next to the LOW rate, and price both (page 5). A LOW rate that falls because a reader improved is progress; one that falls because a rule was loosened needs the escaped rate next to it.

**7. What LOW rate should we promise BU?**
The repository has no target. The acceptable LOW rate depends on reviewer capacity and on the cost of a wrong value for each field, and only the business owner knows both. Use the capacity plan and the threshold decision record in [[Appendix A: Templates]], and show the measured rate per field with its counts.

### For reviewer managers

**8. How do I size the review queue and the team?**
Review rows per period = rows x LOW rate. Review hours = review rows x minutes per row / 60. Reviewers needed = review hours / productive hours per reviewer. The rows and the LOW rate come from the repository's measurements; minutes per row and productive hours come from you. Example, ILLUSTRATIVE and synthetic: 100,000 rows per month, a LOW rate of 8 percent and 1 minute per row give 133.3 hours, or 0.95 of a reviewer at 140 productive hours. Use the spreadsheet layout in [[Appendix A: Templates]].

**9. Which fields fill my queue?**
Rank form-field pairs by LOW count, then by LOW rate, and keep the sample size next to each rate. The UAT workflow does this for the confidence rows already persisted in UAT (capture a snapshot, then build the review queue), and keeps a separate view for metadata and constant fields. A form-wide percentage is the wrong tool: a field that is LOW on every document can hide inside it.

**10. Is a LOW row on a correct value a failure? And is a LOW on a wrong value good?**
A LOW on a wrong value is the system working: the review path caught an error. A LOW on a right value costs reviewer time, which is the price of the control; it is waste only to the extent that a better reader or a rule can remove it without removing caught errors. In Case W the false-alarm share of the queue fell from about 70 to about 10 percent (derived) while the caught errors did not fall, which is the improvement to look for. Judge a change by false alarms removed without escaped errors added.

**11. Do reviewers fix every wrong value they look at?**
Unknown. The repository does not record the share of wrong values that a reviewer corrects. The model of page 5 has a parameter q for it (1 in the simplest example, which real reviewers do not reach). Measure it on a sample of reviewed LOW rows if you want to use it.

**12. If we change the validator, will my queue shrink?**
In the one documented upgrade (Case W) the LOW rate fell from 9.73 to 3.45 percent on 2,611 rows per run, and the HIGH precision did not fall. That is one change on three forms; do not reuse the figure for another form. Ask for a run on your own form and read the false-alarm share, not only the LOW rate.

### For directors

**13. What does confidence cost and what does it save?**
It costs one extra reading per document (the validator call) and reviewer time for LOW rows. It saves silent errors: the wrong values that would otherwise reach the consumer unseen. The repository measures the rates; it does not know the minutes per reviewed row or the cost of a wrong value. Those come from the business owner. The model of page 5 turns them into a total, and the director summary template shows it on one page.

**14. How many wrong values reach the consumer without a person looking?**
Measure it as the escaped HIGH-wrong rate against reviewed truth: in Case W, 56 rows of 2,611 before and 50 to 51 after, so about 2 percent of output rows, or about 20 per 1,000 values. Two limits apply. It is measured on a reviewed sample, so it can be off for another form or period. And it only counts what the ground truth knows to be wrong; shared mistakes that the ground truth shares are not visible.

**15. Can we reach zero silent errors?**
No claim of that kind is supported. A confidence signal that comes from agreement cannot see an error both readers share, and LOW error recall stays at about three fifths in Case W (derived). Reducing the silent errors needs a better primary reader, a stricter comparison (more review), a corrected ground truth or a second independent signal; every one has a price.

**16. Why is accuracy not enough?**
Two systems with the same accuracy can have very different review workloads and very different numbers of silent errors. In Case W the primary accuracy did not change, yet the LOW rate fell by about 6 points. The two business costs, needless review and silent wrong values, are not visible in accuracy.

**17. Who decides the thresholds and the trade-offs?**
The business owner decides acceptable LOW and escaped rates, the cost of a wrong value, and which trade-off to accept when a gate fails. The AI engineer proposes, QA verifies, the owner approves in writing. Record it in the threshold decision record ([[Appendix A: Templates]]).

**18. Is the stronger validator worth its price?**
The repository shows the effect on LOW rate, HIGH precision, escaped errors and latency for one case. The price per call is one more input of the model; this package does not tabulate model prices. Combine the measured rates with the owner's minutes and costs in the capacity plan and let the break-even cost of a wrong value tell you which side wins.

### For QA and auditors

**19. Which denominator does a number use?**
Always ask. HIGH and LOW coverage: all confidence rows. HIGH precision: HIGH rows. Escaped HIGH-wrong: all confidence rows (over HIGH rows it is 1 minus precision). LOW error recall: all wrong rows. LOW false positive rate: LOW rows. UAT snapshot LOW percentage: HIGH plus LOW of one form-field pair. [[Appendix D: Metric Dictionary]] lists every denominator.

**20. Why can two reports of the same run show different confidence numbers?**
Common reasons: one quotes evaluated rows (documents with ground truth) and the other all rows; one uses a form-wide denominator and the other a form-field pair; one pools three repeats and the other quotes one; the labels come from different comparators (the deployed service or the experiment-side scorer); the ground-truth version differs. Name all five in the record.

**21. How many documents are enough?**
There is no repository rule. The facts you can use: with 12 marked documents one document moves a rate by about 8 points; five documents per form is directional; with about 2,600 rows one row is about 0.04 points. The repository has a Wilson interval for exact micro accuracy only, not for the confidence rates. For a rate on few rows, show the count and say "directional".

**22. Which controls exist over wrong values that skip review?**
Measurement against frozen ground truth (escaped HIGH-wrong, HIGH precision); gates against the worst baseline run, staged repeats and an A/A noise check; a per-document check naming every regression; a regression pass of earlier BU-reported cases; owner-accepted trade-offs recorded in writing; and UAT validation before production. None is a guarantee. The evidence of a run is not an approval: a smoke, one document or a local run is not DEV, UAT or production approval.

**23. Does a passing gate list mean the change is approved?**
No. The gates detect regressions relative to a baseline (or check fixed tool defaults). They contain no business tolerance. After a pass you still need the per-document check, latency and retry gates from the full arms, the BU-case regression pass, UAT validation and the owner's acceptance of the trade-offs.

**24. What does "within noise" mean and who sets the limit?**
A difference smaller than the spread of the baseline repeats (min to max over at least three runs). The repository documents example spreads but records no numeric noise threshold for LOW rate or escaped HIGH-wrong (unverified for other forms), so you measure the spread on your own form. A violation inside the spread is not proven either way: run an A/A check.

### For AI engineers

**25. Why did the LOW rate change when we changed nothing?**
Language-model runs are not deterministic, even at temperature zero. In the validator screening, 228 of 2,662 cells changed between repeats with the cheaper validator and 17 with the stronger one. Other reasons: a different set of documents, a changed deployed configuration (the deployed item overrides the bundled profile), a missing validator output, or a different comparator. Measure at least three baseline repeats in the same session before you call anything a change.

**26. Why does fuzzy matching never make a value HIGH?**
Because a one-character difference in the content is not agreement, however small (a difference only in case, whitespace or listed punctuation is ignored by the normalised tier). A fuzzy match at or above the threshold only marks the LOW as a near miss, so a reviewer or an engineer sees at a glance that it is one character, not a different value. A rule that makes values differ by one character shows up as fuzzy LOW (Case A).

**27. How do the service comparator and the experiment-side scorer differ?**
The service has four steps after the empty and identical checks: canonical (unicode normalisation, dates, time of day, name whitespace, middle dot, kana folding), then normalized (lower case, whitespace and listed punctuation removed), then fuzzy, then none. The experiment scorer has only exact and canonical, with no normalized tier, no kana folding and no time-of-day rules. The same pair can be HIGH in the service and LOW in the scorer (for example a difference of case only). Compare labels only from one comparator, and state which one produced them.

**28. Does the validator see the primary's answer?**
No. It is an independent second read of the same document with the same form definition (page 3). It runs the same post-processing rules as the primary, so both emit values in the same format. It runs in parallel with the extraction, so it adds little wall time when the two take similar time.

**29. How do I know which validator model is really in effect?**
Read the run log or confirm from a real job, and read the deployed feature configuration: the deployed item overrides the bundled profile. A parameter can be silently inactive: in Case W the reasoning effort was not sent for the new model family until the routing list in the service knew the family. Probe a tiny prompt and keep the configuration hash in the record.

**30. What happens when the validator returns nothing?**
Every non-empty primary value of that document becomes LOW, because one reading is empty and the other is not (Case Y). That is a data-quality finding, not a reading problem. Count missing validator output and gate it at zero (the condition summary does). For a whole-document profile with a reasoning-family validator, set the reasoning effort explicitly and prefer schema-constrained output.

### Honest limits

**31. Both readers can be wrong in the same way. How large is that risk?**
Unknown as a split, and not removable by this signal. The knowledge file records about 56 cells wrong for both the cheaper and the stronger validator in the validator-only study (one case, one field set): cells that several models cannot read are where a shared mistake is most likely (our reading, not a measured split). The paired analysis of the analysis layer reports the overlap of the two readers' errors (shared error Jaccard, both-wrong rate), which tells you how much room exists. Treat confidence as a reduction of risk, never as its removal.

**32. Can I trust a rate on a few rows?**
No. A field with 3 rows and 3 LOW is "100 percent", which is weak evidence. A rate on a handful of rows is a hint. Always print the count next to the rate, flag "tiny n", and ask for a larger sample before deciding.

**33. Can I compare confidence numbers from the service and from an experiment?**
Not directly. The two comparators differ (question 27), so the labels differ for the same pair. The project's reporting note says exact, canonical and normalized matches all count as agreement; the service code does, the experiment scorer and the ground-truth comparison keep the normalized match as a separate diagnostic. Until the two are reconciled, state which comparator made the labels.

**34. Is the ground truth always right?**
No. A typo in the ground truth was once copied into a rule and forced a wrong value (Case A). Frozen ground truth is never edited; a reading the owner confirms against the image is recorded as reviewed truth (Case R). Ground-truth problems produce false "wrong" rows and so distort escaped HIGH-wrong and LOW error recall.

**35. Are the numbers in this document targets?**
No. Repository numbers are results of documented runs, labelled by case, and the gate values are limits of tools. Every economics parameter (minutes per row, cost per reviewer hour, cost of a wrong value, volume, capacity) is ILLUSTRATIVE unless the business owner supplied it. Cost units in examples are invented.

## Key points

1. HIGH means two readers agreed; LOW means they disagreed. Neither is a statement of truth; both are checked against ground truth afterwards.
2. Every confidence number needs its field, its denominator with the count, and its ground truth. Say which comparator made the labels.
3. A correct LOW (on a wrong value) is the system working; a LOW on a right value is the price of the control, and a better reader removes it.
4. Escaped HIGH-wrong has three origins that the repository does not split: shared reader mistakes, wrong ground truth, and agreement that exists only in the service's normalized tier.
5. The repository measures rates; the business supplies minutes, costs and tolerances. Gates guard against regressions and are not those tolerances.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[3. How HIGH and LOW Are Decided]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Threshold and Gate Rules]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
