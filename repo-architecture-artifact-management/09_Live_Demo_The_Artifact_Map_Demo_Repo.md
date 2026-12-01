# 9. Live Demo: The Artifact Map Demo Repo

Navigation: Previous: [[8. Case Studies: Incidents That Shaped the Layout]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]

---

**Time:** 10 minutes (4 minutes for the core path, see "The 4-minute version").
**Say this:** "Everything we talked about is one folder of Python scripts and a fake workspace. I will break the workspace on purpose, one thing at a time, and you will see which check notices, what it says, and how we repair it. Nothing here is real data."

> Before presenting: everything in the demo repo is synthetic. All values in the demo output are SIMULATION: synthetic and invented. Folder names, vendors, ids and hashes are invented, and the plants happen in a copy under `/tmp`, so the demo workspace stays clean. Details of the repo, and how it maps to the production tools, are in [[Appendix H: Demo Repo Location and Mapping to Production]]. Every command and every line of output on this page was run for this page, with `--today 2026-11-26`.

## What the demo is

A small toolkit (Python 3 standard library only, no network, no packages) that makes the idea of [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] runnable. It has five checks, one runner, and a tool that breaks things on purpose:

| Tool | Job | Section in this series |
|---|---|---|
| `tools/check_mirror.py` | Service originals against their mirror, byte for byte (SHA-256) | [[5. One Source of Truth and Drift Checks]] |
| `tools/check_project_copies.py` | Project config copies against their owner files and the registry hashes | [[5. One Source of Truth and Drift Checks]] |
| `tools/check_workspace_map.py` | The workspace map against the real folder tree | [[3. The Four Boxes]] |
| `tools/check_privacy.py` | Tracked files only: ids, keys, tickets, document values; never prints the value | [[7. Privacy by Layout]] |
| `tools/check_docs.py` | Page freshness and dead path references | [[5. One Source of Truth and Drift Checks]] |
| `tools/run_health_checks.py` | Runs the five, prints one table; `--pre-commit` runs the cheap three | [[5. One Source of Truth and Drift Checks]] |
| `tools/plant.py` | Copies the workspace and injects one named fault into the copy | this page |

The full list of options and exit codes is in [[Appendix C: Command Reference]].

## The synthetic workspace

`demo_workspace/` is a miniature of the real layout: four boxes, a docs folder, and a map. It has 37 files. By the rules in `.demo_gitignore`, 31 are tracked and 6 are local only.

```
demo_workspace/
  .workspace-map.json                  the map: owner, status, git flag, last_verified
  .demo_gitignore                      decides what counts as "tracked"
  .local/document_values.txt           ignored: synthetic "document values" for the privacy check
  service_layer/                       BOX 1: originals (owner: service team)
    profiles/                            invoice_profile.json, receipt_profile.json
    feature_configs/                     features.json, limits.json
  experiment_layer/                    BOX 2: experiments (owner: evaluation team)
    config/
      profiles/                          MIRROR of service_layer/profiles (derived)
      feature_configs/                   MIRROR of service_layer/feature_configs (derived)
      forms/invoice_form.json            editable owner
      policies/                          promotion_policy.json, retry_policy.json (editable owners)
    datasets/invoice_set/
      manifest.json                      tracked
      ground_truth.csv, inputs/          ignored (contents stay local)
    tests/README.md
  project_layer/                       BOX 3: projects and cases (owner: project leads)
    projects/invoice_project/
      registry.json                      which copy came from which owner, with hashes
      bugfix_profile.example.json        tracked template (the real profile is ignored)
      config/                            COPIES of a form and a policy (derived)
      cases/_templates/case.template.json   tracked
      cases/CASE-001/case.json           ignored (a case folder is local only)
      knowledge/README.md                tracked
      knowledge/notes.md                 ignored
  analysis_layer/                      BOX 4: reports (owner: analysis team)
    reports/README.md                    tracked
    reports/summary_2026-11.md           ignored
  docs/                                guide pages with last_reviewed front matter
    README.md, troubleshooting.md
    guide/where_things_live.md, change_a_profile.md, session_end_checklist.md
```

Read it with the audience as a chain of copies: `service_layer/profiles` is the original, `experiment_layer/config/profiles` is its mirror, and `invoice_project/config` holds copies of the forms and policies that live under `experiment_layer/config`. Every derived copy has a checker. The six ignored files are exactly the kind of thing that must never reach git.

```mermaid
flowchart LR
  P[plant.py: copy the workspace, inject one fault] --> R[run_health_checks.py on the copy]
  R --> Q{Which row fails?}
  Q --> F[Read file, rule and Fix hint]
  F --> X[Repair: edit the owner, or run the check with --write]
  X --> R2[Run again: OVERALL PASS]
```

## Setup (30 seconds)

From the `artifact_map_demo/` folder, remove leftovers of an earlier run (`plant.py` refuses a folder that is not empty) and look at the list of faults:

```
rm -rf /tmp/ws_drift /tmp/ws_leak /tmp/ws_stale /tmp/ws_orphan /tmp/ws_blind
python3 tools/plant.py --list
```

Expected: ten lines, one per fault, each with the check that should catch it, for example `drift   edit a mirror file by hand  [check_mirror.py]`.

## Moment 1: the clean pass (1 minute)

```
$ python3 tools/run_health_checks.py --today 2026-11-26
Health checks (full) workspace=demo_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

OVERALL: PASS
```

Exit code 0. Always pass `--today 2026-11-26`: two checks compare dates with today, and the demo pages were last reviewed on 2026-11-20. Without it, the clean workspace itself starts failing the freshness rule after 2026-12-20.

**Say:** "Five checks, five rows, all green. This is the baseline. From here I only change one thing at a time."

**What it teaches.** A health check is one command and one table. The five rows are the five kinds of mistakes from [[1. Why a Multi-Component Repo Feels Overwhelming]]: duplicated config, copies, an unowned folder, leaked data, a stale page.

## Moment 2: drift in the mirror (2.5 minutes)

Plant the fault in a copy. Somebody edited the mirror file by hand instead of the original.

```
$ python3 tools/plant.py drift --out /tmp/ws_drift
Planted 'drift' in a copy: /private/tmp/ws_drift
Expected to be caught by: check_mirror.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
```

On macOS `/tmp` is a link to `/private/tmp`, which is why the first line shows `/private/tmp`. Now run the health check on the copy:

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
Health checks (full) workspace=ws_drift today=2026-11-26
check           result    problems
mirror          BLOCKED   1
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

--- mirror ---
[CHANGED] experiment_layer/config/profiles/invoice_profile.json: rule=mirror-equals-original: sha256 9c37a88d9890 (mirror) != a3e2f95d3709 (original). Fix: never edit the mirror; change the original in service_layer/profiles, then run `python3 tools/check_mirror.py --write` after the original is correct.

OVERALL: FAIL
```

Exit code 1. Only one row fails. The line names the file, the rule, both hashes (the first 12 characters of SHA-256 of the file) and the fix. Now repair it. The mirror is derived, so refresh it from the original:

```
$ python3 tools/check_mirror.py --workspace /tmp/ws_drift --write
[WRITE] experiment_layer/config/profiles/invoice_profile.json
PASS
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
Health checks (full) workspace=ws_drift today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

OVERALL: PASS
```

**Say:** "The tool did not guess which side was right. It said: the original wins, the mirror is derived. If the hand edit was actually the correct change, the fix is to make it in the original and then refresh. `--write` only ever overwrites the mirror."

**What it teaches.** Drift is loud, and the message carries the rule. The repair direction is built into the layout: owner to copy, never the other way. This is the mirror chain of page 5 in 30 seconds. In production the same pair is `sync_ocr_aws_config_mirror.py` (see [[Appendix C: Command Reference]]).

## Moment 3: the leak that is never printed (2 minutes)

Plant a debug note in a tracked doc: a UUID and a ticket-like id on one line.

```
$ python3 tools/plant.py leak --out /tmp/ws_leak
Planted 'leak' in a copy: /private/tmp/ws_leak
Expected to be caught by: check_privacy.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_leak --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_leak --today 2026-11-26
Health checks (full) workspace=ws_leak today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         FAIL      2
docs            PASS      0

--- privacy ---
[PRIVACY] docs/troubleshooting.md:15: rule=uuid: value=[masked, 36 chars]. Fix: remove the id; ids belong in local case files, tracked files keep only counts or hashes.
[PRIVACY] docs/troubleshooting.md:15: rule=ticket-id: value=[masked, 8 chars]. Fix: remove the ticket id; tracked docs describe the lesson, the ticket stays in the local case.

OVERALL: FAIL
```

Exit code 1. Point at three things: two rules fired on one line; the report gives file, line, rule and length; the value itself appears nowhere. Ask the audience: "What would have happened if this report printed the value?" (The log, the chat or the CI output would become a second leak.)

**Say:** "The check scans only tracked files. The case folders, the dataset contents and the local list of document values are ignored on purpose; they may hold such things locally. The privacy rule is not 'be careful', it is 'tracked files hold counts, hashes and ids that are not secret'."

**What it teaches.** [[7. Privacy by Layout]] in action: the layout decides what is scanned, and the scanner is built so that it cannot repeat what it finds. The demo has no counterpart for this scanner in the production workspace (see [[Appendix H: Demo Repo Location and Mapping to Production]]).

## Moment 4: the stale page (1 minute)

```
$ python3 tools/plant.py stale-doc --out /tmp/ws_stale
Planted 'stale-doc' in a copy: /private/tmp/ws_stale
Expected to be caught by: check_docs.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_stale --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_stale --today 2026-11-26
Health checks (full) workspace=ws_stale today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            FAIL      1

--- docs ---
[DOCS] docs/guide/where_things_live.md: rule=freshness: last_reviewed 2026-08-01 is 117 days old (limit 30). Fix: re-read the page, correct it, then set last_reviewed to today.

OVERALL: FAIL
```

**Say:** "A page that nobody re-read for a month is treated as unverified. The fix is to read it against the repository, not to change the date or the limit."

**What it teaches.** Freshness is a rule, not a hope. The check also finds dead references: a backticked path in a page that does not exist is reported with its line number (fault `dead-ref`, used in [[Appendix F: Demo Repo Exercise]]).

## Moment 5: the folder nobody owns (1 minute)

```
$ python3 tools/plant.py unregistered-folder --out /tmp/ws_orphan
Planted 'unregistered-folder' in a copy: /private/tmp/ws_orphan
Expected to be caught by: check_workspace_map.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_orphan --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/ws_orphan --today 2026-11-26
Health checks (full) workspace=ws_orphan today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   FAIL      1
privacy         PASS      0
docs            PASS      0

--- workspace-map ---
[MAP] scratch_experiments: rule=no-unregistered-folder: top-level folder has no map entry (no owner). Fix: register it in .workspace-map.json, or move or delete it.

OVERALL: FAIL
```

**Say:** "A quick experiment left a folder at the top. Nothing is wrong with the files, but nobody owns the folder. The map is the single place that says what every folder is for. If it is not in the map, it is not in the workspace."

**What it teaches.** "One owner" is checkable. The same check fails when an entry has an empty owner, when a registered folder is gone, and when a folder flagged `ignored` would actually be tracked.

## Moment 6: what the pre-commit hook cannot see (2 minutes)

This is the most important moment. First, the cheap subset on the leak from moment 3:

```
$ python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ws_leak --today 2026-11-26
Health checks (pre-commit subset) workspace=ws_leak today=2026-11-26
check           result    problems
workspace-map   PASS      0
privacy         FAIL      2
docs            PASS      0

--- privacy ---
[PRIVACY] docs/troubleshooting.md:15: rule=uuid: value=[masked, 36 chars]. Fix: remove the id; ids belong in local case files, tracked files keep only counts or hashes.
[PRIVACY] docs/troubleshooting.md:15: rule=ticket-id: value=[masked, 8 chars]. Fix: remove the ticket id; tracked docs describe the lesson, the ticket stays in the local case.

Not run by --pre-commit: mirror, project-copies. They compare whole trees; run the full check (without --pre-commit) before you push. The production hook also leaves out the test suites and the config sync check.

OVERALL: FAIL
```

Exit code 1: the commit would be blocked. Now plant a fresh drift (do not reuse `/tmp/ws_drift`, you repaired it in moment 2) and run the same subset:

```
$ python3 tools/plant.py drift --out /tmp/ws_blind
Planted 'drift' in a copy: /private/tmp/ws_blind
Expected to be caught by: check_mirror.py
Try: python3 tools/run_health_checks.py --workspace /tmp/ws_blind --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ws_blind --today 2026-11-26
Health checks (pre-commit subset) workspace=ws_blind today=2026-11-26
check           result    problems
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

Not run by --pre-commit: mirror, project-copies. They compare whole trees; run the full check (without --pre-commit) before you push. The production hook also leaves out the test suites and the config sync check.

OVERALL: PASS
```

Exit code 0. The same drift that the full check blocked in moment 2 passes here. The commit goes through.

**Say:** "The hook is the fast net. It runs on every commit, so it only runs the cheap checks. It catches the leak, and it misses the drift. That is not a bug in the demo; it is a trade-off. So we need a second gate: the full check before a push or a release. And we have to be honest that the production hook has the same blind spot: it runs the docs check, the map check and the case validation, and not the config sync check or the test suites."

**What it teaches.**

| Fault | Pre-commit subset | Full check |
|---|---|---|
| Leak (UUID, ticket id, value) | Blocks | Blocks |
| Stale page, dead reference | Blocks | Blocks |
| Unregistered folder, missing owner | Blocks | Blocks |
| Mirror drift | Passes | Blocks (`mirror`) |
| Project copy drift | Passes | Blocks (`project-copies`) |

A green commit is not a green release. Which check covers the blind spot, and where it should run, is Exercise 5 in [[Appendix F: Demo Repo Exercise]]. The trade-offs of the real hook are in [[5. One Source of Truth and Drift Checks]] and [[8. Case Studies: Incidents That Shaped the Layout]].

## How to run it live in 10 minutes

| Minute | Step | Command (from `artifact_map_demo/`) |
|---|---|---|
| 0:00 | Show the tree, run setup | `rm -rf /tmp/ws_drift ...`, `python3 tools/plant.py --list` |
| 0:30 | Moment 1: clean pass | `python3 tools/run_health_checks.py --today 2026-11-26` |
| 1:30 | Moment 2: drift, then repair | `plant.py drift`, health check, `check_mirror.py --write` |
| 4:00 | Moment 3: leak, masked | `plant.py leak`, health check |
| 6:00 | Moment 4 and 5: stale page, orphan folder | `plant.py stale-doc`, `plant.py unregistered-folder`, health check each |
| 8:00 | Moment 6: the blind spot | `--pre-commit` on the leak copy and on a fresh drift copy |
| 10:00 | Close | Ask: "which check would have caught your last surprise?" |

Rehearse once. Use a large terminal font. Type the commands, do not paste a script: the audience reads the table while you type. Keep `EXPECTED_OUTPUT.md` open on a second screen. It holds the output of every command, captured by `tools/capture_expected.py`, and a test fails if it is out of date.

### The 4-minute version

For the core path: Moment 2 (drift and repair), Moment 3 (the masked leak), and Moment 6 (the blind spot). Skip the clean pass, say "all green" and go straight to the drift. Plant both copies before you start so you only run the checks.

## If something goes wrong on stage

| What you see | Cause | What to do |
|---|---|---|
| `error: --out already exists and is not empty: /private/tmp/ws_drift` (exit 2) | A copy from an earlier run is still there | `rm -rf /tmp/ws_drift` and plant again, or use another folder name |
| `can't open file ... tools/run_health_checks.py` | You are not in `artifact_map_demo/` | `cd` into it. The tools also run from `tools/`, but the `tools/...` commands on this page assume the demo root |
| `error: workspace folder not found: ...` (exit 2) | The `--workspace` path is wrong, or the plant did not run | Run `plant.py` first, check the path |
| `argument --today: expected YYYY-MM-DD` (exit 2) | A date such as `26-11-2026` | Use `2026-11-26` |
| Unexpected `[DOCS]` freshness lines in the clean workspace | You left out `--today`, and the real date is past 2026-12-20 | Add `--today 2026-11-26`. This is the most likely failure after the date of this page |
| The first line shows `/private/tmp/...` instead of `/tmp/...` | macOS resolves the link | Say so; it is the same folder |
| Hashes differ from the page | You edited a file in `demo_workspace/` | Re-copy the demo folder. The plants never modify `demo_workspace/` themselves |
| The blind-spot moment is unconvincing: the subset passes, but so does the full check | You ran it on `/tmp/ws_drift`, which you already repaired in moment 2 | Plant a fresh `/tmp/ws_blind` with `drift` and run the subset on it, then the full check |
| Something else breaks | Unknown | `python3 -m unittest discover -s tests` (53 tests, about 15 seconds). If it passes, the demo is fine and the problem is the command. If you are out of time, show `EXPECTED_OUTPUT.md` and continue |

Never fix a demo failure by editing the check. The point of the demo is that the checks are right and the workspace is wrong.

## Lessons

- A health check is one command and one table; each row is one kind of mistake.
- The message carries the file, the rule, the fix and the direction of repair. A tool that says "mismatch" without the direction creates arguments.
- A privacy scanner must be unable to repeat what it finds.
- The fast hook and the full check are different gates. Say which one a green result belongs to.

## Takeaways

1. Break one thing at a time, in a copy, and watch which row of the table fails.
2. Mirror and copy drift are repaired from the owner with `--write`, never the other way around.
3. The report names file, line and rule, never the value.
4. A folder without a map entry has no owner, and the check says so.
5. The pre-commit subset passes a drift that the full check blocks. Run the full check before you push.

---

Related: [[5. One Source of Truth and Drift Checks]] | [[7. Privacy by Layout]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[8. Case Studies: Incidents That Shaped the Layout]] | [[Home]] | Next: [[10. Minimum Version You Can Adopt Tomorrow]]
