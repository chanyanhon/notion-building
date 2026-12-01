# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need the agent, the hooks or the dashboard to start. You need one folder per ticket, the original document, a reproduction, a permanent test for every confirmed bug, and a rule that anything shared needs a yes. Everything else is enforcement of those habits."

Three kinds of statement are mixed on this page. RULES are what our repository enforces today. GUIDANCE is what this series suggests for a team that starts smaller. DEMO CHOICES are what the demo repo does for teaching. Each section says which it is.

## The six habits (guidance)

Copy this list into your own tracker as to-do items.

- [ ] **One folder per ticket.** Put a status file and a `handoff.md` in it. Templates: [[Appendix A: Templates]].
- [ ] **Download the original document** from storage, not from the ticket. Record file name, size and SHA-256, and compare with the BU copy.
- [ ] **Reproduce before fixing.** If you cannot reproduce the BU value on the original, do not claim a fix. "Not reproducible" with repeat counts is a valid outcome (Case E).
- [ ] **Promote every confirmed bug into a regression set**, with only the confirmed fields, and rerun the whole set on every change. Check that the fields are actually scored (Case C).
- [ ] **Add approval gates** for anything shared: deploy, Jira status, database write, email, push.
- [ ] **Write a knowledge note per form** after every ticket: bug faced, what you tried, the gotcha.

Add two cheap rules once the habits stick: one working copy (worktree or clone) per ticket, so parallel tickets do not switch each other's branch; and only counts, hashes and field names in anything shared.

## What each habit protects against

| Habit | Protects against | Real case |
|---|---|---|
| Folder per ticket | "What did we do three weeks ago?" | page 2 |
| Original document | Analysing an edited screenshot or the wrong job (Case H) | page 4 |
| Reproduce first | Fixing something already fixed, or shipping nothing and not saying so (Case E) | page 4 |
| Regression set | The same bug returning; a new fix breaking an old ticket | page 6 |
| Approval gates | A push or a status change nobody agreed to | Appendix E |
| Knowledge note | Re-learning the same gotcha on the next ticket | page 2 |

## What the tooling adds (rule)

At the time of writing our repository adds four layers on top of the habits: a case tool with a checklist of nine phases and 30 steps that prints the next step; a validator that fails on a skipped step without a reason; hooks that ask before risky commands, deny a few writes and refuse to end a session while checks fail; and a commit-time check. They exist because markdown instructions alone were not followed: two replays of one ticket by two model classes with the same text both skipped routine steps (Case BA; told in the package "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit"). A human team can start with the template and discipline.

## Suggested rollout (guidance, not a rule)

| When | Step |
|---|---|
| Week 1 | Use the folder and handoff template on new tickets only |
| Week 2 | Start the regression set with the next fixed ticket; keep the original and a hash for every ticket |
| Week 3 | Add the approval list and the knowledge notes |
| Later | Add a checklist file and a validator; then, if you use an AI coding agent, hooks |

The weeks are an example, not a measured schedule.

## What this approach is not

- It is not a guarantee that a fix is right: it shows what was tested and what was not.
- It is not a Jira replacement. Jira holds the conversation and the status; the case folder holds evidence and decisions.
- It is not an approval system. A label such as "approved by" in a case is self-declared; the real approval is a person saying yes.
- It does not find bugs no one reported, and one document does not prove recall.
- It is not automatic: much of the agent's discipline is text plus a few hooks, and the hooks match text patterns, so they miss other spellings and non-shell tools (Case BH).
- It does not replace the owner's decisions about consumer-facing behaviour; it only records them.

## When this is overkill

| Situation | Better |
|---|---|
| One engineer, a few tickets a quarter | A note file per ticket and a list of confirmed cases |
| A throwaway prototype with no consumers | Skip the regression set; keep the reproduction |
| Tickets that are requirements changes, not defects | Decide with the owner; record the decision, skip experiments |
| No ground truth and no way to get a confirmed value | Keep the evidence and the "pending" status; do not build a set from system output |
| A team that will not read the output of a validator | Fix the habit first; a stricter tool will only be bypassed |

## Key takeaways

1. Six habits carry most of the value: folder, original, reproduction, regression set, approvals, knowledge notes.
2. Start on new tickets only; do not retrofit old ones.
3. The tooling enforces the habits; it does not replace them (Case BA).
4. Be clear about what this is not: no proof of correctness, no approval system, no bug finder.
5. If the team is small and the volume low, a folder and a checklist are enough.

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[Appendix A: Templates]] | [[Appendix E: Decision and Approval Rules]]

Navigation: Previous: [[9. Live Demo: The Bugfix Workflow Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
