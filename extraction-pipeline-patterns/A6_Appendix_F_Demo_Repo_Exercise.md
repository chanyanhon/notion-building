# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Lever Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the lever simulator demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number in the key was produced by running the command on 2026-11-27 with Python 3.12. Every effect size in the demo is invented (SIMULATION): never quote one as evidence about a real form or model. If the user's numbers differ, first check the Python minor version and whether a tool was edited; do not "correct" the user's output to match the key.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `lever_simulator_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 60 minutes for all five exercises, 10 to 15 minutes each.

Work in the `lever_simulator_demo/` folder. The tools write nothing while you run them (only `capture_expected.py` writes, and you do not need it). Exercise 3 edits a parameter: do it in a copy under `/tmp`, never in the original.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 98 tests ... OK`, then `PASS` lines. If the baseline is not green, stop and fix that first. Use a terminal at least 220 columns wide; the A/B gate tables are wide. To see an exit code, run `echo $?` right after a command.

All numbers are SIMULATION: invented effect sizes. The lesson is the shape of each result.

## Exercise 1: predict, then measure, what rules can and cannot fix

**Goal.** Practice the idea of page 6: rules are the deterministic lever. They fix formats; they cannot fix a misread. You commit to a prediction before you look.

**Steps.**

1. Run the world and read the invented reader profiles: for each field, the `fmt`, `wrong` and `empty` rates of Lane A.

```
python3 -B tools/run_demo.py world
```

2. On paper, predict which of the eight fields gains the most when the shipping rule set (11 rules on Lane A) is added, and which gains the least.
3. Measure the raw baseline and the rules scenario (same seeds, 101 to 103):

```
python3 -B tools/run_demo.py evaluate --scenario baseline
python3 -B tools/run_demo.py evaluate --scenario shipping_rules
```

4. Write down, for each, the overall exact rate, the `HIGH-wrong rows` total, and the field with the smallest gain.
5. Now ask the tool for a verdict, with different seeds on the candidate side, and note the exit code:

```
python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules
echo $?
```

6. Repeat with the owner's written acceptance of the listed regression and compare:

```
python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules --accept D009:witnessName
echo $?
```

**Questions.**

- Which field gained the least, and what in step 1 predicted it?
- What happened to the escaped HIGH-wrong rows? Why does the form score understate this?
- Why is the verdict not PASS in step 5 although the target improved? What changed in step 6, and what did not?

## Exercise 2: order and lanes: two ways to lose a field with correct rules

**Goal.** See that order is semantics and that each lane has its own rules.

**Steps.**

1. Read the order examples:

```
python3 -B tools/run_demo.py rules
```

Find the "Order is semantics" block and the one about a rule that reads another field.

2. Run the candidate that swaps two rules:

```
python3 -B tools/run_demo.py ab --baseline baseline --candidate rules_wrong_order
```

3. Read the third section of the merge output:

```
python3 -B tools/run_demo.py merge
```

4. Run a second lane that has no rules of its own, and list the regressions against the rules-only scenario:

```
python3 -B tools/run_demo.py ab --candidate second_lane
python3 -B tools/run_demo.py evaluate --scenario second_lane --against shipping_rules
```

**Questions.**

- In step 2, the form score is better than the raw baseline. Which field is at 0.0 percent, and which gate said so?
- In step 4, which two fields regress, and what do they have in common?
- Which production file holds the rule engine, and where does the real service apply Lane B's rules? (See [[Appendix H: Demo Repo Location and Mapping to Production]].)

## Exercise 3: empty versus wrong by layout, and moving one edge

**Goal.** Read the empty-versus-wrong signature and see that one coordinate decides the cell.

**Steps.**

1. Run the crop scenarios and the cross-tab:

```
python3 -B tools/run_demo.py ab --candidate second_lane_rules
python3 -B tools/run_demo.py merge --doc D004 --scenario second_lane_failures
python3 -B tools/run_demo.py traps
```

In the output of `traps`, read trap 4: for each scenario, the layout A, B and C rows with the columns `exact`, `empty`, `wrong`.

2. Copy the demo and change the edge:

```
cp -R lever_simulator_demo /tmp/lsd_copy
```

Open `/tmp/lsd_copy/tools/levers.py`, find the function `_crop_edge` and the value `top=0.42`. Predict, for each of the values 0.58, 0.50 and 0.30, what layout B will look like (exact, empty or wrong). Then change the value, run these two commands in `/tmp/lsd_copy`, and read the `crop_edge` rows of trap 4 and the verdict:

```
python3 -B tools/run_demo.py traps
python3 -B tools/run_demo.py ab --candidate crop_edge
```

3. Delete the copy: `rm -r /tmp/lsd_copy`.

The geometry, from `world`: on layout B the table row sits at 0.44 to 0.52 of the page height; on layout A at 0.58 to 0.66. A row fully outside a crop is read empty; partly inside it is read clipped (wrong, not empty); a crop taller than 0.28 of the page adds distractors.

**Questions.**

- In `second_lane_rules`, how many layout B cells are empty? What does that cluster tell you that the all-layout rate (66.7 percent) does not?
- For each of 0.58, 0.50 and 0.30: empty, clipped or distractors, and which of them looks like the margin scenario?
- Why does `merge --doc D004` show a null in the final value although Lane A read the right one?

## Exercise 4: the A/A control and the staged repeats

**Goal.** Know how much the same configuration moves, and why one repeat per side is a screen.

**Steps.**

1. Predict the verdict and the exit code of a configuration compared with itself, then run:

```
python3 -B tools/run_demo.py ab --candidate shipping_rules
echo $?
```

2. Run a candidate whose DPI change is "not wired" and compare its numbers with step 1:

```
python3 -B tools/run_demo.py ab --candidate dpi_lane_a
```

3. Run the one-edge candidate as a first pass, then as a full run:

```
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName --repeats 1
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
```

**Questions.**

- What are the noise bands of the two sides in step 1? What does "within noise" mean for a gain of one point?
- In step 3, the first pass lists 27 regressing cells and four CHECK gates. In the full run, how many? What does that tell you about a single repeat?
- Why can a first pass never be PASS or FAIL, and what does the first-pass hint tell you to do?

## Exercise 5: choose between three candidates that all pass, and decide when to stop

**Goal.** Use the lever order, the cost columns and the stop rule on a realistic choice. Fill a verdict note (the template is in [[Appendix A: Templates]]).

The reported problem: the handwriting-like field `witnessName` is wrong on the reported document `D005`.

**Steps.**

1. Run the three candidates for the same target:

```
python3 -B tools/run_demo.py ab --candidate hint_shared_b --target witnessName
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
python3 -B tools/run_demo.py ab --candidate strong_model --target witnessName
```

2. Run the two that look the same but are not:

```
python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName
python3 -B tools/run_demo.py ab --candidate hint_overfit --target witnessName
```

3. Read the lever order and the loop:

```
python3 -B tools/run_demo.py ladder --symptom handwriting_limit
python3 -B tools/run_demo.py ladder --escalate
```

4. Write a half-page verdict note: which candidate you would take to the owner, which two you reject and why, what you would still check on real documents, and the stop rule if the candidate fails there.

**Questions.**

- Three of the five candidates in steps 1 and 2 pass and two fail. What does `hint_shared_b` have that `hint_shared_a` lacks, and can you tell from the wording?
- What does each of the passing candidates cost (see the simulated wall time lines), and who has to approve it?
- In the escalation loop, which round "looked clearly better", and why did it not ship?

## Answer key

All values were produced by the commands above (SIMULATION).

### Exercise 1

- Overall exact, seeds 101 to 103: baseline 514/960 (53.5 percent); shipping rules 853/960 (88.9 percent).
- Per field, baseline to rules: `holderName` 35.8 to 95.8, `birthDate` 78.3 to 97.5, `tickMark` 24.2 to 88.3, `amount` 45.0 to 92.5, `diagnoses` 50.8 to 85.0, `witnessName` 60.0 to 67.5, `admissionDays` 70.0 to 90.8, `remarks` 64.2 to 93.3. The smallest gain is `witnessName` (7.5 points): its errors are mostly misreads (`wrong` 0.35 against `fmt` 0.20 in the world table), and a rule cannot repair a misread.
- HIGH-wrong rows: 214 of 960 (22.3 percent) to 17 of 960 (1.8 percent). The form score understates the change because most of the silent errors were format-only errors (cell class `format_only`: 169 of 960 raw, 5 after the rules), and the rules remove them.
- Step 5: the form band goes from 50.9 to 56.9 percent to 86.6 to 90.0 percent; verdict INCONCLUSIVE, exit code 3, because one cell (`D009:witnessName`) regressed in every candidate repeat and one is the allowance that needs a person. Step 6: PASS, exit code 0, with "1 accepted in writing". The cell did not improve and the PASS is not approval; only the decision was recorded. The same cell regresses in the A/A control of Exercise 4: it is partly noise.

### Exercise 2

- Step 2: `holderName` is 0.0 percent against a worst baseline run of 22.5 percent; the gate "field holderName" says FAIL, "worse by 22.5 pts"; two cells regress (`D009:witnessName`, `D021:holderName`); verdict FAIL, exit code 1. The form score is 76.0 percent pooled, better than the raw baseline, which is why the per-field gate matters.
- Step 4: `tickMark` and `admissionDays` regress (22 cells; the form score falls to 75.6 percent, `tickMark` to 25.0 percent); one `witnessName` cell improves. Both are fields whose Lane B values need the Lane B rules (the value map and the default for the mark, the cleaning rule for the table value): they arrive raw and override Lane A's clean values. Each lane runs its own rules before the merge.
- The rule engine of the service is `app/pipeline/postprocess_engine.py`. Lane B's rules are applied in the extraction feature before the override merge (`GenAIExtractionFeature.execute` in `app/pipeline/features/extraction.py`).

### Exercise 3

- `second_lane_rules`: layout B is 0 exact, 36 empty, 0 wrong of 36 cells. The all-layout figure is 80/120 (66.7 percent). The cluster says the crop misses the row on one layout; wrong reads would scatter across layouts and documents. Layout A is 62 exact, 1 empty, 3 wrong.
- Edge at 0.58 (crop 0.58 to 0.70): layout B 0 exact, 36 empty; same as the starting point; FAIL. Edge at 0.50 (crop 0.50 to 0.70): the row (0.44 to 0.52) is partly inside, so it is read clipped: layout B 0 exact, 3 empty, 33 wrong; form 89.4 percent in the `traps` seeds; FAIL, 7 regressions in the A/B run. Edge at 0.30 (crop 0.30 to 0.70, taller than 0.28): layout B 31 exact, 5 wrong, but layout A drops to 53 exact, 12 wrong because of distractors; this is the same result as the `crop_margin` scenario (admissionDays 85.0 percent in the `traps` seeds); FAIL, 0 regressions listed, gate on the field fails. The original 0.42 gives layout B 35 exact, 1 wrong, layout A 62 exact, and PASS.
- The crop for the table field returned null on layout B (the row is outside the crop). Lane B is the trusted reader for its override fields; its null replaces Lane A's correct value, because the crop call did not fail (a failed call would have protected the field).

### Exercise 4

- Step 1: INCONCLUSIVE, exit code 3. Baseline band 88.1 to 89.4 percent (spread 1.3 points), candidate band 86.6 to 90.0 percent (3.4 points). "Within noise" means the whole difference fits in the spread of identical configurations; a one-point gain is not evidence.
- Step 2: `dpi_lane_a` prints the same numbers as step 1 (bands, pooled 87.9 percent, the same regressing cell): DPI on a whole-page profile is not wired in this world, so the change is an A/A. Check that a parameter is wired before you read its result.
- Step 3: the first pass: the target goes from 75.0 to 80.0 percent; 27 cells listed, four CHECK gates; INCONCLUSIVE, exit code 3, hint CONTINUE. The full run: baseline band 57.5 to 75.0 percent, candidate band 80.0 to 87.5 percent, no regressing cell, PASS, exit code 0. One repeat on each side cannot separate a change from noise: the listed regressions of the first pass were noise. A first pass is a screen; with fewer than 3 repeats the spread is unknown. The hint says audit the listed documents first, then run 3 + 3, never automatically.

### Exercise 5

- Step 1: `hint_shared_b`: PASS (target pooled 85.0 percent, no regression). `crop_edge`: PASS (pooled 84.2 percent, no regression; the one second-lane call per crop does not add wall time here because the lanes run concurrently). `strong_model`: PASS (pooled 90.0 percent), at 21.6 s against 12.0 s simulated wall time per document. Step 2: `hint_shared_a` FAIL (17 cells regress and the gates on `holderName` and `birthDate` fail; the same field gains as in `hint_shared_b`); `hint_overfit` FAIL (3 documents regress in every repeat; the target is within noise).
- `hint_shared_b` is the same kind of hint as `hint_shared_a` on the same shared prompt; the difference is that, in this world, its wording does not flip other fields. That is set by the hint id in the simulation; you could not know it without the whole-form run. It remains the riskiest to maintain (every later edit of the shared prompt needs the same check).
- Costs: the hint is free per call but carries contagion risk; the crop edge is config only, touches the three override fields only, and the second lane can be undone by removing two keys; the model change adds 9.6 s to every call, moves every field, needs owner approval and a full-set run. A reasonable verdict: take the crop edge to the owner first (cheapest lever whose blast radius is the target), keep the hint as an alternative only after an A/A control, and do not take the model without a reason that the cheaper levers cannot meet.
- Escalation loop: step 1 shows the observer effect (control 2 of 8, diagnostic 8 of 8, p = 0.0070; it broke release documents, so the extra field is never shipped). Rounds 1 and 2 are dropped after one pass. Round 3 (8 of 8 against 2 of 8) looks clearly better, then release document `D001` goes from 6 to 0: not effective; negative result after 3 rounds; the owner is asked. Note that the loop starts only after the second lane, DPI and two hint attempts.

---

Related: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix E: Lever Decision Rules]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[Appendix E: Lever Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
