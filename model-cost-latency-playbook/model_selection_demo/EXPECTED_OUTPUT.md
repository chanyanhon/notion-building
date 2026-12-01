# Expected output

Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below and writes this file). All commands run from the `model_selection_demo/` folder. Seeds are fixed and nothing depends on the date, so the output is the same on any day. Every model, number, price and latency is SIMULATION (prices and costs ILLUSTRATIVE). A non-zero exit code is part of the lesson (1 FAIL, NOT_COMPARABLE, BLOCKED or no candidate passes; 3 INCONCLUSIVE or UNAVAILABLE) and is shown under each block.

## 1. The invented catalogue

Six invented models, no real name. No column wins every axis: M1 is cheap and fast but weaker on handwriting, M4 is slow and expensive, M5 is the most accurate at low effort, M2 is cheap and unstable, M6 is weak on blank boxes.

```
$ python3 tools/run_demo.py catalogue
Model catalogue (invented M1..M6)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Model  API id        Acc*  Consist.  Lat s mean/sd*  Price in/out  Transient  Efforts
-----  -----------  -----  --------  --------------  ------------  ---------  ---------------
M1     gx-m1        93.7%      0.93             6/2     0.13/0.52       0.5%  none
M2     rx-small-m2  87.8%      0.55             9/4      0.35/1.7       1.0%  low/medium/high
M3     rx.3-m3      96.2%      0.95            14/4       1.2/6.0       0.5%  low/medium/high
M4     rx.4-m4      95.9%      0.80           40/15      9.0/45.0       3.0%  low/medium/high
M5     rz-m5        97.4%      0.95            12/4       1.3/6.5       1.0%  low/medium/high
M6     sx-m6        89.8%      0.85            10/3      2.8/11.0       0.5%  none

  M1: cheap JSON-mode reader: fast, good on print, weaker on handwriting
  M2: cheap small reasoning: unstable, fills blank boxes with defaults
  M3: mid reasoning, stable: accurate, mid latency, mid price
  M4: premium reasoning: accurate but slow, expensive, more transient errors
  M5: newest generation: best at low effort; its prefix is missing in a stale table
  M6: older default-family model: no effort, mid price, weak on blanks

* accuracy is the weighted mean over the 20-field layout at the reference profile (effort low for the reasoning models);
  latency is for a whole-page call at that profile; prices are ILLUSTRATIVE per 1M tokens (input/output).

Accuracy per field class (reference profile):
Class        Fields     M1     M2     M3     M4     M5     M6
-----------  ------  -----  -----  -----  -----  -----  -----
printed           8  97.0%  95.0%  98.5%  98.5%  99.0%  94.0%
number            5  95.0%  92.0%  97.0%  97.0%  98.0%  92.0%
handwritten       4  86.0%  80.0%  90.0%  90.0%  93.0%  82.0%
blank_box         3  93.0%  72.0%  97.0%  95.0%  98.0%  85.0%

Tokens per call kind (ILLUSTRATIVE, input/output; reasoning tokens are added to the output): whole_page 2600/1400, region 900/250, bbox 1400/200
```

Exit code: 0

## 2. Routing audit with the current prefix table

A config test: every reasoning-capable model must route to the reasoning family. Exit 0.

```
$ python3 tools/run_demo.py audit
Routing audit against the current prefix table
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Model  API id       Family     Check
-----  -----------  ---------  -----
M1     gx-m1        jsonmode   ok
M2     rx-small-m2  reasoning  ok
M3     rx.3-m3      reasoning  ok
M4     rx.4-m4      reasoning  ok
M5     rz-m5        reasoning  ok
M6     sx-m6        default    ok

every reasoning-capable model routes to the reasoning family
```

Exit code: 0

## 3. Routing audit with the stale table

The newest generation's prefix is missing: M5 silently becomes the default family. The audit turns that into exit code 1.

```
$ python3 tools/run_demo.py audit --stale
Routing audit against the STALE (rz missing) prefix table
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Model  API id       Family     Check
-----  -----------  ---------  -------------------------
M1     gx-m1        jsonmode   ok
M2     rx-small-m2  reasoning  ok
M3     rx.3-m3      reasoning  ok
M4     rx.4-m4      reasoning  ok
M5     rz-m5        default    WRONG: expected reasoning
M6     sx-m6        default    ok

1 model(s) route to the wrong family
```

Exit code: 1

## 4. What one call sends: reasoning family (M5, effort low)

Effort and a completion budget are sent; temperature is omitted.

```
$ python3 tools/run_demo.py route --model rz-m5 --effort low
Routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        reasoning   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    create_json_schema_strict
sent:          reasoning_effort=low, max_completion_tokens=8000, response_format=json_schema(strict)
NOT sent:      temperature
effort sent:   low
budget:        8000
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, rz, ro1, ro3
```

Exit code: 0

## 5. What one call sends: stale table

Same call, same intent, different wire: no effort, no budget, temperature sent. Nothing raises.

```
$ python3 tools/run_demo.py route --model rz-m5 --effort low --stale
Routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        default   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    parse
sent:          temperature=0.0, response_format=typed parse
NOT sent:      reasoning_effort, max_completion_tokens
effort sent:   none
budget:        n/a (no completion budget for this family)
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, ro1, ro3
```

Exit code: 0

## 6. Calls, cost and latency of a profile with a second lane

Calls per document = primary + secondary + validator + secondary validator + bbox. The slowest path sets the latency (overlap); serial latency is shown for contrast. Cost is ILLUSTRATIVE.

```
$ python3 tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1
Calls, cost and latency of a profile (form form_x: whole-document lane A plus 5 focused crops; routing table: current)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Role                 Model:effort sent  Family     Kind        Calls  Cost/call  Cost/doc  Lat s/call
-------------------  -----------------  ---------  ----------  -----  ---------  --------  ----------
primary              M3:low             reasoning  whole_page  1        0.01692   0.01692        14.0
validator            M5:low             reasoning  whole_page  1        0.01768   0.01768        12.0
secondary            M3:low             reasoning  region      5        0.00798   0.03990         7.7
secondary_validator  M5:low             reasoning  region      5        0.00800   0.03998         6.6
bbox                 M1                 jsonmode   bbox        1        0.00029   0.00029         2.4

calls per document = primary 1 + secondary 5 + validator 1 + secondary_validator 5 + bbox 1 = 13
expected attempts per document (retries included) = 13.10  [1 + p + p^2 per call, 3 attempts]
cost per document (ILLUSTRATIVE) = 0.11476   per 1000 documents = 114.76
latency, lanes and validators OVERLAPPED:   mean 19.4 s   p95 25.2 s
latency if everything ran SERIALLY:         mean 37.1 s   p95 45.0 s
limiter ceiling of ONE process at 60 requests/min: 4.58 documents/min (each attempt takes one token; the deployed value is not known)
```

Exit code: 0

## 7. A scan reviewed in two halves

form_s has no second lane and 2 bbox calls per scan.

```
$ python3 tools/run_demo.py calc --form form_s --primary M3:low --validator M5:low --bbox M1
Calls, cost and latency of a profile (form form_s: 6 regions, no lane B, an A3-style scan reviewed in two halves; routing table: current)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Role       Model:effort sent  Family     Kind    Calls  Cost/call  Cost/doc  Lat s/call
---------  -----------------  ---------  ------  -----  ---------  --------  ----------
primary    M3:low             reasoning  region  6        0.00798   0.04788         7.7
validator  M5:low             reasoning  region  6        0.00800   0.04797         6.6
bbox       M1                 jsonmode   bbox    2        0.00029   0.00057         2.4

calls per document = primary 6 + secondary 0 + validator 6 + secondary_validator 0 + bbox 2 = 14
expected attempts per document (retries included) = 14.10  [1 + p + p^2 per call, 3 attempts]
cost per document (ILLUSTRATIVE) = 0.09642   per 1000 documents = 96.42
latency, lanes and validators OVERLAPPED:   mean 19.9 s   p95 24.7 s
latency if everything ran SERIALLY:         mean 38.6 s   p95 46.2 s
limiter ceiling of ONE process at 60 requests/min: 4.26 documents/min (each attempt takes one token; the deployed value is not known)
```

Exit code: 0

## 8. Bbox model in the reasoning family

Same profile with the bbox model M5 under the current table: bbox calls drop to 0 and a note says why. No error anywhere.

```
$ python3 tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M5:low
Calls, cost and latency of a profile (form form_x: whole-document lane A plus 5 focused crops; routing table: current)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Role                 Model:effort sent  Family     Kind        Calls  Cost/call  Cost/doc  Lat s/call
-------------------  -----------------  ---------  ----------  -----  ---------  --------  ----------
primary              M3:low             reasoning  whole_page  1        0.01692   0.01692        14.0
validator            M1                 jsonmode   whole_page  1        0.00107   0.00107         6.0
secondary            M3:low             reasoning  region      5        0.00798   0.03990         7.7
secondary_validator  M1                 jsonmode   region      5        0.00025   0.00123         3.3
bbox                 M5:low             reasoning  bbox        0        0.00832   0.00000         4.8

calls per document = primary 1 + secondary 5 + validator 1 + secondary_validator 5 + bbox 0 = 12
expected attempts per document (retries included) = 12.06  [1 + p + p^2 per call, 3 attempts]
cost per document (ILLUSTRATIVE) = 0.05912   per 1000 documents = 59.12
latency, lanes and validators OVERLAPPED:   mean 18.7 s   p95 24.1 s
latency if everything ran SERIALLY:         mean 27.0 s   p95 33.9 s
limiter ceiling of ONE process at 60 requests/min: 4.98 documents/min (each attempt takes one token; the deployed value is not known)
note: bbox: bbox model is in the reasoning family: detection is SKIPPED silently, no review images
```

Exit code: 0

## 9. Validator-only screening

Accuracy, stability (cells that change between repeats), retries, latency and ILLUSTRATIVE cost per model. M4 runs 2 repeats, as an expensive model did in the recorded study. Screening ranks candidates; it approves nothing.

```
$ python3 tools/run_demo.py screen --repeats-for M4=2
Validator-only screening: 40 documents, 3 repeats (cells per document: printed 8, number 5, handwritten 4, blank_box 3)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec    Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M1      none            3     93.6%     93.5%        12/800    84.6%      93.9%          3/120         5.9       10.0          1.07
M2:low  low             3     87.5%     90.0%       147/800    82.5%      70.8%          2/120         8.9       16.8          4.48
M3:low  low             3     96.8%     96.9%         9/800    91.7%      94.7%          0/120        13.7       20.8         16.92
M4:low  low             2     95.2%     95.0%        28/800    88.4%      95.4%           2/80        42.2       70.4        153.90
M5:low  low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M6      none            3     90.1%     90.6%        53/800    84.0%      84.4%          0/120         9.7       14.1         22.68

Accuracy is pooled over repeats (correct cells / cells x repeats); Majority is the per-cell majority of the repeats;
Inconsistent = cells whose reading changed between repeats (stability); cost per 1k documents is ILLUSTRATIVE (one whole-page call per document).
```

Exit code: 0

## 10. Effort screening: low, medium, high and NO effort sent

Higher effort costs latency and money for a small accuracy gain on this data; the last row is the provider default that a stale routing table would run.

```
$ python3 tools/run_demo.py screen --effort M5
Effort screening of M5 (validator-only, 40 documents)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec       Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
---------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M5:low     low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M5:medium  medium          3     97.1%     97.0%         8/800    94.0%      97.5%          0/120        17.6       25.8         28.73
M5:high    high            3     97.2%     97.1%         7/800    94.0%      97.5%          2/120        30.2       46.1         57.98
M5         NOT SENT        3     94.3%     94.2%        10/800    90.2%      95.6%          1/120        21.7       32.4         30.68

Accuracy is pooled over repeats (correct cells / cells x repeats); Majority is the per-cell majority of the repeats;
Inconsistent = cells whose reading changed between repeats (stability); cost per 1k documents is ILLUSTRATIVE (one whole-page call per document).

rule (ILLUSTRATIVE threshold 96.0%): accuracy at low 97.0% -> use low
```

Exit code: 0

## 11. Offline pairing and its check against full arms

Cheap prediction of LOW rate and escaped HIGH-wrong from saved outputs, then the same numbers from full arms with fresh noise. M3 as its own validator gives almost no LOW rows and the most escaped HIGH-wrong: two readers with the same blind spots.

```
$ python3 tools/run_demo.py pair --check
Offline pairing: saved primary outputs (M3:low) x saved validator-only outputs, 40 documents, 3 repeats
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Validator  LOW rate  HIGH cov.  HIGH prec.  Escaped HIGH-wrong  Primary only  Validator only  Both wrong  Rescue  Jaccard   phi
---------  --------  ---------  ----------  ------------------  ------------  --------------  ----------  ------  -------  ----
M1             8.3%      91.7%       99.5%          11 (0.46%)           133              58          20     74%     0.09  0.14
M2:low        13.8%      86.2%       99.4%          13 (0.54%)           267              46          32     59%     0.09  0.16
M3:low         0.8%      99.2%       97.2%          67 (2.79%)             9              10          68     13%     0.78  0.87
M5:low         5.9%      94.1%       99.8%           4 (0.17%)            68              73           5     94%     0.03  0.04
M6            11.2%      88.8%       99.5%          11 (0.46%)           201              42          36     54%     0.13  0.22

Cells: Primary only = false alarms (primary right, validator wrong -> LOW); Validator only = rescues (primary wrong, validator right);
Both wrong = shared errors (HIGH-wrong when the wrong values agree). Rescue = Validator only / primary errors.
Jaccard = both wrong / (all wrong in either); phi = correlation of the two correctness flags.

Prediction against full arms (fresh noise seeds 101..103, whole pipeline):
Validator  Predicted LOW  Full-arm LOW band  Full-arm pooled  Difference  Verdict
---------  -------------  -----------------  ---------------  ----------  ------------------------
M1                 8.33%     7.75% .. 9.12%            8.33%   +0.00 pts  within the full-arm band
M2:low            13.83%   12.50% .. 13.50%           12.88%   +0.96 pts  within the full-arm band
M3:low             0.83%     0.25% .. 0.62%            0.46%   +0.38 pts  within the full-arm band
M5:low             5.92%     6.00% .. 6.38%            6.17%   -0.25 pts  within the full-arm band
M6                11.17%   10.88% .. 11.38%           11.04%   +0.13 pts  within the full-arm band
Tolerance: the band widened by 0.5 point. A prediction inside the band is as good as the repeats allow; it is not approval.
```

Exit code: 0

## 12. Four-axis scorecard, gates and Pareto view

Gates against the worst baseline run, with WITHIN_NOISE for violations inside the baseline spread. M3 and M2 fail the precision and escaped-HIGH-wrong gates; M4 fails p95 and cost; exit 0 when at least one candidate passes.

```
$ python3 tools/run_demo.py select
Four-axis scorecard and gates: form form_w, primary M3:low, baseline validator M6, 3 repeat(s) per side
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Candidate (validator)  Valid. acc.  Unstable/1000  p95 s  Cost/doc  LOW rate  Esc. HIGH-wrong  Gates  Pareto
---------------------  -----------  -------------  -----  --------  --------  ---------------  -----  ---------------------------
M6 (baseline)                90.1%             66   20.9    0.0396     11.0%            0.46%  -      front
M1                           93.4%             15   21.0    0.0180      8.2%            0.50%  PASS   front
M2:low                       87.6%            184   21.2    0.0214     13.3%            0.79%  FAIL   dominated by M1
M3:low                       96.8%             11   21.8    0.0338      0.8%            2.75%  FAIL   front
M4:low                       95.0%             49   65.2    0.1708      7.2%            0.33%  FAIL   dominated by M3:low, M5:low
M5:low                       97.0%             10   21.2    0.0346      5.9%            0.12%  PASS   front

Axes: accuracy (validator accuracy), stability (cells that change between repeats per 1000), latency (document p95),
cost (ILLUSTRATIVE). Pareto: 'front' = no other candidate is at least as good on all four axes and better on one.

Gates against the WORST baseline run (pass / FAIL / noise = violation inside the baseline spread):
Gate                                M1  M2:low  M3:low  M4:low  M5:low
--------------------------------  ----  ------  ------  ------  ------
accuracy_not_lower                pass    pass    pass    pass    pass
high_precision_not_lower          pass    FAIL    FAIL    pass    pass
escaped_high_wrong_not_higher     pass    FAIL    FAIL    pass    pass
blank_false_positives_not_higher  pass    pass    pass    pass    pass
high_coverage_drop                pass    pass    pass    pass    pass
overall_delta                     pass    pass    pass    pass    pass
p95_increase                      pass    pass    pass    FAIL    pass
retry_rate                        pass    pass    pass    pass    pass
no_failed_documents               pass    pass    pass    pass    pass
cost_per_doc                      pass    pass    pass    FAIL    pass

Gates that did not pass:
  M2:low: high_precision_not_lower FAIL: value 99.09%, limit >= 99.44% [VERIFIED] (violation 0.35%, baseline spread 0.14%)
  M2:low: escaped_high_wrong_not_higher FAIL: value 0.79%, limit <= 0.50% [VERIFIED] (violation 0.29%, baseline spread 0.13%)
  M3:low: high_precision_not_lower FAIL: value 97.23%, limit >= 99.44% [VERIFIED] (violation 2.21%, baseline spread 0.14%)
  M3:low: escaped_high_wrong_not_higher FAIL: value 2.75%, limit <= 0.50% [VERIFIED] (violation 2.25%, baseline spread 0.13%)
  M4:low: p95_increase FAIL: value 65.2 s, limit <= 26.1 s [VERIFIED] (violation 39.1 s, baseline spread 1.7 s)
  M4:low: cost_per_doc FAIL: value 0.1708, limit <= 0.0515 [DEMO CHOICE] (violation 0.1193, baseline spread 0.0000)

Passing all gates: M1, M5:low
Passing and on the Pareto front: M1, M5:low
A gate pass is not approval: real jobs, per-document checks and UAT repeats are outside this demo.
```

Exit code: 0

## 13. Decision record

The template filled from the run: change, evidence, numbers, what is not covered, rollback, verification, and an explicit 'approval not given'.

```
$ python3 tools/run_demo.py decision
Decision record (template filled from the simulation; every number is SIMULATION)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Change:        validator M6 -> M5:low on form form_w (primary stays M3:low)
Evidence:      full arms, 3 repeats per side, seeded; scope: these invented documents only
Accuracy:      validator 90.1% -> 97.0%; primary accuracy unchanged by design
Routing:       LOW rate 11.0% -> 5.9%; HIGH precision 99.5% -> 99.9%; escaped HIGH-wrong 0.46% -> 0.12%
Latency:       p95 20.9 s -> 21.2 s (harness-style, document concurrency 1, no limiter)
Cost:          0.0396 -> 0.0346 per document (ILLUSTRATIVE prices)
Gates:         all passed (list in the select report); the cost gate is a DEMO CHOICE
Not covered:   real documents, provider variance by time of day, production limiter settings, per-document flips
Rollback:      revert the config copy and restore the pre-change backup of the deployed items (see the release package)
Verify after:  the model named in the call events equals the intended model (identity from logs, not from the config version)
Approval:      NOT given by this record
```

Exit code: 0

## 14. A/B: M5 as validator

Target LOW rate improves beyond the noise band and every modelled gate passes: PASS (not approval).

```
$ python3 tools/run_demo.py ab --candidate M5:low
A/B: baseline M6 against candidate M5:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: PASS   target: low_rate (improved)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%    5.50% .. 6.25%             5.88%
HIGH precision                              99.44% .. 99.58%            0.14%  99.87% .. 99.87%            99.87%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    0.12% .. 0.12%             0.12%
Primary accuracy                            96.88% .. 97.00%            0.12%  96.88% .. 97.00%            96.92%
Validator accuracy                          89.88% .. 90.38%            0.50%  96.50% .. 97.38%            96.96%
Latency p95 (s)                                 19.2 .. 20.9              1.7      20.6 .. 23.3              21.2
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.0346 .. 0.0346            0.0346

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             99.87%  >= 99.44%  PASS    VERIFIED
escaped_high_wrong_not_higher         0.12%   <= 0.50%  PASS    VERIFIED
blank_false_positives_not_higher      4.44%   <= 5.00%  PASS    VERIFIED
high_coverage_drop                   94.12%  >= 86.62%  PASS    VERIFIED
overall_delta                        96.92%  >= 96.72%  PASS    VERIFIED
p95_increase                         21.2 s  <= 26.1 s  PASS    VERIFIED
retry_rate                            0.42%   <= 5.00%  PASS    VERIFIED limit, DEMO definition
no_failed_documents                       0       == 0  PASS    VERIFIED rule, DEMO definition
cost_per_doc                         0.0346  <= 0.0515  PASS    DEMO CHOICE

- every modelled gate passed and target 'low_rate' improved beyond the noise band. A PASS here is not approval: real jobs, the per-document check and UAT repeats are outside the demo.
```

Exit code: 0

## 15. A/B: M3 as validator

The target improves but escaped HIGH-wrong rises far beyond the baseline spread: FAIL. A better LOW rate is not a better pipeline.

```
$ python3 tools/run_demo.py ab --candidate M3:low
A/B: baseline M6 against candidate M3:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: FAIL   target: low_rate (improved)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%    0.62% .. 1.00%             0.75%
HIGH precision                              99.44% .. 99.58%            0.14%  97.11% .. 97.47%            97.23%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    2.50% .. 2.88%             2.75%
Primary accuracy                            96.88% .. 97.00%            0.12%  96.88% .. 97.00%            96.92%
Validator accuracy                          89.88% .. 90.38%            0.50%  96.62% .. 97.00%            96.79%
Latency p95 (s)                                 19.2 .. 20.9              1.7      18.9 .. 24.8              21.8
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.0338 .. 0.0338            0.0338

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             97.23%  >= 99.44%  FAIL    VERIFIED
escaped_high_wrong_not_higher         2.75%   <= 0.50%  FAIL    VERIFIED
blank_false_positives_not_higher      4.44%   <= 5.00%  PASS    VERIFIED
high_coverage_drop                   99.25%  >= 86.62%  PASS    VERIFIED
overall_delta                        96.92%  >= 96.72%  PASS    VERIFIED
p95_increase                         21.8 s  <= 26.1 s  PASS    VERIFIED
retry_rate                            0.00%   <= 5.00%  PASS    VERIFIED limit, DEMO definition
no_failed_documents                       0       == 0  PASS    VERIFIED rule, DEMO definition
cost_per_doc                         0.0338  <= 0.0515  PASS    DEMO CHOICE

- gate failed beyond the baseline spread: high_precision_not_lower, escaped_high_wrong_not_higher. Rule: choose another lever, or the owner accepts the trade-off in writing.
```

Exit code: 1

## 16. A/B: first pass only (1 + 1)

One repeat per side: the spread is unknown, so the verdict can only be INCONCLUSIVE, whatever the gates say.

```
$ python3 tools/run_demo.py ab --candidate M5:low --repeats 1
A/B: baseline M6 against candidate M5:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: INCONCLUSIVE   target: low_rate (improved)   repeats per side: 1

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 10.88%            0.00%    5.50% .. 5.50%             5.50%
HIGH precision                              99.44% .. 99.44%            0.00%  99.87% .. 99.87%            99.87%
Escaped HIGH-wrong (of all rows)              0.50% .. 0.50%            0.00%    0.12% .. 0.12%             0.12%
Primary accuracy                            97.00% .. 97.00%            0.00%  96.88% .. 96.88%            96.88%
Validator accuracy                          89.88% .. 89.88%            0.00%  97.38% .. 97.38%            97.38%
Latency p95 (s)                                 19.8 .. 19.8              0.0      21.0 .. 21.0              21.0
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.0346 .. 0.0346            0.0346

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.88%  >= 97.00%  FAIL    VERIFIED
high_precision_not_lower             99.87%  >= 99.44%  PASS    VERIFIED
escaped_high_wrong_not_higher         0.12%   <= 0.50%  PASS    VERIFIED
blank_false_positives_not_higher      5.00%   <= 5.00%  PASS    VERIFIED
high_coverage_drop                   94.50%  >= 87.12%  PASS    VERIFIED
overall_delta                        96.88%  >= 96.80%  PASS    VERIFIED
p95_increase                         21.0 s  <= 24.7 s  PASS    VERIFIED
retry_rate                            1.25%   <= 5.00%  PASS    VERIFIED limit, DEMO definition
no_failed_documents                       0       == 0  PASS    VERIFIED rule, DEMO definition
cost_per_doc                         0.0346  <= 0.0515  PASS    DEMO CHOICE

- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE with care: a gate looks violated (accuracy_not_lower); one repeat cannot separate that from noise, so check it in the 3 + 3 run.
```

Exit code: 3

## 17. A/B: slow premium validator (target: latency p95)

A reasoning model with a long tail fails the p95 and the cost gates.

```
$ python3 tools/run_demo.py ab --candidate M4:low --target latency_p95
A/B: baseline M6 against candidate M4:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: FAIL   target: latency_p95 (worse)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%    6.75% .. 7.88%             7.17%
HIGH precision                              99.44% .. 99.58%            0.14%  99.59% .. 99.73%            99.64%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    0.25% .. 0.38%             0.33%
Primary accuracy                            96.88% .. 97.00%            0.12%  96.88% .. 97.00%            96.92%
Validator accuracy                          89.88% .. 90.38%            0.50%  94.12% .. 95.50%            95.00%
Latency p95 (s)                                 19.2 .. 20.9              1.7      60.8 .. 69.4              65.2
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.1708 .. 0.1708            0.1708

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             99.64%  >= 99.44%  PASS    VERIFIED
escaped_high_wrong_not_higher         0.33%   <= 0.50%  PASS    VERIFIED
blank_false_positives_not_higher      4.44%   <= 5.00%  PASS    VERIFIED
high_coverage_drop                   92.83%  >= 86.62%  PASS    VERIFIED
overall_delta                        96.92%  >= 96.72%  PASS    VERIFIED
p95_increase                         65.2 s  <= 26.1 s  FAIL    VERIFIED
retry_rate                            2.50%   <= 5.00%  PASS    VERIFIED limit, DEMO definition
no_failed_documents                       0       == 0  PASS    VERIFIED rule, DEMO definition
cost_per_doc                         0.1708  <= 0.0515  FAIL    DEMO CHOICE

- gate failed beyond the baseline spread: p95_increase, cost_per_doc. Rule: choose another lever, or the owner accepts the trade-off in writing.
- target 'latency_p95' is worse and the bands do not overlap. Rule: a worse target is a failure.
```

Exit code: 1

## 18. A/A check: the baseline against itself

The honest first test: no change, so the verdict must not be PASS.

```
$ python3 tools/run_demo.py ab
A/B: baseline M6 against candidate M6
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: INCONCLUSIVE   target: low_rate (within noise)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%  10.88% .. 11.12%            11.00%
HIGH precision                              99.44% .. 99.58%            0.14%  99.30% .. 99.72%            99.58%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    0.25% .. 0.62%             0.38%
Primary accuracy                            96.88% .. 97.00%            0.12%  96.88% .. 97.00%            96.92%
Validator accuracy                          89.88% .. 90.38%            0.50%  90.25% .. 91.12%            90.58%
Latency p95 (s)                                 19.2 .. 20.9              1.7      20.5 .. 23.3              21.2
Cost per document (ILLUSTRATIVE)            0.0396 .. 0.0396           0.0000  0.0396 .. 0.0396            0.0396

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             99.58%  >= 99.44%  PASS    VERIFIED
escaped_high_wrong_not_higher         0.38%   <= 0.50%  PASS    VERIFIED
blank_false_positives_not_higher      4.44%   <= 5.00%  PASS    VERIFIED
high_coverage_drop                   89.00%  >= 86.62%  PASS    VERIFIED
overall_delta                        96.92%  >= 96.72%  PASS    VERIFIED
p95_increase                         21.2 s  <= 26.1 s  PASS    VERIFIED
retry_rate                            0.42%   <= 5.00%  PASS    VERIFIED limit, DEMO definition
no_failed_documents                       0       == 0  PASS    VERIFIED rule, DEMO definition
cost_per_doc                         0.0396  <= 0.0515  PASS    DEMO CHOICE

- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.
- warning: candidate equals baseline: this is an A/A check, a change that is not a change must not PASS
```

Exit code: 3

## 19. A/A noise made visible

The same arm three times: every metric moves although nothing changed.

```
$ python3 tools/run_demo.py ab --noise
A/A noise: the SAME arm 3 times (form form_w, primary M3:low, validator M6)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

          LOW rate  Primary acc.  Validator acc.  Esc. HIGH-wrong  p95 s
--------  --------  ------------  --------------  ---------------  -----
repeat 1    10.88%        97.00%          89.88%            0.50%   19.8
repeat 2    11.38%        96.88%          90.00%            0.38%   19.2
repeat 3    10.88%        96.88%          90.38%            0.50%   20.9
min         10.88%        96.88%          89.88%            0.38%   19.2
max         11.38%        97.00%          90.38%            0.50%   20.9

cells whose primary reading changed between repeats: 6/800 (0.8%)
cells whose validator reading changed between repeats: 35/800 (4.4%)
per-cell majority accuracy: primary 96.88%, validator 90.38%
Nothing was changed between the repeats, yet every metric moved: that spread is the noise a real change must beat.
```

Exit code: 0

## 20. Execution contract and comparability

Seven pairs of runs with the real verdict semantics: PASS, NOT_COMPARABLE for a mismatch, UNAVAILABLE for a missing item (which wins over a mismatch), and a blind spot: four documented attributes are not recorded.

```
$ python3 tools/run_demo.py contract
Execution contract and comparability verdicts
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

recorded by the matrix runner (4 keys, defaults): parallel=True, document_concurrency=1, request_timeout_s=120.0, max_retries=3
documented but NOT recorded (4): provider route, image detail, temperature, reasoning effort
compared items (6): form, dataset_release, evaluation_hash, document_set_hash, field_policy_hash, execution_contract_hash
missing item -> UNAVAILABLE (wins) | differing item -> NOT_COMPARABLE | all equal -> PASS

Comparability: identical: same form, release, hashes and contract
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           recorded      True        True
document concurrency  recorded      1           1
timeout               recorded      120.0       120.0
retries               recorded      3           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           PASS

verdict: PASS   mismatches: none
latency: comparable

Comparability: concurrency: candidate ran with document concurrency 3, baseline with 1
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           recorded      True        True
document concurrency  recorded      1           3
timeout               recorded      120.0       120.0
retries               recorded      3           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  FAIL
identity_scope           PASS

verdict: NOT_COMPARABLE   mismatches: execution_contract_hash mismatch
latency: not comparable (contracts differ on: document_concurrency)

Comparability: timeout: harness request timeout 120 s against 300 s (the service read timeout)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           recorded      True        True
document concurrency  recorded      1           1
timeout               recorded      120.0       300.0
retries               recorded      3           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  FAIL
identity_scope           PASS

verdict: NOT_COMPARABLE   mismatches: execution_contract_hash mismatch
latency: not comparable (contracts differ on: request_timeout_s)

Comparability: missing_baseline_contract: the baseline was run before the contract was recorded
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           MISSING       -           True
document concurrency  MISSING       -           1
timeout               MISSING       -           120.0
retries               MISSING       -           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  -----------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  UNAVAILABLE
identity_scope           PASS

verdict: UNAVAILABLE   mismatches: execution_contract_hash unavailable
latency: not comparable (a contract value is missing: the docs rule; the code verdict is UNAVAILABLE)

Comparability: dataset_release: candidate scored on a newer dataset release
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           recorded      True        True
document concurrency  recorded      1           1
timeout               recorded      120.0       120.0
retries               recorded      3           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  ------
form                     PASS
dataset_release          FAIL
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           FAIL

verdict: NOT_COMPARABLE   mismatches: dataset_release mismatch
latency: comparable

Comparability: missing_and_mismatch: baseline contract missing AND a different dataset release: UNAVAILABLE wins over a mismatch
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value  Right value
--------------------  ------------  ----------  -----------
parallelism           MISSING       -           True
document concurrency  MISSING       -           1
timeout               MISSING       -           120.0
retries               MISSING       -           3
provider route        NOT RECORDED  -           -
image detail          NOT RECORDED  -           -
temperature           NOT RECORDED  -           -
reasoning effort      NOT RECORDED  -           -

Compared item            Result
-----------------------  -----------
form                     PASS
dataset_release          FAIL
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  UNAVAILABLE
identity_scope           FAIL

verdict: UNAVAILABLE   mismatches: dataset_release mismatch, execution_contract_hash unavailable
latency: not comparable (a contract value is missing: the docs rule; the code verdict is UNAVAILABLE)

Comparability: blind_spot: reasoning effort low against medium: the four recorded keys are identical, so the contract hash does not see it (another identity hash may cover it; not confirmed here)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documented attribute  Left status   Left value                Right value
--------------------  ------------  ------------------------  ---------------------------
parallelism           recorded      True                      True
document concurrency  recorded      1                         1
timeout               recorded      120.0                     120.0
retries               recorded      3                         3
provider route        NOT RECORDED  -                         -
image detail          NOT RECORDED  -                         -
temperature           NOT RECORDED  -                         -
reasoning effort      NOT RECORDED  low (only in your notes)  medium (only in your notes)

Compared item            Result
-----------------------  ------
form                     PASS
dataset_release          PASS
evaluation_hash          PASS
document_set_hash        PASS
field_policy_hash        PASS
execution_contract_hash  PASS
identity_scope           PASS

verdict: PASS   mismatches: none
latency: comparable
```

Exit code: 0

## 21. p95 by nearest rank

With 5 to 20 documents p95 is the maximum or second largest value.

```
$ python3 tools/run_demo.py p95 --ranks
Nearest-rank p95: which value is the 95th percentile
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Documents n  Rank = ceil(0.95 n)  Rank / n  Value taken
-----------  -------------------  --------  ----------------
          5                    5      100%  the maximum
         10                   10      100%  the maximum
         19                   19      100%  the maximum
         20                   19       95%  the 2nd largest
         21                   20       95%  the 2nd largest
         40                   38       95%  the 3rd largest
        100                   95       95%  the 6th largest
        200                  190       95%  the 11th largest

With 5 to 20 documents p95 is the maximum or the second largest value: one slow document sets it.
```

Exit code: 0

## 22. Concurrency raises p95 without a slower model

Same call latency (6 s mean); more documents in flight push the document p95 up through the semaphore and the limiter.

```
$ python3 tools/run_demo.py p95 --sweep
Same call latency, more documents in flight (burst arrival; 13 calls per document, call mean 6 s, rpm 60, 5 slots, 4 calls per document at a time)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

In flight  Docs  Calls/doc  Call mean s  Doc mean s  Doc p95 s  Limiter wait s  Semaphore wait s  Docs/min
---------  ----  ---------  -----------  ----------  ---------  --------------  ----------------  --------
        1     1         13          6.0        23.0       23.0            0.00              0.00      2.61
        2     2         13          6.0        35.1       38.3            0.00              3.08      3.13
        4     4         13          6.0        64.4       71.4            0.00             11.08      3.36
        8     8         13          6.0       124.7      129.5            0.00             26.96      3.71
       16    16         13          6.0       246.3      254.9            0.06             58.50      3.77
```

Exit code: 0

## 23. Which limit binds

Rate limit against slots: loosening the one that does not bind changes nothing.

```
$ python3 tools/run_demo.py p95 --limits
Which limit binds? 24 documents in a burst, 13 calls each
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Setting                     Doc p95 s  Limiter wait s  Semaphore wait s  Docs/min
--------------------------  ---------  --------------  ----------------  --------
defaults (rpm 60, 5 slots)      378.4            9.19             80.56      3.80
10 slots (rpm 60)               256.7           48.31              8.02      5.60
rpm 600 (5 slots)               378.4            0.00             89.75      3.80
rpm 600 and 10 slots            190.9            0.00             42.32      7.53

limiter-only ceiling at rpm 60: 4.62 documents/min for 13 calls per document (after the 60-call burst)
the slot limit gives (slots x 60 / call mean) calls/min; the lower of the two ceilings binds
```

Exit code: 0

## 24. Failure: unknown family

A model labelled low ran at the provider default; accuracy, latency and cost all moved, and only the log probe and the routing audit see it.

```
$ python3 tools/run_demo.py failures unknown_family
CURRENT table, routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        reasoning   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    create_json_schema_strict
sent:          reasoning_effort=low, max_completion_tokens=8000, response_format=json_schema(strict)
NOT sent:      temperature
effort sent:   low
budget:        8000
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, rz, ro1, ro3

STALE table, routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        default   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    parse
sent:          temperature=0.0, response_format=typed parse
NOT sent:      reasoning_effort, max_completion_tokens
effort sent:   none
budget:        n/a (no completion budget for this family)
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, ro1, ro3

M5 labelled 'low': what the two tables actually ran
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec    Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M5:low  low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M5:low  NOT SENT        3     94.3%     94.2%        10/800    90.2%      95.6%          2/120        22.3       32.7         30.68

Accuracy is pooled over repeats (correct cells / cells x repeats); Majority is the per-cell majority of the repeats;
Inconsistent = cells whose reading changed between repeats (stability); cost per 1k documents is ILLUSTRATIVE (one whole-page call per document).

Row 1: effort low sent. Row 2: the SAME spec 'M5:low' under the stale table: effort NOT sent, provider default ran.
note: effort 'low' is NOT sent: M5 routes to the default family (provider default behaviour, profile 'default')

log probe: intended effort 'low'; events from the stale run:
  DETECTED: rz-m5 (validator): intended effort 'low', logged None, family default

Config test against the stale table
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Model  API id       Family     Check
-----  -----------  ---------  -------------------------
M1     gx-m1        jsonmode   ok
M2     rx-small-m2  reasoning  ok
M3     rx.3-m3      reasoning  ok
M4     rx.4-m4      reasoning  ok
M5     rz-m5        default    WRONG: expected reasoning
M6     sx-m6        default    ok

1 model(s) route to the wrong family
```

Exit code: 0

## 25. Failure: the primary fails silently

40 percent of documents have an empty or partial primary, the error list is empty, and the field-count check marks the arm BLOCKED (exit 1).

```
$ python3 tools/run_demo.py failures primary_outage
Primary outage: provider strips images (all primary fields empty): 16 of 40 documents
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Metric                     Healthy arm  Outage arm
-------------------------  -----------  ----------
accuracy                         97.0%       63.9%
validator_accuracy               92.8%       92.8%
low_rate                          9.1%       39.8%
high_precision                   99.6%       99.6%
escaped_high_wrong                0.4%        0.2%
failed documents reported            0           0
documents below 14 non-empty primary fields: 16 (first: [(1, 0), (2, 0), (3, 0)])
error list: empty; documents reported failed: 0; status by the field-count check: BLOCKED
rule: a condition is BLOCKED (never scored as zero) when the provider strips images or the response is truncated

Primary outage: proxy guard, lane B fallback keeps 6 fields: 16 of 40 documents
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Metric                     Healthy arm  Outage arm
-------------------------  -----------  ----------
accuracy                         97.0%       75.9%
validator_accuracy               92.8%       92.8%
low_rate                          9.1%       28.2%
high_precision                   99.6%       99.7%
escaped_high_wrong                0.4%        0.2%
failed documents reported            0           0
documents below 14 non-empty primary fields: 16 (first: [(1, 6), (2, 6), (3, 6)])
error list: empty; documents reported failed: 0; status by the field-count check: BLOCKED
rule: a condition is BLOCKED (never scored as zero) when the provider strips images or the response is truncated
```

Exit code: 1

## 26. Failure: truncation

Hidden reasoning tokens plus output tokens against the budget: truncation is never retried, and a truncated validator turns every cell LOW.

```
$ python3 tools/run_demo.py failures truncation
Truncation: hidden reasoning tokens + output tokens against the completion budget
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec       Reasoning mean  Real budget  Truncated  Unscaled budget  Truncated  Retries
---------  --------------  -----------  ---------  ---------------  ---------  -------
M2:high              8000        40000      0/400             8000    286/400        5
M3:medium            3500        20000      0/400             8000      4/400        2
M4:medium            6000        20000      0/400             8000    121/400       20
M4:high             14000        40000      5/400             8000    382/400       10
M5:high              7000        40000      0/400             8000    200/400        9
a truncated call raises (finish_reason length) and is NOT retried: the retry column stays 0

Arm (validator M4:high)       LOW rate  Validator accuracy  Failed documents
----------------------------  --------  ------------------  ----------------
real budgets                      5.8%               96.1%                 0
budget 8000 for every effort     77.9%               22.9%                36
```

Exit code: 0

## 27. Failure: retry semantics

3 attempts are 2 retries; non-retryable errors and truncation propagate at once; worst case for one call is about 906 s.

```
$ python3 tools/run_demo.py failures retry
Retry semantics: LLM_MAX_RETRIES=3 means 3 TOTAL attempts, so at most 2 retries
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Scripted outcomes                     Attempts  Retries  Final        Propagated at once    Delays s
------------------------------------  --------  -------  -----------  ------------------  ----------
ok at once                                   1        0  ok           no                           -
timeout, ok                                  2        1  ok           no                        2.65
timeout, timeout, ok                         3        2  ok           no                  2.61, 4.94
timeout x3                                   3        2  timeout      no                  2.84, 4.23
server error, then ok                        2        1  ok           no                        2.54
rate limit with Retry-After 20 s, ok         2        1  ok           no                       20.70
bad request                                  1        0  bad_request  yes                          -
truncated output (RuntimeError)              1        0  truncated    yes                          -
timeout, bad request                         2        1  bad_request  yes                       2.08

delay = min(2 x 2^(attempt-1), 60) + uniform(0, 1); a rate-limit Retry-After value replaces the backoff term
deterministic backoff by failed attempt: 1: 2 s, 2: 4 s, 3: 8 s, 4: 16 s, 5: 32 s, 6: 60 s
worst case for one call that times out every time: 3 x 300 s read timeout + 6 s backoff (+ up to 2 s jitter) = 906 s
harness request timeout is 120 s: a call that takes 200 s works in the service and fails in the harness
```

Exit code: 0

## 28. Failure: stale cache

Four log windows and the model verdicts: only MODEL_CONFIRMED lets an arm count. The arm that never served the candidate differs from the baseline only by noise.

```
$ python3 tools/run_demo.py failures stale_cache
Stale cache: which model served? (expected M5; verdicts of the model check)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Log window                         Verdict          Events  Models seen
---------------------------------  ---------------  ------  ------------
no events logged in the window     NO_EVENTS             0  -
6 warm containers, deploy ignored  OTHER_MODEL          30  M6=30
4 warm + 2 cold containers         MIXED                30  M5=10, M6=20
after forced cold starts           MODEL_CONFIRMED      30  M5=30

validator LOW rate per repeat (primary M3:low in every arm):
  baseline arm (validator M6):                 11.50%, 11.00%, 11.50%
  'candidate' arm that really served M6:       10.75%, 11.25%, 11.62%
  candidate arm that really served M5:         6.38%, 6.00%, 6.12%
the first two arms differ only by noise: a difference between them is the repeat noise, not a model effect
rule: only MODEL_CONFIRMED lets an arm count; a deployed config version is a permit, the log is the licence plate
```

Exit code: 0

## 29. Failure: bbox skipped after a prefix update

Fixing the routing of the newest generation removes review images when that generation is the bbox model.

```
$ python3 tools/run_demo.py failures bbox_skip
Bbox model M5: adding the prefix fixes effort for M5 and silently removes review images
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Prefix table              Bbox family  Bbox calls  Calls/doc  Note
------------------------  -----------  ----------  ---------  ---------------------------------------------------------------------------------------------------------
stale table (rz missing)  default      1           13         effort 'low' is NOT sent: M5 routes to the default family (provider default behaviour, profile 'default')
current table             reasoning    0           12         bbox model is in the reasoning family: detection is SKIPPED silently, no review images
```

Exit code: 0
