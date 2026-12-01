# 5. Hooks, Approvals and Privacy Rules

Navigation: Previous: [[4. The Checklist as a State Machine]] | [[Home]] | Next: [[6. Testing the Harness Itself]]

---

**Time:** 6 minutes.
**Say this:** "Hooks are small scripts that the editor runs around the agent's actions. Ours does three things: it asks the user before a risky command, it denies two kinds of write outright, and it stops the agent from ending a session while the records are broken. It reads command text. It fails open when it breaks. So it is a guard rail, not a security boundary, and we keep every rule in the agent text as well. The privacy rules are mostly procedural, and we say so."

## The idea

A hook is the earliest point where a rule can meet a real action. It does not need the model's cooperation. It does need to recognise the action, and that is where it is weak: it sees text, not intent. This page describes what the hook script does at the time of writing, what the commit-time check adds, which approvals are enforced and which are only asked of the model, and the classes of gap that remain.

## Events and wiring

One script serves three events. It is declared inline in the front matter of each workflow agent, with a declared timeout per event.

| Event | When | What the script does | Declared timeout |
|---|---|---|---|
| SessionStart | A session with the agent begins | Adds context: the start rule (`case.py next <ticket>` first, or for the release agent "read the release record first; production writes are run by the user") plus the list of cases for each project | 30 seconds |
| PreToolUse | Before each tool call | Returns ask, deny, or nothing (allow) | 10 seconds |
| Stop | The agent tries to end its turn | Runs the record checks and blocks once if any fail | 60 seconds |

The event payload carries the event name, the tool name, the tool input (the command text or the target path), the working directory, and for Stop a flag saying the hook already blocked this attempt. An argument selects the agent label used in the message; the rule set is the same for both agents. Hooks need the editor setting for hooks enabled (the default per the docs) and a trusted workspace; a diagnostic channel in the editor shows whether they run.

## What the PreToolUse hook does

At the time of writing the script holds two deny rules and fifteen ask patterns plus five further ask conditions.

**Deny** (the user is not asked; the action is refused with a reason):
1. A direct write to the version files of a dataset (ground truth, lineage, manifest, input). The dataset tool is the only writer. For an edit tool the target path counts; for a shell command the path and a write marker must both appear. Commands that use the dataset tool itself pass.
2. Running the production config write scripts of a release kit (push, rollback, run-all). Reading them and running the read-only steps are allowed. The user runs the writes in their own terminal.

**Ask** (a dialog shows the reasons; several reasons are joined in one message):

| Category | Examples of what is matched |
|---|---|
| Publishing work | `git push`; creating a pull request with the confirm flag |
| Bypassing checks | The no-verify flag for git hooks |
| Discarding or hiding work | Hard reset, forced branch delete, clean, stash, checkout of paths, restore, amend, removing a worktree, recursive forced delete |
| Cloud config and deploy | DynamoDB write verbs; a few deployment verbs; the two config init scripts without a dry-run flag |
| Ground-truth versions | The dataset tool's new, add-change, apply and freeze commands |
| Production traffic | The script that sends documents to production, unless a read-only flag is present |
| Ticket system writes | Tool names containing a comment, transition, edit or create verb for the ticket tracker or the wiki |
| Protected branches | A commit, merge, cherry-pick or revert in a service repository whose current branch is the shared base, the main line or a sandbox branch; the branch is looked up at run time |
| Editing the harness | An edit tool whose arguments mention the hook folder or the agent folder |

Anything not matched is allowed.

## What the Stop hook does

Skip if the hook has already blocked this attempt (a loop guard). Otherwise run, with a 50-second limit per command: case validation for both projects, the doc linter, and the dataset tool's verify for each dataset that has lineage files. If any fails, block the end of the turn with the last ten lines of each failure and the message to fix them before finishing. If all pass, say nothing.

What it does not do: run the test suites, check the workspace map, sync config copies, look at `git status`, or check that the handoff was updated in this session. It checks the global state of the records, not the behaviour of the session. A failure caused by another ticket's record blocks a clean session once.

SessionStart has a quirk: its header says open cases while the list command prints every case, including closed ones, so the injected text grows with the number of cases.

## The commit-time hook

The workspace pre-commit hook runs three checks: the doc linter, the workspace map check and case validation for both projects. It exits non-zero if any fails. It does not run the three test suites, the config copy sync or the dataset verify. It is installed once per clone by a small script that copies it into the git hooks folder; a clone without it has no commit-time check. The no-verify flag skips it, and the agent hook turns that flag into an ask.

## The ask-before list and decisions

The shared rules list the actions that need the user before they happen: push, pull request creation or abandonment, DynamoDB write, deploy, delete, ticket comment or status change, email, loading or unloading schedulers. The rule is: draft first, act after confirmation. Consumer-facing choices (an empty value, a type change, behaviour for stored jobs, which branch continues) are asked with a question tool and recorded; if the user is unavailable the agent takes the safer default, records it as a default and lists it as an open item.

```mermaid
sequenceDiagram
  participant A as Agent
  participant H as Hook script
  participant U as User
  participant S as Shell and tools
  A->>H: PreToolUse with the command text
  alt deny rule matches
    H-->>A: deny with a reason
  else ask rule matches
    H-->>U: ask dialog with the reasons
    U-->>A: approve or refuse
    A->>S: run only if approved
  else no match or hook error
    H-->>A: no decision, so allowed
    A->>S: run
  end
  A->>H: Stop when the agent ends its turn
  H-->>A: block once if the records fail the checks
```

## Privacy rules and what enforces them

The shared rules say: never publish document values, patient or customer data, tokens or credentials, in chat, tickets, pull requests, email, knowledge notes, docs or git. Field names, counts, hashes and run or job identifiers are fine in local records. Account identifiers, internal host names and job identifiers do not belong in tracked docs or agent files. Customer data and ticket cases stay out of git.

| Mechanism | Class |
|---|---|
| Git ignore of case folders, knowledge, deployments, dataset inputs and ground truth, env files | X (set up by hand) |
| A case artifact must carry a hash and must not be tracked | S |
| A fixed layout of the case folder: the original and one ground-truth row; scratch goes outside the repository | P |
| The trace tool saves the stored result under a temporary folder; the agent copies it into an ignored evidence folder | P |
| The release agent writes values to a local file and gives the path instead of showing them | P |
| The read-only agent never repeats pasted values | P |
| The doc linter rejects ticket-named doc files and dead paths | G; it does not read content |

There is no automated content scan of tracked files, notes or chat output. A manual pattern scan before sharing material is a procedure, not a control. Case BG: a real gateway key was once committed in a deployment test config. The fix was to read keys from the environment, commit an example file and follow a rotation checklist. The key value is deliberately not recorded anywhere in this series, and the control that would have caught it (a secret scanner) is suggested in the lessons file as optional hardening, not installed.

### The single exception

Business users can only view the ticket system, so after the agent's own UAT retest the response for the fields they reported (value, confidence, validator value) may be posted in a ticket comment, only there, never in git, notes, docs, chat summaries or the notification. It is recorded as a decision by the user, once per ticket. A ticket comment write still triggers the ask dialog. Nothing checks what the comment contains. It is a trust-based exception with a record.

## Enforced versus procedural

| Action | Enforced by a hook | Otherwise |
|---|---|---|
| Push; pull request creation | Ask | P |
| DynamoDB write via the command line or the two init scripts | Ask | P |
| Run production config write scripts | Deny | P |
| Edit dataset version files by hand | Deny | P plus a verify at session end |
| Commit on a protected service branch | Ask | P, plus a worktree per ticket |
| Ticket comment, transition, edit | Ask on matching tool names | P |
| Send email; load or unload schedulers | None | P only |
| Publish customer data | None | P plus ignore rules |
| Mark a step done without the user's approval | None | P; the flag is advisory |

## Limits, at class level

- **Text only.** The matcher reads the command string. Other spellings of the same action, commands assembled in pieces, and tools that are not shell commands can slip past a pattern. Some patterns also over-match: an edit whose file text merely mentions a risky command can raise an ask (Case BH).
- **Name lists.** The ticket-system rule matches tool names from a list. A write tool whose name is not on the list is not covered.
- **Fail open.** Any internal error returns no decision, and a timeout in the Stop checks does not block. This keeps a broken hook from crashing a session. It also means a broken hook looks the same as an allowed action.
- **Global checks.** Stop and pre-commit check the state of the records, not what the session did.
- **Harness dependence.** The docs say the Local harness that carries handoffs is being retired, and no recorded live run of the agent hooks in the next harness was found.
- **No audit log.** The hook does not record what it allowed or asked.

Compensating controls: keep each rule in the agent text; run the replays of page 6; keep tests that pin each pattern; make the human run production writes; tag before destructive work; review the hook file itself, since an edit to it asks.

Hooks are guard rails, not a security boundary. This series does not list ways around them, and the repository tests record the known gaps at class level.

## Key takeaways

1. One script, three events: ask or deny before a tool call, block once at the end of a session if the records fail.
2. Two deny rules and about twenty ask rules at the time of writing; everything else is allowed.
3. The matcher reads command text and fails open, so every hook rule stays in the agent text as well.
4. The pre-commit hook runs the lint, the map check and case validation; it skips the tests and is only as good as its installation.
5. Privacy rules are mostly procedural; the single audit exception is trust-based with a record.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[4. The Checklist as a State Machine]] | [[6. Testing the Harness Itself]] | [[Appendix D: Control Catalogue]] | [[Appendix E: Approval and Privacy Rules]]

Navigation: Previous: [[4. The Checklist as a State Machine]] | [[Home]] | Next: [[6. Testing the Harness Itself]]
