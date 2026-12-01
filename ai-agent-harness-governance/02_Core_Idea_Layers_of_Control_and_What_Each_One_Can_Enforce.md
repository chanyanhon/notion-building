# 2. Core Idea: Layers of Control and What Each One Can Enforce

Navigation: Previous: [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]] | [[Home]] | Next: [[3. The Agent Design: One Agent per Audited Workflow]]

---

**Time:** 4 minutes.
**Say this:** "There is no single place to put a rule. There are nine layers, and each one can enforce some things and not others. A prompt can say anything and enforce nothing. A tool list can enforce a lot and say almost nothing. The rule of this series: put every rule at the cheapest layer that can actually enforce it, and when no layer can, label the rule as advice. Then the people who read your harness know what is a wall and what is a sign."

## The idea

A rule has two parts: what it says and what stops a breach. Teams write the first part and assume the second. The layers below are the possible "second parts". The repository uses all nine. None of them is complete, and the useful question for each is what it cannot see.

Letters used in this series for the class of a control (taken from the repository's own classification in its maintenance notes and checked against the code):

| Class | Meaning |
|---|---|
| P | Prompt-level: the model can ignore it |
| T | Tool-enforced: the platform withholds a capability |
| S | State-machine-enforced: a validator refuses an inconsistent record |
| H | Hook-enforced: a script returns ask, deny or block |
| G | Git-time or lint-time enforced: a check runs at commit or at the end of a session |
| X | Procedural: a human does it |

## The nine layers

| # | Layer | Where it lives | Can enforce | Cannot enforce | Bypass class |
|---|---|---|---|---|---|
| 1 | Prompt-level rules | Shared-rules file loaded in every chat; text inside each agent file | Nothing by itself; it shapes what the model tries | Any breach; it does not see actions | Ignored, forgotten, outweighed by the task |
| 2 | Tool restriction | `tools:` list in an agent's front matter | That an agent has no edit, run, ticket or git capability at all | Anything about agents that keep their tools | None for the restricted agent; no effect on the others |
| 3 | Checklist state machine | `case.json` plus `case.py` and its library | That a record is internally consistent (a plan exists before runs, a skip has a reason, a close has no pending steps) | That a step really happened, that a person really approved, that evidence is true | Self-reported state; hand edit that stays consistent |
| 4 | Agent hooks | `agent_hooks.py`, declared inline in each workflow agent | An ask or a deny before a matched tool call; a block of the end of a session once | Actions whose text it does not match; anything when it raises an error | Text-level blind spots; fail-open; harness support |
| 5 | Git pre-commit hook | `ocr_eval_projects/scripts/hooks/pre-commit`, installed per clone | That a commit fails when the doc linter, the workspace map check or case validation fails | The test suites, config sync, dataset verification; anything on a clone where it is not installed | Not installed; removed; skipped with a flag that the agent hook turns into an ask |
| 6 | Linter | `check_docs.py` and the library behind it | Freshness dates, live paths, size caps, ticket-named files, agent front matter | Whether a sentence is true | Content that is well formed and wrong |
| 7 | Tests | `ocr_eval_projects/tests/` and the two other test folders | That the scripts behave as intended on the cases tested | The agent; the editor wiring; patterns nobody wrote a test for | Not run; no automatic trigger |
| 8 | Human approval | Ask-before list in the shared rules; ask dialogs from hooks; the user's answer | A person decides before a risky action | Anything the person is not shown | Not asked; asked in words the person cannot judge; label recorded without a person |
| 9 | Tags and recovery points | Git tags before destructive work; MLflow tags that link runs to a ticket | A way back, and a way to find what ran | Prevention | Not created |

The last layer is different in kind. It does not prevent; it makes the consequence smaller and the evidence findable.

```mermaid
flowchart TD
  A["Agent proposes an action"] --> B{"Is the capability withheld by the tool list?"}
  B -->|yes| X["Action impossible: stop"]
  B -->|no| C{"Does a hook rule match the command text?"}
  C -->|deny| D["Denied: the user must run it"]
  C -->|ask| E{"User approves?"}
  E -->|no| F["Not done"]
  E -->|yes| G["Action runs"]
  C -->|no match| G
  G --> H["Agent marks a checklist step"]
  H --> I{"Does validate accept the record?"}
  I -->|no| J["Record refused: fix it"]
  I -->|yes| K["Commit: pre-commit and lint run"]
  K --> L["Session end: Stop hook runs the same checks once"]
```

Read the diagram from the top: the earlier a layer acts, the less it needs to understand. The tool list needs no understanding. The hook needs the text of the command. The checklist needs a record. The lint needs files. Human approval needs a person who understands what they are shown.

## The principle: the cheapest layer that can enforce it

"Cheapest" means the least maintenance, the least judgement and the most certain behaviour. Ask the layers in this order for any new rule.

1. Can a capability be withheld? If the agent should never edit, withhold edit. This is the only layer here that does not depend on text.
2. Can a state be refused? If the rule is "X must exist before Y", make the validator fail when Y is recorded without X.
3. Can a command be recognised? If the rule is "ask before this action", write a hook pattern, and keep the rule in the agent text too.
4. Can a file be checked at commit time? Dates, paths and sizes can.
5. Can a test pin the behaviour of the script behind it?
6. If none of these, write the sentence and label it advice. Add a human approval where the risk justifies it.

ILLUSTRATIVE worked example. New rule: "the agent must never change the ground-truth version files of a dataset by hand; only the dataset tool writes them". Layer 1 does not apply, because the same agent legitimately edits other files. Layer 2 does not apply, because no record is involved. Layer 3 does: a hook denies a write whose path matches the version files unless the command is the dataset tool. That rule exists in the repository and is covered by tests. Layer 5 pins its behaviour. The rule also stays in the agent text, because the hook sees command text and a different tool might write the file. Page 5 gives the limits.

## What is enforced and what is advice

A selection of real rules, with the class they have today (the full list is in [[Appendix D: Control Catalogue]]).

| Rule | Written in | Enforced how |
|---|---|---|
| The read-only agent cannot edit, run commands or call the ticket system | The Workspace Guide front matter | T |
| Ask before push, pull request creation, DynamoDB writes, deploys | Shared rules | H ask on matched command text; the rest is P |
| The agent never runs the production config write scripts | Release agent, principle 4 | H deny on script names, plus P |
| Dataset version files are written only by the dataset tool | Agent text | H deny on path plus write marker, plus a tool check at session end |
| A plan exists before model runs are recorded | Bug-fix agent | S |
| A plan is approved before the experiment | Bug-fix agent | S weakly: the validator checks that an approver string exists, not that it came first |
| Consumer-facing choices are the user's | Shared rules | S weakly: contract-track cases need at least one recorded decision; the deciding label is self-declared |
| Customer data is never published | Shared rules | P, plus partial G (file-name and dead-path lint only; no content scan) |
| Commits on the protected branch of the service repo ask first | Hook | H |
| A session cannot end with a broken record | Agent text | H block once, per attempt |
| Docs, handoffs and knowledge stay fresh | Maintenance notes | G, with limits of 30 days for docs and 90 days for knowledge files at the time of writing |
| Sending email, loading or unloading schedulers | Shared rules | P only; no hook pattern |

## Case C and Case AN: layers need a clean test of their own

Case C: a regression case scored zero fields because the form's policy skipped them. A pass on zero fields proves nothing. The fix was a check that refuses to promote a confirmed field that the policy skips, which is a tool-level control. Case AN: a full test suite run with an exported cloud profile hit the real service. The test layer is only as good as the environment it runs in, and the repository commands for tests clear that variable. Both are reminders that a layer can look green and mean nothing.

## What this model does not give you

It does not make a layer complete. Every layer above has a column "cannot enforce", and the union of the columns is not empty. The honest summary of the repository today: one capability restriction, one state machine of consistency checks, hooks that read text, a commit check that skips the tests, and a lot of advice. That is a useful harness. It is not a security boundary.

## Key takeaways

1. A rule is a sentence plus a way to stop a breach. Most harnesses have only the sentence.
2. Nine layers exist; each has a "can enforce", a "cannot enforce" and a bypass class. Know all three.
3. Put each rule at the cheapest enforcing layer: withhold a capability, refuse a state, match a command, check a file, pin with a test, or label it advice.
4. Keep the rule in the agent text even when a hook backs it. The hook is the second line.
5. Say which rules are only advice. An auditor can work with that; a claim of full enforcement they cannot.

---

Related: [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]] | [[3. The Agent Design: One Agent per Audited Workflow]] | [[5. Hooks, Approvals and Privacy Rules]] | [[Appendix D: Control Catalogue]]

Navigation: Previous: [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]] | [[Home]] | Next: [[3. The Agent Design: One Agent per Audited Workflow]]
