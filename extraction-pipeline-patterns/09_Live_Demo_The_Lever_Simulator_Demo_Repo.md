# 9. Live Demo: The Lever Simulator Demo Repo

Navigation: Previous: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (5 minutes in the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and 40 invented documents. I will pull one lever at a time: rules, a second lane, a crop edge, a hint. Each time you will see the form score move, the per-document list say who got worse, and the verdict say what we are allowed to claim. Nothing here is real data, and every effect size is invented. The lessons are in the shape of the result, not in the numbers."

> Before presenting: everything in the demo is synthetic. Documents are invented, field values come from small invented word lists, and the noise is seeded. **SIMULATION: every effect size in this demo is invented.** The tools print that sentence themselves. Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12, from the demo folder, and `python3 -B tools/capture_expected.py --check` confirmed that the shipped `EXPECTED_OUTPUT.md` equals what the commands print. Where this page trims an output, it says so with a "[... trimmed ...]" line; numbers are never changed. In the A/B blocks the blank lines and the fixed sentence "Same frozen documents; only the reader noise is redrawn per repeat." are also left out. Layout and mapping to the production code are in [[Appendix H: Demo Repo Location and Mapping to Production]].

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages) that makes the idea of [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] runnable. A seeded generator makes 40 invented documents in three layouts, with 8 scored fields. Two noisy readers stand in for Lane A (whole page) and Lane B (crops). Six levers change the configuration. A rule engine, a merge and a validator mirror the service's behaviour. An A/B tool runs seeded repeats and says PASS, FAIL or INCONCLUSIVE.

| Tool | Job | Section in this series |
|---|---|---|
| `tools/world.py` | The 40 documents, 3 layouts, 8 fields and the two noisy readers | [[4. Regions, Crops and Resolution]] |
| `tools/levers.py` | The six levers as functions and 16 named scenarios | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] |
| `tools/rules.py` | A re-implementation of 17 of the 23 rule types the service registers | [[6. Post-Processing Rules: The Deterministic Lever]] |
| `tools/merge.py` | The two merges: inside a lane and across lanes | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] |
| `tools/evaluate.py` | One simulated run, measured per field, per document and per layout | [[7. The Escalation Loop: Seeing What the Model Sees]] |
| `tools/ab.py` | A/A and A/B with seeded repeats, noise band, gates, staged repeats | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] |
| `tools/ladder.py` | Symptom to lever order and cost; the escalation loop | [[7. The Escalation Loop: Seeing What the Model Sees]] |
| `tools/run_demo.py` | The single entry point with eight subcommands | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
lever_simulator_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 28 commands, with exit codes
  tools/
    run_demo.py             entry: world | levers | rules | merge | evaluate | ab | ladder | traps
    world.py  levers.py  rules.py  merge.py  evaluate.py  ab.py  ladder.py  common.py
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    check_parity.py         optional: compare with a real service checkout
  tests/test_demo.py        98 unittest tests
```

```mermaid
flowchart LR
  W[world.py: 40 documents, 8 fields, noisy readers] --> A[Lane A: whole page]
  W --> B[Lane B: crops]
  A --> RA[Lane A rules]
  B --> RB[Lane B rules]
  RA --> M[merge.py: override fields, failed crops]
  RB --> M
  M --> V[validator: same bundle, same rules]
  V --> E[evaluate.py: exact, LOW, per document, per layout]
  E --> AB[ab.py: repeats, noise band, gates, verdict]
```

## Setup (1 minute)

Open a terminal at least 220 columns wide (the widest gate lines are about 200 characters). From the `lever_simulator_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 98 tests ... OK` followed by a `PASS` line for the tests, and `PASS` for the check (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Both commands were run for this page and printed exactly that. Do not edit the demo folder; for changes, copy it to `/tmp` and edit the copy.

## Moment 1: the world (30 seconds)

```
$ python3 -B tools/run_demo.py world
WORLD: synthetic documents, layouts and noisy readers
SIMULATION: effect sizes are invented
40 documents (data seed 7): layout A 22, layout B 12, layout C 6; 8 scored fields plus the meta field formTitle (used by trap 3 only).
Reported document: D005 (layout A, flagged hard for witnessName: the reader misses it most of the time).
Readers: Lane A = whole page (also the validator); Lane B = crops. Every cell draws from its own stream seeded by (noise seed, document, lane, field), so runs are reproducible and a rate change moves a cell only where it crosses its draw.

Fields and invented reader profiles  (fmt = right characters in the reader's own wrong format, a rule can fix it; wrong = misread, a rule cannot; empty = nothing read)
field          kind                                     printed on  Lane A fmt/wrong/empty  Lane B fmt/wrong/empty
-------------  ---------------------------------------  ----------  ----------------------  ----------------------
holderName     name with an ideographic space           A B C       0.60 / 0.03 / 0.01      0.60 / 0.02 / 0.01
birthDate      date printed with an era (ISO expected)  A B C       0.30 / 0.06 / 0.01      0.30 / 0.04 / 0.01
tickMark       checkbox (Yes / No)                      A B C       0.50 / 0.00 / 0.25      0.50 / 0.00 / 0.03
amount         amount, digits only expected             A B C       0.55 / 0.05 / 0.01      0.55 / 0.03 / 0.01
diagnoses      list field ('a / b / c' expected)        A B C       0.55 / 0.05 / 0.02      0.55 / 0.03 / 0.01
witnessName    handwriting-like, noisy                  A B         0.20 / 0.35 / 0.03      0.20 / 0.15 / 0.02
admissionDays  table region on layouts A and B only     A B         0.30 / 0.06 / 0.02      0.30 / 0.03 / 0.01
remarks        blank expected on most documents         A B C       0.00 / 0.05 / 0.05      0.00 / 0.03 / 0.03

Row position of the crop-able fields (fraction of page height); the crops are calibrated on layout A
field          layout A   layout B   layout C
-------------  ---------  ---------  ---------
tickMark       0.28-0.32  0.28-0.32  0.28-0.32
admissionDays  0.58-0.66  0.44-0.52  absent
witnessName    0.78-0.84  0.78-0.84  absent

Default Lane B crops (top-bottom, DPI 300): tickCrop 0.26-0.34 -> tickMark; tableCrop 0.55-0.70 -> admissionDays; signCrop 0.76-0.86 -> witnessName
A crop taller than 0.28 of the page includes neighbouring rows (+0.15 misread chance); a row only partly inside the crop is read clipped (wrong, not empty); a row fully outside is read empty.
[... trimmed: 10 line(s) ...]
```

Exit code 0.

(Trimmed: the list of the first six documents with their invented truth values.) Eight fields, three layouts, two readers. Each field has an invented error profile: `fmt` means the right characters in a wrong format (a rule can fix it), `wrong` means a misread (a rule cannot), `empty` means nothing was read. The handwriting-like field, `witnessName`, has the highest misread chance of the eight. The table field, `admissionDays`, sits at a different height on layout B. Both facts matter later.

**Say:** "Two numbers per field decide which lever is even allowed to help. A format error belongs to a rule. A misread does not."

## Moment 2: rules fix formats, and one regression needs a decision

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules
A/B: baseline 'baseline' vs candidate 'shipping_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%
Target 'form': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  ------
[... trimmed: 9 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE
Regressing cells (1): D009:witnessName
Improving cells (43): admissionDays 2, amount 8, diagnoses 4, holderName 10, remarks 2, tickMark 16, witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
```

Exit code 3.

The form score goes from a band of 50.9 to 56.9 percent to a band of 86.6 to 90.0 percent. No hint, no model change, no second lane: eleven deterministic rules on Lane A. The target says "improved". The verdict is still INCONCLUSIVE, with exit code 3: one document, `D009`, got worse on `witnessName`, in every candidate repeat. One regression is the allowance of this demo; it is a question for a person, not for the tool.

Now the same command with the owner's written acceptance of that one cell:

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules --accept D009:witnessName
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS    1 accepted in writing

Regressing cells (1): D009:witnessName [accepted]
Improving cells (43): admissionDays 2, amount 8, diagnoses 4, holderName 10, remarks 2, tickMark 16, witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

The verdict is PASS, exit code 0, and the output says what a PASS is not: approval. Look at the A/A control in moment 4: the same cell regresses there too, where nothing changed. At the level of one cell and three repeats, some of it is noise; a person decides, and the acceptance is written down.

**Say:** "The cheapest lever won by more than 30 points and the tool still did not let it through on its own. That is the per-document list doing its job."

**What it teaches.** Rules are the only lever with no variance ([[6. Post-Processing Rules: The Deterministic Lever]]), and the per-document gate is separate from the score ([[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]]). Page 8 has the real-world counterparts.

## Moment 3: rule order is semantics

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate rules_wrong_order
A/B: baseline 'baseline' vs candidate 'rules_wrong_order'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  74.7%  78.1%  3.4 pts
Candidate pooled target: 76.0%
Target 'form': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  -----------------
[... trimmed: 1 per-field gate row(s) that PASS ...]
field holderName                  0.0%  worst baseline 22.5%, spread 20.0 pts  FAIL    worse by 22.5 pts
[... trimmed: 7 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  2 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (2): D009:witnessName, D021:holderName
Improving cells (33): admissionDays 2, amount 8, diagnoses 4, remarks 2, tickMark 16, witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field holderName; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
```

Exit code 1.

Same eleven rules, two of them swapped: ideographic spacing runs before whitespace normalisation, so the second rule destroys the first rule's work. The form score still "improves" against the raw baseline (a pooled 76.0 percent), and the name field is at 0.0 percent, worse than the raw reader's worst run of 22.5 percent. Two documents regress, FAIL, exit code 1. The `rules` subcommand shows the same effect on one input:

```
$ python3 -B tools/run_demo.py rules
Order is semantics (same two rules, same input Aoki<IS> Mina)
  normalize_whitespace then ideographic_spacing -> Aoki<IS>Mina
  ideographic_spacing then normalize_whitespace -> Aoki Mina   (the second rule destroys the first rule's work)
A rule that reads another field sees the CURRENT value of that field (trigger 'self', then a value_map renames it to S)
  conditional_null first, value_map after  -> s=<null>
  value_map first, conditional_null after -> s=sig   (the trigger no longer matches)

A typo in a rule type is loud: ValueError: Unsupported postprocess rule type 'strip_whitspace'
[... trimmed: 3 line(s) ...]
```

Exit code 0.

**Say:** "A list of rules is a program, not a set. Swap two lines and a field goes to zero, and the form score hides it."

## Moment 4: the A/A control

```
python3 -B tools/run_demo.py ab --candidate shipping_rules
```

(No `--baseline`: the default baseline is `shipping_rules`, so this compares a configuration with itself.)

```
$ python3 -B tools/run_demo.py ab --candidate shipping_rules
A/B: baseline 'shipping_rules' vs candidate 'shipping_rules' (A/A control: the same configuration on both sides)
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%
Target 'form': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  --------------------------------------------
[... trimmed: 9 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE
Regressing cells (1): D009:witnessName
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 3.

Nothing changed on either side, and the verdict is still not PASS. The noise band is printed: the same configuration scored 88.1 to 89.4 percent on one side and 86.6 to 90.0 percent on the other, purely from redrawn reader noise. Any gain smaller than the band is not evidence. The one regressing cell, `D009:witnessName`, is the same cell as in moment 2.

The command `ab --candidate dpi_lane_a` gives the same result, because DPI on a whole-page profile is not wired in this world (see "Other commands" below).

**Say:** "Before you believe a number, run the control that cannot improve and see how much it moves."

## Moment 5: staged repeats, 1 + 1 first, then 3 + 3

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName --repeats 1
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..101 | candidate seeds 201..201 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   75.0%  75.0%  0.0 pts
candidate  80.0%  80.0%  0.0 pts
Candidate pooled target: 80.0%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                               value  limit                                 status  detail
---------------------------------  -----  ------------------------------------  ------  --------------------------------------------------------------------------------------------------
[... trimmed: 2 per-field gate row(s) that PASS ...]
field birthDate                    90.0%  worst baseline 97.5%, spread 0.0 pts  CHECK   worse by 7.5 pts (one repeat: look at it in the audit)
[... trimmed: 2 per-field gate row(s) that PASS ...]
field diagnoses                    77.5%  worst baseline 80.0%, spread 0.0 pts  CHECK   worse by 2.5 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
[... trimmed: 1 per-field gate row(s) that PASS ...]
field remarks                      95.0%  worst baseline 97.5%, spread 0.0 pts  CHECK   worse by 2.5 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
blank false positives               4.3%  worst baseline 2.1%, spread 0.0 pts   CHECK   worse by 2.1 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
per-document regressions (listed)     27  0 unaccepted at 3 + 3                 LISTED  right became wrong on one repeat; one repeat cannot tell noise from a regression
Regressing cells (27): D001:amount, D001:birthDate, D001:witnessName, D005:holderName, D006:remarks, D007:tickMark, D007:witnessName, D008:birthDate, D008:diagnoses, D011:admissionDays, D012:remarks, D013:admissionDays ...
Improving cells (31): admissionDays 4, amount 3, diagnoses 7, holderName 2, remarks 1, tickMark 6, witnessName 8
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE: audit the listed documents and outputs, then run 3 + 3 (never automatically).
```

Exit code 3.

One repeat per side is a screen. The target went from 75.0 to 80.0 percent; the tool lists 27 regressing cells and four CHECK gates, and it says INCONCLUSIVE with a first-pass hint: CONTINUE, audit the listed documents, then run 3 + 3, never automatically. One repeat has no spread, so it can never be PASS or FAIL. Now the full run:

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  80.0%  87.5%   7.5 pts
Candidate pooled target: 84.2%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 8 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

With 3 + 3 the baseline band is 57.5 to 75.0 percent and the candidate band 80.0 to 87.5 percent: the whole candidate band is above the whole baseline band, no cell regresses, and the verdict is PASS. The 27 "regressions" of the first pass were single-repeat noise.

**Say:** "The first pass told us where to look. It could not tell us what happened. That is why we do not spend six runs on a candidate that failed its screen, and why we do not trust a screen that looks good."

**What it teaches.** Staged repeats are the rule of the BU bug-fix procedure ([[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]], [[7. The Escalation Loop: Seeing What the Model Sees]]). The 2-point first-pass gain is a demo choice, not a repository threshold.

## Moment 6: a second lane without its own rules

```
$ python3 -B tools/run_demo.py ab --candidate second_lane
A/B: baseline 'shipping_rules' vs candidate 'second_lane'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  73.1%  78.8%  5.6 pts
Candidate pooled target: 75.6%
Target 'form': worse
Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  75.6%  worst baseline 88.1%, spread 1.3 pts   FAIL    worse by 12.5 pts
[... trimmed: 2 per-field gate row(s) that PASS ...]
field tickMark                    25.0%  worst baseline 85.0%, spread 7.5 pts   FAIL    worse by 60.0 pts
[... trimmed: 3 per-field gate row(s) that PASS ...]
field admissionDays               50.0%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 40.0 pts
[... trimmed: 1 per-field gate row(s) that PASS ...]
blank false positives              5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  22 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (22): D001:tickMark, D002:tickMark, D004:admissionDays, D004:tickMark, D005:tickMark, D006:tickMark, D008:admissionDays, D020:tickMark, D021:tickMark, D022:admissionDays, D023:admissionDays, D023:tickMark ...
Improving cells (1): witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field tickMark; field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is worse and the bands do not overlap. Rule: a worse target is a failure.
```

Exit code 1.

The second lane has three crops and override fields, but its profile has no rules. Lane B's raw values arrive unmapped, undefaulted and uncleaned, and replace Lane A's clean ones. The form score drops from about 88 to 75.6 percent, `tickMark` falls to 25.0 percent, 22 cells regress, FAIL, exit code 1. The only improvement is one `witnessName` cell. The `merge` subcommand states the reason: each lane applies its own rules before the merge.

**Say:** "A second lane is a second pipeline. If it has no rules, it has none of the format fixes you already paid for."

## Moment 7: a crop calibrated on one layout

```
$ python3 -B tools/run_demo.py ab --candidate second_lane_rules
A/B: baseline 'shipping_rules' vs candidate 'second_lane_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.9%  90.3%  3.4 pts
Candidate pooled target: 88.9%
Target 'form': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 7 per-field gate row(s) that PASS ...]
field admissionDays              68.3%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 21.7 pts
[... trimmed: 1 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  7 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (7): D004:admissionDays, D008:admissionDays, D022:admissionDays, D023:admissionDays, D027:admissionDays, D031:admissionDays, D040:admissionDays
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 1.

Now the second lane has its own rules, and the form score is flat (88.9 percent against a baseline band of 88.1 to 89.4). One field is far worse: `admissionDays` at 68.3 percent, seven documents regressed, all on that field, FAIL. The cause is geometry. The crops were calibrated on layout A; on layout B the table row sits higher. Trace one document of layout B through the two lanes:

```
$ python3 -B tools/run_demo.py merge --doc D004 --scenario second_lane_failures
MERGE: the two merges of the two-lane design
SIMULATION: effect sizes are invented
Trace of D004 (layout B) under scenario second_lane_failures, noise seed 101

field          truth                 A raw               A after A-rules       B crops merged  B after B-rules  final
-------------  --------------------  ------------------  --------------------  --------------  ---------------  --------------------
holderName     Baba<IS>Riko          Baba<IS>Riko        Baba<IS>Riko          (absent)        (absent)         Baba<IS>Riko
birthDate      1954-01-20            1954-01-20          1954-01-20            (absent)        (absent)         1954-01-20
tickMark       No                    <null>              No                    <null>          No               No
amount         45700                 ４５７００               45700                 (absent)        (absent)         45700
diagnoses      migraine / arthritis  migraine/arthritis  migraine / arthritis  (absent)        (absent)         migraine / arthritis
witnessName    Maeda Kaito           Maeda Kaito         Maeda Kaito           Maeda Kaito     Maeda Kaito      Maeda Kaito
admissionDays  12                    12                  12                    <null>          <null>           <null>
remarks        <null>                <null>              <null>                (absent)        (absent)         <null>
birthDateRaw   <null>                S29年1月20日           (absent)              (absent)        (absent)         (absent)

Crop calls: tickCrop: tickMark=<null>; tableCrop: admissionDays=<null>; signCrop: witnessName=Maeda Kaito
Override scope: tickMark, admissionDays, witnessName; protected (failed crops): none
```

Exit code 0.

Read the `admissionDays` row. (The trace uses `second_lane_failures`: the same configuration with 15 percent of crop calls failing, an invented rate; no call failed for this document.) Lane A read `12`, which is the truth. Lane B's crop did not contain the row and returned null. The merged value is null, and so is the final value: Lane B is the trusted reader for its override fields, so its null replaces Lane A's correct value. The crop call did not fail (the "protected (failed crops)" list is empty), so the merge cannot tell a missed row from an empty cell.

The `traps` subcommand cross-tabulates this by layout (trap 4):

```
$ python3 -B tools/run_demo.py traps
TRAP 4: empty vs wrong by layout (field admissionDays: its row sits higher on layout B than the crops assume)
scenario           layout  cells  exact  empty  wrong  false fill
-----------------  ------  -----  -----  -----  -----  ----------
second_lane_rules  A          66     62      1      3           0
second_lane_rules  B          36      0     36      0           0
second_lane_rules  C          18     18      0      0           0
[... trimmed: 7 line(s) ...]
scenario           admissionDays exact (all layouts)  form exact (all fields)  Lane B time    wall
-----------------  ---------------------------------  -----------------------  -----------  ------
second_lane_rules                     80/120 (66.7%)          858/960 (89.4%)        3.9 s  12.0 s
crop_margin                          102/120 (85.0%)          863/960 (89.9%)        5.2 s  12.0 s
crop_edge                            115/120 (95.8%)          893/960 (93.0%)        4.7 s  12.0 s
  Wrong reads scatter; EMPTY reads cluster on one layout: in second_lane_rules admissionDays is 36/36 empty on layout B and fine elsewhere, yet the all-layout figure (80/120 (66.7%)) only looks mediocre. crop_margin reaches layout B but its taller crops add distractors (wrong on layout A rises) and Lane B time; crop_edge moves one edge, reads layout B and keeps the crop under the distractor height. Wall time stays the same while Lane B is faster than Lane A: concurrency hides the cost until it does not.
  Rule: after adding or moving a crop, cross-tabulate empty vs wrong by layout, and render the crop for one document of every layout.
```

Exit code 0.

**Say:** "Wrong reads scatter. Empty reads cluster on one layout. 36 of 36 empty on layout B is a geometry problem, and the all-layout figure of 66.7 percent only looks mediocre."

**What it teaches.** [[4. Regions, Crops and Resolution]] (the empty-versus-wrong signature) and [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] (null replaces). Case G and Case AE on page 8 are the real counterparts.

## Moment 8: one edge, not a margin

```
$ python3 -B tools/run_demo.py ab --candidate crop_margin
A/B: baseline 'shipping_rules' vs candidate 'crop_margin'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  88.1%  90.6%  2.5 pts
Candidate pooled target: 89.5%
Target 'form': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 7 per-field gate row(s) that PASS ...]
field admissionDays              82.5%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 7.5 pts
[... trimmed: 1 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field admissionDays. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 1.

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  90.3%  93.4%  3.1 pts
Candidate pooled target: 92.3%
Target 'form': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 9 per-field gate row(s) that PASS ...]
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

A uniform crop margin of 0.11 reaches layout B but makes every crop taller than 0.28 of the page, which adds neighbouring rows (distractors). The table field recovers to 82.5 percent, still worse than the baseline's worst run by 7.5 points; FAIL, exit code 1. Moving one edge (the table crop starts at 0.42) reads layout B, keeps the crop under the distractor height, and passes: form 92.3 percent, no regressing cell. In the `traps` cross-tab (a different seed set, 101 to 103) the same field reads 115 of 120 (95.8 percent) with the edge move and 102 of 120 (85.0 percent) with the margin. Both candidates show the same simulated wall time per document because the lanes run concurrently; the Lane B time is in the `traps` output (3.9 s, 5.2 s and 4.7 s for the three crop scenarios).

**Say:** "Fix the one edge that is wrong. A bigger margin is a bigger blast radius, and it only looks cheaper."

## Moment 9: contagion through a shared prompt

```
$ python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_shared_a'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  77.5%  90.0%  12.5 pts
Candidate pooled target: 85.0%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  84.4%  worst baseline 90.7%, spread 3.2 pts   FAIL    worse by 6.3 pts
field holderName                  78.3%  worst baseline 92.5%, spread 7.5 pts   FAIL    worse by 14.2 pts
field birthDate                   66.7%  worst baseline 95.0%, spread 5.0 pts   FAIL    worse by 28.3 pts
[... trimmed: 5 per-field gate row(s) that PASS ...]
blank false positives              6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  17 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (17): D001:birthDate, D002:holderName, D004:birthDate, D007:birthDate, D007:holderName, D010:birthDate, D011:birthDate, D012:birthDate, D016:birthDate, D016:holderName, D021:holderName, D026:holderName ...
Improving cells (1): witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field holderName; field birthDate; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
```

Exit code 1.

```
$ python3 -B tools/run_demo.py ab --candidate hint_shared_b --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_shared_b'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  77.5%  90.0%  12.5 pts
Candidate pooled target: 85.0%
Target 'witnessName': improved
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 8 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (1): witnessName 1
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code 0.

Two wordings of the same general hint, on the shared whole-page prompt, for the same field. Both lift `witnessName` to a pooled 85.0 percent. Wording A also flips two other fields (`holderName`, `birthDate`) on a set of documents: 17 cells regress, FAIL. Wording B flips nothing and passes. The flips are deterministic: the same cells move in every repeat. In this world, 3 of the 4 wordings do it, and the split is set by the hint id; the real case that inspired this is one documented case, not a rate.

**Say:** "You cannot tell a safe wording from an unsafe one by reading it. You can tell by the whole-form numbers."

**What it teaches.** [[5. Prompts and Hints: What Works and What Does Not]] (shared-prompt contagion). The crop-based lane for one sparse field is the lever that avoids the problem: `traps` shows it passing at 84.2 percent with no flips. Case J and Case U on page 8.

## Moment 10: fix the reported document

```
$ python3 -B tools/run_demo.py ab --candidate hint_overfit --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_overfit'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  62.5%  72.5%  10.0 pts
Candidate pooled target: 65.8%
Target 'witnessName': within noise
Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
[... trimmed: 8 per-field gate row(s) that PASS ...]
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  3 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL
Regressing cells (3): D001:witnessName, D007:witnessName, D009:witnessName
Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code 1.

A hint that uses the reported document's own characters fixes the reported document (1 of 3 reads right before, 3 of 3 after, according to the `traps` output; the lines that show those invented values are left out of the block below). On the whole set the target is within noise (62.5 to 72.5 percent against 57.5 to 75.0), and three other documents regress in every repeat: FAIL. The trap output shows the verdict and leaves the invented values out here:

```
$ python3 -B tools/run_demo.py traps
TRAP 1: fix the reported document (a hint that uses its own characters)
[... trimmed: 3 line(s) ...]
  On the reported document alone the hint looks like a clean fix. Now the whole set, every document:
[... trimmed: 5 line(s) ...]
  Documents that regressed in every repeat: 3. Target accuracy 57.5%..75.0% (baseline band) vs 62.5%..72.5% (candidate band): within noise.
  A/B verdict on the whole set: FAIL (3 documents regressed in every repeat; the per-document regression gate is FAIL).
  Rule: a pass on the reported document is a hypothesis; the other documents decide. A hint that names this document's characters is overfitting.
[... trimmed: 43 line(s) ...]
```

Exit code 0.

(The page leaves out the three victim documents' invented values; run `traps` to see them. The demo picks the first three documents that the rules read correctly in every baseline repeat so that the regression is attributable. A real over-specific hint does not announce its victims.)

**Say:** "Fixing the reported document is a hypothesis. The other 39 documents decide."

## Moment 11: the escalation ladder

```
$ python3 -B tools/run_demo.py ladder --symptom handwriting_limit
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
Symptom: Handwriting is misread after crop, DPI and two hint attempts
Owning layer: Model limit
Recommended order (stop as soon as it works for every document; measure every document):
step  lever  name               why                                                                              undo             simulated latency
----  -----  -----------------  -------------------------------------------------------------------------------  ---------------  -----------------------------------------
1     3      Crop, margin, DPI  crop and resolution first                                                        config push      crop height dependent (see crop_margin)
2     4      Second lane        second lane for the field                                                        remove two keys  +0.0 s wall (lanes run concurrently)
3     1      Hint or prompt     two hint attempts, general wording                                               config push      0 s (no extra call)
4     E      Escalation loop    escalation loop: at most 3 rounds, user told at the start of each                n/a              8 runs per arm, about 2 minutes per batch
5     5      Model or effort    a different model only with the owner's approval and a full-set run              config push      +9.6 s wall (every call slower)
6     STOP   Stop and ask       negative result: keep as known failure with LOW, change lever, or ask the owner  n/a              n/a
```

Exit code 0.

The ladder is the lever order of page 2 for a given symptom, with undo cost and a simulated latency. For a handwriting field misread after crop, DPI and two hint attempts, the demo lists: crop and resolution, a second lane, two general hints, the escalation loop, a model change only with the owner's approval, and then STOP. Other symptoms give other orders (`ladder --symptom format` starts with a rule). The measured version starts from a field:

```
$ python3 -B tools/run_demo.py ladder --field tickMark
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
Field tickMark under scenario baseline: error classes over seeds 101..103: empty 52, exact 29, format_only 12, wrong 27
Empty reads per layout: A 24/66, B 18/36, C 10/18
Diagnosis: format (a rule-only candidate removes 77 of 91 errors; 14 remain for the next lever)
After the rule lever (scenario shipping_rules) the field reads: exact 106, wrong 14
Re-measured diagnosis: mark_empty (100% of the errors are 'wrong' values of a checkbox: ticked marks that were read empty and then defaulted to No); the next lever follows that symptom: python3 tools/run_demo.py ladder --symptom mark_empty
[... trimmed: 9 line(s) ...]
```

Exit code 0.

Measured from the baseline, a rule-only candidate removes most of the checkbox errors first. After the rules, what is left is missed marks (empty reads that a default turned into "No"): a crop problem, not a rule problem.

Then the loop itself:

```
$ python3 -B tools/run_demo.py ladder --escalate
ESCALATION LOOP on D005 (reported document, hard for witnessName), signCrop, 8 runs per arm; at most 3 rounds, the user is told at the start of each round. A probe pass is a hypothesis, not a fix.

Step 1. View: control arm and diagnostic arm (the extra viewing field), same session
  control    : 2/8 exact, classes {'exact': 2, 'wrong': 6}
  diagnostic : 8/8 exact, classes {'exact': 8}
  Fisher exact p = 0.0070  ->  observer effect: the viewing aid itself changes behaviour (p < 0.10 with 8+ runs per arm)
  release documents, 8 runs each, control vs diagnostic: D001 6->0, D002 8->0, D004 5->5, D006 6->6, D007 6->6
  The diagnostic arm explains where to look; it never scores and is never shipped (it broke release documents).

Round 1: hint change 'positional wording' (strength 0.25, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 3/8 vs same-session baseline 2/8, Fisher p = 1.0000; clearly better (>= +3 exact and p < 0.1): no
  Outcome: dropped after the single pass: not clearly better than the same-session baseline; written down
Round 2: hint change 'step order' (strength 0.40, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 4/8 vs same-session baseline 2/8, Fisher p = 0.6084; clearly better (>= +3 exact and p < 0.1): no
  Outcome: dropped after the single pass: not clearly better than the same-session baseline; written down
Round 3: hint change 'scope wording' (strength 0.70, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 8/8 vs same-session baseline 2/8, Fisher p = 0.0070; clearly better (>= +3 exact and p < 0.1): yes
  Step 4. Audit, then 5 release documents x 8 runs, baseline -> candidate: D001 6->0, D002 8->8, D004 5->7, D006 6->7, D007 6->8
  Outcome: not effective: release document(s) D001 regressed

STOP after 3 round(s): negative result. Ask the owner: keep as a known failure with LOW confidence, change the lever, or ask about a model change.
Record each round: hint hash, n, exact rates, failure classes, hypothesis (no values), regressing documents.
```

Exit code 0.

Step 1 shows the observer effect: the extra viewing field changes behaviour (2 of 8 against 8 of 8, Fisher p = 0.0070), and it broke release documents, so it is never shipped. Rounds 1 and 2 are dropped after one pass. Round 3 looks clearly better on the reported document (8 of 8 against 2 of 8) and then regresses release document `D001` from 6 to 0. The loop ends after 3 rounds with a negative result and a question for the owner. In the repository the probe procedure is the same shape; the "clearly better" test (at least 3 more exact reads and p below 0.1) is a demo choice. Case B on page 7 and 8.

**Say:** "Stopping is an outcome. Three rounds, a written negative result, and a question for the owner."

## Moment 12: the pin copied from wrong ground truth

```
python3 -B tools/run_demo.py traps
```

The full `traps` run prints all four traps (reported document, contagion, pin, empty-versus-wrong by layout). The pin trap:

```
$ python3 -B tools/run_demo.py traps
TRAP 3: a pin copied from wrong ground truth (formTitle; the ground truth file has the same typo on every row)
configuration                                 exact vs ground truth file  exact vs the real form  HIGH rows  HIGH and wrong vs the real form
--------------------------------------------  --------------------------  ----------------------  ---------  -------------------------------
no pin                                                       0/40 (0.0%)          40/40 (100.0%)      40/40                             0/40
pin copied from the ground truth                          40/40 (100.0%)             0/40 (0.0%)      40/40                            40/40
same pin, older validator that skipped rules              40/40 (100.0%)             0/40 (0.0%)       0/40                             0/40
  Ground-truth audit on the no-pin run: primary and validator agree with each other and differ from the ground truth on 40/40 rows: suspect ground truth = True.
  The pin raises the score to 100 percent against the ground truth while the real form is now wrong on every row; with the current service the validator runs the same rules, so it agrees and the wrong title is HIGH.
  With a validator that skipped the rules (the older behaviour page 6 describes) the same pin made every row LOW. Either way: check the reference before copying a value out of it.
[... trimmed: 21 line(s) ...]
```

Exit code 0.

The ground truth file has the same typo on every row. A pin rule copied from it scores 40 of 40 against the file and 0 of 40 against the real form, and every wrong title is HIGH, because the validator runs the same rules and agrees. With a validator that skipped the rules (the older behaviour page 6 describes), the same pin made every row LOW. The tool's ground-truth audit flags it before the pin: primary and validator agree with each other and differ from the ground truth on 40 of 40 rows.

**Say:** "A pin is the strongest rule you can write, so check the reference before you copy a value out of it."

## Other commands (each was run; all verdicts are in `EXPECTED_OUTPUT.md`)

| Command | What it shows | Verdict | Exit code |
|---|---|---|---|
| `ab --candidate rules_default_remarks` | A default turns blanks into values: `remarks` 10.8 percent, blank false positives 75.9 percent, 31 cells regress | FAIL | 1 |
| `ab --candidate dpi_lane_a` | DPI on a whole-page profile is not wired: the result is the A/A | INCONCLUSIVE | 3 |
| `ab --candidate strong_model` | A stronger model passes (form 93.8 percent) at a simulated 21.6 s wall time per document against 12.0 s | PASS | 0 |
| `ab --baseline second_lane_legacy --candidate second_lane_failures` | The older non-null-only merge hid crop misses; the current null-replaces rule makes them loud: `admissionDays` 73.3 percent, 5 cells regress | FAIL | 1 |
| `ab --candidate nope` | An unknown scenario names the valid ones | usage error | 2 |
| `merge --doc D999` | An unknown document | usage error | 2 |

The model row is the lesson of the lever ladder: it can pass the gates and still cost 80 percent more time on every call (21.6 against 12.0 seconds in this world), and a PASS is not approval.

## The three-command version (core path)

| # | Command | One sentence |
|---|---|---|
| 1 | `python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules` | "Rules fix formats: a big gain, and one document that got worse still needs a person." |
| 2 | `python3 -B tools/run_demo.py ab --candidate second_lane_rules` | "A second lane with a crop calibrated on one layout loses a whole field on another, and the form score hides it." |
| 3 | `python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName` | "The target improves, other fields flip, and only the per-document list shows it." |

## How to run it live in 10 minutes

| Minute | Moment | Command | Land this |
|---|---|---|---|
| 0:00 | Setup | `python3 -B -m unittest discover -s tests` and `python3 -B tools/capture_expected.py --check` (before the audience arrives) | It is real code with tests |
| 0:00 | 1. World | `python3 -B tools/run_demo.py world` | Two numbers per field decide the lever |
| 0:30 | 2. Rules, one regression | `ab --baseline baseline --candidate shipping_rules`, then `--accept D009:witnessName` | Big gain, one cell for a person |
| 2:00 | 3. Rule order | `ab --baseline baseline --candidate rules_wrong_order` | Order is semantics |
| 3:00 | 4. A/A | `ab --candidate shipping_rules` | The noise band |
| 4:00 | 5. Staged repeats | `ab --candidate crop_edge --target witnessName --repeats 1`, then without `--repeats` | A screen is not a result |
| 5:30 | 6 and 7. Second lane | `ab --candidate second_lane`, `ab --candidate second_lane_rules`, `merge --doc D004 --scenario second_lane_failures` | Rules per lane; empty reads cluster by layout |
| 7:00 | 8. Edge or margin | `ab --candidate crop_margin`, `ab --candidate crop_edge` | One edge, not a margin |
| 7:45 | 9. Contagion | `ab --candidate hint_shared_a --target witnessName` | Whole-form numbers or nothing |
| 8:30 | 10 and 11. Reported document, ladder | `traps` (trap 1), `ladder --escalate` | The other documents decide; stopping is an outcome |
| 10:00 | Close | Ask: "Which of these would your last fix have failed?" | The A/A and the list |

Tips for the stage:

- Run each command once before the audience arrives, so the terminal history holds them. Press the up arrow instead of typing.
- Use a wide terminal (220 columns) or pipe a command to `less -S` to avoid wrapped tables.
- Skip the per-field gate rows when you are short on time; the target line, the regressing cells and the verdict carry the story.
- Say "simulation" each time an effect size appears.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers differ from this page | A different Python minor version can change the random streams (the demo was tested on 3.12 only), or someone edited a tool | Run `python3 -B tools/capture_expected.py --check`; use `EXPECTED_OUTPUT.md` as the reference |
| `capture_expected.py --check` prints FAIL and exits 1 | The shipped `EXPECTED_OUTPUT.md` differs from what the commands print now (another Python version or an edit) | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` |
| Tables are wrapped and unreadable | Terminal narrower than about 200 columns | Widen the window, reduce the font, or pipe to `less -S` |
| `error: ...` and exit code 2 | An unknown scenario, symptom or document (the message lists the valid choices) | Read the message; exit code 2 means "usage", never a verdict |
| Exit code 1 or 3 looks like a crash | It is the lesson: 1 is FAIL, 3 is INCONCLUSIVE | Run `echo $?` and say what the code means |
| `ModuleNotFoundError` from `check_parity.py` | It imports the real service code and needs the service's own Python | Skip it on stage; it is optional (see [[Appendix H: Demo Repo Location and Mapping to Production]]) |
| A command shows no output | A pipe to `head` or `grep` that matched nothing | Run it without the pipe |
| `python3: command not found` | Python 3 is not installed or not on the path | Use `EXPECTED_OUTPUT.md`; do not install on stage |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show how the levers behave, not how our forms perform. Page 8 has the one-case numbers." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| Any real document, image, tokenisation, retries or provider drift | The two lanes read the same simulated page; each session here is perfectly reproducible, real sessions drift | [[7. The Escalation Loop: Seeing What the Model Sees]] |
| Real effect sizes | Every rate, latency and contamination share is invented: **SIMULATION** | Page 8 for one-case numbers |
| 6 of the 23 rule types: `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` | Product-line specific or dependent on today's date; era boundaries inside a year are ignored by the world's era printer | [[Appendix D: Post-Processing Rule Catalogue]] |
| The validator's full comparator | The demo uses a normalised equality, HIGH or LOW only; the service has more tiers | The confidence economics series |
| The regression gate's thresholds | One cell of allowance, floors of 2 and 5 points, a 2-point first-pass gain are demo choices, not repository thresholds | [[Appendix E: Lever Decision Rules]] |
| The release set, the BU pack, a latency budget, an owner | A PASS here is never approval | [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] |
| Hint drift between sessions | Real hint scores swing with trivial wording | [[5. Prompts and Hints: What Works and What Does Not]] |
| The real merge of segments inside a lane in all its shapes | Mirrored and checked, but on small cases | [[Appendix H: Demo Repo Location and Mapping to Production]] |

Two smaller limits. Forty documents and eight fields is a small sample on purpose: it makes the noise visible, and with 3 + 3 repeats an A/A can still separate by chance (the seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds). And the first three victims of trap 1 are chosen by the demo so that the damage is attributable.

## Key takeaways

1. One folder, eight subcommands, 40 invented documents: every claim on pages 2 to 7 is a command you can run, with the exit code as part of the answer.
2. Rules are the cheapest and quietest lever; their order is semantics; each lane has its own.
3. Geometry problems show as empty reads that cluster on one layout; move the one wrong edge, do not widen every crop.
4. A shared-prompt hint can lift its target and flip other fields; only the per-document list and an A/A control show it.
5. A first pass is a screen; INCONCLUSIVE (exit code 3) and STOP are legitimate answers; a PASS is not approval.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[4. Regions, Crops and Resolution]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
