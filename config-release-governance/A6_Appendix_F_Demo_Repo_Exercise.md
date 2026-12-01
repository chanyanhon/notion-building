# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Environment and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial of the release gate demo. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the answer key at the end; every number and every line in the key was produced by running the command on 2026-11-27 with Python 3.12.4. Every store, commit, ticket letter and number in the demo is invented (SIMULATION): never quote one as evidence about a real environment, a real push or a real release. The safe wrapper, the restore tool and the fault injections are demo choices, not repository tools; the gate formula comes from the release agent's text and the release kit scripts behind it were not read. If the user's output differs, first check the Python minor version, the state of the `work/` folder (run `reset`) and whether a tool was edited; do not "correct" the user's output to match the key.

---

## Before you start

You need Python 3 (the demo was tested on 3.12) and the demo folder `release_gate_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 60 minutes for all five exercises, 10 to 15 minutes each.

Work in the `release_gate_demo/` folder. The tools write only into its `work/` folder (git-ignored), and `reset` rebuilds it, so you cannot break anything permanent. Do not edit the tools. If you want to change a number, copy the folder to `/tmp` first.

```
export PYTHONDONTWRITEBYTECODE=1
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 106 tests ... OK`, then `PASS` (exit code 0 for both). If the baseline is not green, stop and fix that first. To see an exit code, run `echo $?` right after a command; it is half of every answer here. Start each exercise with `python3 -B tools/run_demo.py reset`: the world has state, and `faults` and `walkthrough` also rebuild it.

All numbers are SIMULATION. The lesson is the shape of each result.

## Exercise 1: predict, then measure, the four promotion verdicts

**Goal.** Practice page 4: a promotion check is about commit hashes on the target, in a fixed order, and its exit code means "do not open the pull request".

**Steps.**

1. List the seven histories and, on paper, predict the verdict and the exit code of each one from its one-line description before you run anything:

```
python3 -B tools/run_demo.py scenarios
```

2. Run each one and write down the verdict, "commits only on uat" and the exit code:

```
python3 -B tools/run_demo.py promote --scenario safe
python3 -B tools/run_demo.py promote --scenario review
python3 -B tools/run_demo.py promote --scenario nothing
python3 -B tools/run_demo.py promote --scenario blocked_rebased_copy
python3 -B tools/run_demo.py promote --scenario blocked_uat_only
python3 -B tools/run_demo.py promote --scenario merged_no_ff
python3 -B tools/run_demo.py promote --scenario after_back_merge
```

3. Run the check on the real demo world with three different ticket lists and compare:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py promote
python3 -B tools/run_demo.py promote --tickets TKT-B
python3 -B tools/run_demo.py promote --tickets TKT-B,TKT-C
```

4. Reproduce the BLOCKED-after-merge-commit state by hand, then remove it with a back-merge:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git merge uat develop --no-ff
python3 -B tools/run_demo.py promote --tickets TKT-B,TKT-C
python3 -B tools/run_demo.py git merge develop uat
python3 -B tools/run_demo.py promote --tickets TKT-B,TKT-C
```

5. Try the fast-forward in the wrong direction and then the right one:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff develop uat
python3 -B tools/run_demo.py git ff uat develop
```

**Questions.**

- In `blocked_rebased_copy` the content difference is "4 file(s) changed", close to the SAFE case. Why is the verdict BLOCKED anyway? Which two lines of the output show the same ticket twice?
- Why do NOTHING and BLOCKED exit 1 while REVIEW exits 0? What does a person do after each?
- What changes the verdict between the three runs of step 3? Which clause of the algorithm is the ticket list used in?
- In step 4, why does a merge commit make the check BLOCKED, and what exactly removes the state?

## Exercise 2: drift first, then an unguarded push whose job fails

**Goal.** See that the push script prints success and checks nothing, that a green profile check says nothing about the feature configs, and that drift is invisible to anything that starts from git. This is Case AJ on invented data.

**Steps.**

1. Start clean and look at the drift that exists before anyone pushes anything:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py parity envs dev uat
python3 -B tools/run_demo.py parity git --env prod --ref main
```

2. Push TKT-B's profile (a new form) to `uat` with the plain script: first a dry run, then the feature-config dry run with no filter, then a backup, the real profile push, a second backup and a diff:

```
python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1 --dry-run
python3 -B tools/run_demo.py push features --login uat --dry-run
python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label before
python3 -B tools/run_demo.py push profile --login uat --profile-id form_c.profile_v1
python3 -B tools/run_demo.py snapshot backup --env uat --ticket TKT-B --filter form_c --label after
python3 -B tools/run_demo.py snapshot diff evidence/TKT-B/config_before_uat evidence/TKT-B/config_after_uat
```

3. Run the checks and the jobs:

```
python3 -B tools/run_demo.py parity check --env uat --profile-id form_c.profile_v1 --compare-local
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c --mode local
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
```

4. Finish the push with the second script, scoped to the form, and run the job again:

```
python3 -B tools/run_demo.py push features --login uat --filter c1#form_c
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
```

5. Try two small variations and note what the script says and what exit code it gives: a typo in the folder name, and a profile id that does not exist:

```
python3 -B tools/run_demo.py push features --login uat --filter c1#nothing --dry-run
python3 -B tools/run_demo.py push profile --login uat --profile-id nope --dry-run
```

**Questions.**

- Name the four kinds of drift in step 1 and say which of them git could never explain.
- How many items would the feature-config script upload without `--filter`, and how many does the change need?
- What did the first backup of step 2 hold, and what does that mean for a later restore (see Exercise 4)?
- Which checks of step 3 were green and which one red? Why did the profile check pass? What does the lenient `--mode local` job tell you, and what does it not tell you?
- Which exit code does the diff of step 2 give, and why is that the expected result?
- In step 5, what is different between the demo and the real feature script?

## Exercise 3: the safe wrapper: refusals, a dry run, a confirmed push

**Goal.** Walk through the nine steps, provoke each refusal in turn and notice that the order of the steps decides which refusal you see. The wrapper is a demo choice (page 6, page 10), not a repository tool.

**Steps.**

1. Start clean and run the wrapper straight away. The checkout after `reset` is `develop`:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
```

2. Promote and check out `uat`, then provoke three refusals:

```
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1
python3 -B tools/run_demo.py safe-push --env uat --login prod --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b
```

3. Make an uncommitted edit and try again, with a correct command and then with a command that also lacks `--profile-id`:

```
python3 -B tools/run_demo.py git edit form_c.profile_v1 dpi 150
python3 -B tools/run_demo.py git state
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --filter c1#form_c
```

4. Start clean again, deploy the code, and run TKT-B as a dry run, then confirmed, then TKT-C confirmed, then the audits:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b --confirm
python3 -B tools/run_demo.py parity git --env uat --ref uat
python3 -B tools/run_demo.py parity envs dev uat
```

**Questions.**

- Which step refuses in each command of steps 1 to 3? Why do the two commands of step 3 give the same answer although the second also lacks `--profile-id`?
- What does the dry run of TKT-B list, and what does the dry run of TKT-C list (compare the "new", "changed" and "unchanged" counts)? Why is "unchanged" useful to the person who approves?
- What does step 8 compare, and what would it print if another writer had changed an unrelated item between steps 6 and 7?
- After both pushes, `parity git --env uat --ref uat` is identical, but `parity envs dev uat` is not. What is the remaining difference and where does it come from?
- Which of the nine steps would you not trust a wrapper to do for you, and why (think about approval)?

## Exercise 4: rollback, leftovers and a stale backup

**Goal.** Rehearse page 7: a restore of a backup puts items back; it does not remove what the push created; and a restore of an old backup can overwrite someone else's later change. The restore tool is a demo choice that follows the hypothesis of page 7; the real restore script was not read.

**Steps.**

1. A new form pushed to `uat`, then a restore with no read-back folder, then with it:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-B --profile-id form_c.profile_v1 --filter c1#form_c --confirm
python3 -B tools/run_demo.py rollback --login dev --backup evidence/TKT-B/config_before_uat
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat --post evidence/TKT-B/config_after_uat
```

2. Confirm the restore, run the job, then do the manual step and run the job again:

```
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat --post evidence/TKT-B/config_after_uat --confirm
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-B/config_before_uat --post evidence/TKT-B/config_after_uat --confirm --delete-leftovers
python3 -B tools/run_demo.py job run --env uat --profile-id form_c.profile_v1 --filter c1#form_c
```

3. A changed item instead of a new one (TKT-C changes `form_b`): push it, restore it and look at the audit:

```
python3 -B tools/run_demo.py reset
python3 -B tools/run_demo.py git ff uat develop
python3 -B tools/run_demo.py git checkout uat
python3 -B tools/run_demo.py job deploy-code --env uat --feature validator_hints_v2
python3 -B tools/run_demo.py safe-push --env uat --login uat --ticket TKT-C --profile-id form_b.profile_v1 --filter c1#form_b --confirm
python3 -B tools/run_demo.py rollback --login uat --backup evidence/TKT-C/config_before_uat --post evidence/TKT-C/config_after_uat --confirm
python3 -B tools/run_demo.py parity git --env uat --ref uat
```

4. The stale backup:

```
python3 -B tools/run_demo.py faults stale_backup
```

**Questions.**

- Why does the first rollback of step 1 refuse, and what is its exit code? What does the dry run without `--post` say it cannot do?
- What does the backup of TKT-B hold, how many leftovers does the dry run list, and what is the exit code of the dry run?
- After the confirmed restore: what is the exit code, what does the job say, and what does that mean for a rollback of a new form? After the manual step: the same three questions.
- In step 3, what did the restore put back, how many leftovers, what exit code? Why is the audit still not identical, and is that a failure?
- In step 4, what does the naive restore say, and what has it done? What stops the guarded one, and which input made that possible?
- What do you now want to ask DevOps this week (page 7)?

## Exercise 5: the regression gate by hand and by tool

**Goal.** Compute the three clauses of the release agent's G6 rule yourself, then check them with the tool and see where the rule is strict and where it is lenient. All numbers are invented. The unit of `d` (a fraction of compared cells) and the meaning of "stable cells" are readings, not definitions from the agent text.

**Steps.**

1. List the scenarios and run the boundary case:

```
python3 -B tools/run_demo.py gate list
python3 -B tools/run_demo.py gate run --scenario pass
```

2. By hand: 400 compared cells, `d_AA` is 8 cells, `d_PU` is 12 cells, about 385 cells are stable. Write down `d_AA` and `d_PU` as percentages, the allowance, whether clause 1 holds, and the flip limit of clause 3. Then check with the tool:

```
python3 -B tools/run_demo.py gate worked-example --daa-cells 8 --dpu-cells 12 --stable 385
```

3. Find the boundary of the page 5 example (`d_AA` 6 cells of 400) by changing `d_PU`, and see what happens when the UAT repeats do not disagree at all:

```
python3 -B tools/run_demo.py gate worked-example --dpu-cells 10
python3 -B tools/run_demo.py gate worked-example --dpu-cells 11
python3 -B tools/run_demo.py gate worked-example --daa-cells 0
python3 -B tools/run_demo.py gate worked-example --stable 300
```

4. Run the four scenarios that are not on the boundary and note result and exit code of each:

```
python3 -B tools/run_demo.py gate run --scenario confirmed_flip
python3 -B tools/run_demo.py gate run --scenario drift
python3 -B tools/run_demo.py gate run --scenario lenient_noise
python3 -B tools/run_demo.py gate run --scenario two_repeats
```

5. Ask for an unknown scenario and read the error:

```
python3 -B tools/run_demo.py gate run --scenario nope
```

**Questions.**

- What do you get for step 2, and is your hand answer the same as the tool's? What does the line "definitions: ..." at the end of the tool's output say, and is it correct for these inputs?
- At which value of `d_PU` does clause 1 flip from holds to fails in step 3 (for `d_AA` = 6 cells)? What does `d_AA` = 0 do to the allowance and to the flip limit? What does a change of the stable-cell count do?
- Which clause fails in `confirmed_flip` while the aggregate is calm, and what does the output tell you to do before any rollback discussion?
- In `drift`, which clauses fail? In `lenient_noise`, how many cells flipped to wrong, and why does the gate still pass? Which sentence of page 5 describes this?
- Why is `two_repeats` neither PASS nor FAIL, and what exit code says so? Does the worked example ever exit with a non-zero code?
- Which parts of the real G6 procedure does the tool not cover at all (name three)?

## Answer key (SIMULATION)

All values were produced by the commands above (SIMULATION).

### Exercise 1 (SIMULATION)

- Step 2, verdict and exit code: `safe` SAFE 0 (2 promoted, 0 only on uat); `review` REVIEW 0 (3 promoted, 1 `[other ticket]`); `nothing` NOTHING 1; `blocked_rebased_copy` BLOCKED 1 (1 only on uat, 3 promoted); `blocked_uat_only` BLOCKED 1 (1 only on uat, 2 promoted); `merged_no_ff` BLOCKED 1 (1 only on uat, 0 promoted); `after_back_merge` NOTHING 1.
- `blocked_rebased_copy`: `uat` holds a copy of TKT-A with another hash (`834bfd4`); `develop` holds the original (`b0dbc31`). The two lines are `b0dbc31 TKT-A: tune hints of form_a` under "commits promoted" and `[only on uat] 834bfd4 TKT-A: tune hints of form_a`. The check compares hashes (`source..target` must be empty), not subjects or content, so a copy made by a rebase or squash is a commit only on the target.
- NOTHING and BLOCKED exit 1 because the script's contract is "exit 0 only when a pull request can be created": SAFE and REVIEW exit 0. After NOTHING there is nothing to do (go to the config push). After BLOCKED nobody uses a rebase and fast-forward: review the difference with the owner, or merge without fast-forward knowing the histories stay different. After REVIEW the person decides whether the other tickets may come along.
- Step 3: no ticket list: SAFE (2 promoted; with no list, no commit counts as "other"); `--tickets TKT-B`: REVIEW (the TKT-C commit is marked `[other ticket]`); `--tickets TKT-B,TKT-C`: SAFE. The ticket list is the third clause (after BLOCKED and NOTHING), and only matters when a list is given. All three exit 0.
- Step 4: the merge commit exists on `uat` only: `commits only on uat: 1 (must be 0)`, `commits promoted: 0`, `[only on uat] 89f6253 Merge develop into uat`, BLOCKED, exit 1. After `git merge develop uat` (a fast-forward of `develop` to the merge commit: the back-merge) both heads are `89f6253`, the verdict is NOTHING, exit 1.
- Step 5: `git ff develop uat` is refused with exit 1: "cannot fast-forward 'develop' to 'uat': 'develop' has commits 'uat' lacks"; `git ff uat develop` works ("uat fast-forwarded to f3c00ae (develop)").

### Exercise 2 (SIMULATION)

- Step 1, `parity envs dev uat`: items only in `dev` (the two feature configs of `form_c`); a profile that differs (`form_b.profile_v1`, keys `hints` and `needs_code`: TKT-C is not in `uat`); a feature config that differs (`c1#form_b|*#extraction`, key `timeout_s`: the hand edit in `dev`); and different code support (`dev` has `validator_hints_v2`, `uat` does not). Exit 1. `parity git --env prod --ref main`: one differing feature config, `c2#form_x|*#extraction`, key `timeout_s`; exit 1. Git could never explain the two hand edits (`dev`'s `timeout_s` and `prod`'s `timeout_s`): they are not in any commit; the other differences are explained by the branches.
- Step 2: the profile dry run lists one put, with a 51-character payload preview; the feature dry run without `--filter` found 8 feature configs (4 forms of 2 items: `form_a`, `form_b`, `form_c` under `c1` and `form_x` under `c2`); the change needs 2. Both exit 0. The first backup holds 0 items in each table (the form is new, so the backup cannot restore it); the second holds 1 profile item. The diff lists `only_right: ['form_c.profile_v1']` and exits 1: "differences found", which is what you expect after a push.
- Step 3: `parity check --compare-local` passes (`PASSED - item valid`, "59 chars, 3 keys", "matches local file", exit 0): the item exists and equals the file, and the check covers the profile only. The lenient `--mode local` job passes (exit 0): it reads the files of the checkout, where the feature configs exist. The strict service job fails (exit 1): "feature config missing: c1#form_c|*#extraction" and "... |*#validation". The only red line is the only one that behaves like a user. The local job tells you the files are consistent; it does not tell you what the environment holds.
- Step 4: the scoped feature push uploads 2 items and exits 0; the job then passes (exit 0).
- Step 5: `--filter c1#nothing`: "No feature config files found - nothing to upload." and exit 1 in the demo; the real `init_feature_config.py` prints the same kind of line and exits 0, so a typo in a real filter does not fail. `--profile-id nope`: "Bundled profile not found: bundled_profiles/nope.json", exit 1 (the real script raises an exception, also exit 1).

### Exercise 3 (SIMULATION)

- Step 1: step 2 refuses ("checkout is 'develop', the branch for uat is 'uat'"), exit 1. Step 2 of the exercise: no `--filter`: refused at step 3 ("--filter missing: the real feature script would then push every folder"); `--login prod`: refused at step 1 ("the exported login is 'prod' but you named 'uat'"); TKT-C: refused at step 4 ("the profile needs code 'validator_hints_v2' which uat does not run yet (deploy code first)"). All exit 1, nothing written.
- Step 3: with one uncommitted edit both commands refuse at step 2 ("the checkout has 1 uncommitted edit(s)", `uncommitted=1`), exit 1: step 2 refuses before the scope is looked at, so the missing `--profile-id` is not even reported. Fix the first error, and the next one shows.
- Dry run of TKT-B: `new=3 changed=0 unchanged=0` (`form_c.profile_v1` and the two feature configs), exit 0 (nothing written). Confirmed: backup `profiles=0 features=0` (a new form), push 3 items, read-back `keys touched=3 expected=3`, job runs, `PUSHED AND VERIFIED`. TKT-C: `new=0 changed=1 unchanged=2`; backup `profiles=1 features=2`; `keys touched=1 expected=1`. "Unchanged" tells the approver that the two feature configs of `form_b` are not part of the change.
- Step 8 compares the keys that the before/after backups say were touched with the keys of the dry-run diff, and also each stored item with the file of the checkout. A change by another writer to an unrelated item would be reported as "UNEXPECTED keys changed (another writer, or the filter was wider than meant)" and step 8 would FAIL. A second writer who changes an item the push overwrites anyway is not detectable (it is shown as your change); the demo says so in its limits.
- `parity git --env uat --ref uat`: IDENTICAL (4 profiles, 8 feature configs, exit 0). `parity envs dev uat`: one difference, `c1#form_b|*#extraction`, key `timeout_s`, exit 1: the hand edit in `dev`, which git and `uat` do not know.
- Last question: any answer that keeps the approval (step 5's diff) and the decision to push with a person; the wrapper only refuses, prints and records. The wrapper's last line says "evidence for the owner's decision, not approval".

### Exercise 4 (SIMULATION)

- Step 1: the first rollback refuses ("the backup is from 'uat' but the login is 'dev'"), exit 1; a backup belongs to one environment. The dry run without `--post` prints "stale check: NOT POSSIBLE (no --post folder): a later change by someone else would be overwritten silently". Both dry runs list 3 leftovers (`form_c.profile_v1`, `c1#form_c|*#extraction`, `c1#form_c|*#validation`), say "backup holds 0 item(s)" and exit 1.
- Step 2: the confirmed restore ends `RESTORED WITH LEFTOVERS: 3 item(s) the backup cannot remove. The old state is NOT fully back.`, exit 1, and the job passes (exit 0): the new form is still live. After `--delete-leftovers`: "manual step: removed 3 leftover item(s) with the raw cloud CLI (stand-in)", `RESTORED CLEAN`, exit 0; the job now fails (exit 1) with "profile item 'form_c.profile_v1' is missing" and the two missing feature configs, as it should: the old state is back.
- Step 3: the restore puts back `form_b.profile_v1` (1 would change, 2 already equal), stale check 0, leftovers 0, `RESTORED CLEAN`, exit 0. The audit then reports differences because the branch `uat` contains TKT-B and TKT-C and `uat` now holds neither (`profiles: git has 4, uat has 3`; `form_c.profile_v1` and two feature configs only in git; `form_b.profile_v1` differing in `hints` and `needs_code`), exit 1. It is not a failure: after a rollback the environment is meant to differ from the branch, which is why the way back must also say what happens to the branch (a revert pull request, page 7).
- Step 4: the naive restore (no `--post`) prints `RESTORED CLEAN` and has put the old hints back: "hints now: 'hint set 2' - the other writer's change is gone and nothing said so". The guarded one prints "1 item(s) changed since the push: form_a.profile_v1" and `REFUSED: the backup is stale for the items above (restoring would overwrite later changes). Nothing was written.`; the hints stay 'hint set 5 (other ticket)'. The input that made it possible is the read-back ("after") folder of the same push, given with `--post`.
- The question for DevOps: how does the release kit's restore treat items that are not in the backup, and how is a stale backup detected?

### Exercise 5 (SIMULATION)

- Step 1: `pass`: `d_AA` = 1.50 % (6 of 400), `d_PU` = 2.25 % (mean of 9, 9, 9), allowance 2.50 %, UAT cells stable-correct 394, unstable 6, flips 6 against a limit of `ceil(0.015 x 394)` = 6, all three clauses hold on form_a and form_b is calm: `GATE RESULT: PASS`, exit 0.
- Step 2: `d_AA` = 8/400 = 2.00 %, `d_PU` = 12/400 = 3.00 %, allowance = 2.00 + max(1.00, 0.50) = 3.00 %, so clause 1 holds on the boundary (`<=`), and the flip limit is `ceil(0.02 x 385)` = `ceil(7.7)` = 8. The tool prints exactly that. Its last line, "with d_AA = 6 cells, at most 9 cells can be unstable", is a fixed sentence about the page 5 example; it does not follow your `--daa-cells`, so it is not true for these inputs (a demo oddity). The exit code is 0.
- Step 3: `--dpu-cells 10` (2.50 %): holds; `--dpu-cells 11` (2.75 %): FAILS (allowance 2.50 %). With `--daa-cells 0`: allowance 1.00 % (the `max(1 pp, 2 cells)` term alone), `d_PU` 2.25 % fails, and the flip limit is 0. `--stable 300`: flip limit `ceil(0.015 x 300)` = 5. All four exit 0, because the worked example always does; read its text, not its exit code.
- Step 4: `confirmed_flip`: clause 2 FAILS (1 confirmed-field flip) although `d_PU` is 0.75 % and the flips are 1 of 6 allowed; "RECHECK: send that document twice more to production before any rollback discussion (agent rule)"; FAIL, exit 1. `drift`: clauses 1 and 3 FAIL (`d_PU` 10.50 % against 2.50 %; 40 flips against a limit of 6); FAIL, exit 1. `lenient_noise`: 20 stable cells flipped to wrong; `d_AA` 15.00 % widens the allowance to 16.00 % and the flip limit to 51, so all clauses hold: PASS, exit 0. This is the leniency page 5 describes: the band is the maximum of the UAT repeats' disagreement, the comparison is a mean. `two_repeats`: `UNDECIDED: 2 UAT repeat(s): fewer than 3, the noise band cannot be measured`, exit 3.
- Step 5: `ERROR: unknown scenario 'nope' (choose from: pass, confirmed_flip, drift, lenient_noise, no_repeats_signal, two_repeats)`, exit 2: usage, never a verdict.
- Not covered by the tool (any three): dataset pinning (newest frozen version, ground-truth hash), repeats with distinct job ids, the production baseline taken before the code deploy, the policy scorer, the run inventory, the user's verdict, the Jira steps.

---

Related: [[9. Live Demo: The Release Gate Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix D: Release Gate Catalogue]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[Appendix E: Environment and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]
