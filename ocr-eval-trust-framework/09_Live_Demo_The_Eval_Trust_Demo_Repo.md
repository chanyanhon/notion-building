# 9. Live Demo: The Eval Trust Demo Repo

Navigation: Previous: [[8. Case Studies: Numbers That Lied]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (3 minutes on the core path, see "The three-command version").
**Say this:** "Every claim in this series is one idea: a number needs an identity, and a gate needs to know the noise. Here is that idea as a small folder of Python with no network and no customer data. I will show the same predictions scoring 0.77 and then 0.97 because one label changed, eight shortcuts that the ledger refuses, three reasons the gate refuses to compare two sets of runs, and a candidate that fixes the reported document and still fails because it names every document it hurt. Everything you see is invented."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every document, vendor, amount, ticket id (`TKT-n`), reference, hash and number is invented; nothing talks to a tracker, a cloud account, a model or the real ledger, and there are no dates or random state.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from a scratch copy of the demo folder (no network, standard library only). The first line of every real output, `SIMULATION: every value here is synthetic and invented; nothing is real data.`, is left out below to save space; long outputs say "excerpt" where lines are left out. A line `[exit N]` appears only when the exit code is not 0. The same commands are captured in full in the demo's `EXPECTED_OUTPUT.md`, which the tool `capture_expected.py --check` keeps current.

Three kinds of statement are marked in the demo, as in the rest of the series:
- **Repository rule or behaviour**: copied from the real code that we read: the seven ledger operations, the three confirmation levels the ledger knows (`bu`, `owner_rule`, `pipeline_probe`), the rule that a frozen version never changes and that a `pipeline_probe` alone cannot freeze, the newest-frozen pin rule, the six comparability items and the verdicts `NOT_COMPARABLE` and `UNAVAILABLE`, the canonical comparison used for correctness, and the majority-vote stability classes.
- **Series guidance**: worst-baseline gating, the baseline's own spread as the noise allowance, naming every worse document, the separate BU pack, and the staged repeats (1 plus 1, then 3 plus 3).
- **Demo choice**: the invented invoice form, the allowed public fields, the exit codes, the gate thresholds in `gates.json`, the five scenarios, and the words `LOAD`, `WORSE` and `watch`. In the real procedure the final gate call is a recorded human review with the same evidence.

## What the demo is

A small toolkit (Python standard library only, Python 3.12 or later) that makes four ideas of the framework runnable:

| Idea | Tool | Page of this series |
|---|---|---|
| A ground-truth version is its parent plus recorded change records | `tools/ledger.py` | [[4. Ground Truth Governance]] |
| The newest frozen version is the default pin | `tools/pin.py` | [[4. Ground Truth Governance]] |
| A number carries its identity; a missing item is `UNAVAILABLE`, never "same" | `tools/comparability.py`, `tools/abgate.py score` | [[2. Core Idea: A Number Needs an Identity]], [[7. Comparators, Scorers and the Noise Rules]] |
| Gate against the worst baseline repeat, with the baseline spread as the noise allowance; name every worse document | `tools/abgate.py gate`, `tools/variance.py` | [[6. The Experiment Protocol]], [[7. Comparators, Scorers and the Noise Rules]] |

Supporting tools: `tools/synth.py` (synthetic ground truth, local sources and simulated runs, seeded), `tools/common.py` (hashing, two-row-header CSV, normalisation), `tools/capture_expected.py` (writes or checks `EXPECTED_OUTPUT.md`) and `tools/check_parity.py` (read-only comparison with the real code). The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]]; where each piece sits in production is in [[Appendix H: Demo Repo Location and Mapping to Production]].

## The layout

```
eval_trust_demo/
  README.md
  EXPECTED_OUTPUT.md          real output of 79 commands, captured by capture_expected.py
  gates.json                  gate settings (noise tolerance, coverage drop, latency limit, skip columns)
  .gitignore                  generated folders are not versioned
  tools/
    common.py  synth.py  ledger.py  pin.py  comparability.py
    variance.py  abgate.py  capture_expected.py  check_parity.py
  tests/test_demo.py          128 tests
```

Generated when you run the commands (git-ignored): `datasets/`, `runs/`, `cases/`, `local_sources/`, `.synth/`. The data: 60 invoice documents with five fields, a ground truth `v1.0` with a deliberate typo in `docTitle` on every row, and three scoped BU cases.

## Setup (1 minute, before the audience arrives)

Work in a scratch copy so the package stays clean:

```
W=$(mktemp -d); cp -R eval_trust_demo/. $W; cd $W
python3 -B -m unittest discover -s tests       # 128 tests, about 9 seconds
python3 -B tools/capture_expected.py --check   # PASS when EXPECTED_OUTPUT.md is current
D=datasets/invoice_demo
```

The two checks print `OK` and `PASS`. Then generate the world:

```
$ python3 -B tools/synth.py data --root .
wrote 60 documents (v1.0 with a typo in docTitle) and 3 scoped BU cases
$ python3 -B tools/synth.py source --root .
wrote local_sources/tax_ids.csv (50 filled, 10 blank) and tax_ids_corrected.csv (5 values)
$ python3 -B tools/ledger.py list --dataset-dir datasets/invoice_demo
version  status   parent   tickets
v1.0     legacy   -        -  <- newest frozen
$ python3 -B tools/synth.py runs --root . --scenario aa_noise
wrote 6 runs under runs/aa_noise (concurrency 1)
```

Say: "Sixty invoices, three BU cases, six simulated runs: three baseline repeats and three candidate repeats that are identical to the baseline, which is the A/A control. Version `v1.0` is a legacy root: it has no ledger, so it is read-only history."

## Moment 1: the same predictions, two scores (2 minutes)

Score one run on the legacy ground truth:

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.0 \
  --run baseline_r1
scored baseline_r1: accuracy 0.7700 on v1.0 (485ec372)
```

Say: "The model did not change. The label is wrong on 60 cells." Now fix the label the governed way. First the ledger refuses a change nobody decided:

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.0 --to v1.1
created draft v1.1 from v1.0
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle \
  --op replace_exact --expect-changed 60 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'typo on every row' --from-value INVOCE \
  --to-value INVOICE
ERROR: no user decision 'title_typo' recorded for TKT-2 (decision not found or not decided by the user; run `decide` first)
[exit 1]
```

Record the user's decision, then the change is accepted. `apply` rebuilds the ground truth from the parent and refuses a count that differs from the expected one, and `freeze` pins both hashes:

```
$ python3 -B tools/ledger.py decide --ticket TKT-2 --key title_typo \
  --choice 'fix the title on every row'
recorded decision 'title_typo' for TKT-2 (decided by user)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle \
  --op replace_exact --expect-changed 60 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'typo on every row' --from-value INVOCE \
  --to-value INVOICE
recorded TKT-2-1 (replace_exact on docTitle, expect 60)
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.1
applied 1 change(s), changed cells per change [60]; gt sha256 67da4ac7124f
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
ok   v1.0 (legacy)
ok   v1.1 (draft)
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.1 \
  --approved-by reviewer
froze v1.1, approved by reviewer
```

Score the same run again, then read the changelog:

```
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.1 \
  --run baseline_r1
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
$ python3 -B tools/ledger.py log --dataset-dir datasets/invoice_demo
v1.0 [legacy]
v1.1 [frozen] parent=v1.0
  TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(owner-rule) decision=title_typo
```

Say: "0.7700 became 0.9667 and the hash in brackets changed. The pipeline did not change. 20 points were a wrong label, and the change has a record: who decided, how many cells, which confirmation. Page 2 quotes these two numbers." The hash prefix is the identity: a score line without it is not a number you can compare.

## Moment 2: the ledger says no (1 minute 30 seconds)

Eight refusals in all, each a rule from page 4 enforced by code instead of by memory: the missing decision was in Moment 1, the customer-data field is in Moment 3, and six are here (four run live, two on disposable copies). Exit code 1 means "a rule was violated".

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field docTitle --op set_if_blank \
  --expect-changed 1 --confirmation-kind owner_rule --confirmation-ref owner-rule \
  --reason 'demo change' --value INVOICE
ERROR: v1.1 is frozen and cannot change; create a child version
[exit 1]
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.0 --to v1.2
ERROR: v1.0 already has child v1.1; the chain is linear, build on the newest version
[exit 1]
```

A decision that the agent recorded does not count (the demo takes a `--decided-by` label; only `user` is accepted; who really typed it is not proved):

```
$ python3 -B tools/ledger.py decide --ticket TKT-3 --key title_typo --choice 'fix it' \
  --decided-by agent
recorded decision 'title_typo' for TKT-3 (decided by agent)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.1 \
  --ticket TKT-3 --trigger gt_error --decision-key title_typo --field docTitle \
  --op replace_exact --expect-changed 60 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'demo change' --from-value INVOCE --to-value INVOICE
ERROR: no user decision 'title_typo' recorded for TKT-3 (decision not found or not decided by the user; run `decide` first)
[exit 1]
```

A hand edit to the frozen ground truth is caught, because `verify` rebuilds the file from the parent and the change list and compares three hashes. The demo applies the edit with `printf`; after the undo, `verify` is clean again:

```
$ printf x >> datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv    # a hand edit
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
ok   v1.0 (legacy)
FAIL v1.1 (frozen)
ERROR: verify failed:
  ground truth is not reproducible from parent + changes (hand edit or stale): run apply
  manifest ground-truth hash does not match ground_truth.csv
  frozen ground-truth hash mismatch: the version was modified after freezing
[exit 1]
$ cp datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv.bak datasets/invoice_demo/versions/v1.1/ground_truth/ground_truth.csv    # undo the hand edit
$ python3 -B tools/ledger.py verify --dataset-dir datasets/invoice_demo --all
ok   v1.0 (legacy)
ok   v1.1 (frozen)
```

Two more refusals need a disposable copy of the legacy root (`cp -R datasets/invoice_demo/versions/v1.0 datasets/probe_demo/versions/v1.0`, then `new`, `add-change`, `apply` or `freeze` with `--dataset-dir datasets/probe_demo`); they are moments 11 and 12 of `EXPECTED_OUTPUT.md`. The lines below were run for this page on such copies:

| Try | Message (real output) |
|---|---|
| A wrong expected count (59 instead of 60), then `apply` | `ERROR: TKT-2-1: expected 59 changed cells, would change 60` (nothing is written) |
| `freeze` when the only confirmation is `pipeline_probe` | `ERROR: cannot freeze: ['TKT-2-1'] rest on pipeline_probe only; need bu or owner_rule confirmation` |

The probe-only line shows the confirmation levels: `bu` and `owner_rule` can freeze; `pipeline_probe` is evidence, not a decision.

## Moment 3: seven operations, one counted change each (1 minute)

The ledger knows seven operations (`set_if_blank`, `replace_exact`, `drop_column`, `add_column`, `fill_from_file`, `replace_from_file`, `keep_documents`). `set_if_blank` appears above only as a refusal: it fills blank cells of a public field. The other five run here. `fill_from_file` records the file NAME and its SHA-256, never the values; the values stay in a local file that is not versioned.

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.1 --to v1.2
created draft v1.2 from v1.1
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field vendorName \
  --op set_if_blank --expect-changed 1 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'demo change' --value X
ERROR: field 'vendorName' is not public: values of customer-data fields must not reach the ledger (allowed: ['currency', 'docTitle']); use add_column plus fill_from_file with a local source file
[exit 1]
```

```
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 \
  --ticket TKT-2 --trigger schema_change --decision-key title_typo --field taxId --op add_column \
  --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule \
  --reason 'demo change' --label 'Tax id'
recorded TKT-2-1 (add_column on taxId, expect 60)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.2 \
  --ticket TKT-2 --trigger bu_rule --decision-key title_typo --field taxId --op fill_from_file \
  --expect-changed 50 --confirmation-kind bu --confirmation-ref ref-1 --reason 'demo change' \
  --source local_sources/tax_ids.csv
recorded TKT-2-2 (fill_from_file on taxId, expect 50)
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.2
applied 2 change(s), changed cells per change [60, 50]; gt sha256 1ad78c1fd2df
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.2 \
  --approved-by reviewer
froze v1.2, approved by reviewer
```

```
$ python3 -B tools/ledger.py new --dataset-dir datasets/invoice_demo --from v1.2 --to v1.3
created draft v1.3 from v1.2
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 \
  --ticket TKT-2 --trigger gt_error --decision-key title_typo --field taxId \
  --op replace_from_file --expect-changed 5 --confirmation-kind bu --confirmation-ref ref-1 \
  --reason 'demo change' --source local_sources/tax_ids_corrected.csv
recorded TKT-2-1 (replace_from_file on taxId, expect 5)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 \
  --ticket TKT-2 --trigger policy_change --decision-key title_typo --field memo --op drop_column \
  --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule \
  --reason 'demo change'
recorded TKT-2-2 (drop_column on memo, expect 60)
$ python3 -B tools/ledger.py add-change --dataset-dir datasets/invoice_demo --version v1.3 \
  --ticket TKT-2 --trigger policy_change --decision-key title_typo --field FileName \
  --op keep_documents --expect-changed 51 --confirmation-kind owner_rule \
  --confirmation-ref owner-rule --reason 'demo change' --value DOC_00
recorded TKT-2-3 (keep_documents on FileName, expect 51)
$ python3 -B tools/ledger.py apply --dataset-dir datasets/invoice_demo --version v1.3
applied 3 change(s), changed cells per change [5, 60, 51]; gt sha256 632943f40369
$ python3 -B tools/ledger.py freeze --dataset-dir datasets/invoice_demo --version v1.3 \
  --approved-by reviewer
froze v1.3, approved by reviewer
```

```
$ python3 -B tools/ledger.py log --dataset-dir datasets/invoice_demo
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

Say: "Each line is one change: the ticket, the trigger, the field, the operation, the exact count of cells it touched, the confirmation and the decision key. 60, 50, 5, 60, 51: apply refused anything else."

## Moment 4: the newest-frozen pin check (45 seconds)

Three frozen versions now descend from `v1.0`. A plan that still pins `v1.0` is a problem until the user's decision with the key `dataset_version` is recorded:

```
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.0
PIN PROBLEM: plan pins invoice_demo:v1.0 but newer frozen version(s) exist: v1.1, v1.2, v1.3; show them to the user and record the decision with: ledger.py decide --ticket <T> --key dataset_version ...
[exit 1]
$ python3 -B tools/ledger.py decide --ticket TKT-9 --key dataset_version \
  --choice 'stay on v1.0 for this ticket'
recorded decision 'dataset_version' for TKT-9 (decided by user)
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.0 \
  --ticket TKT-9
PIN OK: invoice_demo:v1.0 is older than v1.1, v1.2, v1.3, and the decision 'dataset_version' is recorded
$ python3 -B tools/pin.py check --dataset-dir datasets/invoice_demo --pin invoice_demo:v1.3
PIN OK: no newer frozen version descends from invoice_demo:v1.3
```

Say: "The check proves a decision exists, not what it chose. It fires only for a frozen descendant; drafts and unrelated branches are ignored." In production the check runs from the ticket tool; here it is a plain command.

## Moment 5: three verdicts for "not the same" (1 minute 30 seconds)

The scenarios write three baseline and three candidate repeats, each with an invented execution contract (model label, prompt label, image resolution, concurrency):

```
$ python3 -B tools/synth.py scenarios
good_fix         Candidate fixes the BU document and leaves everything else alone.
bu_only_trap     Candidate fixes the BU document but quietly hurts eight other documents and an older BU case.
aa_noise         Candidate is IDENTICAL to baseline (an A/A control). Shows how much numbers move by chance.
latency_regress  Candidate fixes the BU document but is about 60 percent slower.
contract_drift   Candidate behaves like baseline but ran with a lower image resolution (a different execution contract).
```

First, the candidate ran at a lower image resolution. The scores look fine, the arms were not measured the same way:

```
$ python3 -B tools/synth.py runs --root . --scenario contract_drift
wrote 6 runs under runs/contract_drift (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/contract_drift \
  --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9867 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9633 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9600 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/contract_drift --target vendorName
  baseline_r1: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  baseline_r2: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  baseline_r3: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract b8173413fd1df9bf
NOT COMPARABLE: execution_contract_hash mismatch
[exit 2]
```

Second, three baseline repeats are scored against `v1.0` and the candidate repeats against `v1.1` (generate the `good_fix` scenario, score it on `v1.1`, then score the baseline again on the old version):

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
wrote 6 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.0 \
  --run baseline_r1 --run baseline_r2 --run baseline_r3
scored baseline_r1: accuracy 0.7767 on v1.0 (485ec372)
scored baseline_r2: accuracy 0.7833 on v1.0 (485ec372)
scored baseline_r3: accuracy 0.7733 on v1.0 (485ec372)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
  baseline_r1: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  baseline_r2: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  baseline_r3: invoice_demo:v1.0@485ec372ddd4, contract 319a4f31bd2148f7
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract 319a4f31bd2148f7
NOT COMPARABLE: dataset_release mismatch, document_set_hash mismatch; runs were scored against different ground truth; arms are never compared across versions
[exit 2]
```

Third, runs without an execution contract (older runs). The gate does not guess:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix --no-contract
wrote 6 runs under runs/good_fix without an execution contract
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
  baseline_r1: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  baseline_r2: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  baseline_r3: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r1: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r2: invoice_demo:v1.1@67da4ac7124f, contract unavailable
  candidate_r3: invoice_demo:v1.1@67da4ac7124f, contract unavailable
UNAVAILABLE: execution_contract_hash unavailable; a missing item is never treated as 'same', so the arms cannot be called comparable (score again, or rerun with an execution contract)
[exit 3]
```

Say: "Three lines, three different exit codes. 2 means two things were measured differently. 3 means we cannot tell, because an item is missing; a missing item is never the same as an equal item." The six items compared are the form, the dataset release, the evaluation hash, the document set, the field policy and the execution contract. A missing item wins over a mismatch.

## Moment 6: the gate names the documents (2 minutes)

First the trap: the candidate fixes the reported document, hurts other documents and an older BU case.

```
$ python3 -B tools/synth.py runs --root . --scenario bu_only_trap
wrote 6 runs under runs/bu_only_trap (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/bu_only_trap \
  --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9633 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9433 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9733 on v1.1 (67da4ac7)
```

```
$ python3 -B tools/abgate.py gate --runs runs/bu_only_trap --target vendorName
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
[exit 1]
```

Point out two things:
1. **The aggregate hides it.** `overall_delta_ge_-0.2pts` still PASSES, because the baseline's own spread widens the allowance. Only the named-document checks catch the damage: `no_target_doc_consistently_worse` (two documents where every baseline repeat was right and every candidate repeat was wrong) and `bu_pack_no_case_worse` (a case from the older BU pack).
2. **The `watch` lines** are documents worse by majority only; they are not failures, they are the list to look at before you accept.

Then noise is real. The genuine fix passes in the default mode and fails in strict mode (no allowance), although it changes nothing outside the reported document:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
wrote 6 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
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

```
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName --strict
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
[exit 1]
```

Say: "A gate tighter than the noise raises false alarms. Look at the noise floor line: two repeats of the same baseline already differ on 15 of 300 cells. The baseline's own spread is the honest allowance. The cure for false alarms is more repeats or more cells, not a looser story." The A/A control (`aa_noise`) and the 60 percent slower candidate (`latency_regress`, FAIL on `p95_latency_le_+25pct` only) are in `EXPECTED_OUTPUT.md` moments 17 to 21.

Latency is also evidence with a condition. If the runs used more than one worker (`synth.py runs --concurrency 3`), the quality gates still apply and the p95 gate is shown but not applied, because latency under load is load evidence, not a latency comparison (a demo choice; the real procedure keeps the same distinction, see page 7). Excerpt:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix --concurrency 3
wrote 6 runs under runs/good_fix (concurrency 3)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)

...
p95_latency_le_+25pct                    23.5      29.38      21.93  LOAD (not applied)
...
note: the runs used up to 3 workers; latency under load is load evidence, not a latency comparison, so the p95 gate is not applied (demo choice)
...
```

## Moment 7: stability and staged repeats (45 seconds)

`variance.py` measures how often the VALUE repeats across repeats of one arm, not whether it is right. With three repeats any disagreement is below 80 percent, so MEDIUM cannot occur; with five it can:

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise
wrote 6 runs under runs/aa_noise (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/aa_noise --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9667 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9767 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9800 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9833 on v1.1 (67da4ac7)
$ python3 -B tools/variance.py --runs runs/aa_noise --arm baseline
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

```
$ python3 -B tools/synth.py runs --root . --scenario aa_noise --repeats 5
wrote 10 runs under runs/aa_noise (concurrency 1)
$ python3 -B tools/variance.py --runs runs/aa_noise --arm baseline
value stability across 5 baseline repeats (63 documents; majority vote: HIGH = identical in every repeat, MEDIUM >= 80 percent, LOW below)
field          avg consistency  always same  HIGH  MEDIUM  LOW
currency                98.10%       90.48%    57       6    0
docTitle                99.05%       95.24%    60       3    0
invoiceTotal            94.92%       74.60%    47      16    0
memo                    99.68%       98.41%    62       1    0
vendorName              95.56%       79.37%    50      12    1
stability is not correctness: a value can repeat identically and be wrong
```

The demo has no stage logic. What it does show is the arithmetic behind the staged repeats of page 6: one repeat per arm has no spread, so the tolerance is 0.0 and chance alone can fail a good fix. Start clean (`synth.py runs` does not delete older repeat folders, and runs left from another command with other settings mix in and are refused by the contract check):

```
$ rm -rf runs/good_fix
$ python3 -B tools/synth.py runs --root . --scenario good_fix --repeats 1
wrote 2 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x1, candidate x1; noise tolerance ON (baseline spread)
WARNING: fewer than 3 repeats per arm; spread and majority are weak evidence

...
target_recall_not_lost                   0.95        0.0        0.9  FAIL
...
high_precision_not_lower                  1.0        0.0     0.9962  FAIL
...
escaped_high_wrong_not_higher             0.0        0.0     0.0033  FAIL
...
no_target_doc_consistently_worse            0          0          6  FAIL
...
VERDICT: FAIL (target_recall_not_lost, high_precision_not_lower, escaped_high_wrong_not_higher, no_target_doc_consistently_worse)  (evidence on SIMULATION data, not an approval)
[exit 1]
```

The gate output above is an excerpt (the rows that failed and the verdict). Now three plus three:

```
$ python3 -B tools/synth.py runs --root . --scenario good_fix
wrote 6 runs under runs/good_fix (concurrency 1)
$ python3 -B tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \
  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
scored baseline_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored baseline_r2: accuracy 0.9767 on v1.1 (67da4ac7)
scored baseline_r3: accuracy 0.9733 on v1.1 (67da4ac7)
scored candidate_r1: accuracy 0.9700 on v1.1 (67da4ac7)
scored candidate_r2: accuracy 0.9833 on v1.1 (67da4ac7)
scored candidate_r3: accuracy 0.9633 on v1.1 (67da4ac7)
$ python3 -B tools/abgate.py gate --runs runs/good_fix --target vendorName
ground truth v1.1 (67da4ac7); baseline x3, candidate x3; noise tolerance ON (baseline spread)
...
VERDICT: PASS  (evidence on SIMULATION data, not an approval)
```

Say: "1 plus 1 is a screen: it can tell you a candidate is hopeless, and it can also fail a good fix by chance. The decision comes from 3 plus 3 after the candidate has been audited, and in production the decision is still a human review."

## Moment 8: is the demo the real rules? (30 seconds)

`check_parity.py` loads the real modules read-only (no network, nothing written) and compares vocabulary, the seven operations, record validation, status rules, the pin check, comparability, canonical comparison and variance. It prints the differences it knows about (14 lines under `KNOWN DIFFERENCES`; excerpt):

```
$ python3 -B tools/check_parity.py
PARITY of the demo with the REAL code (SIMULATION data only; real modules loaded read-only, no network)
  section 1 vocabulary: 8 checks, 8 agree, 0 differ
  section 2 ops: 20 checks, 20 agree, 0 differ
  section 3 records: 30 checks, 30 agree, 0 differ
  section 4 status rules: 29 checks, 29 agree, 0 differ
  section 5 pin check: 45 checks, 45 agree, 0 differ
  section 6 comparability: 16 checks, 16 agree, 0 differ
  section 7 canonical compare: 29 checks, 29 agree, 0 differ
  section 8 variance: 10 checks, 10 agree, 0 differ
...
RESULT: all 187 checks agree
```

If the real repository or `pydantic` is missing, the tool prints SKIPPED and exits 3, and the related test is skipped. [[Appendix H: Demo Repo Location and Mapping to Production]] maps each part and lists the differences.

## The three-command version (core path, 3 minutes)

If you have three minutes, prepare the world before the talk (a few seconds; `D` is set as in Setup):

```
python3 -B tools/synth.py data --root .
python3 -B tools/synth.py runs --root . --scenario bu_only_trap
python3 -B tools/synth.py runs --root . --scenario contract_drift
python3 -B tools/ledger.py decide --ticket TKT-2 --key title_typo --choice "fix the title on every row"
python3 -B tools/ledger.py new --dataset-dir $D --from v1.0 --to v1.1
python3 -B tools/ledger.py add-change --dataset-dir $D --version v1.1 --ticket TKT-2 --trigger gt_error \
  --decision-key title_typo --field docTitle --op replace_exact --from-value INVOCE --to-value INVOICE \
  --expect-changed 60 --confirmation-kind owner_rule --confirmation-ref owner-rule --reason "typo on every row"
python3 -B tools/ledger.py apply  --dataset-dir $D --version v1.1
python3 -B tools/ledger.py freeze --dataset-dir $D --version v1.1 --approved-by reviewer
python3 -B tools/abgate.py score --runs runs/bu_only_trap --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
python3 -B tools/abgate.py score --runs runs/contract_drift --gt $D/versions/v1.1 --bu-gt $D/bu_reported_cases/20261123
```

Then run these three:

```
python3 -B tools/abgate.py gate --runs runs/bu_only_trap  --target vendorName
python3 -B tools/abgate.py gate --runs runs/contract_drift --target vendorName
python3 -B tools/pin.py check --dataset-dir $D --pin invoice_demo:v1.0
```

| Command | One sentence | Exit |
|---|---|---|
| `gate ... bu_only_trap` | "The aggregate passed; two documents and an older BU case did not, and the gate names them." | 1 |
| `gate ... contract_drift` | "Same ground truth, different execution contract: not comparable." | 2 |
| `pin.py check ... v1.0` | "A newer frozen version exists; an older pin needs the user's decision." | 1 |

## How to run it live in 10 minutes

The times are guidance for the presenter, not a measurement.

| Minutes | What | Command (from the scratch copy) |
|---|---|---|
| 0:00 | Setup done before the talk | `unittest`, `capture_expected.py --check`, `synth.py data`, `synth.py runs --scenario aa_noise` |
| 0:00 | Moment 1: the same predictions, two scores | `abgate.py score` (v1.0), the ledger chain, `abgate.py score` (v1.1), `ledger.py log` |
| 2:00 | Moment 2: the ledger says no | `add-change` on a frozen version, `new` (second child), `decide --decided-by agent`, hand edit and `verify` |
| 3:30 | Moment 3: seven operations | `add-change` with `add_column`, `fill_from_file`, `replace_from_file`, `drop_column`, `keep_documents`; `log` |
| 4:30 | Moment 4: the pin check | `pin.py check` three times |
| 5:15 | Moment 5: three verdicts | `gate` on `contract_drift`, mixed ground truth, `--no-contract` runs |
| 6:45 | Moment 6: the gate names the documents | `gate` on `bu_only_trap`, `good_fix`, `good_fix --strict` |
| 8:30 | Moment 7: stability and staged repeats | `variance.py`, `gate` with one repeat per arm |
| 9:15 | Moment 8: parity with the real code | `check_parity.py` |
| 9:45 | Wrap-up: what the demo does not model | none |

If you run late, drop Moments 3 and 8 and keep the three-command version.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| `ERROR: ...` and exit code 1 | That is the lesson: a rule refused the change | Run `echo $?`, read the message, name the rule |
| `NOT COMPARABLE` (exit 2) when you did not expect it | Older run folders left from another command (other concurrency, no contract or other ground truth) | `rm -rf runs/<scenario>`, generate and score again |
| `UNAVAILABLE` (exit 3) | The runs have no execution contract (you ran `--no-contract` earlier) | Regenerate the scenario without that option |
| `ERROR: run `synth.py data` first`, exit code 2 | `synth.py data` was not run in this folder | Run it in the folder you are in |
| `ERROR: baseline_rN has no score.json (run `score` first)`, exit code 2 | A run folder was not scored, or older repeats of another command are left in it | Run `abgate.py score` for the folder, or `rm -rf runs/<scenario>` and regenerate |
| `ERROR: version already exists: <version>` or `already has child` (exit 1) | You ran the ledger chain twice | Start from a fresh scratch copy |
| Accuracy differs from the page | You did not use the commands in this order, or you changed `gates.json` or a seed | Compare with `EXPECTED_OUTPUT.md`; do not regenerate on stage |
| `EXPECTED_OUTPUT.md is out of date` (exit 1) | A tool was edited, or another Python minor version | Show `EXPECTED_OUTPUT.md` as the reference |
| `check_parity.py` prints SKIPPED | The real repository or `pydantic` is not next to the demo | Say so; the 128 tests do not depend on it, one test is skipped |

## What the demo does not model

| Real procedure | In the demo |
|---|---|
| Public-field allow-list of the real ledger | Only `currency` and `docTitle` may carry values |
| Created, frozen and decision dates in the ledger | None (output must be byte-stable) |
| Input documents and the tracking manifest with input hashes; `verify` of input files | A one-line manifest and no inputs |
| Decisions read from ticket case files | `cases/<ticket>.json` written by `decide`; `--decided-by` is a label, not proof |
| The pin check runs inside the ticket tool | A plain `pin.py check` with its own wording |
| The deployed service comparator has a normalised tier | Exact and canonical only (as in the experiment scorer) |
| Evaluation aggregates (presence, coverage, intervals) | Eight own metrics |
| A recorded human review decides, with the same evidence | A scripted gate: worst baseline, spread tolerance, BU pack, p95 limit (demo choices) |
| Real errors cluster by document and layout | Cell errors are independent random draws, so real noise is lumpier |
| Staged repeats are a procedure with an audit between stages | Nothing enforces the stages |
| MLflow runs and tags | Folders with `run.json` and `predictions.csv` |

The simulation is also not a statistical test: the gates are guardrails, not proof. Do not replace the invented data with real documents or paste real output here.

## Key takeaways

1. A wrong label moved the score by 20 points while the pipeline stood still; the ledger turns a ground-truth change into a record with a decision, a count and a hash.
2. Refusals are the feature: no decision, no change; no hand edits; no value for a customer-data field; no freeze on a probe alone.
3. Different item means `NOT_COMPARABLE` (exit 2); a missing item means `UNAVAILABLE` (exit 3); neither is ever "same".
4. A gate that names documents catches what an aggregate hides, and it must know the noise: one repeat per arm is a screen, three plus three is the decision.
5. All of this is evidence on invented data. It is not an approval; the real call is a recorded human review.

---

Related: [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[8. Case Studies: Numbers That Lied]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Numbers That Lied]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
