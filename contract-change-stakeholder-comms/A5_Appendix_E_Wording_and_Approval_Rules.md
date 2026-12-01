# Appendix E: Wording and Approval Rules

Navigation: Previous: [[Appendix D: Decision Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]

> AI reader note: use this page to answer "may I write this sentence", "which wording is safe", "what must I ask before doing", "which Jira status may I propose now", "may a value appear in this message" and "how do I cite the audit-evidence exception". It separates three kinds of statement: repository rules (the shared rules file `.github/copilot-instructions.md`, the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md` and the case templates), series guidance (the wording pairs and the sentence tests) and SIMULATION (every sample sentence here is invented; no real message text is quoted). The files were read on 2026-11-27. The shared rules are workspace rules, not an automatic check: hooks enforce some risky commands and session end, not wording, so a reviewer has to read the message. Never add document values, ticket ids, job ids, comment or page ids, account ids, host names, URLs, person names or secrets to a message, a note or this page.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in the shared rules, the agent file or a template, and checkable there | "the shared rules say", "the agent says" |
| Series guidance | Our advice for wording and review | `[GUIDANCE]` |
| Simulation | An invented sentence that shows the pattern | SIMULATION |

## 2. The ask-before list (quoted from the shared rules)

The shared rules say, in the "Rules" section:

> Ask before push, PR create/abandon, DynamoDB write, deploy, delete, Jira comment or status change, email, loading or unloading schedulers. Draft first, act after confirmation.

| Action | What "ask" means in practice for a contract change |
|---|---|
| push | Show the branch and what it contains; push after approval |
| PR create or abandon | Show the title and description; create after approval |
| DynamoDB write | The config key goes live only through an approved push, after the PR is merged and never from a fix branch or ticket worktree; back up, dry-run, push, read back, compare |
| deploy | Code deploy covers API and worker together; ask before each environment |
| delete | Never delete a posted comment; correct it with a new one |
| Jira comment or status change | Draft first; post after approval; one status step at a time |
| email | Draft only; the user sends it |
| loading or unloading schedulers | Not part of a contract change |

Two more rules from the same section apply to every message:

> Never publish document values, patient/customer data, tokens or credentials (chat, Jira, PRs, email, knowledge, docs, git).

> No approval claims. A smoke, one document or a local run is not DEV/UAT/production approval.

The agent adds, at the start of a ticket, an "approvals needed" line in its four-line first reply, and a "stop and ask" list that includes: anything that would write to DynamoDB, a shared branch, Jira or email, and a consumer-facing decision that is unrecorded. The Confluence field-name page write also needs the user's approval, because it is an external write.

## 3. Correct and incorrect wording pairs

All sentences are SIMULATION. The form is the invented "Policy Rider Notice" and the field is `riderNames`. Each pair says which rule it protects.

### 3.1 Approval and evidence

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 1 | "Approved for production after a local smoke." | "Local smoke on one document passed. Local, not production approval." | No approval claims |
| 2 | "Validated: all fields are fine." | "List marker present on 20 of 20 documents of a SIMULATION set; exact match 17 of 20 before and after." | Say what was compared, with counts |
| 3 | "Fixed in UAT." (before our own retest) | "Deployed to UAT; our own UAT retest job is pending." | Each environment has its own state |
| 4 | "Verified on DEV." (only the code is deployed) | "Code is on DEV; the config is not yet pushed, so the list shape is not live." | A real-job verification needs both code and config |
| 5 | "No regression." | "Local, not production approval: no exact-match regression on the release set; a few confidence labels changed the same way in every repeat; cause not established." | Say what is not proven |
| 6 | "Production ready." | "Not approved for production. Open items: merge, UAT promotion, consumer notice." | No approval claims |

### 3.2 Blame and responsibility

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 7 | "BU is wrong; our output is correct." | "After comparing with the stored original, the service returned what the document shows. Please confirm the expectation." | Works as designed, no blame |
| 8 | "BU should have asked for a list." | "The consumer needs a list; the previous output was text. We changed the shape for new jobs." | Facts, not fault |
| 9 | "The model is at fault; we changed nothing." | "We reran the document 5 of 5 times with the same result. Model-side evidence is not complete." | No responsibility claim without a complete proof matrix |
| 10 | "It is not our change." (with part of the matrix missing) | "Controlled inputs we checked are identical; the remaining rows are not checked, so the cause is not identified." | Parity wording needs a complete matrix |
| 11 | "Same file, you tested wrong." | "The input hash differs from the stored original; please send the original file unchanged." | Compare hashes, do not accuse |

### 3.3 Revert, stored jobs and type

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 12 | "Rollback: remove the key and all jobs return text." | "Rollback: new jobs return text; jobs stored while the key was on keep their list." | The marker is stored with the job |
| 13 | "The field is now a list." (no date, no scope) | "`riderNames` is a list of strings for new jobs on DEV from <date>; UAT and PROD follow." | Dates per environment |
| 14 | "Empty value now returns `[]`." (no record) | "Empty value `[]`, recorded by the owner as a decision." | A silent decision is not a decision |
| 15 | "Separator splitting is exact." | "Items are split on common separators; an item that itself contains one is split. Known limit." | Name the failure class |
| 16 | "No consumer is affected." | "No consumer breakage was measured; the repository has no consumer list." | No invented numbers |
| 17 | "Consumers were notified." (by an assumed process) | "The owner sends the consumer notice after the change is live and verified; the draft is ready." | There is no automatic notice |

### 3.4 Status and process

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 18 | "Moved to Dev Done." (no UAT retest of our own) | "UAT retest not yet done; status stays at its current step." | Status gate |
| 19 | "Moved to Dev Test and Dev Done." | "Proposing `Dev Test` now; `Dev Done` after our UAT retest, each with its own confirmation." | One step at a time |
| 20 | "Closing; BU confirmed." (no PM message) | "Our UAT job is recorded; the PM handles BU's re-test and closes the ticket." | The BU retest is not part of the workflow |
| 21 | (silently deleting a wrong comment) | "Correction: the earlier comment said <X>; that was wrong because <Y>; the corrected content follows." | Correct with a new comment |
| 22 | "We will send BU the message today." (by the agent) | "Draft saved; the user sends it only for an official escalation." | Drafts are never sent by the agent |

### 3.5 Values and identifiers

| # | Incorrect | Correct | Rule |
|---|---|---|---|
| 23 | "The name returned was <the value>." in a PM comment | "`riderNames` returned the items BU gave; no values written here." | No values outside the one exception |
| 24 | A screenshot with values pasted into chat | A field name and a count | Never publish values |
| 25 | A job id or ticket id in a tracked document | A placeholder: `<job reference>` | Ids stay out of tracked docs |

## 4. Sentence tests (series guidance)

| Test | Question | Fail example |
|---|---|---|
| Evidence | Which counted evidence backs this sentence? | "It works." |
| Scope | Which environment and which jobs? | "It is fixed." |
| Reserved words | Does it use "approved", "validated", "production ready", "wrong" about BU? | Rows 1, 2, 6, 7 |
| Not proven | Does it say what is not proven? | Row 5 |
| Reader | Would the reader find a value, an id or a link? | Rows 23 to 25 |
| Reversibility | Does it say what a revert does for stored jobs? | Row 12 |

## 5. Jira status gates

Rules from the agent file, section "Jira status for DEV and UAT". Jira enforces a fixed sequence that cannot be skipped: `REQUIREMENT DONE`, `In Progress`, `Dev Test`, `Dev Done`. Move one step at a time, each with the user's confirmation. Read the current status and check the available transitions before proposing. Never use `To Do`, `Done`, `Cancel` or another transition for this workflow, and never go backwards without an explicit instruction. Only the status is changed, no labels.

| Situation | Checklist step | Jira status |
|---|---|---|
| Work on the ticket starts | `p0_jira` done | `In Progress` (ask first) |
| Code and config both deployed to DEV, read-back diff clean | `p4_dev` done | no change |
| A real job verified on DEV | `p4_dev_test` done | no change |
| The Jira comment is posted | `p5_jira` done (with the two above) | `Dev Test` (ask first) |
| We retested the ticket ourselves in UAT with a real job and Phase 8 is reached | `p7_uat_test` and `p8_dev_done` done | `Dev Done` (ask first) |
| Only code or only config deployed, or a test failed | the step is not done | no change; say what is missing |

`Dev Test` only when the ticket is already `In Progress`; `Dev Done` only when it is already `Dev Test`, and never for DEV alone. The agent file notes that the transition named `Dev Testing` leads to the status `Dev Test`; use the status name in messages.

```mermaid
flowchart LR
  R["REQUIREMENT DONE"] -->|"work starts; ask first"| P["In Progress"]
  P -->|"DEV verified with a real job and comment posted; ask first"| T["Dev Test"]
  T -->|"our own UAT retest done; ask first"| D["Dev Done"]
  D --> N["PM handles BU and closes the ticket"]
```

A message may state a status only after the matching row is true. Say DEV, UAT and PROD separately.

## 6. The single audit-evidence exception

The shared rules say to ask before a Jira comment and never to publish values in Jira. The agent file and the case templates document one exception, approved by the user: BU can only view Jira, so after our own UAT retest the UAT response is shown in the ticket comment as proof. No draft review is requested for this comment; the decision is recorded once per ticket.

| Point | Statement |
|---|---|
| Where | Only in that Jira comment |
| Where never | Git, knowledge notes, docs, chat summaries, the PM comment, any other message |
| Whose job | Our own UAT retest job, not BU's original job |
| Which fields | Only the fields BU reported; with their confidence and validator values; nothing else |
| Approval | Recorded once per ticket as the decision `bu_audit_sensitive_in_jira` |
| Where it is documented | In the agent file and the templates, not in the shared rules |
| For a shape change | The table is built from the result endpoint, not from the stored record (Case EO) |

State the exception whenever you cite it; never present it as a general licence. Nothing on this page, in the templates of [[Appendix A: Templates]] or in any other message may carry values.

## 7. What never goes into any message

| Never | Instead |
|---|---|
| Document values, patient or customer data | Field names, counts, hashes |
| Tokens, credentials, secrets | Nothing |
| Job ids, account ids, host names in tracked docs or agent files | A placeholder |
| A claim of approval from local, DEV-only or one-document evidence | "Local, not production approval" |
| Blame on BU, the model or a person | What was compared and what the result was |
| A guess about cause | "Not identified", with the list of what was checked |

## 8. Language

The shared rules say: chat in the user's language; tickets, PRs, emails and docs in English.

## 9. What this page could not verify

- The wording pairs are series guidance; the repository has the rules and the templates, not these sentences.
- No automatic check reads a message for the reserved words.
- Whether the Jira project allows more transitions than the four-step sequence was not verified; the agent says to check the available transitions first.

---

Related: [[6. Decisions to Record and Who Makes Them]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix A: Templates]] | [[Appendix D: Decision Catalogue]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix D: Decision Catalogue]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]
