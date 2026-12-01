# 2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven

Navigation: Previous: [[1. Why Right Values Still Get Rejected]] | [[Home]] | Next: [[3. Accuracy, Contract or Defect: Choosing the Track]]

---

**Time:** 4 minutes.
**Say this:** "Three ideas. First, shape at the boundary: the pipeline keeps text, and the API router turns text into the shape the consumer needs, behind a switch per form. Second, record the decision: every choice the consumer will feel gets a name, an answer and the name of who answered. Third, say only what is proven: each sentence in each message has a piece of evidence behind it, and the words approved and wrong are reserved."

## The three ideas

| # | Idea | In one line | Where it lives |
|---|---|---|---|
| 1 | Shape at the boundary | The pipeline compares and stores text; the router changes the shape only when the result is built | Service code and one per-form config key |
| 2 | Record the decision | Empty value, type change, stored jobs and transition field (series reading, page 6) are written down with who decided | The case record (`decide`), `handoff.md` |
| 3 | Say only what is proven | Four messages with fixed structure; evidence labels; no values; no blame | Templates and the approval rules |

The ideas are separate on purpose. A good shape with an unrecorded decision still leaves the owner unaware. A recorded decision with an overclaiming message still misleads BU.

## Idea 1: shape at the boundary

The confidence step compares `str(value)` of the primary and the validator values. If a list travelled through the pipeline, the text of a Python list would be compared, not the text a validator returns, so the labels could flip (a consequence read from the code, not a measured rate). The repository therefore keeps these fields as text inside the pipeline and converts them only when `GET /v1/result` is built.

Series analogy (an analogy, not a repository rule): the warehouse counts the goods in their boxes (text); the shipping desk (the router) repacks them in the shape the customer asked for. Repacking at the desk does not disturb the count in the warehouse.

```mermaid
flowchart LR
  P["Pipeline: values kept as text"] --> C["Confidence step compares str(value)"]
  C --> M["Executor notes the field names from the config key as a marker"]
  M --> S["Job stored with its result and the marker"]
  S --> R["Router builds the result: shape listed fields"]
  R --> U["Consumer receives a list for those fields"]
  K["Per-form config key: response_list_fields"] -.-> M
  D["Decision record: empty value, stored jobs, type change"] -.-> K
  N["Message set: Jira, PM, BU, manager"] -.-> U
```

Read the diagram from left to right. The only change to behaviour for a form is the dotted arrow from the config key. The decision record sits next to the key because the key should not be switched on before the decisions exist. The messages sit next to the consumer because they describe what the consumer will see.

## Idea 2: record the decision

A consumer-facing choice is not an engineering detail. The repository rule (shared rules file) says consumer- or BU-facing choices, such as an empty value of `null` or `[]`, a type change, behaviour for stored jobs and which branch continues, are asked with the question tool and recorded. If the user is unavailable, the agent takes the safer default, records it as a default and lists it as an open item.

| Property | What it means |
|---|---|
| Named | A stable key per question: `empty_value`, `type_change`, `stored_jobs`, `transition_field` |
| Answered | A choice, in words |
| Attributed | `decided_by` is one of `user`, `default`, `bu`, `owner` |
| Replaceable | Recording the same key again replaces the earlier record |
| Visible | The record is part of the case, and the Jira comment says what was decided |

Honest limit: the case validator only refuses a done decisions step with an empty list on the contract track. It does not check that the four keys exist, and the label of who decided is self-declared. Page 6 covers this.

## Idea 3: say only what is proven

The workspace has four message kinds with different readers.

| Message | Reader | Fixed structure? | Who sends |
|---|---|---|---|
| Jira technical comment | Engineers, PM, BU (view only) | Yes (template headings) | Posted after approval |
| PM comment | PM | Outcome, environments, what to expect | Posted after approval |
| BU message | BU | Draft only | The user, for an official escalation |
| Manager email | Manager | Six short lines | The user, draft only from us |

Two rules sit above all four. Never publish document values or patient or customer data. And a smoke, one document or a local run is never approval. The single documented exception to the first rule (the UAT audit comment in the ticket) is explained on page 7; it is not a general licence.

## What the three ideas rule out

| If you see this | It breaks idea |
|---|---|
| A list type added to the shared schema so every form gets it | 1 (wide blast radius, confidence affected) |
| A choice of `[]` made inside a code review comment | 2 |
| "Fixed and approved" after a run on the local lane | 3 |
| A new key switched on in DEV before anyone decided what stored jobs return | 2 and 1 |
| "BU should have asked for a list" in a reply | 3 (blame) |

## When the approach is overkill

- A wrong value is an accuracy problem, not a contract one: use the accuracy track (page 3).
- A change that affects a single internal script and no consumer needs only a note in the handoff.
- If the consumer can split on its side at no cost and the owner agrees, option "do nothing" on page 4 is cheaper than any code.

## What this approach is not

It is not a versioned API. There is no consumer registry, no deprecation header and no machine-readable type for these fields in the schema (the value fields are typed as any value). It is not an automatic notice. The owner sends the notice. It is a disciplined, small change plus a written trail.

## Key takeaways

1. Keep the pipeline in text and shape at the router; the confidence step compares text.
2. A per-form config key makes the change small, switchable and limited to one form.
3. Every consumer-facing choice gets a stable name, an answer and a decider label, recorded before the key goes live.
4. Each message states only what its evidence proves; approval, blame and values are off limits.
5. Know the limits: no consumer registry, no automatic notice, a weak validator on decisions.

---

Related: [[1. Why Right Values Still Get Rejected]] | [[4. Design Options and Blast Radius]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]]

Navigation: Previous: [[1. Why Right Values Still Get Rejected]] | [[Home]] | Next: [[3. Accuracy, Contract or Defect: Choosing the Track]]
