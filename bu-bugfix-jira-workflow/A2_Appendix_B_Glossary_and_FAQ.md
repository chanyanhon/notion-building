# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: this page defines the terms used in the bugfix series and answers the questions people ask most. A definition marked (repo) comes from the code or the agent file `.github/agents/bu-bugfix.agent.md`; one marked (guidance) is the series' own wording. Terms that belong to other presentations are defined briefly here and in depth in those presentations (plain-text pointers, not links). Use the glossary to keep a user's words consistent; use the FAQ before inventing an answer.

---

## Glossary

| Term | Meaning |
|---|---|
| BU | The business unit that reports bugs and consumes the output. In this workflow the PM talks to BU; the engineer does not chase BU for a retest. |
| Ticket | One tracker item reported by BU. One ticket gets one case. |
| Case | The local folder for one ticket: the case record, the handoff note, a `data/` folder and an `evidence/` folder. Git-ignored; only templates are tracked. |
| Case record | `case.json`: status, root cause, track, decisions, plan, run references and the phase checklist. It never holds document values. |
| Checklist | The ordered list of steps stored in the case record. `case.py next` prints it and the next mandatory step. At the time of writing: 30 steps in 9 phases. |
| Step | One checklist item with an id such as `p4_dev`. Its status is `pending`, `done`, `skipped` or `n_a`; the last two need a reason. |
| Phase | A group of steps (`p0` intake to `p8` close). The agent file also describes a "Phase 9" that has no checklist step. |
| Approval flag | `[approval]` on a step: the agent must stop and ask the user. Advisory: the validator does not check that an approval happened (except for the plan). |
| Track | The kind of ticket: `accuracy` (wrong or blank value), `contract` (value right, shape or type wrong for consumers), `defect` (a deterministic code bug). |
| Root cause | The bucket the investigation ends in: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra` or `not_reproducible`. |
| Decision | A recorded choice with a question, a choice, a decider and a date. Deciders: `user`, `default`, `bu`, `owner`. |
| Plan | What will be run and judged, written and approved before any model call: variants, documents, repeats, gates, approver, dataset version. |
| Lever | The thing you change to fix a value, cheapest first: hint, postprocess, crop or region or DPI, second lane, model or effort, code. |
| Baseline and candidate | The two arms of a comparison: current behaviour and the changed behaviour, on the same data and in the same session. |
| Staged repeats | Run one baseline and one candidate first; run the extra repeats (3 + 3 in total) only after the first pass improved and was audited. |
| Gate | A pass or fail clause a change must meet before it ships (at the time of writing the agent file lists ten clauses, measured against the worst baseline run). |
| A/A check | The spread between repeats of the same arm; a change must stay within it to count as "no regression by noise". |
| Frozen dataset | A versioned dataset that is never edited, so results stay comparable. |
| Dataset pin | The plan names one dataset version, never "latest"; a newer frozen version needs a recorded user choice. |
| Ground truth | The correct value of each field of a document, used for scoring. |
| Expected-value status | `unknown`, `pending_bu`, `bu_confirmed` or `owner_confirmed`. Only the last two may feed the regression set. |
| Owner-confirmed | The workspace owner stated or confirmed the value, so BU confirmation is not needed; reports say so. |
| Derived value | A value obtained by an explicit owner rule (for example the same output in three of three local runs); it stays `pending_bu` until confirmed. |
| Dataset promotion | Turning a fixed BU bug into a permanent regression case without touching the frozen benchmark. |
| BU pack | The set of promoted BU cases of a form (`bu_reported_cases`). The matrix reruns the newest snapshot automatically; only confirmed fields are scored. |
| Snapshot | A manifest of promoted cases (references and hashes, no data), frozen once per batch and never edited after a run used it. |
| Scope | The list of fields confirmed for a promoted case; only those cells are scored. |
| Ground-truth version | A new frozen or draft version of the main dataset after a wrong or stale value is corrected; changes go through the version tool and a ledger. |
| Parity | Reproducing the BU value on the deployed config with the original document and production page size, before changing anything. |
| Original document | The file in storage under the job id. It is the golden source, not the BU copy. |
| Lane | One extraction path in the pipeline. The second lane re-reads selected fields (see "Extraction Pipeline Patterns"). |
| Validator | A second model call that checks the extracted value and sets confidence. |
| HIGH and LOW | Whether the pipeline trusts a value enough to skip human review (see "Confidence and Review Economics"). |
| Escaped HIGH-wrong | A wrong value that carried HIGH confidence, so no human would have reviewed it. A gate clause says it must not rise. |
| Escalation loop | A bounded diagnostic procedure (at most three rounds) for a field that stays wrong after the usual levers: view, adjust, predict without the field, audit, repeat or stop. |
| Diagnostic probe | A viewing aid that injects a field in memory to see what the model reads. Never shipped, never part of a prediction or a profile. |
| Negative result | An investigation or experiment showing no change is needed or a lever does not help. Recorded, not discarded. |
| Worktree | A separate checkout of the service repo for one ticket on its own fix branch; the main checkout stays on `develop`. |
| Fix branch | The ticket's branch in the service repo, created from the fetched base; never committed on the base. |
| Mirror | The experiment repo's copy of the deployed config, kept byte for byte equal and synced only after a merge. |
| Promotion check | A read-only pre-check before a develop-to-UAT promotion with verdicts `SAFE`, `REVIEW`, `BLOCKED` or `NOTHING`. |
| Freeze rule | While a promotion or back-merge PR waits, no other PR completes into `develop` or `uat`. |
| Hook | A script the editor runs before a tool call, at session start and at the end of a turn. It asks, denies or blocks; it never decides for the user. |
| Handoff | `handoff.md` next to the case record: design, evidence, branch and head, open items. No customer values. |
| Knowledge note | One file per form with one row per ticket: bug faced, what was tried, gotcha. |
| Scenario | A numbered situation (S01 to S25) with a template for what to do, such as "cannot reproduce" or "reopened ticket". |
| Phase 9 exception | The one approved place where real values may appear: a tracker comment of the UAT retest for the fields BU reported. See [[Appendix E: Decision and Approval Rules]]. |
| Advisory | Said of a step or flag the code does not check: the record says done, and nothing proves it. |

## FAQ

**1. Can I use this without the agent?**
Yes. Use the folder, the templates, the original-document habit and the regression set. The agent and hooks only enforce the habit.

**2. Where does customer data go?**
Into git-ignored folders only: the stored original and the one-row ground-truth file. Never into tracker comments, chat, pull requests, knowledge notes or these pages. One approved exception: see question 22.

**3. What if I cannot reproduce the bug?**
Record the evidence, state that it did not reproduce, and propose a decision: close with no change, or ask BU for a fresh example. Do not change code to chase it. A retest by our own UAT job is the usual closing evidence.

**4. What if BU never confirms the expected value?**
Derive it only by an explicit owner rule and record that rule as a decision, or ask the owner to confirm it (`owner_confirmed`). Say in every report which one it is.

**5. Why one tracker status at a time?**
The tracker enforces `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done` and does not allow skipping. Each move is confirmed so no status is claimed before the evidence exists.

**6. Why is the original document so important?**
BU may crop or edit the image they attach. The stored original is the only golden source; the BU copy is compared with it and noted, not used.

**7. Why a worktree per ticket?**
Parallel sessions would otherwise switch each other's branch in the one main checkout. The main checkout stays on `develop`; a worktree holds the fix branch and is removed after the merge, after asking.

**8. Why run 1 and 1 before 3 and 3?**
A candidate that fails the first pass does not deserve the remaining repeats. The extra repeats are for a candidate that improved and passed an audit of its outputs.

**9. What does a gate failure mean?**
Move to the next lever, or record an owner-accepted trade-off in writing. "Inconclusive" means measure more, not ship.

**10. Does a defect ticket need the A/B experiment?**
No. Write a failing test on the base first, make it pass, run the reported document end to end, and run a small regression sample; repeats only for the model-dependent parts.

**11. Why is the config push only after the PR is merged?**
The runtime config store is shared by every ticket. A push from a feature branch can overwrite another ticket's profile. Push from a clean checkout of the merged branch, one ticket at a time, with a backup and a read-back diff.

**12. Who closes the ticket?**
The PM, after BU. We set `Dev Done` after our own UAT retest and post the notification comment; we do not ask BU to retest for us.

**13. What if SSO has expired mid-ticket?**
Ask the user to log in and wait. Do not skip the trace silently, and never disable certificate checks.

**14. What does the stop hook do?**
At the end of a turn it runs the case validation, the docs check and the dataset-version verification; if one fails it blocks the stop once and shows the failures. It is a safety net, not a replacement for running them yourself.

**15. Is a ticked checklist proof the work was done?**
No. It proves the record is consistent. Evidence is optional text, the approval flag is advisory and "decided by" is self-declared. Read the evidence behind each `done`.

**16. What if UAT passed and later fails again with identical inputs?**
Use the parity-proof scenario (S25): capture the same fingerprint now, read-only, diff it against the one from the pass, repeat the document on UAT and on a pinned local run, and fill the proof matrix. All controlled inputs equal means the cause is outside our change; any difference means drift. Wording stays factual.

**17. What if two tickets touch the same field?**
Stop and ask. For ground truth, the later ticket is promoted with its own confirmed fields and a collision is refused; for config, merge the base into the branch, re-test and check the other ticket's field is unchanged.

**18. When do I use the escalation loop?**
When an accuracy-track field still fails after the second lane, a higher-resolution crop and two hint attempts. At most three rounds, the user told at the start of each; after that, record a negative result and ask.

**19. Where do lessons go?**
In the form's knowledge note (one row per ticket) and the case handoff. A repository-level fact goes in the repository state block. Never in a new file in the docs folder.

**20. Can several tickets share one experiment?**
Yes, tickets on the same form can be bundled into one experiment. Code changes never ride in a config PR.

**21. What if the user is not available for a decision?**
Take the safer default, record it with `--decided-by default`, and list it as an open item.

**22. What is the one exception to "no document values anywhere"?**
After our own UAT retest, the response for the fields BU reported may appear in one tracker comment so BU can audit it. It is approved in advance, recorded per ticket, and never copied to git, notes, docs, chat summaries or the PM comment.

**23. Does the workflow cover the PH project?**
It uses the same case templates with documented differences. The job-id trace tool does not apply there (use the model-check and app-config tools), and the owner is asked before any branch is created in that service repo.

**24. Can I reuse these gate numbers for my team?**
Treat them as that team's choices written in the agent file. Pick your own, write them down before the first run, and label them.

**25. When is this overkill?**
For a one-off fix with no consumer risk and no repeat risk. Chapter 10 lists the minimum version and when to stay with it.

**26. Does the demo run git or talk to the tracker?**
No. The demo models only the case folder, the checklist, the rules and the tracker gates, with invented tickets (SIMULATION). The real workflow adds the integrations.

---

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
