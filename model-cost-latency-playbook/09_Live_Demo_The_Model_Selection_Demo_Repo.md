# 9. Live Demo: The Model Selection Demo Repo

Navigation: Previous: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and six invented models. I will give one model name to the routing rule and watch it silently take the wrong path. I will price one document from its call count, screen the candidates, predict the confidence effect offline, apply the gates and then repeat the same arm to see what noise looks like. A change that is not a change must not pass. Then I will compare two latency runs and watch the tool refuse when the setups differ, and I will break the pipeline six ways to show that every silent failure has a check. Nothing here calls a model and every number is invented. The lesson is in the shape of each answer and in the exit code, not in the numbers."

> Before presenting: everything in the demo is invented. **SIMULATION: the six models M1 to M6, their accuracy, stability, latency, price, token counts and failure rates are made up, and every price and cost is ILLUSTRATIVE. The model names are synthetic prefixes (`gx`, `rx-small`, `rx.`, `rz` ...), not real ones.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, and `python3 -B tools/capture_expected.py --check` printed `PASS`, so the shipped `EXPECTED_OUTPUT.md` equals what the commands print. The 110 tests passed (`Ran 110 tests ... OK`, about 13 seconds on the machine used for this page). Where this page trims an output, it says so with a "[... trimmed: N line(s) ...]" line; no number is changed. The case letters are the ones of page 8; the stories behind them are not reproduced here. Layout, the mapping to production and the honest gaps are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from code that we read: family routing by name prefix, effort values and completion budgets (8000, 20000, 40000 tokens), the retry rule (3 means 3 attempts in total, so 2 retries), backoff from 2 seconds doubling up to 60 plus up to 1 second of jitter, the four retryable error classes, the documented defaults (60 requests per minute per process, 5 requests in flight), the service read timeout (300 s) against the harness request timeout (120 s), the four contract keys the matrix runner records, the six items of the comparability check, the order of its verdicts, the nearest-rank formula and the list of gates against the worst baseline run.
- **Series guidance**: the ladder of page 5, staged repeats (1 + 1, then 3 + 3), the A/A check before a change is believed, the effort rule "use low if validator-only accuracy at low reaches the threshold".
- **Demo choice**: the invented models, the data, the seeds, the cost gate (a candidate may cost at most 30 percent more per document than the baseline), the definitions of "retry rate" and "failed document", the 96 percent threshold of the effort rule and the way hardness is shared between models. They are labelled SIMULATION or DEMO CHOICE in the tool output or in `gates.json`.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no cloud login, no packages). Six invented models read invented documents of 20 cells; the tools then do what a model change review does: route a name, count calls and price them, screen, pair offline, score four axes against gates, repeat to measure noise, tag the execution contract, compute p95 and break the pipeline on purpose.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/catalogue.py`, `tools/simulate.py` | The models M1 to M6, field classes, call kinds, form templates; synthetic cells with shared hardness and seeded noise | [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] |
| `tools/routing.py` | Family by prefix, effort, budgets, request parameters, retry, token bucket, semaphore (virtual time) | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] |
| `tools/pipeline_calc.py`, `tools/arms.py` | Calls per document by role, cost, latency with overlap, limiter ceiling; a full-pipeline arm with readings, HIGH and LOW, calls, retries | [[6. Cost and Call Counts]] |
| `tools/screening.py` | Validator-only screening with stability over repeats; effort screening | [[5. Evaluating a Model Change]] |
| `tools/pairing.py` | Offline pairing: 2x2 counts, rescue, Jaccard, phi, predicted LOW rate | [[5. Evaluating a Model Change]] |
| `tools/selection.py`, `tools/ab_noise.py` | Gates against the worst baseline run, four-axis scorecard, Pareto view; seeded repeats, noise band, A/A, PASS, FAIL, INCONCLUSIVE | [[5. Evaluating a Model Change]] |
| `tools/contract.py`, `tools/p95.py` | Execution-contract tagging and the comparability verdicts; nearest-rank p95, limiter and semaphore queue | [[7. Latency, Concurrency and the Execution Contract]] |
| `tools/failures.py` | Six silent-failure scenarios, each ending with the check that catches it | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] |
| `tools/run_demo.py` | The single entry point (subcommands below) | this page |
| `tools/check_parity.py`, `tools/capture_expected.py`, `tools/report.py`, `tools/common.py` | Optional read-only comparison with a checkout; regenerate or `--check` the expected output; plain-text tables; exit codes and shared helpers | [[Appendix H: Demo Repo Location and Mapping to Production]] |

The module that applies the gates is `selection.py`, not `select.py`: a file named `select.py` would shadow the standard-library module of the same name for every script in `tools/`. The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
model_selection_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 29 commands (1065 lines), with exit codes
  gates.json                repository gates (VERIFIED text) and demo choices (cost gate, seeds)
  .gitignore
  tools/
    run_demo.py             entry: catalogue | route | audit | calc | screen | pair | select | decision | ab | contract | p95 | failures
    catalogue.py  routing.py  simulate.py
    pipeline_calc.py  arms.py
    screening.py  pairing.py  selection.py  ab_noise.py
    contract.py  p95.py  failures.py  report.py  common.py
    check_parity.py         optional: demo rules against the REAL code, read-only
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        110 unittest tests
```

```mermaid
flowchart LR
  C["catalogue: M1 to M6"] --> R["route and audit: which family"]
  R --> K["calc: calls, cost, latency"]
  K --> S["screen: validator only"]
  S --> P["pair: offline LOW rate"]
  P --> G{"select: gates and Pareto"}
  G -->|candidate passes| A["ab: repeats vs noise"]
  G -->|no candidate| N["next lever"]
  A -->|PASS, FAIL or INCONCLUSIVE| X["contract and p95: comparable?"]
  X --> F["failures: silent breaks and their checks"]
```

The idea behind the design: the simulator knows which model is good at what, the tools do not. A candidate is only "good" when the four axes, the gates and the noise band say so, and a clean-looking number from a broken setup (a stale prefix table, a stripped image, a cached config) is caught by a check, not by luck.

## Setup (1 minute)

Open a wide terminal (about 200 columns; several tables are wide). From the `model_selection_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Do not edit the demo folder. Output is deterministic: fixed seeds, no timestamps, no absolute paths.

```
$ python3 -B -m unittest discover -s tests
[... trimmed: 2 line(s) ...]
Ran 110 tests in 13.083s

OK
PASS
[exit 0]
```

```
$ python3 -B tools/capture_expected.py --check
PASS
[exit 0]
```

```
$ python3 -B tools/run_demo.py --help
usage: run_demo.py [-h]
                   {catalogue,route,audit,calc,screen,pair,select,decision,ab,contract,p95,failures}
                   ...

Entry point of the model selection demo. SIMULATION: invented models M1..M6,
real rules.

positional arguments:
  {catalogue,route,audit,calc,screen,pair,select,decision,ab,contract,p95,failures}

options:
  -h, --help            show this help message and exit

Exit codes: 0 ok, 1 FAIL / blocked, 2 bad usage, 3 INCONCLUSIVE / UNAVAILABLE.
[exit 0]
```

Exit codes of the demo: `0` ok, PASS or comparable; `1` FAIL, NOT_COMPARABLE, BLOCKED, routing audit failed or no candidate passes; `2` bad usage (unknown model, effort or scenario, or no subcommand); `3` INCONCLUSIVE or UNAVAILABLE. A non-zero exit code is part of the lesson. The first help screen above lists the twelve subcommands.

## Moment 1: one model name, two routing tables (1 minute)

Page 4: the service decides the family by the name prefix alone. Lower-case, keep the part after the last `/`, first matching prefix; an unknown name is not an error, it becomes the default family. Look at four things in the first output: the family, the parameters sent, `NOT sent: temperature`, and the budget. The effort goes with a completion budget that hidden reasoning shares with the output.

```
$ python3 -B tools/run_demo.py route --model rz-m5 --effort low
Routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        reasoning   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    create_json_schema_strict
sent:          reasoning_effort=low, max_completion_tokens=8000, response_format=json_schema(strict)
NOT sent:      temperature
effort sent:   low
budget:        8000
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, rz, ro1, ro3
[exit 0]
```

Now the same name against a stale table, where the newest prefix (`rz`) was never added. Nothing raises. The model runs as an ordinary model: temperature sent, effort not sent, no budget. This is Case AY.

```
$ python3 -B tools/run_demo.py route --model rz-m5 --effort low --stale
Routing of 'rz-m5'
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

family:        default   (rule: lower-case, keep the part after the last '/', first matching prefix)
call style:    parse
sent:          temperature=0.0, response_format=typed parse
NOT sent:      reasoning_effort, max_completion_tokens
effort sent:   none
budget:        n/a (no completion budget for this family)
reasoning prefixes in this table: rx-small, rx-tiny, rx., rx-chat, ro1, ro3
[exit 0]
```

The config test that catches it is one command, and its exit code is 1. This is the first of the three commands of the core path.

```
$ python3 -B tools/run_demo.py audit --stale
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
[exit 1]
```

The real service has the same rule over a longer list of real prefixes; `tools/check_parity.py` (Moment 9) compared 38 probes against it with no difference. A unit test that every reasoning-capable model routes to the reasoning family is the control.

## Moment 2: calls, cost and latency of a profile (1 minute)

Page 6: a document is not one call. The formula is printed. Look at the `Calls` column, the formula line, the cost line (ILLUSTRATIVE) and the gap between overlapped and serial latency.

```
$ python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1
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
[exit 0]
```

The count is 13 calls per document because the profile has a second lane of 5 focused crops that is read and then double-checked, plus one box-drawing call. The slowest path sets the latency (19.4 s mean) while the serial sum would be 37.1 s. The limiter line is a ceiling for one process at the documented 60 requests per minute; the deployed value is not known to the demo. Now put the box model in the other family:

```
$ python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M5:low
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
[exit 0]
```

The bbox calls drop to 0, the document is cheaper (0.05912 against 0.11476, ILLUSTRATIVE) and nothing failed. The cost went down because the review images are gone, not because anything got more efficient. The service skips box detection when the box model is in the reasoning family (read in `app/pipeline/features/confidence.py`); a cheaper bill with a missing call is a regression to look for, not a saving.

## Moment 3: screening and offline pairing (1 minute)

Page 5, rungs 1 and 2. Screening reads the validator role alone, with repeats. Look at accuracy, the `Inconsistent` column (cells whose reading changed between repeats), `Blank box`, retries and p95. No model wins every column.

```
$ python3 -B tools/run_demo.py screen --repeats-for M4=2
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
[exit 0]
```

M2 is cheap and its accuracy is 87.5 percent, but 147 of 800 cells changed between repeats and its blank-box accuracy is 70.8 percent: Case CO. M4 is accurate and takes 42.2 s per call on average with 153.90 per thousand documents (ILLUSTRATIVE); it was given 2 repeats on purpose (`--repeats-for M4=2`). Then the effort screen for M5, with a fourth row that sends no effort at all:

```
$ python3 -B tools/run_demo.py screen --effort M5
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
[exit 0]
```

Low reaches 97.0 percent; medium and high add 0.1 and 0.2 points for much more time and money. The last row is the stale-table behaviour of Moment 1: 94.3 percent, slower and dearer. Offline pairing now predicts what each validator would do to the confidence step next to the saved primary outputs, and checks the prediction against full arms:

```
$ python3 -B tools/run_demo.py pair --check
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
[exit 0]
```

Read the M3:low row against the M5:low row. M3:low as validator next to an M3:low primary gives the lowest LOW rate (0.8 percent) and the worst escaped HIGH-wrong (67 cells, 2.79 percent): the two readers share their errors (`Both wrong` 68, Jaccard 0.78, phi 0.87), so they agree on wrong values and the confidence step cannot see them. M5:low rescues 94 percent of the primary errors with 5 shared errors. A low LOW rate alone is not a good sign. The lower half shows that the offline prediction fell inside the band of three full arms for every validator, the way it did in the recorded study (Case CR). That is as good as the repeats allow; it is not approval.

## Moment 4: four axes, gates and a decision record (45 seconds)

Page 2 and page 5. The scorecard shows accuracy, stability, latency and cost side by side; the gates compare against the WORST baseline run, not the best or the average; the Pareto column says which candidates nobody beats on all four axes.

```
$ python3 -B tools/run_demo.py select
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
[exit 0]
```

Look at three rows. M3:low is on the Pareto front and fails two gates: front membership is not permission. M4:low fails the p95 gate (65.2 s against a limit of 26.1 s) and the cost gate, which is a DEMO CHOICE and is labelled so. M1 and M5:low pass everything. The decision record is the template of Appendix A filled from this run:

```
$ python3 -B tools/run_demo.py decision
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
[exit 0]
```

The last line is the rule of the series: this record does not approve anything. The rollback line points to the release procedure and the "Verify after" line asks for the model named in the call events, not in the config.

## Moment 5: the same arm three times, then A/A, PASS, FAIL and INCONCLUSIVE (1 minute 30 seconds)

Page 5. Before believing a change, measure what no change looks like. The same arm is run three times and every metric moves:

```
$ python3 -B tools/run_demo.py ab --noise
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
[exit 0]
```

That spread is the noise a real change must beat. Now the A/A check: the baseline against itself. Every gate passes, and the verdict is still not PASS. This is the second command of the core path (exit code 3).

```
$ python3 -B tools/run_demo.py ab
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
[exit 3]
```

A real candidate: M5:low as validator. The target (LOW rate) improved beyond the baseline band, so the verdict is PASS and the exit code is 0. The gate table is trimmed here; every modelled gate passed, as the last line says. Note the metric table: the primary is unchanged, so primary accuracy stays inside its band, and the validator accuracy moves from about 90 to about 97 percent.

```
$ python3 -B tools/run_demo.py ab --candidate M5:low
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

[... trimmed: 14 line(s) ...]
- every modelled gate passed and target 'low_rate' improved beyond the noise band. A PASS here is not approval: real jobs, the per-document check and UAT repeats are outside the demo.
[exit 0]
```

This is the third command of the core path. A PASS is not approval. Now a candidate that looks good on LOW and fails the gates: M3:low as validator next to an M3:low primary, the same model reading twice (the contrast with Case W, where a different and better reader took the validator seat).

```
$ python3 -B tools/run_demo.py ab --candidate M3:low
A/B: baseline M6 against candidate M3:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: FAIL   target: low_rate (improved)   repeats per side: 3

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 11.38%            0.50%    0.62% .. 1.00%             0.75%
HIGH precision                              99.44% .. 99.58%            0.14%  97.11% .. 97.47%            97.23%
Escaped HIGH-wrong (of all rows)              0.38% .. 0.50%            0.13%    2.50% .. 2.88%             2.75%
[... trimmed: 5 line(s) ...]
Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.92%  >= 96.88%  PASS    VERIFIED
high_precision_not_lower             97.23%  >= 99.44%  FAIL    VERIFIED
escaped_high_wrong_not_higher         2.75%   <= 0.50%  FAIL    VERIFIED
[... trimmed: 8 line(s) ...]
- gate failed beyond the baseline spread: high_precision_not_lower, escaped_high_wrong_not_higher. Rule: choose another lever, or the owner accepts the trade-off in writing.
[exit 1]
```

LOW falls to 0.75 percent and escaped HIGH-wrong rises to 2.75 percent against a limit of 0.50 percent: FAIL, exit 1, "choose another lever, or the owner accepts the trade-off in writing". Finally the staged rule: with one repeat per side the noise is unknown, so neither PASS nor FAIL is allowed.

```
$ python3 -B tools/run_demo.py ab --candidate M5:low --repeats 1
A/B: baseline M6 against candidate M5:low
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

verdict: INCONCLUSIVE   target: low_rate (improved)   repeats per side: 1

Metric                            Baseline band (min .. max)  Baseline spread    Candidate band  Candidate pooled
--------------------------------  --------------------------  ---------------  ----------------  ----------------
LOW rate                                    10.88% .. 10.88%            0.00%    5.50% .. 5.50%             5.50%
[... trimmed: 6 line(s) ...]

Gates against the worst baseline run:
Gate                              Candidate      Limit  Status  Origin
--------------------------------  ---------  ---------  ------  -------------------------------
accuracy_not_lower                   96.88%  >= 97.00%  FAIL    VERIFIED
[... trimmed: 10 line(s) ...]
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE with care: a gate looks violated (accuracy_not_lower); one repeat cannot separate that from noise, so check it in the 3 + 3 run.
[exit 3]
```

The first pass is a screen, not a verdict (exit 3). The line also says what to do next: the 3 + 3 run. The same exit code 3 appeared for the A/A check, but for a different reason: there the target was within the baseline band.

## Moment 6: the execution contract, and UNAVAILABLE wins (45 seconds)

Page 7. A latency number is only comparable when the setups match. The matrix runner records four keys (parallelism, document concurrency, request timeout, retries); the docs list four more (provider route, image detail, temperature, reasoning effort) that are not recorded. Missing items give UNAVAILABLE, differing items give NOT_COMPARABLE, and UNAVAILABLE wins when both occur:

```
$ python3 -B tools/run_demo.py contract --scenario missing_and_mismatch
Execution contract and comparability verdicts
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

recorded by the matrix runner (4 keys, defaults): parallel=True, document_concurrency=1, request_timeout_s=120.0, max_retries=3
documented but NOT recorded (4): provider route, image detail, temperature, reasoning effort
compared items (6): form, dataset_release, evaluation_hash, document_set_hash, field_policy_hash, execution_contract_hash
missing item -> UNAVAILABLE (wins) | differing item -> NOT_COMPARABLE | all equal -> PASS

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
[exit 3]
```

The baseline has no contract and a different dataset release. The verdict is UNAVAILABLE and the exit code is 3, not 1: the tool will not call the pair "different" when it cannot even read one side. The other scenarios of `contract` show a concurrency of 3 against 1 (NOT_COMPARABLE), a 120 s timeout against 300 s (NOT_COMPARABLE) and a newer dataset release (NOT_COMPARABLE); run them without `--scenario` to see all seven. One more is worth a look, the blind spot:

```
$ python3 -B tools/run_demo.py contract --scenario blind_spot
[... trimmed: 8 line(s) ...]
Comparability: blind_spot: reasoning effort low against medium: the four recorded keys are identical, so the contract hash does not see it (another identity hash may cover it; not confirmed here)
[... trimmed: 2 line(s) ...]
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
[... trimmed: 11 line(s) ...]
verdict: PASS   mismatches: none
latency: comparable
[exit 0]
```

Reasoning effort low against medium, and the verdict is PASS: the four recorded keys are identical, so the contract hash cannot see it. Whether another identity hash covers it is not confirmed here. Record the effort in the plan and verify it from the call events.

## Moment 7: p95 is a rank, and concurrency is not a slower model (45 seconds)

Page 7. Nearest-rank p95 for five documents is the maximum:

```
$ python3 -B tools/run_demo.py p95 --ranks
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
[exit 0]
```

Same call latency, more documents in flight at once:

```
$ python3 -B tools/run_demo.py p95 --sweep
Same call latency, more documents in flight (burst arrival; 13 calls per document, call mean 6 s, rpm 60, 5 slots, 4 calls per document at a time)
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

In flight  Docs  Calls/doc  Call mean s  Doc mean s  Doc p95 s  Limiter wait s  Semaphore wait s  Docs/min
---------  ----  ---------  -----------  ----------  ---------  --------------  ----------------  --------
        1     1         13          6.0        23.0       23.0            0.00              0.00      2.61
        2     2         13          6.0        35.1       38.3            0.00              3.08      3.13
        4     4         13          6.0        64.4       71.4            0.00             11.08      3.36
        8     8         13          6.0       124.7      129.5            0.00             26.96      3.71
       16    16         13          6.0       246.3      254.9            0.06             58.50      3.77
[exit 0]
```

The calls are the same 6 s on average; the document p95 climbs from 23.0 s to 254.9 s because the documents queue on the per-process slots (`Semaphore wait`). Which limit binds?

```
$ python3 -B tools/run_demo.py p95 --limits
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
[exit 0]
```

At the documented defaults the slots bind (semaphore wait 80.56 s, limiter wait 9.19 s). Raising only the rate limit to 600 changes nothing (p95 stays 378.4 s); raising only the slots moves the wait to the limiter; raising both is the only setting that helps much. The queue simulation is separate from the arms, which run one document at a time; it ignores retries and the fleet. A latency comparison made at another concurrency is a load result, not a speed result (Case CS).

## Moment 8: silent failures and the check that catches each (1 minute 30 seconds)

Page 4. Six scenarios; each ends with the control. The unknown family, with the routing outputs of Moment 1 trimmed away:

```
$ python3 -B tools/run_demo.py failures unknown_family
[... trimmed: 22 line(s) ...]
M5 labelled 'low': what the two tables actually ran
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Spec    Effort sent  Rep.  Accuracy  Majority  Inconsistent  Handwr.  Blank box  Retries/calls  Lat mean s  Lat p95 s  Cost/1k docs
------  -----------  ----  --------  --------  ------------  -------  ---------  -------------  ----------  ---------  ------------
M5:low  low             3     97.0%     96.9%         8/800    94.0%      97.5%          1/120        12.2       18.9         17.68
M5:low  NOT SENT        3     94.3%     94.2%        10/800    90.2%      95.6%          2/120        22.3       32.7         30.68
[... trimmed: 4 line(s) ...]
Row 1: effort low sent. Row 2: the SAME spec 'M5:low' under the stale table: effort NOT sent, provider default ran.
note: effort 'low' is NOT sent: M5 routes to the default family (provider default behaviour, profile 'default')

log probe: intended effort 'low'; events from the stale run:
  DETECTED: rz-m5 (validator): intended effort 'low', logged None, family default
[... trimmed: 14 line(s) ...]
[exit 0]
```

The same spec `M5:low` gives 97.0 percent with effort sent and 94.3 percent when the table is stale; the log probe has the check: intended effort `low`, logged `None`, family `default` (Case AY). Next the primary that fails without an error (Case CQ). The first table is the provider that strips images, the second a proxy guard where a second lane keeps 6 fields:

```
$ python3 -B tools/run_demo.py failures primary_outage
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

[exit 1]
```

Accuracy falls to 63.9 percent, the error list is empty, no document is reported failed, and the only thing that sees it is a count of non-empty primary fields per document: 16 documents below the demo minimum of 14, status BLOCKED, exit 1. A blocked arm is never scored as zero. Next, hidden reasoning that uses the whole budget:

```
$ python3 -B tools/run_demo.py failures truncation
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
[exit 0]
```

With the real budgets four of the five specs have no truncated call (M4:high: 5 of 400). With a flat 8000 for every effort, M4:high truncates in 382 of 400 calls; as the validator it sends the LOW rate to 77.9 percent and fails 36 documents (Case Y is the recorded shape of this failure). A truncated call raises and is not retried. (The `Retries` column is the transient retries of both columns together; the truncated call itself adds none. The note under the table says the retry column stays 0, which is not what the column shows: see "Demo oddities" in Appendix H.) Next the retry rule:

```
$ python3 -B tools/run_demo.py failures retry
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
[exit 0]
```

Three attempts in total, so at most two retries; a bad request or a truncation propagates at once; a rate-limit `Retry-After` replaces the backoff. The worst case for a call that times out every time is 906 s in the service, while the harness gives up after 120 s: a call of 200 s works in one and fails in the other. Next the model that never ran (Case Q):

```
$ python3 -B tools/run_demo.py failures stale_cache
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
[exit 0]
```

The deployed config version is the permit; the call events are the licence plate. Only MODEL_CONFIRMED lets an arm count. The two arms that differ by noise only are the picture of an experiment that never changed the model. Last, the box model:

```
$ python3 -B tools/run_demo.py failures bbox_skip
Bbox model M5: adding the prefix fixes effort for M5 and silently removes review images
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code

Prefix table              Bbox family  Bbox calls  Calls/doc  Note
------------------------  -----------  ----------  ---------  ---------------------------------------------------------------------------------------------------------
stale table (rz missing)  default      1           13         effort 'low' is NOT sent: M5 routes to the default family (provider default behaviour, profile 'default')
current table             reasoning    0           12         bbox model is in the reasoning family: detection is SKIPPED silently, no review images
[exit 0]
```

The stale table sends one box call per document and ignores the effort; adding the missing prefix fixes the effort for M5 and, if M5 is also the box model, silently removes the review images. Fixing one failure can create another, so the checks run together.

## Moment 9: is the demo faithful? (15 seconds)

The optional parity check is read-only: it reads the constants of the real service client with `ast` (the service module is not imported), extracts the one real family function and runs it on probe names built from the real prefixes, and loads four small standard-library modules of the workspace (the comparability check, the paired analysis, the nearest-rank helper and the PH model verdicts) to run them on the demo's own inputs. It checks seven things and is a drift detector, not proof that the demo matches production in every respect.

```
$ python3 -B tools/check_parity.py
PARITY with the checkout
SIMULATION: models M1..M6, accuracies, latencies, prices, token counts and rates are invented (prices and costs ILLUSTRATIVE); the rules mirror the service code
info: retryable classes in the service: APIConnectionError, APITimeoutError, InternalServerError, RateLimitError (4), demo kinds: rate_limit, timeout, connection, server_error
info: family rule: 38 probes from 11 real prefixes, 0 differences (the demo uses 7 synthetic prefixes; the real list has 11)
info: comparability: 7 scenarios compared against the real function
info: execution contract: 1 dict(s) with the four keys; harness timeout/retries 120.0/3 vs service read timeout 300.0
info: paired analysis: 400 cells compared (counts, rescue, Jaccard, phi, confidence block, duplicate refusal)
info: nearest rank: 160 cases compared
info: model verdicts: 4 windows compared against the real function
PASS
[exit 0]
```

Exit code 2 when no checkout is found: the demo is self-contained. The mapping table is in [[Appendix H: Demo Repo Location and Mapping to Production]].

## The three-command version (3 minutes, core path)

For the 30 minute path of the Home page run only these, in this order, and say one sentence after each:

```
python3 -B tools/run_demo.py audit --stale
python3 -B tools/run_demo.py ab
python3 -B tools/run_demo.py ab --candidate M5:low
```

1. `audit --stale` (exit 1): "A model name nobody listed does not fail, it runs the default way."
2. `ab` (exit 3): "A change that is not a change does not pass: every gate is green and the verdict is INCONCLUSIVE."
3. `ab --candidate M5:low` (exit 0): "A real change beats the noise band, and still is not approval."

## Run it live in about 10 minutes (the full demo is about 20)

The README of the demo runs six steps and about 20 minutes. The plan below is series guidance (not a measured timing): talk time per moment, commands in order. Skip the optional ones when time is short.

| Time | Moment | Commands | Must-say |
|---|---|---|---|
| 1 min | Setup (before the audience) | `unittest discover`, `capture_expected.py --check` | 110 tests, `PASS`; the demo calls no model |
| 1 min | 1. Routing | `route --model rz-m5 --effort low` (and `--stale`), `audit --stale` | name prefix decides, unknown means default, exit 1 |
| 1 min | 2. Calls and cost | `calc ... --bbox M1`, then `--validator M1 --bbox M5:low` | 13 calls, ILLUSTRATIVE cost, a cheaper bill can be a missing call |
| 1 min | 3. Screening and pairing | `screen --repeats-for M4=2`, optional `screen --effort M5`, `pair --check` | stability and blank boxes, a low LOW rate is not enough |
| 45 s | 4. Gates and decision | `select`, `decision` | worst baseline run, front is not permission, cost gate is a demo choice |
| 1 min 30 s | 5. Noise and verdicts | `ab --noise`, `ab`, `ab --candidate M5:low`, `ab --candidate M3:low`, `ab --candidate M5:low --repeats 1` | exit codes 3, 0, 1, 3; PASS is not approval |
| 45 s | 6. Contract | `contract --scenario missing_and_mismatch` | UNAVAILABLE wins, exit 3 |
| 45 s | 7. p95 | `p95 --sweep`, `p95 --limits` | concurrency is not a slower model |
| 1 min 30 s | 8. Silent failures | `failures unknown_family`, `primary_outage`, `stale_cache`, optional `truncation`, `retry`, `bbox_skip` | every silent failure has a check |
| 15 s | 9. Parity | `check_parity.py` (optional) | drift detector |
| 30 s | Close | none | the three kinds of statement; nothing here is approval |

That is 10 minutes with the optional commands skipped; if the setup minute happens before the audience arrives, the talk itself is 9 minutes. Output is deterministic, so the same command prints the same text on any day.

## If something goes wrong

| Symptom | Cause | What to do |
|---|---|---|
| A number differs from this page | Another Python minor version can change the random streams; the expected output was captured on Python 3.12 | Run `python3 -B tools/capture_expected.py --check`; if it prints FAIL, regenerate with `python3 -B tools/capture_expected.py` and re-read the page against the new output. Say so |
| Wrapped tables | Terminal narrower than about 200 columns | Widen the window or reduce the font; do not trim the tables by hand |
| `check_parity.py` exits 2 | No checkout of the service and evaluation code found (it looks three levels above the demo, or at `--workspace`) | Skip it; the demo is self-contained |
| An exit code is not 0 | Part of the lesson (1 FAIL or BLOCKED, 3 INCONCLUSIVE or UNAVAILABLE) | Say what the code means; do not "fix" it |
| `__pycache__` folders appear | Python run without `-B` | Delete them; always run `python3 -B` |
| `select.py` not found | There is none: the module is `selection.py` | Use `run_demo.py select` |
| Someone asks "which real model is M5?" | M1 to M6 are invented | Say none; no real model name appears in the demo or on this page. The real names are in Appendix D, at the time of writing |
| An audience member quotes a number as a finding | Every figure is SIMULATION | Say it is how the rule behaves, not how a real model behaves |

## What the demo does not model

- Every accuracy, price, latency and failure rate comes from invented models. The demo ranks nothing in the real world.
- Cells are read independently by the primary and the validator. Lane B and box calls cost money and time but read no cells. A failed call empties all cells of its role for the document (the real segments fail one by one).
- Agreement is plain equality; the service also treats canonical and normalised equality as HIGH. The invented values have no formatting noise.
- Arms process one document at a time. The limiter and the semaphore appear only in `p95`. The queue ignores retries and the fleet.
- Provider variance by time of day, image-input differences between the harness and production, per-document flips, the post-deploy repeat rule and the rollback drill are not simulated.
- The comparability check mirrors six items. The demo has no pipeline-identity hash, so the blind spot shows only that the four recorded keys do not contain the effort.
- A PASS is never approval. Real jobs, per-document checks and UAT repeats are outside the demo.

## SIMULATION labels

Every output starts with a SIMULATION line right under its title; prices and costs carry ILLUSTRATIVE. Gate rows carry their origin: `VERIFIED` (a gate or limit written in the repository), `VERIFIED limit, DEMO definition` (the limit is written, the definition of "retry rate" is the demo's), `VERIFIED rule, DEMO definition` (the rule "no failed documents" is written, what counts as failed is the demo's) and `DEMO CHOICE` (the cost gate). Quote a demo number only with its label.

## Key takeaways

1. The model name decides what the service sends; an unlisted name silently takes the default path, so test the routing table and log the effort that was sent.
2. A document is many calls; count them, price them and read the slowest path before comparing models, and treat a cheaper bill with a missing call as a defect.
3. A change is believed only beyond the noise band of the same arm repeated; A/A, first passes and gates give PASS, FAIL or INCONCLUSIVE and the exit code says which.
4. Latency, cost and accuracy are comparable only under an equal execution contract, and a missing contract is UNAVAILABLE, not "close enough".
5. Every silent failure here (stale prefix, stripped image, truncation, cached config, skipped box call) is made visible by one check; none of it proves anything about a real model.

---

Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
