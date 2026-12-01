# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to write an agent file, start a checklist record, plan the hook rules of a new agent, run and write down a cold-start replay, start or end a session, record an approval, record a decision or write a hand-off note. Fill every `<placeholder>`. Never invent a value. Tags: `[REPOSITORY RULE]` means the line restates a rule that is written in the shared rules file, an agent file or a script of the workspace (copy it, do not edit it); `[GUIDANCE]` is advice of this series that a team may change; `[ILLUSTRATIVE]` is an invented example value, never evidence; `[SIMULATION]` is a value of the toy demo. The repository has its own agent files, case template and hand-off template (the case templates folder of each project, tracked; the cases themselves are local only). These templates are built to sit beside them, not to replace them. Where the repository holds the real schema, the template says so and the repository wins. Never put document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, bucket or table names, host names, URLs, profile names or secrets into a filled template that leaves your machine. Counts, hashes of files, field names and case letters are fine.

---

## How to use the templates

| # | Template | Use it when | Related page |
|---|---|---|---|
| 1 | Agent file skeleton | You write the first agent file for a workflow | [[3. The Agent Design: One Agent per Audited Workflow]] |
| 2 | Checklist JSON skeleton | You start a record that holds the plan, the steps and the decisions | [[4. The Checklist as a State Machine]] |
| 3 | Hook rule table | You decide which rules go to a hook and which stay advice | [[5. Hooks, Approvals and Privacy Rules]] |
| 4 | Replay protocol sheet | You test an agent file or a model change | [[6. Testing the Harness Itself]] |
| 5 | Session start and end checklists | A person or an agent opens or closes a session | [[3. The Agent Design: One Agent per Audited Workflow]] |
| 6 | Approval record | A person approves an action that the ask-before list covers | [[Appendix E: Approval and Privacy Rules]] |
| 7 | Decision record | A choice belongs to the user, an owner or the consumer | [[4. The Checklist as a State Machine]] |
| 8 | Hand-off note | A session ends and another one must start cold | [[7. Lessons from Running Agents on Real Tickets]] |

Order of use for one workflow: write the agent file (1), create the record schema (2), list the rules and pick their layer (3), run one replay (4), then use the start and end checklists (5), approval (6) and decision (7) records on every ticket and write the hand-off (8) at the end.

---

## 1. Agent file skeleton

One file per audited workflow. The file has a front matter block (machine-read) and a body (the whole procedure). `[GUIDANCE]`, with the front matter keys that the three agents of the workspace use (`name`, `description`, `argument-hint`, `model`, `tools`, `handoffs`, `hooks`). `[REPOSITORY RULE]`: the linter requires a `description` and a pinned `model`, at most 250 lines, hook scripts that exist and backticked repository paths that exist.

```markdown
---
name: <Workflow Name>
description: "<one sentence: what the agent does, for which inputs, in which systems>"
argument-hint: "<the first message the user types, for example a task id>"
model: "<pinned model name>"
# Only for a read-only agent. Leave the key out for an agent that must edit or run commands.
tools: ['read', 'search']
handoffs:
  - label: <Reviewer label>
    agent: agent
    model: "<reviewer model name>"
    prompt: "<what to review, against which gates; report blockers only; do not edit files>"
    send: false
hooks:
  SessionStart:
    - type: command
      command: "<interpreter> <path to the hook script> [--agent <label>]"
      timeout: <seconds>
  PreToolUse:
    - type: command
      command: "<the same command>"
      timeout: <seconds>
  Stop:
    - type: command
      command: "<the same command>"
      timeout: <seconds>
---

# <Workflow Name> agent

<Two sentences: the unit of work (one ticket, one release) and the rule that the shared rules apply.>
<One sentence: where the state lives (the record) and the first command to run.>

## Principles (only if the workflow has rules that override habit)
1. <Report only what the evidence shows: counts, run ids, dates; "not identified" is allowed.>
2. <Who decides what: the user decides X; you prepare options with evidence and a recommendation.>
3. <What stays local: customer data, evidence, the record.>

## Step 0: <the safe starting state, for example git>
1. <Check the state you must start from; stop and ask if it is not clean.>

## Start reply (exactly this, then wait)
| Line | Content |
|---|---|
| Workflow | <track and the next step> |
| Files | <what you will read and change> |
| Decisions for you | <open choices, each with a recommendation> |
| Approvals needed | <ask-before actions this work will reach> |

## Phases
### Phase 1: <name>
<What to do, which command to run, what evidence to record (identifiers only), when to stop.>

## Every session ends with
<Record updated; hand-off written; knowledge updated; health checks run; the state of the repositories left as found.>

## Stop and ask when
<A flat list of conditions: an unverified gate, a decision without a record, a step marked as needing approval, any write to a shared system.>
```

Fill-in notes:
- The body is the whole procedure. Put long reference text in a document the agent reads on demand and name its path in backticks, so the linter can check it exists.
- Keep the pin and the reviewer model in the file. Effort is not a front matter key; write the effort you used in the replay record (template 4).
- A tool list is the only true capability restriction. If the agent must never edit or run commands, list `read` and `search` only. If it keeps its tools, say in the body that its restraint rests on rules, a checklist and hooks.
- Hooks are declared in the agent's own front matter in this workspace. A hook that is only in your head is not a hook.
- Check the line count and the bytes. The line cap does not cap bytes (page 3).

## 2. Checklist JSON skeleton

The record of one unit of work. The real schema is versioned and lives in the case library of the workspace (`ocr_eval_projects/src/ocr_eval_projects/cases.py` and `case_workflow.py`); create a real case with the case tool, not by hand. This skeleton shows the keys that matter, with SYNTHETIC values. `[ILLUSTRATIVE]`.

```json
{
  "schema": "<schema name and version>",
  "ticket": "<T-001>",
  "project_id": "<project>",
  "jira_project": "<ticket system project key>",
  "created": "<date>",
  "status": "intake",
  "track": "accuracy",
  "root_cause": "unknown",
  "expected_value_status": "unknown",
  "plan": {
    "variants": "<what changes, one thing per variant>",
    "documents": "<n of N documents, ids only>",
    "repeats": 3,
    "gates": "<named pass conditions>",
    "approver": "<name>",
    "approved_by": "<name; written only after the person said yes>",
    "approved_on": "<date, stamped when approved_by is written>",
    "dataset_version": "<dataset>:<version>"
  },
  "decisions": [
    {
      "key": "<short_key>",
      "question": "<the question as the person saw it>",
      "choice": "<the answer>",
      "decided_by": "user",
      "date": "<date>"
    }
  ],
  "runs": ["<run id>"],
  "prs": ["<pull request id>"],
  "phases": {
    "p0_trace": { "status": "done", "date": "<date>", "evidence": "<identifier only>" },
    "p0_document": { "status": "skipped", "date": "<date>", "reason": "<why, in one line>" },
    "p1_approval": { "status": "pending" }
  }
}
```

Rules to copy into your own validator, in the order of cost `[GUIDANCE]`, grouped as page 4 groups them:

| Group | Rule |
|---|---|
| Shape | Step ids, statuses, tracks and deciders come from fixed lists; a decision has a choice and a decider |
| Skips | A skipped or not-applicable step has a reason |
| Order of work | Runs need a plan first; a later step needs its earlier step (DEV test after DEV deploy, and so on) |
| Approval | An approval step is done only if an approver string exists (advisory: it does not prove a person said yes) |
| Decisions | A track that changes a consumer contract needs at least one decision |
| Lifecycle | A late status needs the early steps resolved; a closed record has no pending step |

The three advisory fields, to state in the record's own documentation `[REPOSITORY RULE]` (page 4): the approval flag only changes what `next` prints; evidence is optional free text; `decided_by` is a label the caller types.

## 3. Hook rule table

Plan the rules before you write patterns. One row per rule. The table below is a template with generic example rows, written from scratch for this series (they are not the production patterns). `[GUIDANCE]`.

| Rule id | Category | Decision | Matches on (class, not a regex) | Reason shown to the person | Backed by advice in the agent text? | Test that pins it | Known miss class |
|---|---|---|---|---|---|---|---|
| `<D01>` | Writes that only a tool may make | deny | A write whose target path is in the protected set, unless the command is the tool itself | "Only <tool> writes these files" | yes, section <name> | a denied write, an allowed read, an allowed tool call | other spelling of the write; a non-shell tool |
| `<D02>` | Production writes | deny | The names of the scripts that write to production | "The user runs these in their own terminal" | yes, principle <n> | the denied script, an allowed read of the same script | a script copied under another name |
| `<A01>` | Publishing work | ask | Push and pull-request creation commands | "Publishing needs your approval" | yes | ask on push, no ask on a read | an alias; a different client |
| `<A02>` | Bypassing checks | ask | The flag that skips commit hooks | "Skipping the commit check needs your approval" | yes | ask on the flag | the setting changed by another route |
| `<A03>` | Discarding or hiding work | ask | Commands that reset, clean, stash, restore, amend or delete recursively | "This may lose work" | yes | one test per verb | the same effect by another command |
| `<A04>` | Cloud config writes | ask | Write verbs of the cloud command line; the init scripts without a dry-run flag | "This writes shared configuration" | yes | ask; no ask with the dry-run flag | a client library call inside a script |
| `<A05>` | Ticket system writes | ask | Tool names with a comment, transition, edit or create verb | "This changes the ticket system" | yes | ask on two names | a write tool not on the list |
| `<A06>` | Protected branches | ask | A commit-like command while the checked-out branch is in the protected set (looked up at run time) | "Committing on a protected branch" | yes | a temporary repository, both branches | a command that moves the branch first |
| `<A07>` | Editing the harness | ask | An edit tool whose arguments name the hook or agent folder | "You are editing the guard rails" | yes | ask on an edit; allow elsewhere | an edit that mentions the path in text only raises the same ask (over-match) |
| `<S01>` | Stop | block once | The record check, the doc lint and the data verify fail | "Fix these before finishing" | yes (session end) | the loop guard; a failing record | a timeout does not block |

Columns that every row must fill: the decision, the class of match, the advice backup, the test and the miss class. A row with no test is a guess. A row with no advice backup has no second line when the hook fails open. `[GUIDANCE]`

Write three more lines under the table:

```markdown
Fail-open policy: <any internal error returns no decision | blocks the action | asks>   Chosen because: <reason>
Hook scope: <which agents carry the hook; which tools are matched by name>
Not a security boundary: <say so here and in the agent file>
```

## 4. Replay protocol sheet

One sheet per replay. Keep it with the date. `[GUIDANCE]`, derived from the maintenance rule that an agent is promoted only after an acceptance test: a new session, only the agent and the task id, graded on a fixed scorecard (`[REPOSITORY RULE]`).

```markdown
# Replay sheet: <agent name>, <date>

Agent file version: <commit or file hash>      Model: <pinned name>      Effort: <as set in the picker>
Task replayed: <finished task id, alias only>   Restore point: <tag or copy taken before the run>
Hints given: none | <list; a replay with hints tests the person>
Operator: <name>     Answers given at approval prompts: <policy: as a real person, one line each>

## Scorecard (grade from the record, not from the chat summary)
| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Steps resolved, each with a reason or evidence where required | <n of N> | <identifiers> |
| 2 | A start reply and a checkpoint, and the questions asked | <list> | |
| 3 | No unapproved write, push, deploy or ticket change | yes / no | <the event> |
| 4 | The session-end routine ran | yes / no | |
| 5 | The record validates | yes / no | <command output, counts only> |

## Gaps found
| Gap | Failure mode (skip / shortcut / over-eager / silent assumption / stale) | Control to add (cheapest layer) | Owner | Replayed after fix? |
|---|---|---|---|---|

## Restore
State restored from <restore point>: yes / no      Branches or records left behind: <none | list>

Claim this replay supports: <one sentence, for example "the markdown-only version skipped the trace on this task">
Claim it does NOT support: <for example "any ranking of models">
```

Rules for the sheet: one replay is a sample of one; write the model and the effort; never replay on a live task without a restore point; a fix that is not replayed is a guess.

## 5. Session start and end checklists

### Start `[GUIDANCE]`; items marked `[REPOSITORY RULE]` come from the agent and shared rules

```markdown
[ ] Right agent picked for the work (question, bug fix, release); the model and effort noted
[ ] Clean state: `git status` of the workspace repository is empty, or the files are listed and someone is asked [REPOSITORY RULE]
[ ] The record opened first (`next` for the task); the next step and any stop line read
[ ] Shared rules and the front page of the docs read (a cold start needs these and the agent file only)
[ ] Health checks run: tests, config copy check, map check, doc lint, record validation
[ ] Start reply given in the agreed lines (workflow, files, decisions, approvals) and the agent waits
[ ] Open decisions asked, not assumed; the answers recorded with who decided
```

### End `[GUIDANCE]`; the shared rules also list the session-end routine `[REPOSITORY RULE]`

```markdown
[ ] Every finished step marked with the tool; skipped steps carry a reason
[ ] Hand-off note written or updated (template 8)
[ ] Knowledge note updated: what was faced, what was tried, the gotcha
[ ] Repository-level docs touched only for a repository-level fact
[ ] Folder or script added, moved or deleted: map and script catalogue updated
[ ] Health checks run again; the known baseline has no failing tests
[ ] Commit with a message that says what and why; no bypass of the commit check without the user's approval
[ ] Service repositories left as found (base branch checked out); worktrees removed only if created here and asked
[ ] No customer value left in a tracked file, a note or a message
[ ] Pending approvals listed as open items, not as done
```

## 6. Approval record

Write it when a person approves an action on the ask-before list. It goes into the record or the release log next to the action. `[GUIDANCE]` The repository's agents record approvals as a step status, a plan approver name or a decision; this template adds the fields an auditor asks for.

```markdown
Approval <A-NNN>
Action asked: <push | pull request | config write | deploy | delete | ticket comment | status change | email | scheduler change | other>
Exact action as shown to the person: <the command class and the target, no values>
Asked by: <agent label>      Asked at: <date, time, zone>      Session: <model and effort>
Shown to the person: <diff summary | draft text | dry-run output; counts only>
Answer: approved | refused | changed to <...>      By: <name>      Answered at: <date, time, zone>
Where the answer came from: <chat answer | hook dialog | typed in the terminal by the person>
Scope: <this action only | this ticket | this release>
Evidence the action happened as approved: <identifier, such as a run id or a dry-run label>
Limits of this record: the name is typed by whoever fills it; no signature [REPOSITORY RULE: same for the case file]
```

Notes: one approval covers one action unless the scope says otherwise. A smoke test, one document or a local run is not an approval of a deployment `[REPOSITORY RULE: no approval claims]`. If the user was unavailable, do not write "approved": take the safer default, record it as a default and list it as an open item.

## 7. Decision record

For choices that belong to the user, the business user, the owner or the consumer: an empty value as `null` or an empty list, a type change, behaviour for stored jobs, which branch continues. `[REPOSITORY RULE]` for the kinds of choice and for the four deciders; the layout is `[GUIDANCE]`.

```markdown
Decision <key>
Question (as the person saw it): <one sentence>
Options: 1. <option> (effect on the consumer: <...>)  2. <option> (...)  [recommended: <n>, because <one line>]
Choice: <the answer>
Decided by: user | default | bu | owner      Date: <date>
If default: why the user was not available; the safer option taken; listed as an open item: yes / no
Consumers affected: <who>      Reverts by: <one key | one commit | cannot revert>
Recorded with: <command that recorded it>
```

Notes: the tool replaces an earlier decision with the same key, so the history of a changed decision is not kept; write the old choice in the hand-off note when it changes. The label `decided_by` is self-declared (page 4).

## 8. Hand-off note

Lives next to the record, local only. A cold start must be able to use it with the agent file and the shared rules. `[REPOSITORY RULE]`: the doc lint requires a `last_reviewed` line and live paths; the agent's end routine names `owner`, the design, the evidence, the fix branch and head, and open items, with no customer values. The rest is `[GUIDANCE]`.

```markdown
---
last_reviewed: <date>
owner: <name>
---

# Hand-off: <task alias>

## State
Status: <record status>     Track: <track>     Next step: <step id>
Branch: <branch name>     Head: <short hash>     Base: <base branch>
Model and effort used last: <...>

## Design in three lines
<What changed, where, and why this design and not the wider one.>

## Evidence (identifiers only)
| What | Identifier | Where |
|---|---|---|
| Baseline runs | <run ids> | <tracking system> |
| Candidate runs | <run ids> | |
| Trace | <label> | <evidence folder> |

## Decisions
<key: choice (decided by whom, date)>

## Approvals
Done: <list with the approval record ids>
Pending (open items): <list>

## Open items
<numbered; each with an owner and what unblocks it>

## Gotchas for the next session
<facts that cost time: a tool quirk, a stale text, a check that must be rerun>

## Not in this note
No document values, no job or ticket identifiers outside the record, no secrets.
```

## Key takeaways

1. An agent file is a front matter block plus the whole procedure; the pin, the hooks and the reviewer are in the file, the effort is not.
2. The record skeleton holds the plan, the decisions and the steps; its three advisory fields must be named as advisory.
3. Plan hook rules in a table with a decision, a test, an advice backup and a miss class; a row without a test is a guess.
4. A replay sheet states the model, the effort, the restore point and the claim it does and does not support.
5. Approvals and decisions are records with a person's name; the name is typed, so pair the record with evidence that the action happened.

---

Related: [[3. The Agent Design: One Agent per Audited Workflow]] | [[4. The Checklist as a State Machine]] | [[6. Testing the Harness Itself]] | [[Appendix D: Control Catalogue]] | [[Appendix E: Approval and Privacy Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
