# 9. Live Demo: The Release Gate Demo Repo

Navigation: Previous: [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (2 minutes in the core path, see "The three-command version").
**Say this:** "Everything on the slides is one folder of Python scripts and three invented environments. I will promote a change, push it with the plain script and watch the job fail, push it again with a wrapper that refuses to start until the checks pass, roll it back and see what the rollback leaves behind, and finish with the regression gate. Nothing here is real data and every number is invented. The lesson is in the shape of each result and in the exit code, not in the numbers."

> Before presenting: everything in the demo is synthetic. **SIMULATION: every store, commit, ticket letter and number is invented.** Every command and every block of output on this page was run for this page on 2026-11-27 with Python 3.12.4, from the demo folder, and `python3 -B tools/capture_expected.py --check` printed PASS, so the shipped `EXPECTED_OUTPUT.md` equals what the commands print. The 106 tests passed (`Ran 106 tests ... OK`). Where this page trims an output, it says so with a "[... trimmed ...]" line; no number is changed. The ticket letters (`TKT-A` and so on) are invented and are not the case letters of page 8. Layout and mapping to the production tools are in [[Appendix H: Demo Repo Location and Mapping to Production]].

Three kinds of statement are marked in the demo, as in the rest of this series:
- **Repository rule or behaviour**: copied from a script or an agent file that we read (the promotion check, the push scripts, the backup and diff script, the gate rule of the release agent).
- **Series guidance**: the procedure of page 6 and the rollback hypothesis of page 7.
- **Demo choice**: the safe wrapper, the restore tool, the fault injections, the job rules and every number. They are labelled "SIMULATION" or "DEMO CHOICE" in the tool output itself.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no cloud login, no packages). It has three fake environments (`dev`, `uat`, `prod`) held as JSON files, a tiny git simulation with three branches, and the tools that make the idea of [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] runnable. Everything is deterministic: no timestamps, no random numbers, commit ids derived from the commit content.

| Tool | Job | Page of this series |
|---|---|---|
| `tools/store.py` | A fake environment: whole-item put (upsert), constant version text, no delete method | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/gitsim.py` | Branches `develop`, `uat`, `main` as commit lists; rebased copies, merges, a checkout with uncommitted edits | [[4. The Three Environments and the Promotion Path]] |
| `tools/seed.py` | The invented world: tickets A, B, C, Z, the seven promotion histories, two hand edits | this page |
| `tools/promote_check.py` | The promotion check: SAFE, REVIEW, BLOCKED, NOTHING | [[4. The Three Environments and the Promotion Path]] |
| `tools/push.py` | Init-script-like push: `--profile-id`, `--filter`, `--dry-run`, no safety rails | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/snapshot.py` | Backup and diff of the affected items | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/safe_push.py` | The safe wrapper: nine steps, dry run by default (a demo choice) | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| `tools/job.py` | A simulated strict service job, a lenient local run, a simulated code deploy | [[3. The Config Layers and What Each One Needs]] |
| `tools/parity.py` | Drift audit: environment against environment, against git, one profile check | [[4. The Three Environments and the Promotion Path]] |
| `tools/rollback.py` | Restore a backup; report leftovers and stale items (a demo choice) | [[7. Rollback and Its Honest Limits]] |
| `tools/gate.py` | The post-deployment regression gate with the variance threshold | [[5. The Release Workflow: Gates from Scope to Close]] |
| `tools/faults.py` | Seven fault injections, each shown naive versus guarded | [[8. Case Studies: Surprises We Met on the Way to Production]] |
| `tools/run_demo.py` | The single entry point, plus the `walkthrough` | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]]. Hands-on exercises are in [[Appendix F: Demo Repo Exercise]].

## The layout

```
release_gate_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of 46 commands in 38 moments (plus the 20 steps of the walkthrough), with exit codes
  tools/
    run_demo.py             entry: reset | state | scenarios | promote | git | push | safe-push | snapshot | parity | rollback | job | gate | faults | walkthrough
    common.py  store.py  gitsim.py  seed.py  promote_check.py  push.py  snapshot.py
    safe_push.py  job.py  parity.py  rollback.py  gate.py  faults.py
    check_parity.py         optional: demo verdicts against the REAL uat_promote.assess
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        106 unittest tests
  work/                     created at run time (git-ignored): repo.json, stores/, evidence/
```

```mermaid
flowchart LR
  D[develop: TKT-Z, A, B, C] --> P1{promote_check}
  P1 -->|SAFE: fast-forward| U[uat: TKT-Z, A]
  U --> P2{promote_check}
  P2 -->|SAFE| M[main: TKT-Z]
  U --> SP1[safe_push uat]
  M --> SP2[safe_push prod]
  SP1 --> ST[(stores: dev, uat, prod)]
  SP2 --> ST
  ST --> J[job run]
  ST --> PAR[parity audit]
  ST --> G[gate]
  ST --> RB[rollback]
```

The world after `reset` (SIMULATION): `main` holds TKT-Z only, `uat` holds TKT-Z and TKT-A, `develop` holds TKT-Z, A, B and C. Each environment store follows its own branch. `dev` supports a new code feature (`validator_hints_v2`) that `uat` and `prod` do not run yet. TKT-B adds a new form (`form_c`: one profile item and two feature-config items). TKT-C changes the hints of `form_b` and needs the new code feature. `dev` and `prod` each carry one hand edit that git does not know.

## Setup (1 minute)

Open a wide terminal (150 columns or more; 14 lines of `EXPECTED_OUTPUT.md` are longer than 150 characters, for example the advice sentence of a BLOCKED verdict, and wrap anyway). From the `release_gate_demo/` folder, before the audience arrives:

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 106 tests ... OK`, then `PASS` (exit code 0 for both). `-B` stops Python from writing `__pycache__` folders into the demo. Do not edit the demo folder. State lives in `work/` (git-ignored; override with `--work <folder>` or the environment variable `DEMO_WORK`); `python3 -B tools/run_demo.py reset` rebuilds it.

## Moment 1: the whole story in one command (optional, 2 minutes)

```
$ python3 -B tools/run_demo.py walkthrough
WALKTHROUGH (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)

--- 1. Start from a known synthetic world
$ python3 tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
[exit 0] Three environments; prod is behind uat, uat is behind develop.

--- 2. Promotion check develop -> uat
$ python3 tools/run_demo.py promote --tickets TKT-B,TKT-C
develop f3c00ae  ->  uat b0dbc31
commits only on uat: 0 (must be 0)
commits promoted: 2
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
content difference: 4 file(s) changed
VERDICT: SAFE - uat is an ancestor of develop: choose Rebase and fast-forward, no commit is rewritten and no merge commit is added.
[exit 0] SAFE: uat is an ancestor of develop; both commits belong to the listed tickets.

[... trimmed: steps 3 to 17 (complete the promotion, code before config, one ticket at a time to uat, parity, promotion to main, pushes to prod, the gate) ...]

--- 18. Rollback of TKT-B: dry run
$ python3 tools/run_demo.py rollback --login prod --backup evidence/TKT-B/config_before_prod --post evidence/TKT-B/config_after_prod
RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_prod login=prod
  backup holds 0 item(s): 0 would change, 0 already equal
  stale check against the read-back folder: 0 item(s) changed since the push
  leftovers (match the filter, not in the backup; created by the push or by someone else): 3
    leftover: form_c.profile_v1
    leftover: c1#form_c|*#extraction
    leftover: c1#form_c|*#validation
RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves.
[exit 1] Exit 1: the backup is empty; the new form's three items are leftovers.

[... trimmed: step 19 (restore without the manual delete: RESTORED WITH LEFTOVERS) ...]

--- 20. Rollback of TKT-B: manual delete step
$ python3 tools/run_demo.py rollback --login prod --backup evidence/TKT-B/config_before_prod --post evidence/TKT-B/config_after_prod --confirm --delete-leftovers
RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_prod login=prod
  backup holds 0 item(s): 0 would change, 0 already equal
  stale check against the read-back folder: 0 item(s) changed since the push
  leftovers (match the filter, not in the backup; created by the push or by someone else): 3
    leftover: form_c.profile_v1
    leftover: c1#form_c|*#extraction
    leftover: c1#form_c|*#validation
  manual step: removed 3 leftover item(s) with the raw cloud CLI (stand-in)
RESULT: RESTORED CLEAN: every backed-up item equals the backup and no leftover remains (read-back). Re-run the same documents before calling it done.
[exit 0] Clean read-back; this step is not in the init scripts.

WALKTHROUGH COMPLETE
```

Exit code 0. (The walkthrough runs the 20 steps in order; it exits 1 if any step returns a code other than the one it expects.)

Read the story it tells: a promotion is checked before it is completed; code reaches the environment before the config that needs it; each ticket is pushed on its own, with a backup and a read-back; the gate reads production after the push; and a rollback of a new form is not finished until somebody deletes what the push created. The next moments take the same story apart one piece at a time.

**Say:** "Twenty steps, one exit code each. The last three are the ones people forget: a dry run that already reports leftovers, a restore that leaves three items behind, and the manual step that no init script performs."

## Moment 2: the promotion check, four verdicts and why BLOCKED happens

```
$ python3 -B tools/run_demo.py scenarios
Promotion histories (SIMULATION); run: promote --scenario NAME
  safe                   uat is an ancestor of develop; both new commits belong to the expected tickets.
  review                 Fast-forward is possible, but one commit of an unlisted ticket (TKT-E) comes along.
  nothing                uat already holds everything on develop.
  blocked_rebased_copy   uat holds a rebased COPY of TKT-A (same subject and content, new hash): to the check it is a commit only on uat.
  blocked_uat_only       uat holds a commit that exists nowhere else (work of another team).
  merged_no_ff           develop was merged into uat WITH a merge commit: uat now has a commit develop lacks.
  after_back_merge       the same history after uat was merged back into develop: the heads are equal.
```

Exit code 0. Now the case people do not believe until they see it: the content on the two branches is almost the same, and the check still says BLOCKED.

```
$ python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy
scenario blocked_rebased_copy: uat holds a rebased COPY of TKT-A (same subject and content, new hash): to the check it is a commit only on uat.
develop f3c00ae  ->  uat 834bfd4
commits only on uat: 1 (must be 0)
commits promoted: 3
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
  b0dbc31 TKT-A: tune hints of form_a
  [only on uat] 834bfd4 TKT-A: tune hints of form_a
content difference: 4 file(s) changed
VERDICT: BLOCKED - uat has 1 commit(s) that develop lacks. Rebase and fast-forward would rewrite them or diverge again: review the diff with the owner or use Merge (no fast-forward).
```

Exit code 1. `TKT-A` appears twice: once as the original on `develop` (hash `b0dbc31`, listed as "promoted") and once as a copy on `uat` (hash `834bfd4`, listed as "only on uat"). The check compares commit hashes, not subjects or content (`source..target` against `target..source`), so a copy made by a rebase or a squash looks like new work on `uat`. That is the reason page 4 says to promote with a fast-forward only when the verdict is SAFE.

The other histories, each run for this page (the full output of each is in `EXPECTED_OUTPUT.md`):

| Command | What it shows | Verdict | Exit code |
|---|---|---|---|
| `promote --scenario safe` | `uat` is an ancestor of `develop`; two promoted commits, both from listed tickets | SAFE | 0 |
| `promote --scenario review` | A fast-forward is possible, but one commit of an unlisted ticket (`TKT-E`) comes along; marked `[other ticket]` | REVIEW | 0 |
| `promote --scenario nothing` | `uat` already holds `develop` | NOTHING | 1 |
| `promote --scenario blocked_uat_only` | A commit that exists nowhere else (work of another team) | BLOCKED | 1 |
| `promote --scenario merged_no_ff` | `develop` was merged into `uat` with a merge commit; 0 promoted, 1 only on `uat` | BLOCKED | 1 |
| `promote --scenario after_back_merge` | The same history after `uat` was merged back into `develop`; heads equal | NOTHING | 1 |

Exit code 1 for NOTHING looks wrong until you remember what the exit code means: "do not create a pull request". The real script behaves the same (page 4). The order of the tests is the real order: BLOCKED, then NOTHING, then REVIEW, then SAFE. The last row is the way out of BLOCKED after a merge commit: the back-merge makes the heads equal.

**Say:** "BLOCKED does not say the content differs. It says a commit exists on the target that the source does not have. A rebase or a squash produces exactly that, with a new hash."

## Moment 3: the unguarded push, success printed, job fails

First the dry run of the profile push. It prints what it would put and nothing else: no comparison with the live item, no branch, no environment check.

```
$ python3 -B tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
$ python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1 --dry-run
Source      : working tree of the checkout
Login       : uat (SIMULATION: stands for the exported login; the real script prints only a table name)
Profile ID  : form_c.profile_v1

Resolved 1 config item(s) to upload:
  bundled_profile/form_c.profile_v1

[dry-run] PUT  config_type='bundled_profile'  config_key='form_c.profile_v1'
          profile_id='form_c.profile_v1' enabled=True version='1.0'
          payload (51 chars): {"dpi": 300, "hints": "hint set 1", "max_pages": 4}

Done.

Reminder: this script only pushes the BUNDLED PROFILE. Feature configs live in a SEPARATE table
and are pushed by a SEPARATE script.
```

Both commands exit 0. Note the checkout: it is `develop`, and the target login is `uat`. Nothing complains. Then the feature-config script with no `--filter`:

```
$ python3 -B tools/run_demo.py push features --login uat --dry-run
Source      : working tree of the checkout
Login       : uat (SIMULATION: stands for the exported login)

Found 8 feature config(s) to upload:
  pk='c1#form_a'                     sk='*#extraction'
  pk='c1#form_a'                     sk='*#validation'
  pk='c1#form_b'                     sk='*#extraction'
  pk='c1#form_b'                     sk='*#validation'
  pk='c1#form_c'                     sk='*#extraction'
  pk='c1#form_c'                     sk='*#validation'
  pk='c2#form_x'                     sk='*#extraction'
  pk='c2#form_x'                     sk='*#validation'

[... trimmed: the eight "[dry-run] PUT" blocks, one per item, each with a short config preview ...]

Done - 8 item(s) processed.
```

Exit code 0. Eight items for a change that touched one form. Now the real push of the profile only, with a backup before, a backup after and a diff:

```
$ python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label before
profile_table: 0 items matching filter -> evidence/TKT-B/config_before_uat/profile_table.json
feature_table: 0 items matching filter -> evidence/TKT-B/config_before_uat/feature_table.json
$ python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1
Source      : working tree of the checkout
Login       : uat (SIMULATION: stands for the exported login; the real script prints only a table name)
Profile ID  : form_c.profile_v1

Resolved 1 config item(s) to upload:
  bundled_profile/form_c.profile_v1

Uploaded bundled_profile/form_c.profile_v1
Done.

Reminder: this script only pushes the BUNDLED PROFILE. Feature configs live in a SEPARATE table
and are pushed by a SEPARATE script.
$ python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label after
profile_table: 1 items matching filter -> evidence/TKT-B/config_after_uat/profile_table.json
feature_table: 0 items matching filter -> evidence/TKT-B/config_after_uat/feature_table.json
$ python3 -B tools/run_demo.py snapshot diff evidence/TKT-B/config_before_uat evidence/TKT-B/config_after_uat
profiles:
  only_left: []
  only_right: ['form_c.profile_v1']
  changed: []
features:
  only_left: []
  only_right: []
  changed: []
```

The backup and the push exit 0; the diff exits 1, which only means "there are differences", and here that is what we expect. Read the first backup: 0 items in each table, because the form is new. The checks that look at the profile now pass, and the real job fails:

```
$ python3 -B tools/run_demo.py parity check --env uat --profile-id form_c.profile_v1 --compare-local
CHECK PROFILE on uat (SIMULATION of check_dynamodb.py)
  OK bundled_profile/form_c.profile_v1 - 59 chars, 3 keys
    OK matches local file
PASSED - item valid. (This covers the profile item only: not the feature configs, not a real job.)
$ python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
service job on uat (c1#form_c): FAIL
  - feature config missing: c1#form_c|*#extraction
  - feature config missing: c1#form_c|*#validation
```

The first command exits 0 and the second exits 1. This is Case AJ of page 8, on invented data: the profile read-back is perfect, the script printed "Uploaded", and the form is unusable.

**Say:** "Four green lines and one red line. The green lines checked the profile. The red line is the only one that ran what a user runs. Printed success is not evidence."

## Moment 4: the safe push wrapper, refusals first, then dry run, then confirm

The wrapper is a **demo choice**, not a script of the repository (page 6 describes the procedure; page 10 says to build such a wrapper after a month of doing it by hand). It runs nine steps; every check before step 7 refuses with exit 1 and writes nothing. Set up a clean `uat` checkout first:

```
$ python3 -B tools/run_demo.py reset
$ python3 -B tools/run_demo.py git ff uat develop
uat fast-forwarded to f3c00ae (develop)
$ python3 -B tools/run_demo.py git checkout uat
checked out uat (clean)
```

All three exit 0 (the output of `reset` is the same three lines as in moment 3 and is left out). Now three refusals:

```
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  FAIL  --filter missing: the real feature script would then push every folder
RESULT: REFUSED at step 3: --filter missing: the real feature script would then push every folder. Nothing was written.
$ python3 -B tools/run_demo.py safe-push --env uat --login prod --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                FAIL  login=prod env=uat
RESULT: REFUSED at step 1: the exported login is 'prod' but you named 'uat'. Nothing was written.
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-C
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
[4/9] code the config needs is live in the env     FAIL  needs=validator_hints_v2 env supports base
RESULT: REFUSED at step 4: the profile needs code 'validator_hints_v2' which uat does not run yet (deploy code first). Nothing was written.
```

Each of the three exits 1. A fourth refusal (step 2) happens when the checkout is not `uat` or has an uncommitted edit (the order of the steps matters: step 2 refuses before the scope is even looked at); it is the subject of the `wrong_branch` fault below. Now deploy the code that TKT-C needs (a simulated code deploy), and run the wrapper for TKT-B with no `--confirm`: a **dry run**.

```
$ python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
code deployed to uat: supports base, validator_hints_v2
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_c.profile_v1 folder=c1#form_c
[4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=3 changed=0 unchanged=0
        new       form_c.profile_v1
        new       c1#form_c|*#extraction
        new       c1#form_c|*#validation
RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves the diff above.
```

Both exit 0. The dry run compares each item with the live one and says new, changed or unchanged. That diff is what the person approves; "ask before a database write" has a concrete object. Then the same command with `--confirm`:

```
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_c.profile_v1 folder=c1#form_c
[4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=3 changed=0 unchanged=0
        new       form_c.profile_v1
        new       c1#form_c|*#extraction
        new       c1#form_c|*#validation
[6/9] backup of the affected items                 PASS  profiles=0 features=0 -> evidence/TKT-B/config_before_uat
[7/9] push (upsert of whole items)                 PASS  3 item(s) put
[8/9] read-back diff equals the dry-run diff       PASS  keys touched=3 expected=3
[9/9] one real job on the environment              PASS  job runs
RESULT: PUSHED AND VERIFIED for TKT-B. This is evidence for the owner's decision, not approval.
```

Exit code 0. Step 8 passes only if the keys touched by the push equal the keys of the dry run and each stored item equals the file of the checkout. Step 9 is the strict job that failed in moment 3.

**Say:** "Nine steps, and seven of them are ones we already say aloud. The wrapper only writes them down and refuses to go on. The last line is not approval; it is evidence for a person."

## Moment 5: the seven faults, naive against guarded

```
$ python3 -B tools/run_demo.py faults list
missing_feature_config
wrong_value_type
wrong_branch
stale_backup
filter_omitted
pushed_before_code
leftovers_after_restore
```

Exit code 0. Every fault is shown twice: what the plain scripts do ("NAIVE") and what the procedure does ("GUARDED"). `faults <name>` exits 0 when the fault reproduced and was caught as designed, 1 if not, 2 for an unknown name.

| Fault | What goes wrong | Caught by | Page 8 family |
|---|---|---|---|
| `missing_feature_config` | Only the profile is pushed; the profile check passes; the job fails | Scope rule (both tables) and the real job | Case AJ |
| `wrong_value_type` | A later commit writes a number as text; the lenient local run passes, the file and the store agree, the strict job fails | The real job (step 9); the backup restores the old item | Case AL (same family: passes on the easy path, fails on the real one) |
| `wrong_branch` | A feature branch is still checked out; the push goes to the shared environment | The clean-checkout check (step 2); afterwards the parity audit | Case AK |
| `stale_backup` | A restore without a read-back folder overwrites another writer's later change and says "RESTORED CLEAN" | Comparing live items with the read-back taken right after the push | none (page 7) |
| `filter_omitted` | Eight items are uploaded for a two-item change; a hand edit in production is replaced | The declared-scope rule (step 3) | none (page 6) |
| `pushed_before_code` | The profile needs code that production does not run | Step 4, "is the code the config needs live?" | none (page 3, code first) |
| `leftovers_after_restore` | A restore cannot remove what the push created | The leftovers report and a read-back | Case AJ is the same situation (page 7) |

Two of them in full (the others are in `EXPECTED_OUTPUT.md`). The first is the one from moment 3, now in one command:

```
$ python3 -B tools/run_demo.py faults missing_feature_config
=== FAULT missing_feature_config (SIMULATION) ===
TKT-B adds form_c: one profile and two feature configs. The push scripts are separate.
NAIVE   push profile only: the script printed 1 'Uploaded' line(s) and 'Done.'
NAIVE   check_dynamodb-style read-back (profile item vs file): exit 0 (PASSED)
NAIVE   real job: FAIL - feature config missing: c1#form_c|*#extraction
NAIVE   real job: FAIL - feature config missing: c1#form_c|*#validation
GUARDED safe_push with a profile and NO feature folder:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
          [1/9] login matches the environment                PASS  login=uat env=uat
          [2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
          [3/9] scope declared (profile and feature folder)  FAIL  --filter missing: the real feature script would then push every folder
          RESULT: REFUSED at step 3: --filter missing: the real feature script would then push every folder. Nothing was written.
[... trimmed: the GUARDED run with both profile and feature folder, nine PASS lines ...]
CAUGHT BY: the scope rule (both tables) and the real job, not by the profile read-back.
FAULT missing_feature_config: reproduced and caught as designed
```

Exit code 0. The second is the one that the checkout rule exists for:

```
$ python3 -B tools/run_demo.py faults wrong_branch
=== FAULT wrong_branch (SIMULATION) ===
A feature branch (TKT-E) is still checked out; the push goes to the shared UAT environment.
NAIVE   push from the feature checkout: 1 'Uploaded' line(s); no branch check exists
NAIVE   parity of uat against its own branch afterwards:
          GIT PARITY uat vs ref uat (tip b0dbc31) (SIMULATION)
          profiles: git has 3, uat has 3
          profiles:
            only in git: 0
            only in uat: 0
            differing: 1
              form_a.profile_v1  differing keys: ['hints']  hash 88d211a1 vs 850c29ee
          features: git has 6, uat has 6
          features:
            only in git: 0
            only in uat: 0
            differing: 0
          RESULT: DIFFERENCES FOUND
GUARDED safe_push from the same checkout:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-E
          [1/9] login matches the environment                PASS  login=uat env=uat
          [2/9] clean checkout of the target branch          FAIL  checkout=fix/tkt-e want=uat uncommitted=0
          RESULT: REFUSED at step 2: checkout is 'fix/tkt-e', the branch for uat is 'uat'. Nothing was written.
CAUGHT BY: the clean-checkout-of-the-target-branch check (step 2); afterwards, a parity audit against the branch.
FAULT wrong_branch: reproduced and caught as designed
```

Exit code 0. The naive push changed `hints` of `form_a` in the shared environment, and the only evidence is a parity audit that somebody has to run.

**Say:** "Seven faults, seven different catchers. No single check catches all seven: the profile read-back misses the first two, the checkout rule misses the third, a backup does not help with the fourth and seventh. That is why the procedure is a list."

## Moment 6: rollback, and what it leaves behind (a hypothesis)

The restore tool is a **demo choice** that follows the HYPOTHESIS of page 7: a restore that only puts back the backed-up items. We did not test the real restore script of the release kit, so ask DevOps how it treats items that are not in the backup. The kit's own script header (read by a reviewer, not tested) says items that did not exist at backup time are not deleted; treat as documented, not proven. The time to roll back is unknown. The fault:

```
$ python3 -B tools/run_demo.py faults leftovers_after_restore
=== FAULT leftovers_after_restore (SIMULATION) ===
TKT-B creates new items (a new form). Rolling back means restoring the backup taken before the push.
push: verified; the backup holds 0 item(s) of the new form (it did not exist)
RESTORE dry run:
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_uat login=uat
            backup holds 0 item(s): 0 would change, 0 already equal
            stale check against the read-back folder: 0 item(s) changed since the push
            leftovers (match the filter, not in the backup; created by the push or by someone else): 3
              leftover: form_c.profile_v1
              leftover: c1#form_c|*#extraction
              leftover: c1#form_c|*#validation
          RESULT: DRY RUN ONLY. Nothing was written. Add --confirm after the owner approves.
RESTORE --confirm:
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_uat login=uat
            backup holds 0 item(s): 0 would change, 0 already equal
            stale check against the read-back folder: 0 item(s) changed since the push
            leftovers (match the filter, not in the backup; created by the push or by someone else): 3
              leftover: form_c.profile_v1
              leftover: c1#form_c|*#extraction
              leftover: c1#form_c|*#validation
          RESULT: RESTORED WITH LEFTOVERS: 3 item(s) the backup cannot remove. The old state is NOT fully back.
job for the new form after the 'rollback': still runs (the new form is still live)
[... trimmed: the third restore, with --delete-leftovers (the manual step), which ends RESTORED CLEAN ...]
job for the new form after the manual delete: fails, as intended
CAUGHT BY: the leftovers report and a read-back. HYPOTHESIS of page 7: the real restore may behave the same; ask DevOps.
FAULT leftovers_after_restore: reproduced and caught as designed
```

Exit code 0. Three things to read. First, the backup of a new form is empty, so a restore has nothing to put back. Second, the "rollback" ran and the new form still serves jobs. Third, only a manual delete, which no init script performs (the demo stands in for a raw cloud command), brings the old state back, and only then does the job for the new form fail, as it should. The exit codes of the tool itself carry the lesson: `rollback` exits 1 on a dry run that finds leftovers, 1 after a restore with leftovers, and 0 only after a clean read-back (or a dry run with nothing to report).

**Say:** "I do not know whether our real restore behaves like this. The demo says it can, and the cost of asking is one question to DevOps. A rollback plan for a new form that does not name who deletes what is not a plan."

## Moment 7: the regression gate, scenarios and the worked example

The gate is the rule of the release agent's G6 (page 5), as written: PASS when `d_PU <= d_AA + max(1 percentage point, 2 cells)`, no BU-confirmed field goes from stable-correct to wrong, and the flips do not exceed `ceil(d_AA x number of stable cells)`. The unit of `d` (a fraction of compared cells) and the meaning of "stable cells" are our readings; the kit scripts behind the rule were not read. All values are invented.

```
$ python3 -B tools/run_demo.py gate list
pass               d_AA 6 cells, d_PU 9 cells, 6 flips: every clause holds, two of them on the boundary.
confirmed_flip     Aggregate numbers look calm, but one BU-confirmed field went from correct to wrong.
drift              Production reads 40 stable cells wrong that UAT reads right three times out of three.
lenient_noise      Noisy UAT repeats widen the band: 20 stable cells flip to wrong and the gate still passes.
no_repeats_signal  A difference only on documents without repeats: the gate cannot tell noise from a change.
two_repeats        Only two UAT repeats exist: the noise band cannot be measured.
```

Exit code 0. The calm case first, with two clauses on the boundary:

```
$ python3 -B tools/run_demo.py gate run --scenario pass
GATE scenario pass (SIMULATION: values are invented)
note: d_AA 6 cells, d_PU 9 cells, 6 flips: every clause holds, two of them on the boundary.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 1.50 % (6 of 400 cells, largest pairwise disagreement)
  d_PU = 2.25 % (mean of [9, 9, 9] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 2.50 %
  UAT cells: stable-correct 394, stable-wrong 0, unstable 6 (stable cells 394)
  flips stable-correct -> wrong: 6 (limit ceil(d_AA x 394) = 6); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  form_a gate: PASS
[... trimmed: the same block for form_b (200 cells, all clauses hold, form_b gate: PASS) ...]
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code 0. Then the case where the averages look calm and one field is not:

```
$ python3 -B tools/run_demo.py gate run --scenario confirmed_flip
GATE scenario confirmed_flip (SIMULATION: values are invented)
note: Aggregate numbers look calm, but one BU-confirmed field went from correct to wrong.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 1.50 % (6 of 400 cells, largest pairwise disagreement)
  d_PU = 0.75 % (mean of [1, 1, 7] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 2.50 %
  UAT cells: stable-correct 394, stable-wrong 0, unstable 6 (stable cells 394)
  flips stable-correct -> wrong: 1 (limit ceil(d_AA x 394) = 6); confirmed-field flips: 1
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: FAILS
    clause 3 flips <= ceil(d_AA x stable cells): holds
  RECHECK: send that document twice more to production before any rollback discussion (agent rule)
  form_a gate: FAIL
GATE RESULT: FAIL
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code 1. And the property of the rule that we flagged on page 5, the leniency of a noisy band: 20 stable cells flip to wrong and the gate still passes, because the noisy UAT repeats widened the allowance.

```
$ python3 -B tools/run_demo.py gate run --scenario lenient_noise
GATE scenario lenient_noise (SIMULATION: values are invented)
note: Noisy UAT repeats widen the band: 20 stable cells flip to wrong and the gate still passes.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 15.00 % (60 of 400 cells, largest pairwise disagreement)
  d_PU = 10.00 % (mean of [20, 20, 80] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 16.00 %
  UAT cells: stable-correct 340, stable-wrong 0, unstable 60 (stable cells 340)
  flips stable-correct -> wrong: 20 (limit ceil(d_AA x 340) = 51); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  form_a gate: PASS
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code 0. The other three scenarios, run for this page:

| Command | What it shows | Result | Exit code |
|---|---|---|---|
| `gate run --scenario drift` | 40 stable cells read wrong in production: `d_PU` 10.50 % against an allowance of 2.50 %, 40 flips against a limit of 6; clauses 1 and 3 fail | FAIL | 1 |
| `gate run --scenario no_repeats_signal` | Clauses hold; 12 of 160 cells on documents without repeats differ: "cannot tell run-to-run variation from a change (neither regression nor pass)" | PASS (with that line) | 0 |
| `gate run --scenario two_repeats` | Only two UAT repeats: "UNDECIDED: 2 UAT repeat(s): fewer than 3, the noise band cannot be measured" | UNDECIDED | 3 |

Finally the arithmetic of the page 5 example, from counts:

```
$ python3 -B tools/run_demo.py gate worked-example
WORKED EXAMPLE from counts (ILLUSTRATIVE inputs, as in the page 5 example)
  d_AA = 6/400 = 1.50 %
  d_PU = 9/400 = 2.25 %
  allowance = 1.50 + max(1.00, 0.50) = 2.50 %
  clause 1 (d_PU <= allowance): holds
  flip limit = ceil(d_AA x 390) = 6
  definitions: stable cells = cells that do not change between repeats; with d_AA = 6 cells, at most 9 cells can be unstable.
```

Exit code 0. This is the example of page 5: 400 cells, `d_AA` 6 cells, `d_PU` 9 cells, 390 stable cells, flip limit 6. Two honest remarks. The worked example uses 390 stable cells as the bound of the example (at most 9 cells can be unstable when `d_AA` is 6 cells), while the `pass` scenario counts 394 stable cells because its UAT repeats leave exactly 6 cells unstable; both give a flip limit of 6. And the gate prints PASS, FAIL or UNDECIDED only; the verdict words of the release agent (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED) are the user's to pick, and the gate only supplies evidence.

**Say:** "The rule is three clauses, and the second one is the one that matters to a BU: no confirmed field may turn wrong. The aggregate can look calm and the gate still fails. The third scenario is the uncomfortable one: when the UAT repeats are noisy, the band is wide and twenty flips pass."

## Moment 8: drift, two audits

Two read-only audits. The first compares two environments. It finds four kinds of drift: items only in `dev` (the new form's feature configs), a profile that differs (TKT-C is not in `uat`), a feature config that differs (the hand edit in `dev`) and different code support.

```
$ python3 -B tools/run_demo.py parity envs dev uat
PARITY dev vs uat (SIMULATION)
profiles:
  only in dev: 0
  only in uat: 0
  differing: 1
    form_b.profile_v1  differing keys: ['hints', 'needs_code']  hash f4ac4941 vs c9f48a8a
features:
  only in dev: 2
    c1#form_c|*#extraction
    c1#form_c|*#validation
  only in uat: 0
  differing: 1
    c1#form_b|*#extraction  differing keys: ['timeout_s']  hash cd846e1d vs fb44a20f
code features differ: dev=['base', 'validator_hints_v2'] uat=['base']
RESULT: DIFFERENCES FOUND
```

Exit code 1 (the same audit run on identical environments exits 0). The second compares one environment with its own branch. The hand edit in `prod` is not in git, so git cannot explain it:

```
$ python3 -B tools/run_demo.py parity git --env prod --ref main
GIT PARITY prod vs ref main (tip 0317f0e) (SIMULATION)
profiles: git has 3, prod has 3
profiles:
  only in git: 0
  only in prod: 0
  differing: 0
features: git has 6, prod has 6
features:
  only in git: 0
  only in prod: 0
  differing: 1
    c2#form_x|*#extraction  differing keys: ['timeout_s']  hash 4fd57440 vs cc03f7e0
RESULT: DIFFERENCES FOUND
```

Exit code 1. Without `--ref`, the audit compares with the working tree of the checkout, uncommitted edits included, as the real `compare_deployed_config.py` does (page 4). The values are never printed: a hash and the names of the differing keys are enough to start a conversation.

**Say:** "A hand edit is invisible to every check that starts from git. The only way to see it is to ask the environment. In the release agent's words, compare the release files with a backup of live production, not only with git."

## Moment 9: is the promotion check the real one? (optional)

The demo's `promote_check.py` is a re-implementation. To show that it agrees with the real library, `check_parity.py` builds each promotion history as a real git repository in a temporary folder, loads the real `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` from its file, runs its `assess(..., fetch=False)` (no network) and compares:

```
$ python3 -B tools/check_parity.py
PARITY of promote_check.py with the real uat_promote.assess (histories are SIMULATION; the real code ran on a temporary git repo, no network)
scenario               demo     real     target-only  promoted  other-ticket  match
safe                   SAFE     SAFE     0/0          2/2       0/0           yes
review                 REVIEW   REVIEW   0/0          3/3       1/1           yes
nothing                NOTHING  NOTHING  0/0          0/0       0/0           yes
blocked_rebased_copy   BLOCKED  BLOCKED  1/1          3/3       0/0           yes
blocked_uat_only       BLOCKED  BLOCKED  1/1          2/2       0/0           yes
merged_no_ff           BLOCKED  BLOCKED  1/1          0/0       0/0           yes
after_back_merge       NOTHING  NOTHING  0/0          0/0       0/0           yes
RESULT: all scenarios agree (count columns read demo/real)
```

Exit code 0. It exits 1 on a mismatch and 3 (SKIPPED) if the real file or git is not found, so it is not part of `EXPECTED_OUTPUT.md`. It compares verdict logic only: not the advice text, not the content-difference line. It does not touch any remote: the real `assess` is run with `fetch=False`.

## The three-command version (core path)

| # | Command | One sentence |
|---|---|---|
| 1 | `python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy` | "Same content, new hash: the promotion check says BLOCKED, and exit code 1 means do not open the pull request." |
| 2 | `python3 -B tools/run_demo.py faults missing_feature_config` | "The script says Uploaded, the profile check passes, the job fails: only a real job proves the push." |
| 3 | `python3 -B tools/run_demo.py faults leftovers_after_restore` | "A restore of the backup does not remove what the push created: name who deletes what." |

If a fourth command fits: `python3 -B tools/run_demo.py gate run --scenario confirmed_flip` ("calm average, one confirmed field turned wrong: FAIL").

## How to run it live in 10 minutes

| Minute | Moment | Command | Land this |
|---|---|---|---|
| 0:00 | Setup (before the audience arrives) | `python3 -B -m unittest discover -s tests` and `python3 -B tools/capture_expected.py --check` | It is real code with tests |
| 0:00 | 2. Promotion | `scenarios`, then `promote --scenario blocked_rebased_copy` | BLOCKED is about hashes, not content |
| 1:30 | 3. Unguarded push | `reset`, `push profile ... --dry-run`, `push features --login uat --dry-run`, `push profile ...`, `job run ...` | Success printed, job fails |
| 3:30 | 4. Safe wrapper | `git ff uat develop`, `git checkout uat`, `safe-push ... --login prod`, `safe-push` without `--confirm`, then with `--confirm` | Refusals, a dry run to approve, then evidence |
| 5:30 | 5. Faults | `faults list`, `faults wrong_branch`, `faults filter_omitted` | Seven faults, seven different catchers |
| 7:00 | 6. Rollback | `faults leftovers_after_restore` | The honest limit, as a hypothesis |
| 8:30 | 7. Gate | `gate run --scenario confirmed_flip`, `gate run --scenario lenient_noise` | A confirmed flip fails; a noisy band is lenient |
| 9:30 | 8. Drift | `parity git --env prod --ref main` | A hand edit that git does not know |
| 10:00 | Close | Ask: "Which of these seven faults could your last push have hit?" | The procedure is a list |

Tips for the stage:
- Run each command once before the audience arrives, so the terminal history holds them. Press the up arrow instead of typing.
- The `reset` between moments matters: it rebuilds the world. Moments 3 and 4 each start with `reset`. The `walkthrough` and every `faults` command also rebuild the `work/` folder, so run `reset` again after them before you continue a moment by hand.
- Say "simulation" each time a number appears, and say "exit code" each time you run something: the exit code is half of every answer here.
- Skip the per-item dry-run blocks of the no-filter push when short on time; the count (8 items for one form) carries the point.

## If something goes wrong on stage

| Symptom | Likely cause | What to do |
|---|---|---|
| The numbers or ids differ from this page | Someone edited a tool, or the Python minor version differs (the demo was tested on 3.12 only) | Run `python3 -B tools/capture_expected.py --check`; use `EXPECTED_OUTPUT.md` as the reference |
| `capture_expected.py --check` prints FAIL and exits 1 | The shipped `EXPECTED_OUTPUT.md` differs from what the commands print now | Do not regenerate on stage; show `EXPECTED_OUTPUT.md` |
| `ERROR: ...` and exit code 2 | An unknown scenario, fault or branch, or a missing evidence folder; the message lists the valid choices | Read the message; exit code 2 means "usage", never a verdict |
| `safe-push` refuses at step 2 although you did nothing wrong | The checkout is not `uat` (you ran a `git checkout` earlier) or the checkout has an uncommitted edit | `python3 -B tools/run_demo.py git state`, then `git checkout uat`; or `reset` |
| `rollback` says `cannot read manifest.json` | The backup folder path is wrong or the push was never confirmed | Paths are relative to `work/`: `evidence/<ticket>/config_before_<env>` |
| `job run` passes where the page says FAIL (or the other way round) | The world is not in the state of the moment (a previous push, a previous restore) | `reset` and repeat the moment from its first command |
| Exit code 1 or 3 looks like a crash | It is the lesson: 1 is refused, FAIL, BLOCKED or differences; 3 is undecided | Run `echo $?` and say what the code means |
| `python3 -B tools/run_demo.py reset --help` rebuilds the world instead of printing help | `reset` and `state` take no options and ignore `--help` | Do not worry; `reset` is what you wanted anyway |
| `check_parity.py` prints SKIPPED and exits 3 | The real `uat_promote.py` or git is not found | Skip it on stage; it is optional (see [[Appendix H: Demo Repo Location and Mapping to Production]]) |
| The audience asks "what are the real numbers?" | The demo is invented | Say: "These show how the checks behave, not how our environments are. Page 8 has the cases." |

## What the demo does not model

Say this out loud before questions. A synthetic demo that hides its limits teaches the wrong lesson.

| Not modelled | Why it matters | Where it is treated for real |
|---|---|---|
| A real database | No conditional writes, no throttling, no eventual consistency, no scan cost, no cache in a running worker; the job reads the store directly | [[3. The Config Layers and What Each One Needs]] (how long a worker keeps a profile is unknown) |
| The real restore script | The demo restore only puts items; the real script of the release kit was not tested | [[7. Rollback and Its Honest Limits]] |
| Time to roll back | Nothing is measured; the demo runs in milliseconds | [[7. Rollback and Its Honest Limits]] (unknown until rehearsed) |
| A second writer | One writer at a time is the norm; the two staged cases (`stale_backup`, step 8 of the wrapper) are arranged by hand. The wrapper cannot detect a second writer that changes an item it is about to overwrite anyway: the read-back shows it as "your" change | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] |
| The release kit | Pinned backup, pinned commit, typed confirmation words, `VERIFY PASSED`: local to each release, not read | [[5. The Release Workflow: Gates from Scope to Close]] |
| The gate beyond arithmetic | Dataset pinning, repeats with distinct job ids, the baseline before the code deploy and the user's verdict are procedure, not code here. The unit of `d` and "stable cells" are our readings | [[Appendix D: Release Gate Catalogue]] |
| Real tickets, real forms, real documents | Every store item, ticket letter and number is invented: **SIMULATION** | [[8. Case Studies: Surprises We Met on the Way to Production]] |
| Pull requests and approvals | `git ff` stands for a pull request completed with Rebase and fast-forward; nobody approves anything here. A PASS or a VERIFIED is never approval | [[Appendix E: Environment and Approval Rules]] |
| The branch rule of production | In the demo `prod` is pushed from `main`; in a real release config goes from one pinned commit | [[4. The Three Environments and the Promotion Path]] |
| Ticket tags | The demo uses letters (`TKT-A`); the real check looks for keys that contain digits (`check_parity.py` maps letters to digits) | [[Appendix H: Demo Repo Location and Mapping to Production]] |

## Where "SIMULATION" appears

The tools print the label themselves, so a screenshot is never mistaken for a measurement.

| Where | The label |
|---|---|
| `reset` | "SIMULATION: stores, commits and numbers are invented; nothing here is real data." |
| `push profile` and `push features` | "Login: uat (SIMULATION: stands for the exported login ...)": the real scripts have no such option |
| `safe-push` | "SIMULATION wrapper; the real scripts have none of these steps" |
| `rollback` | "SIMULATION; the real restore script was not read" |
| `parity` | "(SIMULATION)" on every audit header |
| `gate` | "SIMULATION: values are invented"; the worked example says "ILLUSTRATIVE inputs" |
| `faults` | "=== FAULT name (SIMULATION) ===" |
| `check_parity.py` | "histories are SIMULATION; the real code ran on a temporary git repo" |

## Key takeaways

1. One folder, one entry point, invented data: every claim of pages 3 to 7 is a command you can run, and the exit code is part of the answer.
2. BLOCKED is about commit hashes on the target, not about content; exit code 1 for NOTHING and BLOCKED means "do not open the pull request".
3. The push script prints success and checks nothing; a green profile check says nothing about the feature configs, and a real job is the only proof. A wrapper that refuses before it writes (login, clean checkout of the target branch, scope, code live), shows a dry-run diff to approve, backs up, pushes, reads back and runs a job turns the procedure of page 6 into evidence; it is a demo choice, and no check catches all seven faults.
4. A restore may leave items behind; the demo shows the hypothesis, the real restore was not read, and time to roll back is unknown. Rehearse once.
5. The gate is arithmetic plus a rule that no confirmed field may turn wrong; a noisy UAT band makes it lenient, and a PASS is evidence, not approval.

---

Related: [[3. The Config Layers and What Each One Needs]] | [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
