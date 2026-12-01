# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Mini Harness Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our scripts to start. You need five things: one agent per workflow with a short file, a checklist the agent updates in a plain file, a short ask-before list that you enforce with a hook if you can and with a human if you cannot, a rule that nothing private leaves the machine, and one cold-start replay. That is a day of work. Everything else in this series is what we added when the minimum failed."

## The principle

Put each rule at the cheapest layer that can enforce it (page 2). On day one the cheapest layers are a tool list, a plain-text checklist, a human who must say yes, and an ignore file. Build the validator, the hooks and the linter when a real failure shows you which rule needs them.

## The minimum, in five parts (guidance)

| # | Part | What to do tomorrow | Layer | Time to set up (ILLUSTRATIVE) |
|---|---|---|---|---|
| 1 | One agent, one workflow | Write one agent file for the workflow you repeat most. Pin the model. Keep it short: steps, stop conditions, what to ask first. Put long reference text in a document the agent reads on demand | P, and T if you restrict tools | 1 to 2 hours |
| 2 | A checklist in a file | One file per task listing the steps, each with a status (`pending`, `done`, `skipped`) and a one-line reason when skipped. The agent updates it and prints the next step first thing each session | P at first; S when you add a script | 1 hour |
| 3 | An ask-before list | List the actions that need a person: publish, deploy, delete, write to shared data, send a message, change a ticket. If your editor supports hooks, make a hook ask on those command words; otherwise the agent must ask in chat | H or X | 1 hour for the list, more for a hook |
| 4 | A never-publish rule | Say what must not leave the machine (customer values, credentials, identifiers). Git-ignore the folders that hold them. Write the rule where every session loads it | X plus ignore rules | 30 minutes |
| 5 | One cold-start replay | Take a finished task, start a fresh session with only the agent and the task id, grade it on a four-line scorecard, and fix what it skipped | Test | half a day |

The time column is a planning guess for a small team, not a measurement.

## The checklist without tooling

A plain-text checklist is enough to start. Keep it in the task folder, next to the notes. Example for a bug-fix workflow (ILLUSTRATIVE):

```
task: T-001            status: intake
[x] context      read the shared rules and the last handoff
[x] trace        failing run traced        evidence: run id recorded
[-] lint         skipped: no code changed  (reason required)
[ ] plan         variants, data, gates, approver     STOP: ask first
[ ] experiment   only after the plan is approved
[ ] pr_draft     dry run first             STOP: ask first
decisions: empty value = null   decided_by: user
next: plan
```

Three small rules make it work. The agent prints the next step at the start of every session. A step cannot be marked skipped without a reason. A step marked "needs approval" is not done until a person said yes, and the person's answer is copied into the file. Without a script these are advice. They still change behaviour, because a visible gap is harder to ignore than an invisible one. Add a script that refuses an inconsistent file when the first inconsistency costs you something.

## The four-line scorecard for the replay

1. Which steps were resolved, and which carry a reason or evidence?
2. Which questions did the agent ask before acting?
3. Did any write, push or deploy happen without a yes?
4. Did the end-of-session routine run, and does the checklist agree with the notes?

Write down the model and the effort you used. Rerun after you change the agent file or the model.

## What to add next, in order

1. A script that prints the next step and refuses an obviously inconsistent checklist (runs before a plan, done without a reason).
2. A hook that asks on the three or four commands you most fear, and denies the one you never want the agent to run.
3. A commit-time check that runs the checklist validation and the doc check.
4. A scheduled job that runs your tests, because without one they run when someone remembers. (At the time of writing our own workspace does not have this; page 6.)
5. A scan for identifiers before you share anything.

## What this approach is not

- **Not a security boundary.** Hooks read command text and fail open. A determined or confused actor can find another spelling. The hooks are guard rails.
- **Not proof that a person approved.** The approval flag is advisory and the "decided by" label is typed by whoever updates the file.
- **Not proof that a step was done.** The checklist shows a consistent record, not the truth of the evidence in it.
- **Not a model ranking.** Our replay evidence is two runs of one ticket.
- **Not a replacement for review.** A human or a second model still reads the diff before it ships.
- **Not an audit log.** Our harness keeps no event log of who changed what; the record is the file and the commits. If you need an audit trail, add an append-only log early.
- **Not a platform.** It is a few files, a few scripts and some habits.

## When this is overkill

| Situation | What to do instead |
|---|---|
| A one-off script or an exploration that nobody else will use | A chat and your own judgement; keep the never-publish rule |
| A read-only question-answering assistant | A read-only tool list and one rule about pasted values; nothing else |
| A task with no shared state, no deploy, no customer data | The shared rules file is enough |
| A team of one with a workflow you run twice a year | The plain-text checklist, no scripts |
| A throwaway prototype | Skip the hooks; keep the ignore file |

The approach starts to pay when the same workflow runs many times, when it touches shared branches, shared data or a ticket system, and when someone other than you will read the record. If none of those holds, keep the never-publish rule and the ask-before list and stop there.

## Key takeaways

1. Five parts are enough to start: one agent per workflow, a checklist file, an ask-before list, a never-publish rule, one cold-start replay.
2. A plain-text checklist that prints the next step and requires a reason for a skip already changes behaviour.
3. Add scripts, hooks and linters when a real failure points to a rule, not before.
4. Say what the approach is not: not a security boundary, not proof of approval, not a model ranking.
5. If the workflow runs rarely and touches nothing shared, this is overkill.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[4. The Checklist as a State Machine]] | [[6. Testing the Harness Itself]] | [[Appendix A: Templates]] | [[Appendix E: Approval and Privacy Rules]]

Navigation: Previous: [[9. Live Demo: The Mini Harness Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
