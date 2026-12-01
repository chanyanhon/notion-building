# 9. Live Demo: The Confidence Economics Demo Repo

Navigation: Previous: [[8. Case Studies: Numbers That Moved]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (2 minutes for the core path, see "The 2-minute version").
**Say this:** "Everything on the slides is one folder of Python scripts and 480 invented cells. I will change one thing at a time: the second reader, the comparator, a failure mode. Each time you will see the four counts move, the price move, and the gate or the verdict say what we are allowed to claim. Nothing here is real data, and every money figure is a placeholder."

> Before presenting: everything in the demo is synthetic. Field names are invented insurer-style fields, values come from small invented word lists, and the noise is seeded. Every economics parameter is ILLUSTRATIVE and fictional; real values come from the business owner. Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder. Output is deterministic (fixed seeds, no dates, no absolute paths), and `python3 tools/capture_expected.py --check` confirmed that the shipped `EXPECTED_OUTPUT.md` equals what the commands print. Where this page trims an output, it says so; numbers are never changed. Layout and mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages) that makes the idea of [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] runnable. A seeded generator makes 60 invented documents of 8 fields. Two noisy readers (a primary and a validator) read each cell. A comparator turns the two readings into HIGH or LOW. Metrics count the four outcomes with their denominators. An economics model prices the result. Gates and an A/B tool say what may be claimed.

| Tool | Job | Section in this series |
|---|---|---|
| `tools/confidence.py` | The comparator in two modes: `service` (exact, canonical, normalised make HIGH) and `experiment` (exact and canonical only) | [[3. How HIGH and LOW Are Decided]] |
| `tools/scenarios.py` | The seeded generator and seven named scenarios | this page |
| `tools/metrics.py` | The confidence formulas, per field, with a tiny-n flag and a Wilson interval | [[4. The Four Outcomes and the Metrics That Describe Them]] |
| `tools/economics.py` | Review hours, silent wrong values, cost, break-even, sensitivity (ILLUSTRATIVE parameters) | [[5. From Metrics to Review Workload and Risk]] |
| `tools/gate.py` | The repository gates plus ILLUSTRATIVE business thresholds | [[7. Changing Confidence Safely]] |
| `tools/ab_noise.py` | Seeded repeats, the noise band and the PASS, FAIL or INCONCLUSIVE verdict | [[7. Changing Confidence Safely]] |
| `tools/run_demo.py` | The single entry point with seven subcommands | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
confidence_economics_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 24 commands, with exit codes
  gates.json                VERIFIED gates and ILLUSTRATIVE business thresholds
  economics_params.json     ILLUSTRATIVE, fictional: minutes per cell, cost per wrong value, volumes, capacity
  data/
    baseline_cells.csv        every cell of the baseline: primary, validator, ground truth (480 rows)
    compare_pairs.csv         the 15 reading pairs used by `compare`
  tools/
    run_demo.py               entry: scenarios | compare | metrics | economics | gate | ab | traps
    confidence.py  scenarios.py  metrics.py  economics.py  gate.py  ab_noise.py  report.py  common.py
    generate_data.py          write or --check data/
    capture_expected.py       regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        112 unittest tests
```

```mermaid
flowchart LR
  S[scenarios.py: 60 documents x 8 fields, seeded noise] --> C[cells: primary, validator, truth]
  C --> K[confidence.py: HIGH or LOW per cell]
  K --> M[metrics.py: four outcomes, rates, denominators]
  M --> E[economics.py: hours, wrong values, break-even]
  M --> G[gate.py: gates and thresholds]
  M --> A[ab_noise.py: repeats, noise band, verdict]
```

## Setup (1 minute)

Open a terminal at least 200 columns wide (the widest A/B lines are 192 characters; the first line of `economics` is 333 characters and wraps anyway). From the `confidence_economics_demo/` folder:

```
$ python3 -m unittest discover -s tests
.......................................................................................................
----------------------------------------------------------------------
Ran 112 tests

OK
$ python3 tools/capture_expected.py --check
PASS
$ python3 tools/generate_data.py --check
PASS: data/ is up to date
```

Exit code 0 for all three (the dots line is shortened here). If the first two do not print `OK` and `PASS`, stop and read "If something goes wrong on stage" below.

## Moment 1: the comparator tiers (1 minute)

Same 15 invented reading pairs, two comparators. This is page 3 in one table.

```
$ python3 tools/run_demo.py compare
Comparator tiers on synthetic reading pairs (null and empty are the same reading)
service    : service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW
experiment : experiment comparator: exact, canonical -> HIGH; everything else -> LOW

case                           field          primary           validator        service          score  experiment
-----------------------------  -------------  ----------------  ---------------  ---------------  -----  --------------
both empty                     remarks        ''                ''               HIGH exact       100.0  HIGH exact
identical                      policyNo       'ZX-100'          'ZX-100'         HIGH exact       100.0  HIGH exact
date separators                claimDate      '2026/01/15'      '2026-01-15'     HIGH canonical   100.0  HIGH canonical
full-width digits              amount         '１,２００.００'        '1,200.00'       HIGH canonical   100.0  HIGH canonical
name spacing (name field)      claimantName   'Orla Pemberton'  'OrlaPemberton'  HIGH canonical   100.0  HIGH canonical
same spacing, other field      hospitalName   'Test Wing'       'TestWing'       HIGH normalized  100.0  LOW none
case only                      hospitalName   'ABC Clinic'      'abc clinic'     HIGH normalized  100.0  LOW none
separators only                policyNo       'ZX-100'          'ZX100'          HIGH normalized  100.0  LOW none
misplaced decimal              amount         '1,200.00'        '120,000'        HIGH normalized  100.0  LOW none
one character in a long value  diagnosisText  'AAAAAABBBBBB'    'AAAAAABBBBBC'   LOW fuzzy         91.7  LOW none
short numbers                  amount         '10'              '100'            LOW none          80.0  LOW none
currency sign                  amount         '$1,200.00'       '1,200.00'       LOW fuzzy         92.3  LOW none
value vs empty                 remarks        'urgent'          ''               LOW none           0.0  LOW none
empty vs value                 remarks        ''                'urgent'         LOW none           0.0  LOW none
blank box, default filled      checkbox       ''                'N'              LOW none           0.0  LOW none

Fuzzy rows: 2; fuzzy rows that are HIGH: 0. Rule: fuzzy never makes a value HIGH; it only labels a near miss.
Rule: the two comparators disagree on the normalised-only rows; record which comparator produced the labels before comparing runs.
```

Exit code 0. Point at four rows: the full-width digits are already equal after the canonical step (the width-only point of Case X and Case S in [[8. Case Studies: Numbers That Moved]]); four rows differ between the comparators (the normalised-only rows); the misplaced decimal `1,200.00` against `120,000` is HIGH in the service comparator because the normalised tier strips punctuation; and the last three rows (empty against a value, a default in a blank box) are LOW in both.

**Say:** "Fuzzy never makes a value HIGH. A one-character difference is a near miss and goes to a person. And look at the misplaced decimal: a hundred times the amount, and the service comparator calls it HIGH."

**What it teaches.** HIGH has three doors, LOW two labels, and the two comparators are not the same code. Record which one made the labels ([[3. How HIGH and LOW Are Decided]]).

## Moment 2: the baseline and the four outcomes (1.5 minutes)

First the hand example of page 4 (82, 3, 10, 5), so that nobody believes the code is magic.

```
$ python3 tools/run_demo.py metrics --worked-example
Worked example from the counts: HIGH-correct 82, escaped HIGH-wrong 3, false alarm 10, caught error 5

metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      85.0%  HIGH rows / all rows                    85 / 100
LOW rate (LOW coverage)            15.0%  LOW rows / all rows                     15 / 100
HIGH precision                     96.5%  HIGH-correct / HIGH rows                82 / 85
Escaped HIGH-wrong (of all rows)    3.0%  HIGH-wrong / all rows                   3 / 100
Escaped HIGH-wrong (of HIGH rows)   3.5%  HIGH-wrong / HIGH rows = 1 - precision  3 / 85
LOW error recall                   62.5%  LOW-wrong / all wrong rows              5 / 8
LOW false positive rate            66.7%  LOW-correct / LOW rows                  10 / 15
Review rows per caught error         3.0  LOW rows / LOW-wrong rows (derived)     15 / 5

Primary accuracy: 92.0% (92 / 100)
```

Then the baseline: the cheaper validator, the deployed (service) comparator, 60 documents, 8 fields, 480 rows.

```
$ python3 tools/run_demo.py metrics
Scenario: baseline | seed 1 | documents: 60 | confidence rows: 480
Comparator: service (service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      86.9%  HIGH rows / all rows                    417 / 480
LOW rate (LOW coverage)            13.1%  LOW rows / all rows                     63 / 480
HIGH precision                     98.3%  HIGH-correct / HIGH rows                410 / 417
Escaped HIGH-wrong (of all rows)    1.5%  HIGH-wrong / all rows                   7 / 480
Escaped HIGH-wrong (of HIGH rows)   1.7%  HIGH-wrong / HIGH rows = 1 - precision  7 / 417
LOW error recall                   75.9%  LOW-wrong / all wrong rows              22 / 29
LOW false positive rate            65.1%  LOW-correct / LOW rows                  41 / 63
Review rows per caught error         2.9  LOW rows / LOW-wrong rows (derived)     63 / 22

Four outcomes: HIGH-correct 410 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 41 | caught error (LOW, primary wrong) 22
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
Match types: exact 345 | canonical 50 | normalized 22 | fuzzy 45 | none 18
Blank cells: missing prediction 0.0% (0/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 0; cells where the validator is empty but the primary is not 1

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60   15.0% (9/60)   94.1% (48/51)         5.0% (3/60)      57.1% (4/7)*
claimantName     60   10.0% (6/60)   96.3% (52/54)         3.3% (2/60)      66.7% (4/6)*
claimDate        60    8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (2/2)*
amount           60    5.0% (3/60)  100.0% (57/57)         0.0% (0/60)         n/a (0/0)
hospitalName     60  16.7% (10/60)  100.0% (50/50)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  21.7% (13/60)   95.7% (45/47)         3.3% (2/60)      71.4% (5/7)*
checkbox         60  18.3% (11/60)  100.0% (49/49)         0.0% (0/60)     100.0% (1/1)*
remarks          60   10.0% (6/60)  100.0% (54/54)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code 0 for both. Read it in this order: the four outcomes line (410, 7, 41, 22); the denominators in the last column; the LOW queue (63 rows) of which 41 are false alarms (65.1 percent); the `n/a (0/0)` for the amount field (no wrong rows, so the recall is not defined, not zero); and the star on every small denominator.

**Say:** "Of the 63 rows a person must open, 41 are needless. Seven wrong values went through without review. These are the two bills of page 5. Accuracy, 94 percent, hides both."

**What it teaches.** Four counts, five rates, named denominators ([[4. The Four Outcomes and the Metrics That Describe Them]]). Every other moment is a change of these four counts.

## Moment 3: a stronger validator (1.5 minutes)

Same primary, same documents, a stronger second reader (Case W in miniature). The generator is paired: the stronger validator changes a cell only where its lower error rate crosses the fixed draw, so the primary readings are exactly the baseline's.

```
$ python3 tools/run_demo.py metrics --scenario stronger_validator
Scenario: stronger_validator | seed 1 | documents: 60 | confidence rows: 480
...
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      92.1%  HIGH rows / all rows                    442 / 480
LOW rate (LOW coverage)             7.9%  LOW rows / all rows                     38 / 480
HIGH precision                     98.4%  HIGH-correct / HIGH rows                435 / 442
Escaped HIGH-wrong (of all rows)    1.5%  HIGH-wrong / all rows                   7 / 480
Escaped HIGH-wrong (of HIGH rows)   1.6%  HIGH-wrong / HIGH rows = 1 - precision  7 / 442
LOW error recall                   75.9%  LOW-wrong / all wrong rows              22 / 29
LOW false positive rate            42.1%  LOW-correct / LOW rows                  16 / 38
Review rows per caught error         1.7  LOW rows / LOW-wrong rows (derived)     38 / 22

Four outcomes: HIGH-correct 435 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 16 | caught error (LOW, primary wrong) 22
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
```

(The first lines and the per-field table are trimmed.) Compare with the baseline: the LOW rate falls from 13.1 to 7.9 percent, the false alarms from 41 to 16, the rows reviewed per caught error from 2.9 to 1.7. The escaped HIGH-wrong stays at 7, the caught errors stay at 22 and the accuracy does not move at all, because the primary did not change. This is the shape of Case W: the queue shrinks and the silent errors do not grow.

One seed is one run. Ask the tool whether the change is bigger than the noise:

```
$ python3 tools/run_demo.py ab --candidate stronger_validator
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'stronger_validator' (seeds 201..203) | 60 documents x 8 fields per repeat | target: low_rate
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts      7.3%      9.0%         7.9%
HIGH precision                       97.4%     98.1%     0.71 pts     97.5%     99.3%        98.6%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.6%      2.3%         1.2%
LOW error recall                     64.5%     78.4%    13.86 pts     65.6%     90.3%        80.4%
LOW false positive rate              54.0%     67.2%    13.24 pts     30.6%     40.0%        35.1%
Primary accuracy                     92.3%     93.5%     1.25 pts     93.3%     94.0%        93.6%

Target 'low_rate': improved

[... candidate gate table trimmed: six gates PASS, four SKIP (latency, retries, failed documents, target recall: not simulated) ...]

VERDICT: PASS
- every modelled gate passed and target 'low_rate' improved beyond the noise band. A PASS here is not approval: latency, retries and the per-document check are not modelled.
```

Exit code 0. The whole candidate band for the LOW rate (7.3 to 9.0 percent) lies below the whole baseline band (12.3 to 13.1 percent). The escaped HIGH-wrong bands overlap (0.6 to 2.3 against 1.7 to 2.3), which is why nobody may claim that silent errors fell: only that they did not rise.

**Say:** "PASS here means: the target moved beyond the noise of the baseline, and no modelled gate failed. It does not mean approved. Latency and the per-document check are not in this demo."

**What it teaches.** A reader upgrade shifts the whole trade-off ([[5. From Metrics to Review Workload and Risk]], option C), and the claim is made against a measured noise band ([[7. Changing Confidence Safely]], rule 2).

## Moment 4: a stricter comparator, the trade-off and its price (2 minutes)

Same readers, same cells, the experiment comparator (exact and canonical only). Only the labels change.

```
$ python3 tools/run_demo.py metrics --comparator experiment
Scenario: baseline | seed 1 | documents: 60 | confidence rows: 480
Comparator: experiment (experiment comparator: exact, canonical -> HIGH; everything else -> LOW)
...
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      82.3%  HIGH rows / all rows                    395 / 480
LOW rate (LOW coverage)            17.7%  LOW rows / all rows                     85 / 480
HIGH precision                     99.0%  HIGH-correct / HIGH rows                391 / 395
Escaped HIGH-wrong (of all rows)    0.8%  HIGH-wrong / all rows                   4 / 480
Escaped HIGH-wrong (of HIGH rows)   1.0%  HIGH-wrong / HIGH rows = 1 - precision  4 / 395
LOW error recall                   86.2%  LOW-wrong / all wrong rows              25 / 29
LOW false positive rate            70.6%  LOW-correct / LOW rows                  60 / 85
Review rows per caught error         3.4  LOW rows / LOW-wrong rows (derived)     85 / 25

Four outcomes: HIGH-correct 391 | escaped HIGH-wrong 4 | false alarm (LOW, primary right) 60 | caught error (LOW, primary wrong) 25
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
Match types: exact 345 | canonical 50 | normalized 0 | fuzzy 0 | none 85
```

Do the arithmetic with the audience. The 22 rows that agreed only after the normalised tier (the baseline line `normalized 22`) are now LOW: the LOW rows go from 63 to 85. Of those 22 rows, 19 were right (false alarms 41 to 60) and 3 were wrong (caught errors 22 to 25, escaped 7 to 4). So 22 more rows are reviewed to catch 3 more errors. The 4 escaped values that remain are exact agreements on a wrong value, which no comparator rule can see. Accuracy is unchanged (94.0 percent): this is a routing change, not a reading change.

Now the price. The command uses the ILLUSTRATIVE parameters in `economics_params.json`, the rates are measured on the synthetic data (3 repeats, counts pooled), A is the lenient comparator and B the strict one:

```
$ python3 tools/run_demo.py economics
ECONOMICS (ILLUSTRATIVE): ILLUSTRATIVE AND FICTIONAL. None of these numbers is a repository fact, a target or a recommendation. ...
...
Rates MEASURED on synthetic data: scenario baseline, 3 repeats x 60 documents x 8 fields = 1440 rows (counts pooled), then scaled to N.
A = lenient (service comparator); B = strict (experiment comparator); same cells, only the labels differ.
option  LOW rate  escaped HIGH-wrong (of all rows)  HIGH precision  LOW false positive rate
------  --------  --------------------------------  --------------  -----------------------
A          12.7%                             2.01%           97.7%                    60.7%
B          17.4%                             1.04%           98.7%                    65.6%

quantity                                 A       B  B minus A
----------------------------------  ------  ------  ---------
Review rows per period              12,708  17,361     +4,653
Review hours per period              211.8   289.4      +77.5
Reviewers needed                      1.51    2.07      +0.55
Feasible with 1 reviewer(s)             NO      NO
Review cost                          6,354   8,681     +2,326
Wrong values reaching the consumer   2,014   1,042       -972
Downstream cost                     20,139  10,417     -9,722
TOTAL cost                          26,493  19,097     -7,396

Break-even cost of a wrong value c* = extra review cost 2,326 / wrong values avoided 972 = 2.39 units (strict B wins above it, lenient A wins below it; assumed c = 10.0).
Break-even minutes per reviewed cell m* = 4.18 (strict B wins below it; assumed m = 1.0).
Capacity can overrule money: if reviewers needed exceed reviewers available, the option is not feasible.

Sensitivity (ILLUSTRATIVE): cost of one wrong value c; other parameters as above
cost_per_wrong_value  total A  total B  cheaper
--------------------  -------  -------  ----------------
                   2   10,382   10,764  A by 382
                2.39   11,173   11,173  tie (break-even)
                   4   14,410   12,847  B by 1,563
                  10   26,493   19,097  B by 7,396
                  25   56,701   34,722  B by 21,979
```

Exit code 0. (The notice line, the parameter table and the minutes sensitivity table are trimmed. This run pools seeds 101 to 103, so its rates differ from the single-seed block above: 2.01 percent escaped against 1.5 percent.) Read three things. With the invented parameters the strict comparator is cheaper (19,097 against 26,493), and the decision flips at a break-even cost of a wrong value of 2.39 units and a break-even of 4.18 minutes per reviewed cell: below the first or above the second, the lenient comparator wins. And neither option is feasible with one reviewer. Capacity overrules money.

Now what the repository's gate says about the same change:

```
$ python3 tools/run_demo.py ab --candidate stricter_comparator --target escaped_high_wrong
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'stricter_comparator' (seeds 201..203) | 60 documents x 8 fields per repeat | target: escaped_high_wrong
...
Target 'escaped_high_wrong': improved

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
escaped_high_wrong_not_higher      0.42%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
high_coverage_drop                82.85%    >= 84.88% (worst baseline - 2 pts)  FAIL    violation 2.03 pts, baseline spread 0.83 pts
[... other gate lines trimmed: accuracy, HIGH precision, blank false positives and overall delta PASS; four SKIP ...]

Warning: the two sides use different comparators (service vs experiment): this is a deliberate trade-off experiment, not a like-for-like run (page 3: do not compare labels across comparators).
VERDICT: FAIL
- gate failed beyond the baseline spread: high_coverage_drop. Rule: choose another lever, or the owner accepts the trade-off in writing.
```

Exit code 1. The target improved and the gate still fails: HIGH coverage fell by more than 2 points against the worst baseline run (82.85 against 84.88 percent). Money says "strict is cheaper under these parameters", the gate says "this is a trade-off, not a free win", and capacity says "not with one reviewer". All three are true. The decision belongs to the owner, and it goes into a decision record ([[Appendix A: Templates]]).

**Say:** "Stricter is not better or worse. It moves 22 rows into the queue to catch 3 errors. Whether that is worth it depends on two numbers that are not in the repository: minutes per row and the cost of a wrong value. The demo gives you the break-even; the owner gives you the numbers."

**What it teaches.** Moving the comparator slides along the trade-off; improving a reader shifts it ([[5. From Metrics to Review Workload and Risk]]). A gate is not a business threshold.

## Moment 5: shared bias, where confidence cannot see the error (1 minute)

In this scenario both readers make the same wrong read on some cells (the same wrong value in both). The comparator sees agreement.

```
$ python3 tools/run_demo.py metrics --scenario shared_bias
Scenario: shared_bias | seed 1 | documents: 60 | confidence rows: 480
...
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      87.1%  HIGH rows / all rows                    418 / 480
LOW rate (LOW coverage)            12.9%  LOW rows / all rows                     62 / 480
HIGH precision                     96.4%  HIGH-correct / HIGH rows                403 / 418
Escaped HIGH-wrong (of all rows)    3.1%  HIGH-wrong / all rows                   15 / 480
Escaped HIGH-wrong (of HIGH rows)   3.6%  HIGH-wrong / HIGH rows = 1 - precision  15 / 418
LOW error recall                   58.3%  LOW-wrong / all wrong rows              21 / 36
LOW false positive rate            66.1%  LOW-correct / LOW rows                  41 / 62
Review rows per caught error         3.0  LOW rows / LOW-wrong rows (derived)     62 / 21

Four outcomes: HIGH-correct 403 | escaped HIGH-wrong 15 | false alarm (LOW, primary right) 41 | caught error (LOW, primary wrong) 21
Accuracy: primary canonical 92.5% (444 / 480), exact 88.5%
...
policyNo         60   15.0% (9/60)   88.2% (45/51)        10.0% (6/60)     40.0% (4/10)*
diagnosisText    60  20.0% (12/60)   87.5% (42/48)        10.0% (6/60)     40.0% (4/10)*
[... other per-field lines trimmed ...]
```

Compare with the baseline. The LOW rate hardly moves (13.1 against 12.9 percent): the reviewers' queue looks the same. The escaped HIGH-wrong more than doubles (7 to 15), the HIGH precision falls (98.3 to 96.4 percent), the recall falls (75.9 to 58.3 percent), and the damage sits in two fields (policyNo and diagnosisText, 6 escaped each). Only a comparison with ground truth shows it. The gates do, because the demo has ground truth:

```
$ python3 tools/run_demo.py gate --scenario shared_bias
Scenario: shared_bias | comparator: service | repeats: 3 (seeds 101..103) | documents per repeat: 60

Condition gates (VERIFIED defaults of the condition-summary tool; counts pooled over repeats)
gate                          value       limit  status  rule
--------------------------  -------  ----------  ------  ----------------------------------------------
...
high_precision               94.77%   >= 96.00%  FAIL    pooled HIGH-correct / HIGH rows
escaped_high_wrong            4.58%    <= 4.00%  FAIL    pooled HIGH-wrong / all rows
...
Condition status: blocked
[... business thresholds trimmed: escaped_high_wrong_form_wide (ILLUSTRATIVE) 4.58% FAIL; business view FAIL ...]
```

Exit code 1. (Seven other gate lines are trimmed; they pass or are skipped.)

**Say:** "Two readers agreed and both were wrong. The LOW rate did not move, so nobody in the review queue would ever see this. Only a reviewed sample finds it, and only a gate on HIGH precision stops it."

**What it teaches.** Agreement is not truth ([[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]]). The control is outside the signal: a reviewed sample, a gate on HIGH precision, and, if you can afford it, a second reader of a different kind. The demo models none of the latter.

## Moment 6: the truncated validator (0.5 minute)

The validator output is cut short on 30 percent of documents, and for half of those it returns nothing at all (Case Y in miniature).

```
$ python3 tools/run_demo.py metrics --scenario truncated_validator
Scenario: truncated_validator | seed 1 | documents: 60 | confidence rows: 480
...
HIGH coverage                      74.8%  HIGH rows / all rows                    359 / 480
LOW rate (LOW coverage)            25.2%  LOW rows / all rows                     121 / 480
HIGH precision                     98.3%  HIGH-correct / HIGH rows                353 / 359
Escaped HIGH-wrong (of all rows)    1.2%  HIGH-wrong / all rows                   6 / 480
LOW error recall                   79.3%  LOW-wrong / all wrong rows              23 / 29
LOW false positive rate            81.0%  LOW-correct / LOW rows                  98 / 121
Review rows per caught error         5.3  LOW rows / LOW-wrong rows (derived)     121 / 23
...
Data quality: documents with no validator output 7; cells where the validator is empty but the primary is not 73
```

```
$ python3 tools/run_demo.py gate --scenario truncated_validator
...
missing_validator_output         24        <= 0  FAIL    documents where the validator returned nothing
...
Condition status: blocked
```

Exit code 1 for the gate (the `metrics` command exits 0). The LOW rate almost doubles (13.1 to 25.2 percent), the false-alarm share of the queue rises to 81.0 percent, and the escaped HIGH-wrong does not rise: the extra LOW rows are caused by missing output, not by disagreement. The one number that tells it is `documents with no validator output 7` (24 over three repeats in the gate). Gate it at zero.

**Say:** "If the second reader goes quiet, every value becomes LOW and the reviewers drown. The signal looks like a reading problem and is a plumbing problem. So we count missing validator output as its own number."

**What it teaches.** [[6. What Drives LOW: A Root-Cause Taxonomy]]: a data-quality cause looks like a model cause until you count it separately.

## Moment 7: the denominator trap and tiny n (1 minute)

```
$ python3 tools/run_demo.py traps
TRAP 1: a form-wide denominator hides a field-level LOW problem

1a. Arithmetic: 40 fields x 50 documents = 2,000 rows. One field is LOW on 50 of 50 rows; the other fields have 40 LOW rows of 1,950.
    Form-wide LOW rate = (50 + 40) / 2,000 = 4.5%. That field's own LOW rate = 100.0%.

1b. Synthetic data: scenario region_miss (extraction misses the amount region on layout variants B and C), seed 1, service comparator.
scenario     form-wide LOW rate  field amount LOW rate
-----------  ------------------  ---------------------
baseline         13.1% (63/480)            5.0% (3/60)
region_miss      17.5% (84/480)          40.0% (24/60)

Per field, region_miss:
...
amount           60  40.0% (24/60)  100.0% (36/36)         0.0% (0/60)   100.0% (23/23)*
...

Illustrative business thresholds on region_miss:
gate                                                               value      limit  status  rule
-------------------------------------------  ---------------------------  ---------  ------  -------------------------------------------------
low_rate_form_wide (ILLUSTRATIVE)                                 17.50%  <= 20.00%  PASS    LOW rows / all rows of the form
escaped_high_wrong_form_wide (ILLUSTRATIVE)                        1.46%   <= 4.00%  PASS    HIGH-wrong rows / all rows of the form
low_rate_per_field (ILLUSTRATIVE)            40.00% (amount, 24/60 rows)  <= 30.00%  FAIL    LOW rows / field rows, per field; failing: amount
Rule: report LOW per form-field pair, with the count. A form-wide PASS can sit next to a field FAIL.

TRAP 2: tiny n, 100 percent on 3 rows

2a. Scenario region_miss, field amount, by layout variant (seed 1); interval = Wilson 95 percent (demo addition).
layout  rows  LOW  LOW rate     95% interval  flag
------  ----  ---  --------  ---------------  ----------------
A         36    1      2.8%    [0.5%, 14.2%]
B         21   20     95.2%   [77.3%, 99.2%]  TINY-N (21 < 30)
C          3    3    100.0%  [43.8%, 100.0%]  TINY-N (3 < 30)
all       60   24     40.0%   [28.6%, 52.6%]

2b. HIGH precision on 3 HIGH rows, all correct: 100.0% (3/3). One more HIGH row that is wrong: 75.0% (3/4). One row moves the rate by 33.3% at n=3 and by 1.7% at n=60.
Rule: always print the count; with a small denominator say 'directional', not 'proven'.
```

Exit code 0. (The per-field table is trimmed to the amount line.) Two traps in one command. Trap 1: the form-wide LOW rate goes from 13.1 to 17.5 percent, which looks like a mild change, while the amount field goes from 5.0 to 40.0 percent, and 23 of its 24 LOW rows sit on two layouts. An ILLUSTRATIVE form-wide threshold passes while the per-field threshold fails. Trap 2: layout C has 3 rows, all LOW: 100 percent, with an interval of 43.8 to 100 percent. Say "directional", and look at layout B (20 of 21) for the real signal. This is Case Z: a region calibrated on one layout, silently wrong on another.

**Say:** "A form-wide number is an average over a hundred decisions. The field that hurts is one of them. And 3 of 3 is not a rate, it is an anecdote with a percent sign."

**What it teaches.** Per form-field pair, count beside every rate ([[4. The Four Outcomes and the Metrics That Describe Them]], denominator traps).

## Moment 8: the A/B noise verdict (1.5 minutes)

Three verdicts, and what each one allows you to say. The rules (printed under every verdict): the noise band of a metric is the minimum to maximum over the baseline repeats; the target is `improved` only if the whole candidate band lies beyond the whole baseline band; a gate violation larger than the baseline spread is FAIL, a smaller one is WITHIN_NOISE; fewer than 3 repeats can never be PASS or FAIL.

| Verdict | Meaning | Exit code | What you may say |
|---|---|---|---|
| PASS | Every modelled gate passed and the target improved beyond the noise band | 0 | "Candidate for the next stage" (not approval) |
| FAIL | A gate failed beyond the baseline spread, or the target got worse beyond the band | 1 | "Choose another lever, or the owner accepts the trade-off in writing" |
| INCONCLUSIVE | No failure, but the target is within noise, a gate violation is within noise, or fewer than 3 repeats | 3 | "Not proven. Measure more" |

Start with the A/A check: a change that is not a change must not PASS.

```
$ python3 tools/run_demo.py ab --candidate baseline
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'baseline' (seeds 201..203) | 60 documents x 8 fields per repeat | target: low_rate
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts     12.5%     14.4%        13.1%
HIGH precision                       97.4%     98.1%     0.71 pts     97.1%     99.5%        98.6%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.4%      2.5%         1.2%
LOW error recall                     64.5%     78.4%    13.86 pts     62.5%     93.5%        80.4%
LOW false positive rate              54.0%     67.2%    13.24 pts     58.0%     66.7%        60.8%
Primary accuracy                     92.3%     93.5%     1.25 pts     93.3%     94.0%        93.6%

Target 'low_rate': within noise

[... candidate gate table trimmed: six gates PASS, four SKIP ...]

VERDICT: INCONCLUSIVE
- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 3. Note the LOW error recall: it moves by 13.86 points between baseline repeats, because its denominator is only about 30 wrong rows per repeat. Never compare a recall across runs without that spread.

Now the same stronger validator with a first pass only (1 baseline and 1 candidate):

```
$ python3 tools/run_demo.py ab --candidate stronger_validator --repeats 1
...
Target 'low_rate': improved
...
blank_false_positives_not_higher   8.96%             <= 1.49% (worst baseline)  FAIL    violation 7.46 pts, baseline spread 0.00 pts
...
VERDICT: INCONCLUSIVE
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE with care: a gate looks violated (blank_false_positives_not_higher); one repeat cannot separate that from noise, so check it in the 3 + 3 run.
```

Exit code 3. One repeat has no spread. The baseline run has 1 invented value on the 67 blank cells (1.49 percent) and the candidate run has 6 (8.96 percent), which looks like a 7.46 point violation even though the primary reader did not change: it is noise. The screen says "continue with care", not "stop", and the 3 + 3 run (shown above) then passes that gate. This is the staging of [[7. Changing Confidence Safely]], rule 3.

The same tool on the other scenarios (each command was run, the full output is in `EXPECTED_OUTPUT.md` or in the exercises):

| Command | Target | Verdict | Exit code | Why |
|---|---|---|---|---|
| `ab --candidate baseline` | LOW rate | INCONCLUSIVE | 3 | A/A: the band covers the difference |
| `ab --candidate stronger_validator` | LOW rate | PASS | 0 | Whole candidate band below the baseline band, gates pass |
| `ab --candidate stronger_validator --repeats 1` | LOW rate | INCONCLUSIVE | 3 | Spread unknown |
| `ab --candidate stricter_comparator --target escaped_high_wrong` | escaped HIGH-wrong | FAIL | 1 | HIGH coverage drop 2.03 points beyond the limit |
| `ab --candidate shared_bias --target escaped_high_wrong` | escaped HIGH-wrong | FAIL | 1 | Target worse beyond the band; HIGH precision, escaped HIGH-wrong and overall delta gates fail |
| `ab --candidate normalisation_fix --target escaped_high_wrong` | escaped HIGH-wrong | PASS | 0 | Escaped HIGH-wrong 0.4 to 0.8 percent against 1.7 to 2.3 |
| `ab --candidate normalisation_fix` | LOW rate | INCONCLUSIVE | 3 | Candidate band 9.6 to 12.3, baseline band 12.3 to 13.1: the bands touch |
| `ab --candidate truncated_validator` | LOW rate | FAIL | 1 | Target worse beyond the band; HIGH coverage 67.64 against a limit of 84.88 percent |

**Say:** "The same change is INCONCLUSIVE on one target and PASS on another. So we write the target before we run, not after. And a run that cannot tell signal from noise says so out loud: exit code 3, not 0."

**What it teaches.** An honest tool has three answers, not two ([[7. Changing Confidence Safely]], rules 2 to 4, and [[Appendix E: Threshold and Gate Rules]]). Exercise 5 in [[Appendix F: Demo Repo Exercise]] continues with the `normalisation_fix` case and shows what to run next.

## The 2-minute version (core path)

If you only have the three key commands, run these and say one sentence each:

| # | Command | One sentence |
|---|---|---|
| 1 | `python3 tools/run_demo.py metrics` | "63 rows to review, 41 of them needless, 7 wrong values that nobody sees." |
| 2 | `python3 tools/run_demo.py ab --candidate stronger_validator` | "A better second reader cut the queue from 13.1 to 7.9 percent, silent errors did not grow, and the noise band says it is real." |
| 3 | `python3 tools/run_demo.py metrics --scenario shared_bias` | "When both readers are wrong the same way, the LOW rate does not move. Agreement is not truth." |

## How to run it live in 10 minutes

| Minute | Moment | Command | Land this |
|---|---|---|---|
| 0:00 | Setup | `python3 -m unittest discover -s tests` and `python3 tools/capture_expected.py --check` (run these before the audience arrives) | It is real code with tests |
| 0:00 | 1. Tiers | `python3 tools/run_demo.py compare` | Fuzzy never makes HIGH; the misplaced decimal is HIGH |
| 1:00 | 2. Baseline | `python3 tools/run_demo.py metrics --worked-example`, then `python3 tools/run_demo.py metrics` | Four outcomes, named denominators |
| 2:30 | 3. Stronger validator | `python3 tools/run_demo.py metrics --scenario stronger_validator`, then `python3 tools/run_demo.py ab --candidate stronger_validator` | Queue shrinks, silent errors flat, PASS is not approval |
| 4:00 | 4. Stricter comparator | `python3 tools/run_demo.py metrics --comparator experiment`, `python3 tools/run_demo.py economics`, `python3 tools/run_demo.py ab --candidate stricter_comparator --target escaped_high_wrong` | A trade-off with a break-even and a FAIL |
| 6:00 | 5. Shared bias | `python3 tools/run_demo.py metrics --scenario shared_bias` | LOW does not move; agreement is not truth |
| 7:00 | 6 and 7. Truncation, traps | `python3 tools/run_demo.py gate --scenario truncated_validator`, `python3 tools/run_demo.py traps` | Missing output and diluted fields |
| 8:30 | 8. Verdicts | `python3 tools/run_demo.py ab --candidate baseline` | INCONCLUSIVE is a legitimate answer |
| 10:00 | Close | Ask: "Which of the two numbers, minutes per row and cost of a wrong value, do you own?" | The owner supplies the parameters |

Tips for the stage:

- Run each command once before the audience arrives, so the terminal history holds them. Press the up arrow instead of typing.
- Use a wide terminal (200 columns) or pipe a command to `less -S` to avoid wrapped tables.
- Skip the per-field tables when you are short on time; the overall block carries the story.
- Do not edit the demo folder. For parameter changes, copy the folder to `/tmp` and edit the copy (Exercise 2 in [[Appendix F: Demo Repo Exercise]]).
- Say "ILLUSTRATIVE" each time money appears.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers differ from this page | A different Python minor version changes the random streams (the demo was tested on 3.12 only), or someone edited `gates.json`, `economics_params.json` or a tool | Run `python3 tools/capture_expected.py --check`. If it prints `FAIL`, say so, then show `EXPECTED_OUTPUT.md` (the same numbers, captured earlier) and continue |
| `python3 tools/generate_data.py --check` prints `FAIL: out of date` | The generator output differs from `data/` (a changed seed or Python version) | Do not regenerate on stage; use `EXPECTED_OUTPUT.md` |
| Tables are wrapped and unreadable | Terminal narrower than 200 columns | Widen the window, reduce the font, or pipe to `less -S` |
| `error: ...` and exit code 2 | A bad option (argparse prints the choices), a missing file for `--cells-csv` or `--pairs`, or `--repeats 0` | Read the message; it names the problem. Exit code 2 means "usage", never a verdict |
| Exit code 1 or 3 looks like a crash | It is the lesson: 1 is FAIL or blocked, 3 is INCONCLUSIVE or provisional | Run `echo $?` and say what the code means |
| A command shows no output at all | A pipe to `head` or `grep` that matched nothing | Run it without the pipe |
| `python3: command not found` or an old Python | Python 3 is not installed or not on the path | Use the screenshots or `EXPECTED_OUTPUT.md`; do not install on stage |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show the formulas, not our forms. Case W has the real counts on page 8" |
| The audience asks for a "target LOW rate" | The repository sets none | Say: "That is a business threshold. The template for it is in Appendix A" |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| Latency, retries, failed documents | Three of the repository gates are about them; the demo lists them as SKIP | [[7. Changing Confidence Safely]], rule 5 |
| Target recall ("the field the change was meant to fix is not lost") | A gate in the repository; needs a marked list of target cells | [[Appendix E: Threshold and Gate Rules]] |
| The per-document check | A PASS in the demo is never approval | [[7. Changing Confidence Safely]], rule 3 |
| Real model noise | Here noise is independent coin flips per cell and field. Real runs have correlated failures (a page the model cannot read fails in every field) | [[7. Changing Confidence Safely]], rule 2 |
| Rules that the synthetic fields do not need: kana folding, middle-dot unification, time of day, two-digit years | The service has them; the experiment scorer does not (page 3). The two-digit-year rule depends on today's date, which would break determinism | [[3. How HIGH and LOW Are Decided]] |
| The service similarity library | The demo uses `difflib`; fuzzy is LOW either way, so the tier decision is unchanged, but fuzzy scores can differ | [[3. How HIGH and LOW Are Decided]] |
| A second lane (lane B) overriding the comparison for hard fields | Replaces the first comparison for listed fields | [[3. How HIGH and LOW Are Decided]] |
| Both readers using the same wrong crop | The `region_miss` scenario empties only the primary reading, so the validator disagrees and the cell is LOW (23 of 23 wrong amount rows are caught). When both lanes share a crop, both read empty, which is HIGH and possibly wrong | [[8. Case Studies: Numbers That Moved]], Case Z |
| Wrong ground truth, or a reviewed truth that disagrees with the frozen one | The demo treats its ground truth as correct | [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] |
| Per-field cost of a wrong value, and reviewers who do not fix every error | The model uses one flat cost and `share_of_wrong_fixed_by_reviewer` = 1.0 | [[5. From Metrics to Review Workload and Risk]] |
| Reviewer queue dynamics (delay, backlog, fatigue) | Capacity is a single "reviewers needed" ratio | [[5. From Metrics to Review Workload and Risk]] |
| List, number and checkbox shapes in the API | Everything is text, as inside the service pipeline | [[3. How HIGH and LOW Are Decided]] |
| MLflow and the real condition summary | The demo pools counts itself, like the real tool, but reads no run store | [[Appendix C: Command Reference]] |
| Thresholds that matter to the business | The demo's business thresholds are ILLUSTRATIVE; the repository sets none | [[Appendix E: Threshold and Gate Rules]] |

Two smaller limits. Eight fields and 60 documents is a small sample on purpose: it makes the noise visible, and an A/A check can separate by chance (about 1 in 10 with 3 + 3 repeats, according to the demo README); the seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds. And the tiny-n limit of 30 and the Wilson interval are demo choices: the repository only says to print the count.

## Key takeaways

1. One folder, seven subcommands, 480 invented cells: every claim on pages 2 to 7 is a command you can run, with the exit code as part of the answer.
2. A better second reader shrinks the queue and leaves the silent errors where they were; a stricter comparator moves rows into the queue to catch a few errors, and the break-even decides whether that pays.
3. Shared bias and truncation are invisible or misleading in the LOW rate: they are found by ground truth, by a gate on HIGH precision, and by a count of missing validator output.
4. A form-wide denominator and a tiny n both give confident-looking numbers that mean nothing; always print the count.
5. An A/B tool needs three answers. INCONCLUSIVE (exit code 3) is the honest one when the band covers the change or the repeats are too few.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[5. From Metrics to Review Workload and Risk]] | [[7. Changing Confidence Safely]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Numbers That Moved]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
