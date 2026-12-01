# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Threshold and Gate Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the confidence economics demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the "Expected" lines and explain any difference. Do not show the answer key before the user has tried. All data is synthetic and every money figure is ILLUSTRATIVE and fictional. Every step on this page was run when the page was written (2026-11-27, Python 3.12.4). If the numbers differ, the first thing to check is `python3 tools/capture_expected.py --check`. Never let the user load real documents into the demo (see [[Appendix H: Demo Repo Location and Mapping to Production]]).

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `confidence_economics_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 60 minutes for all five exercises, about 30 for exercises 1, 3 and 5.

Work in the `confidence_economics_demo/` folder. The tools write nothing while you run them (only `generate_data.py` and `capture_expected.py` write, and you do not need them). Exercise 2 edits a parameter file, so it works on a copy under `/tmp`; never edit the shipped files. Output is deterministic: the same command prints the same numbers on any day. Run the baseline first:

```
export PYTHONDONTWRITEBYTECODE=1
python3 -m unittest discover -s tests
python3 tools/capture_expected.py --check
```

Expected: `Ran 112 tests ... OK` (about 6 seconds), then `PASS`. If the baseline is not green, stop and fix that first. Use a terminal at least 200 columns wide; the A/B tables are wide. To see an exit code, run `echo $?` right after a command. The exit codes of the demo: `0` OK or PASS, `1` FAIL or blocked, `2` bad usage, `3` INCONCLUSIVE or provisional ([[Appendix C: Command Reference]]).

## Exercise 1: predict, then measure, what a stronger validator changes

**Goal.** Practice the four outcomes and the idea of page 5, option C: improving a reader shifts the whole trade-off. You commit to predictions before you look, and then check them against the baseline, the stronger validator and the noise band.

**Steps.**

1. On paper, predict for the stronger validator (same primary, same documents) whether each of these goes up, down or stays the same: LOW rate, false alarms (LOW, primary right), caught errors (LOW, primary wrong), escaped HIGH-wrong, primary accuracy. Add a guess for the field whose LOW rate falls the most.
2. Run the baseline and write down its four outcomes and its per-field LOW counts:

```
python3 tools/run_demo.py metrics
```

3. Run the stronger validator and compare:

```
python3 tools/run_demo.py metrics --scenario stronger_validator
```

4. Ask whether the change is bigger than the noise:

```
python3 tools/run_demo.py ab --candidate stronger_validator
```

**Expected.**

- Step 2: `Four outcomes: HIGH-correct 410 | escaped HIGH-wrong 7 | false alarm (LOW, primary right) 41 | caught error (LOW, primary wrong) 22`; LOW rate 13.1 percent (63 / 480); accuracy 94.0 percent (451 / 480).
- Step 3: `HIGH-correct 435 | escaped HIGH-wrong 7 | false alarm ... 16 | caught error ... 22`; LOW rate 7.9 percent (38 / 480); LOW false positive rate 42.1 percent (it was 65.1); review rows per caught error 1.7 (it was 2.9); accuracy unchanged at 94.0 percent. The per-field LOW counts fall from 9, 6, 5, 3, 10, 13, 11, 6 to 7, 4, 3, 1, 7, 7, 5, 4 (field order as in the table). The largest fall is 6 rows, in two fields.
- Step 4: exit code 0, `Target 'low_rate': improved` (baseline band 12.3 to 13.1 percent, candidate band 7.3 to 9.0 percent), `VERDICT: PASS`.

**Think about.** (a) Why did the escaped HIGH-wrong not move, and why is the accuracy exactly the same? (b) Which two fields gained most, and what do they have in common? (c) The PASS says "improved beyond the noise band". What does it not say? (d) Write one sentence for the director that uses the two bills of page 5 and no word "accuracy".

## Exercise 2: choose the comparator and justify it with the economics model

**Goal.** See that the lenient or strict choice is a price decision with three inputs that the repository does not hold (minutes per row, cost of a wrong value, reviewer capacity), and learn to read the break-even values.

**Steps.**

1. Measure what the stricter comparator does to the same cells:

```
python3 tools/run_demo.py metrics --comparator experiment
```

2. Price both comparators with the demo's ILLUSTRATIVE parameters. A is lenient (service comparator), B is strict (experiment comparator):

```
python3 tools/run_demo.py economics
```

3. Make a throwaway copy, change the cost of one wrong value from 10 to 2 in the copy, and run the model there (on Linux use `sed -i` without the empty quotes):

```
rm -rf /tmp/ex2
cp -R . /tmp/ex2
sed -i '' 's/"cost_per_wrong_value": {"value": 10.0/"cost_per_wrong_value": {"value": 2.0/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
```

4. Repeat with two reviewers and then three, other parameters as shipped:

```
rm -rf /tmp/ex2
cp -R . /tmp/ex2
sed -i '' 's/"reviewers_available": {"value": 1,/"reviewers_available": {"value": 2,/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
sed -i '' 's/"reviewers_available": {"value": 2,/"reviewers_available": {"value": 3,/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
```

5. Repeat with five minutes per reviewed cell instead of one:

```
rm -rf /tmp/ex2
cp -R . /tmp/ex2
sed -i '' 's/"minutes_per_reviewed_cell": {"value": 1.0,/"minutes_per_reviewed_cell": {"value": 5.0,/' /tmp/ex2/economics_params.json
python3 /tmp/ex2/tools/run_demo.py economics | grep -E "^(TOTAL|Feasible|Reviewers|Break-even)"
rm -rf /tmp/ex2
```

6. Write a decision in two sentences: which comparator you would run, under which parameters, and which number you would ask the owner for first.

**Expected.**

- Step 1: LOW rate 17.7 percent (85 / 480), escaped HIGH-wrong 4 / 480, LOW error recall 86.2 percent (25 / 29), false alarms 60, caught errors 25. Compared with the baseline: 22 more LOW rows, of which 19 were right and 3 were wrong.
- Step 2: `TOTAL cost 26,493 19,097 -7,396`; `Feasible with 1 reviewer(s) NO NO`; `c* = ... 2.39 units`; `m* = 4.18`.
- Step 3: `TOTAL cost 10,382 10,764 +382` (the lenient option A is cheaper); still `NO NO` for feasibility; `c*` is still 2.39 and `m*` is now 0.84, because `m*` depends on the assumed cost of a wrong value.
- Step 4: with two reviewers `Feasible with 2 reviewer(s) yes NO`; with three `yes yes`. The totals stay `26,493 19,097`.
- Step 5: `TOTAL cost 51,910 53,819 +1,910` (A cheaper); `c* = ... 11.96 units`; `m* = 4.18`; `Reviewers needed 7.56 10.33`.

**Think about.** (a) At the shipped parameters strict B is cheaper by 7,396 units, and still you may not run it. Why? (b) What exactly changed `c*` in step 5, and why did `m*` not change? (c) Which of the five parameters do you own, and which would you ask whom for? (d) The strict comparator caught 3 more errors for 22 more reviewed rows. Is that a good trade? Compute the review rows per extra caught error and say what you would need to know.

## Exercise 3: find the field hidden by the form-wide denominator

**Goal.** Find a field-level LOW problem that a form-wide number hides, localise it to a layout variant, and see why a count beside the rate matters.

**Steps.**

1. Compare the form-wide LOW rate of the baseline (you have it from Exercise 1) with the scenario `region_miss`:

```
python3 tools/run_demo.py metrics --scenario region_miss
```

2. In the per-field table, find the field whose LOW rate is far above the rest. Read the line `Blank cells: missing prediction ...` and compare it with the baseline's.
3. Localise it to a layout variant, and read the interval for the small variant:

```
python3 tools/run_demo.py traps
```

4. See what a form-wide limit and a per-field limit say (ILLUSTRATIVE thresholds, 3 repeats):

```
python3 tools/run_demo.py gate --scenario region_miss
```

**Expected.**

- Step 1: LOW rate 17.5 percent (84 / 480) against 13.1 percent for the baseline. A change that looks mild.
- Step 2: `amount  60  40.0% (24/60)` (baseline 5.0 percent, 3 / 60) with `LOW error recall 100.0% (23/23)*`; `Blank cells: missing prediction 5.6% (23/413) of non-empty truth` (baseline `0.0% (0/413)`): the primary reader returned nothing.
- Step 3: `1b` shows `field amount LOW rate 40.0% (24/60)`; the layout table in `2a` shows A `1` of 36 rows LOW, B `20` of 21 (95.2 percent) and C `3` of 3 (100.0 percent, interval [43.8%, 100.0%], flagged `TINY-N`).
- Step 4: exit code 1. The business thresholds show `low_rate_form_wide (ILLUSTRATIVE) 17.22% <= 20.00% PASS` next to `low_rate_per_field (ILLUSTRATIVE) 46.67% (amount, 84/180 rows) <= 30.00% FAIL`. The condition status is `blocked` because the mean canonical accuracy is `88.54%` against a limit of 90 percent.

**Think about.** (a) The form-wide LOW rate passes the ILLUSTRATIVE limit and the field fails. Which is the right number to give a reviewer manager? (b) Layout C shows 100 percent LOW. Why is layout B the better evidence? (c) All 23 wrong amount rows were LOW, so the recall is 100 percent. Is that good news? What would the same failure look like if both readers shared the crop and both read empty (see Case Z in [[8. Case Studies: Numbers That Moved]])? (d) Which artifact would you open first in a real project: the per-cell primary and validator values for the 24 LOW rows, or a new prompt?

## Exercise 4: spot the shared-bias failure and name the control that could catch it

**Goal.** See that agreement is not truth: the signal stays calm while wrong values pass, and work out which control, inside or outside the confidence signal, can see it.

**Steps.**

1. Run the shared-bias scenario and compare it with the baseline on five numbers: LOW rate, escaped HIGH-wrong, HIGH precision, LOW error recall, accuracy.

```
python3 tools/run_demo.py metrics --scenario shared_bias
```

2. Find the two fields with the most escaped HIGH-wrong rows in the per-field table.
3. Ask the gates and the A/B tool:

```
python3 tools/run_demo.py gate --scenario shared_bias
python3 tools/run_demo.py ab --candidate shared_bias --target escaped_high_wrong
```

4. Try the obvious fix, a stricter comparator, on the same cells:

```
python3 tools/run_demo.py metrics --scenario shared_bias --comparator experiment
```

5. List every control you could add, and mark for each one whether the demo can test it.

**Expected.**

- Step 1: LOW rate 12.9 percent (62 / 480; baseline 13.1), escaped HIGH-wrong 15 / 480 = 3.1 percent (baseline 7 / 480), HIGH precision 96.4 percent (baseline 98.3), LOW error recall 58.3 percent, 21 / 36 (baseline 75.9), accuracy 92.5 percent (baseline 94.0). The queue looks the same; the silent errors more than double.
- Step 2: `policyNo` `10.0% (6/60)` and `diagnosisText` `10.0% (6/60)` escaped HIGH-wrong.
- Step 3: `gate` exits 1 and shows `high_precision 94.77% >= 96.00% FAIL` and `escaped_high_wrong 4.58% <= 4.00% FAIL`, `Condition status: blocked`. `ab` exits 1, `Target 'escaped_high_wrong': worse`, `VERDICT: FAIL`.
- Step 4: escaped HIGH-wrong `12 / 480` (2.5 percent), LOW rate 17.5 percent (84 / 480): the stricter comparator removes 3 of the 15 and adds 22 LOW rows. The other 12 are exact agreements on a wrong value.

**Think about.** (a) Why did the LOW rate not move, and why can no comparator rule fix this? (b) Which controls outside the signal can catch a shared error? (c) The gates caught it only because the demo has ground truth. In a real UAT table, what do you have instead? (d) Which control would you propose to the owner, and what does it cost in reviewer time?

## Exercise 5: read an A/B verdict as INCONCLUSIVE and decide what to run next

**Goal.** Read exit code 3 correctly, find out why a verdict is inconclusive, and choose the next experiment without cheating (choosing the target after you saw the result).

**Steps.**

1. The change `normalisation_fix` (a post-process that removes format noise from both readers) with the target you declared before the run, the LOW rate:

```
python3 tools/run_demo.py ab --candidate normalisation_fix
echo $?
```

2. Read the noise band table and the gate table. Which gates fail, and which are within noise?
3. Try the obvious remedy, more repeats:

```
python3 tools/run_demo.py ab --candidate normalisation_fix --repeats 6
```

4. Try the other remedy, more documents (one frozen sample of 120 instead of 60):

```
python3 tools/run_demo.py ab --candidate normalisation_fix --docs 120
```

5. The temptation: run the same change with a different target.

```
python3 tools/run_demo.py ab --candidate normalisation_fix --target escaped_high_wrong
```

6. Write what you would tell the owner, and what you would run next.

**Expected.**

- Step 1: `Target 'low_rate': within noise`; `VERDICT: INCONCLUSIVE`; `- target 'low_rate' is within the baseline noise band. Rule: a change smaller than the band is not evidence.`; exit code 3. Baseline band for the LOW rate 12.3 to 13.1 percent, candidate band 9.6 to 12.3 percent (the bands touch at 12.3).
- Step 2: every modelled gate is `PASS` (four are `SKIP`). Nothing failed; the only reason is the target.
- Step 3: still `INCONCLUSIVE` (exit 3). The baseline band for the LOW rate is now 12.3 to 14.4 percent (spread 2.08 points) and the candidate band 9.6 to 12.5 percent. More repeats widened the min-to-max band.
- Step 4: `Target 'low_rate': improved`; `VERDICT: PASS`, exit code 0. Baseline band 11.8 to 13.2 percent, candidate band 10.2 to 11.6 percent. A PASS is not approval.
- Step 5: `Target 'escaped_high_wrong': improved`, `VERDICT: PASS`, exit code 0 (candidate band 0.4 to 0.8 percent against 1.7 to 2.3 percent).

**Think about.** (a) What does exit code 3 permit you to say? (b) Why did six repeats not help but 120 documents did? (c) Is step 5 a legitimate way out? (d) In a real project you cannot add 60 documents by running a command. What would adding them cost, and what is the cheaper alternative to try first?

---

## Answer key

### Exercise 1

- The escaped HIGH-wrong did not move because the primary did not move: the escaped values are wrong values on which the two readers agree, and a better second reader does not disagree with an agreeing pair (the 7 are the same cells). The accuracy is the accuracy of the primary against ground truth, which is the same.
- The two fields that fell most (6 rows each) are `diagnosisText` (13 to 7) and `checkbox` (11 to 5). `checkbox` is the one with the cheaper validator's default fill in blank boxes (the `blank box, default filled` row of the comparator table); the stronger validator fills fewer defaults, so false alarms disappear. `diagnosisText` is the long free-text field, where the cheaper validator made the most errors and format variants (the pairs the comparator labels `fuzzy`). Both are false alarms, not errors of the primary.
- The PASS says that the whole candidate band lies beyond the whole baseline band and that no modelled gate failed. It does not say anything about latency, retries, a per-document check or approval.
- A sentence for the director: "The review queue fell from 63 to 38 rows per 480 and the share of needless rows from 65 to 42 percent, while the silent wrong values stayed at 7 per 480; the cost is a stronger second reader on every document."

### Exercise 2

- (a) Capacity: with one reviewer neither option is feasible (needed 1.51 and 2.07 reviewers). Money does not overrule capacity. The choices are more reviewers, a better reader (Exercise 1), or a lenient comparator with a lower queue and more silent errors.
- (b) Minutes per cell. The break-even `c*` is the extra review cost divided by the wrong values avoided; five times the minutes make the extra review five times dearer, so `c*` rises from 2.39 to 11.96 and the assumed 10 now sits below it. `m*` is the break-even of minutes and does not depend on the assumed minutes, so it stays 4.18.
- (c) The reviewer manager owns minutes per row and capacity; the director owns the cost of a reviewer hour; the business owner, with the BU, owns the cost of a wrong value (ideally per field); the share of wrong values a reviewer fixes (`share_of_wrong_fixed_by_reviewer`, shipped as 1.0) comes from a sample of reviewed work. The volumes come from operations. All five are ILLUSTRATIVE in the demo.
- (d) 22 extra review rows for 3 extra caught errors: about 7.3 rows per extra caught error. Whether that pays depends on the cost of a wrong value in the 3 caught cases and the minutes per row; the demo's break-even (`c*` 2.39 and `m*` 4.18) answers it for the invented numbers. Note that the money model also counts the avoided silent errors (972 over the scaled period, a different number because the rows are scaled to 100,000 and pooled over three repeats).
- A good decision names `c`, `m` and capacity, for example: "Under c = 10 and m = 1 the strict comparator is cheaper, but it needs 2.07 reviewers and we have one, so we run the lenient comparator until capacity or a better validator arrives; we ask the business owner for the cost of a wrong value in the two claim-critical fields first." Any answer that ignores capacity is incomplete. Record it with the template in [[Appendix A: Templates]].

### Exercise 3

- (a) The field number. A form-wide LOW rate of 17.5 percent passes a 20 percent limit, and 40 percent of the amount rows go to review. Give the reviewer manager the per-field count (24 of 60, or 84 of 180 over three repeats) so that the queue can be sized for that field.
- (b) Layout B has 21 rows (20 LOW); layout C has 3. The interval on 3 rows (43.8 to 100 percent) is wide; the interval on layout B is [77.3%, 99.2%]. Both say the same thing, but only B carries weight. Say "directional" for C.
- (c) It is good news in this scenario because only the primary reader misses the region: the validator reads the amount, the two disagree, and all 23 wrong amount rows are caught. The cost is the queue. If both readers use the same crop and both read empty, the pair agrees (both empty is HIGH) and the empty value is a wrong value that escapes. The demo does not model that case. The control is to cross-tabulate empty against ground truth and against layout, as in page 8, Case Z.
- (d) The per-cell values of the 24 LOW rows, split by layout: you would see empty primary readings clustered on two layouts, which points at a region or crop failure and not at a prompt. See [[6. What Drives LOW: A Root-Cause Taxonomy]].

### Exercise 4

- (a) The LOW rate did not move because the comparator sees two equal readings: shared errors are HIGH. No comparator rule can fix it: 12 of the 15 escaped values are exact agreements on a wrong value, and the strict comparator in step 4 only removes the 3 that agreed through the normalised tier. A stricter rule cannot distinguish an agreeing wrong pair from an agreeing right pair.
- (b) Controls outside the signal: a reviewed sample of HIGH rows (an audit of values nobody flagged); a gate on HIGH precision from that sample; field-specific rules (a format or checksum rule for an identifier such as `policyNo`); a third reader of a different kind (another model family, or a non-model reader) for claim-critical fields; and a feedback path from downstream corrections into the ground truth. The demo can test only the gate on HIGH precision, because it has ground truth.
- (c) In a real UAT table you have the HIGH and LOW labels and the data-quality counts, but no ground truth. You can measure the LOW rate and the workload; you cannot measure the silent errors until a reviewed sample exists ([[10. Minimum Version You Can Adopt Tomorrow]], and the UAT workflow in [[Appendix C: Command Reference]], section A).
- (d) An example: audit a random sample of HIGH rows per form-field pair every month, starting with the claim-critical fields. The cost is the audited rows times the minutes per row. A sample of 100 HIGH rows per field with an expected precision of 96 percent gives about 4 errors to learn from, which is still directional. Record the choice and its owner in a decision record.

### Exercise 5

- (a) Exit code 3 permits: "not proven, measure more". It does not permit "no effect" and it does not permit "approved".
- (b) The band is the minimum to maximum over the baseline repeats, so more repeats can only make the baseline band wider: with six repeats it grew from 12.3 to 13.1 percent to 12.3 to 14.4 percent, and the candidate band (9.6 to 12.5 percent) overlapped it. More documents make each repeat less noisy: with 120 documents the candidate band narrowed from 9.6 to 12.3 percent (2.7 points) to 10.2 to 11.6 percent (1.4 points), and the two bands separated. Be careful with the baseline band, though: it is estimated from three repeats, and it was wider with 120 documents (1.46 points) than with 60 (0.83 points). That is chance in the estimate of the noise, and a reason to repeat the PASS rather than to celebrate it.
- (c) No, if the target was declared as the LOW rate before the run. Switching to the metric that happened to pass after you saw the result is the cheat the three-answer verdict is built to prevent. It is legitimate as an exploratory finding, recorded as such ("the change lowers escaped HIGH-wrong in this sample"), with a new run in which that target is declared up front.
- (d) More documents mean more ground truth: reviewed values for each new cell. The cheaper alternatives to try first: narrow the target to the fields the change was meant for (a per-field target on fewer, better-chosen cells), check the per-cell flips between repeats ([[7. Changing Confidence Safely]], rule 2), and state in writing that the change is not proven for the LOW rate, with a plan to repeat on the next sample.

---

Related: [[9. Live Demo: The Confidence Economics Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[Appendix A: Templates]]

Back to [[Home]]
