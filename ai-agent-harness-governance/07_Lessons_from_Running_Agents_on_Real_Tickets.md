# 7. Lessons from Running Agents on Real Tickets

Navigation: Previous: [[6. Testing the Harness Itself]] | [[Home]] | Next: [[8. Case Studies: When the Agent Took a Shortcut]]

---

**Time:** 8 minutes.
**Say this:** "These are the lessons we paid for. Each one has a pointer to where the evidence lives, such as the lessons file, the maintenance notes, an archived audit, a test or an agent rule. They come in seven groups: instructions, tools and hooks, models, the terminal, memory, handoff and drift. Some of them are small and boring. The boring ones are the ones the agents skipped."

## How to read this page

Each lesson has a short statement, the evidence class, and where to look. Evidence classes: **Repo** means a file or script in the repository shows it; **Test** means a test pins it; **Note** means it rests on a written note (lessons file, maintenance notes, an archived audit or a memory note) that this page could not re-run; **Experience** means repeated observation with no single record. Counts and sizes are at the time of writing. Cases are told by letter; details of the longer ones are on page 8.

## Group 1: Instructions

| # | Lesson | Evidence |
|---|---|---|
| 1 | Markdown alone does not make an agent follow a workflow. Two model classes replaying one ticket skipped overlapping routine steps. The fix was a checklist that a script prints and validates, plus a commit-time check. (Case BA) | Note: archived replay audits and the memory notes on agent workflow |
| 2 | Keep the state outside the chat. The checklist lives in the case record, and `next` prints the next mandatory step with a stop sign on steps that need approval. | Repo: the case scripts; Test: case tests |
| 3 | Name the unglamorous steps. Lint, dry run, fetch, trace and split commits were the first things skipped; once each has a step id, skipping needs a written reason. | Test: workflow rule test; Repo: the step table |
| 4 | Instruction text rots like code. A checklist hint points to a retired file, a repeat count disagrees with the agent file, a "not built" list names a control that now exists. Lint checks that paths exist, not that sentences are true. (Case BF) | Repo: comparing the step text with the agent file |
| 5 | Size is not only lines. The agent file has a line cap, and the biggest agent file is about 50 KB because some lines are very long. A cap on lines can be met by long lines; a cap on bytes cannot. Move reference text to documents read on demand. | Repo: the lint constant and the file sizes |
| 6 | One owner per fact; link, do not copy. Copies of the "newest dataset" drifted in four places after a new frozen version. (Case BI) | Note: the lessons file; Repo: the pin module |
| 7 | Replace the sentence with a check where you can. A pinned dataset version is a recorded value with a validator rule, not a reminder to look for the newest. | Test: dataset pin tests |

## Group 2: Tools, hooks and approvals

| # | Lesson | Evidence |
|---|---|---|
| 8 | Hooks are guard rails, not walls. They read command text, so alternative spellings and non-shell tools can slip past, and some rules over-match. Keep each rule in the agent text as well. (Case BH) | Test: hook tests pin the matched classes; Repo: the hook script |
| 9 | A hook that fails open is safe for availability and weak for assurance: a broken hook looks the same as an allowed action. | Repo: the hook's error handling |
| 10 | Do not rely on a typed confirmation phrase for a dangerous write. The production push and restore are run by the human in their own terminal, and the script names are denied for the agent. | Repo: the release agent principles; Test: deny test |
| 11 | A validator proves consistency, not truth. Any actor can mark a step done, evidence is optional, and the label of who decided is self-declared. Read the case as an attestation log. | Repo: the validator code |
| 12 | The hook checks the state at the end, not the behaviour of the session. The Stop hook cannot know whether the handoff was updated or a test was run. | Repo: the Stop logic |
| 13 | A read-only role is made by the tool list, not by a sentence. Only the question-answering agent has a tool restriction, and that is the single capability boundary in the harness. | Repo: the agent front matter |
| 14 | Name lists age. The ticket-system rule matches a list of tool names; a write tool not on the list is not covered. Review the list when the integration changes. (Case BH) | Repo: the hook; Test: only two names pinned |

## Group 3: Models

| # | Lesson | Evidence |
|---|---|---|
| 15 | Choose the model by role, from replays, and say how small the sample is. The notes record that a medium-effort run of one class executed the workflow, a stronger class reviews the diff, and another class wrote an honest audit but chose the wider design. That is two replays of one ticket. | Note: maintenance notes and archived audits |
| 16 | Effort is not a front-matter field, so the pin does not pin behaviour. Record the model and effort of each session; a change of either can change behaviour and no automated drift check exists. | Note: maintenance notes |
| 17 | A model can read the same region two ways within one run, so a "free" cross-check field often costs some regressions. Compare candidate and baseline in the same session, one change at a time. | Note: the agent's experiment rules |

## Group 4: Terminal and tool quirks

| # | Lesson | Evidence |
|---|---|---|
| 18 | A multi-line string passed inline to the terminal tool is garbled, and a garbled commit message was written into the git object. Write a file, run it, and use the file option for commit messages. Check the size of copied files. The rule is procedural: no hook blocks it. (Case BE) | Note: lessons file and shared rules; Experience: seen four or more times |
| 19 | A background-finished command can reset the next terminal to the workspace root. Re-enter the folder at the start of each command, and use the synchronous mode for one-shot commands. | Note: memory note |
| 20 | A newly created script often prints nothing on its first run. Run it again before concluding it is empty. | Note: shared rules |
| 21 | Test fakes must provide every attribute the code touches. A runner test once passed because an attribute error was swallowed by a try block. | Note: lessons file |
| 22 | An exported cloud profile in the shell makes a test suite hit the real service. Run the suites with the profile unset. (Case AN) | Note: lessons file |

## Group 5: Memory and notes

| # | Lesson | Evidence |
|---|---|---|
| 23 | Memory notes are outside the repository checks. They are not versioned with the code, not linted and not reviewed, so they hold stale advice and, in one case, a credential that the lessons file says it deliberately does not record. Triage them into reviewed docs and purge the source. (Case BQ) | Note: the triage record; Experience |
| 24 | Notes disagree with code, and the code is right. Verify a note against the current code before relying on it. (Case AT) | Note: earlier series |
| 25 | A credential once committed in a test config teaches a lesson that has no value in it: read keys from the environment, commit an example file, follow a rotation checklist, and do not record the value anywhere. No scanner is installed; that stays a manual control. (Case BG) | Note: lessons file |

## Group 6: Handoff, evidence and reports

| # | Lesson | Evidence |
|---|---|---|
| 26 | A cold start needs three files: the shared rules, the front page of the docs and the agent file. Anything only in chat is lost. | Note: maintenance notes |
| 27 | Write the handoff as an owner-dated record: branch, state, open items, pending approvals as open items, no customer values. | Repo: the handoff lint |
| 28 | Reports must not claim what the evidence does not show. A release report was once drafted with adjectives and with causes asserted without proof (Case BK). The rule that followed: counts, run identifiers and dates; "not identified" is an allowed answer; words like "flaky", "accident" or "no regression" are banned without proof. | Repo: the release agent's first principle |
| 29 | A pass can hide regressions. List every document whose target field got worse before writing a pass verdict; an accepted regression is a recorded decision. (Case B) | Repo: the bug-fix agent's experiment phase |
| 30 | A green result on an empty set proves nothing. The promotion tool refuses a confirmed field that the form's policy skips. (Case C) | Test: promotion test |
| 31 | Do not overwrite evidence. A trace tool that writes one fixed file name per ticket lets the second job replace the first; label each output and copy before rerunning. (Case BN) | Repo: the release agent's sixth principle |

## Group 7: Drift, environment and publication

| # | Lesson | Evidence |
|---|---|---|
| 32 | A synced folder can corrupt a repository. A cloud-sync client wrote older versions of files over newer ones, and tracked files looked modified with no edits. The workspace moved out of the synced folder. Commit by explicit path and check status after deletions. (Case BJ) | Note: lessons file |
| 33 | Config from a feature branch must not enter the mirror on the main line before it is merged, or it silently adds failures in another package's suite. Rerun all suites after config edits. (Case BO) | Note: memory note; Repo: the agent's step on config copies |
| 34 | History is part of the data when you publish. Scan tracked files for identifiers first, then publish a clean history; removing a remote afterwards does not unpublish anything, and ignored folders have no backup. | Note: lessons file |
| 35 | Sweep case-insensitively. A pattern sweep for ticket identifiers once missed a lower-case form in a folder name. (Case BP) | Repo: the linter's pattern is case-insensitive |

## The three stories that are not controls

Three lessons do not map to a hook or a rule, so they are told in short.

**Case BE.** A commit message was passed inline with line breaks. The terminal echo showed characters repeated, and the repeated characters were written into the stored message. Nothing blocked the command, because a hook sees only that it is a commit. The answer is a rule in the shared file: write the message to a file, then commit from the file. The cost of the lesson was one message that had to be corrected by hand.

**Case BJ.** Files that nobody had edited appeared as modified, and older text reappeared after deletions. The workspace lived in a folder managed by a cloud-sync client. The client had written stale content over fresh. The fix was to move the workspace out of the managed folder and to commit by explicit path. This is an environment lesson: no agent rule would have caught it.

**Case BK.** A release report was drafted in the language of a pitch. Adjectives replaced counts, and causes were stated that nobody had proven. The rule that followed is the first principle of the release agent: a number needs a run identifier, a cause needs evidence, and "not identified" is a valid result.

## What this page does not claim

- The evidence classes are mixed on purpose. A Note is not a Test; where only a note backs a lesson, the table says so.
- Several lessons have no automated control. That is a finding, not a defect of the page: lessons 18, 19, 23, 25 and 34 are procedural.
- No lesson here ranks models.

## Key takeaways

1. Most lessons are about boring steps and boring environments: terminal quirks, synced folders, stale text, empty test sets.
2. Rules that nothing enforces are still worth having, if they are labelled as advice and tested by replays.
3. Notes and memory sit outside the repository checks, and that is where stale advice and one credential lived.
4. Evidence must be named, dated and not overwritten; a report claims only what the evidence shows.
5. The cheapest fix is often a named step or a one-line rule, not a new tool.

---

Related: [[1. Why Instructions Alone Do Not Make an Agent Follow a Workflow]] | [[6. Testing the Harness Itself]] | [[8. Case Studies: When the Agent Took a Shortcut]] | [[Appendix G: Common Mistakes]] | [[Appendix D: Control Catalogue]]

Navigation: Previous: [[6. Testing the Harness Itself]] | [[Home]] | Next: [[8. Case Studies: When the Agent Took a Shortcut]]
