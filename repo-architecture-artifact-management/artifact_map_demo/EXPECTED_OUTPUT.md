# Expected output

Real output captured by `python3 tools/capture_expected.py` (it runs every command below and writes this file). All commands run from the `artifact_map_demo/` folder with `--today 2026-11-26` so the age checks give the same result on any day. Planted copies live in a temporary folder; the folder is shown as `/tmp/planted_workspace`.

## 1. Clean workspace, full health check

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

## 2. Clean workspace, pre-commit subset

```
$ python3 tools/run_health_checks.py --today 2026-11-26 --pre-commit
Health checks (pre-commit subset) workspace=demo_workspace today=2026-11-26
check           result    problems
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

Not run by --pre-commit: mirror, project-copies. They compare whole trees; run the full check (without --pre-commit) before you push. The production hook also leaves out the test suites and the config sync check.

OVERALL: PASS
```

## 3. Planted fault: drift

The mirror file was edited by hand. Only the mirror check fails, and it prints both hashes and the fix.

```
$ python3 tools/plant.py drift --out /tmp/planted_workspace
Planted 'drift' in a copy: /tmp/planted_workspace
Expected to be caught by: check_mirror.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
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

Repair: the mirror is derived, so refresh it from the original.

```
$ python3 tools/check_mirror.py --workspace /tmp/planted_workspace --write
[WRITE] experiment_layer/config/profiles/invoice_profile.json
PASS
```

## 4. Planted fault: copy-drift

A project config copy was edited. The registry hash still equals the owner, so the tool says the copy was edited by hand.

```
$ python3 tools/plant.py copy-drift --out /tmp/planted_workspace
Planted 'copy-drift' in a copy: /tmp/planted_workspace
Expected to be caught by: check_project_copies.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  FAIL      1
workspace-map   PASS      0
privacy         PASS      0
docs            PASS      0

--- project-copies ---
[DRIFT] project_layer/projects/invoice_project/config/invoice_form.json: rule=copy-equals-owner: the copy was edited by hand after registration (copy 4689c5c8b8f4, owner e19d2daa4ac3 = experiment_layer/config/forms/invoice_form.json). Fix: edit the owner, never the copy, then run `python3 tools/check_project_copies.py --write`.

OVERALL: FAIL
```

Repair: refresh the copy from its owner.

```
$ python3 tools/check_project_copies.py --workspace /tmp/planted_workspace --write
[WRITE] project_layer/projects/invoice_project/config/invoice_form.json
PASS
```

## 5. Planted fault: leak

Two rules fire on one line. The report gives file, line, rule and length, never the value.

```
$ python3 tools/plant.py leak --out /tmp/planted_workspace
Planted 'leak' in a copy: /tmp/planted_workspace
Expected to be caught by: check_privacy.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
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

## 6. Planted fault: leak-value

A document value from the local list was found in a tracked doc. Again the value is masked.

```
$ python3 tools/plant.py leak-value --out /tmp/planted_workspace
Planted 'leak-value' in a copy: /tmp/planted_workspace
Expected to be caught by: check_privacy.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         FAIL      1
docs            PASS      0

--- privacy ---
[PRIVACY] docs/troubleshooting.md:15: rule=document-value: value=[masked, 19 chars]. Fix: remove the value; describe it by field name and count, never by content.

OVERALL: FAIL
```

## 7. Planted fault: stale-doc

A page not reviewed for 117 days. Freshness is a rule, not a hope.

```
$ python3 tools/plant.py stale-doc --out /tmp/planted_workspace
Planted 'stale-doc' in a copy: /tmp/planted_workspace
Expected to be caught by: check_docs.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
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

## 8. Planted fault: dead-ref

A doc points at a file that does not exist. The line number is reported.

```
$ python3 tools/plant.py dead-ref --out /tmp/planted_workspace
Planted 'dead-ref' in a copy: /tmp/planted_workspace
Expected to be caught by: check_docs.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   PASS      0
privacy         PASS      0
docs            FAIL      1

--- docs ---
[DOCS] docs/guide/change_a_profile.md:7: rule=path-exists: `service_layer/profiles/invoice_profile_v2.json` does not exist. Fix: update the reference, or restore the file.

OVERALL: FAIL
```

## 9. Planted fault: unregistered-folder

A folder without a map entry has no owner. The map check names it.

```
$ python3 tools/plant.py unregistered-folder --out /tmp/planted_workspace
Planted 'unregistered-folder' in a copy: /tmp/planted_workspace
Expected to be caught by: check_workspace_map.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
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

## 10. Planted fault: missing-owner

An entry with an empty owner fails. No owner, no entry.

```
$ python3 tools/plant.py missing-owner --out /tmp/planted_workspace
Planted 'missing-owner' in a copy: /tmp/planted_workspace
Expected to be caught by: check_workspace_map.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   FAIL      1
privacy         PASS      0
docs            PASS      0

--- workspace-map ---
[MAP] service_layer: rule=owner-set: owner is empty. Fix: name the team or person who answers for this folder.

OVERALL: FAIL
```

## 11. Planted fault: stale-map-date

A map entry not re-verified for 86 days (limit 30).

```
$ python3 tools/plant.py stale-map-date --out /tmp/planted_workspace
Planted 'stale-map-date' in a copy: /tmp/planted_workspace
Expected to be caught by: check_workspace_map.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   FAIL      1
privacy         PASS      0
docs            PASS      0

--- workspace-map ---
[MAP] experiment_layer: rule=last-verified-fresh: last_verified 2026-09-01 is 86 days old (limit 30). Fix: re-check the folder, owner and git flag, then update the date.

OVERALL: FAIL
```

## 12. Planted fault: ignored-but-tracked

Removing the ignore rules makes case folders trackable. The map check and the privacy check both catch it.

```
$ python3 tools/plant.py ignored-but-tracked --out /tmp/planted_workspace
Planted 'ignored-but-tracked' in a copy: /tmp/planted_workspace
Expected to be caught by: check_workspace_map.py, check_privacy.py
Try: python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
```

```
$ python3 tools/run_health_checks.py --workspace /tmp/planted_workspace --today 2026-11-26
Health checks (full) workspace=planted_workspace today=2026-11-26
check           result    problems
mirror          PASS      0
project-copies  PASS      0
workspace-map   FAIL      1
privacy         FAIL      1
docs            PASS      0

--- workspace-map ---
[MAP] project_layer/projects/invoice_project/cases: rule=restricted-ignored: restricted-data folder would accept tracked files (a new file here is not ignored). Fix: add `project_layer/projects/invoice_project/cases/*` and the few `!` exceptions to .demo_gitignore.

--- privacy ---
[PRIVACY] project_layer/projects/invoice_project/cases/CASE-001/case.json:2: rule=ticket-id: value=[masked, 8 chars]. Fix: remove the ticket id; tracked docs describe the lesson, the ticket stays in the local case.

OVERALL: FAIL
```
