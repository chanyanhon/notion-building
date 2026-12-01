# 4. Design Options and Blast Radius

Navigation: Previous: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[Home]] | Next: [[5. Mechanics: How a List Field Reaches the Consumer]]

---

**Time:** 5 minutes.
**Say this:** "Write two or three options before you write any code, and next to each option write the blast radius: which code is shared, which other forms are touched, what the confidence step sees, how you revert, what happens to jobs already stored. The repository rule is to prefer shaping at the API boundary behind a per-form key. This page shows why, and when another option is better."

## Why options come first

The bug-fix agent says that on the contract track you write 2 or 3 design options with blast radius before coding, and record them in `handoff.md`. The reason is a pattern seen in Case EN: a first attempt put list types inside the pipeline (a new schema type, a split postprocess in the bundle, validator-side postprocess in the confidence code, a map in the router). It touched shared code for every form, and the confidence step compares text. It was rejected before any controlled experiment and the work restarted on the boundary design. The rejected design was written down, so the choice could be explained later. That written-down rejection is the point.

## The five options

Blast-radius cells are series analysis built from the code and the agent text. They are not measured.

| Option | Where the change lives | Shared code touched | Confidence step affected | Other forms affected | Revert | Stored jobs |
|---|---|---|---|---|---|---|
| A. Shape at the API boundary behind a per-form key (the repository's preferred pattern) | Router result builder, executor marker, one config key | Small, off unless the key exists | No: the pipeline keeps text | No, unless they add the key | Remove the key: new jobs revert; jobs stored while it was on keep a list | Storage unchanged; presentation follows the marker stored with the job |
| B. List type inside the pipeline | Schema builder, postprocess, confidence, router | Wide | Yes: confidence must learn lists | Yes, any form on the shared code | Code revert and redeploy | Stored jobs would hold lists |
| C. Postprocess in the profile only (normalise the text to one delimiter) | Bundled profile rules | None | No | No | Profile rollback | Text stays text |
| D. A second field: a list field next to the old text field (read in this series as the "transition field"; the agent text does not define the term) | Schema, profile, router | Medium | The new field needs its own confidence | No | Remove the new field | The old field remains |
| E. Do nothing; the consumer splits | None | None | None | None | Not applicable | Not applicable |

Notes on the table.
- Option C does not satisfy a consumer that needs a JSON array. It only makes the text cleaner.
- Option D is the only one that gives both shapes at once. It is a design choice that needs new code or schema: no router code today returns an old text field next to a new list field.
- Option E is a legitimate answer to bring to the owner when the consumer can split on its side. The cost moves to the consumer.
- Option B is not forbidden. It is the most expensive and the one that needs the strongest reason.

## One example per option (SIMULATION)

Field `riderNames` on an invented form "Policy Rider Notice": text with one name per line.

| Option | What you would say to the owner (invented) |
|---|---|
| A | "We add one key to this form's config; the router returns a list for this field; other forms do not change." |
| B | "We add a list type to the shared schema; every form using the shared code is in scope; confidence needs a change." |
| C | "We normalise line breaks; the consumer still receives one string." |
| D | "We return both `riderNames` (text) and a new list field for a period; two confidence columns to maintain." |
| E | "The consumer splits on line breaks; no change on our side." |

## How to compare options in five questions

1. Does the option give the consumer the shape it asked for?
2. Which shared code does it touch, and which other forms use that code?
3. What does the confidence step see after the change?
4. What does the revert do, and to which jobs?
5. What must the consumer do, and by when?

Fill the answers into the options sheet in [[Appendix A: Templates]] and keep it in `handoff.md`.

## The preferred pattern and its price

Option A is the repository's preferred pattern. The code ships off by default; a one-key config change switches it on for one form. Reuse is cheap: in Case EW the same mechanism was applied later to a second and a third set of fields by adding names to the same key, with no new code.

The price of option A:
- The shaping is a heuristic splitter (page 5). An item that contains a separator is split (Case EP).
- The API type of the field is not pinned: the value is typed as any value, so one job can return text and another a list.
- Removing the key does not revert jobs that were stored while it was on.
- The scorer in the workspace is also a consumer; it needed the same separators to compare lists with text ground truth (Case AQ).

## When another option is better

| Situation | Better choice | Why |
|---|---|---|
| Two consumers, one cannot move | D or a notice with a date | Gives both shapes for a period |
| Consumer can split at no cost and the owner agrees | E | No code, no risk |
| The real issue is stray characters in the text | C | A profile change, no shape change |
| The change must apply to every form | B, with a strong reason and a wide test | Shared code is the point |

## Honest limits

The table is a thinking tool. It has no numbers because none were measured. The blast radius of a type change on consumers (how many break, how often) is not measured anywhere in the repository, and this series gives no such figure.

## Key takeaways

1. Write 2 or 3 options with blast radius before coding, and record them in the handoff.
2. Prefer shaping at the API boundary behind a per-form key: small shared code, confidence untouched, one form affected.
3. Name the price: heuristic splitting, an unpinned type, a partial revert, other readers of the field.
4. Doing nothing, a profile postprocess and a second field are real options; pick by who must change what.
5. Keep the rejected option in the record with the reason.

---

Related: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix A: Templates]]

Navigation: Previous: [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[Home]] | Next: [[5. Mechanics: How a List Field Reaches the Consumer]]
