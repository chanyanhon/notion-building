# 6. Decisions to Record and Who Makes Them

Navigation: Previous: [[5. Mechanics: How a List Field Reaches the Consumer]] | [[Home]] | Next: [[7. The Message Set: Jira, PM, BU, Manager]]

---

**Time:** 6 minutes.
**Say this:** "A contract change makes choices that the consumer will feel: null or an empty list, a breaking type change, what old jobs return. Those choices are not engineering details and not ours to make silently. We ask the owner, we write the answer down with a stable key, and if nobody answers we take the safer default and say that it is a default."

Facts in this page come from the agent text, the case tool and the case templates at the time of writing. Recommended defaults are series guidance, not repository rules.

## Why decisions get their own record

On a contract change the code is small. The risk is in what the consumer receives. If the choice is made inside a pull request, nobody outside the PR knows it was a choice. Later, when a consumer says "you changed our data", there is nothing to point to.

The workspace rule is short: consumer- or BU-facing choices (empty value `null` or `[]`, a type change, behaviour for stored jobs, which branch continues) are asked with the question tool and recorded. If the user is not available, take the safer default, record it as a default and list it as an open item.

## The four contract decisions

Names are free text in the case template; the series keeps them stable per form.

| Key | Question to the owner | Options | Safer default (series guidance) | Why it matters |
|---|---|---|---|---|
| `empty_value` | When nothing was found, return `null` or `[]`? | `null`, `[]` | `[]` for a list field | A consumer that checks for null and a consumer that iterates break in different ways |
| `type_change` | Is a breaking type change accepted, from which date, and in place or beside the old field? | change in place, add a second field, do nothing | in place only together with a consumer notice (page 7) | A strictly typed client fails when a string becomes a list |
| `stored_jobs` | What do jobs that were stored earlier return? | keep what they hold, reprocess, migrate stored records | keep what they hold (no migration) | The same endpoint can return two shapes during a transition (page 5) |
| `transition_field` | Keep the old text field next to the list for a period? | yes (needs new code), no | no, unless a consumer asks | It is a design option, not an existing feature; it costs code and a second confidence column |

Two points from the code, so the owner is not asked a question the code already answers:

- For a field that is shaped as a list, the helper returns `[]` for `None`, blank text and an empty list. So for a shaped field the `empty_value` choice is in practice already `[]`; asking is still right, because a different answer would need a code change (page 5).
- The meaning of `transition_field` is not stated in the agent text. In this series it is read as "keep the old text field next to the new list". If the owner uses the words differently, ask.

## Process decisions that also appear

| Key | Phase | What it records |
|---|---|---|
| `dataset_version` | experiments | Which frozen dataset version is pinned, when a newer one exists |
| `dataset_feeding` | closing | Whether the case feeds the dataset or the regression pack |
| `bu_expected_value` | dataset | The level of the expected value (see next section) |
| `bu_audit_sensitive_in_jira` | UAT evidence | Once per ticket: the user agrees that the audit comment may carry values (page 7) |
| `responsibility_conclusion` | parity cases | Who owns the outcome after a parity proof (Case AO) |

## Who owns the expected value

| Level | Meaning | Who states it | How it is recorded | Reports must say |
|---|---|---|---|---|
| `bu_confirmed` | BU gave the value in the ticket | BU | `case.py update ... --expected-value-status bu_confirmed` | BU-confirmed |
| `owner_confirmed` | The workspace owner states the ground truth; BU confirmation not needed | The owner (the user) | `decide bu_expected_value ... --decided-by user`, status `owner_confirmed` | owner-confirmed, not BU-confirmed |
| `pending_bu` | Derived by an explicit owner rule (for example the same output in every pinned local run) | Nobody yet | status stays `pending_bu` until the user confirms | pending |

The agent never fills a cell from system output on its own. If neither BU nor the user gave a value, the record says "not now" and what is needed.

## Who decides

| Decider (`--decided-by`) | Used when | Notes |
|---|---|---|
| `user` | The owner of the workspace answers a question | Consumer- and BU-facing choices are the user's |
| `default` | No answer; the safer default was taken | Must be listed as an open item |
| `bu` | BU stated the choice in the ticket | Quote only the decision, never values |
| `owner` | Accepted by the code | The code does not say how it differs from `user`; agree the meaning in your team before using it |

## How a decision is recorded

The command is `case.py decide <TICKET> <key> --question ... --choice ... --decided-by user|default|bu|owner`. All three options after the key are required. Recording the same key again replaces the earlier record, so a changed mind leaves no history in the record; put the reason in the handoff notes.

SIMULATION (invented key values, no real case):

| Field | Entry |
|---|---|
| key | `empty_value` |
| question | When no item is found for `riderNames`, `null` or `[]`? |
| choice | `[]` |
| decided_by | `user` |

At the start of a session the agent's first reply has four lines (workflow, files, decisions for you with a recommendation each, approvals needed). That reply is where these questions first appear.

```mermaid
flowchart TD
  A[Contract track chosen] --> B[Write options and blast radius]
  B --> C[Ask the four decisions with a recommendation each]
  C --> D{Answer given?}
  D -->|yes| E[Record: decided_by user or bu]
  D -->|no| F[Take safer default, record decided_by default]
  F --> G[List as open item]
  E --> H[Approve plan]
  G --> H
```

## What the tool checks, and what it does not

`case.py validate` rejects a decision without a choice or with a decider outside the four values. On the contract track it also fails when the decisions step is marked done and the list is empty. It does not check that the four keys above exist. If `stored_jobs` was never asked, nothing fails. The discipline is manual: the plan review is the place to count the four keys.

## Cases

- **Case F.** The value was right and the consumer needed a list. The shape was changed at the API boundary behind a config key; the decisions are the ones above.
- **Case EN.** An earlier design put list types inside the pipeline. Writing options and blast radius first is what made the owner see that it touched shared code; see page 8.
- **Case EQ.** A comment said "remove the key to revert". The comment reads like a full revert; `stored_jobs` exists to make the stored-job behaviour visible; see page 8.
- **Case ET.** The owner sent the consumer notice after the change was live and verified; see page 8.

## Key takeaways

1. Four choices belong to the owner: `empty_value`, `type_change`, `stored_jobs`, `transition_field`.
2. Ask with a recommendation; if there is no answer, take the safer default and record it as `default`.
3. Say who confirmed the expected value: BU, the owner, or nobody yet.
4. The tool only catches an empty decision list; counting the four keys is a human step.
5. A decision record holds the choice, not the data: no values, no ids of real documents.

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[4. Design Options and Blast Radius]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[Appendix D: Decision Catalogue]]

Navigation: Previous: [[5. Mechanics: How a List Field Reaches the Consumer]] | [[Home]] | Next: [[7. The Message Set: Jira, PM, BU, Manager]]
