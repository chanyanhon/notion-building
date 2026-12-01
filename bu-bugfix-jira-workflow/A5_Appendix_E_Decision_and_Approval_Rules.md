# Appendix E: Decision and Approval Rules

Navigation: Previous: [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to decide whether to act, ask or stop. It separates three kinds of statement: REPOSITORY RULES (written in the shared rules file `.github/copilot-instructions.md`, the agent file `.github/agents/bu-bugfix.agent.md`, or the hook script; quoted or paraphrased here), SERIES GUIDANCE (our advice, labelled "guidance") and DEMO CHOICES (labelled SIMULATION). When a rule says "ask", do not proceed on your own. When the user is unavailable, take the safer default, record it as a default and list it as an open item. This page describes hook behaviour at the level of classes only, on purpose.

---

## Principle

Engineers and AI assistants prepare, draft and test freely. Anything that is hard to reverse, affects a shared system, or changes what a consumer or BU sees needs a human decision, and that decision is recorded in the case.

## The ask-before list (repository rule, quoted)

The shared rules file says, word for word:

> **Ask before** push, PR create/abandon, DynamoDB write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers. Draft first, act after confirmation.

The same file adds: "**Decisions are the user's.** Consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is unavailable, take the safer default, record it as a default and list it as an open item." And: "**No approval claims.** A smoke, one document or a local run is not DEV/UAT/production approval."

The same list as a table, with the reason (guidance):

| Action | Why it needs a human |
|---|---|
| Push a branch | Shared remote |
| Create, update or abandon a pull request | Visible to others, and the target is shared |
| Write to the runtime config store | Shared by every ticket and every session |
| Deploy code or config | Changes an environment |
| Delete files, branches or data | Hard to reverse |
| Post a tracker comment or change a tracker status | Visible to BU and the PM, and the tracker enforces an order |
| Update a wiki page | Shared documentation |
| Send an email or message | Cannot be unsent |
| Load or unload a scheduler | Changes what runs on the machine |
| Promote `develop` to `uat` | Changes the UAT environment, and the pre-check can say `REVIEW` or `BLOCKED` |
| Widen the document set | It means more labelling work |
| Create a branch in the PH service repo | The owner is asked before any branch there (agent file) |

## Do freely (local and reversible)

- Read files, logs, tickets and configs (read-only).
- Edit files in the ticket's own worktree or case folder.
- Run local tests and local experiments.
- Draft PR descriptions, tracker comments, emails and BU messages as files.
- Record steps, plans and decisions in the case record.
- Run `case.py next`, `validate` and the health checks.

## What the hooks do (classes only)

The agent runs three hooks from one script (repository rule: wired in the agent file's front matter). The hook never decides for the user; it asks, denies or blocks. Anything it does not recognise is allowed, and an internal error means "no decision", so the hook can never break a session. That also means the hook is a safety net, not a proof of compliance.

| Event | Class of behaviour | Examples of the class (no patterns) |
|---|---|---|
| Session start | Adds context | The list of open cases and the start rule: first command is `case.py next` |
| Before a tool runs: **ask** | Hard-to-reverse git and file actions | pushing, bypassing git hooks, hard reset, force-deleting a branch, cleaning untracked files, stashing, discarding changes, amending a commit, removing a worktree, recursive forced delete |
| Before a tool runs: **ask** | Shared-system writes | creating a pull request, a database write from the command line, a deployment command, a config push without a dry run, a tracker or wiki write through the tool interface |
| Before a tool runs: **ask** | Dataset ground-truth version changes | creating, changing, applying or freezing a version through the version tool |
| Before a tool runs: **ask** | Protected places | committing on a protected service branch, editing the agent file or the hook scripts, sending documents to production without a read-only flag |
| Before a tool runs: **deny** | Writing dataset version files by any route except the version tool | ground truth, lineage record, manifest and input of a dataset version |
| Before a tool runs: **deny** | Running the production config push, rollback or run-all scripts of a release kit | the user runs those in their own terminal, never the agent |
| Stop | Block once at the end of the turn | when the case validation, the repository docs check or the dataset-version verification fails; the block is not repeated in the same turn (guidance: so a loop cannot form) |

Honest limits of the hooks (guidance): they match on command text, so a command spelled in an unfamiliar way can pass; they apply only to the agents that wire them; and a human typing in a terminal is outside them. The pre-commit hook repeats the repository checks at commit time, and must not be bypassed without the user's approval.

## Decisions that belong to the user

Ask with the question tool and record each with `case.py decide <TICKET> <key> --question ... --choice ... --decided-by <who>`. Deciders in the code: `user`, `default`, `bu`, `owner`.

| Decision | Typical key | Who decides | If the user is unavailable |
|---|---|---|---|
| What an empty value looks like (`null` or `[]`) | free key | user | the safer default, recorded as `default`, open item |
| A type change of an output field | free key | user | same |
| Behaviour for jobs already stored | free key | user | same |
| Which branch the fix starts from | `base_branch` | user | the default base is the shared integration branch, recorded as `default` |
| Which dataset version the plan uses, when a newer frozen one exists | `dataset_version` | user | validation fails until it is recorded |
| The expected value of a BU-reported field | `bu_expected_value` | BU states it, or the owner confirms; either is recorded | stays `pending_bu` |
| Whether the case feeds the regression set, or "not now" | `dataset_feeding` | user | record "not now" and what is needed |
| Whether to accept a known regression of one document | free key | user | do not ship; list as open |
| Whether to widen the document set | free key | user | do not widen |
| Whether a derived expected value is acceptable | free key | user | it stays derived and every report says so |
| Whether the UAT response may be shown to BU in the tracker (Phase 9 below) | `bu_audit_sensitive_in_jira` | user, once per ticket | do not post values |

A decision with no choice or an unknown decider fails `case.py validate`. The decider is self-declared: the validator cannot tell whether the user really said it.

## Stop and ask when (repository rule)

The agent file lists these as "Stop and ask when":
- hashes differ from the manifest;
- a variant changes more than one thing;
- a gate is unverified;
- the fix needs shared pipeline code;
- a result rests on one or two documents;
- the job is in no environment;
- a colleague's branch would be touched;
- a consumer-facing decision is unrecorded;
- `case.py next` shows `[approval]`;
- anything would write to the config store, a shared branch, the tracker or email;
- a newer dataset version exists than the one the plan names;
- the dataset-version verification fails;
- two arms would use different dataset versions;
- a ground-truth change collides with another ticket's change on the same field.

## The tracker status gates

Repository rule, verified in the code and the agent file. The tracker enforces a fixed order that cannot be skipped: `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`. Move one step at a time, each with its own confirmation. Never use `To Do`, `Done`, `Cancel` or any other transition for this workflow, and never go backwards without the user's explicit instruction.

| Move | The case must show | Notes |
|---|---|---|
| to `In Progress` | `p0_jira` done | proposed together with the four-line start reply; the case does not compute it |
| to `Dev Test` | `p4_dev`, `p4_dev_test` and `p5_jira` all done, and the ticket already `In Progress` | the comment must be posted first |
| to `Dev Done` | `p7_uat_test` and `p8_dev_done` done, and the ticket already `Dev Test` | never for DEV alone |
| any other status | not part of this workflow | the PM handles BU and closes the ticket |

If the user is unavailable, list each status change as an open item. Only the status is changed; no tracker labels are used.

## The Phase 9 exception, described generically

Repository rule: after our own UAT retest, BU can only view the tracker, so the UAT response for the fields they reported is shown in a tracker comment as proof. This is the one place in the workflow where real document values may be published, by explicit prior approval of the user, and only under these limits:

- only in that one tracker comment, never in git, the knowledge notes, the repository docs, a chat summary, or the PM comment of the closing phase;
- only the fields BU reported, each with the extracted value, the confidence class and the validator value; no timings, no other fields, no internal data;
- the job shown is our own retest, not BU's original job; the response is read in the format the consumer sees;
- the decision is recorded once per ticket, and the case is local only;
- the tool call still shows an approval prompt, because the hook asks before every tracker write.

Guidance: this series never reproduces such a comment. Where a page needs an example it uses a synthetic field and a SIMULATION value.

## The privacy rule

| Place | What may appear | Source |
|---|---|---|
| Chat, tracker comments, pull requests, knowledge notes, repository docs, git history | field names, counts, hashes, run references, format classes; never document values, patient or customer data, tokens, credentials or images of real documents | repository rule ("Never publish ...") |
| Tracked docs and agent files | no cloud account ids, no internal host names, no job ids | repository rule |
| Local case files (git-ignored) | job ids, run ids, hashes and file names; document values only in the one-row ground-truth file and the stored original | repository rule and the case layout |
| This series and its demo | **only counts, hashes, field names and case letters.** No ticket ids, job ids, PR numbers, commit hashes, account ids, bucket or table names, host names, URLs, profile names, secrets or person names. Cases are told by letter | series rule (guidance) |
| Phase 9 tracker comment | the exception above, and nowhere else | repository rule, user-approved |

If a value leaks into a place it does not belong, stop, tell the user, and do not try to hide it by editing history without approval.

## Claims you may not make

| Do not say | Say instead |
|---|---|
| "Approved for production" after one document or a local run | "Verified locally, not production approval" |
| "Fixed" before reproducing on the original document | "Not yet reproduced on the original" |
| "Fixed in UAT" before our own UAT retest | "UAT: pending batched deploy" |
| "BU confirmed" when the owner confirmed or the value was derived | "Owner-confirmed, not BU-confirmed" or "Derived by owner rule, not BU-confirmed" |
| "No regression" from the average | name every document whose target field got worse |
| "Rolled back" before reading the store back | "Restored from the backup; read-back diff clean" |

## Key takeaways

1. Ask before anything shared, hard to reverse or visible to BU; draft first, act after confirmation.
2. Hooks ask, deny and block at class level; they are a safety net and the agent file stays the rule.
3. Consumer-facing choices belong to the user and are recorded with a decider.
4. Jira statuses move one step at a time, each with its own confirmation.
5. Real values appear in exactly one place, by prior approval; everywhere else only counts, hashes and field names.

---

Navigation: Previous: [[Appendix D: Reference Example, the 30-Step Workflow]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]
