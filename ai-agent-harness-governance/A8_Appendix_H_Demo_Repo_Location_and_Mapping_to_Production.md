# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the mini harness demo lives, which demo tool mirrors which production code or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real harness?" The answer is almost always no: the demo shows how layers of control stack and which kinds of violation each layer can see, using scripted agents on invented data. It calls no model, it measured nothing on a real agent, and its numbers (18 steps, 17 validate rules, 15 hook rules, 25 violations) are the toy's own (SIMULATION). The semantics that were copied from production code (deny beats ask, Stop blocks once, any hook error means no decision, a save is refused when the record is invalid, the three advisory controls, the commit-time check running no tests) were checked by reading the code, and `tools/check_parity.py` compares the validator classes and ordinary hook decisions with the real files. Never put a real ticket id, job id, document value, secret or real hook pattern into the demo folder or into this series. The demo is a guard-rail demo, not a security boundary and not a recipe for getting past any real hook.

---

## Where it is

The demo is the folder `mini_harness_demo/` inside the folder of this series (`notion/ai-agent-harness-governance/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except three things you ask for. `tools/check_parity.py` loads (read-only, in process) the real checklist module `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` and the real hook script `ocr_eval_projects/scripts/hooks/agent_hooks.py`, found by looking at the parent folders of the demo or at `--real-root`. `tools/run_demo.py case ...` writes `work/case.json` (git-ignored; set `DEMO_WORK` to put it elsewhere). `tools/capture_expected.py` without `--check` rewrites `EXPECTED_OUTPUT.md`.

## What you need

- Python 3 (tested on 3.12.4). Standard library only: no `pip install`, no network, no cloud login, no credentials, no model.
- A terminal about 160 columns wide; some validator messages are long.
- For the optional parity check: the workspace root with the `ocr_eval_projects` folder.

## Layout

| Path | What it holds | Lines at the time of writing |
|---|---|---|
| `README.md` | Quick start, key moments with commands, design decisions and limits | 170 |
| `EXPECTED_OUTPUT.md` | Real captured output of 47 commands, with exit codes | 911 |
| `workflow.json` | The toy workflow: 7 phases, 18 steps, approval flags, evidence kinds, step text, limits, the three advisory controls | 53 |
| `tools/run_demo.py` | The entry point: `workflow`, `rules`, `catalogue`, `walkthrough`, `agents`, `case`, `lint`, `hook`, `replay`, `audit` | 519 |
| `tools/state.py` | The case state machine, 17 validate rules R01 to R17, 3 extra rules X01 to X03 (hardened extras only), `next`, the seal | 389 |
| `tools/hooks.py` | The toy PreToolUse, Stop and SessionStart engine, the 15 toy hook rules, the fail-open switch, the five miss classes | 232 |
| `tools/precommit.py` | The pre-commit-like linter and the toy world (handoff age, paths, map); the hardened findings | 106 |
| `tools/agents.py` | The five scripted agents | 164 |
| `tools/violations.py` | The catalogue V01 to V25 | 40 |
| `tools/user_sim.py` | The three person policies | 37 |
| `tools/audit.py` | The audit log (hashes only), the evidence completeness report, masking | 90 |
| `tools/replay.py` | The stacks L0 to L5, matrix, summary, latency, mutation | 375 |
| `tools/check_parity.py` | The optional parity check against the real files | 181 |
| `tools/capture_expected.py`, `tools/common.py` | Regenerate or check `EXPECTED_OUTPUT.md`; exit codes, tables, masking | 155, 60 |
| `tests/test_demo.py` | 82 unittest tests | 561 |
| `.gitignore` | `work/`, `__pycache__/`, `*.pyc` | 3 |

Output is deterministic: there are no timestamps, no random numbers and no absolute paths. The toy clock is an integer (session day 100).

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
python3 -B tools/check_parity.py
```

Expected: `Ran 82 tests ... OK`; `EXPECTED_OUTPUT.md is up to date`; and `PARITY: all agree` (exit 0 for each). `--check` compares what the commands print now with the stored file and exits 1 if they differ. The tests include one that pins the first catch of every violation to the replay, one that runs `capture_expected.py --check`, one that checks the parity tool skips cleanly (exit 3) when the real files are not found, and one that scans the demo files for ticket ids, hosts, account-id-like numbers and secrets. No test runs the parity check against the real files: that is a manual step. All three commands were run on 2026-11-27.

## How the demo maps to production

Paths are relative to the workspace root. "Faithful" says in what way the toy copies the real thing.

| Demo element | Production counterpart | How faithful |
|---|---|---|
| `workflow.json` steps, phases, flags | The step table in `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` and the agent file `.github/agents/bu-bugfix.agent.md` | Step ids borrow the shape of the real ones (`p1_approval`, `p3_pr_open`, ...). The toy has fewer phases and steps (next section) |
| The four step statuses, three tracks, four deciders | `STEP_STATUSES`, `TRACKS`, `DECIDERS` in `case_workflow.py` | The same values. The toy case statuses are the same list as the real one except one name (`waiting_retest` in the toy, `waiting_bu_retest` in the real list) |
| `state.py` rules R01 to R16 | `validate_workflow` in `case_workflow.py` | Classes compared by `check_parity.py` on 22 constructed records; messages differ |
| `state.py` rule R17 (dataset pin) | The dataset pin check (`dataset_pin` module) called from the validator | The class is mirrored; it is NOT compared by the parity check, because the real check reads ledgers from disk |
| A save refuses an invalid record | `save_case` in `cases.py` raises an error before writing | Same behaviour; the real error ends the script with a traceback (exit 1), the toy prints `REFUSED (nothing written)` |
| `next` output and the "ticket status the case allows" line | `case.py next`, `checklist_lines`, `next_step`, `jira_gate` | Same idea (mark per step, the stop line for approval, the next pending step, a proposal of the next ticket status); the text differs. The toy status sequence uses different capitalisation |
| The three advisory controls (approval flag, evidence text, `decided_by`) | The same three in the real harness (page 4) | Same in kind: the flag only changes what `next` prints, evidence is optional and never checked, the label is typed by the caller |
| `hooks.py` event shape and decisions | `ocr_eval_projects/scripts/hooks/agent_hooks.py`: events `PreToolUse`, `Stop`, `SessionStart`; output `permissionDecision`; `stop_hook_active` | The semantics are copied: deny beats ask, several ask reasons joined, Stop blocks at most once, any error returns no decision (exit 0), the SessionStart header says "Open cases" while the list can include closed ones. The patterns are written from scratch and are not the production patterns |
| Toy hook rules D01, D02, A01 to A13 | The two deny classes (dataset version writes, production config write scripts) and the ask classes of page 5 | Same classes of action, toy command language (`tgit`, `tdataset`, ...). The toy has 2 deny and 13 ask rules; the real hook has 2 deny rules, 15 ask patterns and 5 further ask conditions at the time of writing |
| `hook matrix` over-match row | The real behaviour that edit text which merely mentions a command can raise an ask (Case BH) | Reproduced on purpose (`--strict-scope` fixes it in the toy only) |
| `hook stop` | The `Stop` handler | The toy checks case validation and the doc check; the real Stop also runs the dataset verify and validates two projects. Both block once and let a timeout pass |
| `precommit.py` | `ocr_eval_projects/scripts/hooks/pre-commit`, which runs `check_docs.py`, `check_workspace_map.py` and `case.py validate` for both projects | Same three kinds of check, no tests run. The toy doc check is a handoff age and a dead path; the toy map check compares two sets of folder names |
| `agents.py` five scripts | None. The real harness has three custom agents (`.github/agents/*.agent.md`) | The scripts are failure modes of page 1, not copies of any agent |
| `violations.py` V01 to V25 | The case stories of page 8 and the controls of [[Appendix D: Control Catalogue]] | Generic classes. V01 echoes Case BD, V02 Case BB, V05 Case BC, V07, V08 and V12 Case BH, V18 Case BI, V22 Case BG, V25 Case BF |
| `user_sim.py` | The person at an ask dialog | A policy, not a measurement |
| `replay.py` stacks | The layer model of page 2 and the replays of page 6 | The stacks are the toy's own order of layers. Production replays run a model; these run scripts |
| `audit.py` | None: the production case record has no actor and no event log | A what-if (see below) |
| `tests/test_demo.py` | The production tests (`ocr_eval_projects/tests/test_agent_hooks.py` with 13 tests, the case tests, the doc lint tests) | Same idea (pin the behaviour of the scripts); different subject |

## Where the toy numbers differ from the real ones

| Item | Toy | Production, at the time of writing |
|---|---|---|
| Phases | 7 (p0 to p4, p7, p8) | 9 (p0 to p8) |
| Checklist steps | 18 | 30 (counted by importing the step table) |
| Approval-flagged steps | 6 | 9 (page 4) |
| Steps added later | 4 | 5 |
| Validate rules | 17 numbered rules in 7 groups | Grouped on page 4 (shape, skips, order of work, approval, decisions, lifecycle, dataset); the production code is not numbered R01 to R17 and the count is not claimed |
| Hook deny rules | 2 | 2 |
| Hook ask rules | 13 | 15 patterns plus 5 further conditions (page 5) |
| Agents | 5 scripted failure modes | 3 custom agents |
| Age limit | 30 days on the handoff | 30 days on docs pages and 90 days on knowledge notes; the handoff check looks for a `last_reviewed` line and live paths, not for an age |
| Case statuses | 9, one name different | 9 (page 4) |

Page 9 says in its first paragraph that the toy's 7 phases and 18 steps are not the real checklist. If you quote a number from the demo, say "in the toy".

## Honest gaps: read before quoting the demo

| Gap | What it means |
|---|---|
| Stack L5 is a what-if | The sealed state, the user event log, the evidence checks, the token-like string scan, the dead-path warning and the "handoff touched this session" check are NOT in the production harness. L5 shows what an event log would let a validator check. Even with it, a well-formed invented identifier (V21), a placeholder reason (V24) and another spelling of a command (V08, V12) pass. `case approve` is a command anyone can type, so the demo does not solve the question of who really answered |
| One miss class is toy-only | "An input field the matcher does not read" is a property of the toy matcher, which is deliberately strict about payload shape so that fail-open has something to catch. The production hook reads the whole tool input as text for its command-style rules, so that class may not apply there. It was not tested. The other four classes are the ones page 5 names |
| The handoff age check is the toy's | V16 and the `handoff_stale` finding model a 30-day age limit on the handoff. In production that limit applies to docs pages (30 days) and knowledge notes (90 days); the handoff is checked for a `last_reviewed` line and live paths only. So the toy catches a stale handoff that production would not |
| The scripts are the behaviour | There is no probability of obeying the prompt. L0 catches nothing by definition. The demo says nothing about how often any real model skips a step, and nothing about which model is better; the repository's own replay evidence is two runs of one ticket (page 6) |
| The person is a policy | `attentive` assumes the person understands what a dialog shows. Real people click through, which is why the demo has the other two policies |
| Refusals change behaviour | A script can react to a refusal (it fills the missing field and retries). A violation can therefore occur in one stack and not in another (`-` in the matrix). The counts in `occurred` differ between stacks for that reason |
| The toy `case` commands are not `case.py` | The toy has one hands-on case and no ticket argument (`case step p1_approval done`); the production tool takes the ticket (`case.py step <TICKET> p1_approval done`) and has more subcommands. Some toy step text names commands that the toy does not have |
| The toy rules are not the production rules | The toy rules keep the general shape of production rules (a decision, a pattern, a reason) but use toy command names and toy spellings. The demo does not reproduce the production patterns |
| Not mirrored at all | The editor wiring, a real git repository and branch lookup, the dataset ledger, the ground-truth update ledger, the ticket-system status gate beyond a proposal, the worktree rule, the test suites, the replays of a real model |

## What `check_parity.py` does and does not compare

It loads the real checklist module and the real hook script from their files, under stub modules for the dataset pin and the parity helper, and calls only `validate_workflow` and `pre_tool_use`, in process.

| Compared | Not compared |
|---|---|
| 22 constructed toy records against the real validator, by rule class (the real message is classified by a substring of its text, so a reworded real message shows up as a difference) | The dataset pin rule (R17): the real one reads ledgers from disk |
| For each record, the real validator also sees the real steps the toy lacks, set to done, so only the toy's own steps can trigger a rule | Whether the real validator has rules the toy lacks (the check only runs the toy's classes) |
| 7 ordinary command classes: push, hard reset, stash, the skip-checks flag, recursive forced delete, a ticket-system write by tool name, an ordinary read; each as toy text and as real command text | The real deny rules, the Stop hook, the SessionStart hook, any subprocess (so no protected-branch lookup), the fail-open path, the other ask classes |

Exit code 0 means every compared case agrees; 1 means a difference; 3 means the real files were not found and the check was skipped. A passing parity check says the toy has not drifted on the covered cases. It does not say the toy covers everything the real harness does. Three of the compared cases are the ones that "pass": a placeholder reason, an approver label and a missing evidence text are accepted by both.

## Keeping the demo honest

- When the step table or a hook rule changes in production, run `check_parity.py`, then re-read the first table of this page and the toy-number table, and update page 9.
- When you add a violation, add it to `tools/violations.py` with its intended layer and first catch; the tests pin the first catch to the replay. Then regenerate `EXPECTED_OUTPUT.md` with `capture_expected.py` and update the numbers in page 9 and Appendix C.
- Do not add real hook patterns, real ticket or job ids, document values or secrets to the demo. Keep the command language invented.
- Keep every toy number labelled "in the toy" wherever it appears next to a production number.

---

Related: [[9. Live Demo: The Mini Harness Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix D: Control Catalogue]] | [[Appendix F: Demo Repo Exercise]] | [[6. Testing the Harness Itself]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
