# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, an engineering manager, a director, a QA engineer, an auditor, a security reviewer or a new engineer asks about making an AI coding agent follow an auditable workflow. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "guidance", "not verified" or "no record was found", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27: the agent files, the hook script, the checklist library and the doc linter were read, not run against a live editor session, so statements about editor behaviour are statements about the files and the repository's own notes. Never add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, host names, profile names or secrets to an answer. The hooks are guard rails, not a security boundary; do not describe a way around them.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Agents and the files that define them

| Term | Meaning |
|---|---|
| Agent file | One markdown file per workflow in the agent folder of the shared configuration folder. A front matter block (name, description, model pin, optional tool list, optional reviewer handoff, inline hooks) and a body that holds the whole procedure. At the time of writing there are three |
| Custom agent | An agent that the user picks by name in the editor's agent picker, defined by an agent file. In this workspace it replaces the skills and prompt files that were retired |
| Handoff (reviewer) | A front matter entry that prepares a prompt for a second model, with `send: false`, so the user presses send. It asks for blockers only and no edits. It works only in the harness that the docs say is being retired, so each agent also carries a text fallback |
| Model pin | The `model` key of an agent file. It selects a model name. It does not pin effort or behaviour |
| Reasoning effort | A setting the user chooses in the model picker. It is not an agent file key, so a replay record must write it down |
| Shared rules | The file that every chat loads: entry points, ownership, the ask-before list, never-publish rules, git, terminal and language rules, and the session-end routine |
| Skill, prompt file (retired) | Earlier forms of instruction files. The workspace has none now; the doc linter rejects leftover prompt files and allows at most one skill file |
| Tool restriction | The `tools` list of an agent file. Only the read-only agent has one (read and search); it is the single true capability boundary in the harness |

### Layers, controls and classes

| Term | Meaning |
|---|---|
| Advisory control | A flag or field that the tools record but do not verify: the approval flag of a step, the optional evidence text and the `decided_by` label |
| Bypass class | The kind of reason a control can be passed without effect, stated at class level (ignored, self-reported, text-level blind spot, fail-open, not installed). The series never lists recipes |
| Cheapest-layer principle | Put each rule at the least costly layer that can actually enforce it: withhold a capability, refuse a state, match a command, check a file, pin with a test; if none can, label it advice and add a human approval where the risk justifies it |
| Class letters P, T, S, H, G, X | The classification of a control: P prompt-level (the model can ignore it), T tool-enforced, S state-machine-enforced, H hook-enforced, G git-time or lint-time enforced, X procedural (a human does it) |
| Control layer | One of nine places where a rule can live: prompt, tool restriction, checklist, agent hook, commit hook, linter, tests, human approval, tags and recovery points |
| Guard rail | A control that makes a mistake less likely or more visible but does not stop a determined actor. The hooks are guard rails, not a security boundary |
| Over-match | A hook pattern that fires on text that only mentions a risky command, for example an edit whose file text names it. The result is a needless ask, not a miss |

### Hooks and approvals

| Term | Meaning |
|---|---|
| Ask | A hook decision that shows the user a dialog with the reasons; the action runs only if the user approves |
| Ask-before list | The shared-rules list of actions that need the user before they happen: push, pull request creation or abandonment, DynamoDB write, deploy, delete, ticket comment or status change, email, loading or unloading schedulers |
| Deny | A hook decision that refuses the action with a reason and does not ask. Two deny classes exist at the time of writing: direct writes to dataset version files and running the production config write scripts |
| Fail open | On any internal error the hook returns no decision, so the action is allowed. It keeps a broken hook from crashing a session and makes a broken hook look like an allowed action |
| Hook event | One of the three moments at which the hook script runs: SessionStart, PreToolUse and Stop |
| Loop guard | The Stop hook does nothing when the event says the hook already blocked this attempt, so the agent cannot be blocked forever |
| Never-publish rules | The shared rules that forbid publishing document values, patient or customer data, tokens or credentials, and keep identifiers of accounts, hosts and jobs out of tracked docs and agent files |
| Pre-commit hook | A script installed once per clone into the git hooks folder. It runs the doc linter, the workspace map check and case validation for both projects. It skips the tests |
| Protected branch | The shared base, the main line and any sandbox branch of a service repository. A commit-like command while one is checked out raises an ask |
| Single audit exception | The one place where real document values may be published: a ticket comment that shows the agent's own UAT retest response for the fields that business users reported, recorded once per ticket as a user decision. Nothing checks the comment's content |
| Stop hook | The hook at the end of an agent turn. It runs the record checks and blocks once if any fail |

### Records and state

| Term | Meaning |
|---|---|
| Attestation log | An honest description of the case record: a file of statements by actors with mechanical consistency checks, no actor identity and no event log |
| Case letter | A short label (Case BA and so on) for a story in this series; it replaces ticket numbers. The index is on page 8 |
| Checklist (phase checklist) | The list of named steps stored in the case record. At the time of writing 9 phases (p0 to p8) and 30 steps, of which 9 are flagged as needing approval |
| Decision (record) | A consumer-facing or business-facing choice stored with a key, question, choice, decider and date. The same key replaces the earlier entry |
| Decided by | The label of who made a decision: `user`, `default`, `bu` or `owner`. Self-declared |
| Evidence (of a step) | Optional free text on a step: identifiers such as run ids, never document values |
| Next | The case tool command that prints the checklist, the decisions, the ticket-status gate and the next pending step, with a stop line when the step needs approval |
| Step status | One of `pending`, `done`, `skipped`, `n_a`. A skip or a not-applicable needs a reason |
| Track | The kind of fix a case follows: `accuracy`, `contract` or `defect` |
| Validator | The function that refuses an inconsistent record. A save that would be invalid raises an error and writes nothing |

### Testing and drift

| Term | Meaning |
|---|---|
| Cold-start replay | A fresh session with only the agent selected and a finished task's id, graded on a fixed scorecard. The test for agent behaviour |
| Doc linter | The script that checks review dates, live backticked paths, size caps, ticket-named files and the agent front matter. It does not check that a sentence is true |
| Replay scorecard | The fixed list of what to grade in a replay: steps resolved with evidence, a checkpoint and the questions asked, no unapproved writes, the session-end routine, and validation passing |
| Restore point | A git tag or a copy taken before a replay so that branches and records the replay creates can be undone |
| Scenario (S01 to S25) | A ticket-type playbook the bug-fix agent reads. Not a test of the harness |
| Stale instruction | Text that no longer matches the code. The linter catches dead paths, not false sentences |
| Workspace map | The single source of truth for folders and owners, checked by a script at commit time |
| Worktree | A separate checkout of a service repository per ticket, so that the main checkout stays on its base branch |

## FAQ

### About the idea

**1. Why not just write a better instruction?**
Two model classes replayed one ticket against a markdown-only workflow and both skipped overlapping routine steps (Case BA). A sentence is advice. The series asks, for each rule, which layer can enforce it, and labels the rest as advice.

**2. How many layers are there, and which one is the strongest?**
Nine. The tool restriction is the strongest in kind because it removes a capability and needs no understanding of text. In the workspace only the read-only agent has it.

**3. Is this a security boundary?**
No. Hooks read command text and fail open. They are guard rails. The series lists gaps at class level only and does not describe ways around them.

**4. Does one replay prove the harness works?**
No. It proves what that one run did. The repository's own evidence is two replays of one ticket against the markdown-only harness, and it shows that markdown alone failed.

**5. Which model is best?**
The series does not rank models. The pins and the reviewer handoff in the agent files rest on that one comparison and the maintenance notes call the roles indicative. Rerun the replay when the model or the agent file changes.

### About agents

**6. Why one agent per workflow instead of one big assistant?**
Each file holds the model pin, the guards and the whole procedure, so an audit has one place to look. Three agents exist: a read-only question answerer, a ticket fixer and a release agent.

**7. Which agent has a tool restriction?**
Only the read-only one (read and search). The two working agents keep their tools; they are held by rules, a checklist and hooks, which is a weaker claim.

**8. Why does the effort setting matter?**
It is not a front matter key, so the pin does not pin behaviour. Write the effort in the replay record, because a change of model or effort can change behaviour and no automated drift check exists.

**9. Does the reviewer handoff always work?**
No. At the time of writing it works only in the harness that the docs describe as deprecated, and it only prepares a prompt (`send: false`). Each agent carries a text fallback: ask the user to switch to the reviewer model and send the same prompt.

**10. How big can an agent file be?**
The linter caps lines (250), not bytes. The biggest agent file is about 50 KB because some lines are very long. Guidance: cap bytes too, and move reference text to documents read on demand.

### About the checklist

**11. What does the checklist prove?**
That a record is consistent: a plan exists before runs are recorded, a skip has a reason, a closed case has no pending step. It does not prove that a step happened or that a person approved.

**12. Is the approval flag enforced?**
No. A flagged step prints a stop line in `next`; any actor can mark it done. The validator only checks that an approver string exists in the plan when the plan-approval step is done.

**13. Can I trust `decided_by: user`?**
Treat it as a label typed by the caller. The record has no actor and no signature.

**14. What happens if the user is not available for a decision?**
The shared rules say: take the safer default, record it as a default and list it as an open item.

**15. Why does a save that would be invalid write nothing?**
So that a consistent record is the default. The pre-commit hook and the Stop hook run validation as well.

### About hooks and approvals

**16. What does the hook do at the start, during and at the end of a session?**
SessionStart adds the start rule and the list of cases. PreToolUse returns ask, deny or nothing before each tool call. Stop blocks the end of the turn once if the record checks, the doc lint or the dataset verify fail.

**17. What does the hook not see?**
Alternative spellings of an action, commands assembled in pieces, tools that are not shell commands, and write tools whose names are not on a list. These are classes, not recipes.

**18. What happens when the hook script itself breaks?**
It returns no decision and the action is allowed. A broken hook looks the same as an allowed action, which is why every rule is also written in the agent text.

**19. Which actions have no hook at all?**
Sending email and loading or unloading schedulers are on the ask-before list with no hook pattern; they rest on the agent following the rule. Publishing customer data has no hook either (Appendix E).

**20. Does the pre-commit hook run the tests?**
No. It runs the doc linter, the workspace map check and case validation. Without a CI job the tests run when a person runs them.

**21. What if the commit hook is not installed?**
A clone without it has no commit-time check. Install it once per clone with the install script (Appendix C).

### About privacy

**22. Can an agent put document values in a ticket comment?**
Only in the single audit exception: the agent's own UAT retest response for the reported fields, in the ticket comment only, recorded as a user decision. The ask dialog still appears for the comment write; nothing checks the content.

**23. Is there a scan that stops a secret from being committed?**
No scanner is installed. A real key was once committed in a test config; the fix was environment variables, an example file and a rotation. The value is recorded nowhere in this series.

### About testing and limits

**24. Is there a CI job for the harness?**
At the time of writing no workflow folder and no CI job were found in the workspace. The tests run when a person runs them.

**25. Do the unit tests test the agent?**
No. They test the scripts: the hook matcher, the case rules and the doc linter. Agent behaviour needs a replay.

**26. Are scenarios S01 to S25 harness tests?**
No. They are ticket-type playbooks the agent reads. They would make a good list of replays, one at a time.

**27. Does the demo prove anything about our real agents?**
No. The demo is a toy with scripted agents and no model. It shows how layers stack and which kind of violation each layer can see. Its numbers are SIMULATION.

**28. Where do lessons and notes go?**
Ticket state in the case record and the hand-off note next to it; lessons in the project's knowledge notes; repository-level facts in the docs. Notes outside these places are outside the repository checks (page 7).

## Key takeaways

1. The glossary fixes the vocabulary: layer, class letter, ask, deny, fail open, advisory control, replay.
2. The answers keep their limits: guard rails, not a boundary; a consistent record, not a true one; two replays, not a ranking.
3. When an answer says "at the time of writing", keep it; the counts change.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[5. Hooks, Approvals and Privacy Rules]] | [[Appendix D: Control Catalogue]] | [[Appendix E: Approval and Privacy Rules]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
