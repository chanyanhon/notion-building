# 1. Why Our Numbers Cannot Be Trusted

Navigation: Home | Next: [[2. Core Idea: A Number Needs an Identity]]

---

**Time:** 4 minutes.
**Say this:** "An evaluation number can be wrong in eight different ways, and none of them is a modelling mistake. A better model does not fix a wrong label, a skipped field or a comparison across data versions. Before we ask whether a number is good, we ask what produced it."

## The goal of this page

Show that an evaluation number can mislead in eight different ways, and that every one of them happened to us. After this page the audience should ask "what produced this number?" before they ask "is it good?".

## Eight ways a number misleads

| # | Failure | What it looks like | Where we saw it |
|---|---|---|---|
| 1 | One document stands for the whole set | "The fix works" because the reported document now passes | Case B: a candidate read the reported document 3 of 3 with HIGH confidence, but the target field got worse on 7 of 13 release documents |
| 2 | Noise read as signal | A change "moves" a metric that moves anyway | Case AB: in an A/A control, rewording an unrelated prompt row moved HIGH-wrong, so a movement of that size is not a result |
| 3 | Wrong ground truth | The pipeline looks wrong, or looks right, because the label is wrong | Case A: a one-character typo in a title on every row of the ground truth |
| 4 | Ground truth leaks into configuration | A wrong label is copied into a rule, and the rule then creates the error | Case A: a pin rule rewrote the extracted value to the wrong label, so the validator disagreed and confidence went LOW |
| 5 | Scoring silently skips the cell | The regression test passes because it measures nothing | Case C: the evaluation policy skipped the confirmed fields, so the BU pass scored 0 fields on the broken build and on the fix |
| 6 | Arms compared across data versions | Baseline and candidate were scored on different ground truth, or on a copy that lacked later fields | Case AP: the release copy lacked later ground-truth fields, so correct output scored wrong. Case BI: the "newest dataset" was chosen by name or memory |
| 7 | The same word, two rules | "Correct" means one match rule in the service and another in the experiment scorer | Case HA: a note said exact, canonical and normalised all count as correct; that is true only for the deployed comparator |
| 8 | The harness does not see what production sees | The experiment passes on an input that production never gets | Case AU: the evaluation harness rendered images larger than production did |

A ninth habit sits behind all of them: an aggregate hides a loser. Case AG: the aggregate gain hid one printed-layout regression; it was accepted only in writing, document by document.

## What these have in common

None of them is a modelling mistake. They are **measurement** mistakes. A better model does not fix them. Only a better measurement discipline does.

| Failure class | What was missing |
|---|---|
| 1, 2 | A full-set gate and a measured noise band |
| 3, 4 | Ground truth with an author, a reason, a count and a hash |
| 5 | A check of how many fields the test actually scored |
| 6 | A version chain, a pin and a machine check of the pin |
| 7 | One place that says which comparator produced a label |
| 8 | Harness input parity and an execution contract |

## What goes wrong in practice

- People report a metric without the data version behind it.
- People compare two runs that were not produced under the same conditions.
- People edit ground truth by hand, and nobody can say afterwards what changed.
- People trust an aggregate and never look at the documents that got worse.
- People trust a regression test and never look at how many cells it scored.
- People quote "accuracy" without saying which match rule decided it.

## What a wrong number costs

| Who | What goes wrong |
|---|---|
| Director or manager | A release or a model change is approved on a figure that would not survive a second look |
| PM or BU liaison | BU is told "fixed" and the same document breaks again; or BU is told "not reproducible" when the test measured nothing |
| AI engineer | Days spent tuning a prompt against a label that was wrong, or against noise |
| QA or auditor | No way to rebuild the number from its inputs, so the evidence cannot be audited |
| New engineer | Learns the folklore ("latest dataset", "exact match is enough") instead of the rule |

The cost is not only the wrong decision. It is the loss of trust: after one number turns out to be a measurement artefact, every other number needs a second look, and nobody has time for that.

## Five questions to ask about any number today

| Question | If the answer is "I do not know" |
|---|---|
| Which documents, which ground-truth version, which hash? | The number has no identity (page 2) |
| Which cells were scored, and how many? | The scope or the skip list may have removed cells (page 3) |
| Who changed the ground truth, and why? | There is no ledger (page 4) |
| Which comparator decided "correct", and what is the denominator? | Two readers may mean two numbers (pages 5 and 7) |
| How big is the normal spread, and how many repeats were run? | A difference may be noise (pages 6 and 7) |

## What this presentation gives you

| Problem | Mechanism | Page |
|---|---|---|
| Which data produced this number? | Identity of a number | [[2. Core Idea: A Number Needs an Identity]] |
| What data layers exist, and which cells count? | Frozen versions, BU snapshots, scope, skip list, pin | [[3. The Data Layers]] |
| Where does the ground truth come from and who changed it? | Lineage ledger | [[4. Ground Truth Governance]] |
| What exactly was measured? | Metric definitions and denominators | [[5. Metrics and Denominators]] |
| Is the improvement real? | Staged A/B and gates against the worst baseline | [[6. The Experiment Protocol]] |
| Which comparator and which noise band? | Comparator tiers, A/A control, execution contract | [[7. Comparators, Scorers and the Noise Rules]] |

## Note for the speaker

Do not name customers, tickets or documents, and do not show document values. Case letters, field names and counts are enough. Each failure above has a one-line story; save the long stories for [[8. Case Studies: Numbers That Lied]]. For the 30-minute path, pick failures 1, 3 and 5: they are the easiest to follow and the hardest to forget.

## Key takeaways

1. An evaluation number can be wrong in at least eight ways, and all eight happened to us.
2. Every one of them is a measurement mistake, not a modelling mistake, so only measurement discipline fixes it.
3. A pass on the reported document, a pass on a test that scored zero fields, and a gain inside the noise band all prove nothing.
4. Before asking "is the number good?", ask "what produced it, and which cells and comparator are behind it?".
5. The rest of this presentation turns those questions into mechanisms: identity, layers, a ledger, definitions and gates.

---

Related: [[Appendix G: Common Mistakes]] | [[Appendix B: Glossary and FAQ]] | Package "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" (the HIGH and LOW side of a wrong number)

Navigation: Home | Next: [[2. Core Idea: A Number Needs an Identity]]
