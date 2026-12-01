# Release Gate Demo

A small, dependency-free toolkit (Python 3 standard library only, no network, no cloud, tested on Python 3.12) that makes one idea runnable:

> A config push is an upsert with no safety rails. The safety comes from the procedure around it: a source you can name, a gate before the push, a read-back after it, and an honest idea of the way back.

Everything here is **synthetic**. **SIMULATION: every store, commit, ticket letter and number is invented.** The demo shows how the checks and the failures *behave*; it says nothing about any real environment, and it contains no real table, account, host, ticket or document.

## What is real and what is a demo choice

| Piece | Status |
|---|---|
| `promote_check.py` | Mirrors the real `uat_promote_check.py` and its library as read: commits only on the target (`source..target`), promoted commits (`target..source`), the verdict order BLOCKED, NOTHING, REVIEW, SAFE, exit 0 for SAFE and REVIEW and 1 for the others, a description cut to 4000 characters that lists at most 40 promoted commits. `check_parity.py` compares it with the real library (see below). |
| `push.py` | Mirrors what `init_dynamodb.py` and `init_feature_config.py` do and do not do (whole-item put, `--profile-id`, exact-folder `--filter`, `--dry-run`, constant version `1.0`, no backup, no read-back, no branch check, no delete, no environment argument). The `--login` option stands for the exported SSO login and is a demo device. |
| `snapshot.py` | Mirrors `config_snapshot.py`: backup keeps items whose JSON contains the filter, diff compares by key and never prints values, exit 1 on any difference. Demo additions: repeatable `--filter`, no timestamp, a manifest. |
| `parity.py` | Mirrors the ideas of `check_dynamodb.py` (item checks, `--compare-local`) and `compare_deployed_config.py` (environment against a git ref; the working tree when no ref is given). Simplified. |
| `gate.py` | Implements the release agent's G6 rule as written: `d_PU <= d_AA + max(1 pp, 2 cells)`, no confirmed field correct to wrong, flips within `ceil(d_AA x stable cells)`. The unit of `d` (a fraction of compared cells) and the meaning of "stable cells" are readings, labelled as such. The kit scripts behind the rule were not read. |
| `safe_push.py`, `rollback.py`, `faults.py` | **Demo choices.** They implement the procedure of page 6 and the hypothesis of page 7. The real restore script was not read. |
| Stores, jobs, repository | Invented. The simulated "service job" is a few rules (both feature configs present, strict types, code supports the setting). |

## What is in this repo

```
release_gate_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 46 commands in 38 moments (with exit codes)
  tools/
    common.py               exit codes, canonical JSON, item_key, diff_items (mirrors the real helpers)
    store.py                fake environment store: upsert-only, no delete method, constant version stamp
    gitsim.py               tiny git simulation: branches as commit lists, rebased copies, merges, trees
    seed.py                 the synthetic world (tickets TKT-Z, A, B, C), the promotion histories
    promote_check.py        the promotion check (SAFE, REVIEW, BLOCKED, NOTHING)
    push.py                 init-script-like push, no safety rails
    job.py                  simulated real job (strict) and a lenient local run; simulated code deploy
    snapshot.py             backup and diff
    safe_push.py            the safe wrapper: 9 steps, dry run by default
    parity.py               envs / git / check
    rollback.py             restore a backup; leftovers and stale items
    gate.py                 the post-deployment regression gate
    faults.py               seven fault injections, naive versus guarded
    run_demo.py             the single entry, plus the walkthrough
    check_parity.py         optional: demo verdicts against the REAL uat_promote.assess
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        unittest, 106 tests, deterministic
  work/                     created at run time (git-ignored): repo.json, stores/, evidence/
```

Run the tests: `python3 -B -m unittest discover -s tests`. Everything below runs from this folder. Output is deterministic (no timestamps, no random numbers, no absolute paths). State lives in `work/` (override with `--work <folder>` or `DEMO_WORK`); `reset` rebuilds it.

Exit codes: `0` ok / PASS / SAFE / verified, `1` refused / FAIL / BLOCKED / differences, `2` bad usage or unknown name, `3` undecided (or `check_parity.py` skipped). `walkthrough` exits 1 if a step returns an unexpected code.

## Run it (about 10 minutes)

**The whole story first** (promotion, code before config, one ticket at a time to uat, parity, promotion to prod, pushes, the gate, a rollback):

```
python3 -B tools/run_demo.py walkthrough
```

**1. The promotion check, four verdicts and why BLOCKED happens.**

```
python3 -B tools/run_demo.py scenarios
python3 -B tools/run_demo.py promote --scenario safe                  # SAFE, exit 0
python3 -B tools/run_demo.py promote --scenario review                # REVIEW, exit 0
python3 -B tools/run_demo.py promote --scenario nothing               # NOTHING, exit 1
python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy  # BLOCKED: same content, different hash
python3 -B tools/run_demo.py promote --scenario merged_no_ff          # BLOCKED by a merge commit
python3 -B tools/run_demo.py promote --scenario after_back_merge      # NOTHING after the back-merge
```

**2. The unguarded push: success printed, job fails.**

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1 --dry-run
python3 -B tools/run_demo.py push features --login uat --dry-run      # no --filter: all folders
python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1
python3 -B tools/run_demo.py parity check --env uat --profile-id form_c.profile_v1 --compare-local   # PASSED
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter 'c1#form_c'   # FAIL, exit 1
```

**3. Backup, dry run, read-back (the safe wrapper).**

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter 'c1#form_c'             # dry run
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter 'c1#form_c' --confirm  # push
```

Refusals to try: leave out `--filter` (step 3), use `--login prod` (step 1), push `TKT-C` before `python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2` (step 4), or check out `develop` again (step 2).

**4. The seven faults.**

```
python3 -B tools/run_demo.py faults list
python3 -B tools/run_demo.py faults missing_feature_config
python3 -B tools/run_demo.py faults wrong_value_type
python3 -B tools/run_demo.py faults wrong_branch
python3 -B tools/run_demo.py faults stale_backup
python3 -B tools/run_demo.py faults filter_omitted
python3 -B tools/run_demo.py faults pushed_before_code
python3 -B tools/run_demo.py faults leftovers_after_restore
```

**5. Rollback and its honest limit.** The last fault shows a restore that only puts items: a new form's items stay. This is the HYPOTHESIS of page 7; the real restore script was not read, so ask DevOps how it treats items that are not in the backup.

```
python3 -B tools/run_demo.py faults leftovers_after_restore
python3 -B tools/run_demo.py rollback --help
```

**6. The regression gate.**

```
python3 -B tools/run_demo.py gate list
python3 -B tools/run_demo.py gate run --scenario pass              # PASS: two clauses on the boundary
python3 -B tools/run_demo.py gate run --scenario confirmed_flip    # FAIL on clause 2 although the aggregate is calm
python3 -B tools/run_demo.py gate run --scenario lenient_noise     # a noisy band lets 20 flips pass
python3 -B tools/run_demo.py gate run --scenario two_repeats       # undecided, exit 3
python3 -B tools/run_demo.py gate worked-example                   # page 5 example from counts: 400 cells, d_AA 6, d_PU 9, 390 stable, flip limit 6
```

**7. Drift.**

```
python3 -B tools/run_demo.py parity envs dev uat
python3 -B tools/run_demo.py parity git --env prod --ref main      # the hand edit git does not know
```

## Optional: parity with the real promotion check

```
python3 -B tools/check_parity.py
```

Builds each promotion history as a real git repository in a temporary folder, loads the real `ocr_eval_projects/uat_promote.py` directly from its file (the package is not imported), runs its `assess(..., fetch=False)` (no network) and compares verdict, commits only on the target, promoted commits and other-ticket commits. If the real file or git is not found it prints SKIPPED and exits 3. It is not part of `EXPECTED_OUTPUT.md` because it needs the real repository next to the demo. It compares verdict logic only, not advice text or the content-difference line.

## Limits (read these before quoting the demo)

- The demo is a model of the procedure, not of DynamoDB: no conditional writes, no throttling, no eventual consistency, no table scan cost, no cache in a running service. Page 3 says it is unknown how long a worker keeps a profile; the demo's job reads the store directly.
- One writer at a time is the norm; the second-writer cases (`stale_backup`, step 8 of the wrapper) are staged by hand.
- The safe wrapper cannot detect a second writer that changes an item it is about to overwrite anyway (the read-back diff shows it as "your" change).
- `rollback.py` is a model of a put-only restore. A real restore may behave differently; time to roll back is unknown and the demo does not measure it.
- `gate.py` covers only the arithmetic of the rule. Dataset pinning, repeats with distinct job ids, the baseline before the code deploy and the user's verdict are procedure, not code here.
- The branch rule per environment (`dev` from `develop`, `uat` from `uat`, `prod` from `main`) is a demo choice that follows page 4; in a real release production config is pushed from one pinned commit.
- Ticket tags use letters (`TKT-A`). The real check looks for keys with digits; `check_parity.py` maps letters to digits.
