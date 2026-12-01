# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to size a review team, record a threshold, judge a confidence change, triage LOW rows, describe one field's confidence, lay out the workload spreadsheet or brief a director. Fill every `<placeholder>`. Never invent a value: a number that comes from the business is marked `[OWNER]`, a number that comes from a measured sample is marked `[MEASURED]`, a limit that comes from a repository gate is marked `[ENGINEERING GATE]`, and an invented example is marked `[ILLUSTRATIVE]`. A template filled with illustrative numbers is a demonstration, not a decision. The repository holds no business thresholds, no minutes per reviewed row and no cost of a wrong value. Never put document values, job ids, ticket ids, customer names, account ids, host names or secrets into a filled template; counts, field names and hashes are fine. Metric definitions are in [[Appendix D: Metric Dictionary]]; gates are in [[Appendix E: Threshold and Gate Rules]].

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[OWNER]` | A business decision or an estimate that only the business owner, reviewer manager or director can give | The named owner. Leave empty until given |
| `[MEASURED]` | A number computed from a reviewed sample or from a run, with its counts | QA or the AI engineer, with the denominator printed |
| `[ENGINEERING GATE]` | A limit written in the repository (gate list, tool default) | Copy it from [[Appendix E: Threshold and Gate Rules]]; do not edit it |
| `[ILLUSTRATIVE]` | An invented value that shows how a template is filled | Anyone, but never use it as a target |
| `<placeholder>` | Text to replace | The author |

Order of work: capacity plan (1), then the decision record (2), then the change verdict (3) whenever a change is proposed. The triage sheet (4) and the field card (5) feed the others. The workload spreadsheet (6) is the calculator behind (1). The director summary (7) is the output.

## 1. Review-capacity plan

Use it before you promise a review service level, and again after any change of validator, comparator or volume. It prices the two rates of page 5. All parameters in section 2 belong to the business.

```markdown
# Review-capacity plan: <form or form family>, <period, e.g. one month>

Prepared by: <name>      Date: <YYYY-MM-DD>      Version: <n>
Status: DRAFT until every [OWNER] cell in section 2 is filled and signed.
Scope: <which fields are in scope; the field list and its owner>
Sample used for the rates: <dataset version, number of documents, number of repeats, session date>
Comparator that produced the labels: <deployed service comparator | experiment-side scorer>
Validator: <model family and reasoning effort, or "unchanged">

## 1. Volume (from the business)

| Id | Quantity | Value | Kind |
|---|---|---|---|
| P1 | Documents per period | <n> | [OWNER] |
| P1b | Fields per document in scope | <n> | [MEASURED] from the form definition |
| P1c | Rows per period, N = P1 x P1b | <n> | calculation |

## 2. Parameters (do not fill with guesses)

| Id | Quantity | Value | Kind | Decided by, date |
|---|---|---|---|---|
| P2 | Minutes per reviewed row (m) | <x> | [OWNER] | <name, date> |
| P3 | Cost per reviewer hour (h) | <x> | [OWNER] | <name, date> |
| P4 | Cost of one wrong value reaching the consumer (c), per field if possible | <x> | [OWNER] | <name, date> |
| P5 | Productive hours per reviewer per period | <x> | [OWNER] | <name, date> |
| P6 | Share of wrong values a reviewer fixes (q), 0 to 1 | <x> | [OWNER] | <name, date> |
| P7 | Working days per period | <x> | [OWNER] | <name, date> |
| P8 | Reviewers available | <x> | [OWNER] | <name, date> |

## 3. Measured rates (one column per scenario)

| Id | Quantity | Baseline | Alternative 1 | Alternative 2 | Denominator |
|---|---|---|---|---|---|
| Q1 | LOW rate | <x> | <x> | <x> | all confidence rows |
| Q2 | Escaped HIGH-wrong rate | <x> | <x> | <x> | all confidence rows |
| Q3 | LOW-wrong rate (wrong rows that were LOW) | <x> | <x> | <x> | all confidence rows |
| Q4 | Confidence rows behind the rates | <n> | <n> | <n> | count |
| Q5 | Repeats behind the rates | <n> | <n> | <n> | count |

## 4. Formulas

| Id | Result | Formula |
|---|---|---|
| R1 | Review rows per period | N x Q1 |
| R2 | Review hours per period | R1 x P2 / 60 |
| R3 | Reviewers needed | R2 / P5 |
| R4 | Review queue per working day (rows) | R1 / P7 |
| R5 | Review cost | R2 x P3 |
| R6 | Silent wrong values per period | N x Q2 |
| R7 | Wrong values left after review (optional, when q is below 1) | N x Q3 x (1 - P6) |
| R8 | Downstream cost | (R6 + R7) x P4 |
| R9 | Total cost | R5 + R8 |
| R10 | Headroom in hours | P8 x P5 - R2 (negative means the plan is not feasible) |
| R11 | Break-even cost of a wrong value between two scenarios | (R5 of the alternative - R5 of the baseline) / ((R6 + R7) of the baseline - (R6 + R7) of the alternative); leave R7 out when q is 1 |
| R12 | Rows reviewed per caught error | LOW rows / LOW-wrong rows |

Note: the page 5 totals use R6 only (q = 1 and no leftover). Use R7 when reviewers do not fix everything.
R11 is valid only when the alternative has more review and fewer wrong values. If it has less of both, compare the totals directly.

## 5. Result (fill after sections 2 and 3 are complete)

| Quantity | Baseline | Alternative 1 | Alternative 2 |
|---|---|---|---|
| Review rows per period (R1) | | | |
| Review hours (R2) | | | |
| Reviewers needed (R3) vs available (P8) | | | |
| Queue per working day (R4) | | | |
| Silent wrong values (R6) | | | |
| Total cost (R9) | | | |
| Feasible with available capacity? (R10 at least 0) | | | |

## 6. Sensitivity (the two parameters that most often flip a decision)

| c (P4) | Total, baseline | Total, alternative | Cheaper |
|---|---|---|---|
| <low value> | | | |
| <break-even> | | | tie |
| <high value> | | | |

| m (P2) | Total, baseline | Total, alternative | Cheaper |
|---|---|---|---|
| <low value> | | | |
| <break-even> | | | tie |
| <high value> | | | |

## 7. Decision

Chosen scenario: <name>        Accepted by: <owner name>      Date: <YYYY-MM-DD>
Reason in one sentence: <...>
Open items: <what is not yet decided; who answers; by when>
Review date: <YYYY-MM-DD, or "after the next validator or comparator change">
Link to the threshold decision record: <id>
```

Rules of use: print N and the row counts next to every rate; per-field c where the owner can give one, otherwise state that one c covers the form; capacity can overrule money (R10 negative means the plan is not feasible, whatever the total says).

## 2. Threshold decision record

Use it whenever a number that the repository does not own is chosen: a LOW-rate limit, an escaped HIGH-wrong limit, a review service level, a cost, a trade-off after a failed gate. One record per decision. The record states which numbers are business decisions and which are measurements or engineering gates, so nobody later quotes a measurement as a decision or a gate as a target.

```markdown
# Threshold decision record <id>: <short title>

Date: <YYYY-MM-DD>        Review date: <YYYY-MM-DD or trigger>        Status: <proposed | accepted | superseded by <id>>
Scope: <form(s), field(s), environment, period>
Decision owner: <role and name>        Proposed by: <name>        Verified by (QA): <name>

## 1. The decision in one sentence
<e.g. "For field <name> on form <name>, a LOW rate of at most <x> and an escaped HIGH-wrong rate of at most <y> are acceptable until <date or trigger>.">

## 2. Numbers in this record

| Number | Value | Kind | Source | Decided by |
|---|---|---|---|---|
| Acceptable LOW rate for <field> | <x> | [OWNER] | owner decision | <name> |
| Acceptable escaped HIGH-wrong for <field> | <x> | [OWNER] | owner decision | <name> |
| Cost of one wrong value for <field> | <x> | [OWNER] | owner estimate | <name> |
| Minutes per reviewed row | <x> | [OWNER] | time study or estimate | <name> |
| Reviewer capacity (hours per period) | <x> | [OWNER] | staffing plan | <name> |
| Measured LOW rate with counts | <x> (<LOW rows> of <rows>) | [MEASURED] | run <id>, dataset <version> | <name> |
| Measured escaped HIGH-wrong with counts | <x> (<HIGH-wrong rows> of <rows>) | [MEASURED] | run <id> | <name> |
| Measured LOW error recall | <x> (<LOW-wrong> of <wrong>) | [MEASURED] | run <id> | <name> |
| Gate that applies to the change | <gate wording, copied> | [ENGINEERING GATE] | Appendix E | not editable here |

## 3. Parameters of the measurement
- Dataset version and document count: <...>
- Ground truth: <frozen version, or reviewed truth with the decision that approved it>
- Comparator that produced the labels: <deployed service comparator | experiment-side scorer>
- Validator: <model family, reasoning effort, configuration hash if known>
- Repeats: <n baseline and n candidate>; noise band of the baseline: <min to max for each metric used>
- Population of each rate: <evaluated rows | all rows>; per form-field pair: <yes | no>

## 4. Options considered

| Option | LOW rate | Escaped HIGH-wrong | Review hours | Total cost | Why not chosen |
|---|---|---|---|---|---|
| <option A> | | | | | |
| <option B> | | | | | |

## 5. Rationale
<Why this option. State what it costs (more review, more silent errors, latency) and what it gains. Say which numbers the owner supplied and which are measured. Say what is not known.>

## 6. Trade-off accepted (fill when a gate failed)
- Gate that failed: <wording>        Size of the violation: <x points>        Baseline spread: <x points>
- What was gained: <...>
- Named regressions (fields or documents that got worse): <list, counts only>
- Accepted by: <owner name, date>

## 7. Conditions that reopen this record
- A change of validator, comparator, normalisation rule or form version
- Volume change of more than <x percent> [OWNER]
- A reviewer capacity change
- The review date above

## 8. Sign-off
Decision owner: <name, date>        Reviewer manager: <name, date>        QA: <name, date>
Revision history: <date, change, who>
```

## 3. Confidence change verdict

Use it for every confidence change: a validator swap, a comparator or normalisation rule, a hint, a second-lane crop. It records the plan before the runs, the results with their counts, the gates with their verdicts, and every regression by name. The verdict sheet is what an auditor reads.

```markdown
# Confidence change verdict: <short title>

Date: <YYYY-MM-DD>      Author: <name>      Reviewer: <name>      Status: <planned | first pass | final>
Related decision record: <id>

## 1. Plan (write this before the runs)
- Hypothesis (one, falsifiable): <e.g. "The LOW rows of field <name> are validator misreads; a stronger validator reduces false alarms without raising escaped HIGH-wrong.">
- Lever (one) and category: <post-processing | hint or prompt | segmentation or region | schema or routing | validator or profile | deployment or data quality>
- Expected effect and size: <...>
- Target: <form, field(s), metric>        Guard fields: <list>
- Dataset version and document count: <...>        Ground truth: <frozen version / reviewed truth>
- Repeats: first pass <1 + 1>, then <3 + 3> after an audited improvement
- Execution contract (for latency): <primary and validator parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort>
- Comparator that produces the labels: <deployed service comparator | experiment-side scorer>
- Proof that the change is in effect: <run log line, configuration hash, probe on a tiny prompt>
- Gate list fixed before the runs: <copy the wording from Appendix E; no edits after results>

## 2. Results (counts next to every rate)

| Metric | Baseline repeats (min to max) | Candidate (pooled) | Denominator and counts |
|---|---|---|---|
| LOW rate | | | <LOW rows> of <rows> |
| HIGH coverage | | | |
| HIGH precision | | | <correct HIGH> of <HIGH rows> |
| Escaped HIGH-wrong (all rows) | | | <HIGH-wrong> of <rows> |
| LOW error recall | | | <LOW-wrong> of <wrong rows> |
| LOW false positive rate (false-alarm share of the queue) | | | <LOW-correct> of <LOW rows> |
| Rows reviewed per caught error (derived) | | | <LOW rows> / <LOW-wrong> |
| Primary canonical accuracy | | | |
| Validator canonical accuracy | | | |
| Missing validator output | | | count |
| Latency mean and p95 | | | contract comparable? <yes | no> |
| Retries | | | |
| Failed documents | | | |

Split of the LOW rows (page 6): primary right and validator wrong <n>; both wrong <n>; validator right and primary wrong <n>; both right but still LOW <n>.

## 3. Gates (against the worst baseline run)

| Gate | Statement | Value vs reference | Violation vs baseline spread | Verdict |
|---|---|---|---|---|
| Target | Target recall not lost | | | |
| Blank false positives | Not higher | | | |
| Accuracy | Not lower | | | |
| HIGH precision | Not lower | | | |
| HIGH coverage | Drop at most 2 points | | | |
| Overall delta | At least -0.2 points | | | |
| Escaped HIGH-wrong | Not higher | | | |
| Collateral | Regressions within baseline noise | | | |
| Latency | p95 at most +25 percent | | | |
| Retries | Retry rate at most 5 percent | | | |
| Failed documents | None | | | |

Verdict words: pass | fail | within noise (not proven) | inconclusive | not comparable.

## 4. Named regressions (every field or document that got worse)

| Field or document id | Metric | Baseline | Candidate | Expected? | Accepted by |
|---|---|---|---|---|---|
| <field> | <metric> | | | <yes | no> | <owner or "not accepted"> |

Earlier BU cases (regression pass): <n of n unchanged or better>; any promoted case that got worse on a confirmed field: <list>.

## 5. Overall verdict
<PASS (candidate only) | FAIL | INCONCLUSIVE | NEGATIVE RESULT>
Next step: <per-document check | extra repeats | next lever | owner decision | stop>
Statement of limits: <one baseline run against three candidate runs? one session? sample size? documents with no ground truth?>
This is not an approval: <what is still needed: per-document check, UAT validation, owner acceptance of trade-offs>

## 6. Records
Run identifiers (baseline and candidate): <ids, never values>
Where the evidence is stored: <local case evidence folder>
```

## 4. LOW triage sheet

Use it to turn a LOW rate into a diagnosis. One row per form-field pair, ranked by LOW count. Counts, field names and cause numbers only; values stay in the restricted review package.

```markdown
# LOW triage sheet: <form or form family>, snapshot or run <id>, <date>

Source: <UAT snapshot label | experiment run id>      Ground truth available: <yes (version) | no>
Population: <evaluated rows | all rows>      Comparator: <deployed service | experiment-side scorer>
Data quality first (tick before reading any row):
- [ ] Missing validator output counted: <n documents>
- [ ] Rows with no confidence label counted: <n>
- [ ] Deployed model and effort confirmed from a real job or run log: <model, effort>
- [ ] Documents with no ground truth counted: <n>

| Rank | Form | Field | Rows | LOW rows | LOW rate | Mostly fuzzy or none? | Primary right, validator wrong | Both wrong | Validator right, primary wrong | Both right, still LOW | Cause number (page 6) | Reviewer class | First lever | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | | | | | | |
| 2 | | | | | | | | | | | | | | | |
| 3 | | | | | | | | | | | | | | | |

Notes:
- Rate with fewer than <n> rows: mark "tiny n" and do not rank on it. (<n> is chosen by QA; the demo uses 30 as a demo choice.)
- Without ground truth the four class columns stay empty and the reviewer class column is the first source of truth. A LOW row is not an error until a reviewer or a ground-truth comparison says so.

## Diagnosis per row (one block per form-field pair that is acted on)

Pair: <form, field>      Rows: <n>      LOW: <n>      Class split: <a / b / c / d>
1. Data quality ruled out? <missing validator output | missing labels | model or effort changed | no>
2. Which class dominates? <primary right and validator wrong | validator right and primary wrong | both wrong | both right but LOW>
3. Blank handling: primary empty and validator filled <n>; primary filled and validator empty <n>; truth blank <n>
4. Match type mix: exact <n>, canonical <n>, normalized <n>, fuzzy <n>, none <n> (fuzzy-heavy means a near miss: format or one character)
5. Clustered on one layout, edition or scan variant? <yes: which | no>
6. Cause number (1 to 11 of page 6): <n>        Evidence: <counts, image check done by <name>>
7. Lever (one): <deterministic rule | hint | second lane crop or region | validator or effort | schema or routing | data-quality fix | field decision | none>
8. Expected effect on false alarms: <n rows>        Expected effect on caught errors: <must not fall unexplained>
9. Needs a business decision? <field usefulness | confidence acceptability | frozen versus reviewed truth | none>
```

Reviewer classes (from the UAT workflow): `genuine_extraction_error`, `validator_disagreement_extraction_acceptable`, `formatting_or_normalization`, `conditional_or_expected_blank`, `useless_or_metadata_field`, `data_quality_or_deployment_issue`, `undecided`. The mapping to the eleven causes is on page 6.

## 5. Per-field confidence card

Use it as the one-page answer to "how does confidence behave on field F of form X". One card per field that matters to the business. Counts always shown.

```markdown
# Confidence card: <form> / <field>

Owner of the field: <business owner>      Criticality class: <business_critical | business_useful | conditional | metadata_or_constant | needs_bu_review>
Card date: <YYYY-MM-DD>      Next review: <date or trigger>
Consumed by: <downstream system or team, no URLs>
Where the field appears: <layouts, editions, conditional on which option>

## Measured (name the sample and the comparator)
Sample: <dataset version, documents, repeats>      Ground truth: <frozen version | reviewed truth>
Comparator: <deployed service comparator | experiment-side scorer>      Validator: <model family, effort>

| Metric | Value | Counts |
|---|---|---|
| Rows | | |
| HIGH coverage | | <HIGH> of <rows> |
| LOW rate | | <LOW> of <rows> |
| HIGH precision | | <correct HIGH> of <HIGH> |
| Escaped HIGH-wrong (all rows) | | <HIGH-wrong> of <rows> |
| LOW error recall | | <LOW-wrong> of <wrong> |
| False-alarm share of LOW | | <LOW-correct> of <LOW> |
| Primary canonical accuracy | | |
| Validator canonical accuracy | | |
| Empty in ground truth | | <n> of <rows> |
| Primary empty but truth has a value (missed) | | <n> |
| Primary filled where truth is blank (invented) | | <n> |
| Tiny n? | <yes | no> | rows < <QA limit> |

## Behaviour of this field
- Comparator notes: <for example a name field with internal whitespace, a date, a kana reading, a numeric amount, a checkbox>
- Known failure modes (cause numbers from page 6): <...>
- Blank rule: <truth leaves blank boxes blank; do not infer a default>
- Second lane: <yes or no; which validator reads it; override list membership>
- Known risk of escaped HIGH-wrong: <both readers agree on a wrong form of the value? format difference that only the normalised tier removes? numbers where only the separator differs?>
- Review image for LOW: <available | not available; why>

## Business parameters [OWNER]
- Acceptable LOW rate: <x or "not decided">
- Acceptable escaped HIGH-wrong: <x or "not decided">
- Cost of one wrong value: <x or "not decided">
- Minutes per reviewed row for this field type: <x or "not decided">
- Decision record: <id>

## History

| Date | Change | LOW rate before and after | Escaped HIGH-wrong before and after | Verdict record |
|---|---|---|---|---|
```

## 6. Spreadsheet column layout for the workload model

A spreadsheet is enough to start (page 10). This layout extends it into five sheets. Keep values in a restricted file; share the Summary, Workload and Noise sheets, which hold counts only. Ranges below are written for a spreadsheet that allows whole-column references; replace them with fixed ranges if yours does not.

### Sheet `Params` (all `[OWNER]` cells empty until given)

| Cell | Name | Meaning | Kind |
|---|---|---|---|
| B2 | rows_per_period | N, confidence rows per period | [OWNER] volume times fields in scope |
| B3 | minutes_per_row | m | [OWNER] |
| B4 | cost_per_hour | h | [OWNER] |
| B5 | cost_per_wrong | c (or one per field in the Summary sheet) | [OWNER] |
| B6 | productive_hours | Per reviewer per period | [OWNER] |
| B7 | share_fixed | q, 0 to 1 | [OWNER] |
| B8 | working_days | Per period | [OWNER] |
| B9 | reviewers_available | | [OWNER] |
| B10 | tiny_n_limit | Rows below which a rate is "tiny n" | QA decides (the demo uses 30 as a demo choice) |

### Sheet `Rows` (one line per field per document, from a reviewed sample; restricted)

| Column | Name | Content | Formula or note |
|---|---|---|---|
| A | Form | Text | |
| B | Field | Text | |
| C | Doc | Anonymous id, never a name | |
| D | Primary | Primary reading | Kept in the restricted file |
| E | Validator | Second reading | |
| F | Reviewed | Reviewed or frozen answer; blank if truly blank | |
| G | Label | HIGH or LOW | Start with `=IF(TRIM(D2)=TRIM(E2),"HIGH","LOW")` and add your symmetric formatting rules; both empty is HIGH |
| H | Match type | exact, canonical, normalized, fuzzy, none | Optional; from the run if available |
| I | Primary correct | Y or N | `=IF(TRIM(D2)=TRIM(F2),"Y","N")`, then the same formatting rules as the label |
| J | Outcome | HC, HW, LC, LW | `=IF(G2="HIGH",IF(I2="Y","HC","HW"),IF(I2="Y","LC","LW"))` |
| K | Variant | Layout or edition | Needed for cause 6 (region miss) |
| L | Cause | Cause number 1 to 11 (LOW rows) | From the triage sheet |
| M | Note | Why | No values |

HC = HIGH and right, HW = HIGH and wrong (escaped), LC = LOW and right (false alarm), LW = LOW and wrong (caught).

### Sheet `Summary` (one line per form-field pair; shareable, counts only)

| Column | Name | Formula (row 2) |
|---|---|---|
| A | Form | typed or pulled from Rows |
| B | Field | typed or pulled from Rows |
| C | N | `=COUNTIFS(Rows!$A:$A,$A2,Rows!$B:$B,$B2)` |
| D | HC | `=COUNTIFS(Rows!$A:$A,$A2,Rows!$B:$B,$B2,Rows!$J:$J,"HC")` |
| E | HW | same with `"HW"` |
| F | LC | same with `"LC"` |
| G | LW | same with `"LW"` |
| H | HIGH rows | `=D2+E2` |
| I | LOW rows | `=F2+G2` |
| J | HIGH coverage | `=IF(C2=0,"n/a",H2/C2)` |
| K | LOW rate | `=IF(C2=0,"n/a",I2/C2)` |
| L | HIGH precision | `=IF(H2=0,"n/a",D2/H2)` |
| M | Escaped HIGH-wrong (all rows) | `=IF(C2=0,"n/a",E2/C2)` |
| N | LOW error recall | `=IF(E2+G2=0,"n/a",G2/(E2+G2))` |
| O | False-alarm share of LOW | `=IF(I2=0,"n/a",F2/I2)` |
| P | Rows reviewed per caught error (derived) | `=IF(G2=0,"n/a",I2/G2)` |
| Q | Primary accuracy | `=IF(C2=0,"n/a",(D2+F2)/C2)` |
| R | Tiny n | `=IF(C2<Params!$B$10,"tiny n","")` |
| S | Cost of a wrong value (field) [OWNER] | typed, or `=Params!$B$5` |

Print "n/a" for an empty denominator: a rate on a zero denominator is "not defined", not zero. Add a total line that sums the counts (`=SUM(...)`) and recomputes the rates from the sums, never from an average of rates. Check: D + E + F + G equals N on every line.

### Sheet `Workload` (one column per scenario; the calculator behind template 1)

| Row | Quantity | Formula, scenario in column B (copy right for more scenarios) |
|---|---|---|
| 2 | LOW rate | from Summary total, or typed for a scenario |
| 3 | Escaped HIGH-wrong (all rows) | from Summary total, or typed |
| 4 | LOW-wrong rate | `=Summary!<LW total>/Summary!<N total>` |
| 5 | Review rows per period | `=Params!$B$2*B2` |
| 6 | Review hours | `=B5*Params!$B$3/60` |
| 7 | Reviewers needed | `=B6/Params!$B$6` |
| 8 | Queue per working day | `=B5/Params!$B$8` |
| 9 | Review cost | `=B6*Params!$B$4` |
| 10 | Silent wrong values | `=Params!$B$2*B3` |
| 11 | Wrong values left after review | `=Params!$B$2*B4*(1-Params!$B$7)` |
| 12 | Downstream cost | `=(B10+B11)*Params!$B$5` |
| 13 | Total cost | `=B9+B12` |
| 14 | Headroom hours | `=Params!$B$9*Params!$B$6-B6` |
| 15 | Feasible | `=IF(B14>=0,"yes","no")` |
| 16 | Break-even cost of a wrong value (scenario C against B) | `=(C9-B9)/((B10+B11)-(C10+C11))`, valid only when C has more review and fewer wrong values |

### Sheet `Noise` (one line per metric; baseline repeats side by side)

| Column | Content | Formula |
|---|---|---|
| A | Metric | LOW rate, HIGH precision, escaped HIGH-wrong, LOW error recall, accuracy |
| B to D | Baseline repeat 1, 2, 3 | from each run's Summary total |
| E | Minimum | `=MIN(B2:D2)` |
| F | Maximum | `=MAX(B2:D2)` |
| G | Spread (the noise band) | `=F2-E2` |
| H | Candidate (pooled) | pooled counts, then divide |
| I | Inside the band? | `=IF(AND(H2>=E2,H2<=F2),"within noise","outside")` |

The band comes from at least three baseline repeats. With fewer, the spread is unknown and the verdict is inconclusive. A change inside the band is not evidence.

## 7. One-page director summary

Use it for a decision meeting. One page, five blocks. Every number carries its denominator; every business number says who supplied it. No document values, no ids.

```markdown
# Confidence summary for <form or service>, <date>

## Decision needed
<One sentence: what is being asked of the director, and by when. Example: "Approve moving the validator from <current> to <proposed> for form family <name>, or tell us the review capacity we should plan for.">

## The answer in three numbers
| | Today | Proposed | Denominator |
|---|---|---|---|
| Share of values that need a person (LOW rate) | <x> | <x> | <LOW> of <rows> |
| Review hours per <period> | <x> [OWNER minutes] | <x> | rows x minutes / 60 |
| Wrong values that pass without a look, per 1,000 values output (escaped HIGH-wrong) | <x> | <x> | all confidence rows |

## What we changed and why it is believable
- Change: <one sentence, one lever>
- Evidence: <n documents, n repeats, dataset version, session>; the baseline noise band is <min to max>; the change is <outside | inside> the band
- Gates: <passed | failed | inconclusive>; named regressions: <list or "none">
- Primary accuracy: <unchanged | moved by x> (confidence is a routing signal; it does not change what the extraction reads)

## What the numbers do not tell you
- Two readers that agree can both be wrong; this signal cannot see those values. Measured against reviewed truth, <x> of every 1,000 output values were wrong and HIGH.
- The sample is <n> documents; one document moves a rate by <x> points.
- <the comparator and the ground truth used; any known gap, for example documents without ground truth or a comparator that differs from production>
- Cost figures are <supplied by <name> | not yet supplied>.

## Risks, trade-offs and decisions already taken
| Item | Who decided | Date |
|---|---|---|
| <trade-off accepted, for example slower response for fewer reviews> | <owner> | <date> |

## Next step and review date
<action, owner, date>      Next review: <date or trigger: validator change, volume change, form change>
```

Example fill, ILLUSTRATIVE (synthetic numbers from the model of page 5; not measurements, not targets): 

| | Today | Proposed | Denominator |
|---|---|---|---|
| LOW rate | 8 percent | 4 percent | LOW rows of confidence rows |
| Review hours per month at 1 minute per row and 100,000 rows | 133.3 | 66.7 | rows x minutes / 60 |
| Silent wrong values per 1,000 rows output | 20 | 19 | all confidence rows |

With a cost of 10 units per wrong value and 30 units per reviewer hour (both ILLUSTRATIVE), the totals would be 24,000 and 21,000 units. The real parameters must come from the business owner; until then, show the formulas and leave the cost lines empty.

## Key points

1. Every template separates business decisions (`[OWNER]`), measurements (`[MEASURED]`) and repository gates (`[ENGINEERING GATE]`), so nobody quotes a measurement as a decision or a gate as a target.
2. Counts and denominators go next to every rate; "n/a" replaces a rate on a zero denominator.
3. The plan, the gate wording and the proof that the change is in effect are written before the runs; the named regressions are written after.
4. The workload spreadsheet needs five sheets: parameters, rows (restricted), summary, workload and noise. Only the last three are shared.
5. A filled template with illustrative numbers shows the arithmetic; it is not a decision.

---

Related: [[5. From Metrics to Review Workload and Risk]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]] | [[10. Minimum Version You Can Adopt Tomorrow]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Threshold and Gate Rules]]

Back to [[Home]]
