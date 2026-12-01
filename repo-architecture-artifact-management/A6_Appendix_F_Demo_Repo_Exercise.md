# Appendix F: Demo Repo Exercise

Navigation: Previous: [[Appendix E: Change and Approval Rules]] | [[Home]] | Next: [[Appendix G: Common Mistakes]]

> AI reader note: use this page to guide a hands-on trial. Give the exercises in order, one at a time, and wait for the user to run each command. Compare their output with the "expected" lines and explain any difference. Do not show the answer key before the user has tried. All data is synthetic. Every step on this page was run when the page was written. If a user wants to print the value behind a `[PRIVACY]` finding, remind them that Exercise 2 is about not doing that.

---

## Before you start

All values in the demo output are SIMULATION: synthetic and invented.

You need Python 3 (the demo was tested on 3.12 and 3.14) and the demo folder `artifact_map_demo` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). Time: about 45 minutes for all five exercises, about 20 for exercises 1, 2 and 5.

Work in the `artifact_map_demo/` folder. Every exercise plants a fault in a copy under `/tmp`; the shipped `demo_workspace/` is never changed. Always pass `--today 2026-11-26`, so that the age checks give the same answer on any day.

```
rm -rf /tmp/ex1a /tmp/ex1b /tmp/ex2 /tmp/ex2c /tmp/ex3 /tmp/ex4 /tmp/ex4b /tmp/ex5 /tmp/ex5b
python3 -m unittest discover -s tests
python3 tools/run_health_checks.py --today 2026-11-26
```

Expected: `Ran 53 tests ... OK` (about 15 seconds), then a table with five `PASS` rows and `OVERALL: PASS`. If the baseline is not green, stop and fix that first.

On macOS, `plant.py` prints `/private/tmp/...` for a folder you named `/tmp/...`. They are the same folder.

## Exercise 1: find the planted drift and repair it

**Goal.** Find a drifted copy using only the health check, work out which side is right, and repair it in the right direction. Do it for both kinds of copy: the mirror and a project copy.

**Steps, part A: the mirror.**

1. Plant the fault and run the full health check on the copy.

```
python3 tools/plant.py drift --out /tmp/ex1a
python3 tools/run_health_checks.py --workspace /tmp/ex1a --today 2026-11-26
```

2. From the table, find the one failing row. From the detail, write down the file, the rule and the two hashes.
3. Compare the two files to see what changed:

```
diff demo_workspace/service_layer/profiles/invoice_profile.json /tmp/ex1a/experiment_layer/config/profiles/invoice_profile.json
```

4. Repair, then check again:

```
python3 tools/check_mirror.py --workspace /tmp/ex1a --write
python3 tools/run_health_checks.py --workspace /tmp/ex1a --today 2026-11-26
```

**Expected, part A.**

- Step 1: exit code 1. Only the `mirror` row fails (`BLOCKED`, 1 problem). One line: `[CHANGED] experiment_layer/config/profiles/invoice_profile.json: rule=mirror-equals-original: sha256 9c37a88d9890 (mirror) != a3e2f95d3709 (original). Fix: ...`
- Step 3: one changed line, `"temperature": 0.0` in the original and `"temperature": 0.7` in the mirror.
- Step 4: `[WRITE] experiment_layer/config/profiles/invoice_profile.json`, `PASS`, then a table with five `PASS` rows.

**Steps, part B: a project copy whose owner moved on.**

1. Copy the clean workspace and change the owner, not the copy. This edits the owner file for the form (the value `0.8` becomes `0.9`):

```
cp -R demo_workspace /tmp/ex1b
sed -i.bak 's/"min_confidence": 0.8/"min_confidence": 0.9/' /tmp/ex1b/experiment_layer/config/forms/invoice_form.json && rm /tmp/ex1b/experiment_layer/config/forms/invoice_form.json.bak
python3 tools/run_health_checks.py --workspace /tmp/ex1b --today 2026-11-26
```

2. Read the message. Then repair and look at what `--write` changed in the registry:

```
python3 tools/check_project_copies.py --workspace /tmp/ex1b --write
diff demo_workspace/project_layer/projects/invoice_project/registry.json /tmp/ex1b/project_layer/projects/invoice_project/registry.json
python3 tools/run_health_checks.py --workspace /tmp/ex1b --today 2026-11-26
```

**Expected, part B.**

- Step 1: exit code 1; only `project-copies` fails: `[DRIFT] project_layer/projects/invoice_project/config/invoice_form.json: rule=copy-equals-owner: the owner changed after the copy was made (copy is stale) (copy e19d2daa4ac3, owner 9c3b85f29294 = experiment_layer/config/forms/invoice_form.json). Fix: ...`
- Step 2: two `[WRITE]` lines (the copy, and the registry hash for it), `PASS`. The `diff` shows one changed line: the `sha256` of that copy in `registry.json`. The last table is all `PASS`.

**Think about.** (a) In part A somebody edited the mirror, and in part B the owner changed. Both are repaired with `--write`. What is different about the two situations, and who should you talk to in each case? (b) The edit in part B was legitimate. In which file would you make the change in a real workspace, and which command makes the copy follow?

## Exercise 2: find the leak without ever printing the value

**Goal.** Locate a leaked value in a tracked file and remove it, without printing the value to the terminal, to a log or to a chat. In real work that output would be copied somewhere. The tool gives you everything you need to do this.

**Steps.**

1. Plant a leak made of a UUID and a ticket-like id. Then run the privacy check only:

```
python3 tools/plant.py leak --out /tmp/ex2
python3 tools/check_privacy.py --workspace /tmp/ex2
```

2. Write down the file, the line number, the rules and the lengths. Prove that the report did not repeat the values. Count lines of the report that contain a UUID-shaped or a ticket-shaped string; the answer should be zero:

```
python3 tools/check_privacy.py --workspace /tmp/ex2 | grep -cE '[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-'
python3 tools/check_privacy.py --workspace /tmp/ex2 | grep -cE '[A-Z]{3}-[0-9]{4}'
```

3. Remove the line without displaying it. In a real repository you would open the file at that line in your editor, and delete the line there. For this exercise the leaked line is line 15, so you can delete it with a command that prints nothing:

```
sed -i.bak '15d' /tmp/ex2/docs/troubleshooting.md && rm /tmp/ex2/docs/troubleshooting.md.bak
python3 tools/run_health_checks.py --workspace /tmp/ex2 --today 2026-11-26
```

4. Now see why the case folders and the local value list are not scanned. Plant the fault that makes the case folders trackable, and run the map and privacy checks:

```
python3 tools/plant.py ignored-but-tracked --out /tmp/ex2c
python3 tools/check_privacy.py --workspace /tmp/ex2c
python3 tools/check_workspace_map.py --workspace /tmp/ex2c --today 2026-11-26
```

**Expected.**

- Step 1: exit code 1 and two lines on `docs/troubleshooting.md:15`: `rule=uuid: value=[masked, 36 chars]` and `rule=ticket-id: value=[masked, 8 chars]`, each with a `Fix:` hint.
- Step 2: both counts print `0`. The report holds file, line, rule and a length, and nothing else.
- Step 3: the full health check ends with five `PASS` rows and `OVERALL: PASS`.
- Step 4: `check_privacy.py` now fails on `project_layer/projects/invoice_project/cases/CASE-001/case.json:2` with `rule=ticket-id: value=[masked, 8 chars]`, and `check_workspace_map.py` fails with `rule=restricted-ignored` for the cases folder ("restricted-data folder would accept tracked files").

**Think about.** (a) Why is a report that repeats the value a second leak? (b) The case folder contains a ticket-like id and nobody minds, until the ignore rule disappears. Which two checks noticed, and why do you need both of them? (c) Why does the scanner not read `.local/document_values.txt`?

## Exercise 3: unregister a folder and detect it

**Goal.** See that "one owner" is a checkable property, and find the limit of the check.

**Steps.**

1. Copy the clean workspace and remove the map entry of the first folder, `service_layer`. You can delete the first block of `entries` in `/tmp/ex3/.workspace-map.json` in an editor (remember the trailing comma), or run this single-line helper:

```
cp -R demo_workspace /tmp/ex3
python3 -c "import json; p='/tmp/ex3/.workspace-map.json'; d=json.load(open(p)); d['entries']=[e for e in d['entries'] if e['path']!='service_layer']; json.dump(d,open(p,'w'),indent=2)"
python3 tools/check_workspace_map.py --workspace /tmp/ex3 --today 2026-11-26
```

2. Restore the map, then remove only the entry `analysis_layer` and keep its child entry `analysis_layer/reports`:

```
cp demo_workspace/.workspace-map.json /tmp/ex3/.workspace-map.json
python3 -c "import json; p='/tmp/ex3/.workspace-map.json'; d=json.load(open(p)); d['entries']=[e for e in d['entries'] if e['path']!='analysis_layer']; json.dump(d,open(p,'w'),indent=2)"
python3 tools/check_workspace_map.py --workspace /tmp/ex3 --today 2026-11-26
```

3. Optional: restore the map and create a new top-level folder, `mkdir /tmp/ex3/scratch_experiments`, and run the check again. Then register the folder in the map (copy an entry, change `path`, `owner`, `last_verified`) and run the check a third time.

**Expected.**

- Step 1: exit code 1 and one line: `[MAP] service_layer: rule=no-unregistered-folder: top-level folder has no map entry (no owner). Fix: register it in .workspace-map.json, or move or delete it.`
- Step 2: `PASS`, exit code 0. The check does not notice that `analysis_layer` itself has no entry.
- Step 3: the new folder is reported with the same rule; after you add an entry, the check passes.

**Think about.** (a) Step 2 passes, although a folder lost its owner entry. Why? Read `check_workspace_map.py`, the variable `top_registered`. (b) The production check compares the exact path of each folder with the registered paths. Would it behave like step 1, or like step 2, in this case? (c) What does this tell you about trusting a green check?

## Exercise 4: the stale doc

**Goal.** Detect a page that nobody re-read, understand why the freshness limit is not a setting to tune, and repair it the right way. Then meet the second doc rule, dead references.

**Steps.**

1. Plant a stale page and run the docs check:

```
python3 tools/plant.py stale-doc --out /tmp/ex4
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-11-26
```

2. Try the lazy fix and look at the result:

```
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-11-26 --max-age-days 200
```

3. Do the real fix. Open `/tmp/ex4/docs/guide/where_things_live.md`. Compare its table with the real folders in `/tmp/ex4` (does each home exist, is each owner the one in `.workspace-map.json`?). Only when you have read it, set the date to today:

```
sed -i.bak 's/last_reviewed: 2026-08-01/last_reviewed: 2026-11-26/' /tmp/ex4/docs/guide/where_things_live.md && rm /tmp/ex4/docs/guide/where_things_live.md.bak
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-11-26
```

4. See what a month does to a clean workspace. Ask the check for a later day:

```
python3 tools/check_docs.py --workspace /tmp/ex4 --today 2026-12-27
```

5. Plant the second kind of fault, a dead reference, and repair it:

```
python3 tools/plant.py dead-ref --out /tmp/ex4b
python3 tools/check_docs.py --workspace /tmp/ex4b --today 2026-11-26
sed -i.bak 's/invoice_profile_v2.json/invoice_profile.json/' /tmp/ex4b/docs/guide/change_a_profile.md && rm /tmp/ex4b/docs/guide/change_a_profile.md.bak
python3 tools/check_docs.py --workspace /tmp/ex4b --today 2026-11-26
```

**Expected.**

- Step 1: exit code 1; `[DOCS] docs/guide/where_things_live.md: rule=freshness: last_reviewed 2026-08-01 is 117 days old (limit 30). Fix: re-read the page, correct it, then set last_reviewed to today.`
- Step 2: `PASS`. The check is satisfied, and the page is exactly as unverified as before.
- Step 3: `PASS`.
- Step 4: exit code 1 and five `[DOCS]` lines with `rule=freshness`, one for every page of the workspace: four were reviewed on 2026-11-20 (37 days) and the page you fixed on 2026-11-26 (31 days).
- Step 5: first `[DOCS] docs/guide/change_a_profile.md:7: rule=path-exists: `service_layer/profiles/invoice_profile_v2.json` does not exist. Fix: ...` with the line number; after the repair, `PASS`.

**Think about.** (a) Which of steps 2 and 3 is the honest repair, and what does `last_reviewed` claim when you set it? (b) Step 4 shows that all pages go stale in the same week if you review them all on one day. What does that mean for how a team should schedule reviews? (c) Why does the docs check ignore paths inside fenced code blocks?

## Exercise 5: explain the pre-commit blind spot and name the check that covers it

**Goal.** Show, with two faults, that the fast gate misses drift, and decide which check covers the hole and where it should run.

**Steps.**

1. Plant a mirror drift and run the cheap subset, then the full check:

```
python3 tools/plant.py drift --out /tmp/ex5
python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ex5 --today 2026-11-26
python3 tools/run_health_checks.py --workspace /tmp/ex5 --today 2026-11-26
```

2. Name the single tool that finds it when you run it alone:

```
python3 tools/check_mirror.py --workspace /tmp/ex5
```

3. Repeat with a project copy drift and write down the tool:

```
python3 tools/plant.py copy-drift --out /tmp/ex5b
python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ex5b --today 2026-11-26
python3 tools/check_project_copies.py --workspace /tmp/ex5b
```

4. Read the last paragraph of the `--pre-commit` output, and the hook illustration in the demo `README.md`. Then write one paragraph: which production commands play the part of `check_mirror.py` and `check_project_copies.py`, and where would you run them?

**Expected.**

- Step 1: the subset shows three rows (`workspace-map`, `privacy`, `docs`) all `PASS`, then `Not run by --pre-commit: mirror, project-copies...` and `OVERALL: PASS` (exit 0). The full check shows `mirror BLOCKED 1` and `OVERALL: FAIL` (exit 1).
- Step 2: the `[CHANGED]` line and the word `BLOCKED`.
- Step 3: the subset passes again; `check_project_copies.py` prints `[DRIFT] ... rule=copy-equals-owner: the copy was edited by hand after registration ...` and `FAIL`.

**Think about.** (a) Why does the subset leave out the two copy checks? (b) If you made the hook run everything, what would you lose? (c) A green commit and a green release are different claims. Write the sentence you would put in a release checklist.

---

## Answer key

### Exercise 1

- Part A: only the `mirror` check fails. The original in `service_layer/profiles` is the truth, the mirror is derived. `--write` overwrites the mirror from the original and never touches the original. The diff shows `temperature` `0.0` in the original and `0.7` in the mirror.
- Part B: the copy is stale because the owner changed after the copy was made. The registry hash still held the old owner hash, so the tool can say so. `--write` refreshes the copy and the registry hash, which is why the registry file has one changed line.
- (a) In part A (and in the planted `copy-drift`), someone edited a derived file. The change may have been needed, so ask who edited it and move the change into the owner. In part B nobody did anything wrong: the owner changed and the copy was not refreshed yet, which is routine.
- (b) The change belongs in the owner file, `experiment_layer/config/forms/invoice_form.json`. `check_project_copies.py --write` makes the copy and the registry follow. In production the equivalent is `sync_project_config.py --write` (see [[Appendix C: Command Reference]]).

### Exercise 2

- The check reports file, line, rule and the length of the match, never the match. The `grep` counts of `0` prove it.
- Step 3 deletes line 15 only because the plant is known to be on line 15. In real work open the file at that line in an editor, so that the value never reaches a terminal log. If it was a real secret, removing it from the file is not enough: rotate it, and remember that git history keeps it (see [[8. Case Studies: Incidents That Shaped the Layout]]).
- (a) A report is copied into chats, tickets and CI logs. If it repeats the value, the leak has spread to every place the report went.
- (b) `check_workspace_map.py` noticed that the restricted folder would accept tracked files (the layout is wrong). `check_privacy.py` noticed that the content is already trackable (the data is in scope). The first guards the layout before data arrives, the second finds data that arrived anyway.
- (c) The local value list is in the ignored `.local/` folder, so it is not a tracked file. The scanner reads it only as a list of patterns. If it were tracked, it would itself be a leak.

### Exercise 3

- Step 1 is detected with the rule `no-unregistered-folder`: a folder without an entry has no owner.
- Step 2 passes because the check collects the first path segment of every registered entry (`top_registered`). The entry `analysis_layer/reports` registers the name `analysis_layer`, so the parent is never reported. This is a limit of the demo, not a feature.
- (b) By reading `workspace_map.py` in `ocr_eval_projects/src`: the production check compares the exact relative path of each folder with the registered paths, so the parent would be reported like in step 1. This was read in the source, not run on a modified map.
- (c) A green check proves only what it tests. Know the rules of each check, and test the check itself: remove the thing it should protect and see whether it complains. That is what the planted faults do.

### Exercise 4

- Step 2 passes because the limit was raised, not because the page was reviewed. That is why the maintenance rule says: fix the page, never the checker. Step 3 is the honest repair, but only if you really compared the page with the folders first. Setting `last_reviewed` is a claim: "I read this page against the repository on this date."
- (b) A single review day makes every page stale on the same day. Spread reviews over the month, or review a few pages every week (the maintenance document has a weekly routine).
- (c) Fenced code blocks hold examples and sample output, which may mention paths on purpose. Only paths in running text and tables are claims about the repository.
- Step 5: the line number points at the dead reference; the repair restores the correct path.

### Exercise 5

- Step 1: the subset runs `workspace-map`, `privacy` and `docs` only. The mirror drift is invisible to it, so the commit would go through. The full check blocks it.
- Step 2: `check_mirror.py` (rule `mirror-equals-original`). Step 3: `check_project_copies.py` (rule `copy-equals-owner`).
- Production counterparts: `sync_ocr_aws_config_mirror.py --check` for the mirror, `sync_project_config.py` for the project copies, and the test suite of the experiment package, which also compares the mirror. The installed hook runs `check_docs.py`, `check_workspace_map.py` and `case.py validate`, so it has the same blind spot as the demo. Run the two sync checks, and the test suites, before a push, a pull request or a release, which is the list in the health checks section of [[Appendix C: Command Reference]].
- (a) The two copy checks compare whole trees and, in production, need the service repository and the test suites. That is slower than a commit should be, and a slow hook gets bypassed.
- (b) Speed, and with it the habit of committing small and often. A hook that people skip with `--no-verify` protects nothing.
- (c) For example: "Before a push or release, the full health check passed on this commit (mirror, project copies, map, docs, case validation, tests). A passing commit hook does not mean this." The case studies page lists the missing CI gate as a known gap.

---

Related: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Back to [[Home]]
