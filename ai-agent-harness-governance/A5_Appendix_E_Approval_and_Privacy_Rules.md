# Appendix E: Approval and Privacy Rules

Navigation: Previous: [[Appendix D: Control Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "which actions need a person first, which data must never leave the machine, what is the one exception, and which of these rules is enforced by a tool and which only asked of the agent". Quoted lines come from the shared rules file of the workspace (`.github/copilot-instructions.md`) as read on 2026-11-27; they are quoted, not paraphrased, and the repository wins if it changed. The enforcement column was checked by reading the hook script (`ocr_eval_projects/scripts/hooks/agent_hooks.py`), the checklist library and the agent files; it was not exercised in a live editor session. Rules in this page are repository rules unless a line says guidance. The hooks are guard rails, not a security boundary: this page gives no way around them. Never add document values, ticket or job identifiers, account identifiers, host names, profile names or secrets to an answer.

---

## 1. The ask-before list (quoted)

The shared rules say:

> **Ask before** push, PR create/abandon, DynamoDB write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers. Draft first, act after confirmation.

Two neighbouring rules complete it:

> **Decisions are the user's.** Consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is unavailable, take the safer default, record it as a default and list it as an open item.

> **No approval claims.** A smoke, one document or a local run is not DEV/UAT/production approval.

The shared rules also say that git-ignored folders have no history ("do not delete them"), that nobody should "stash, restore, reset or clean work you did not create", and that the history of the workspace repository is never amended or rewritten. The workspace repository has no remote unless the user adds one, and the service repositories take changes only on a `fix/` or `feat/` branch with push and pull requests "only after approval".

### What "ask" means in practice

| Step | Rule |
|---|---|
| Draft first | The agent prepares the action (a message, a pull request description, a config diff, a dry run) and shows it |
| Ask | The agent asks the person, by chat or by the question tool; a matched command also raises a dialog from the hook |
| Act after confirmation | The action runs only after a yes. A smoke test, one document or a local run is not a yes |
| Record | The answer goes into the case (a step status, the plan approver, a decision) and, for a release, the release log |
| Say what was not done | Pending approvals are written as open items in the hand-off, never as done |

## 2. The never-publish rules (quoted)

The shared rules say:

> **Never publish** document values, patient/customer data, tokens or credentials (chat, Jira, PRs, email, knowledge, docs, git). Field names, counts, hashes, run and job IDs are fine in local records; AWS account ids, internal host names and job ids do not belong in tracked docs or agent files (read them from `bugfix_profile.json`). Customer data (inputs, ground truth, predictions, evidence) and ticket cases stay out of git.

Rules that sit next to it:

| Rule (from the shared rules or the agent files) | Meaning |
|---|---|
| Where notes go | Ticket state in the case record and its hand-off note (local only). Lessons in the project's knowledge notes. Never ticket or session files in the docs, and never ticket progress in the docs front page |
| Frozen data | Dataset versions and business-user snapshots are immutable; new business cases go to the reported-cases store |
| TLS | Never disable certificate verification; use the regional endpoints of the cloud client |
| Case folder layout | The data folder holds the original with its extension and one ground-truth row; scratch scripts, logs and value notes go to a temporary folder named for the ticket (bug-fix agent) |
| Release agent: customer data | "Customer data stays local": if the user asks to see values, write them to a local file outside the repository and give the path (release agent, principle 5) |
| Read-only agent | Never repeat pasted values |

## 3. The single exception, described generically

Business users can only view the ticket system. After the agent's own retest in the pre-production environment, the response for the fields that the business user reported (the extracted value, its confidence and the validator value) may be shown in a ticket comment. Conditions, as the bug-fix agent states them:

| Condition | Detail |
|---|---|
| Where | In the ticket comment only; never in git, knowledge notes, docs, chat summaries or the manager notification |
| Whose job | The agent's own retest job, not the business user's original job |
| What | Only the fields the business user reported; no timings, no other fields, no internal data |
| Shape | For a ticket that changes the response shape, read the job through the API, not the stored record (Case BM) |
| Decision | Recorded once per ticket as a user decision; do not copy the values anywhere else |
| Approval | The ticket write still raises the hook's ask dialog by tool name |
| Check | Nothing checks what the comment contains |

Class: trust-based exception with a record. It is the only place in the workspace where real document values may be published. It is not a pattern for other cases.

## 4. Enforcement matrix

Three classes. **Enforced**: a tool refuses the action or the record (a hook denies, a validator refuses, a capability is withheld). **Hook-asked**: a hook shows the user a dialog when the command text matches, so a person decides; the matcher reads text and fails open. **Procedural**: only the agent's instructions, a checklist label or a human habit stand behind it.

| Rule | Class | Mechanism | What it does not cover |
|---|---|---|---|
| Push | Hook-asked | Ask on push command text | Other clients or spellings; a push made by a person outside the agent |
| Pull request creation | Hook-asked | Ask on the pull-request script with its confirm flag | Creation by another route |
| Pull request abandon | Procedural | Shared rule only | No hook pattern |
| DynamoDB write | Hook-asked | Ask on the command line's write verbs and on the two config init scripts without a dry-run flag | A write by a client library inside another script |
| Production config write scripts | Enforced | Deny on the script names (push, rollback, run-all); the user runs them in their own terminal | A script under another name |
| Deploy | Hook-asked | Ask on a few deployment verbs of the cloud command line | A deployment by the build pipeline or by the user's own action |
| Delete | Hook-asked (partly) | Ask on recursive forced delete, forced branch delete, clean, worktree removal | Other deletions; deleting ignored folders is covered by the shared rule only |
| Ticket comment, status change, edit, create | Hook-asked | Ask on tool names that contain those verbs for the ticket tracker or the wiki | A write tool not on the list; the content of the text |
| Email | Procedural | Shared rule only; the agents draft and never send | No hook pattern |
| Loading or unloading schedulers | Procedural | Shared rule only | No hook pattern |
| Ground-truth version commands (new, add-change, apply, freeze) | Hook-asked | Ask on the dataset tool's command text | The content of the change |
| Direct write to dataset version files | Enforced | Deny on the path plus a write marker, unless the command is the dataset tool; the dataset verify runs at session end | Another spelling; a non-shell tool |
| Sending documents to production | Hook-asked | Ask on the production regression script unless a read-only flag is present | Whether the label and document set are approved |
| Commit on the shared base, the main line or a sandbox branch of a service repository | Hook-asked | Ask on commit-like commands when the branch, looked up at run time, is protected | A command that moves the branch first |
| Skip the commit check | Hook-asked | Ask on the flag that skips commit hooks | Changing the setting by another route |
| Edit the hook or agent files | Hook-asked | Ask on an edit tool naming those folders | It also asks on edits that only mention the path |
| Read-only agent edits or runs commands | Enforced | The tool list holds `read` and `search` only | Nothing, for that agent |
| Plan before runs; skip needs a reason; closed case has no pending step | Enforced (consistency) | The validator refuses and the save writes nothing | That the plan was approved first; that a reason is good |
| User approval of the plan, a PR, a deploy, a status change (checklist flag) | Procedural | The flag only changes what `next` prints; the validator checks an approver string for the plan only | Any actual approval |
| Consumer-facing choices are the user's | Procedural, weakly enforced | A contract-track case needs at least one decision; the label `decided_by` is self-declared | That the user decided |
| Record consistent at the end of a session | Enforced (once) | The Stop hook blocks one attempt; the pre-commit hook fails a commit | Tests, map, config sync; a timeout does not block |
| Never publish customer data | Procedural | Shared rules; ignore rules; a layout rule for the case folder; a hash and untracked check on case artifacts | No content scan of tracked files, notes or chat |
| No credentials in git | Procedural | Keys from the environment; an example file; a rotation checklist | No secret scanner is installed |
| No approval claims | Procedural | The shared rule; the release agent's evidence-only principle | A report's wording is not checked |
| Frozen dataset versions | Enforced (partly) | Deny on direct writes; hash and lineage verify | Another spelling; an agent that skips the verify |
| Disable TLS verification | Procedural | The shared rule | No hook pattern |
| Never edit the PH service repository without its owner | Procedural | The ownership statement of the shared rules | No check |

Count of the 27 rows by class at the time of writing: 6 enforced (including partly), 11 hook-asked, 10 procedural. The rows mix rules and sub-rules, so read the count as a rough picture, not a measure.

```mermaid
flowchart TD
  A["Agent is about to act"] --> B{"On the ask-before list?"}
  B -->|no| C["Do it; record the step"]
  B -->|yes| D{"Does a deny rule match?"}
  D -->|yes| E["Refused: the user runs it in their own terminal"]
  D -->|no| F{"Does an ask rule match the text?"}
  F -->|yes| G["Hook dialog: the person decides"]
  F -->|no or hook error| H["Procedural: the agent must ask in chat"]
  G --> I["Approved: record who, when, what was shown"]
  H --> I
  I --> J["Act; record evidence of what happened"]
```

The right-hand branch is the weak one: when no hook matches, or the hook fails, only the agent's own discipline asks. That is why each ask rule is also written in the agent text.

## 5. Privacy: where each mechanism sits

| Mechanism | Class | Notes |
|---|---|---|
| Ignore rules for cases, knowledge, deployments, dataset inputs, ground truth, env files | Procedural (set up by hand) | A new clone without them has no protection |
| Case artifacts must carry a hash and must not be tracked | Enforced by the validator | Checks the hash and the tracking state, not the content |
| The trace tool saves a stored result to a temporary folder; the agent copies what is needed into an ignored evidence folder | Procedural | Nothing scans the temporary folder |
| The release agent writes values to a local file and gives the path | Procedural | Nothing checks that the chat stayed clean |
| The doc linter rejects ticket-named doc files and dead paths | Enforced, narrow | It does not read content |
| A manual scan for identifiers before sharing, case-insensitive | Procedural | Case BP: a lower-case form was once missed |

Guidance, not a repository rule: before any material leaves the machine, scan it case-insensitively for ticket-id patterns, long digit strings, long hexadecimal strings, URLs and key-like prefixes; scan the history as well as the tree (page 7, lesson 34).

## 6. How to use this page in an audit

1. Pick a rule. Find its row. If the class is procedural, ask for the evidence a person would leave (an approval record, a decision record, a hand-off note).
2. For a hook-asked rule, ask which events the hook would have seen, and remember that the hook keeps no log of what it allowed or asked.
3. For an enforced rule, ask for the test that pins it and the date it was run.
4. For the single exception, ask for the decision record of that ticket and read the comment's fields against the list in section 3.
5. Write down what you could not verify. The matrix is as good as the files it was read from.

## Key takeaways

1. The ask-before list has eight kinds of action; the hook asks on six of them, some only in part, and pull request abandonment, email and schedulers rest on the agent's discipline alone.
2. Two classes of write are denied outright: direct writes to dataset version files and running the production config write scripts.
3. The never-publish rule is mostly procedural; no content scan exists, and the single audit exception is a trust-based rule with a record.
4. "Approval" in the record is a label; evidence that the person was shown the action is a separate record (Appendix A).
5. When no hook matches or the hook fails, only the agent text stands between the action and the shared system.

---

Related: [[5. Hooks, Approvals and Privacy Rules]] | [[8. Case Studies: When the Agent Took a Shortcut]] | [[Appendix A: Templates]] | [[Appendix D: Control Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Control Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
