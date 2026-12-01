# 1. The Pain Points

Navigation: Home: [[Home]] | Next: [[2. Core Idea: One Ticket, One Folder]]

---

**Time:** 3 minutes.
**Say this:** "Every bug ticket starts the same way: someone says a value is wrong. What goes wrong afterwards is rarely the fix. It is that we cannot say what we did, we tested the wrong thing, we shipped something that hurt another document, or we said 'fixed' and BU found it still wrong. Five pains, five root causes. The rest of the series is the answer to them."

## What goes wrong without a workflow

| # | Pain | Root cause | Solved on |
|---|---|---|---|
| 1 | "I cannot trace what we did for this ticket." | State lives in chat, memory and scattered files | page 2 |
| 2 | BU says "still wrong" after we said "fixed" | We tested an edited image, the wrong environment, or never reproduced the bug on the original | pages 3 and 4 |
| 3 | A fix helps the reported document and hurts others | The aggregate number hid a per-document regression, or nobody ran the earlier cases | pages 5 and 6 |
| 4 | The same bug comes back | The fix was never turned into a permanent regression case | page 6 |
| 5 | Everyone works differently, and an assistant skips routine steps | The process is prose, so nothing checks it | pages 2 and 10 |

## Pain 1: no trace of what was done

A ticket is picked up on a Monday, worked in a chat session, and put aside. Three weeks later a manager asks what was tried. The chat is gone, the run ids are in somebody's terminal history, and the notes with values are in a scratch file that nobody remembers. In Case BL the scratch scripts and the notes that held document values were left in the folder that is meant to hold evidence, so the folder could not be shared and could not be trusted either.

The cost is not only time. Without a record you cannot tell a negative result ("we tried the hint and it did not help") from "nobody tried", so the next person repeats the attempt.

## Pain 2: "fixed" on the wrong thing

Three versions of this pain appear again and again.

| Version | What happened | Case |
|---|---|---|
| Edited copy | BU attached a cropped screenshot; our analysis used it; the stored original behaved differently | Case AW |
| Wrong job | The reporter gave a job id whose stored original did not show the field at all; the right job was found later; not reproduced on the right one; a retest was requested | Case H |
| Expired record | The job record had expired by the time anyone looked; the document was rerun on UAT and a new job id replaced the old one | Case AX |

A typical sequence, told generically:
1. BU reports a wrong value and attaches a screenshot.
2. We test the screenshot. It looks fine, so we say "fixed".
3. BU re-tests the real production document and it is still wrong.

The screenshot had been cropped, and nobody downloaded the original document that the job stored. A fix that was never reproduced on the original is a guess.

## Pain 3: the fix that hurts somewhere else

In Case B a change passed the reported document, and the same change made other documents of the release set worse. A model switch fixed one document and then failed the gate. Nothing was shipped, and that was the right outcome, but only because the full set was run before the pull request. Without that run the fix would have gone live, and BU would have found the regression through the next ticket.

The older tickets are the second blind spot. A new change can make an earlier BU-reported document wrong again. If nobody reruns the earlier cases, the earlier bug returns under a new ticket number (pain 4).

## Pain 4: the bug that comes back

A fix lives in a hint, a rule or a crop. A later change to the same form moves that hint or rule. The earlier bug is back, and the earlier reporter feels ignored. The root cause is simple: the fix was never turned into a permanent test. Case AO shows the other direction: a closed ticket failed again with the identical image, config and input, and the cause could not be identified. The honest record says "not identified" and holds the proof that the controlled inputs were the same. Page 6 explains how both situations are handled.

## Pain 5: everyone works differently

Even a well-written procedure in a markdown file is advice. In Case BA the same ticket was replayed by two different model classes with the same markdown, and both skipped routine steps: the trace, a written plan before spending model calls, recorded decisions, and the lint run. That is a sample of two, not a statistic, but it was enough to change the design: a checklist that a script prints and validates, hooks, and a commit-time check. The series "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" covers that side. This series covers the workflow itself.

## What a workflow must give us

| Need | What the workflow provides |
|---|---|
| Traceability | One folder per ticket with a record that a command can print |
| Reproduction | The original document and the trace are captured on day one |
| Honest testing | A written plan, the same frozen data for both arms, gates, a per-document check |
| Memory | Each fixed bug becomes a regression case; each form has a knowledge file |
| Communication | Drafts for Jira and BU, a fixed status sequence, and no customer values in shared places |
| Control | Approval before every push, deploy, database write, Jira change and email |

## Where each pain is solved

- Tracing: [[2. Core Idea: One Ticket, One Folder]].
- Reproducing on the original and the approval flow: [[3. The Ticket Lifecycle]] and [[4. Evidence First: Intake, Trace, Original and Parity]].
- Tested on what, against which gates: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]].
- Repeat bugs and BU blame: [[6. Stopping Repeat Bugs and BU Blame]].

## Key takeaways

1. Most "bad fixes" are bad evidence: an edited image, a wrong job, an expired record or an unreproduced bug.
2. A fix that passes the reported document is only a hypothesis until the rest of the release set and the earlier cases agree (Case B).
3. A record that nobody can read, or that holds values, is the same as no record (Case BL).
4. A fix that is not turned into a permanent case will come back; a case that cannot be reproduced must say so plainly (Case AO).
5. Prose procedures get skipped; the answer is a checklist a script can read (Case BA).

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[4. Evidence First: Intake, Trace, Original and Parity]] | [[6. Stopping Repeat Bugs and BU Blame]] | [[8. Case Studies: Tickets That Went Right, Wrong or Nowhere]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: One Ticket, One Folder]]
