# 1. Why Instructions Alone Do Not Make an Agent Follow a Workflow

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Layers of Control and What Each One Can Enforce]]

---

**Time:** 3 minutes.
**Say this:** "We wrote the workflow down in plain markdown. Two different models read it and both skipped the steps that are boring: the trace, the plan, the lint run, the dry run. That is not a bug in the models. A sentence in a file is advice, and an agent under pressure treats advice as optional. So the question of this series is not how to write a better instruction. It is which rules need something stronger than an instruction, and what that something is."

## The situation in one picture

The workspace has one workflow that an agent runs again and again: a BU or Jira bug goes through intake, a trace of the failing job, a root-cause call, a plan, an experiment, a fix branch, a pull request draft, deployment to DEV and UAT, drafts for Jira, and a wrap-up. Every step is written down. The first version of that harness was exactly that: a long markdown procedure.

Then the same real ticket was replayed in a fresh session by two different model classes (Case BA). The project's notes record the result: in the markdown-only harness both runs missed several steps, including the trace of the failing job, a written plan before spending model calls, the recorded decisions about consumer-facing choices, the split of code and config into separate commits, the lint run and the dry run of the pull request. The sample is two replays of one ticket. It is not a statistical result. It was enough to change the design.

The repository documents what changed: a checklist stored next to each ticket that a script prints and validates, hooks that ask or deny before risky commands, and a commit-time check. The rest of this series explains each piece and its limits.

## Five failure modes

| # | Failure mode | What it looks like | Why advice does not stop it |
|---|---|---|---|
| 1 | Skip | A step never happens, and nobody wrote down why | The agent can always find a locally sensible reason to move on |
| 2 | Shortcut | The step happens in a weaker form, or in the wrong order | The weaker form looks the same in the chat summary |
| 3 | Over-eager action | The agent acts where a human should have approved first | The rule was one sentence among thousands of tokens |
| 4 | Silent assumption | A choice that belongs to someone else is made without asking | The choice looks like an implementation detail from inside the code |
| 5 | Stale instruction | The agent follows text that no longer matches the code | Nothing compares the text with the code |

### Failure mode 1: skip

ILLUSTRATIVE vignette. A session starts the intake. The first read-only call to the cloud log service fails because the login expired. The agent notes it, carries on with the local reading of the code, and the trace step is never run. Nothing in the markdown procedure creates a record of the skip. The root cause in the case rests on local reasoning and the text of the ticket, and the final summary does not say so. In Case BD this is what happened. The repository answer has two parts: the step has a name, and marking it "skipped" without a reason is refused by the validator. The agent text also says the opposite of what the agent did: ask the user to log in; never skip the trace silently.

### Failure mode 2: shortcut

ILLUSTRATIVE vignette. A fix is implemented and tested locally. The agent has a plan in its head, so it runs the experiment first and writes the plan afterwards, or never. The model calls are already spent when anyone asks which variants, which documents, which gates and who approves. In Case BB the experiment runs were recorded in the case with no plan at all. The repository answer is a validate rule: runs recorded while the plan step is still pending and the plan is empty make the validator fail. The rule does not prove the plan was approved before the runs. It proves that a plan exists.

### Failure mode 3: over-eager action

ILLUSTRATIVE vignette. The service repository has a shared integration branch. The agent finishes a fix and commits while the shared branch is checked out. The commit is then moved to a feature branch and the shared branch is restored. Nothing was pushed, so no harm followed, but only because the agent noticed. In Case BC this was the sequence. The answers are a hook that asks before a commit, merge, cherry-pick or revert on a protected branch of the service repository, and a rule that each ticket works in its own git worktree so that the main checkout never needs to switch.

### Failure mode 4: silent assumption

ILLUSTRATIVE vignette. A field's value is right but the consumer of the API needs a list instead of text. There are two designs: change a shared builder for every form, or add a per-form switch whose revert is removing one key. Which one is chosen, and what an empty value looks like (`null` or `[]`), are decisions for the owner and the consumer, not for the agent. In Case BA one replay chose the design with the wider reach and skipped the experiment; the other chose the per-form switch and ran the staged experiment. Case F is the story of that kind of fix when it is done well. The repository answer is a recorded decision with a label for who decided (`user`, `default`, `bu` or `owner`) and a four-line start reply in which the agent lists the open decisions before it works.

### Failure mode 5: stale instruction

ILLUSTRATIVE vignette. The checklist printed for the agent has a "how" text for a step. The text points to a guide file that was retired some weeks earlier. Another step says three repeats for the baseline, while the agent file says to run one baseline and one candidate first and the remaining repeats only after an improvement (Case BF). A third example sits in the release agent: a list of "planned, not built" improvements still names a hook rule that has since been built. Case AT in an earlier series is the same lesson for notes: they disagreed with the code, and the code was right. The repository has a linter that checks that paths and dates exist. It does not check that sentences are true. Page 7 returns to this.

## Why the replay finding matters

| Observation | Meaning |
|---|---|
| Different model classes skipped overlapping steps | The cause is the form of the instruction, not one model |
| The skipped steps were the unglamorous ones: trace, plan, lint, dry run, split commits | An agent optimises for visible progress; invisible steps lose |
| The written audit of one replay lists its own skipped steps candidly | The information exists; the harness must ask for it at the right time, not at the end |
| In the records on file, neither replay pushed, deployed or posted to the ticket system | Restraint on the dangerous actions was better than restraint on the routine ones |
| Sample: two replays, one ticket | Indicative only; no ranking of models follows |

## What this series does with it

It treats every rule in the workflow as having a cheapest enforcing layer. A rule that no layer can enforce stays a sentence, and the sentence is labelled as advice. Page 2 lists the layers. Page 4 shows the layer that came out of the replays (the checklist). Page 5 shows the hooks. Page 6 shows how to test all of it.

## The same session, before and after

ILLUSTRATIVE. Same ticket type, same agent task.

| | Markdown-only harness | With the checklist and hooks |
|---|---|---|
| What is the next step? | Whatever the model remembers | `case.py next` prints it, with a stop sign on steps that need approval |
| A skipped step | Invisible | Needs a written reason or the validator fails |
| Runs before a plan | Possible and silent | The validator fails |
| A commit on the shared branch | Possible | The hook asks |
| A push | One sentence in a file | The hook asks |
| Ending the session with a broken record | Possible | The Stop hook blocks once and prints the problem |
| Who approved what | Chat history | A label in the case, still self-declared |

The right column is not a guarantee. Pages 4 and 5 say exactly where it is weaker than it looks.

## Key takeaways

1. Plain-language workflow files are advice. Two model classes replaying one ticket both missed boring steps; the sample is small, the direction was enough to change the design.
2. Five failure modes recur: skip, shortcut, over-eager action, silent assumption, stale instruction. Each has a different cheapest control.
3. Every control in this series came from a named failure, not from a design exercise.
4. A rule with no enforcing layer is still a useful rule, if it is labelled as advice.
5. Instructions rot too: nothing compares the text with the code unless you build that check.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[4. The Checklist as a State Machine]] | [[7. Lessons from Running Agents on Real Tickets]] | [[8. Case Studies: When the Agent Took a Shortcut]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Layers of Control and What Each One Can Enforce]]
