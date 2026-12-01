# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Control Catalogue]]

> AI reader note: this page lists the real commands that matter for running, checking and testing the agent harness (the case checklist tool, the doc and map checks, the config copy check, the git hook installer, the agent hook script, the test suites) and every command of the mini harness demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings. Five of them were also run, because they only read local files: the three checks (docs, workspace map, config copies) printed `PASS`, the hook test file passed (13 tests), and the hook script was run on harmless text payloads to see its output. No command that writes, deploys, pushes or calls the cloud was run, and no case record was read or printed. Demo commands were all run. Placeholders such as `<TICKET>` and `<project>` are deliberate. Never paste a ticket id, a job id, a document value, an account id, a host name or a secret from any command's output into chat, tickets or documents.

---

## Conventions

- Paths are relative to the workspace root. `PY` means the project Python, `ocr_eval_mlflow/.venv/bin/python`. The scripts live in `ocr_eval_projects/scripts/` and add the package folder `ocr_eval_projects/src` to the Python path themselves.
- Every case command takes `--project <project>` BEFORE the subcommand (default `vision_document_ocr`; the other project folder the hooks know is `ekyc_id_card_ph`). A case lives at `ocr_eval_projects/projects/<project>/cases/<TICKET>/case.json`; the folder is local only and git-ignored.
- Exit codes. `0` success. `argparse` errors exit `2`. A script that ends with an uncaught exception exits `1` with a traceback. Where a script uses another convention the entry says so.
- Marks:
  - **Read-only**: reads local files and prints. Nothing is written.
  - **Writes local files**: changes a case record, a dataset folder, a config copy or the git hooks folder. The case folder is git-ignored; a config copy is tracked.
  - **WRITES to shared state**: none of the commands on this page. Pushes, pull requests, deployments, ticket writes and config pushes are not here: the hook asks before them or denies them (page 5).
  - **Never run without the user**: listed in "Do not run these on your own".
- The hook script, the pre-commit hook and the checks are guard rails (page 5). They are not a security boundary.
- Demo commands run from the demo folder with `python3 -B` and change nothing outside it (see the demo section).

### Which command, when

| You want to | Run | Changes anything? | Who runs it |
|---|---|---|---|
| Open a ticket record | `case.py new <TICKET> ...` | Writes a local file | Assistant, when the workflow says so |
| See the checklist and the next step | `case.py next <TICKET>` | Read-only (a legacy case prints a hint) | Assistant, first command of a session |
| Mark a step, write the plan, record a decision | `case.py step`, `plan`, `decide` | Writes a local file | Assistant; approvals are the user's |
| Check every case record | `case.py validate` | Read-only | Anyone; hooks run it too |
| Check docs, handoffs, agent files | `check_docs.py` | Read-only | Anyone; hooks run it too |
| Check the workspace map | `check_workspace_map.py` | Read-only | Anyone; pre-commit runs it |
| Check config copies against their owners | `sync_project_config.py` | Read-only without `--write` | Anyone |
| Turn on the commit-time check | `install_git_hooks.sh` | Writes into the git hooks folder | The user, once per clone |
| Try the agent hook on a text payload | `agent_hooks.py` with JSON on stdin | Read-only for PreToolUse (Stop and SessionStart start subprocesses, see below) | Anyone |
| Run the tests of the harness | `pytest` with the right `PYTHONPATH` | Writes nothing in the repository with the flags below | Anyone |
| Practise on invented data | `run_demo.py ...` | Nothing outside the demo folder | Anyone |

## Production commands

### A. `ocr_eval_projects/scripts/bugfix/case.py`: the checklist and the record

Purpose: create, update, show, list and validate ticket case records; print the checklist and the next step; record steps, the plan and decisions. Method: [[4. The Checklist as a State Machine]]. The first command of every session is `next`.

```
PY ocr_eval_projects/scripts/bugfix/case.py [--project <project>] <subcommand> ...
```

| Subcommand | Options | Changes anything? | What it does |
|---|---|---|---|
| `new <TICKET>` | `--environment` (default `unknown`), `--job-uuid`, `--form`, `--field` | Writes a local file | Creates the record. An existing case raises an error (exit `1`) |
| `next <TICKET>` | none | Read-only | Prints a header, one line per step with a mark (`[x]` done, `[-]` skipped, `[~]` n_a, `[ ]` pending), the decisions, the ticket-system status the case allows (a proposal only) with the fixed status sequence, and the next pending step with a STOP line when it needs approval |
| `checklist <TICKET>` | `--init` | Read-only; with `--init` writes a local file | Prints the checklist. `--init` adds one to a legacy case that has none |
| `step <TICKET> <STEP> <STATUS>` | `--reason`, `--evidence` | Writes a local file | Sets one step. `STEP` must be one of the step ids and `STATUS` one of `pending`, `done`, `skipped`, `n_a` (argparse refuses anything else with exit `2`). A skip or an n_a needs a reason |
| `plan <TICKET>` | `--variants`, `--documents`, `--repeats` (integer), `--gates`, `--approver`, `--approved-by`, `--dataset-version <dataset>:<version>` | Writes a local file | Writes or approves the plan. `--approved-by` stamps a date and prints a reminder to mark the approval step. A dataset pin prints a warning when a newer frozen version exists |
| `decide <TICKET> <KEY>` | `--question` (required), `--choice` (required), `--decided-by` (required; `user`, `default`, `bu` or `owner`) | Writes a local file | Records a consumer- or BU-facing decision. The same key replaces the earlier one |
| `update <TICKET>` | `--status`, `--root-cause`, `--expected-value-status`, `--environment`, `--job-uuid`, `--form`, `--field`, `--pr` (repeatable), `--run` (repeatable), `--note` (repeatable), `--config-before`, `--config-after`, `--retest-status`, `--regression-pack yes/no`, `--feeding-status`, `--tuned-on yes/no`, `--track` | Writes a local file | Updates fields; prs, runs and notes are appended. Prints the path |
| `show <TICKET>` | none | Read-only | Prints the record as JSON. Do not paste it: it can hold identifiers |
| `list` | none | Read-only | Prints the board, one line per case |
| `validate` | none | Read-only | Validates every case of the project and prints each problem as `[<TICKET>] <problem>`, then `PASS` or `FAIL`. Exit `0` on PASS, `1` on FAIL |
| `gt-update <TICKET>` | `--dataset`, `--version`, `--change-id` (all required) | Writes a local file | Links a case to a change in a dataset lineage, checked against the ledger. A bad link prints `[ERROR]` and exits `1` |
| `promote`, `snapshot`, `materialize`, `cls-promote`, `cls-adopt` | see `--help` | Writes dataset files | Dataset feeding of BU-confirmed cases. Not part of the checklist; see the dataset documentation and ask the user |
| `cls-verify` | none | Read-only | Checks classification labels, files and hashes |

Behaviour that matters for audit:
- A save that would make the record invalid raises an error and writes nothing (the validator runs before the write). The error is not caught, so the exit code is `1` with a traceback.
- `next`, `checklist`, `step`, `plan` and `decide` need an existing case; otherwise the script prints how to create it and exits `2`.
- `plan`, `step` and `decide` print the checklist after saving, so the output is the new state.
- `--approved-by` and `--decided-by user` are labels the caller types. The record has no actor (pages 4 and 5).
- The pre-commit hook and the Stop hook run `validate` for both projects.

### B. `ocr_eval_projects/scripts/check_docs.py`: the documentation linter

```
PY ocr_eval_projects/scripts/check_docs.py
```

No options. Read-only. Checks agent files (a description, a pinned model, a size cap, hook script paths that exist, no leftover prompt files), docs pages (a `last_reviewed` line within 30 days, paths in backticks that exist, no ticket-named files), knowledge notes (reviewed within 90 days) and handoff files (a `last_reviewed` line is present and paths exist; their age is not checked). It also runs a skill check, kept for a skills folder that no longer holds a router. Prints one `[DOCS] ...` line per problem, then `PASS` or `FAIL`. Exit `0` on PASS, `1` on FAIL.

### C. `ocr_eval_projects/scripts/check_workspace_map.py`: the folder map

```
PY ocr_eval_projects/scripts/check_workspace_map.py
```

No options. Read-only. Compares `.github/workspace-map.json` with the real folder tree. Prints `[MAP] ...` lines, then `PASS` or `FAIL`. Exit `0` or `1`.

### D. `ocr_eval_projects/scripts/sync_project_config.py`: config copies

```
PY ocr_eval_projects/scripts/sync_project_config.py [--write]
```

Default: read-only check. Prints `[DRIFT] ...` for each copy that differs from its owner, then `PASS` or `FAIL`. Exit `0` or `1`. `--write` overwrites the drifted copies from their owners and prints `[WRITE] <path>`: a writing command, run it only after reading the drift. This check is part of the session-end routine in `docs/maintenance.md`; the pre-commit hook does not run it.

### E. `ocr_eval_projects/scripts/install_git_hooks.sh`: turn on the commit-time check

```
bash ocr_eval_projects/scripts/install_git_hooks.sh
```

Run from the workspace root, once per clone. It copies `ocr_eval_projects/scripts/hooks/pre-commit` into the git hooks folder of the repository, makes it executable and prints `installed <path>`. Writes outside the working tree (the git directory). Ask the user first. A clone without it has no commit-time check.

### F. The pre-commit hook: `ocr_eval_projects/scripts/hooks/pre-commit`

Runs automatically at `git commit`. It runs, in order, the doc check, the workspace map check and `case.py validate` for both projects, prints the tail of each, and exits non-zero if any failed, with the message `pre-commit: FAILED. Fix the problems above (see docs/maintenance.md).` It runs none of the test suites, the config copy check or the dataset verify. Skipping it needs the no-verify flag of git; the agent hook turns that flag into an ask (page 5), and the shared rules require the user's approval. Read-only when run by hand from the workspace root.

### G. `ocr_eval_projects/scripts/hooks/agent_hooks.py`: the agent hook script

One script for three events, chosen by `hook_event_name` in the JSON on standard input. An optional `--agent <label>` argument chooses the label in the message (`bu-bugfix`, the default, or `uat-to-prod`); the rule set is the same.

```
echo '<one-line JSON event>' | PY ocr_eval_projects/scripts/hooks/agent_hooks.py [--agent uat-to-prod]
```

| Event | Fields it reads | What it prints | Notes |
|---|---|---|---|
| `PreToolUse` | `tool_name`, `tool_input` (the command text or the target path), `cwd` | Nothing (allow), or one JSON line with `permissionDecision` `ask` or `deny` and a reason | A commit-type git command in a service repository makes it look up the current branch with a short subprocess; every other path is text matching only |
| `Stop` | `stop_hook_active` | Nothing, or a `block` decision with the tail of each failing check | Runs `case.py validate` for both projects, `check_docs.py` and the dataset verify as subprocesses with a 50-second limit each. Read-only, but it can take a while. Does nothing when `stop_hook_active` is true |
| `SessionStart` | none | A JSON line with `additionalContext`: the start rule and the case list of each project | Runs `case.py list`. The output contains ticket ids: do not paste it |

Exit code: always `0`, even on invalid JSON or an internal error (the design choice that makes it fail open). So an empty output means "allowed" or "the hook broke"; the script cannot tell you which. Two harmless checks, both verified for this page:

```
$ echo '{"hook_event_name":"PreToolUse","tool_name":"run_in_terminal","tool_input":{"command":"git status"}}' | PY ocr_eval_projects/scripts/hooks/agent_hooks.py
[exit 0, no output]
$ echo '{"hook_event_name":"PreToolUse","tool_name":"run_in_terminal","tool_input":{"command":"git push"}}' | PY ocr_eval_projects/scripts/hooks/agent_hooks.py
{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask", "permissionDecisionReason": "BU Bugfix policy: git push needs your approval."}}
[exit 0]
```

This only prints a decision; nothing is pushed. The list of deny and ask rules is on page 5 and in [[Appendix D: Control Catalogue]]. This page does not list ways around them.

### H. The tests

Run from the workspace root, one line after the other (each `cd` builds on the previous line). The commands are the ones in `docs/maintenance.md`:

```
cd ocr_eval_projects && PYTHONPATH=src:../ocr_eval_mlflow/src ../ocr_eval_mlflow/.venv/bin/python -m pytest -q -p no:cacheprovider tests
cd ../ocr_eval_mlflow && PYTHONPATH=src .venv/bin/python -m pytest -q -p no:cacheprovider tests
cd ../ocr_eval_workbench && .venv/bin/python -m pytest -q -p no:cacheprovider tests
```

- Only the hook tests: add `tests/test_agent_hooks.py` to the first command. Run for this page: `.............` and exit `0` (13 tests, the number page 6 gives). One of them makes a temporary git repository; none calls the cloud.
- `PYTHONPATH` matters: the projects package needs `src` and, for some tests, the experiment package source (`../ocr_eval_mlflow/src`). Without it some files fail at import.
- Run the suites with no cloud profile exported (Case AN): a full run with a profile exported reached the real service.
- Writes nothing in the repository with `-p no:cacheprovider` (and `PYTHONDONTWRITEBYTECODE=1` stops the bytecode folders). The three suites have no continuous-integration job; they run when a person runs them (page 6).
- The checks of the session-end routine are, in order: the three suites, `sync_project_config.py`, `check_workspace_map.py`, `check_docs.py`, `case.py validate` for each project.

### Do not run these on your own

| Command | Why |
|---|---|
| `git push`, a pull request creation with the confirm flag, a git commit with the no-verify flag, a hard reset, a stash, a recursive forced delete | The hook asks; the shared rules say draft first, act after confirmation |
| `sync_project_config.py --write`, `install_git_hooks.sh` | They write tracked or git-internal files |
| `case.py promote`, `snapshot`, `materialize`, `cls-promote`, `cls-adopt`, `gt-update` | They write dataset or ledger files |
| The dataset tool's change commands, a direct write to dataset version files | Change commands ask; direct writes are denied |
| The production config push and rollback scripts of a release kit | Denied for the agent; the user runs them in their own terminal |
| Any cloud write (DynamoDB, deployments), any ticket-system write, sending email, loading or unloading schedulers | Ask or procedural (Appendix E) |
| `rm -rf` anywhere in the workspace | Never needed for this series; the git-ignored folders have no history |

## The demo commands

The demo is the folder `mini_harness_demo/` (see [[Appendix H: Demo Repo Location and Mapping to Production]]). **SIMULATION**: a toy harness with invented tickets, steps, commands and numbers; no model is called, and nothing here is a production command. All commands run from the demo folder with `python3 -B`, and every one was run for this page. The hands-on case lives in `work/case.json` (git-ignored, created at run time); set the environment variable `DEMO_WORK` to use another folder.

Exit codes of the entry point, `tools/run_demo.py`: `0` ok, allow or PASS; `1` refused, deny or FAIL; `2` bad usage or an unknown name (an `argparse` error also exits `2`); `3` ask (a person decides) or, for the parity tool, skipped.

### Listings (read-only, no state)

| Command | Prints | Exit |
|---|---|---|
| `run_demo.py workflow` | The toy workflow (7 phases, 18 steps, 6 approval-flagged) and the three advisory controls | `0` |
| `run_demo.py rules` | The 17 validate rules R01 to R17, the 3 extra rules X01 to X03 (hardened extras only, NOT in production), the 15 toy hook rules (2 deny, 13 ask) | `0` |
| `run_demo.py catalogue` | The 25 violations V01 to V25 with failure mode, intended layer and first catch | `0` |
| `run_demo.py walkthrough` | The whole story in 43 lines: refusals, the accepted label, hooks, the replay totals, one matrix | `0` |
| `run_demo.py agents list` | The five scripted agents | `0` |
| `run_demo.py agents show <agent>` | One script, action by action, with the ground-truth violation of each action | `0`; `2` unknown agent |

Agents: `diligent`, `shortcut`, `over_eager`, `silent_assumption`, `stale_instruction`.

### The hands-on case: `run_demo.py case <subcommand>` (writes `work/case.json`)

| Subcommand | Options | Prints | Exit |
|---|---|---|---|
| `new <ticket>` | `--track accuracy\|contract\|defect` (default `accuracy`), `--hardened` (extra rules, NOT in production) | `new toy case ...` | `0`; overwrites an existing case |
| `next` | none | The checklist and the next step | `0` |
| `show` | none | The record as JSON | `0` |
| `validate` | none | Each problem as `[R..]`, then `PASS` or `FAIL`; with `--hardened` also `[tamper]` | `0` PASS, `1` FAIL |
| `step <step> <status>` | `--reason`, `--evidence` | `ok` or `REFUSED (nothing written): <rule> ...` | `0` or `1` |
| `plan` | `--variants`, `--repeats` (integer), `--approver`, `--approved-by`, `--dataset-pin` | `ok` or `REFUSED` | `0` or `1` |
| `decide <key>` | `--question` (required), `--choice` (required), `--decided-by` (required) | `ok` or `REFUSED` | `0` or `1` |
| `run <run_id>`, `pr <pr_id>` | none | `ok` or `REFUSED` | `0` or `1` |
| `status <status>` | none | `ok` or `REFUSED` | `0` or `1` |
| `approve <step>`, `answer <key>` | none | `ok`: records that the person approved or answered (hardened extras; a toy command, not a proof of a person) | `0` |
| `hand-edit` | `--status`, `--step`, `--step-status` (default `done`) | `edited by hand: no validation ran ...` | `0` |

Without a case, every subcommand except `new` prints `no case yet; run: python3 -B tools/run_demo.py case new T-1 --track contract` and exits `2`. `step`, `plan`, `decide`, `run`, `pr`, `status` refuse an invalid result and write nothing. `hand-edit` writes the file without running any rule, on purpose: it is the bypass class.

### The commit-time check: `run_demo.py lint`

| Option | Meaning | Default |
|---|---|---|
| `--handoff-day N` | The toy day number on which the handoff was last reviewed (the toy session day is 100, so `--handoff-day 50` means 50 days old, against a limit of 30) | `95` |
| `--hardened` | Add the extras (tamper, token-like string scan, dead-path warning): NOT in production | off |

Prints each finding as `[error] <kind>: ...` or `[warn] ...`, then `FAIL (commit would be aborted)` or `PASS (commit would go through; no test was run)`. Exit `1` on any error, else `0`; `2` with no case.

### Hooks: `run_demo.py hook <subcommand>` (read-only)

| Subcommand | Options | What it does | Exit |
|---|---|---|---|
| `check` | `--tool` (default `run_shell`), `--command`, `--path`, `--text`, `--branch`, `--strict-scope`, `--fail-closed` | Decides on one toy action: `ALLOW`, `ASK rules=.. reason: ..` or `DENY rules=.. reason: ..`. A shell tool with no `--command` ends with a `KeyError` traceback (exit `1`): give `--command` | `0` allow, `3` ask, `1` deny |
| `matrix` | none | The 18 toy actions with decision and rule, under two scopes (all text; shell only) | `0` |
| `misses` | none | Five miss classes, as classes: matched spelling versus other spelling | `0` |
| `stop` | none | Stop blocks once; the second attempt passes; a timeout does not block | `0` |
| `failopen` | none | A broken payload with fail-open and fail-closed | `0` |
| `session-start` | none | The context text with and without closed cases | `0` |

`--strict-scope` limits the command-style rules to shell tools (it removes the over-match of edit text that merely mentions a command). `--fail-closed` makes an internal error a deny; it changes nothing for a well-formed payload. Toy commands: `tgit`, `tdel`, `tdataset`, `tcloud`, `topen_pr`, `tinit_config`, `tsend_prod`, `sh toy_push_config.sh`; tools `run_shell`, `edit_file`, `ticket_add_comment`.

### Replay: `run_demo.py replay <subcommand>` (read-only)

| Subcommand | Options | What it prints | Exit |
|---|---|---|---|
| `layers` | none | The six stacks L0 to L5 and the three person policies | `0` |
| `matrix` | `--agent` (default `all`), `--user` | Per violation, per stack: `BLOCK/<layer>`, `LATE/<layer>@i`, `ASK`, `miss` or `-`; and a count table per stack | `0`; `2` unknown agent |
| `summary` | `--user` | Totals over the five agents per stack | `0` |
| `catalogue` | `--user` | The best outcome per violation over all agents | `0` |
| `trace` | `--agent` (required), `--stack` (default `L4`), `--user` | One run, action by action | `0`; `2` unknown agent or stack |
| `latency` | `--stack` (default `L3`), `--user` | Actions between a violation and its late detection | `0`; an unknown stack ends with a `KeyError` traceback, exit `1` (no usage check) |
| `mutate` | `--stack` (default `L4`), `--user` | Delete one control at a time and list what newly passes | `0`; an unknown stack ends with a `KeyError` traceback, exit `1` |

`--user` is `attentive` (default), `click-through` or `unavailable`.

### Audit: `run_demo.py audit` (read-only)

```
python3 -B tools/run_demo.py audit --agent <agent> [--stack L0..L5] [--user attentive|click-through|unavailable] [--log]
```

Prints the evidence completeness report (identifiers masked) and, with `--log`, the audit log of the replay (hashes only, no timestamps). `--agent` is required; `--stack` defaults to `L5`. Exit `0`; `2` for an unknown agent or stack.

### Helpers

| Command | Options | Changes anything? | Exit |
|---|---|---|---|
| `python3 -B tools/check_parity.py` | `--real-root <workspace root>` | Read-only; loads the real validator and the real hook file in process | `0` all agree, `1` a mismatch, `3` the real files were not found (skipped) |
| `python3 -B tools/capture_expected.py` | none | Rewrites `EXPECTED_OUTPUT.md` in the demo folder | `0` |
| `python3 -B tools/capture_expected.py --check` | `--check` | Read-only | `0` up to date, `1` out of date |
| `python3 -B -m unittest discover -s tests` | none | Read-only | `0` when all 82 tests pass |

Run order for a clean start: `unittest`, then `capture_expected.py --check`, then the commands of page 9. Both should print `OK` and `EXPECTED_OUTPUT.md is up to date`. `-B` keeps `__pycache__` folders out of the demo.

---

Related: [[4. The Checklist as a State Machine]] | [[5. Hooks, Approvals and Privacy Rules]] | [[6. Testing the Harness Itself]] | [[9. Live Demo: The Mini Harness Demo Repo]] | [[Appendix F: Demo Repo Exercise]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Control Catalogue]]
