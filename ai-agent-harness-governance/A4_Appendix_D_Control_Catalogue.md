# Appendix D: Control Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Approval and Privacy Rules]]

> AI reader note: use this page to answer "what controls exist, where do they live, what do they enforce, what can they not see, how do I verify them and who owns them". Every control has a layer, a location, what it enforces, what it cannot enforce, a bypass class, how to verify it and an owner. Counts are as of 2026-11-27 ("at the time of writing"). The facts come from reading the agent files, the shared rules, the hook script, the pre-commit hook, the checklist library, the doc linter and the test file list; the controls were not exercised in a live editor session, and no record of such a run was found. Bypass classes are stated at class level only: this page deliberately gives no working way around any hook, and the hooks are guard rails, not a security boundary. Never add document values, ticket or job identifiers, account identifiers, host names, profile names or secrets.

---

## How to read this page

Class letters (page 2): P prompt-level, T tool-enforced, S state-machine-enforced, H hook-enforced, G git-time or lint-time enforced, X procedural. Owners are roles, not names: **W** the workspace owner (shared rules, agent files, workspace map, docs), **T** the owner of the project tooling (`ocr_eval_projects`), **E** the owner of the experiment package (`ocr_eval_mlflow`, including the dataset tool), **S** the owner of the service repositories (changes by pull request only), **U** the user or person who approves. Paths are relative to the workspace root.

Bypass classes used in the table:

| Class | Meaning |
|---|---|
| Ignored | The model or a person can disregard advice |
| Self-reported | The control trusts a statement typed by the actor |
| Text-level blind spot | The control matches text; other spellings, assembled commands or non-shell tools are not seen |
| Name list | The control matches a list of names that can age |
| Fail-open | An internal error or a timeout means no decision |
| Not installed | The control exists only where someone installed it |
| Not run | A check that nobody is forced to run |
| Scope | The control checks global state, not what the session did |
| Stale text | The control is text, and text can be wrong |

How verified, short forms: **tests** = the unit tests of the scripts (`ocr_eval_projects/tests/`); **replay** = a cold-start replay (page 6); **read** = reading the file; **lint** = the doc linter.

## Catalogue

### Group 1: Text the model reads

| ID | Control | Layer | Where | Enforces | Cannot enforce | Bypass class | How verified | Owner |
|---|---|---|---|---|---|---|---|---|
| C01 | Shared rules | P (1) | `.github/copilot-instructions.md`, loaded in every chat | Nothing by itself; sets entry points, ownership, ask-before list, never-publish rules, git, terminal and session-end rules | Any breach | Ignored; stale text | read; lint (checks dates and paths in docs, not this file's truth) | W |
| C02 | Agent procedure text | P (1) | Body of each file in `.github/agents/` | The steps, start reply and stop-and-ask list the agent is told to follow | That the agent follows them | Ignored; stale text | replay; lint (front matter, size, paths) | W |
| C03 | Release agent principles | P | `.github/agents/uat-to-prod-deploy.agent.md`, principles section | Evidence-only reports, user decides, production writes by the user, no overwriting of evidence | That a report contains only evidence | Ignored | replay (pending: the file says it should be run cold once) | W |
| C04 | Stop-and-ask lists | P | The last section of the two working agents | The conditions on which the agent stops | That it stops | Ignored | replay | W |
| C05 | Single audit exception | P + record | Phase 9 of the bug-fix agent; one decision per ticket | That real values appear only in a ticket comment, with a recorded user decision | What the comment contains | Ignored; self-reported | read; case record | W, U |
| C06 | Scenario playbooks (25) | P | Case templates folder, `scenarios/S01` to `S25` | Guidance on ticket types | Anything; they are not tests | Ignored; stale text | read | T |

### Group 2: Capability and configuration

| ID | Control | Layer | Where | Enforces | Cannot enforce | Bypass class | How verified | Owner |
|---|---|---|---|---|---|---|---|---|
| C10 | Read-only tool list | T (2) | `tools:` key of the Workspace Guide agent file | No edit, no command, no ticket-system call, no git for that agent | Anything for agents that keep their tools | None for that agent | read the front matter | W |
| C11 | Model pin | Config | `model:` key of each agent file; linter requires it | Which model name is selected | Effort, behaviour, or silent model changes | Not run (no drift check) | lint; replay | W |
| C12 | Reviewer handoff | X | `handoffs:` of the two working agents, `send: false` | A prepared review prompt; the user presses send | That the review happens; works only in the harness being retired | Not run | read; a manual use | W, U |
| C13 | Inline hooks declaration | Config | `hooks:` of the two working agents | That the script runs on three events, with timeouts, if the editor supports agent-scoped hooks and the workspace is trusted | That the editor runs it | Not run; harness dependence | lint (script file exists); a manual check in the editor diagnostics (no record found) | W |

### Group 3: The checklist and the validator

| ID | Control | Layer | Where | Enforces | Cannot enforce | Bypass class | How verified | Owner |
|---|---|---|---|---|---|---|---|---|
| C20 | Checklist record | S (3) | `case.json` per ticket (local only); step table in `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` | A named, visible list of steps (9 phases, 30 steps at the time of writing) | That a step really happened | Self-reported | tests; read | T |
| C21 | `next` | S | `ocr_eval_projects/scripts/bugfix/case.py next` | Prints the next pending step and a stop line on approval steps | That the agent obeys the stop line | Ignored | tests | T |
| C22 | Validator: shape and skips | S | `validate_workflow` and `cases.py` | Known step ids, statuses, tracks, deciders; a reason for a skip or a not-applicable | That the reason is good | Self-reported | tests | T |
| C23 | Validator: order of work | S | `validate_workflow` | Runs need a plan; PR needs a draft step; DEV test needs DEV deploy; UAT test needs UAT deploy; Dev Done needs the UAT test; notify needs Dev Done | That the order happened in time | Self-reported | tests | T |
| C24 | Validator: approval and decisions | S | `validate_workflow` | An approver string exists when the approval step is done; a contract-track case with the decisions step done has at least one decision | That a person approved; that decisions are right | Self-reported | tests | T |
| C25 | Validator: lifecycle | S | `validate_workflow` | A late status needs the early steps resolved; a closed case has no pending step | That the closing is true | Self-reported | tests | T |
| C26 | Validator: dataset pin | S | `ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py` called by the validator | A well-formed pin; a decision when a newer frozen version exists | That the right version was chosen | Self-reported | tests (dataset pin tests) | T, E |
| C27 | Save refuses an invalid record | S | The save path of the case library | Nothing is written if the record would be invalid | A hand edit that stays consistent | Self-reported | tests | T |
| C28 | Approval flag | Advisory | `PHASE_STEPS` (9 flagged steps) | Only what `next` prints | Any approval | Self-reported | read | T |
| C29 | Evidence field and `decided_by` | Advisory | `case.py step --evidence`; `case.py decide --decided-by` | A place to store identifiers and a label | Existence or truth of either | Self-reported | read | T |

### Group 4: Agent hooks (one script, three events)

| ID | Control | Layer | Where | Enforces | Cannot enforce | Bypass class | How verified | Owner |
|---|---|---|---|---|---|---|---|---|
| C30 | SessionStart context | H (4) | `ocr_eval_projects/scripts/hooks/agent_hooks.py` | Adds the start rule and the case list | That the agent follows the rule; the header says "open" but lists all cases | Ignored; scope | tests (the content is not tested); live injection was not observed in the notes | T |
| C31 | Deny: dataset version files | H | The same script | Refuses a direct write to ground truth, lineage, manifest or input files of a dataset version, except by the dataset tool | Other spellings of a write; non-shell tools | Text-level blind spot; fail-open | tests | T, E |
| C32 | Deny: production config write scripts | H | The same script | Refuses running the production config push, rollback and run-all scripts of a release kit | A script copied or named differently | Text-level blind spot; fail-open | tests | T |
| C33 | Ask: publishing and bypass | H | The same script | Ask before a push, before creating a pull request with the confirm flag, and before the flag that skips commit hooks | Other clients or spellings | Text-level blind spot; fail-open | tests | T |
| C34 | Ask: discarding or hiding work | H | The same script | Ask before hard reset, forced branch delete, clean, stash, checkout of paths, restore, amend, worktree removal, recursive forced delete | Equivalent effects by other commands | Text-level blind spot; fail-open | tests | T |
| C35 | Ask: cloud config and deploy | H | The same script | Ask before DynamoDB write verbs, a few deployment verbs, and the two config init scripts without a dry-run flag | A client library call inside a script | Text-level blind spot; fail-open | tests | T |
| C36 | Ask: ground-truth version commands | H | The same script | Ask before the dataset tool's new, add-change, apply and freeze commands | That the change is right | Text-level blind spot; fail-open | tests | T, E |
| C37 | Ask: production traffic | H | The same script | Ask before the script that sends documents to production, unless a read-only flag is present | Whether the label and document set are approved | Text-level blind spot; fail-open | tests | T |
| C38 | Ask: ticket-system and wiki writes | H | The same script | Ask on tool names that contain a comment, transition, edit or create verb for the ticket tracker or the wiki | A write tool not on the list; what the text says | Name list; fail-open | tests (two names pinned) | T |
| C39 | Ask: protected branches | H | The same script | Ask before a commit, merge, cherry-pick or revert in a service repository whose branch, looked up at run time, is the base, the main line or a sandbox | A command that first moves the branch | Text-level blind spot; fail-open | tests (a temporary repository, both cases) | T |
| C40 | Ask: editing the harness | H | The same script | Ask on an edit tool whose arguments name the hook or agent folder | Over-matches text that only mentions the path (Case BH) | Text-level blind spot; over-match | tests | T |
| C41 | Stop hook | H, G | The same script | Blocks the end of the turn once if case validation (both projects), the doc linter or the dataset verify fails | Tests, map check, config sync, git status, "handoff updated"; a timeout does not block | Scope; fail-open; loop guard | tests (only the loop guard is tested) | T |

Counts at the time of writing: 2 deny rules, 15 ask patterns and 5 further ask conditions (ticket-system tool names, production traffic, the init scripts without dry-run, protected branches, editing the harness). Anything not matched is allowed.

### Group 5: Git-time and lint-time

| ID | Control | Layer | Where | Enforces | Cannot enforce | Bypass class | How verified | Owner |
|---|---|---|---|---|---|---|---|---|
| C50 | Pre-commit hook | G (5) | `ocr_eval_projects/scripts/hooks/pre-commit` | A failing commit when the doc linter, the workspace map check or case validation (both projects) fails | The tests, config sync, dataset verify | Not installed; skipped with the flag (which the agent hook turns into an ask) | read; run a commit | T |
| C51 | Install script | G | `ocr_eval_projects/scripts/install_git_hooks.sh` | Copies the hook into the clone | That anyone runs it on a new clone | Not installed | read | T |
| C52 | Doc linter: agents | G (6) | `check_agents` in `ocr_eval_projects/src/ocr_eval_projects/doc_lint.py` | A `description`, a pinned `model`, at most 250 lines, existing hook scripts and paths; no prompt files | `tools`, `hooks`, handoffs; the bytes; the truth of the text | Stale text | tests (doc lint tests) | T |
| C53 | Doc linter: docs, knowledge, hand-offs | G | `check_docs`, `check_knowledge`, `check_handoffs` | A review date, live backticked paths, no ticket-named files in docs; docs within 30 days, knowledge within 90 days; at most one skill file | Whether a sentence is true; the content for sensitive values | Stale text | tests | T |
| C54 | Workspace map check | G | `ocr_eval_projects/scripts/check_workspace_map.py`; `.github/workspace-map.json` | The map matches the folder tree and is not older than its age limit | That the purpose text is right | Stale text | tests (map tests) | W |
| C55 | Config copy checks | G | `ocr_eval_projects/scripts/sync_project_config.py`; `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` | That config copies and the mirror match the service repository | Early copying of an unmerged branch (Case BO) | Not run | tests; a manual run | T, E |
| C56 | Dataset verify and ledger | G, S | `ocr_eval_mlflow/scripts/datasets/dataset_version.py verify --all`; the ground-truth update ledger | Hash and lineage checks of dataset versions; a case's update links to a recorded change | That the ground truth is right | Not run outside the Stop hook | tests (ground-truth update tests) | E |

### Group 6: Tests, recovery and procedure

| ID | Control | Layer | Where | Enforces | Cannot enforce | Bypass class | How verified | Owner |
|---|---|---|---|---|---|---|---|---|
| C60 | Unit tests of the scripts | Tests (7) | `ocr_eval_projects/tests/` (18 test files at the time of writing) and the two other test folders | The scripts behave as tested | The agent; the editor wiring; untested spellings; the truth of the text | Not run (no CI job found) | run them (Appendix C) | T, E |
| C61 | Cold-start replay | Tests | The maintenance notes; the replay sheet in Appendix A | Whether a fresh session follows the agent file on a finished task | Anything beyond that one run | Not run | the replay record | W |
| C62 | Worktree per ticket | X + tooling | Step 0 of the bug-fix agent; `ocr_eval_projects/scripts/bugfix/service_worktree.py` | The main checkout of a service repository stays on its base | That the agent uses the worktree | Ignored | tests (worktree tests) | T |
| C63 | Tags before destructive work | X (9) | The shared git rules | A way back | Prevention | Ignored | read | W |
| C64 | Human approval | X (8) | The ask-before list; hook dialogs | A person decides | What the person is not shown; who answered | Self-reported | approval record (Appendix A) | U |
| C65 | Git ignore of local data | X | Root ignore file; the map's `git` column | That cases, knowledge, deployments, inputs and ground truth stay out of git | Content scans; files outside the ignored paths | Scope | read; `git status` | W |
| C66 | Case folder layout | P | Bug-fix agent, intake phase | The data folder holds the original and one ground-truth row; scratch goes to a temporary folder | Folder content | Ignored | read; sibling cases | W |
| C67 | Release folder | X | `ocr_eval_projects/projects/<project>/deployments/<release-id>/` (local) | A place for the release record | Consistency; no tracked tool validates it at the time of writing | Self-reported | read | W |
| C68 | MLflow ticket tags | Tags (9) | Experiment runs carry ticket and role tags | That runs can be found for a ticket | That the runs are right | Ignored | query the tracking client | E |

## Which control backs which rule

```mermaid
flowchart LR
  R1["Never run production writes"] --> C32["C32 deny"]
  R1 --> C03["C03 principle text"]
  R2["Plan before runs"] --> C23["C23 validator"]
  R3["Ask before push"] --> C33["C33 ask"]
  R3 --> C01["C01 shared rules"]
  R4["No values published"] --> C01
  R4 --> C65["C65 git ignore"]
  R5["Session ends consistent"] --> C41["C41 Stop hook"]
  R5 --> C50["C50 pre-commit"]
  R6["Read-only agent"] --> C10["C10 tool list"]
```

The arrows show a rule and the controls behind it. A rule with only a text control is advice. A rule with a hook control has a second line, and the text stays as the third.

## Known gaps, at class level

| Gap | Class | Compensating control |
|---|---|---|
| The record has no actor and no event log | Self-reported | Pair the record with instruments that verify (dataset tool, test results, commit messages); an append-only log is suggested guidance |
| Hooks read text and fail open | Text-level blind spot; fail-open | Keep every rule in the agent text; pin each pattern with a test; human runs production writes |
| No CI job | Not run | A scheduled run of the suites and the lint (guidance) |
| The commit hook skips the tests | Scope | Run the tests in the session-end routine |
| No secret or content scan | Not installed | Manual pattern scan before sharing; environment variables for keys |
| Editor wiring unverified | Harness dependence | A manual check of the hook diagnostics in the editor; a replay |
| Release record has no validator | Self-reported | Review by a second model or person at the report stage |

## Key takeaways

1. The catalogue lists about fifty controls in six groups; only a handful are enforced by something other than text or a label.
2. The strongest in kind is the tool list of the read-only agent; the hooks and the validator are guard rails with stated blind spots.
3. Every control has a class of bypass; none is complete, and the union of the gaps is not empty.
4. Verify a control by tests for scripts and by replay for behaviour; no test sends an event through the editor.
5. When a rule has only a text control, say it is advice.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[5. Hooks, Approvals and Privacy Rules]] | [[Appendix E: Approval and Privacy Rules]] | [[Appendix G: Common Mistakes]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Approval and Privacy Rules]]
