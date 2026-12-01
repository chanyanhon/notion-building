# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Model Decision and Gate Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the model selection demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number and every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every model, accuracy, price and latency in the demo is invented (SIMULATION; prices and costs ILLUSTRATIVE); the lesson is the shape of each answer and the exit code, not the numbers. Do not give the answer before the user has tried. If a user's output differs, check the Python version (another minor version can change the random streams), whether a tool was edited, and run `python3 -B tools/capture_expected.py --check`. Never let the user turn a demo number into a statement about a real model.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `model_selection_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 80 minutes for all five exercises, 10 to 20 minutes each.

Work in the `model_selection_demo/` folder. The tools call no model and write nothing. Do not edit the tools; to change a number, copy the folder to a scratch location first.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 110 tests ... OK`, then `PASS` (exit code 0 for both). To see an exit code, run `echo $?` right after a command; it is half of every answer here. All numbers are SIMULATION. The method is pages 4 to 7, the demo is page 9, the options are in [[Appendix C: Command Reference]].

## Exercise 1: one model name, two routing tables

**Goal.** Practice page 4: the family is decided by the name prefix, an unknown name silently takes the default family, and a config test turns that into an exit code.

**Steps.**

1. See what the call sends under the current table and under the stale table:

```
python3 -B tools/run_demo.py route --model rz-m5 --effort low
python3 -B tools/run_demo.py route --model rz-m5 --effort low --stale
```

   - a. For the current table: which family, which call style, what is sent, what is not sent and which budget applies?
   - b. For the stale table: the same five questions. Did anything raise an error, and what is the exit code?

2. Run the config test on both tables:

```
python3 -B tools/run_demo.py audit
python3 -B tools/run_demo.py audit --stale
```

   - c. Which row is wrong, what does the check column say, what is the last line and what is the exit code of each command?

3. Three more names:

```
python3 -B tools/run_demo.py route --model SX-M6 --effort low
python3 -B tools/run_demo.py route --model gx-m1
python3 -B tools/run_demo.py route --model rz-m5 --effort extreme
```

   - d. Which family does each get? For the first, why is effort not sent although `--effort low` was given, and what happens to the capital letters? For the second, what is sent and what is not?
   - e. What does the third command print and what is its exit code?

## Exercise 2: count the calls, then price them

**Goal.** Practice page 6: calls per document come from the profile, cost comes from calls times tokens, and the slowest path sets the latency. A cheaper bill can hide a missing call.

**Steps.**

1. Count by hand first, then run:

```
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1
```

   - a. How many calls per document and per role? What is the cost per document and per 1000 documents (ILLUSTRATIVE)? What are the overlapped and the serial latency, mean and p95?

2. Make both validators cheap and the box model cheap, then move the box model into the reasoning family:

```
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M1
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M1 --bbox M5:low
```

   - b. How much does the cost fall in the first command, and how much does the overlapped mean latency change? Why so little?
   - c. In the second command how many box calls remain, what is the call total and what does the note say? Is the drop in cost a saving?

3. A scan reviewed in two halves, and the limiter:

```
python3 -B tools/run_demo.py calc --form form_s --primary M3:low --validator M1 --bbox M1
python3 -B tools/run_demo.py calc --form form_x --primary M3:low --validator M5:low --bbox M1 --rpm 600
```

   - d. For `form_s`: how many calls per role, and why are there 2 box calls?
   - e. With `--rpm 600`: what changes and what does not?

4. The stale table in a profile:

```
python3 -B tools/run_demo.py calc --form form_x --primary M5:low --validator M3:low --bbox M1 --stale
```

   - f. Which effort is sent to the primary? Compare the primary's cost per call and latency per call with an M3:low call, and the cost per document with the 0.11476 of step 1.

## Exercise 3: screen, pair and apply the gates

**Goal.** Practice page 5, rungs 1 to 3: screening ranks stability and blank-box habits as well as accuracy; pairing predicts the confidence effect; the gates compare against the worst baseline run.

**Steps.**

1. Screen the validators and the effort of the newest model:

```
python3 -B tools/run_demo.py screen --repeats-for M4=2
python3 -B tools/run_demo.py screen --effort M5
```

   - a. Which spec has the highest accuracy, and what are its handwriting and blank-box accuracies? Which spec is the most unstable and which the most stable (the `Inconsistent` column)? Why does M4 have 2 repeats, and what are its mean latency and cost per 1000 documents?
   - b. In the effort screen: what is the accuracy at low, medium and high, what does the rule line say, and what does the row with no effort sent show?

2. Pair offline and check the prediction:

```
python3 -B tools/run_demo.py pair --check
```

   - c. Which validator has the lowest LOW rate, and why is it not the one to choose? Give the escaped HIGH-wrong, the `Both wrong` count, Jaccard and phi.
   - d. Which validator rescues the most primary errors? Is every prediction inside the full-arm band, and which has the largest difference?

3. Apply the gates:

```
python3 -B tools/run_demo.py select
python3 -B tools/run_demo.py select --candidates M3:low
python3 -B tools/run_demo.py decision --candidates M3:low
```

   - e. Which candidates pass all gates, which fail and on which gates? Which candidates are dominated and by whom? Which failing candidate is on the Pareto front?
   - f. What are the exit codes of the last two commands and what does the decision record say?

## Exercise 4: noise, A/A and the four verdicts

**Goal.** Practice page 5: measure what no change looks like, then predict PASS, FAIL or INCONCLUSIVE and the exit code before you run.

**Steps.**

1. The same arm several times:

```
python3 -B tools/run_demo.py ab --noise
python3 -B tools/run_demo.py ab --noise --repeats 5
```

   - a. What is the LOW rate range over 3 repeats and over 5? Why does the range widen? How many validator readings change between repeats in each?

2. Predict the verdict and the exit code, then run each:

```
python3 -B tools/run_demo.py ab
python3 -B tools/run_demo.py ab --candidate M5:low
python3 -B tools/run_demo.py ab --candidate M3:low
python3 -B tools/run_demo.py ab --candidate M5:low --repeats 1
python3 -B tools/run_demo.py ab --candidate M4:low --target latency_p95
python3 -B tools/run_demo.py ab --candidate M9
```

   - b. `ab` against itself: verdict, exit code, how many gates pass and what the warning says.
   - c. M5:low: verdict, exit code, the candidate LOW rate against the baseline band, and the escaped HIGH-wrong.
   - d. M3:low: verdict, exit code, which gates fail and their values against their limits. Why does a LOW rate of 0.75 percent not rescue it?
   - e. M5:low with 1 repeat: verdict, exit code, and what happens to the accuracy gate. What does the note recommend?
   - f. M4:low with the latency target: verdict, exit code, and which two gates fail.
   - g. M9: what is printed and what is the exit code?

## Exercise 5: contract, p95 and the silent failures

**Goal.** Practice pages 4 and 7: a verdict before any delta, p95 as a rank, concurrency as load, and the check that catches each silent failure.

**Steps.**

1. Predict the verdict and exit code of each scenario, then run:

```
python3 -B tools/run_demo.py contract --scenario concurrency
python3 -B tools/run_demo.py contract --scenario timeout
python3 -B tools/run_demo.py contract --scenario missing_baseline_contract
python3 -B tools/run_demo.py contract --scenario missing_and_mismatch
python3 -B tools/run_demo.py contract --scenario blind_spot
```

   - a. For each: the verdict, the item that decided it, the exit code and the latency line. Which verdict wins when an item is missing and another differs? What does the blind spot show?

2. p95 as a rank, and concurrency:

```
python3 -B tools/run_demo.py p95 --ranks
python3 -B tools/run_demo.py p95 --sweep
python3 -B tools/run_demo.py p95 --sweep --calls 6
python3 -B tools/run_demo.py p95 --limits
```

   - b. Which value is the p95 for n = 5, 20 and 40? 
   - c. In the sweep with 13 calls: the document p95 with 1 and with 16 documents in flight, and what the call latency was. Repeat for 6 calls.
   - d. In `--limits`: which setting changes nothing, and which single change moves the wait from one limit to the other?

3. Break the pipeline five ways:

```
python3 -B tools/run_demo.py failures primary_outage
python3 -B tools/run_demo.py failures truncation
python3 -B tools/run_demo.py failures retry
python3 -B tools/run_demo.py failures stale_cache
python3 -B tools/run_demo.py failures bbox_skip
```

   - e. `primary_outage`: how many documents are affected, what happens to accuracy and LOW rate in the first table, how many documents are reported failed, which check sees it and what is the exit code?
   - f. `truncation`: with the unscaled budget of 8000, how many calls of M4:high are truncated, and what happens to the LOW rate, validator accuracy and failed documents of an arm that uses it?
   - g. `retry`: for `timeout x3` and for `bad request`, the attempts, retries and final result. What is the worst case for one call that times out every time, and what does the harness timeout mean for a call of 200 s?
   - h. `stale_cache`: the four verdicts with their event counts. What do the two arms with a LOW rate near 11 percent show?
   - i. `bbox_skip`: how many box calls and calls per document under each table, and why is the second line not good news?

## Answer key (SIMULATION)

All values were produced by running the commands on 2026-11-27 with Python 3.12.4 and the default seeds. They are invented. Cost values are ILLUSTRATIVE.

### Exercise 1 (SIMULATION)

- a. Family `reasoning`, call style `create_json_schema_strict`. Sent: `reasoning_effort=low`, `max_completion_tokens=8000`, `response_format=json_schema(strict)`. Not sent: `temperature`. Effort sent `low`, budget 8000. The prefix table lists `rx-small, rx-tiny, rx., rx-chat, rz, ro1, ro3`.
- b. Family `default`, call style `parse`. Sent: `temperature=0.0`, `response_format=typed parse`. Not sent: `reasoning_effort`, `max_completion_tokens`. Effort sent none, budget "n/a (no completion budget for this family)". Nothing raised; exit 0. The stale table lacks `rz`.
- c. `audit` exits 0 with "every reasoning-capable model routes to the reasoning family". `audit --stale` exits 1: the row `M5  rz-m5  default  WRONG: expected reasoning`, last line "1 model(s) route to the wrong family".
- d. `SX-M6` routes to `default` (the id is lower-cased, then the first matching prefix; none matches), so effort is not sent although it was given: `effort sent: none`. `gx-m1` routes to `jsonmode`, call style `create_json_object_with_hint`, sent `temperature=0.0` and `response_format=json_object + schema text hint`, not sent `reasoning_effort` and `max_completion_tokens`.
- e. `error: reasoning_effort must be one of ('low', 'medium', 'high'), got: 'extreme'` and exit 2 (bad usage).

### Exercise 2 (SIMULATION)

- a. 13 calls: primary 1, secondary 5, validator 1, secondary validator 5, box 1 (the formula line prints it). Cost per document 0.11476, per 1000 documents 114.76. Overlapped latency mean 19.4 s, p95 25.2 s; serial mean 37.1 s, p95 45.0 s. Expected attempts per document 13.10; one process at 60 requests per minute gives 4.58 documents per minute.
- b. Cost 0.05941 per document (59.41 per 1000), about half. The overlapped mean latency moves from 19.4 s to 18.7 s (p95 25.2 s to 24.1 s): the slowest path is the primary lane (M3:low, 14.0 s for a whole page and 7.7 s per crop), and the validators overlap it, so a cheaper validator saves money, not wall time.
- c. 0 box calls, 12 calls in total. The note: "bbox: bbox model is in the reasoning family: detection is SKIPPED silently, no review images". Cost 0.05912. It is not a saving: the call that vanished was the one that draws the boxes.
- d. `form_s`: primary 6, validator 6, box 2 = 14 calls (no second lane). There are 2 box calls because the scan is reviewed in two halves. Cost 0.04993 per document (with M1 validator and box).
- e. The limiter ceiling goes from 4.58 to 45.82 documents per minute. The cost (0.11476), the calls (13) and the latency (mean 19.4 s) do not change: the rate limit is a throughput ceiling, not a per-document speed.
- f. No effort is sent: the notes say "effort 'low' is NOT sent: M5 routes to the default family". The primary costs 0.03068 per call at 22.0 s, against 0.01692 and 14.0 s for M3:low; the cost per document is 0.19276 against 0.11476, and the mean latency 28.9 s against 19.4 s.

### Exercise 3 (SIMULATION)

- a. `M5:low`: accuracy 97.0 percent, handwriting 94.0 percent, blank box 97.5 percent. Most unstable: `M2:low` with 147 of 800 cells changed (blank box 70.8 percent); most stable: `M5:low` with 8 of 800 (`M3:low` has 9). M4 was given 2 repeats because it is the expensive one (`--repeats-for M4=2`): mean latency 42.2 s (p95 70.4 s) and 153.90 per 1000 documents.
- b. Low 97.0, medium 97.1, high 97.2 percent, at 12.2, 17.6 and 30.2 s mean and 17.68, 28.73 and 57.98 per 1000 documents. The rule line: "(ILLUSTRATIVE threshold 96.0%): accuracy at low 97.0% -> use low". The `NOT SENT` row: 94.3 percent at 21.7 s and 30.68 per 1000, which is the stale-table behaviour.
- c. `M3:low`: LOW rate 0.8 percent, but escaped HIGH-wrong 67 cells (2.79 percent), `Both wrong` 68, Jaccard 0.78, phi 0.87. The same model reads twice and shares its errors, so the readers agree on wrong values and the confidence step cannot see them.
- d. `M5:low` rescues 94 percent of the primary errors (73 validator-only cells, 5 shared errors). Every prediction is "within the full-arm band"; the largest difference is `M2:low` at +0.96 points.
- e. Pass all gates: `M1` and `M5:low` (both on the Pareto front). `M2:low` fails `high_precision_not_lower` and `escaped_high_wrong_not_higher` and is dominated by `M1`. `M3:low` fails the same two gates and is on the front. `M4:low` fails `p95_increase` (65.2 s against 26.1 s) and `cost_per_doc` (DEMO CHOICE) and is dominated by `M3:low` and `M5:low`. The baseline is `M6`.
- f. Both exit 1. `select --candidates M3:low`: "Passing all gates: none". The decision record: "Change: none recommended: no candidate passes all gates", then "Next: pick another lever, or ask the owner to accept a named trade-off in writing".

### Exercise 4 (SIMULATION)

- a. Over 3 repeats LOW is 10.88, 11.38 and 10.88 percent (range 10.88 to 11.38); over 5 repeats 10.50 to 12.12 percent. The range of a sample widens as more repeats are drawn, which is why a noise band needs enough repeats and why three is the minimum for a verdict. Validator readings that changed between repeats: 35 of 800 (4.4 percent) over 3 and 57 of 800 (7.1 percent) over 5; primary 6 of 800 and 12 of 800.
- b. `INCONCLUSIVE`, exit 3. All ten gates pass; the target is within the baseline band (candidate pooled LOW 11.00 percent against the band 10.88 to 11.38). The warning: "candidate equals baseline: this is an A/A check, a change that is not a change must not PASS".
- c. `PASS`, exit 0. LOW 5.88 percent pooled (band 5.50 to 6.25) against the baseline band 10.88 to 11.38; escaped HIGH-wrong 0.12 percent. All gates pass. A PASS is not approval.
- d. `FAIL`, exit 1. `high_precision_not_lower` 97.23 percent against at least 99.44, and `escaped_high_wrong_not_higher` 2.75 percent against at most 0.50. The LOW rate (0.75 percent) improves, but the readers share errors and the confidence step cannot see wrong values: "choose another lever, or the owner accepts the trade-off in writing".
- e. `INCONCLUSIVE`, exit 3. With one repeat per side the noise is unknown, so neither PASS nor FAIL is possible. The accuracy gate shows FAIL (96.88 percent against at least 97.00, one baseline run), but one repeat cannot separate it from noise. The note: "CONTINUE with care: ... check it in the 3 + 3 run".
- f. `FAIL`, exit 1. `p95_increase` (65.2 s against at most 26.1 s) and `cost_per_doc` (0.1708 against at most 0.0515, DEMO CHOICE) fail; the validator accuracy is higher (95.0 percent) and the LOW rate lower, but "a worse target is a failure".
- g. `error: "unknown model 'M9'; choose one of ['M1', 'M2', 'M3', 'M4', 'M5', 'M6']"` and exit 2.

### Exercise 5 (SIMULATION)

- a. `concurrency` (candidate at 3, baseline at 1): `NOT_COMPARABLE`, item `execution_contract_hash`, "contracts differ on: document_concurrency", exit 1, latency not comparable. `timeout` (120 s against 300 s): `NOT_COMPARABLE`, `execution_contract_hash`, "contracts differ on: request_timeout_s", exit 1. `missing_baseline_contract`: `UNAVAILABLE`, `execution_contract_hash` unavailable, exit 3, "a contract value is missing: the docs rule; the code verdict is UNAVAILABLE". `missing_and_mismatch`: `UNAVAILABLE` (it wins over the dataset-release mismatch), mismatches "dataset_release mismatch, execution_contract_hash unavailable", exit 3. `blind_spot`: `PASS`, exit 0, "latency: comparable", although the reasoning effort is low on one side and medium on the other: the four recorded keys are identical, so the contract hash does not see it (another identity hash may cover it; not confirmed).
- b. n = 5: rank 5, the maximum. n = 20: rank 19, the 2nd largest. n = 40: rank 38, the 3rd largest. With 5 to 20 documents one slow document sets p95.
- c. With 13 calls: p95 23.0 s with 1 document in flight and 254.9 s with 16; the call latency stays at a mean of 6 s, so the rise is queueing on the per-process slots (semaphore wait 0.00 s to 58.50 s). Documents per minute 2.61 to 3.77. With `--calls 6`: p95 15.2 s to 125.6 s; documents per minute 3.93 to 7.64.
- d. Raising only the rate limit to 600 (5 slots) changes nothing for p95: 378.4 s as at the defaults, where the semaphore wait (80.56 s) dominates the limiter wait (9.19 s). Raising only the slots to 10 gives p95 256.7 s and moves the wait to the limiter (48.31 s against 8.02 s). Both together give 190.9 s.
- e. 16 of 40 documents. In the first table (the provider strips images) accuracy falls from 97.0 to 63.9 percent and LOW rises from 9.1 to 39.8 percent; documents reported failed: 0 in both arms; the error list is empty. The check is the count of non-empty primary fields per document: 16 documents below the demo minimum of 14, status `BLOCKED`, exit 1. In the second table (a proxy guard with a second lane keeping 6 fields) accuracy is 75.9 percent and LOW 28.2 percent, also `BLOCKED`.
- f. 382 of 400 calls truncated. An arm with validator M4:high and that budget has LOW 77.9 percent (5.8 with the real budgets), validator accuracy 22.9 percent (96.1) and 36 failed documents (0). A truncated call raises and is not retried. (The table's `Retries` column counts transient retries and is not 0, although the note under the table says it stays 0.)
- g. `timeout x3`: 3 attempts, 2 retries, final `timeout`. `bad request`: 1 attempt, 0 retries, final `bad_request`, propagated at once. Worst case for one call that times out every time: 906 s (3 x 300 s read timeout and 6 s of backoff, plus up to 2 s of jitter). The harness timeout is 120 s, so a call of 200 s works in the service and fails in the harness. Backoff by failed attempt: 2, 4, 8, 16, 32, 60 s.
- h. `NO_EVENTS` (0 events), `OTHER_MODEL` (30 events, M6=30; 6 warm containers, deploy ignored), `MIXED` (30 events, M5=10, M6=20; 4 warm and 2 cold containers) and `MODEL_CONFIRMED` (30 events, M5=30; after forced cold starts). The baseline arm (11.50, 11.00, 11.50 percent) and the "candidate" arm that really served M6 (10.75, 11.25, 11.62 percent) differ only by noise; the arm that really served M5 has 6.38, 6.00, 6.12 percent. Only `MODEL_CONFIRMED` lets an arm count.
- i. Stale table: 1 box call, 13 calls per document, family `default`, note "effort 'low' is NOT sent". Current table: 0 box calls, 12 calls, family `reasoning`, note "detection is SKIPPED silently, no review images". Adding the missing prefix fixes the effort of M5 and, when M5 is also the box model, removes the review images: fixing one failure created another.

---

Related: [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[9. Live Demo: The Model Selection Demo Repo]] | [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]]

Navigation: Previous: [[Appendix E: Model Decision and Gate Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
