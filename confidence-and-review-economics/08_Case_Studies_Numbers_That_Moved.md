# 8. Case Studies: Numbers That Moved

Navigation: Previous: [[7. Changing Confidence Safely]] | [[Home]] | Next: [[9. Live Demo: The Confidence Economics Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Seven stories where a number moved, or did not, and what was really behind it. The biggest move came from changing the second reader, not from touching the comparator. Two stories show a number that looked like a model problem and was a configuration or a region problem. One shows a number that should not be chased at all."

> No ticket labels, no job identifiers, no document values. Case letters are the series letters. Pick W and Y for the 30-minute path.

## Case W: the validator upgrade (the biggest number that moved)

**What the number said.** A form family had a LOW rate of 9.73 percent: about 254 of 2,611 confidence rows per run. Reviewers saw a queue that was mostly needless: in 179 of the LOW rows the primary value was right and the validator was wrong. Primary accuracy was 95.0 percent, the validator's 89.3 percent.

**What was really wrong.** The weak part was the second reader, not the comparator. In the knowledge file, about 65 to 69 percent of LOW cells were "primary right, validator wrong", and formatting rules could fix only about 10 of 573 disagreeing pairs in a separate production-like snapshot. The failures concentrated in handwriting and in institution, person and date fields.

**What we did.** Followed the three steps of page 7.

1. *Validator-only screening* of ten models on 71 frozen documents, about 2,662 cells per repeat, 3 repeats (two for the most expensive). One reference table:

| Reader | Accuracy against ground truth | Cells that change between repeats | Note |
|---|---|---|---|
| Stronger validator (`gpt-6.1-terra`) | 97.5 percent | 17 | Most accurate and most stable |
| Second strong validator (`gpt-6-sol`) | 96.5 percent | 43 | Stable, slower |
| A cheap model (`gpt-6-luna`) | 93.1 percent | 201 | Slow and unstable |
| Current cheaper validator (`gpt-5.4-mini`) | 89.0 percent | 228 | Least stable of the fast models |
| Primary (Gemini flash-lite family) | 94.8 percent | not measured here | Same cells |

2. *A configuration surprise.* The screening ran the new family at its default effort, because the routing list in the service did not include the family: the effort parameter was never sent. The fix was one entry in the routing list plus a unit test. With effort really set to low, the stronger validator stayed at about 97.5 percent and was faster.
3. *Full pipeline*, 63 documents (a request form 6, a medical certificate form 44, a treatment status form 13), 2,611 rows per run, one baseline run and three candidate runs, plus the BU-case pass:

| Metric | Cheaper validator | Stronger validator (3 runs) |
|---|---|---|
| LOW rate | 9.73 percent | 3.45 percent (identical in 3 runs) |
| HIGH coverage | 90.27 percent | 96.55 percent |
| HIGH precision | 97.62 percent | 97.98 to 98.02 percent |
| Escaped HIGH-wrong (rows) | 56 | 50 to 51 |
| LOW, primary right, validator wrong | 179 | 9 to 10 |
| LOW, both wrong | 45 | 13 to 16 |
| LOW, validator right, primary wrong | 30 | 65 to 67 |
| Validator time, mean | 18.0 s | 15.2 to 15.8 s |
| Failed documents, validator retries | 0, 0 | 0, 0 |
| BU-case pass | 1.0 | 1.0 |

All gates passed. The offline pairing had predicted a LOW rate of 3.7 percent.

**Limits we state plainly.** The recorded comparison has one baseline run against three candidate runs; two earlier baseline repeats are kept as reference (the plan was interleaved 3 + 3, and we could not verify from the notes that three baseline arms completed). Primary accuracy did not change. Escaped HIGH-wrong did not fall to zero: the wrong values that remain HIGH are agreed by both readers (or disputed by ground truth).

**Lessons.**
- Find who was wrong before you pick a lever; here it was the second reader.
- Improving a reader shifts the whole trade-off; loosening the comparator only slides along it (page 5).
- Screening is cheap and the pairing simulation is good, but the full arm owns the latency and retry gates.
- Prove that the parameter you set is sent.

## Case X: the width problem that a prompt could not fix

**What the number said.** On a treatment status report form, the baseline whole-page extraction scored 65.1 percent exact accuracy on 21 documents. The first confidence run on the same form had about 20 percent LOW (118 of 588 rows).

**What was really wrong.** The model normalised full-width parentheses and the ideographic space into their half-width forms, even when told to preserve them. The notes record that prompt wording did not suppress it. Other causes were in the same bucket: a constant document-type field, spacing in names, and a telephone dash.

**What we did.** Deterministic post-processing rules (pin the constant, restore the full-width characters for listed fields, name spacing, telephone dash). The same iteration also added about 20 field hints, and exact accuracy rose to 83.0 percent (+17.9 points).

**Honest reading.** The gain cannot be attributed to the width rule alone, because the rules and the hints were bundled. The confidence run was not repeated after the change; the notes call the earlier confidence figure stale. Our reading of page 3: the comparator applies NFKC to both sides, so a width-only difference between the two readers is already equal and does not create LOW. The width rule matters for exact accuracy and for the text the consumer receives. We did not find a documented measurement showing that HIGH coverage rose after the change.

**Lessons.**
- Name the metric (exact or canonical, accuracy or confidence) before you celebrate a gain.
- Deterministic normalisation beats prompting for width, spacing and constants.
- Do not bundle changes you want to attribute (page 7, rule 1).

## Case Y: the validator that returned nothing

**What the number said.** One form had real validator values; another form, with the same validator model, had an empty validator value for every field in the response that was checked. Primary values were fine. By the blank rules of page 3, every non-empty primary value would then be LOW.

**What was really wrong.** The second form sends about 97 fields in one call. The validator is a reasoning model; its hidden reasoning shares the output budget at the default effort. The output was truncated, the JSON failed to parse, and the schema-less helper swallowed the error and returned an empty result, so every validator value was empty. The segmented form asks a few fields per call and never hit the limit.

**What we did.** First fix: make truncation loud and raise the effort. That commit was reverted after comparing with the experiment harness, which always uses schema-constrained output. The structural fix was to build a real schema for the whole-document path. The knowledge file lists the final status as unverified; on 2026-11-27 the schema-less helper named in the note no longer exists in the service code (we did not trace when it was removed).

**Lessons.**
- A silent empty result looks like a reading problem. Track "missing validator output" as a data-quality count and gate it at zero.
- Set the reasoning effort explicitly for a whole-document profile with a reasoning-family validator, scaled to field count.
- A fix for a symptom (more budget) can be wrong; find why the two paths differ.

## Case Z: the region that fitted one layout

**What the number said.** On the treatment status form (two mutually exclusive layouts), predictions for one table were empty on the older layout. Region boxes had been calibrated on the newer layout (13 of 21 documents).

**What was really wrong.** The segmentation boundary fitted one layout and silently cut the other. The failure showed as empty predictions, not wrong ones, clustered on one layout.

**What we did.** Widened the bottom region boundary from 0.42 to 0.30 and re-measured. Exact accuracy went from 90.1 to 91.3 percent (+1.2 points).

**Where it touches confidence.** The validator reads the whole page, so a region miss in the extraction lane usually gives an empty primary against a non-empty validator, which is LOW: the confidence signal sees the problem, and the cell goes to review. The risk to watch is a miss that both readers share (for example a second lane and its validator that use the same crop); then both read empty, which agrees and is HIGH. This is our own reading of the design, not something the notes record for this case. For another form, the notes record that review-image regions are deliberately coarse, because tight per-field boxes fail across scans with positioning variation.

**Lessons.**
- Cross-tabulate empty against wrong, and against layout variant.
- Calibrate on one layout, test on all.
- An empty cell in both readers looks like agreement.

## Shorter cases

**Case R: frozen truth and reviewed truth disagree.** A second-lane crop read a handwritten character on one release document differently from the frozen ground truth. The owner's human evaluation agreed with the crop; the frozen ground truth was not edited. The document counts as an accepted regression and the decision was recorded. The same notes show a confidence twist: a second-lane value that is correct against truth can still be LOW when the secondary validator reads the handwriting differently (HIGH on the release documents fell from 5 to 6 of 6 to 2 to 3 of 6 until the validator settings changed). *Lesson:* record owner truth as a decision; confidence and accuracy are separate questions.

**Case S: the width-only ticket.** A report asked that a width-only mismatch should be HIGH. The comparator already applies NFKC to both sides, so width-only differences were `canonical` HIGH. The field was LOW because the two readings differed by real characters after NFKC. No change shipped. *Lesson:* read the match type before you touch a rule.

**Case J: the ring mark.** A hand-drawn ring mark read as null on the whole-page pass. Three prompt variants either left it unread, caused blank false positives with lower accuracy (84.6 to 85.8 against 86.7 to 87.1), or made four unrelated fields worse. A second-lane crop (config only) read the mark HIGH 3 of 3 on the BU image and on a sample (null 3 of 3 before), kept blanks null, accuracy 86.67 to 87.5, p95 +18 percent. Maximum HIGH-wrong was 16 against 15 and the owner accepted it. *Lesson:* for one sparse field, crop it; do not edit the whole-page prompt.

## Case index

| Case | One-line story | Pages |
|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | 1, 2, 3 |
| E | Not reproducible on the current build; nothing shipped; a documented negative result | 7 |
| F | Value right, consumer needs a list; shaped at the API boundary behind a config key | 7 |
| I | Intermittent validator-only suffix that local runs could not show; fixed through shared prompt rows | 7 |
| J | Hand-drawn ring mark read as null; a second-lane crop fixed it | 7, 8 |
| R | Frozen and reviewed truth disagree on one document; owner truth recorded, ground truth not edited | 6, 7, 8 |
| S | Width-only difference already equal after normalisation; the real cause was recognition | 1, 6, 8, 9 |
| W | Validator model upgrade lowered the LOW rate with gates passed | 1, 2, 4, 5, 6, 7, 8, 9 |
| X | Full-width versus half-width characters fixed by a deterministic rule, not by wording | 8, 9 |
| Y | Validator returned null for all fields: truncated reasoning output, a silent error | 3, 6, 8, 9 |
| Z | A region boundary tuned on one layout failed on another | 6, 8, 9 |

## One-line lessons

| Case | Lesson |
|---|---|
| W | Split LOW by who was right; improve the reader that was wrong, and prove the setting is in effect |
| X | Name the metric; do not bundle changes you want to attribute; normalise deterministically |
| Y | Silent empty output looks like a reading error; track and gate missing validator output |
| Z | A region fitted to one layout fails silently on the other; both readers empty means HIGH and wrong |
| R | Record owner truth as a decision and do not edit frozen truth |
| S | Read the match type before changing a rule |
| J | Crop a sparse field instead of editing the whole-page prompt |

## Key takeaways

1. The largest LOW reduction came from changing the weak reader, with HIGH precision and escaped HIGH-wrong not worse; the comparator was not the problem.
2. Two "model problems" were configuration and region problems; check what was actually sent and what the reader actually saw.
3. A silent empty output must be counted; "missing validator output" belongs in the gates.
4. Say which metric and which comparator produced a number, and do not attribute a gain to a bundle of changes.
5. Accepted regressions and owner truth are decisions with an owner and a record.

---

Related: [[4. The Four Outcomes and the Metrics That Describe Them]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Changing Confidence Safely]] | [[Home]] | Next: [[9. Live Demo: The Confidence Economics Demo Repo]]
