# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a harness problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket numbers, job identifiers or values), from the shared rules and the three agent files, from reading the hook script, the checklist library and the doc linter, and from the demo's scenarios (page 9). A row that rests on a note we could not re-run says so. Case letters refer to [[8. Case Studies: When the Agent Took a Shortcut]]. "Demo" means the toy, where every value is SIMULATION. The hooks are guard rails, not a security boundary: no row describes a way around one. Never add document values, ticket or job identifiers, pull request numbers, commit hashes, account identifiers, host names, profile names or secrets when you use these rows in a ticket or a message.

---

## Agent design

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| One big assistant with a long menu of workflows | An audit cannot say which instructions and guards applied to which work | One agent per audited workflow; the file holds the pin, the hooks and the whole procedure (page 3) |
| Assuming a `tools` list exists on an agent that has none | The agent can edit, run commands and call the ticket system; only rules and hooks hold it | Restrict tools only where the role is read-only, and say so for the others |
| Pinning a model and calling the behaviour pinned | The pin selects a name; effort is a picker setting and a model upgrade can change behaviour silently | Write model and effort in every replay record; rerun after a change |
| Treating the reviewer handoff as automatic | It only prepares a prompt (`send: false`) and works only in the harness that is being retired | Keep the text fallback: switch the model and send the same prompt |
| Letting an agent file grow because the line cap passes | The cap counts lines, not bytes; a very long line is one line | Cap bytes as well; move reference text to documents read on demand |
| Copying a step into several agents without a plan to keep them equal | The copies drift | Accept duplication only for complete procedures, and review all copies when one changes |
| Writing a rule in the agent file and assuming a hook enforces it | The hook may not match the text, or may be absent | Check the control catalogue; label a rule with no enforcing layer as advice |

## Instructions and stale text

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Expecting a better sentence to stop a skipped step | Two model classes skipped overlapping routine steps in a markdown-only workflow (Case BA) | Give the step a name in a checklist and make a skip need a reason |
| Trusting that a passing lint means the text is true | The linter checks dates, paths, size and front matter, not truth (Case BF) | Compare step text with code by hand when either changes |
| Leaving a "how" text that points to a retired file | The agent follows a dead pointer | Move the how-text next to the code and let the lint check the path |
| Keeping a "not built yet" list after something was built | The agent and the reader believe a control is missing, or worse, that it exists when it does not | Date the list; review it when a control ships |
| Two places that must agree and no check that they do | The checklist table in code and the phases in the agent file drift | Name both places in the maintenance notes; add a check when drift costs something |
| Duplicating the newest dataset version in several documents | The copies disagree after a new version (Case BI) | One owner of the fact; record a pin and let the validator compare |
| Writing rules for a model's effort in the agent file | Effort is not a front matter key; the rule does nothing | Record effort in the replay and session record |

## Checklist and records

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Recording runs before writing the plan (Case BB) | Model calls are spent with no variants, no gates and no approver | Write the plan first; the validator refuses runs without a plan |
| Marking a step skipped with a placeholder reason | Presence is checked, meaning is not | Review skip reasons at the pre-PR review; ask for the evidence a reason promises |
| Marking the approval step done because the work is done | The flag is advisory; the validator checks only an approver string | Mark it after a person says yes and copy the answer into the record |
| Reading the approver name as a signature | The name is typed by whoever updates the file | Pair it with an approval record and, where it matters, an append-only log |
| Treating "evidence present" as "evidence true" | Evidence is optional free text; nobody checks it | Store identifiers that a tool can look up, and look them up when it matters |
| Believing `decided_by: user` | The label is self-declared | Record the question as the person saw it and the date, and keep the answer in the hand-off |
| Overwriting a decision with the same key | The earlier choice is not kept | Write the old choice into the hand-off note when it changes |
| Hand-editing the record | A consistent edit passes the validator and leaves no trace | Use the tool; treat a hand edit as an event worth a note |
| Assuming the validator catches the order of events in time | It checks that an approver exists, not that approval came before the runs | Replay on a finished ticket and read the dates |
| Forgetting that old cases have no checklist | A legacy case is skipped by the workflow rules | Initialise a checklist for a legacy case before relying on it |
| Treating the case file as an audit log | There is no actor and no event log | Call it an attestation log; add a log if an auditor needs one |

## Decisions and approvals

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing `null` or an empty list silently | A consumer-facing choice belongs to the user (Case BA, failure mode 4) | List open decisions with a recommendation in the start reply and record the answer |
| Picking the design with the wider reach because it is simpler | A shared change affects every form and reverts badly | Prefer the narrow switch with a one-key revert; ask when the fix needs shared code |
| Calling a smoke test or one document an approval | The shared rule says it is not one | Wait for the person; list it as pending |
| Taking a default without writing it down | The user cannot see which choices were not theirs | Record `default`, say why, list it as an open item |
| Asking in words the person cannot judge | The approval is a click-through | Show a diff summary, a draft or a dry run, with counts |
| Reusing one approval for a second action | The scope was one action | Record the scope; ask again for a different action |
| Letting the agent type confirmation words for a dangerous write | A typed phrase is not a person | The user runs production writes in their own terminal |

## Hooks

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calling the hook a security boundary | It reads command text and fails open | Say "guard rail"; keep every rule in the agent text; make a human run production writes |
| Assuming an unmatched action is safe | Anything not matched is allowed | Read the table of classes; add a pattern and a test when a risk is found |
| Assuming a broken hook is noticeable | A hook error returns no decision, which looks like an allowed action | Run the hook tests after every edit; check the editor's hook diagnostics |
| Assuming other spellings or non-shell tools are seen | The matcher reads the command string | Treat the matcher as a net with known holes; do not publish the holes |
| Relying on a list of tool names forever | A write tool not on the list is not covered | Review the list when the integration changes |
| Pinning only what is matched | Tests record matched cases and say nothing about misses | Add a test per known class of miss, at class level |
| Expecting the Stop hook to check the session | It checks the state of the records, and a timeout does not block | Add checks for what the session must have done (handoff, tests) as steps |
| Expecting the hook to leave a log | It records neither what it allowed nor what it asked | Add an audit log if you need the trail |
| Editing the hook without a replay | A pattern change can ask too much or too little | Pin each change with a test and replay a finished ticket |
| Not realising an edit that mentions a risky command can ask | Over-matching annoys people into click-through (Case BH) | Narrow the scope of the pattern and test the over-match |

## Git and environment

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Committing on the shared branch of a service repository (Case BC) | The commit has to be moved; a push would publish it | A worktree per ticket and a branch from a freshly fetched base; the hook asks |
| Switching the main checkout between tickets | Parallel sessions switch each other's branch | One worktree per ticket; the main checkout stays on its base |
| Not installing the commit hook on a new clone | There is no commit-time check there | Run the install script once per clone |
| Bypassing the commit check "just once" | The check exists for the day the agent is sure | Ask the user; the hook turns the flag into an ask |
| Committing a feature branch's config into a mirror before the merge (Case BO) | The mirror suite silently gains failures | Sync after the merge; rerun all suites after config edits |
| Running tests with an exported cloud profile (Case AN) | The suite reaches a real service | Run the suites with the profile unset |
| Working inside a cloud-synced folder (Case BJ) | Older files overwrite newer ones; unedited files look modified | Keep the workspace outside the synced folder; commit by explicit path; check status after deletions |
| Discarding work that is not yours | Another session may own it | Never stash, restore, reset or clean what you did not create; list files and ask |
| Deleting an ignored folder | Ignored folders have no history | Do not delete them; tag before anything destructive |

## Privacy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Committing a key because "it is only for development" (Case BG) | The key is in history | Environment variables, an example file, a rotation checklist; the value is never recorded |
| Leaving scratch files with values in the evidence folder (Case BL) | Values sit next to evidence and may be shared | Scratch goes to a temporary folder named for the ticket; the data folder holds the original and one row |
| Posting a table built from the stored record when the response shape changed (Case BM) | The comment shows the wrong shape | Read the job through the API for shape-changing tickets |
| Using the audit exception as a general permission | It is one place, once per ticket, by a user decision | Keep values out of git, notes, docs, chat summaries and manager messages |
| Sweeping for identifiers with a case-sensitive pattern (Case BP) | A lower-case form is missed | Case-insensitive sweep over file names, text and history |
| Believing the doc linter protects content | It checks names and paths | Scan content before sharing; there is no scanner installed |
| Removing a remote and thinking the history is gone | Removing a remote does not unpublish | Scan the history first, then publish a clean one |

## Testing

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Counting a green unit suite as a tested agent | The tests check scripts, not the agent | Replay on a finished ticket; grade the record |
| Replaying with hints | The replay tests the user | Cold start: the agent and the task id only |
| Replaying on a live ticket without a restore point | Branches and records are left behind | Tag first; restore after; one planned replay was cancelled and undone for this reason |
| Reading two replays of one ticket as a ranking | The sample is two runs of one task | Say what it supports (markdown alone failed) and what it does not |
| Believing scenarios S01 to S25 are tests | They are ticket-type playbooks | Use them as a list of replays to run, one at a time |
| Having no CI job and calling the suites "run" | They run when someone remembers | Schedule the suites and the lint; replay after a model or file change |
| Passing a test that cannot fail (Case C) | A green result on an empty set proves nothing | Make tests fail on an empty case |
| Letting a fake hide an attribute error | A runner test once passed because a swallowed error | Fakes provide every attribute the code touches |

## Models and effort

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Generalising "Sonnet executes, Opus reviews" into a ranking | It rests on two replays of one ticket | Treat it as a hypothesis for the next replay |
| Changing the model or effort and not rerunning a replay | Behaviour can change with no file changing | Record a baseline scorecard per model name and effort |
| Reading a cross-check shadow field as free | A model can read the same region two ways in one run | Compare candidate and baseline in the same session, one change at a time |
| Concluding "no fields extracted" means model failure | A proxy may strip images for some models | Check the run log before blaming the model |

## Terminal and tools

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Passing a multi-line string inline to the terminal tool (Case BE) | The text is garbled and a garbled message was written into the git object | Write a file, run it, use the file option for commit messages; no hook blocks it |
| Reading an empty first run as an empty result | A newly created script often prints nothing the first time | Run it again before concluding |
| Assuming the terminal keeps its folder after a background command finished | The next terminal can start at the workspace root | Re-enter the folder at the start of every command |
| Running one-shot commands asynchronously | The terminal state differs | Use the synchronous mode for one-shot commands |

## Memory, notes and hand-offs

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Keeping advice in private memory notes | They are outside the repository checks, stale, unreviewed and in one case held a credential (Case BQ) | Triage notes into reviewed docs and purge the source |
| Trusting a note over the code | The code is right (Case AT) | Verify a note against current code before use |
| A hand-off with no state, branch, open items or pending approvals | The next session starts blind | Use the hand-off template; pending approvals are open items |
| Writing session progress into the docs front page | The docs hold repository-level facts only | Ticket state in the case and its hand-off; lessons in the knowledge notes |
| Putting values in a hand-off | The hand-off is a note, and notes travel | Identifiers and counts only |

## Reports and evidence

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing adjectives and unproven causes in a report (Case BK) | Claims the evidence does not show | Counts, run identifiers, dates; "not identified" is allowed |
| Stopping at the aggregate or the reported document (Case B) | Other documents may have got worse | List every regression before a pass; record an accepted one as a decision |
| Overwriting another tool's evidence (Case BN) | The second job replaced the first | Label each output; copy before rerunning |
| Inferring a result from another result | A row you did not check is not a pass | Write "not checked" |
| Reading the demo as proof about the real agents | The demo is a toy; no model runs | Quote its numbers as "in the toy"; see Appendix H |

## Key takeaways

1. The most frequent mistakes are not clever: a sentence taken for a control, a label taken for a fact, a green test taken for a tested agent.
2. A control that nobody runs, installs or replays is advice.
3. Always say which layer holds a rule, what that layer cannot see, and what you could not verify.
4. Most privacy mistakes are procedural; the cheapest fix is a layout rule and a sweep, not a new tool.

---

Related: [[2. Core Idea: Layers of Control and What Each One Can Enforce]] | [[7. Lessons from Running Agents on Real Tickets]] | [[8. Case Studies: When the Agent Took a Shortcut]] | [[Appendix D: Control Catalogue]] | [[Appendix E: Approval and Privacy Rules]]

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
