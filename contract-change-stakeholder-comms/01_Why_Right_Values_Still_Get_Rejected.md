# 1. Why Right Values Still Get Rejected

Navigation: Previous: [[Home]] | [[Home]] | Next: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]]

---

**Time:** 3 minutes.
**Say this:** "A value can match the document and still be rejected, because the consumer does not read documents. It reads a JSON field with a type. If the type or the structure does not fit, the value is wrong for them. The second failure follows the first: when we answer, we often overclaim or blame. This series fixes both: change the shape in the cheapest safe place, and say only what the evidence proves."

## The gap between "right" and "accepted"

An extraction pipeline is judged against a document. A consumer of the API is judged against its own code. The two judges can disagree while the pipeline is correct.

| Judge | Question it asks | A typical failure |
|---|---|---|
| The document | Does the value equal what is printed? | Wrong text, blank, wrong digit (accuracy or defect) |
| The consumer's code | Is the field the type and structure I parse? | A string where an array is needed; `null` where `[]` is needed |
| The reviewer in BU | Does the output match what I expected to see? | A convention (spacing, notation) that was never agreed |
| The scorer inside the workspace | Is the prediction comparable with the stored ground truth? | A list scored as wrong because the ground truth is text |

All four can say "wrong" about the same output. Only the first is about extraction accuracy. The first question of every ticket is therefore not "how do we make the model read better" but "which judge is complaining".

## Five rejection vignettes

All five are generic and told without values. Form names, field names and numbers are invented and labelled SIMULATION where they appear.

### Vignette 1: a string where the consumer needs an array (Case F)

SIMULATION. A field holds several items. The pipeline returns them as one text with a line break between items. The consumer's code loops over an array. Every document returns the right items; every call fails in the consumer. In Case F the fix was to shape the field as a list at the API boundary, behind a per-form switch, and leave the pipeline alone. The track was `contract`, not `accuracy`.

### Vignette 2: "not recognised" that was only a shape problem (Case F again)

The ticket said a field was "not recognised". Nobody had compared the stored value with the document image. When they did, the value was correct. The consumer needed one element per item. Lesson: when a ticket says "not recognised", compare the stored value with the image first, then choose the track.

### Vignette 3: `null` versus `[]` (Case M)

A tick box had a consumer-side default: the consumer never wanted `null`. The question "what do we return when nothing is found" was a product decision, not an extraction question. Case M ended in a new generic rule. The point for this series: an empty value is a decision that belongs to the owner and must be written down, as page 6 shows.

### Vignette 4: an item that contains the separator (Case EP)

SIMULATION. An item name contains a comma, for example "Item A, type 2". The shaping helper splits on commas and returns two elements. The data is right and the structure is wrong for that item. Case EP recorded the heuristic and its known failure class as a stated trade-off, in the Jira comment and in the consumer notice, instead of claiming the split is exact.

### Vignette 5: a scorer that scored lists as text (Case AQ)

The consumer was inside the workspace: the evaluation scorer. Deployed endpoints returned lists; the ground truth kept text; correct outputs scored wrong. Case AQ is the reminder to rule out a scoring artefact before concluding that a regression is real. A contract change has consumers you do not see in the ticket.

## The second failure: the message

After the change, a second round of rejection starts, this time about the message.

| Message failure | What it sounds like (SIMULATION) | Why it hurts |
|---|---|---|
| Approval claim | "Approved for production after a local smoke." | A smoke, one document or a local run is not approval |
| Blame | "BU is wrong, our output is correct." | The expectation may be legitimate and only unagreed |
| Silent decision | "Empty value now returns `[]`." with no record of who chose | The consumer did not choose; nobody can find the decision later |
| Half-true rollback | "Remove the key and all jobs return text." | Jobs stored while the key was on keep the list (page 5) |
| Premature status | "Moved to Dev Done." with no UAT retest of our own | The status is a promise to the PM and BU |

## Three questions behind every vignette

1. Which judge is complaining: the document, the consumer's code, the reviewer's expectation or a scorer?
2. Who decides what the consumer receives, and where is that decision recorded?
3. What exactly does our evidence prove, and which sentence would go beyond it?

The rest of the series answers these in order: page 2 gives the idea, page 3 the track, page 4 the design, page 5 the mechanics, page 6 the decisions, page 7 the messages.

## What this series does not claim

It does not say contract tickets are common or rare. No page measures how many consumers a type change breaks. It does not say a boundary change is always the best design: page 4 shows five options, including "do nothing and let the consumer split", which is sometimes right.

## Key takeaways

1. Right against the document is not the same as right for the consumer; four judges can call the same output wrong.
2. Ask which judge is complaining before you touch the model, a prompt or a profile.
3. Shape, empty value, separator and stored-job behaviour are the usual contract questions; each needs a named decision.
4. The scorer and other internal readers are consumers too.
5. After the change, the message can fail in its own way: overclaim, blame, silent decision, half-true rollback, premature status.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[3. Accuracy, Contract or Defect: Choosing the Track]] | [[7. The Message Set: Jira, PM, BU, Manager]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Home]] | [[Home]] | Next: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]]
