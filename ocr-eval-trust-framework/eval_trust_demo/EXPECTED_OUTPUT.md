# Expected output

Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below, in this order, in one fresh temporary work folder that plays the role of the demo folder, and writes this file). Commands are shown as if run from the `eval_trust_demo/` folder. Nothing depends on the date or on random state, so the output is the same on any day. **SIMULATION: every document, value, ticket id, hash and number is invented.** Several moments consist of more than one command: the commands of one moment are shown one after the other. A non-zero exit code is part of the lesson (1 is a refused rule or a FAIL, 2 is NOT_COMPARABLE or bad usage, 3 is UNAVAILABLE) and is shown under each block. Set-up lines that start with `cp` or `printf` are done by the capture script, not by a demo tool. Hashes are those of the synthetic files.

## 1. Generate the synthetic world

60 documents with a deliberate typo in docTitle on every row (a legacy root, v1.0), three scoped BU cases, and two local source files. Every value is invented (SIMULATION).

```
$ python3 -B tools/synth.py data --root .
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 60 documents (v1.0 with a typo in docTitle) and 3 scoped BU cases
```

Exit code: 0

```
$ python3 -B tools/synth.py source --root .
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote local_sources/tax_ids.csv (50 filled, 10 blank) and tax_ids_corrected.csv (5 values)
```

Exit code: 0

```
$ python3 -B tools/ledger.py list --dataset-dir datasets/invoice_demo
SIMULATION: every value here is synthetic and invented; nothing is real data.
version  status   parent   tickets
v1.0     legacy   -        -  <- newest frozen
```

Exit code: 0

## 2. The wrong ground truth moves the score by itself

The same predictions, scored twice. The accuracy jump is the title typo, not the product. Each score line carries the first 8 characters of the ground-truth hash: the identity of the number.

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/aa_noise (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.0 --run baseline_r1
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.7700 on v1.0 (485ec372)
```

Exit code: 0

## 3. A change needs a decision of the user

A draft child is created. A change without a recorded decision is refused (exit 1).

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.0 --to v1.1
SIMULATION: every value here is synthetic and invented; nothing is real data.
created draft v1.1 from v1.0
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op replace_exact --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason typo on every row --from-value INVOCE --to-value INVOICE
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: no user decision 'title_typo' recorded for TKT-2 (decision not found or not decided by the user; run `decide` first)
```

Exit code: 1

## 4. A decision made by the agent does not count

Only a decision decided by the user is accepted.

```
$ python3 -B tools/ledger.py decide --ticket TKT-2 --key title_typo --choice fix the title --decided-by agent
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded decision 'title_typo' for TKT-2 (decided by agent)
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op replace_exact --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason typo on every row --from-value INVOCE --to-value INVOICE
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: no user decision 'title_typo' recorded for TKT-2 (decision not found or not decided by the user; run `decide` first)
```

Exit code: 1

## 5. Customer-data fields never reach the ledger

A value change is allowed only for the two public fields of the demo. Customer-data columns come in through a local source file (moment 13).

```
$ python3 -B tools/ledger.py decide --ticket TKT-2 --key title_typo --choice fix the title on every row
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded decision 'title_typo' for TKT-2 (decided by user)
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field vendorName --op set_if_blank --expect-changed 1 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason capture --value X
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: field 'vendorName' is not public: values of customer-data fields must not reach the ledger (allowed: ['currency', 'docTitle']); use add_column plus fill_from_file with a local source file
```

Exit code: 1

## 6. The chain is linear

v1.0 already has a child (v1.1), so a second child of v1.0 is refused: build on the newest.

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.0 --to v1.2
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: v1.0 already has child v1.1; the chain is linear, build on the newest version
```

Exit code: 1

## 7. Record, apply, verify, freeze

The change states its expected count (60). apply rebuilds the ground truth from the parent and refuses a different count. freeze pins both hashes.

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op replace_exact --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason typo on every row --from-value INVOCE --to-value INVOICE
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-1 (replace_exact on docTitle, expect 60)
```

Exit code: 0

```
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.1
SIMULATION: every value here is synthetic and invented; nothing is real data.
applied 1 change(s), changed cells per change [60]; gt sha256 67da4ac7124f
```

Exit code: 0

```
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
SIMULATION: every value here is synthetic and invented; nothing is real data.
ok   v1.0 (legacy)
ok   v1.1 (draft)
```

Exit code: 0

```
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.1 --approved-by reviewer
SIMULATION: every value here is synthetic and invented; nothing is real data.
froze v1.1, approved by reviewer
```

Exit code: 0

```
$ python3 -B tools/ledger.py list --dataset-dir datasets/invoice_demo
SIMULATION: every value here is synthetic and invented; nothing is real data.
version  status   parent   tickets
v1.0     legacy   -        -
v1.1     frozen   v1.0     TKT-2  <- newest frozen
```

Exit code: 0

```
$ python3 -B tools/ledger.py log --dataset-dir datasets/invoice_demo
SIMULATION: every value here is synthetic and invented; nothing is real data.
v1.0 [legacy]
v1.1 [frozen] parent=v1.0
  TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo
```

Exit code: 0

## 8. A frozen version is never edited

Exit 1: create a child instead.

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op set_if_blank --expect-changed 1 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason capture --value INVOICE
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: v1.1 is frozen and cannot change; create a child version
```

Exit code: 1

## 9. The corrected ground truth moves the score

Same predictions as moment 2, a different ground-truth hash, a much higher accuracy.

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.1 --run baseline_r1
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
```

Exit code: 0

## 10. A hand edit is caught

One byte is appended to the frozen ground truth (the set-up line shows how). verify rebuilds it from the parent and the change list and refuses. After the undo it verifies again.

```
$ printf x >> datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv    # a hand edit
```

Exit code: 0

```
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
SIMULATION: every value here is synthetic and invented; nothing is real data.
ok   v1.0 (legacy)
FAIL v1.1 (frozen)
ERROR: verify failed:
  ground truth is not reproducible from parent + changes (hand edit or stale): run apply
  manifest ground-truth hash does not match ground_truth.csv
  frozen ground-truth hash mismatch: the version was modified after freezing
```

Exit code: 1

```
$ cp datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv.bak datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv    # undo the hand edit
```

Exit code: 0

```
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
SIMULATION: every value here is synthetic and invented; nothing is real data.
ok   v1.0 (legacy)
ok   v1.1 (frozen)
```

Exit code: 0

## 11. A wrong expected count stops apply

A disposable copy of the legacy root is used so the main chain stays clean. The change expects 59 cells and would change 60: apply refuses and writes nothing.

```
$ cp -R datasets/invoice_demo/versions/v1.0 datasets/probe_demo/versions/v1.0
```

Exit code: 0

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/probe_demo --from v1.0 --to v1.1
SIMULATION: every value here is synthetic and invented; nothing is real data.
created draft v1.1 from v1.0
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/probe_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op replace_exact --expect-changed 59 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason capture --from-value INVOCE --to-value INVOICE
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-1 (replace_exact on docTitle, expect 59)
```

Exit code: 0

```
$ python3 -B tools/ledger.py apply --dataset-dir datasets/probe_demo --version v1.1
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: TKT-2-1: expected 59 changed cells, would change 60
```

Exit code: 1

## 12. A pipeline probe alone cannot freeze

The change is applied, but it rests on a probe only. freeze needs a bu or owner_rule confirmation.

```
$ cp -R datasets/invoice_demo/versions/v1.0 datasets/probe2_demo/versions/v1.0
```

Exit code: 0

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/probe2_demo --from v1.0 --to v1.1
SIMULATION: every value here is synthetic and invented; nothing is real data.
created draft v1.1 from v1.0
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/probe2_demo --version v1.1 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op replace_exact --expect-changed 60 --confirmation-kind pipeline_probe --confirmation-ref ref-1 --reason capture --from-value INVOCE --to-value INVOICE
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-1 (replace_exact on docTitle, expect 60)
```

Exit code: 0

```
$ python3 -B tools/ledger.py apply --dataset-dir datasets/probe2_demo --version v1.1
SIMULATION: every value here is synthetic and invented; nothing is real data.
applied 1 change(s), changed cells per change [60]; gt sha256 67da4ac7124f
```

Exit code: 0

```
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/probe2_demo --version v1.1 --approved-by reviewer
SIMULATION: every value here is synthetic and invented; nothing is real data.
ERROR: cannot freeze: ['TKT-2-1'] rest on pipeline_probe only; need bu or owner_rule confirmation
```

Exit code: 1

## 13. Add a column and fill it from a local source

add_column writes a header only. fill_from_file records the file NAME and its SHA-256, never the values; the values stay in the git-ignorable local file. 60 new cells, 50 filled.

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.1 --to v1.2
SIMULATION: every value here is synthetic and invented; nothing is real data.
created draft v1.2 from v1.1
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 --ticket TKT-2 --trigger schema_change --decision-key title_typo --field taxId --op add_column --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason capture --label Tax id
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-1 (add_column on taxId, expect 60)
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 --ticket TKT-2 --trigger bu_rule --decision-key title_typo --field taxId --op fill_from_file --expect-changed 50 --confirmation-kind bu --confirmation-ref ref-1 --reason capture --source local_sources/tax_ids.csv
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-2 (fill_from_file on taxId, expect 50)
```

Exit code: 0

```
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.2
SIMULATION: every value here is synthetic and invented; nothing is real data.
applied 2 change(s), changed cells per change [60, 50]; gt sha256 1ad78c1fd2df
```

Exit code: 0

```
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.2 --approved-by reviewer
SIMULATION: every value here is synthetic and invented; nothing is real data.
froze v1.2, approved by reviewer
```

Exit code: 0

## 14. Replace values, drop a column, keep some documents

replace_from_file overwrites cells that differ from the source (5). drop_column removes a column (60 cells). keep_documents keeps the documents whose file name contains a pattern and removes the rest (51).

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.2 --to v1.3
SIMULATION: every value here is synthetic and invented; nothing is real data.
created draft v1.3 from v1.2
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 --ticket TKT-2 --trigger gt_error --decision-key title_typo --field taxId --op replace_from_file --expect-changed 5 --confirmation-kind bu --confirmation-ref ref-1 --reason capture --source local_sources/tax_ids_corrected.csv
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-1 (replace_from_file on taxId, expect 5)
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 --ticket TKT-2 --trigger policy_change --decision-key title_typo --field memo --op drop_column --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason capture
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-2 (drop_column on memo, expect 60)
```

Exit code: 0

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 --ticket TKT-2 --trigger policy_change --decision-key title_typo --field FileName --op keep_documents --expect-changed 51 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason capture --value DOC_00
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded TKT-2-3 (keep_documents on FileName, expect 51)
```

Exit code: 0

```
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.3
SIMULATION: every value here is synthetic and invented; nothing is real data.
applied 3 change(s), changed cells per change [5, 60, 51]; gt sha256 632943f40369
```

Exit code: 0

```
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
SIMULATION: every value here is synthetic and invented; nothing is real data.
ok   v1.0 (legacy)
ok   v1.1 (frozen)
ok   v1.2 (frozen)
ok   v1.3 (draft)
```

Exit code: 0

```
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.3 --approved-by reviewer
SIMULATION: every value here is synthetic and invented; nothing is real data.
froze v1.3, approved by reviewer
```

Exit code: 0

```
$ python3 -B tools/ledger.py log --dataset-dir datasets/invoice_demo
SIMULATION: every value here is synthetic and invented; nothing is real data.
v1.0 [legacy]
v1.1 [frozen] parent=v1.0
  TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo
v1.2 [frozen] parent=v1.1
  TKT-2-1 schema_change taxId add_column n=60 confirmed=owner_rule(owner-rule) decision=title_typo
  TKT-2-2 bu_rule taxId fill_from_file n=50 confirmed=bu(ref-1) decision=title_typo
v1.3 [frozen] parent=v1.2
  TKT-2-1 gt_error taxId replace_from_file n=5 confirmed=bu(ref-1) decision=title_typo
  TKT-2-2 policy_change memo drop_column n=60 confirmed=owner_rule(owner-rule) decision=title_typo
  TKT-2-3 policy_change FileName keep_documents n=51 confirmed=owner_rule(owner-rule) decision=title_typo
```

Exit code: 0

## 15. The newest-frozen pin check

A plan that pins v1.0 while v1.1, v1.2 and v1.3 are frozen descendants is a problem (exit 1) until the user's decision with the key dataset_version is recorded.

```
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.0
SIMULATION: every value here is synthetic and invented; nothing is real data.
PIN PROBLEM: plan pins invoice_demo:v1.0 but newer frozen version(s) exist: v1.1, v1.2, v1.3; show them to the user and record the decision with: ledger.py decide --ticket <T> --key dataset_version ...
```

Exit code: 1

```
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.3
SIMULATION: every value here is synthetic and invented; nothing is real data.
PIN OK: no newer frozen version descends from invoice_demo:v1.3
```

Exit code: 0

```
$ python3 -B tools/ledger.py decide --ticket TKT-9 --key dataset_version --choice stay on v1.0 for this ticket
SIMULATION: every value here is synthetic and invented; nothing is real data.
recorded decision 'dataset_version' for TKT-9 (decided by user)
```

Exit code: 0

```
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.0 --ticket TKT-9
SIMULATION: every value here is synthetic and invented; nothing is real data.
PIN OK: invoice_demo:v1.0 is older than v1.1, v1.2, v1.3, and the decision 'dataset_version' is recorded
```

Exit code: 0

## 16. The simulated scenarios

Five scenarios; each writes 3 baseline and 3 candidate repeats with an invented execution contract. Scoring below uses the frozen v1.1 (the later versions change the columns).

```
$ python3 -B tools/synth.py scenarios
SIMULATION: every value here is synthetic and invented; nothing is real data.
good_fix         Candidate fixes the BU document and leaves everything else alone.
bu_only_trap     Candidate fixes the BU document but quietly hurts eight other documents and an older BU case.
aa_noise         Candidate is IDENTICAL to baseline (an A/A control). Shows how much numbers move by chance.
latency_regress  Candidate fixes the BU document but is about 60 percent slower.
contract_drift   Candidate behaves like baseline but ran with a lower image resolution (a different execution contract).
```

Exit code: 0

## 17. A good fix passes

The BU document improves, nothing else moves beyond the noise. Exit 0. This is evidence on invented data, not an approval.

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/good_fix (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                    0.9     0.0667     0.8833  PASS
blank_false_positive_not_higher        0.0256     0.0256     0.0256  PASS
accuracy_not_lower                       0.97     0.0067     0.9633  PASS
high_precision_not_lower               0.9924     0.0076     0.9888  PASS
high_coverage_drop_le_2pts               0.84     0.0667     0.8433  PASS
escaped_high_wrong_not_higher          0.0067     0.0067       0.01  PASS
overall_delta_ge_-0.2pts                    -    -0.0087    -0.0011  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                   15.67      19.59      14.62  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 15 of 300 cells; baseline vs candidate differ on 15.7 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 1 on the watch list (worse by majority only), 2 better by majority
  watch  DOC_046|vendorName
  BU case better BU_001|vendorName

VERDICT: PASS  (evidence on SIMULATION data, not an approval)
```

Exit code: 0

## 18. The same gate in strict mode

No noise tolerance: the worst candidate repeat against the worst baseline repeat exactly.

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName --strict
SIMULATION: every value here is synthetic and invented; nothing is real data.
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance OFF (strict)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                    0.9        0.0     0.8833  FAIL
blank_false_positive_not_higher        0.0256        0.0     0.0256  PASS
accuracy_not_lower                       0.97        0.0     0.9633  FAIL
high_precision_not_lower               0.9924        0.0     0.9888  FAIL
high_coverage_drop_le_2pts               0.84       0.02     0.8433  PASS
escaped_high_wrong_not_higher          0.0067        0.0       0.01  FAIL
overall_delta_ge_-0.2pts                    -     -0.002    -0.0011  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                   15.67      19.59      14.62  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 15 of 300 cells; baseline vs candidate differ on 15.7 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 1 on the watch list (worse by majority only), 2 better by majority
  watch  DOC_046|vendorName
  BU case better BU_001|vendorName

VERDICT: FAIL (target_recall_not_lost, accuracy_not_lower, high_precision_not_lower, escaped_high_wrong_not_higher)  (evidence on SIMULATION data, not an approval)
```

Exit code: 1

## 19. The BU-only trap

The BU document is fixed, eight other documents and an older BU case get worse. The gate names them. Exit 1.

```
$ python3 -B tools/synth.py runs --root . --scenario bu_only_trap
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/bu_only_trap (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/bu_only_trap --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9633 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9433 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9733 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/bu_only_trap --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                 0.8833       0.05       0.85  PASS
blank_false_positive_not_higher        0.0256     0.0256     0.0256  PASS
accuracy_not_lower                     0.9633       0.02     0.9433  FAIL
high_precision_not_lower                0.996      0.004     0.9925  PASS
high_coverage_drop_le_2pts             0.8433     0.0767       0.86  PASS
escaped_high_wrong_not_higher          0.0033     0.0033     0.0067  PASS
overall_delta_ge_-0.2pts                    -     -0.022    -0.0122  PASS
no_target_doc_consistently_worse            0          0          2  FAIL
bu_pack_no_case_worse                       0          0          1  FAIL
p95_latency_le_+25pct                   16.01      20.01      17.12  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 18 of 300 cells; baseline vs candidate differ on 18.8 cells on average
target field 'vendorName': 2 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 5 on the watch list (worse by majority only), 2 better by majority
  WORSE  DOC_005|vendorName
  WORSE  DOC_008|vendorName
  watch  DOC_001|vendorName
  watch  DOC_002|vendorName
  watch  DOC_003|vendorName
  watch  DOC_004|vendorName
  watch  DOC_007|vendorName
  BU CASE WORSE  BU_002|invoiceTotal
  BU case better BU_001|vendorName

VERDICT: FAIL (accuracy_not_lower, no_target_doc_consistently_worse, bu_pack_no_case_worse)  (evidence on SIMULATION data, not an approval)
```

Exit code: 1

## 20. The A/A control

The candidate is identical to the baseline. The gate passes with noise tolerance, and the noise floor line shows how many cells move by chance.

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/aa_noise (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9767 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9800 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9833 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/aa_noise --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                 0.9333     0.0333     0.9333  PASS
blank_false_positive_not_higher        0.0256     0.0256     0.0256  PASS
accuracy_not_lower                     0.9667     0.0167     0.9767  PASS
high_precision_not_lower               0.9891     0.0038     0.9963  PASS
high_coverage_drop_le_2pts             0.8733     0.0767     0.8933  PASS
escaped_high_wrong_not_higher            0.01     0.0033     0.0033  PASS
overall_delta_ge_-0.2pts                    -    -0.0187     0.0078  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                   15.59      19.48      18.04  PASS
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 20 of 300 cells; baseline vs candidate differ on 13.7 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 0 on the watch list (worse by majority only), 0 better by majority

VERDICT: PASS  (evidence on SIMULATION data, not an approval)
```

Exit code: 0

## 21. A latency regression

Quality is fine, the candidate is about 60 percent slower. Exit 1 on p95.

```
$ python3 -B tools/synth.py runs --root . --scenario latency_regress
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/latency_regress (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/latency_regress --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9933 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9800 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9933 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9800 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/latency_regress --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                 0.9167     0.0667     0.9167  PASS
blank_false_positive_not_higher           0.0        0.0        0.0  PASS
accuracy_not_lower                     0.9667     0.0267       0.98  PASS
high_precision_not_lower               0.9961     0.0001     0.9961  PASS
high_coverage_drop_le_2pts             0.8533     0.0367       0.85  PASS
escaped_high_wrong_not_higher          0.0033        0.0     0.0033  PASS
overall_delta_ge_-0.2pts                    -    -0.0287     0.0056  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                   15.64      19.55      25.78  FAIL
no_failed_documents                         0          0          0  PASS

noise floor: two repeats of the SAME baseline differ on up to 16 of 300 cells; baseline vs candidate differ on 9.4 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 0 on the watch list (worse by majority only), 1 better by majority
  BU case better BU_001|vendorName

VERDICT: FAIL (p95_latency_le_+25pct)  (evidence on SIMULATION data, not an approval)
```

Exit code: 1

## 22. A different execution contract is not comparable

The candidate ran at a lower image resolution. The numbers look fine, but the arms were not measured the same way: NOT_COMPARABLE, exit 2.

```
$ python3 -B tools/synth.py runs --root . --scenario contract_drift
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/contract_drift (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/contract_drift --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9867 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9633 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9600 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/contract_drift --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
  baseline_r1: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  baseline_r2: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  baseline_r3: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
NOT COMPARABLE: execution_contract_hash mismatch
```

Exit code: 2

## 23. Arms scored against different ground truth are not comparable

Three baseline repeats are scored against v1.0, the rest against v1.1. Exit 2, with the reason.

```
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.0 --run baseline_r1 --run baseline_r2 --run baseline_r3
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.7767 on v1.0 (485ec372)
scored baseline_r2: accuracy 0.7833 on v1.0 (485ec372)
scored baseline_r3: accuracy 0.7733 on v1.0 (485ec372)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
  baseline_r1: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  baseline_r2: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  baseline_r3: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
NOT COMPARABLE: dataset_release mismatch, document_set_hash mismatch; runs were scored against different ground truth; arms are never compared across versions
```

Exit code: 2

```
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
```

Exit code: 0

## 24. A missing item is UNAVAILABLE, never comparable

Legacy runs without an execution contract. The gate does not guess: UNAVAILABLE, exit 3.

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix --no-contract
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/good_fix without an execution contract
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
  baseline_r1: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  baseline_r2: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  baseline_r3: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract unavailable
UNAVAILABLE: execution_contract_hash unavailable; a missing item is never treated as 'same', so the arms cannot be called comparable (score again, or rerun with an execution contract)
```

Exit code: 3

## 25. Latency under load is load evidence

All runs used 3 workers (the same contract on both arms). The quality gates still apply; the p95 gate is shown but not applied (a demo choice).

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix --concurrency 3
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 6 runs under runs/good_fix (concurrency 3)
```

Exit code: 0

```
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
SIMULATION: every value here is synthetic and invented; nothing is real data.
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
```

Exit code: 0

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
SIMULATION: every value here is synthetic and invented; nothing is real data.
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

gate                               base worst  tolerance cand worst  verdict
target_recall_not_lost                    0.9     0.0667     0.8833  PASS
blank_false_positive_not_higher        0.0256     0.0256     0.0256  PASS
accuracy_not_lower                       0.97     0.0067     0.9633  PASS
high_precision_not_lower               0.9924     0.0076     0.9888  PASS
high_coverage_drop_le_2pts               0.84     0.0667     0.8433  PASS
escaped_high_wrong_not_higher          0.0067     0.0067       0.01  PASS
overall_delta_ge_-0.2pts                    -    -0.0087    -0.0011  PASS
no_target_doc_consistently_worse            0          0          0  PASS
bu_pack_no_case_worse                       0          0          0  PASS
p95_latency_le_+25pct                    23.5      29.38      21.93  LOAD (not applied)
no_failed_documents                         0          0          0  PASS
note: the runs used up to 3 workers; latency under load is load evidence, not a latency comparison, so the p95 gate is not applied (demo choice)

noise floor: two repeats of the SAME baseline differ on up to 15 of 300 cells; baseline vs candidate differ on 15.7 cells on average
target field 'vendorName': 0 document(s) consistently worse (all baseline repeats right, all candidate repeats wrong), 1 on the watch list (worse by majority only), 2 better by majority
  watch  DOC_046|vendorName
  BU case better BU_001|vendorName

VERDICT: PASS  (evidence on SIMULATION data, not an approval)
```

Exit code: 0

## 26. Stability across three repeats

How often the VALUE repeats, not whether it is right. With three repeats any disagreement is below 80 percent, so MEDIUM cannot occur.

```
$ python3 -B tools/variance.py --runs runs/aa_noise --arm baseline
SIMULATION: every value here is synthetic and invented; nothing is real data.
value stability across 3 baseline repeats (63 documents; majority vote: HIGH = identical in every repeat, MEDIUM >= 80 percent, LOW below)
field          avg consistency  always same  HIGH  MEDIUM  LOW
currency                98.41%       95.24%    60       0    3
docTitle                98.41%       95.24%    60       0    3
invoiceTotal            95.24%       85.71%    54       0    9
memo                    99.47%       98.41%    62       0    1
vendorName              94.18%       82.54%    52       0   11
stability is not correctness: a value can repeat identically and be wrong
note: with fewer than 5 repeats any disagreement is below 80 percent, so MEDIUM cannot occur
```

Exit code: 0

## 27. Stability across five repeats

With five repeats one disagreement is exactly 80 percent: MEDIUM exists.

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise --repeats 5
SIMULATION: every value here is synthetic and invented; nothing is real data.
wrote 10 runs under runs/aa_noise (concurrency 1)
```

Exit code: 0

```
$ python3 -B tools/variance.py --runs runs/aa_noise --arm baseline
SIMULATION: every value here is synthetic and invented; nothing is real data.
value stability across 5 baseline repeats (63 documents; majority vote: HIGH = identical in every repeat, MEDIUM >= 80 percent, LOW below)
field          avg consistency  always same  HIGH  MEDIUM  LOW
currency                98.10%       90.48%    57       6    0
docTitle                99.05%       95.24%    60       3    0
invoiceTotal            94.92%       74.60%    47      16    0
memo                    99.68%       98.41%    62       1    0
vendorName              95.56%       79.37%    50      12    1
stability is not correctness: a value can repeat identically and be wrong
```

Exit code: 0
