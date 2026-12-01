# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe on a contract change or on the messages around it. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter without ticket ids, job ids or values), from the BU Bugfix agent, the shared rules and the case templates, from reading the service code that shapes the result (page 5) and from the workshop (page 9). A row that rests on a statement we could not verify says so. Case letters refer to [[8. Case Studies: Contract and Communication Cases]]; sample sentences are SIMULATION. Never add document values, ticket ids, job ids, comment or page ids, account ids, host names or person names when you use these rows in a ticket or a message.

---

## Choosing the track

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Starting from "the field is not recognised" and tuning the prompt | The stored value may be right and only the shape wrong (Case F) | Compare the stored value with the original first; then choose the track |
| Comparing with the screenshot BU attached | The screenshot may be cropped or edited | Use the stored original, recorded by name, size and hash |
| Calling a different convention a contract defect | Nobody agreed the convention; it is a requirement | "Works as designed"; ask BU to confirm the expectation |
| Treating a LOW label on a right value as a shape problem | Relaxing the match risks a wrong value labelled HIGH | Known validator limit; not a contract change |
| Calling a regression a shape change when it passed before | It may be a parity question | Run the parity proof; do not guess |
| Treating a new-field request as a bug | It is a requirement change decided by the owner (Case P) | Record it as a contract request with a decision |
| Skipping the track because "it is only config" | The contract checklist differs: options, decisions, field-name page, UAT through the API | Set the track with `case.py update <TICKET> --track contract` |
| Asking BU several vague questions | The answer cannot be recorded | One specific question; the later steps stay open |

## Design

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Coding before writing options | The expensive design looks complete in a unit test (Case EN) | Write 2 or 3 options with blast radius first; record them in the handoff |
| Putting list types inside the pipeline | The confidence step compares text, and shared code touches every form | Prefer boundary shaping behind a per-form key |
| Forgetting "do nothing" and "second field" as options | The owner sees only your preferred option | List them; say who must change what |
| Not naming who else reads the field | The scorer, the local lane and the audit comment are readers too (Cases AQ, EV, EO) | Add a "readers of the field" row to the options sheet |
| Deleting the rejected option from the notes | The reason is lost; it comes back later | Keep it with the reason |
| Assuming one type change fits every field | A field that carries two facts needs a second field (Case ER) | Ask: does one field carry two facts? |
| Assuming the heuristic is exact | An item that contains a separator is split (Case EP) | State the failure class to the consumer |
| Reusing the splitter for a field whose items contain commas by design | Every item is cut | Choose another design for that field; ask the owner |

## Decisions

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Deciding `null` or `[]` inside a review comment | Nobody outside the review knows it was a choice | Ask the owner and record `empty_value` |
| Not asking `stored_jobs` | The owner learns later that stored jobs keep their shape (Case EQ) | Ask it with a recommendation |
| Recording a default as `user` | The record claims an answer nobody gave | Use `default` and list the open item |
| Using `owner` without agreeing what it means | The code does not define how it differs from `user` | Use `user`, or agree the meaning in the team |
| Believing `case.py validate` checks the four keys | It checks only a non-empty list on the contract track | Count the four keys in the plan review |
| Recording the same key twice and expecting history | The later record replaces the earlier one | Put the reason in the handoff |
| Putting values or real ids into a decision record | The record becomes a leak | Choice only: no data |
| Filling an expected value from pipeline output | The ground truth becomes circular | State the level (BU-confirmed, owner-confirmed, pending); never fill from output |
| Spelling the keys differently per ticket | A reader cannot find them | Keep key names stable per form |

## Mechanics and stored jobs

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "remove the key to revert" as a full rollback | Jobs stored while the key was on keep a list (Case EQ) | "New jobs return text; stored jobs keep their stored shape" |
| Proving the shape with a local pipeline run | The shaping lives in the router, which the local lane does not use (Case EV) | Use the shape probe against the real result endpoint |
| Building the audit table from the stored record | The stored record is in pipeline format and shows text (Cases EO, BM) | Read the result endpoint |
| Treating the compare tool as a general contract diff | It is tied to one form's folder and one default field | Use it as a smoke check and read its limits |
| Trusting its "list matches raw text split" column | It splits on line breaks only; the service splits on more marks | Read the service's separator rule; do not use the column as proof |
| Changing one copy of the separator expression | The scorer's copy then disagrees (Case AQ) | Treat a change to one as a change to both; no equality test was found at the time of writing |
| Expecting the schema to pin the type | The value fields are typed as any value, so there is no machine-readable contract | Tell consumers through the field-name page and the notice |
| Switching the key on before the decisions exist | The change is live with unanswered questions | Record the four decisions first |
| Putting code and config in one pull request | The code is no longer off by default | Two commits: code with tests (off), then the config that switches it on |

## Messages and wording

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| "Approved" or "validated" after a local run | A smoke, one document or a local run is not approval | "Local, not production approval" |
| "BU is wrong" | The expectation may be legitimate and unagreed | "After comparing with the stored original, the service returned what the document shows. Please confirm the expectation." |
| "Fixed in UAT" before our own retest | The status is a promise | Say what is deployed and what is pending |
| One sentence for DEV, UAT and PROD | The reader assumes the best state | Give each environment its own state |
| "No regression" with no counts | Cannot be checked | Numbers, set and "not proven" line (Case ES) |
| Leaving out what is not proven | The reader fills the gap with hope | Add the not-proven line |
| Putting values in the PM comment or the BU message | Values outside the one exception leak | Field names and counts only |
| Treating the audit-evidence exception as a general licence | It is one documented, user-approved place | Cite it as a single exception; only in that Jira comment |
| Deleting a wrong comment | History is lost | Post a correction as a new comment |

## Jira status and approvals

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Moving the status after the DEV trace only | `Dev Done` needs our own UAT retest | Check the gate table in [[Appendix E: Wording and Approval Rules]] |
| Jumping two statuses in one step | Jira enforces a fixed sequence | One step at a time, each with its own confirmation |
| Using `Done`, `To Do` or `Cancel` | The workflow forbids them | Use the four-step sequence only |
| Posting the comment without approval | A Jira comment is an ask-before action | Draft first; post after confirmation |
| Waiting for the batched UAT deploy before updating Jira | The update is due when DEV is verified | Post when verified on DEV and write "UAT: pending batched deploy" |
| The agent sends the BU message or manager email | They are drafts only | Save drafts; the user sends them for an official escalation |
| Expecting BU to retest for us | The BU retest is not part of the workflow | We retest in UAT with our own job; the PM handles BU |

## Documentation page and consumer notice

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Not updating the field-name page | Consumers learn the new type from the first failing call | Update the affected rows as HTML after approval |
| Writing the page as Markdown | The page holds macros; a Markdown replacement is refused | HTML only |
| Skipping the refetch and compare | You cannot show that only those rows changed | Refetch and keep the diff and the previous version number |
| Sending the notice before the evidence | The notice may say something that turns out false | The owner sends it after the change is live and verified (Case ET) |
| A notice with no stored-job line | Consumers do not know the transition has two shapes | Say what jobs stored before and during the switch return |
| A notice with no dates per environment | Consumers cannot plan | Dates for DEV, UAT and PROD |
| Assuming consumers are notified automatically | No automatic notice was found at the time of writing | A person sends it |

## Evidence and privacy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Saving scratch files in the case's data folder | The data folder holds only the original and the one-row ground truth | Use a scratch folder under `/tmp` and keep values out of tracked files |
| Copying a real message into a series page | Real text carries ids and values | Invent a SIMULATION message |
| Quoting a number with no source | Nobody can check it | Mark ILLUSTRATIVE or omit |
| Claiming how many consumers a type change breaks | Nothing measures it | Say "not measured" |
| Claiming "not our change" with an incomplete proof matrix | The claim cannot be defended (Case AO) | Write "not identified" and list what was checked |
| Treating a note as proof when it disagrees with the code | The code wins (Case AT) | Read the code and report the stale note |

---

Related: [[1. Why Right Values Still Get Rejected]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix D: Decision Catalogue]] | [[Appendix E: Wording and Approval Rules]]

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]
