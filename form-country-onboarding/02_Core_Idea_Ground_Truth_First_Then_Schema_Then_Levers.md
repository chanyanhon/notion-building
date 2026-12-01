# 2. Core Idea: Ground Truth First, Then Schema, Then Levers

Navigation: Previous: [[1. Why Onboarding Takes Longer Than Expected]] | [[Home]] | Next: [[3. The Onboarding Lifecycle and Who Owns Each Step]]

---

**Time:** 3 minutes.
**Say this:** "We read the ground truth before we write the schema. We get a baseline before we pull any lever. We pull one lever at a time and write it down. And we decide the stop rule before we start, because the code already computes it. In that order, the five surprises on page 1 show up in the first week, not in the third."

## The idea

Onboarding a form is a short loop with a fixed order.

| Part | Meaning | What it looks like in this workspace |
|---|---|---|
| **Ground truth first** | The expected values decide what the schema is | The strict loader reads two header rows (labels, then field keys); the scaffold's onboarding manifest refuses to load when the ground truth does not load or has no data row |
| **Schema derived** | Field names come from the real key row, never from a guess or a position | A key map in the policy when the ground truth uses other names than the schema |
| **Levers after a baseline** | Nothing is tuned before one honest run exists | A one-document smoke, then a small matrix or controlled run; a smoke is never approval |
| **One lever, one record** | Each change is a hypothesis with a category and a number | The iteration journal with eight allowed approach categories |
| **A stop rule** | The loop ends by rule, not by tiredness | The code decides: above 95 percent exact, or a streak of low gains from different approaches (page 6) |

## The loop in one diagram

```mermaid
flowchart LR
  G[Read the real ground truth] --> S[Derive schema and policy]
  S --> B[Baseline run]
  B --> L[One lever, one hypothesis]
  L --> R[Run and compare]
  R --> J[Record in the journal]
  J --> D{Stop rule}
  D -->|continue| L
  D -->|stop| F[Freeze and hand over]
```

The diagram is the whole method. Page 3 puts owners on each box; pages 4 to 6 fill them in.

## Why this order

| If you do this first | What tends to happen | Example |
|---|---|---|
| Schema before ground truth | Fields that the ground truth does not have, or the other way round; scoring that skips fields silently | The ground truth carried a constant document-type value on every row; it belongs in a deterministic rule, not in the prompt (Case DB) |
| Prompt before baseline | You cannot tell a gain from noise | A first baseline of about 65 percent became about 92 percent over ten iterations in one form, and the largest early steps came from postprocessing and routing, not from prompt text (Case DH) |
| Several levers at once | You cannot attribute a change | A model swap and a hint rewrite in one run |
| No stop rule | One more iteration is always possible | Case DH shows a form whose notes record the streak rule as met while the accuracy was still below the target |
| Review at the end | The last points are not the model's | Case DA |

The numbers in the second row come from a local knowledge note of one form at the time of writing, not from a rule. They show the order of magnitude of what deterministic levers can do on a new form.

## Cheapest lever first

Series guidance, not a repository rule: before touching a prompt, ask whether a deterministic rule can do the job.

| Symptom | Lever to try first | Why |
|---|---|---|
| A field has the same value on every document | Pin it in postprocessing (Case DB) | A prompt can be ignored; a rule cannot |
| Full-width versus half-width characters | A deterministic character rule (Case X) | The model normalises them on its own |
| A layout-specific field filled on the wrong layout | A rule keyed on another field (Case AI) | A prompt instruction had no measurable effect |
| Name spacing differs from the ground truth convention | A scoring rule in the evaluator policy | It is a convention of the scorer, not a reading error |
| Empty values on one layout only | Widen or recalibrate the region (Case Z) | The problem is where the model looks |
| Handwriting the model reads inconsistently | A focused second lane or a model decision | Prompt wording rarely fixes perception |

## Repository rule, series guidance, demo choice

| Kind | Example in this package |
|---|---|
| Repository rule | The loader contract; the allowed approach categories; the stop decision computed in code; version names created only by the dataset tool; no experiments inside the service repository |
| Series guidance | Read the ground truth before the schema; cheapest lever first; one lever per iteration; the hardcoding audit list |
| Workshop choice | Invented tables labelled SIMULATION in the exercises |

## What the method does not give you

It does not tell you what the business unit wants; the consuming team may name the fields it really uses, and that list is worth asking for at intake. It does not make a five-document smoke statistical. It does not create the service-side files; those come by pull request (page 3). And it does not remove the need to look at the images: the journal records numbers, and the numbers are only as good as the ground truth.

## Key takeaways

1. Order of work: real ground truth, then schema and policy, then a baseline, then levers one at a time.
2. A schema derived from the key row cannot contain a field the ground truth lacks; the loader refuses a manifest whose ground truth does not load.
3. Deterministic levers (pin, character rule, routing signal, scoring rule) come before prompt wording.
4. The stop rule is decided in code and written in the journal, not argued per iteration.
5. A smoke or a one-document result is a check of the contract, never an approval.

---

Related: [[1. Why Onboarding Takes Longer Than Expected]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[4. Ground Truth and Schema Derivation]] | [[6. Iteration, Journals and the Stop Rule]]

Navigation: Previous: [[1. Why Onboarding Takes Longer Than Expected]] | [[Home]] | Next: [[3. The Onboarding Lifecycle and Who Owns Each Step]]
