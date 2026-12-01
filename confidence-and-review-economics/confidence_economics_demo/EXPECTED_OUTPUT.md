# Expected output

Real output captured by `python3 tools/capture_expected.py` (it runs every command below and writes this file). All commands run from the `confidence_economics_demo/` folder. Seeds are fixed and nothing depends on the date, so the output is the same on any day. All data is synthetic; economics parameters are ILLUSTRATIVE and fictional. A non-zero exit code is part of the lesson (1 FAIL or blocked, 3 INCONCLUSIVE or provisional) and is shown under each block.

## 1. The scenarios

Seven named conditions. Each one changes one thing about the readers, the comparator or the failure mode.

```
$ python3 tools/run_demo.py scenarios
scenario             comparator  what it models
-------------------  ----------  ------------------------------------------------------------------------------------------
baseline             service     Cheaper validator, deployed (service) comparator. The reference condition.
stronger_validator   service     Same primary, stronger validator: fewer validator errors, fewer default fills.
stricter_comparator  experiment  Baseline readers, experiment-side comparator (exact + canonical only; no normalised tier).
normalisation_fix    service     A deterministic post-process applied to both lanes removes the soft and gap format noise.
shared_bias          service     Baseline plus cells where BOTH readers make the same wrong read (agreement is not truth).
truncated_validator  service     The validator output is cut short on 30 percent of documents (half return nothing at all).
region_miss          service     Extraction misses the amount region on layout variants B and C (empty, not wrong-looking).
```

Exit code: 0

## 2. Compare tiers

Same pairs, two comparators. The rows that differ are the normalised-only rows. Fuzzy rows are LOW in both: fuzzy never makes a value HIGH. The misplaced decimal is HIGH in the service comparator because the normalised tier strips punctuation.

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

Exit code: 0

## 3. Page 4 worked example from counts

82 / 3 / 10 / 5 reproduces the hand-computed table: 85.0, 15.0, 96.5, 3.0, 62.5, 66.7 percent, accuracy 92.0 and 3.0 review rows per caught error.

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

Exit code: 0

## 4. Metrics: baseline

Every rate shows its numerator and denominator. The per-field table shows the count next to every rate; a star marks a denominator below 30.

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

Exit code: 0

## 5. Metrics: stronger validator

LOW rate and the false-alarm share fall. Escaped HIGH-wrong does not move: the primary is unchanged and the new reader does not remove values on which the two readers already agree.

```
$ python3 tools/run_demo.py metrics --scenario stronger_validator
Scenario: stronger_validator | seed 1 | documents: 60 | confidence rows: 480
Comparator: service (service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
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
Match types: exact 377 | canonical 55 | normalized 10 | fuzzy 30 | none 8
Blank cells: missing prediction 0.0% (0/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 0; cells where the validator is empty but the primary is not 1

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows      LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  ------------  --------------  ------------------  ----------------
policyNo         60  11.7% (7/60)   94.3% (50/53)         5.0% (3/60)      57.1% (4/7)*
claimantName     60   6.7% (4/60)   96.4% (54/56)         3.3% (2/60)      66.7% (4/6)*
claimDate        60   5.0% (3/60)  100.0% (57/57)         0.0% (0/60)     100.0% (2/2)*
amount           60   1.7% (1/60)  100.0% (59/59)         0.0% (0/60)         n/a (0/0)
hospitalName     60  11.7% (7/60)  100.0% (53/53)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  11.7% (7/60)   96.2% (51/53)         3.3% (2/60)      71.4% (5/7)*
checkbox         60   8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (1/1)*
remarks          60   6.7% (4/60)  100.0% (56/56)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code: 0

## 6. Metrics: stricter comparator (same readers, experiment comparator)

LOW rate rises, escaped HIGH-wrong falls: the trade-off, on the same cells.

```
$ python3 tools/run_demo.py metrics --comparator experiment
Scenario: baseline | seed 1 | documents: 60 | confidence rows: 480
Comparator: experiment (experiment comparator: exact, canonical -> HIGH; everything else -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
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
Blank cells: missing prediction 0.0% (0/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 0; cells where the validator is empty but the primary is not 1

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60  18.3% (11/60)   95.9% (47/49)         3.3% (2/60)      71.4% (5/7)*
claimantName     60  18.3% (11/60)  100.0% (49/49)         0.0% (0/60)     100.0% (6/6)*
claimDate        60    8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (2/2)*
amount           60  20.0% (12/60)  100.0% (48/48)         0.0% (0/60)         n/a (0/0)
hospitalName     60  23.3% (14/60)  100.0% (46/46)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  21.7% (13/60)   95.7% (45/47)         3.3% (2/60)      71.4% (5/7)*
checkbox         60  21.7% (13/60)  100.0% (47/47)         0.0% (0/60)     100.0% (1/1)*
remarks          60   10.0% (6/60)  100.0% (54/54)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code: 0

## 7. Metrics: shared bias

Both readers make the same wrong read on some cells. HIGH precision falls and LOW error recall falls: agreement is not truth, and LOW cannot see these values.

```
$ python3 tools/run_demo.py metrics --scenario shared_bias
Scenario: shared_bias | seed 1 | documents: 60 | confidence rows: 480
Comparator: service (service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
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
Match types: exact 348 | canonical 48 | normalized 22 | fuzzy 44 | none 18
Blank cells: missing prediction 0.0% (0/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 0; cells where the validator is empty but the primary is not 1

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60   15.0% (9/60)   88.2% (45/51)        10.0% (6/60)     40.0% (4/10)*
claimantName     60   10.0% (6/60)   96.3% (52/54)         3.3% (2/60)      66.7% (4/6)*
claimDate        60    8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (2/2)*
amount           60    5.0% (3/60)   98.2% (56/57)         1.7% (1/60)       0.0% (0/1)*
hospitalName     60  16.7% (10/60)  100.0% (50/50)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  20.0% (12/60)   87.5% (42/48)        10.0% (6/60)     40.0% (4/10)*
checkbox         60  18.3% (11/60)  100.0% (49/49)         0.0% (0/60)     100.0% (1/1)*
remarks          60   10.0% (6/60)  100.0% (54/54)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code: 0

## 8. Metrics: truncated validator

LOW rate jumps and documents with no validator output appear. The new LOW rows are caused by missing output, not by disagreement.

```
$ python3 tools/run_demo.py metrics --scenario truncated_validator
Scenario: truncated_validator | seed 1 | documents: 60 | confidence rows: 480
Comparator: service (service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      74.8%  HIGH rows / all rows                    359 / 480
LOW rate (LOW coverage)            25.2%  LOW rows / all rows                     121 / 480
HIGH precision                     98.3%  HIGH-correct / HIGH rows                353 / 359
Escaped HIGH-wrong (of all rows)    1.2%  HIGH-wrong / all rows                   6 / 480
Escaped HIGH-wrong (of HIGH rows)   1.7%  HIGH-wrong / HIGH rows = 1 - precision  6 / 359
LOW error recall                   79.3%  LOW-wrong / all wrong rows              23 / 29
LOW false positive rate            81.0%  LOW-correct / LOW rows                  98 / 121
Review rows per caught error         5.3  LOW rows / LOW-wrong rows (derived)     121 / 23

Four outcomes: HIGH-correct 353 | escaped HIGH-wrong 6 | false alarm (LOW, primary right) 98 | caught error (LOW, primary wrong) 23
Accuracy: primary canonical 94.0% (451 / 480), exact 89.8%
Match types: exact 300 | canonical 42 | normalized 17 | fuzzy 36 | none 85
Blank cells: missing prediction 0.0% (0/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 7; cells where the validator is empty but the primary is not 73

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60  25.0% (15/60)   93.3% (42/45)         5.0% (3/60)      57.1% (4/7)*
claimantName     60  23.3% (14/60)   97.8% (45/46)         1.7% (1/60)      83.3% (5/6)*
claimDate        60  23.3% (14/60)  100.0% (46/46)         0.0% (0/60)     100.0% (2/2)*
amount           60  21.7% (13/60)  100.0% (47/47)         0.0% (0/60)         n/a (0/0)
hospitalName     60  33.3% (20/60)  100.0% (40/40)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  38.3% (23/60)   94.6% (35/37)         3.3% (2/60)      71.4% (5/7)*
checkbox         60  25.0% (15/60)  100.0% (45/45)         0.0% (0/60)     100.0% (1/1)*
remarks          60   11.7% (7/60)  100.0% (53/53)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code: 0

## 9. Metrics: region miss

One field is LOW on most rows of two layout variants. The form-wide LOW rate moves much less than that field's own LOW rate.

```
$ python3 tools/run_demo.py metrics --scenario region_miss
Scenario: region_miss | seed 1 | documents: 60 | confidence rows: 480
Comparator: service (service comparator: exact, canonical, normalised -> HIGH; fuzzy and none -> LOW)
A correct row = primary equals ground truth exactly or canonically (never by the normalised tier).

Overall (every rate names its denominator)
metric                             value  formula                                 numerator / denominator
---------------------------------  -----  --------------------------------------  -----------------------
HIGH coverage                      82.5%  HIGH rows / all rows                    396 / 480
LOW rate (LOW coverage)            17.5%  LOW rows / all rows                     84 / 480
HIGH precision                     98.2%  HIGH-correct / HIGH rows                389 / 396
Escaped HIGH-wrong (of all rows)    1.5%  HIGH-wrong / all rows                   7 / 480
Escaped HIGH-wrong (of HIGH rows)   1.8%  HIGH-wrong / HIGH rows = 1 - precision  7 / 396
LOW error recall                   86.5%  LOW-wrong / all wrong rows              45 / 52
LOW false positive rate            46.4%  LOW-correct / LOW rows                  39 / 84
Review rows per caught error         1.9  LOW rows / LOW-wrong rows (derived)     84 / 45

Four outcomes: HIGH-correct 389 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 39 | caught error (LOW, primary wrong) 45
Accuracy: primary canonical 89.2% (428 / 480), exact 85.4%
Match types: exact 331 | canonical 48 | normalized 17 | fuzzy 43 | none 41
Blank cells: missing prediction 5.6% (23/413) of non-empty truth; invented value 1.5% (1/67) of blank truth
Data quality: documents with no validator output 0; cells where the validator is empty but the primary is not 1

Per field (LOW rate over the field's rows; the count is always next to the rate)
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60   15.0% (9/60)   94.1% (48/51)         5.0% (3/60)      57.1% (4/7)*
claimantName     60   10.0% (6/60)   96.3% (52/54)         3.3% (2/60)      66.7% (4/6)*
claimDate        60    8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (2/2)*
amount           60  40.0% (24/60)  100.0% (36/36)         0.0% (0/60)   100.0% (23/23)*
hospitalName     60  16.7% (10/60)  100.0% (50/50)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  21.7% (13/60)   95.7% (45/47)         3.3% (2/60)      71.4% (5/7)*
checkbox         60  18.3% (11/60)  100.0% (49/49)         0.0% (0/60)     100.0% (1/1)*
remarks          60   10.0% (6/60)  100.0% (54/54)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)
```

Exit code: 0

## 10. Economics: the page 5 worked example

The ILLUSTRATIVE rates of page 5 give totals 24,000 / 21,000 / 21,000 and a break-even cost of a wrong value of 4.

```
$ python3 tools/run_demo.py economics --source worked-example
ECONOMICS (ILLUSTRATIVE): ILLUSTRATIVE AND FICTIONAL. None of these numbers is a repository fact, a target or a recommendation. They exist only to make the arithmetic runnable. The real values (minutes per cell, cost of a wrong value, volumes, reviewer capacity) must come from the business owner. Costs are in invented 'cost units'.

parameter                         value
--------------------------------  -----
weeks_per_period                      4
documents_per_week                  500
fields_per_document                  50
minutes_per_reviewed_cell           1.0
cost_per_reviewer_hour             30.0
cost_per_wrong_value               10.0
share_of_wrong_fixed_by_reviewer    1.0
productive_hours_per_reviewer     140.0
reviewers_available                   1
Rows per period N = weeks x documents per week x fields per document = 100,000

Rates (not measured): ILLUSTRATIVE rates for a lenient comparator (A), a strict comparator (B) and an improved validator (C). Invented to match the shape of page 5; not measured.
option  meaning             LOW rate  escaped HIGH-wrong rate (of all rows)
------  ------------------  --------  -------------------------------------
A       lenient comparator      8.0%                                  2.00%
B       strict comparator      12.0%                                  1.50%
C       improved validator      4.0%                                  1.90%

quantity                                 A       B       C  B minus A  C minus A
----------------------------------  ------  ------  ------  ---------  ---------
Review rows per period               8,000  12,000   4,000     +4,000     -4,000
Review hours per period              133.3   200.0    66.7      +66.7      -66.7
Reviewers needed                      0.95    1.43    0.48      +0.48      -0.48
Feasible with 1 reviewer(s)            yes      NO     yes
Review cost                          4,000   6,000   2,000     +2,000     -2,000
Wrong values reaching the consumer   2,000   1,500   1,900       -500       -100
Downstream cost                     20,000  15,000  19,000     -5,000     -1,000
TOTAL cost                          24,000  21,000  21,000     -3,000     -3,000

Break-even cost of a wrong value c* = extra review cost 2,000 / wrong values avoided 500 = 4.00 units (strict B wins above it, lenient A wins below it; assumed c = 10.0).
Break-even minutes per reviewed cell m* = 2.50 (strict B wins below it; assumed m = 1.0).
Option C (a better reader) costs 21,000 against A 24,000 and B 21,000 with 66.7 review hours: improving a reader shifts the whole trade-off, moving the comparator only slides along it.
Capacity can overrule money: if reviewers needed exceed reviewers available, the option is not feasible.

Sensitivity (ILLUSTRATIVE): cost of one wrong value c; other parameters as above
cost_per_wrong_value  total A  total B  cheaper
--------------------  -------  -------  ----------------
                   2    8,000    9,000  A by 1,000
                   4   12,000   12,000  tie (break-even)
                   4   12,000   12,000  tie (break-even)
                  10   24,000   21,000  B by 3,000
                  25   54,000   43,500  B by 10,500

Sensitivity (ILLUSTRATIVE): minutes per reviewed cell m; other parameters as above
minutes_per_reviewed_cell  total A  total B  cheaper
-------------------------  -------  -------  ----------------
                      0.5   22,000   18,000  B by 4,000
                        1   24,000   21,000  B by 3,000
                        2   28,000   27,000  B by 1,000
                      2.5   30,000   30,000  tie (break-even)
                        4   36,000   39,000  A by 3,000

Reading: the repository measures the rates; the business owner supplies m, h, c, q and capacity. Replace every ILLUSTRATIVE value before drawing a conclusion.
```

Exit code: 0

## 11. Economics: measured rates, lenient vs strict comparator

Same cells, two comparators. Under ILLUSTRATIVE parameters the decision flips at the printed break-even values: change them and the answer changes.

```
$ python3 tools/run_demo.py economics
ECONOMICS (ILLUSTRATIVE): ILLUSTRATIVE AND FICTIONAL. None of these numbers is a repository fact, a target or a recommendation. They exist only to make the arithmetic runnable. The real values (minutes per cell, cost of a wrong value, volumes, reviewer capacity) must come from the business owner. Costs are in invented 'cost units'.

parameter                         value
--------------------------------  -----
weeks_per_period                      4
documents_per_week                  500
fields_per_document                  50
minutes_per_reviewed_cell           1.0
cost_per_reviewer_hour             30.0
cost_per_wrong_value               10.0
share_of_wrong_fixed_by_reviewer    1.0
productive_hours_per_reviewer     140.0
reviewers_available                   1
Rows per period N = weeks x documents per week x fields per document = 100,000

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

Sensitivity (ILLUSTRATIVE): minutes per reviewed cell m; other parameters as above
minutes_per_reviewed_cell  total A  total B  cheaper
-------------------------  -------  -------  ----------------
                      0.5   23,316   14,757  B by 8,559
                        1   26,493   19,097  B by 7,396
                        2   32,847   27,778  B by 5,069
                      2.5   36,024   32,118  B by 3,906
                        4   45,556   45,139  B by 417
                     4.18   46,694   46,694  tie (break-even)

Reading: the repository measures the rates; the business owner supplies m, h, c, q and capacity. Replace every ILLUSTRATIVE value before drawing a conclusion.
```

Exit code: 0

## 12. Gate: baseline (condition gates and ILLUSTRATIVE business thresholds)

The verified absolute gates, pooled over 3 repeats.

```
$ python3 tools/run_demo.py gate
Scenario: baseline | comparator: service | repeats: 3 (seeds 101..103) | documents per repeat: 60

Condition gates (VERIFIED defaults of the condition-summary tool; counts pooled over repeats)
gate                          value       limit  status  rule
--------------------------  -------  ----------  ------  ----------------------------------------------
minimum_repeats                   3        >= 3  PASS    need the required number of repeats
mean_canonical_accuracy      92.99%   >= 90.00%  PASS    pooled canonical accuracy
minimum_canonical_accuracy   92.29%   >= 87.00%  PASS    worst single repeat
canonical_accuracy_range      1.25%    <= 3.00%  PASS    max minus min over repeats
high_precision               97.69%   >= 96.00%  PASS    pooled HIGH-correct / HIGH rows
escaped_high_wrong            2.01%    <= 4.00%  PASS    pooled HIGH-wrong / all rows
low_error_recall             71.29%   >= 20.00%  PASS    pooled LOW-wrong / all wrong rows
missing_validator_output          0        <= 0  PASS    documents where the validator returned nothing
confidence_coverage         100.00%  >= 100.00%  PASS    rows with a label / rows scored
max_latency_mean_s              n/a         n/a  SKIP    not simulated in this demo
max_retry_total_mean            n/a         n/a  SKIP    not simulated in this demo
all_repeats_finished            n/a         n/a  SKIP    not simulated in this demo
Condition status: eligible

Business thresholds (ILLUSTRATIVE: an owner decision; the repository sets none)
gate                                                                       value      limit  status  rule
-------------------------------------------  -----------------------------------  ---------  ------  --------------------------------------
low_rate_form_wide (ILLUSTRATIVE)                                         12.71%  <= 20.00%  PASS    LOW rows / all rows of the form
escaped_high_wrong_form_wide (ILLUSTRATIVE)                                2.01%   <= 4.00%  PASS    HIGH-wrong rows / all rows of the form
low_rate_per_field (ILLUSTRATIVE)            23.89% (diagnosisText, 43/180 rows)  <= 30.00%  PASS    LOW rows / field rows, per field
Business view (ILLUSTRATIVE): PASS
```

Exit code: 0

## 13. Gate: shared bias

Blocked on HIGH precision and escaped HIGH-wrong.

```
$ python3 tools/run_demo.py gate --scenario shared_bias
Scenario: shared_bias | comparator: service | repeats: 3 (seeds 101..103) | documents per repeat: 60

Condition gates (VERIFIED defaults of the condition-summary tool; counts pooled over repeats)
gate                          value       limit  status  rule
--------------------------  -------  ----------  ------  ----------------------------------------------
minimum_repeats                   3        >= 3  PASS    need the required number of repeats
mean_canonical_accuracy      90.62%   >= 90.00%  PASS    pooled canonical accuracy
minimum_canonical_accuracy   89.79%   >= 87.00%  PASS    worst single repeat
canonical_accuracy_range      1.46%    <= 3.00%  PASS    max minus min over repeats
high_precision               94.77%   >= 96.00%  FAIL    pooled HIGH-correct / HIGH rows
escaped_high_wrong            4.58%    <= 4.00%  FAIL    pooled HIGH-wrong / all rows
low_error_recall             51.11%   >= 20.00%  PASS    pooled LOW-wrong / all wrong rows
missing_validator_output          0        <= 0  PASS    documents where the validator returned nothing
confidence_coverage         100.00%  >= 100.00%  PASS    rows with a label / rows scored
max_latency_mean_s              n/a         n/a  SKIP    not simulated in this demo
max_retry_total_mean            n/a         n/a  SKIP    not simulated in this demo
all_repeats_finished            n/a         n/a  SKIP    not simulated in this demo
Condition status: blocked

Business thresholds (ILLUSTRATIVE: an owner decision; the repository sets none)
gate                                                                      value      limit  status  rule
-------------------------------------------  ----------------------------------  ---------  ------  --------------------------------------
low_rate_form_wide (ILLUSTRATIVE)                                        12.29%  <= 20.00%  PASS    LOW rows / all rows of the form
escaped_high_wrong_form_wide (ILLUSTRATIVE)                               4.58%   <= 4.00%  FAIL    HIGH-wrong rows / all rows of the form
low_rate_per_field (ILLUSTRATIVE)            21.11% (hospitalName, 38/180 rows)  <= 30.00%  PASS    LOW rows / field rows, per field
Business view (ILLUSTRATIVE): FAIL
```

Exit code: 1

## 14. Gate: truncated validator

Blocked: documents with no validator output are a gate of their own.

```
$ python3 tools/run_demo.py gate --scenario truncated_validator
Scenario: truncated_validator | comparator: service | repeats: 3 (seeds 101..103) | documents per repeat: 60

Condition gates (VERIFIED defaults of the condition-summary tool; counts pooled over repeats)
gate                          value       limit  status  rule
--------------------------  -------  ----------  ------  ----------------------------------------------
minimum_repeats                   3        >= 3  PASS    need the required number of repeats
mean_canonical_accuracy      92.99%   >= 90.00%  PASS    pooled canonical accuracy
minimum_canonical_accuracy   92.29%   >= 87.00%  PASS    worst single repeat
canonical_accuracy_range      1.25%    <= 3.00%  PASS    max minus min over repeats
high_precision               97.77%   >= 96.00%  PASS    pooled HIGH-correct / HIGH rows
escaped_high_wrong            1.60%    <= 4.00%  PASS    pooled HIGH-wrong / all rows
low_error_recall             77.23%   >= 20.00%  PASS    pooled LOW-wrong / all wrong rows
missing_validator_output         24        <= 0  FAIL    documents where the validator returned nothing
confidence_coverage         100.00%  >= 100.00%  PASS    rows with a label / rows scored
max_latency_mean_s              n/a         n/a  SKIP    not simulated in this demo
max_retry_total_mean            n/a         n/a  SKIP    not simulated in this demo
all_repeats_finished            n/a         n/a  SKIP    not simulated in this demo
Condition status: blocked

Business thresholds (ILLUSTRATIVE: an owner decision; the repository sets none)
gate                                                                       value      limit  status  rule
-------------------------------------------  -----------------------------------  ---------  ------  ----------------------------------------------------------------------
low_rate_form_wide (ILLUSTRATIVE)                                         28.33%  <= 20.00%  FAIL    LOW rows / all rows of the form
escaped_high_wrong_form_wide (ILLUSTRATIVE)                                1.60%   <= 4.00%  PASS    HIGH-wrong rows / all rows of the form
low_rate_per_field (ILLUSTRATIVE)            43.89% (diagnosisText, 79/180 rows)  <= 30.00%  FAIL    LOW rows / field rows, per field; failing: diagnosisText, hospitalName
Business view (ILLUSTRATIVE): FAIL
```

Exit code: 1

## 15. A/B: A/A check (baseline against itself)

The honest first test: no change, so the verdict must not be PASS. INCONCLUSIVE, with the noise band printed.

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

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
accuracy_not_lower                93.61%            >= 92.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 1.25 pts
high_precision_not_lower          98.56%            >= 97.37% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.71 pts
escaped_high_wrong_not_higher      1.25%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
blank_false_positives_not_higher   4.98%             <= 8.96% (worst baseline)  PASS    violation 0.00 pts, baseline spread 7.46 pts
high_coverage_drop                86.88%    >= 84.88% (worst baseline - 2 pts)  PASS    violation 0.00 pts, baseline spread 0.83 pts
overall_delta                     93.61%  >= 92.79% (pooled baseline -0.2 pts)  PASS    violation 0.00 pts, baseline spread 1.25 pts
target recall not lost               n/a                                   n/a  SKIP    not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP    not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP    not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP    not simulated in this demo

VERDICT: INCONCLUSIVE
- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 3

## 16. A/B: stronger validator

Target LOW rate improved beyond the noise band and no gate fails: PASS (not approval).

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

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
accuracy_not_lower                93.61%            >= 92.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 1.25 pts
high_precision_not_lower          98.64%            >= 97.37% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.71 pts
escaped_high_wrong_not_higher      1.25%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
blank_false_positives_not_higher   4.98%             <= 8.96% (worst baseline)  PASS    violation 0.00 pts, baseline spread 7.46 pts
high_coverage_drop                92.08%    >= 84.88% (worst baseline - 2 pts)  PASS    violation 0.00 pts, baseline spread 0.83 pts
overall_delta                     93.61%  >= 92.79% (pooled baseline -0.2 pts)  PASS    violation 0.00 pts, baseline spread 1.25 pts
target recall not lost               n/a                                   n/a  SKIP    not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP    not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP    not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP    not simulated in this demo

VERDICT: PASS
- every modelled gate passed and target 'low_rate' improved beyond the noise band. A PASS here is not approval: latency, retries and the per-document check are not modelled.
```

Exit code: 0

## 17. A/B: stronger validator, first pass only (1 + 1)

One repeat per side: the spread is unknown, so the verdict cannot be PASS or FAIL.

```
$ python3 tools/run_demo.py ab --candidate stronger_validator --repeats 1
A/B: baseline 'baseline' (seeds 101..101) vs candidate 'stronger_validator' (seeds 201..201) | 60 documents x 8 fields per repeat | target: low_rate
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.7%     12.7%     0.00 pts      7.5%      7.5%         7.5%
HIGH precision                       97.4%     97.4%     0.00 pts     99.1%     99.1%        99.1%
Escaped HIGH-wrong (of all rows)      2.3%      2.3%     0.00 pts      0.8%      0.8%         0.8%
LOW error recall                     64.5%     64.5%     0.00 pts     86.2%     86.2%        86.2%
LOW false positive rate              67.2%     67.2%     0.00 pts     30.6%     30.6%        30.6%
Primary accuracy                     93.5%     93.5%     0.00 pts     94.0%     94.0%        94.0%

Target 'low_rate': improved

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
accuracy_not_lower                93.96%            >= 93.54% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.00 pts
high_precision_not_lower          99.10%            >= 97.37% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.00 pts
escaped_high_wrong_not_higher      0.83%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.00 pts
blank_false_positives_not_higher   8.96%             <= 1.49% (worst baseline)  FAIL    violation 7.46 pts, baseline spread 0.00 pts
high_coverage_drop                92.50%    >= 85.29% (worst baseline - 2 pts)  PASS    violation 0.00 pts, baseline spread 0.00 pts
overall_delta                     93.96%  >= 93.34% (pooled baseline -0.2 pts)  PASS    violation 0.00 pts, baseline spread 0.00 pts
target recall not lost               n/a                                   n/a  SKIP    not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP    not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP    not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP    not simulated in this demo

VERDICT: INCONCLUSIVE
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE with care: a gate looks violated (blank_false_positives_not_higher); one repeat cannot separate that from noise, so check it in the 3 + 3 run.
```

Exit code: 3

## 18. A/B: stricter comparator (target: escaped HIGH-wrong)

The target improves, but HIGH coverage drops by more than 2 points: FAIL. Rule: another lever, or the owner accepts the trade-off in writing.

```
$ python3 tools/run_demo.py ab --candidate stricter_comparator --target escaped_high_wrong
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'stricter_comparator' (seeds 201..203) | 60 documents x 8 fields per repeat | target: escaped_high_wrong
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts     16.9%     17.5%        17.2%
HIGH precision                       97.4%     98.1%     0.71 pts     99.0%    100.0%        99.5%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.0%      0.8%         0.4%
LOW error recall                     64.5%     78.4%    13.86 pts     87.5%    100.0%        93.5%
LOW false positive rate              54.0%     67.2%    13.24 pts     63.1%     67.1%        65.2%
Primary accuracy                     92.3%     93.5%     1.25 pts     93.3%     94.0%        93.6%

Target 'escaped_high_wrong': improved

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
accuracy_not_lower                93.61%            >= 92.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 1.25 pts
high_precision_not_lower          99.50%            >= 97.37% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.71 pts
escaped_high_wrong_not_higher      0.42%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
blank_false_positives_not_higher   4.98%             <= 8.96% (worst baseline)  PASS    violation 0.00 pts, baseline spread 7.46 pts
high_coverage_drop                82.85%    >= 84.88% (worst baseline - 2 pts)  FAIL    violation 2.03 pts, baseline spread 0.83 pts
overall_delta                     93.61%  >= 92.79% (pooled baseline -0.2 pts)  PASS    violation 0.00 pts, baseline spread 1.25 pts
target recall not lost               n/a                                   n/a  SKIP    not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP    not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP    not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP    not simulated in this demo

Warning: the two sides use different comparators (service vs experiment): this is a deliberate trade-off experiment, not a like-for-like run (page 3: do not compare labels across comparators).
VERDICT: FAIL
- gate failed beyond the baseline spread: high_coverage_drop. Rule: choose another lever, or the owner accepts the trade-off in writing.
```

Exit code: 1

## 19. A/B: shared bias (target: escaped HIGH-wrong)

Worse beyond the noise band, with several gates failing.

```
$ python3 tools/run_demo.py ab --candidate shared_bias --target escaped_high_wrong
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'shared_bias' (seeds 201..203) | 60 documents x 8 fields per repeat | target: escaped_high_wrong
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts     12.3%     14.4%        13.1%
HIGH precision                       97.4%     98.1%     0.71 pts     94.0%     96.8%        95.6%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      2.7%      5.2%         3.8%
LOW error recall                     64.5%     78.4%    13.86 pts     44.4%     69.0%        57.0%
LOW false positive rate              54.0%     67.2%    13.24 pts     58.0%     66.7%        61.2%
Primary accuracy                     92.3%     93.5%     1.25 pts     90.6%     91.5%        91.1%

Target 'escaped_high_wrong': worse

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status        detail
--------------------------------  ------  ------------------------------------  ------------  --------------------------------------------
accuracy_not_lower                91.11%            >= 92.29% (worst baseline)  WITHIN_NOISE  violation 1.18 pts, baseline spread 1.25 pts
high_precision_not_lower          95.61%            >= 97.37% (worst baseline)  FAIL          violation 1.77 pts, baseline spread 0.71 pts
escaped_high_wrong_not_higher      3.82%             <= 2.29% (worst baseline)  FAIL          violation 1.53 pts, baseline spread 0.62 pts
blank_false_positives_not_higher   4.98%             <= 8.96% (worst baseline)  PASS          violation 0.00 pts, baseline spread 7.46 pts
high_coverage_drop                86.94%    >= 84.88% (worst baseline - 2 pts)  PASS          violation 0.00 pts, baseline spread 0.83 pts
overall_delta                     91.11%  >= 92.79% (pooled baseline -0.2 pts)  FAIL          violation 1.68 pts, baseline spread 1.25 pts
target recall not lost               n/a                                   n/a  SKIP          not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP          not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP          not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP          not simulated in this demo

VERDICT: FAIL
- gate failed beyond the baseline spread: high_precision_not_lower, escaped_high_wrong_not_higher, overall_delta. Rule: choose another lever, or the owner accepts the trade-off in writing.
- target 'escaped_high_wrong' is worse and the bands do not overlap. Rule: a worse target is a failure.
- gate violation within the baseline spread: accuracy_not_lower. Rule: within noise is not a verdict; measure more.
```

Exit code: 1

## 20. A/B: normalisation fix (target: escaped HIGH-wrong)

Format noise removed from both lanes: fewer values agree only after the normalised tier.

```
$ python3 tools/run_demo.py ab --candidate normalisation_fix --target escaped_high_wrong
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'normalisation_fix' (seeds 201..203) | 60 documents x 8 fields per repeat | target: escaped_high_wrong
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts      9.6%     12.3%        10.7%
HIGH precision                       97.4%     98.1%     0.71 pts     99.1%     99.5%        99.4%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.4%      0.8%         0.6%
LOW error recall                     64.5%     78.4%    13.86 pts     81.8%     93.1%        89.6%
LOW false positive rate              54.0%     67.2%    13.24 pts     51.0%     60.9%        55.2%
Primary accuracy                     92.3%     93.5%     1.25 pts     94.0%     95.4%        94.7%

Target 'escaped_high_wrong': improved

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  --------------------------------------------
accuracy_not_lower                94.65%            >= 92.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 1.25 pts
high_precision_not_lower          99.38%            >= 97.37% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.71 pts
escaped_high_wrong_not_higher      0.56%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
blank_false_positives_not_higher   4.98%             <= 8.96% (worst baseline)  PASS    violation 0.00 pts, baseline spread 7.46 pts
high_coverage_drop                89.31%    >= 84.88% (worst baseline - 2 pts)  PASS    violation 0.00 pts, baseline spread 0.83 pts
overall_delta                     94.65%  >= 92.79% (pooled baseline -0.2 pts)  PASS    violation 0.00 pts, baseline spread 1.25 pts
target recall not lost               n/a                                   n/a  SKIP    not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP    not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP    not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP    not simulated in this demo

VERDICT: PASS
- every modelled gate passed and target 'escaped_high_wrong' improved beyond the noise band. A PASS here is not approval: latency, retries and the per-document check are not modelled.
```

Exit code: 0

## 21. A/B: truncated validator

LOW rate worse, HIGH coverage drop beyond the limit: FAIL.

```
$ python3 tools/run_demo.py ab --candidate truncated_validator
A/B: baseline 'baseline' (seeds 101..103) vs candidate 'truncated_validator' (seeds 201..203) | 60 documents x 8 fields per repeat | target: low_rate
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band (min to max over repeats)
metric                            base min  base max  base spread  cand min  cand max  cand pooled
--------------------------------  --------  --------  -----------  --------  --------  -----------
LOW rate                             12.3%     13.1%     0.83 pts     30.6%     34.8%        32.4%
HIGH precision                       97.4%     98.1%     0.71 pts     97.3%     99.4%        98.7%
Escaped HIGH-wrong (of all rows)      1.7%      2.3%     0.62 pts      0.4%      1.9%         0.9%
LOW error recall                     64.5%     78.4%    13.86 pts     71.9%     93.5%        85.9%
LOW false positive rate              54.0%     67.2%    13.24 pts     82.2%     84.4%        83.0%
Primary accuracy                     92.3%     93.5%     1.25 pts     93.3%     94.0%        93.6%

Target 'low_rate': worse

Candidate gates (against the WORST baseline run; a violation inside the baseline spread is WITHIN_NOISE)
gate                               value                                 limit  status  detail
--------------------------------  ------  ------------------------------------  ------  ---------------------------------------------
accuracy_not_lower                93.61%            >= 92.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 1.25 pts
high_precision_not_lower          98.67%            >= 97.37% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.71 pts
escaped_high_wrong_not_higher      0.90%             <= 2.29% (worst baseline)  PASS    violation 0.00 pts, baseline spread 0.62 pts
blank_false_positives_not_higher   4.98%             <= 8.96% (worst baseline)  PASS    violation 0.00 pts, baseline spread 7.46 pts
high_coverage_drop                67.64%    >= 84.88% (worst baseline - 2 pts)  FAIL    violation 17.24 pts, baseline spread 0.83 pts
overall_delta                     93.61%  >= 92.79% (pooled baseline -0.2 pts)  PASS    violation 0.00 pts, baseline spread 1.25 pts
target recall not lost               n/a                                   n/a  SKIP    not simulated in this demo
p95 latency at most +25 percent      n/a                                   n/a  SKIP    not simulated in this demo
retries at most 5 percent            n/a                                   n/a  SKIP    not simulated in this demo
no failed documents                  n/a                                   n/a  SKIP    not simulated in this demo

VERDICT: FAIL
- gate failed beyond the baseline spread: high_coverage_drop. Rule: choose another lever, or the owner accepts the trade-off in writing.
- target 'low_rate' is worse and the bands do not overlap. Rule: a worse target is a failure.
```

Exit code: 1

## 22. Traps: form-wide denominator and tiny n

Trap 1: form-wide PASS next to a field FAIL. Trap 2: 3 of 3 LOW is 100 percent on 3 rows, and the 95 percent interval is wide.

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
field          rows       LOW rate  HIGH precision  escaped HIGH-wrong  LOW error recall
-------------  ----  -------------  --------------  ------------------  ----------------
policyNo         60   15.0% (9/60)   94.1% (48/51)         5.0% (3/60)      57.1% (4/7)*
claimantName     60   10.0% (6/60)   96.3% (52/54)         3.3% (2/60)      66.7% (4/6)*
claimDate        60    8.3% (5/60)  100.0% (55/55)         0.0% (0/60)     100.0% (2/2)*
amount           60  40.0% (24/60)  100.0% (36/36)         0.0% (0/60)   100.0% (23/23)*
hospitalName     60  16.7% (10/60)  100.0% (50/50)         0.0% (0/60)     100.0% (2/2)*
diagnosisText    60  21.7% (13/60)   95.7% (45/47)         3.3% (2/60)      71.4% (5/7)*
checkbox         60  18.3% (11/60)  100.0% (49/49)         0.0% (0/60)     100.0% (1/1)*
remarks          60   10.0% (6/60)  100.0% (54/54)         0.0% (0/60)     100.0% (4/4)*
* denominator below 30: directional only (the limit 30 is an ILLUSTRATIVE demo choice)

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

Exit code: 0

## 23. Data files are reproducible

The generator reproduces data/ exactly.

```
$ python3 tools/generate_data.py --check
PASS: data/ is up to date
```

Exit code: 0

## 24. Score the generated cells file

Same numbers as the baseline metrics above: the CSV holds every cell of the baseline, seed 1.

```
$ python3 tools/run_demo.py metrics --cells-csv data/baseline_cells.csv
Scenario: (from file) | cells file data/baseline_cells.csv | documents: 60 | confidence rows: 480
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

Exit code: 0
