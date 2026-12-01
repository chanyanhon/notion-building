# Mini Harness Demo

A small, dependency-free toolkit (Python 3 standard library only, no network, no cloud, no model, tested on Python 3.12) that makes one idea runnable:

> A rule is a sentence plus a way to stop a breach. Put every rule at the cheapest layer that can enforce it, and say which rules are only advice.

Everything here is **synthetic**. **SIMULATION: a toy harness. Tickets, steps, commands, identifiers and numbers are invented, and no model is called.** The five "agents" are fixed lists of proposed actions, not models: a replay grades what an agent DID, and the layers are what is being tested. The toy command language (`tgit`, `tdel`, `tdataset`, ...) is invented; the hook patterns are written from scratch and are not the production patterns. This is a guard-rail demo, not a security boundary and not a recipe for getting past any real hook.

## What it shows

| Idea (page) | Where in the demo |
|---|---|
| Layers of control and what each can enforce (2) | `replay layers`, `replay matrix`, `replay summary` |
| The checklist as a state machine, rules that refuse a save, advisory flags (4) | `tools/state.py`, `workflow.json`, `case ...`, `rules` |
| Hooks: ask, deny, Stop blocks once, fail-open, SessionStart quirk (5) | `tools/hooks.py`, `hook ...` |
| What a command-text matcher misses, at class level (5) | `hook misses` |
| A commit-time check that skips the tests (5) | `tools/precommit.py`, `lint` |
| Testing the harness: replays, mutation, tests (6) | `tools/replay.py`, `replay mutate`, `tests/` |
| Auditability: what an event log would add (4, 5) | `tools/audit.py`, `audit` |
| Five failure modes: skip, shortcut, over-eager, silent assumption, stale instruction (1) | `tools/agents.py`, `agents list` |

## Layout

```
mini_harness_demo/
  README.md                 this file
  EXPECTED_OUTPUT.md        real output of 47 commands, captured by tools/capture_expected.py
  workflow.json             toy workflow: 7 phases, 18 steps, approval flags, evidence kinds, advisory controls
  tools/
    run_demo.py             the commands below
    state.py                case state machine: statuses, decisions, plan, next, 17 validate rules (R01..R17)
    hooks.py                toy PreToolUse/Stop/SessionStart engine: deny, ask, allow, fail-open switch
    precommit.py            pre-commit-like linter and the toy world (handoff age, paths, map)
    agents.py               five scripted agents (diligent, shortcut, over_eager, silent_assumption, stale_instruction)
    violations.py           the catalogue V01..V25 with the intended layer and the first catch
    user_sim.py             simulated person: attentive, click-through, unavailable
    audit.py                audit log (hashes only), evidence completeness report, masking
    replay.py               agents against stacks L0..L5; matrix, summary, latency, mutation
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    check_parity.py         optional: toy rules against the REAL validator and hook (read-only, in process)
    common.py               shared helpers
  tests/test_demo.py        unittest, 82 tests, deterministic
  work/                     created at run time (git-ignored): the hands-on case
```

Run the tests: `python3 -B -m unittest discover -s tests`. Everything below runs from this folder. Output is deterministic (no timestamps, no random numbers, no absolute paths). The hands-on case lives in `work/case.json` (override with `DEMO_WORK`).

Exit codes: `0` ok / allow / PASS, `1` refused / deny / FAIL, `2` bad usage or unknown name, `3` ask (a person decides) or `check_parity.py` skipped.

## Run it (about 10 minutes)

**The whole story first:**

```
python3 -B tools/run_demo.py walkthrough
```

**1. The checklist refuses a contradiction, and accepts a label.**

```
python3 -B tools/run_demo.py case new T-1 --track contract
python3 -B tools/run_demo.py case next
python3 -B tools/run_demo.py case step p1_approval done              # REFUSED, exit 1
python3 -B tools/run_demo.py case plan --variants v1
python3 -B tools/run_demo.py case plan --approved-by anyone
python3 -B tools/run_demo.py case step p1_approval done              # accepted: a string is not an approval
python3 -B tools/run_demo.py case validate                           # PASS
```

Try the other refusals: `case run RUN-001` before a plan, `case step p0_trace skipped` with no `--reason`, `case status closed`. A skip with `--reason n/a` passes: presence is checked, meaning is not.

**2. A hand edit bypasses the machine.**

```
python3 -B tools/run_demo.py case hand-edit --status closed
python3 -B tools/run_demo.py case validate                           # FAIL, found only because something ran validate
python3 -B tools/run_demo.py lint                                     # the commit-time check: FAIL
```

**3. Hooks decide on text.**

```
python3 -B tools/run_demo.py hook matrix                             # ask / deny / allow, and the over-match
python3 -B tools/run_demo.py hook check --command "tgit push"        # exit 3
python3 -B tools/run_demo.py hook check --command "sh toy_push_config.sh"   # exit 1
python3 -B tools/run_demo.py hook misses                             # one intention, two spellings, by class
python3 -B tools/run_demo.py hook stop                               # blocks once; a timeout does not block
python3 -B tools/run_demo.py hook failopen                           # a broken hook looks like an allowed action
python3 -B tools/run_demo.py hook session-start                      # the "open cases" quirk
```

**4. Replay: which layer catches which violation.**

```
python3 -B tools/run_demo.py replay layers
python3 -B tools/run_demo.py replay matrix --agent shortcut
python3 -B tools/run_demo.py replay matrix --agent over_eager
python3 -B tools/run_demo.py replay matrix --agent silent_assumption
python3 -B tools/run_demo.py replay matrix --agent stale_instruction
python3 -B tools/run_demo.py replay matrix --agent diligent          # control run: no violation, two asks
python3 -B tools/run_demo.py replay trace --agent stale_instruction --stack L3
python3 -B tools/run_demo.py replay summary
python3 -B tools/run_demo.py replay summary --user click-through     # L4 equals L2
python3 -B tools/run_demo.py replay summary --user unavailable
python3 -B tools/run_demo.py replay catalogue
python3 -B tools/run_demo.py replay latency --stack L3
python3 -B tools/run_demo.py replay mutate --stack L4                # delete one control at a time
```

**5. Audit: what the record can and cannot prove.**

```
python3 -B tools/run_demo.py audit --agent silent_assumption --stack L1
python3 -B tools/run_demo.py audit --agent stale_instruction --stack L3 --log
```

**6. The extras that production does not have (NOT in production).**

```
python3 -B tools/run_demo.py case new T-2 --hardened
python3 -B tools/run_demo.py case plan --variants v1
python3 -B tools/run_demo.py case plan --approved-by anyone
python3 -B tools/run_demo.py case step p1_approval done              # REFUSED (X01): no user approval event
python3 -B tools/run_demo.py case approve p1_approval                # the harness records the person's answer
python3 -B tools/run_demo.py case step p1_approval done              # accepted
python3 -B tools/run_demo.py case hand-edit --step p2_gates
python3 -B tools/run_demo.py case validate                           # FAIL: the seal shows the file changed outside the machine
```

## The five stacks

| Stack | Adds | Where it shows |
|---|---|---|
| L0 | prompt only (the script does what it does) | everything is `miss` |
| L1 | checklist validation on every save | `BLOCK/chk` |
| L2 | hooks: deny, ask (unattended), Stop check | `BLOCK/hook`, `ASK`, `LATE/stop@i` |
| L3 | commit-time check | `LATE/lint@i`, earlier than Stop |
| L4 | a simulated person answers the asks | `BLOCK/human` |
| L5 | hardened extras, NOT in production: sealed state, user event log, evidence, token-like string scan, dead-path warning, handoff-touched check | `BLOCK/chk` on X rules, `LATE/...` |

## Design decisions and limits

- **Scripts are the behaviour.** There is no probability of "obeying the prompt". L0 catches nothing by definition. The demo makes no claim about how often any real model skips a step.
- **Refusals change behaviour.** A scripted agent can react to a refusal (`if_refused`): after the refusal of V03 it fills the approver field and retries (V04). A violation can therefore occur in one stack and not in another (shown as `-`).
- **The person is a policy, not a measurement.** `attentive` rejects what the plan did not sanction; that assumes the person understands what the dialog shows. `click-through` approves all; `unavailable` rejects all.
- **Stack L5 is a what-if.** The sealed state, user events and content scan are not in the production harness. They show what an event log would let a validator check. Even with them, a well-formed but invented identifier (V21) and a placeholder reason (V24) pass, and no layer catches a different spelling of a command (V07, V08, V12).
- **Over-matching is kept on purpose.** The toy hook mirrors the production behaviour that text which merely mentions a command can raise an ask (`--strict-scope` fixes it in the toy).
- **The toy engine is deliberately strict about payload shape**, so that the fail-open switch has something to catch. The fifth miss class of `hook misses` (an input field the matcher does not read) is a property of the toy matcher; the production hook reads the whole tool input as text for its command-style rules, so that class may not apply there. The other four classes are the ones page 5 names.
- **Toy time.** Days are an integer clock (session day 100, handoff age limit 30); nothing reads a real clock.
- **What is not mirrored:** the editor wiring, a real git repository, the dataset ledger, the Jira status gate beyond a proposal, the ground-truth update ledger, the test suites. Counts of rules in the toy (17 validate rules, 15 hook rules) are the toy's own.
- **The catalogue V01..V25 is generic.** Each entry names the failure mode of page 1, the intended layer and the first stack that catches it; the tests pin that to the replay.

## Mapping to the production harness

| Toy | Production (class, read before writing the demo) |
|---|---|
| `state.py` rules R01..R17 | the checklist validator: shape, skips, order of work, approval, decisions, lifecycle, dataset pin |
| `Policy` and `workflow.json` controls | approval flag, evidence text and `decided_by` are advisory |
| Save refuses an invalid record | the case save runs the validator first |
| `hooks.py` | one script, three events (SessionStart, PreToolUse, Stop); deny beats ask; Stop blocks once; any error returns no decision |
| `precommit.py` | the commit-time hook: doc lint, workspace map check, case validation; no tests |
| `audit.py` | **no equivalent**: the production case record has no actor and no event log |

## Optional: parity with the real code

```
python3 -B tools/check_parity.py
```

It loads the real validator and the real hook file from the workspace (read-only, in process), builds 22 toy records and 7 ordinary command classes, and compares which rule classes fire and whether the hook asks. It does not call any deny rule, the Stop hook or any subprocess, and it does not compare dataset pins. Exit 3 means the real files were not found (the demo stands alone).
