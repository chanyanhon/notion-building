# 3. The Agent Design: One Agent per Audited Workflow

Navigation: Previous: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[Home]] | Next: [[4. The Checklist as a State Machine]]

---

**Time:** 5 minutes.
**Say this:** "We do not have one big assistant with a long menu. We have one agent per workflow we want to audit. Each agent is one file. The file pins the model, lists the tools it may use if we restrict them, declares its own hooks, and contains the whole procedure. Only the read-only agent has a real tool restriction; the two that do work are held back by rules, a checklist and hooks. Shared rules live in one more file that every chat loads. That is the whole design."

## The idea

An audit asks: for this piece of work, which instructions applied, which model ran, which guards were on? If the answer is spread over a skill, a prompt file, a router and three documents, nobody can say. So the workspace keeps exactly three kinds of harness file in `.github`: the shared rules, a map of folders and owners, and one agent file per role or workflow. The maintenance notes say there is no skill and no prompt file. Method and reference text live in a guide folder that the read-only agent reads on demand. The doc linter rejects a leftover prompt file and allows at most one skill file; at the time of writing there are none of either.

## The three agents

| | Workspace Guide | BU Bugfix | UAT to Production Deploy |
|---|---|---|---|
| Job | Answer questions about the repository | Fix one BU or Jira ticket per session, from intake to wrap-up | Release one batch of tickets from UAT to production per session |
| Procedure shape | How to answer, a question router, facts to keep straight, a hand-over rule | Step 0 git rules, a start reply, phases 0 to 9, a session-end routine, a stop-and-ask list | Seven principles, a release folder, gates G0 to G7, a stop-and-ask list, a list of planned improvements, a command appendix |
| Model pin | Yes | Yes | Yes |
| `tools:` restriction | `read` and `search` only | None | None |
| Hooks in front matter | None | SessionStart, PreToolUse, Stop | The same three, with an argument that changes the label |
| Reviewer handoff | None | One, to a review model, no edits | One, to a review model, no edits |
| State outside the chat | None | The checklist in the case file | The release record (a folder); no tracked tool validates it at the time of writing |
| Size (at the time of writing) | about 60 lines, about 6 KB | about 220 lines, about 50 KB | about 150 lines, about 25 KB |

The shared-rules file is about 40 lines and about 6 KB. It holds the entry-point table, the ownership statement, the ask-before list, the never-publish rules, the git rules, the terminal rules, the language rule and the session-end routine.

## Which model, and how far to trust the choice

| Item | Value (from the agent files) |
|---|---|
| Pinned model of all three agents | Claude Sonnet 5.5 |
| Reviewer handoff model | Claude Opus 5.5 |
| Handoff behaviour | `send: false`: the prompt is prepared and the user presses send |
| Handoff prompt | "Report blockers only; do not edit files" (bug-fix: review the fix branch diff and the case evidence against the gates of the experiment and implementation phases; release: review the report for blockers, unproven claims, banned phrases and numbers with no run identifier) |
| Reasoning effort | Not a front-matter field; set by the user in the model picker (the maintenance notes name Medium for the bug-fix agent) |

What the choice rests on: one comparison, two replays of one ticket (Case BA). The maintenance notes put it this way: a medium-effort Sonnet-class run executes the workflow, an Opus-class run reviews designs and diffs, and a GPT-class run wrote good audits but chose the design with the wider reach and skipped the experiment. This series repeats that as an observation about one comparison. It is not a ranking and it will not stay true when models change.

Three caveats are stated in the repository:
- Handoffs work only in the Local harness, which the docs say is deprecated and will be removed in February 2027 (per the vendor documentation at the time of writing). Each agent therefore carries a text fallback: ask the user to switch the model to the reviewer and send the same prompt.
- Agent-scoped hooks are supported in the Local and Copilot harnesses according to the docs, with a note to check they run in yours before relying on them. A check in the next harness is listed as open work, and at the time of writing no record of that check was found.
- A pin selects a model name. It does not pin effort or behaviour. A model upgrade can change behaviour without any file changing, and no automated check detects that (page 6).

## What each agent does

### Workspace Guide (read-only)

It answers from the guide folder and the code. Its procedure: orient with the overview, route to one or two files, verify every command, flag, path and threshold in the code before stating it, answer in the asker's language with the short answer first, and say what is not known. When sources disagree, the code and config win, then the guide, then the docs, then local knowledge, then the agent files. When the user wants work done, it names the right agent and the first step, then stops. Its restriction is real: with only `read` and `search` it cannot edit, run a command, call the ticket system or use git, whatever its text says. That is the T layer of page 2 in its pure form.

### BU Bugfix (one ticket per session)

The file opens with the rule that the ticket's checklist is the plan. Then Step 0: git first, in a worktree per ticket, so that the main checkout of the service repository stays on its base branch and parallel sessions never switch each other's branch. Then a start reply of exactly four lines, after which the agent waits:

| Line | Content |
|---|---|
| Workflow | Track and the next checklist step |
| Files | What it will read and change; the fix branch and base |
| Decisions for you | Every open consumer-facing or BU-facing choice, with a recommendation |
| Approvals needed | The ask-before actions the ticket will reach |

Then phases 0 to 9 (page 4 lists the checklist steps; phase 9 is the one exception that has no step), a session-end routine, and a list of conditions on which it stops and asks.

### UAT to Production Deploy (one release per session)

The file is organised around seven principles that "override habit": report only what the evidence shows, the user decides, measure before blaming the product, production writes belong to the user, customer data stays local, never edit a running script or overwrite another tool's evidence, never infer a result from another result. Then gates G0 to G7 and a list of stop-and-ask conditions. The state is a release folder, local and git-ignored, and the file itself says that a tracked tool with a state file and `validate` is planned and not built. This is the honest difference between the two workflow agents: the bug-fix agent has a machine-checked checklist; the release agent relies on the record and on discipline, plus the hooks.

## Size and structure

The linter's size cap is on lines: 250. The bug-fix file is 216 lines and about 50 KB, with a handful of lines over a thousand characters. The cap therefore limits line count, not bytes or tokens, and a long paragraph on one line passes it. What it costs per session in tokens was not measured. Guidance, not a repository rule: cap bytes as well; move reference text to a guide file the agent reads on demand; keep in the agent only what must be in front of the model at every step.

What the linter asserts for an agent file, from the code: a `description`, a `model`, at most 250 lines, that every hook script named in the front matter exists, that every backticked repository path in the body exists, and that no retired prompt files remain. It does not check `tools`, `hooks` or handoffs, and it does not check that the text is true (Case BF).

## Shared rules versus agent-specific rules

| Put it in the shared rules | Put it in the agent |
|---|---|
| The ask-before list | The steps of this workflow |
| Never-publish rules | Exceptions to a shared rule (the single audit exception lives in the bug-fix agent) |
| Ownership of folders and repositories | The stop-and-ask list of this workflow |
| Git rules and terminal rules | The model pin, tool list and hooks |
| The session-end routine | The review handoff |

Duplicated steps across agents are accepted on purpose in the repository: each file must be a complete procedure for its audit. The cost is drift, and page 7 comes back to it.

## An example session start

ILLUSTRATIVE. The user picks the bug-fix agent and types a ticket identifier. The SessionStart hook adds the instruction to run `case.py next` for that ticket, plus a list of cases. The agent runs it, reads the profile and the form notes, runs the health checks, and replies in four lines: track accuracy, next step `p0_trace`; will read the trace and the stored original, fix branch to be created in a worktree; two open decisions about the empty value and the base branch, with recommendations; approvals needed later, push and Jira comment. The user answers. The agent records each answer with `case.py decide` and continues one step at a time.

## Key takeaways

1. One agent per audited workflow: one file with the model, the guards and the whole procedure, so an audit has one place to look.
2. Only the read-only agent has a true tool restriction. The two working agents are held by rules, a checklist and hooks, which is a weaker claim.
3. The model pin and the reviewer handoff rest on one comparison and on a harness that is being retired; effort is set outside the file.
4. A line cap does not cap a file's size; measure bytes and move reference text out.
5. Shared rules say what applies everywhere; the agent says how this workflow runs and what it stops for.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[4. The Checklist as a State Machine]] | [[5. Hooks, Approvals and Privacy Rules]] | [[Appendix A: Templates]]

Navigation: Previous: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[Home]] | Next: [[4. The Checklist as a State Machine]]
