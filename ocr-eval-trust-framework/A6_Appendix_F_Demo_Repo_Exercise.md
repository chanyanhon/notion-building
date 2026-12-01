# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Gate and Decision Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial. Give the exercises in order, one at a time, because each one builds on the state left by the previous one (the ledger chain and the runs). Wait for the user to run each command. Compare their output with the "Expected" lines and explain any difference; the exact lines and numbers are in the answer key, marked SIMULATION. Everything is synthetic. Do not give the answer key before the user has tried. Never ask the user to replace the invented data with real documents or values.

---

## Before you start

You need Python 3.12 or newer and the demo folder (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Work in a scratch copy and use `python3 -B`. Time: about 45 minutes for all five exercises, about 20 for exercises 1, 2 and 4.

```
W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W
D=datasets/invoice_demo
python3 -B -m unittest discover -s tests       # 128 tests, about 9 seconds
python3 -B tools/capture_expected.py --check   # PASS
python3 -B tools/synth.py data --root .
python3 -B tools/synth.py source --root .
python3 -B tools/synth.py runs --root . --scenario aa_noise
```

Expected: `OK` and `PASS`, then three lines ending `wrote 60 documents ...`, `wrote local_sources/tax_ids.csv ...` and `wrote 6 runs under runs/aa_noise (concurrency 1)`. The tools print a first line `SIMULATION: ...` every time; it is not repeated below. A non-zero exit code is often the lesson: check it with `echo $?` right after the command. The exit codes are listed in [[Appendix C: Command Reference]].

## Exercise 1: the label that costs 20 points

Score one run on the legacy ground truth `v1.0` (it has a typo in `docTitle` on every row):

```
python3 -B tools/ledger.py list --dataset-dir $D
python3 -B tools/abgate.py score --runs runs/aa_noise --gt $D/versions/v1.0 --run baseline_r1
```

Now fix the label through the ledger. Do it in the order: `decide`, `new`, `add-change`, `apply`, `verify`, `freeze`, then score the same run on the new version and read the changelog. The command lines are in [[9. Live Demo: The Eval Trust Demo Repo]], Moment 1 (use `--decision-key title_typo`, field `docTitle`, operation `replace_exact`, `--from-value INVOCE --to-value INVOICE`, `--expect-changed 60`). Before the `decide`, try the `add-change` once and write down what happens.

Questions:
1. Which two accuracy numbers do you see, and what is the number in brackets after the version?
2. The predictions did not change. Where did 20 points go?
3. What does `ledger.py log` show for the change?

## Exercise 2: make the ledger say no

Write down each message and the exit code. Rows 1 to 4 and 7 run on your main chain. Rows 5 and 6 need a disposable copy of the legacy root: `cp -R $D/versions/v1.0 datasets/probe_demo/versions/v1.0`, then `new --dataset-dir datasets/probe_demo --from v1.0 --to v1.1` and `add-change` with `--dataset-dir datasets/probe_demo`.

| # | Try | What to run (outline) |
|---|---|---|
| 1 | A change that nobody decided | `add-change` with a ticket that has no recorded decision |
| 2 | A decision that the agent recorded | `decide --ticket TKT-3 --key title_typo --choice x --decided-by agent`, then `add-change --ticket TKT-3 ...` |
| 3 | An edit to a frozen version | `add-change --version v1.1 --op set_if_blank --field docTitle --value INVOICE --expect-changed 1 ...` |
| 4 | A second child of one parent | `new --from v1.0 --to v1.2` while `v1.1` exists |
| 5 | A wrong expected count | on the copy: `replace_exact` with `--expect-changed 59`, then `apply` |
| 6 | A freeze on a probe alone | on the copy: the right count (60) with `--confirmation-kind pipeline_probe`, `apply`, then `freeze` |
| 7 | A hand edit | `printf x >> $D/versions/v1.1/ground_truth/ground_truth.csv` (make a `.bak` copy first), then `verify --all`; restore the file and verify again |

Then create a draft (`new --from v1.1 --to v1.2`) and try a value change on a customer-data field: `add-change --version v1.2 --field vendorName --op set_if_blank --value X --expect-changed 1 ...` (use a user decision of `TKT-2`). Keep the draft `v1.2` for exercise 3.

Questions:
1. Which rule protects privacy, and which protects against a pattern that matches too many rows?
2. Why is rebuilding from parent plus changes a stronger check than keeping a checksum file only?
3. Why does the `--decided-by agent` decision not count, and what does the demo not prove about a decision that says `user`?

## Exercise 3: the seven operations and the pin

Use the draft `v1.2`. Add the column `taxId` (`add_column`, `--label 'Tax id'`, `--trigger schema_change`, `--expect-changed 60`), fill it (`fill_from_file`, `--source local_sources/tax_ids.csv`, `--trigger bu_rule`, `--confirmation-kind bu --confirmation-ref ref-1`, `--expect-changed 50`), `apply` and `freeze`. Create `v1.3` and add: `replace_from_file` with `local_sources/tax_ids_corrected.csv` (`--expect-changed 5`), `drop_column` on `memo` (60) and `keep_documents` on `FileName` with `--value DOC_00` (51). `apply`, `verify --all`, `freeze`, `log`.

Then run the pin check three ways:

```
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.0
python3 -B tools/ledger.py decide --ticket TKT-9 --key dataset_version --choice 'stay on v1.0 for this ticket'
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.0 --ticket TKT-9
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.3
```

Questions:
1. Which operations ran, and which one of the seven did you only see refused?
2. What does the ledger store for `fill_from_file`, and where do the tax-id values live?
3. When does the pin check fire, and what does it prove when it passes?

## Exercise 4: gate four scenarios, then break the noise

For each scenario run `synth.py runs`, `abgate.py score` (with `--bu-gt`) and `abgate.py gate`, and fill the table.

```
for s in good_fix bu_only_trap aa_noise latency_regress; do
  python3 -B tools/synth.py runs --root . --scenario $s
  python3 -B tools/abgate.py score --runs runs/$s --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
  python3 -B tools/abgate.py gate  --runs runs/$s --target vendorName
done
```

| Scenario | Verdict and exit code | Which gates failed | Named documents |
|---|---|---|---|
| `good_fix` | | | |
| `bu_only_trap` | | | |
| `aa_noise` | | | |
| `latency_regress` | | | |

Then run the strict gate and the staged repeats:

```
python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName --strict
rm -rf runs/good_fix
python3 -B tools/synth.py runs --root . --scenario good_fix --repeats 1
python3 -B tools/abgate.py score --runs runs/good_fix --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
```

Questions:
1. In `bu_only_trap`, `overall_delta_ge_-0.2pts` still passes. Why, and which checks catch the damage?
2. The strict gate fails a candidate that changes nothing outside the reported document. How many cells do two repeats of the same baseline disagree on (the noise floor line)? What would you change to make a strict gate usable?
3. What happens with one repeat per arm, and what is the lesson for staged repeats?

## Exercise 5: three verdicts for "not the same", and a test that measures nothing

Part A: identity. Do each, then regenerate the scenario before the next part (older repeats and scores otherwise stay in the folder).

| Try | What to run (outline) | Expect exit |
|---|---|---|
| A different execution contract | `synth.py runs --scenario contract_drift`, `score` with `--bu-gt`, `gate` | |
| Different ground truth in the two arms | `synth.py runs --scenario good_fix`, `score` on `v1.1`, `score --gt $D/versions/v1.0 --run baseline_r1 --run baseline_r2 --run baseline_r3`, `gate` | |
| A missing item | `synth.py runs --scenario good_fix --no-contract`, `score`, `gate` | |
| Load evidence | `synth.py runs --scenario good_fix --concurrency 3`, `score`, `gate` | |

Part B (stretch): the test that measures nothing. Copy `gates.json` to `gates_skip.json` with `"skip_columns": ["vendorName"]`. Regenerate `bu_only_trap`, then score and gate it with `--gates gates_skip.json` on both commands.

Questions:
1. What is the difference between exit code 2 and exit code 3, and why is a missing item never "same"?
2. Why does the p95 gate show `LOAD (not applied)` in the last row?
3. In Part B, which number should have alerted you that the target field was no longer measured?

## Answer key (SIMULATION)

Every number was produced by running the commands above in a fresh scratch copy on 2026-11-27 with Python 3.12.4. Hashes, document ids and scores are invented. If your numbers differ, you changed a seed, `gates.json` or the order; the reference is `EXPECTED_OUTPUT.md`.

### Exercise 1

| Check | Expected |
|---|---|
| `list` | `v1.0     legacy   -        -  <- newest frozen` |
| Score on `v1.0` | `scored baseline_r1: accuracy 0.7700 on v1.0 (485ec372)` |
| `add-change` before `decide` | exit 1, `ERROR: no user decision 'title_typo' recorded for TKT-2 (decision not found or not decided by the user; run `decide` first)` |
| `apply` | `applied 1 change(s), changed cells per change [60]; gt sha256 67da4ac7124f` |
| Score on `v1.1` | `scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)` |
| `log` | `TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo` |

1. 0.7700 on `v1.0` and 0.9667 on `v1.1`; the number in brackets is the first 8 characters of the ground-truth hash (`485ec372`, then `67da4ac7`): the identity of the number.
2. The pipeline did not change. The ground truth had the title typo on all 60 documents, out of 300 scored cells (60 documents times 5 fields): 0.7700 is 231 of 300 cells and 0.9667 is 290 of 300, a gain of about 20 points.
3. One change with its ticket, trigger, field, operation, count 60, the confirmation and the decision key.

### Exercise 2

| # | Expected (exit 1 unless noted) |
|---|---|
| 1 | `ERROR: no user decision 'title_typo' recorded for TKT-2 ...` |
| 2 | `decide` prints `recorded decision 'title_typo' for TKT-3 (decided by agent)` (exit 0); `add-change` then prints `ERROR: no user decision 'title_typo' recorded for TKT-3 ...` |
| 3 | `ERROR: v1.1 is frozen and cannot change; create a child version` |
| 4 | `ERROR: v1.0 already has child v1.1; the chain is linear, build on the newest version` |
| 5 | `ERROR: TKT-2-1: expected 59 changed cells, would change 60` (nothing is written) |
| 6 | `ERROR: cannot freeze: ['TKT-2-1'] rest on pipeline_probe only; need bu or owner_rule confirmation` |
| 7 | `FAIL v1.1 (frozen)` with three lines: not reproducible from parent + changes; manifest ground-truth hash does not match; frozen ground-truth hash mismatch. After the restore: `ok   v1.1 (frozen)` |
| draft | `ERROR: field 'vendorName' is not public: values of customer-data fields must not reach the ledger (allowed: ['currency', 'docTitle']); use add_column plus fill_from_file with a local source file` |

1. The public-field rule protects privacy (customer values never reach the ledger; they come from a local source file). The expected count protects against a pattern that matches too many or too few rows.
2. A checksum file can be edited together with the data. `verify` rebuilds the ground truth from the parent and the change list and compares it with three hashes, so a hand edit must forge all of them.
3. The demo accepts only decisions whose label is `user`. It does not prove that a person typed it: `--decided-by` is a label. In the real workflow the same weakness exists, and the defence is review of the decision record, not the tool.

### Exercise 3

| Check | Expected |
|---|---|
| `add_column`, then `fill_from_file` | `recorded TKT-2-1 (add_column on taxId, expect 60)`, `recorded TKT-2-2 (fill_from_file on taxId, expect 50)` |
| `apply` on `v1.2` | `applied 2 change(s), changed cells per change [60, 50]; gt sha256 1ad78c1fd2df` |
| `apply` on `v1.3` | `applied 3 change(s), changed cells per change [5, 60, 51]; gt sha256 632943f40369` |
| `verify --all` before freezing `v1.3` | `ok` for `v1.0`, `v1.1`, `v1.2` and `v1.3 (draft)` |
| Pin on `v1.0`, no decision | exit 1, `PIN PROBLEM: plan pins invoice_demo:v1.0 but newer frozen version(s) exist: v1.1, v1.2, v1.3; ...` |
| Pin on `v1.0`, with `--ticket TKT-9` | `PIN OK: invoice_demo:v1.0 is older than v1.1, v1.2, v1.3, and the decision 'dataset_version' is recorded` |
| Pin on `v1.3` | `PIN OK: no newer frozen version descends from invoice_demo:v1.3` |

1. Ran: `replace_exact` (exercise 1), `add_column`, `fill_from_file`, `replace_from_file`, `drop_column`, `keep_documents`. Seen only refused: `set_if_blank` (frozen version, non-public field); the demo's tests cover it filling blank cells of a public field.
2. The file name and its SHA-256, never the values; the values stay in the local file, which is not versioned.
3. It fires when a frozen descendant of the pinned version exists (drafts and unrelated branches are ignored). Passing with a decision proves that a decision with the key `dataset_version` exists, not what it chose or who made it.

### Exercise 4

| Scenario | Verdict and exit | Gates that failed | Named documents |
|---|---|---|---|
| `good_fix` | PASS, 0 | none | none worse; one on the watch list |
| `bu_only_trap` | FAIL, 1 | `accuracy_not_lower`, `no_target_doc_consistently_worse`, `bu_pack_no_case_worse` | WORSE `DOC_005`, `DOC_008`; watch `DOC_001`, `DOC_002`, `DOC_003`, `DOC_004`, `DOC_007`; BU case worse `BU_002|invoiceTotal` |
| `aa_noise` | PASS, 0 | none | none |
| `latency_regress` | FAIL, 1 | `p95_latency_le_+25pct` only | none |

Strict on `good_fix`: FAIL on four gates (`target_recall_not_lost`, `accuracy_not_lower`, `high_precision_not_lower`, `escaped_high_wrong_not_higher`). Noise floor line for `good_fix`: two repeats of the same baseline differ on up to 15 of 300 cells. One repeat per arm: a warning `fewer than 3 repeats per arm; spread and majority are weak evidence`, tolerance 0.0, and FAIL on four gates including `no_target_doc_consistently_worse` (6 documents), although the same fix passed with three plus three.

1. The aggregate is dominated by the many untouched cells, and the allowance includes the baseline's own spread. Only the named-document checks (`no_target_doc_consistently_worse`, `bu_pack_no_case_worse`) catch the damage.
2. More repeats or more cells, not a looser story: a gate tighter than the noise raises false alarms.
3. With one repeat there is no spread to learn the noise from, so chance can fail a good fix. One plus one is a screen; the decision comes from three plus three after an audit.

### Exercise 5

| Try | Expected |
|---|---|
| Different contract | exit 2, `NOT COMPARABLE: execution_contract_hash mismatch` (two contract hashes listed) |
| Different ground truth | exit 2, `NOT COMPARABLE: dataset_release mismatch, document_set_hash mismatch; runs were scored against different ground truth; arms are never compared across versions` |
| Missing item | exit 3, `UNAVAILABLE: execution_contract_hash unavailable; a missing item is never treated as 'same', ...` |
| Load evidence | exit 0, `PASS`; the p95 row shows `LOAD (not applied)` and a note about 3 workers |

1. Exit 2: the items exist and differ. Exit 3: an item is missing, so nobody can say whether the arms were measured the same way; "unknown" is never "same". A missing item wins over a mismatch.
2. Latency under load is load evidence, not a latency comparison; the demo shows the row but does not apply it.
3. (Part B) The count of scored cells (300 to 240) and the missing named documents. A test that measures nothing looks like a pass on the target field. Delete `gates_skip.json` afterwards and score again with the normal gates.

Part B result: with `vendorName` skipped, the scored cells drop from 300 to 240 (the noise floor line says `of 240 cells`), the target gates show 0.0 against 0.0 and PASS, and no `vendorName` document is listed as WORSE. The verdict is still FAIL, but only because of `accuracy_not_lower` and the BU case `BU_002|invoiceTotal`: the damage that the normal run names (`DOC_005`, `DOC_008`) is invisible.

## Stretch ideas

- Add a scenario to `SCENARIOS` in `tools/synth.py`, for example a candidate that fills blank cells with values, and see which gate names it; run `capture_expected.py` and the tests afterwards (the capture check fails while `EXPECTED_OUTPUT.md` is out of date).
- Raise `--repeats` to 5 and watch the spread, the watch list, the strict-mode verdict and `variance.py --runs runs/aa_noise --arm baseline` (MEDIUM exists only from five repeats).
- Run `check_parity.py` and read the `KNOWN DIFFERENCES`; pick one and decide whether it matters for your own evaluation.

---

Related: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]

