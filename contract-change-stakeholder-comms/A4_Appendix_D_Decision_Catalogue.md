# Appendix D: Decision Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Wording and Approval Rules]]

> AI reader note: use this page to answer "which decisions must I ask on a contract change", "what are the options for each", "what is the safer default", "who decides", "how is it recorded", "what does the tool check" and "which other decision keys appear in the workflow". It separates three kinds of statement: repository rules (the shared rules file, the BU Bugfix agent file, the contract-change scenario template, `case.py` and `case_workflow.py`), series guidance (the recommended safer defaults and the effect columns, which are series analysis and not rules) and SIMULATION (invented example records). The code and files were read on 2026-11-27. The decision key names are free text in the repository: `case.py decide` accepts any key, so a team that spells a key differently still passes validation. Real case records exist locally and use these key names; they are local and git-ignored and are not quoted here. Never add document values, ticket ids, job ids, account ids, host names or person names when you record or quote a decision: a record holds the choice, not data.

---

## 1. What a decision is, in the repository

| Item | What the repository says | Source |
|---|---|---|
| Rule | Consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is unavailable, take the safer default, record it as a default and list it as an open item | Shared rules, "Decisions are the user's" |
| First reply | Four lines: workflow, files, "decisions for you" with a recommendation each, approvals needed | BU Bugfix agent, "Start" |
| Where recorded | The case record's `decisions` list, written with `case.py decide <TICKET> <key> --question ... --choice ... --decided-by <who>` | `case.py` |
| What is stored per decision | key, question, choice, decided_by and the date | `case_workflow.add_decision` |
| Allowed `decided_by` | `user`, `default`, `bu`, `owner` | `case_workflow.DECIDERS` |
| Replacing | The same key replaces the earlier entry; no history is kept | `case_workflow.add_decision` |
| Checklist step | `p1_decisions` ("Record every consumer/BU-facing decision"); then `p1_approval`, where the user approves the plan and the decisions | `case_workflow.py` step list |

## 2. The four contract decisions

The scenario template for a contract change lists exactly these four keys and says names are free text, kept stable per form. The "safer default" and "effect" columns are series guidance.

| Key | Question to the owner | Options | Safer default (series guidance) | Decider | Effect |
|---|---|---|---|---|---|
| `empty_value` | When nothing was found, return `null` or `[]`? | `null`; `[]` | `[]` for a list field | The owner (`user`); the consumer's stated need counts as input | A consumer that checks for null and one that iterates break in different ways; for a shaped field the helper already returns `[]` |
| `type_change` | Is a breaking type change accepted, from which date, in place or beside the old field? | Change in place; add a second field; do nothing | In place, only together with a consumer notice | The owner (`user`); consumers are informed, not asked | A strictly typed client fails when text becomes a list |
| `stored_jobs` | What do jobs that were stored earlier return? | Keep what they hold; reprocess; migrate stored records | Keep what they hold; no migration | The owner (`user`) | The same endpoint can return two shapes during a transition; removing the key does not revert them |
| `transition_field` | Keep the old text field next to the list for a period? | Yes (needs new code); no | No, unless a consumer asks | The owner (`user`) | A design option, not an existing feature; costs code and a second confidence entry |

### 2.1 `empty_value`

| Property | Content |
|---|---|
| Why it is asked | An empty result is a product decision. A consumer may have a default or may check for null |
| What the code does today | `to_response_list` returns `[]` for none, blank text and an empty list. So for a shaped field `[]` is already the behaviour |
| When asking still matters | A different answer (`null`) needs a code change, and a non-shaped field keeps whatever the pipeline returns |
| How to record | `case.py decide <TICKET> empty_value --question "..." --choice "[]" --decided-by user` |
| What to say in the Jira comment | "Empty value: `[]`; recorded by the owner" |
| Case | Case M: a tick box where the consumer never wanted `null`; the point was that the choice belongs to the owner and must be written down |

### 2.2 `type_change`

| Property | Content |
|---|---|
| Why it is asked | A change from text to a list is breaking for a strictly typed consumer |
| Options in detail | In place: one field, new type; notice with dates. Second field: both shapes for a period; needs schema, profile and router code and its own confidence. Do nothing: the consumer splits |
| Safer default | In place with a notice, because boundary shaping is small and switchable; a second field only when a consumer cannot move |
| How to record | The choice includes the effective dates as placeholders until the owner fixes them |
| Related page | The consumer notice in [[Appendix A: Templates]] (template 6) |
| Case | Case ER: two facts in one string; the contract fix was a second field, not a type change |

### 2.3 `stored_jobs`

| Property | Content |
|---|---|
| Why it is asked | The shape of an answer follows the marker stored with the job (read from the code), so stored jobs behave differently from new ones |
| Behaviour by job | Completed before the key existed: text. Completed while the key was on: a list, even after the key is removed. Completed after removal: text |
| Options in detail | Keep what they hold (no change); reprocess (new code or manual runs; not designed); migrate stored records (not designed) |
| Safer default | Keep what they hold |
| Where to say it | The Jira comment's validation line, the consumer notice, the PM comment |
| Case | Case EQ: "remove the key to revert" holds for new jobs only |

### 2.4 `transition_field`

| Property | Content |
|---|---|
| Meaning | Series reading: keep the old text field next to the new list. The agent text names the key but does not define it; the only definition found is a one-line note in an archived handoff. If the owner uses the words differently, ask |
| Safer default | No, unless a consumer asks |
| If yes | Treat it as option D of page 4: new schema field, profile change, router code, its own confidence column, its own documentation row |
| Not in the code | No router code returns an old text field next to a new list field |

## 3. Process decisions that also appear

These keys appear in the agent text or the templates. They are not contract keys; they are listed so a reader does not mistake them for one.

| Key | Phase | What it records | Checked by code? |
|---|---|---|---|
| `dataset_version` | Experiments | The pinned frozen dataset version when a newer one exists | Yes: `validate` reports a problem when the plan pins a dataset version, a newer frozen version exists and no `dataset_version` decision is recorded |
| `dataset_feeding` | Closing | Whether the case feeds the dataset or the regression pack (the case record also has a `dataset_feeding` field with its own allowed values) | Only the case field's status values |
| `bu_expected_value` | Dataset step | The level of the expected value (section 4) | No |
| `bu_audit_sensitive_in_jira` | UAT evidence | Once per ticket: the user agrees that the audit comment may carry values | No |
| `responsibility_conclusion` | Parity cases | The question "is the UAT failure caused by a change on our side?", the verdict row, `decided_by user` | No |

## 4. Who owns the expected value

| Status (`--expected-value-status`) | Meaning | Who states it | Record | Reports must say |
|---|---|---|---|---|
| `bu_confirmed` | BU gave the value in the ticket | BU | `case.py update <TICKET> --expected-value-status bu_confirmed` | BU-confirmed |
| `owner_confirmed` | The workspace owner states the ground truth | The owner (`user`) | `decide bu_expected_value ... --decided-by user` and the status `owner_confirmed` | owner-confirmed, not BU-confirmed |
| `pending_bu` | Derived by an explicit owner rule | Nobody yet | The status stays `pending_bu` until the user confirms | pending |
| `unknown` | Not yet set | Nobody | Default value | unknown |

The agent never fills a cell from pipeline output on its own. If neither BU nor the user gave a value, the record says "not now" and what is needed.

## 5. Who decides, in one table

| `decided_by` | Use when | Notes |
|---|---|---|
| `user` | The workspace owner answers | Consumer- and BU-facing choices are the user's |
| `default` | No answer; the safer default was taken | Must appear as an open item in the handoff and the Jira next steps |
| `bu` | BU stated the choice in the ticket | Quote only the decision, never values |
| `owner` | Accepted by the tool | The code does not define how it differs from `user`; agree the meaning first, or use `user` |

## 6. What the tool checks and what it does not

| Check | Done by `case.py validate`? |
|---|---|
| A decision has a non-empty choice | Yes |
| `decided_by` is one of the four values | Yes |
| On the contract track, `p1_decisions` is done and the list is not empty | Yes |
| The four contract keys exist | No |
| The key spelling matches the template | No |
| A `default` decision is listed as an open item | No |
| The choice makes sense for the consumer | No |

The plan review is where the four keys are counted. A team that wants a check can add one; the repository does not have it at the time of writing.

## 7. Example records (SIMULATION)

Invented form "Policy Rider Notice", field `riderNames`:

| key | question | choice | decided_by | Open item? |
|---|---|---|---|---|
| `empty_value` | When no item is found, `null` or `[]`? | `[]` | `user` | No |
| `type_change` | Accept a breaking type change in place? | In place; notice dates to be set by the owner | `user` | No |
| `stored_jobs` | What do stored jobs return? | Keep their stored shape | `default` | Yes |
| `transition_field` | Keep the old text field for a period? | No | `default` | Yes |

A reviewer reads this table and asks: who confirmed the two `default` rows, and when will the owner answer?

## 8. Decisions this catalogue does not cover

- Which branch continues and whether to ship at all: named in the shared rules as owner decisions, with no fixed key.
- Approvals (push, pull request, deploy, DynamoDB write, Jira comment or status change, email, deletion): these are approvals, not decisions; see [[Appendix E: Wording and Approval Rules]].

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix A: Templates]] | [[Appendix E: Wording and Approval Rules]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Wording and Approval Rules]]
