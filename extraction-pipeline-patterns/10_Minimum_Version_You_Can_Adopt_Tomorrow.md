# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need a tool to start. You need seven rules and one page. Tomorrow, when someone reports a wrong field, write down the owning layer, pull the cheapest lever that can reach it, change one thing, look at every document, and stop by a rule. A text file and a table in a spreadsheet are enough."

## The seven rules

1. **Do the free checks first.** Read the logs. Compare the deployed config with git. Check that the document the report names really shows the field the report describes. Reproduce the value on the current base, with the current model, before you change anything. Several cases in this document shipped nothing because the bug was already gone or never existed (Case L, Case E, Case H).
2. **Name the owning layer before you touch anything.** Use the symptom table on page 2: format, resolution, crop, merge, hint, contract, model limit, or data. A lever in the wrong layer does nothing or does damage (Case AE).
3. **Pull the cheapest lever that can reach the cause.** The order is hint, rule, crop or DPI, second lane, model or effort, code. If the right answer can be computed from what the model already returned, write a rule. If the model cannot see it, change what it sees; do not reword (Case AC, Case AD).
4. **Change one thing per attempt, in general wording, and keep a record.** One change, a hint file, its hash, the result. No digits or names copied from the reported document. Check that the description, the hint and the crop do not contradict each other (Case AF).
5. **Measure every document, not the reported one.** Run a baseline twice to learn the noise. After the change, read the target field, then the whole form, then list every document that got worse and name it. An average hides a regression (Case AG, Case B).
6. **Stop by a rule.** At most 3 rounds in the escalation loop. Run one baseline and one candidate first, and only repeat if the first pass improved. When the cause is outside wording, write a negative result and ask the owner (Case D). Stopping is an outcome.
7. **Write down decisions.** Anything the consumer or the BU will see (empty value, a type change, an accepted regression, which branch continues) is the owner's choice, and you record it with the numbers (Case U, Case F).

## The one-page lever checklist

Copy this into the ticket, one block per field. No tooling needed.

| Step | Question | Your answer |
|---|---|---|
| 0 | Does the report match the image and the form? Does it reproduce on the current base and model? | |
| 1 | What is the symptom class: format, resolution, crop, merge, hint, contract, model limit, data? | |
| 2 | Which layer owns it, and which lever is the cheapest that can reach it? | |
| 3 | Which lanes and validators does the change touch? Is it config or code? | |
| 4 | What did I try, in what order, with which hint hash? | |
| 5 | What is the baseline spread (at least two baseline runs)? | |
| 6 | Result on the target field, on the whole form, on every other document? Which documents got worse, by name? | |
| 7 | Is any result resting on one or two documents? | |
| 8 | Rounds used (at most 3). Stop condition met? | |
| 9 | Decisions the owner must take (accepted regression, consumer-facing choice) | |
| 10 | Verdict: ship, drop, or ask the owner | |

Appendix A has the filled templates: lever plan, hint record with hash, probe round log, per-document regression table and verdict.

## What not to do first

| Do not start with | Why | Do this instead |
|---|---|---|
| Rewording the shared prompt | It moves every field of that call and is the least repeatable lever | Check for a rule, a crop or a second lane first |
| A new model | It moves every field and needs an owner and a full-set run | Try levers 1 to 4, and then measure every document |
| Code | Slowest to deploy and widest blast radius | Confirm that config cannot reach the cause |
| A third wording of the same hint | Wording is judged on one run and one run is noise | Look at what the model sees (page 7) |
| Judging on the reported document | One document is a hypothesis | The whole set, with every regression named |
| Fixing the symptom in your layer | The cause may be in the merge or the data | The symptom table, then the free checks |

## What this approach is not

- **Not a tool or a platform.** The method works with a text file, a table and the habit of listing every document. The repository's scripts and the demo make it faster; they are not required.
- **Not a promise that every field can be fixed.** Some fields hit a perception limit of the model; the method tells you so, with evidence, and routes the field to review instead of burning weeks.
- **Not a replacement for evaluation gates.** The lever order tells you what to try. The gates, frozen datasets and staged repeats in "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" tell you whether it counts.
- **Not an excuse to go slowly.** Most fields are fixed at the first or second lever. The ladder stops as soon as a lever works for every document.
- **Not a decision maker.** Consumer-facing choices, accepted regressions and model changes belong to the owner.
- **Not model-specific.** The numbers in this document come from specific models and forms. Never carry a number into your own project without measuring it there.

## When this is overkill

| Situation | Smaller version |
|---|---|
| A throwaway prototype with one test image | Just iterate; keep the rule "do not generalise from one document" |
| A cosmetic format fix with an obvious rule | Write the rule, run the whole set once, list the changed cells |
| A typo in a config value | Fix it, verify on the deployed config |
| A new form with no baseline yet | Establish a baseline first; the ladder starts when there is something to protect |
| A question where the owner has already decided to accept the risk | Record the decision; skip the loop |

What you should never skip, even in the small version: the free checks, the list of every document that changed, and a written decision when a result is accepted with a regression.

## Key takeaways

1. Seven rules cover it: free checks, owning layer, cheapest lever, one change with a record, every document, a stop rule, written decisions.
2. A one-page checklist per field is enough to start; nothing needs to be installed.
3. Do not start with the shared prompt, a new model or code; start with the free checks and the symptom table.
4. The method does not promise a fix; it promises a reason, a record and a stop.
5. Even the smallest version keeps the per-document list and the written decision.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix E: Lever Decision Rules]]

Navigation: Previous: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
