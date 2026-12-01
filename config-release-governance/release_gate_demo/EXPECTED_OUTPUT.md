# Expected output

Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below, in this order, against one fresh temporary work folder, and writes this file). All commands run from the `release_gate_demo/` folder. Commit ids are derived from the commit content, nothing depends on the date, so the output is the same on any day. **SIMULATION: every store, commit, ticket letter and number is invented.** Several moments consist of more than one command: the commands of one moment are shown one after the other. A non-zero exit code is part of the lesson (1 is BLOCKED, refused, FAIL or differences; 3 is undecided) and is shown under each block.

## 1. Rebuild the synthetic world

Three environment stores and one repository, all invented (SIMULATION). prod is behind uat, uat is behind develop; dev and prod each carry one hand edit that git does not know.

```
$ python3 -B tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
```

Exit code: 0

## 2. State

Item counts per environment and the branch heads. dev supports the new code feature; uat and prod do not yet.

```
$ python3 -B tools/run_demo.py state
repository:
  main     tip 0317f0e  commits 1
  uat      tip b0dbc31  commits 2
  develop  tip f3c00ae  commits 4
  checkout: develop; uncommitted edits: 0
environments:
  dev   profiles 4  features 8  code supports ['base', 'validator_hints_v2']
  uat   profiles 3  features 6  code supports ['base']
  prod  profiles 3  features 6  code supports ['base']
```

Exit code: 0

## 3. The promotion histories

Seven named histories for the promotion check.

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

Exit code: 0

## 4. Promotion check: SAFE

uat is an ancestor of develop and both promoted commits belong to the listed tickets. Exit 0.

```
$ python3 -B tools/run_demo.py promote --scenario safe
scenario safe: uat is an ancestor of develop; both new commits belong to the expected tickets.
develop f3c00ae  ->  uat b0dbc31
commits only on uat: 0 (must be 0)
commits promoted: 2
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
content difference: 4 file(s) changed
VERDICT: SAFE - uat is an ancestor of develop: choose Rebase and fast-forward, no commit is rewritten and no merge commit is added.
```

Exit code: 0

## 5. Promotion check: REVIEW

Fast-forward is possible, but a commit of an unlisted ticket would come along. Exit 0: a person decides.

```
$ python3 -B tools/run_demo.py promote --scenario review
scenario review: Fast-forward is possible, but one commit of an unlisted ticket (TKT-E) comes along.
develop fb7019a  ->  uat b0dbc31
commits only on uat: 0 (must be 0)
commits promoted: 3
  fb7019a TKT-E: unrelated tweak to form_a
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
  [other ticket] fb7019a TKT-E: unrelated tweak to form_a
content difference: 5 file(s) changed
VERDICT: REVIEW - uat is an ancestor of develop (safe for Rebase and fast-forward), but 1 commit(s) belong to other tickets and would go to UAT too.
```

Exit code: 0

## 6. Promotion check: NOTHING

Nothing to promote. Exit 1 (the real script also exits 1 here).

```
$ python3 -B tools/run_demo.py promote --scenario nothing
scenario nothing: uat already holds everything on develop.
develop f3c00ae  ->  uat f3c00ae
commits only on uat: 0 (must be 0)
commits promoted: 0
content difference: no difference
VERDICT: NOTHING - uat already contains develop: nothing to promote.
```

Exit code: 1

## 7. Promotion check: BLOCKED by a rebased copy

The content difference is small, but uat holds a copy of TKT-A with a different hash, so the check sees a commit only on uat. Exit 1.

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

Exit code: 1

## 8. Promotion check: BLOCKED by a uat-only commit

A commit that exists nowhere else. Exit 1.

```
$ python3 -B tools/run_demo.py promote --scenario blocked_uat_only
scenario blocked_uat_only: uat holds a commit that exists nowhere else (work of another team).
develop f3c00ae  ->  uat 41cce30
commits only on uat: 1 (must be 0)
commits promoted: 2
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
  [only on uat] 41cce30 TKT-H: change made by another team on uat only
content difference: 5 file(s) changed
VERDICT: BLOCKED - uat has 1 commit(s) that develop lacks. Rebase and fast-forward would rewrite them or diverge again: review the diff with the owner or use Merge (no fast-forward).
```

Exit code: 1

## 9. Promotion check: BLOCKED after a merge commit

Merging without fast-forward leaves a commit that the source lacks. Exit 1.

```
$ python3 -B tools/run_demo.py promote --scenario merged_no_ff
scenario merged_no_ff: develop was merged into uat WITH a merge commit: uat now has a commit develop lacks.
develop f3c00ae  ->  uat 89f6253
commits only on uat: 1 (must be 0)
commits promoted: 0
  [only on uat] 89f6253 Merge develop into uat
content difference: no difference
VERDICT: BLOCKED - uat has 1 commit(s) that develop lacks. Rebase and fast-forward would rewrite them or diverge again: review the diff with the owner or use Merge (no fast-forward).
```

Exit code: 1

## 10. Promotion check: after the back-merge

The same history after uat was merged back into develop: NOTHING. The rule 'back-merge after a merge' is what removes the BLOCKED state.

```
$ python3 -B tools/run_demo.py promote --scenario after_back_merge
scenario after_back_merge: the same history after uat was merged back into develop: the heads are equal.
develop 89f6253  ->  uat 89f6253
commits only on uat: 0 (must be 0)
commits promoted: 0
content difference: no difference
VERDICT: NOTHING - uat already contains develop: nothing to promote.
```

Exit code: 1

## 11. Init-script-like push, dry run, profile only

The script prints what it would put and nothing else: no diff against the live item, no branch, no environment check. The reminder at the end is the only hint that a second table exists.

```
$ python3 -B tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
```

Exit code: 0

```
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

Exit code: 0

## 12. Init-script-like push, dry run, no filter

Without --filter every folder is listed. Eight items for a change that touched one form.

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

[dry-run] PUT  pk='c1#form_a'  sk='*#extraction'
          config: {"model": "model-x", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c1#form_a'  sk='*#validation'
          config: {"model": "model-y", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c1#form_b'  sk='*#extraction'
          config: {"model": "model-x", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c1#form_b'  sk='*#validation'
          config: {"model": "model-y", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c1#form_c'  sk='*#extraction'
          config: {"model": "model-x", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c1#form_c'  sk='*#validation'
          config: {"model": "model-y", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c2#form_x'  sk='*#extraction'
          config: {"model": "model-x", "temperature": 0.0, "timeout_s": 60}

[dry-run] PUT  pk='c2#form_x'  sk='*#validation'
          config: {"model": "model-y", "temperature": 0.0, "timeout_s": 60}


Done - 8 item(s) processed.
```

Exit code: 0

## 13. Backup before, push, backup after, diff

The snapshot of a brand new form holds 0 items. After the (unguarded) profile push the diff lists exactly one key. Exit 1 means 'differences', which is what you expect here.

```
$ python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label before
profile_table: 0 items matching filter -> evidence/TKT-B/config_before_uat/profile_table.json
feature_table: 0 items matching filter -> evidence/TKT-B/config_before_uat/feature_table.json
```

Exit code: 0

```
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
```

Exit code: 0

```
$ python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label after
profile_table: 1 items matching filter -> evidence/TKT-B/config_after_uat/profile_table.json
feature_table: 0 items matching filter -> evidence/TKT-B/config_after_uat/feature_table.json
```

Exit code: 0

```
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

Exit code: 1

## 14. Profile check after the unguarded push

The check passes: the item exists and equals the file. It says nothing about the feature configs.

```
$ python3 -B tools/run_demo.py parity check --env uat --profile-id form_c.profile_v1 --compare-local
CHECK PROFILE on uat (SIMULATION of check_dynamodb.py)
  OK bundled_profile/form_c.profile_v1 - 59 chars, 3 keys
    OK matches local file
PASSED - item valid. (This covers the profile item only: not the feature configs, not a real job.)
```

Exit code: 0

## 15. A real job after the unguarded push

The simulated service job fails: both feature configs are missing. Exit 1.

```
$ python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
service job on uat (c1#form_c): FAIL
  - feature config missing: c1#form_c|*#extraction
  - feature config missing: c1#form_c|*#validation
```

Exit code: 1

## 16. Parity: dev against uat

Four kinds of drift: items only in dev (the new form's feature configs), a profile that differs (TKT-C is not in uat), a feature config that differs (the hand edit in dev) and different code support. Exit 1.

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

Exit code: 1

## 17. Parity: prod against its branch

The hand edit in production shows as a differing item; git does not know it. Exit 1.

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

Exit code: 1

## 18. Safe push: refused (no feature folder)

Refused at step 3. Nothing was written. Exit 1.

```
$ python3 -B tools/run_demo.py reset
synthetic world rebuilt (SIMULATION: stores, commits and numbers are invented; nothing here is real data.)
branches: main [TKT-Z], uat [TKT-Z, TKT-A], develop [TKT-Z, TKT-A, TKT-B, TKT-C]; checkout: develop
stores: dev follows develop, uat follows uat, prod follows main; one hand edit in dev, one in prod
```

Exit code: 0

```
$ python3 -B tools/run_demo.py git ff uat develop
uat fast-forwarded to f3c00ae (develop)
```

Exit code: 0

```
$ python3 -B tools/run_demo.py git checkout uat
checked out uat (clean)
```

Exit code: 0

```
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  FAIL  --filter missing: the real feature script would then push every folder
RESULT: REFUSED at step 3: --filter missing: the real feature script would then push every folder. Nothing was written.
```

Exit code: 1

## 19. Safe push: refused (code not live)

TKT-C needs a code feature that uat does not run yet. Refused at step 4. Exit 1.

```
$ python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-C
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
[4/9] code the config needs is live in the env     FAIL  needs=validator_hints_v2 env supports base
RESULT: REFUSED at step 4: the profile needs code 'validator_hints_v2' which uat does not run yet (deploy code first). Nothing was written.
```

Exit code: 1

## 20. Safe push: refused (login does not match)

The exported login is prod but the environment named is uat. Refused at step 1. Exit 1.

```
$ python3 -B tools/run_demo.py safe-push --env uat --login prod --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
[1/9] login matches the environment                FAIL  login=prod env=uat
RESULT: REFUSED at step 1: the exported login is 'prod' but you named 'uat'. Nothing was written.
```

Exit code: 1

## 21. Safe push: dry run

Steps 1 to 5; the diff lists three new keys. Stops before writing. Exit 0.

```
$ python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
code deployed to uat: supports base, validator_hints_v2
```

Exit code: 0

```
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

Exit code: 0

## 22. Safe push: confirmed

Backup, push, read-back and one real job. Exit 0.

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

Exit code: 0

## 23. The release walkthrough

Promotion, code before config, one ticket at a time to uat, parity, promotion to prod, pushes, the gate, and a rollback that leaves items behind. Each step prints its exit code.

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

--- 3. Complete the promotion (Rebase and fast-forward)
$ python3 tools/run_demo.py git ff uat develop
uat fast-forwarded to f3c00ae (develop)
[exit 0] uat and develop now show the same head.

--- 4. Code for TKT-C reaches uat first
$ python3 tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
code deployed to uat: supports base, validator_hints_v2
[exit 0] Code before config (page 3).

--- 5. Check out the target branch
$ python3 tools/run_demo.py git checkout uat
checked out uat (clean)
[exit 0] A clean checkout of uat, never a feature branch.

--- 6. TKT-B to uat: dry run
$ python3 tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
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
[exit 0] Three NEW keys: a new form. Stops before writing.

--- 7. TKT-B to uat: confirmed
$ python3 tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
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
[exit 0] Backup, push, read-back, one job.

--- 8. TKT-C to uat
$ python3 tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b --confirm
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-C
[1/9] login matches the environment                PASS  login=uat env=uat
[2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
[4/9] code the config needs is live in the env     PASS  needs=validator_hints_v2 env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=0 changed=1 unchanged=2
        changed   form_b.profile_v1
        unchanged c1#form_b|*#extraction
        unchanged c1#form_b|*#validation
[6/9] backup of the affected items                 PASS  profiles=1 features=2 -> evidence/TKT-C/config_before_uat
[7/9] push (upsert of whole items)                 PASS  3 item(s) put
[8/9] read-back diff equals the dry-run diff       PASS  keys touched=1 expected=1
[9/9] one real job on the environment              PASS  job runs
RESULT: PUSHED AND VERIFIED for TKT-C. This is evidence for the owner's decision, not approval.
[exit 0] One ticket at a time; code was deployed first.

--- 9. uat against git
$ python3 tools/run_demo.py parity git --env uat --ref uat
GIT PARITY uat vs ref uat (tip f3c00ae) (SIMULATION)
profiles: git has 4, uat has 4
profiles:
  only in git: 0
  only in uat: 0
  differing: 0
features: git has 8, uat has 8
features:
  only in git: 0
  only in uat: 0
  differing: 0
RESULT: IDENTICAL
[exit 0] Identical: uat holds what branch uat says.

--- 10. Promotion check uat -> main
$ python3 tools/run_demo.py promote --source uat --target main --tickets TKT-A,TKT-B,TKT-C
uat f3c00ae  ->  main 0317f0e
commits only on main: 0 (must be 0)
commits promoted: 3
  f3c00ae TKT-C: form_b hints, needs validator_hints_v2
  1d9dfe4 TKT-B: add form_c (new profile and feature configs)
  b0dbc31 TKT-A: tune hints of form_a
content difference: 5 file(s) changed
VERDICT: SAFE - main is an ancestor of uat: choose Rebase and fast-forward, no commit is rewritten and no merge commit is added.
[exit 0] Three commits go to production.

--- 11. Complete the promotion to main
$ python3 tools/run_demo.py git ff main uat
main fast-forwarded to f3c00ae (uat)
[exit 0] The pull request, simulated.

--- 12. Code reaches production
$ python3 tools/run_demo.py job deploy-code --env prod --feature validator_hints_v2
code deployed to prod: supports base, validator_hints_v2
[exit 0] Deploy time is recorded in a real release.

--- 13. Check out main
$ python3 tools/run_demo.py git checkout main
checked out main (clean)
[exit 0] The push source for prod is main (a pinned commit in the real release).

--- 14. TKT-A to prod
$ python3 tools/run_demo.py safe-push --env prod --login prod --ticket TKT-A --profile-id form_a.profile_v1 --filter c1#form_a --confirm
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=prod ticket=TKT-A
[1/9] login matches the environment                PASS  login=prod env=prod
[2/9] clean checkout of the target branch          PASS  checkout=main want=main uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_a.profile_v1 folder=c1#form_a
[4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=0 changed=1 unchanged=2
        changed   form_a.profile_v1
        unchanged c1#form_a|*#extraction
        unchanged c1#form_a|*#validation
[6/9] backup of the affected items                 PASS  profiles=1 features=2 -> evidence/TKT-A/config_before_prod
[7/9] push (upsert of whole items)                 PASS  3 item(s) put
[8/9] read-back diff equals the dry-run diff       PASS  keys touched=1 expected=1
[9/9] one real job on the environment              PASS  job runs
RESULT: PUSHED AND VERIFIED for TKT-A. This is evidence for the owner's decision, not approval.
[exit 0] A changed profile; features unchanged.

--- 15. TKT-B to prod
$ python3 tools/run_demo.py safe-push --env prod --login prod --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=prod ticket=TKT-B
[1/9] login matches the environment                PASS  login=prod env=prod
[2/9] clean checkout of the target branch          PASS  checkout=main want=main uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_c.profile_v1 folder=c1#form_c
[4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=3 changed=0 unchanged=0
        new       form_c.profile_v1
        new       c1#form_c|*#extraction
        new       c1#form_c|*#validation
[6/9] backup of the affected items                 PASS  profiles=0 features=0 -> evidence/TKT-B/config_before_prod
[7/9] push (upsert of whole items)                 PASS  3 item(s) put
[8/9] read-back diff equals the dry-run diff       PASS  keys touched=3 expected=3
[9/9] one real job on the environment              PASS  job runs
RESULT: PUSHED AND VERIFIED for TKT-B. This is evidence for the owner's decision, not approval.
[exit 0] A new form again.

--- 16. TKT-C to prod
$ python3 tools/run_demo.py safe-push --env prod --login prod --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b --confirm
SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=prod ticket=TKT-C
[1/9] login matches the environment                PASS  login=prod env=prod
[2/9] clean checkout of the target branch          PASS  checkout=main want=main uncommitted=0
[3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
[4/9] code the config needs is live in the env     PASS  needs=validator_hints_v2 env supports base,validator_hints_v2
[5/9] dry-run diff against the live items          PASS  new=0 changed=1 unchanged=2
        changed   form_b.profile_v1
        unchanged c1#form_b|*#extraction
        unchanged c1#form_b|*#validation
[6/9] backup of the affected items                 PASS  profiles=1 features=2 -> evidence/TKT-C/config_before_prod
[7/9] push (upsert of whole items)                 PASS  3 item(s) put
[8/9] read-back diff equals the dry-run diff       PASS  keys touched=1 expected=1
[9/9] one real job on the environment              PASS  job runs
RESULT: PUSHED AND VERIFIED for TKT-C. This is evidence for the owner's decision, not approval.
[exit 0] Code is live, so the job runs.

--- 17. Post-deployment gate
$ python3 tools/run_demo.py gate run --scenario pass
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
form_b: 200 compared cells, 3 UAT repeats
  d_AA = 0.00 % (0 of 200 cells, largest pairwise disagreement)
  d_PU = 0.00 % (mean of [0, 0, 0] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 1.00 %) = 1.00 %
  UAT cells: stable-correct 200, stable-wrong 0, unstable 0 (stable cells 200)
  flips stable-correct -> wrong: 0 (limit ceil(d_AA x 200) = 0); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  form_b gate: PASS
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
[exit 0] Evidence for the owner's verdict, not approval.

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

--- 19. Rollback of TKT-B: restore only
$ python3 tools/run_demo.py rollback --login prod --backup evidence/TKT-B/config_before_prod --post evidence/TKT-B/config_after_prod --confirm
RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_prod login=prod
  backup holds 0 item(s): 0 would change, 0 already equal
  stale check against the read-back folder: 0 item(s) changed since the push
  leftovers (match the filter, not in the backup; created by the push or by someone else): 3
    leftover: form_c.profile_v1
    leftover: c1#form_c|*#extraction
    leftover: c1#form_c|*#validation
RESULT: RESTORED WITH LEFTOVERS: 3 item(s) the backup cannot remove. The old state is NOT fully back.
[exit 1] Restored with leftovers: the new form is still live.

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

Exit code: 0

## 24. Fault 1: missing feature config

Only the profile is pushed. The profile check passes; the job fails.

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
GUARDED safe_push with both:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-B
          [1/9] login matches the environment                PASS  login=uat env=uat
          [2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
          [3/9] scope declared (profile and feature folder)  PASS  profile=form_c.profile_v1 folder=c1#form_c
          [4/9] code the config needs is live in the env     PASS  needs=nothing special env supports base
          [5/9] dry-run diff against the live items          PASS  new=3 changed=0 unchanged=0
                  new       form_c.profile_v1
                  new       c1#form_c|*#extraction
                  new       c1#form_c|*#validation
          [6/9] backup of the affected items                 PASS  profiles=0 features=0 -> evidence/TKT-B/config_before_uat
          [7/9] push (upsert of whole items)                 PASS  3 item(s) put
          [8/9] read-back diff equals the dry-run diff       PASS  keys touched=3 expected=3
          [9/9] one real job on the environment              PASS  job runs
          RESULT: PUSHED AND VERIFIED for TKT-B. This is evidence for the owner's decision, not approval.
CAUGHT BY: the scope rule (both tables) and the real job, not by the profile read-back.
FAULT missing_feature_config: reproduced and caught as designed
```

Exit code: 0

## 25. Fault 2: wrong value type

The file and the store agree, the local run passes, the service job fails. The backup restores the old state because the push only changed items.

```
$ python3 -B tools/run_demo.py faults wrong_value_type
=== FAULT wrong_value_type (SIMULATION) ===
A later commit (TKT-D) writes max_pages as the text "3". A local run coerces it; the service does not.
LOCAL   lenient local run on the checkout: PASS
NAIVE   profile push, then read-back against the file: exit 0 (PASSED: the file and the store agree)
NAIVE   real job: FAIL - type error: profile key 'max_pages' is str, expected int
GUARDED safe_push:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=uat ticket=TKT-D
          [1/9] login matches the environment                PASS  login=uat env=uat
          [2/9] clean checkout of the target branch          PASS  checkout=uat want=uat uncommitted=0
          [3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
          [4/9] code the config needs is live in the env     PASS  needs=validator_hints_v2 env supports base,validator_hints_v2
          [5/9] dry-run diff against the live items          PASS  new=0 changed=1 unchanged=2
                  changed   form_b.profile_v1
                  unchanged c1#form_b|*#extraction
                  unchanged c1#form_b|*#validation
          [6/9] backup of the affected items                 PASS  profiles=1 features=2 -> evidence/TKT-D/config_before_uat
          [7/9] push (upsert of whole items)                 PASS  3 item(s) put
          [8/9] read-back diff equals the dry-run diff       PASS  keys touched=1 expected=1
          [9/9] one real job on the environment              FAIL  type error: profile key 'max_pages' is str, expected int
          RESULT: PUSHED BUT VERIFICATION FAILED at step 9. The write happened. Restore point: evidence/TKT-D/config_before_uat (see rollback.py). Decide with the owner.
GUARDED restore from the backup taken before the push (the push only changed items, so a put-back works):
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-D/config_before_uat login=uat
            backup holds 3 item(s): 1 would change, 2 already equal
              put back  form_b.profile_v1
            stale check against the read-back folder: 0 item(s) changed since the push
            leftovers (match the filter, not in the backup; created by the push or by someone else): 0
          RESULT: RESTORED CLEAN: every backed-up item equals the backup and no leftover remains (read-back). Re-run the same documents before calling it done.
CAUGHT BY: the real job (step 9). The read-back (step 8) passes because the store equals git; the bug is in git.
FAULT wrong_value_type: reproduced and caught as designed
```

Exit code: 0

## 26. Fault 3: push from the wrong branch

No branch check exists in the scripts; the parity audit finds the difference afterwards.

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

Exit code: 0

## 27. Fault 4: stale backup

A restore without a read-back folder overwrites a later change and reports success.

```
$ python3 -B tools/run_demo.py faults stale_backup
=== FAULT stale_backup (SIMULATION) ===
TKT-F is pushed and backed up. Later another writer changes the same profile. Then someone restores TKT-F's backup.
NAIVE   restore without a read-back folder:
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-F/config_before_uat login=uat
            backup holds 3 item(s): 1 would change, 2 already equal
              put back  form_a.profile_v1
            stale check: NOT POSSIBLE (no --post folder): a later change by someone else would be overwritten silently
            leftovers (match the filter, not in the backup; created by the push or by someone else): 0
          RESULT: RESTORED CLEAN: every backed-up item equals the backup and no leftover remains (read-back). Re-run the same documents before calling it done.
NAIVE   hints now: 'hint set 2' - the other writer's change is gone and nothing said so
GUARDED restore with the read-back folder of the same push:
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-F/config_before_uat login=uat
            backup holds 3 item(s): 1 would change, 2 already equal
              put back  form_a.profile_v1
            stale check against the read-back folder: 1 item(s) changed since the push
              changed after the push: form_a.profile_v1
            leftovers (match the filter, not in the backup; created by the push or by someone else): 0
          RESULT: REFUSED: the backup is stale for the items above (restoring would overwrite later changes). Nothing was written.
GUARDED hints now: 'hint set 5 (other ticket)' - untouched
CAUGHT BY: comparing the live items with the read-back taken right after the push.
FAULT stale_backup: reproduced and caught as designed
```

Exit code: 0

## 28. Fault 5: filter omitted

Eight items uploaded for a two-item change, and a hand edit in production is replaced.

```
$ python3 -B tools/run_demo.py faults filter_omitted
=== FAULT filter_omitted (SIMULATION) ===
Intent: push the feature configs of one form to production. The --filter option was left out.
NAIVE   uploaded 8 item(s) across every folder (intended: 2)
NAIVE   keys created: 2, replaced with different content: 1
          c1#form_c|*#extraction
          c1#form_c|*#validation
          c2#form_x|*#extraction
NAIVE   the replaced item was a hand edit in production that git never knew: it is gone, with no backup
GUARDED safe_push without --filter:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=prod ticket=TKT-B
          [1/9] login matches the environment                PASS  login=prod env=prod
          [2/9] clean checkout of the target branch          PASS  checkout=main want=main uncommitted=0
          [3/9] scope declared (profile and feature folder)  FAIL  --filter missing: the real feature script would then push every folder
          RESULT: REFUSED at step 3: --filter missing: the real feature script would then push every folder. Nothing was written.
CAUGHT BY: the declared-scope rule (step 3). Even then, compare the release files with a backup of LIVE production, not only with git.
FAULT filter_omitted: reproduced and caught as designed
```

Exit code: 0

## 29. Fault 6: pushed before code

The profile needs a code feature that production does not run yet.

```
$ python3 -B tools/run_demo.py faults pushed_before_code
=== FAULT pushed_before_code (SIMULATION) ===
TKT-C needs the code feature validator_hints_v2. Production code does not have it yet.
NAIVE   both pushes printed Uploaded; the real job now:
          FAIL - unknown setting: the deployed code does not support 'validator_hints_v2'
GUARDED safe_push:
          SAFE PUSH (SIMULATION wrapper; the real scripts have none of these steps)  env=prod ticket=TKT-C
          [1/9] login matches the environment                PASS  login=prod env=prod
          [2/9] clean checkout of the target branch          PASS  checkout=main want=main uncommitted=0
          [3/9] scope declared (profile and feature folder)  PASS  profile=form_b.profile_v1 folder=c1#form_b
          [4/9] code the config needs is live in the env     FAIL  needs=validator_hints_v2 env supports base
          RESULT: REFUSED at step 4: the profile needs code 'validator_hints_v2' which prod does not run yet (deploy code first). Nothing was written.
CAUGHT BY: step 4, 'is the code the config needs live?'. Deploy code first, then config.
FAULT pushed_before_code: reproduced and caught as designed
```

Exit code: 0

## 30. Fault 7: items left after a restore

A restore that only puts items cannot remove what the push created. Rollback of a new form needs a named manual delete.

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
RESTORE --confirm --delete-leftovers (the manual step the plan must name):
          RESTORE (SIMULATION; the real restore script was not read) backup=evidence/TKT-B/config_before_uat login=uat
            backup holds 0 item(s): 0 would change, 0 already equal
            stale check against the read-back folder: 0 item(s) changed since the push
            leftovers (match the filter, not in the backup; created by the push or by someone else): 3
              leftover: form_c.profile_v1
              leftover: c1#form_c|*#extraction
              leftover: c1#form_c|*#validation
            manual step: removed 3 leftover item(s) with the raw cloud CLI (stand-in)
          RESULT: RESTORED CLEAN: every backed-up item equals the backup and no leftover remains (read-back). Re-run the same documents before calling it done.
job for the new form after the manual delete: fails, as intended
CAUGHT BY: the leftovers report and a read-back. HYPOTHESIS of page 7: the real restore may behave the same; ask DevOps.
FAULT leftovers_after_restore: reproduced and caught as designed
```

Exit code: 0

## 31. Gate scenarios

Six synthetic scenarios for the post-deployment regression gate.

```
$ python3 -B tools/run_demo.py gate list
pass               d_AA 6 cells, d_PU 9 cells, 6 flips: every clause holds, two of them on the boundary.
confirmed_flip     Aggregate numbers look calm, but one BU-confirmed field went from correct to wrong.
drift              Production reads 40 stable cells wrong that UAT reads right three times out of three.
lenient_noise      Noisy UAT repeats widen the band: 20 stable cells flip to wrong and the gate still passes.
no_repeats_signal  A difference only on documents without repeats: the gate cannot tell noise from a change.
two_repeats        Only two UAT repeats exist: the noise band cannot be measured.
```

Exit code: 0

## 32. Gate: PASS on the boundary

d_AA 1.50 %, d_PU 2.25 %, allowance 2.50 %, 6 flips against a limit of 6. Exit 0. This is evidence, not approval.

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
form_b: 200 compared cells, 3 UAT repeats
  d_AA = 0.00 % (0 of 200 cells, largest pairwise disagreement)
  d_PU = 0.00 % (mean of [0, 0, 0] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 1.00 %) = 1.00 %
  UAT cells: stable-correct 200, stable-wrong 0, unstable 0 (stable cells 200)
  flips stable-correct -> wrong: 0 (limit ceil(d_AA x 200) = 0); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  form_b gate: PASS
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code: 0

## 33. Gate: one confirmed field flipped

The aggregate numbers are calm; clause 2 still fails. Exit 1, and the agent's rule says to send that document twice more before any rollback talk.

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

Exit code: 1

## 34. Gate: drift

40 stable cells read wrong in production: clauses 1 and 3 fail. Exit 1.

```
$ python3 -B tools/run_demo.py gate run --scenario drift
GATE scenario drift (SIMULATION: values are invented)
note: Production reads 40 stable cells wrong that UAT reads right three times out of three.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 1.50 % (6 of 400 cells, largest pairwise disagreement)
  d_PU = 10.50 % (mean of [40, 40, 46] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 2.50 %
  UAT cells: stable-correct 394, stable-wrong 0, unstable 6 (stable cells 394)
  flips stable-correct -> wrong: 40 (limit ceil(d_AA x 394) = 6); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): FAILS
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): FAILS
  form_a gate: FAIL
GATE RESULT: FAIL
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code: 1

## 35. Gate: leniency of a noisy band

Noisy UAT repeats widen the allowance; 20 flips to wrong still pass. A property of the rule as written (series reading).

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

Exit code: 0

## 36. Gate: differences only where there are no repeats

Reported as 'cannot tell run-to-run variation from a change'; neither regression nor pass.

```
$ python3 -B tools/run_demo.py gate run --scenario no_repeats_signal
GATE scenario no_repeats_signal (SIMULATION: values are invented)
note: A difference only on documents without repeats: the gate cannot tell noise from a change.
form_a: 400 compared cells, 3 UAT repeats
  d_AA = 1.50 % (6 of 400 cells, largest pairwise disagreement)
  d_PU = 0.50 % (mean of [0, 0, 6] differing cells vs the UAT runs)
  allowance = d_AA + max(1 pp, 2 cells = 0.50 %) = 2.50 %
  UAT cells: stable-correct 394, stable-wrong 0, unstable 6 (stable cells 394)
  flips stable-correct -> wrong: 0 (limit ceil(d_AA x 394) = 6); confirmed-field flips: 0
    clause 1 d_PU <= d_AA + max(1 pp, 2 cells): holds
    clause 2 no confirmed field correct -> wrong: holds
    clause 3 flips <= ceil(d_AA x stable cells): holds
  documents without repeats: 12 of 160 cells differ from UAT: cannot tell run-to-run variation from a change (neither regression nor pass)
  form_a gate: PASS
GATE RESULT: PASS
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code: 0

## 37. Gate: only two UAT repeats

The band cannot be measured: undecided. Exit 3.

```
$ python3 -B tools/run_demo.py gate run --scenario two_repeats
GATE scenario two_repeats (SIMULATION: values are invented)
note: Only two UAT repeats exist: the noise band cannot be measured.
form_a: 400 compared cells, 2 UAT repeats
  UNDECIDED: 2 UAT repeat(s): fewer than 3, the noise band cannot be measured
GATE RESULT: UNDECIDED
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.
```

Exit code: 3

## 38. Gate: the page 5 arithmetic from counts

The formula with the ILLUSTRATIVE numbers of page 5, with 390 stable cells, consistent with d_AA = 6 cells (flip limit 6).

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

Exit code: 0
