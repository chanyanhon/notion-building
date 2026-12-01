# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our tooling to start. You need seven rules and one page of notes per experiment. Do that for a month, then decide what to automate. And be clear about what it is not: it makes errors visible, it does not make the model better."

## You do not need our tooling to start

The mechanisms on the earlier pages are code, but the ideas are habits. Seven of them cost nothing.

## Seven rules

1. **Give every number an identity.** Write the dataset version, the ground-truth hash, the configuration, the number of repeats and the metric with its denominator next to the number. If you cannot, say "unverified".
2. **Version the ground truth.** Keep it in files, never in someone's spreadsheet. A change is a record with a decision, a reason, a count and a confirmation level. A mistake is fixed by a new version, not by an edit. Choose a version from the chain of parents, never by name, date or memory (Case AP).
3. **Never let the system label itself.** An expected value comes from the business or from an explicit owner rule. The system's own output is a probe, not ground truth (Case A).
4. **Compare like with like.** Same data version, same ground-truth hash, same scorer, same execution contract, same session, arms interleaved. If an identity is missing, write "unavailable"; if one differs, write "not comparable" (page 7). Then stop.
5. **Run the baseline more than once.** Take its spread as the noise floor. Compare the worst baseline run with the candidate, and allow the spread, not more. Start with one run per arm and add repeats only after an improvement (page 6).
6. **Name every document that got worse.** An aggregate that improves proves nothing about the documents that broke (Cases B, AG).
7. **Turn every reported bug into a permanent test, and check that it scores.** After promoting a case, confirm the number of scored cells equals the number of confirmed cells (Case C).

## A one-page starter

| Item | What to create |
|---|---|
| Ground truth | A folder per version, a parent pointer, a change list with counts, a hash |
| Run record | Dataset version, ground-truth hash, code commit, configuration hash, repeats, metric definitions, which comparator made the labels |
| Plan | Baseline, candidate, documents, repeats, gates, approver (see [[Appendix A: Templates]]) |
| Verdict | Gate table, list of worse documents, accepted trade-offs with the decider's name |
| Regression pack | One row per reported bug, confirmed fields only, with a scope |

## A one-hour setup

Guidance, not a repository rule; the times are our estimate and were not measured.

| Step | Do |
|---|---|
| 1 | Pick one form. Copy its ground truth into a folder named for a version and compute its hash |
| 2 | Write the plan template for the next change: dataset version, hash, documents, repeats, gates |
| 3 | Run one baseline and one candidate in the same session. Write down what you see; stop if there is no improvement |
| 4 | Keep a list of the documents that got worse, even if it is empty |
| 5 | Write the run record next to the number in your report |

## What to automate first

In this order:
1. Compute and store the ground-truth hash with every run.
2. Refuse to compare runs with different hashes, and say "unavailable" for a missing one.
3. List the documents that got worse.
4. Rebuild ground truth from a parent plus change records, and verify it.
5. Check that the plan pins the newest frozen version, and fail when an older one is pinned without a recorded decision.

The [[9. Live Demo: The Eval Trust Demo Repo]] shows the ledger and the gate on synthetic data (SIMULATION). The real tools behind it are listed in [[Appendix C: Command Reference]].

## What to ask in your next review

- "Which ground-truth version is this, and is it the newest frozen one?"
- "How many repeats, and how far apart were the baseline repeats?"
- "Which documents got worse?"
- "Which comparator made the confidence labels?"
- "How many cells did the regression pack actually score?"

## Seven things to do this week

| Who | Action |
|---|---|
| Everyone | Put dataset version, ground-truth hash and repeat count next to the next number you report |
| AI engineer | Run stage 1 (one plus one) before any larger run; keep the worse-document list |
| QA or auditor | Pick one regression case and check that it scores at least one field (Case C) |
| PM or BU liaison | Ask for the owner's confirmation level on every ground-truth change request |
| Director or manager | Ask for the worse-document list before accepting any "improved" claim |
| SRE or DevOps | Record the execution contract next to every latency figure |
| New engineer | Read page 2 and page 7, then explain in one sentence why two numbers may not be comparable |

## What this approach is not

- It is not a way to make the model better. It makes errors in the measurement visible.
- It is not an approval process. A passed gate is evidence; the owner approves, and a smoke test or one document is never approval.
- It does not prove accuracy in production. Five documents per form is directional, and ground truth can itself be wrong (Case A).
- It is not statistics. The gates are guardrails tuned to our sample sizes, not hypothesis tests.
- It does not replace the deployment gates of the package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises".
- It does not make the baseline noise go away. Three repeats show a spread; they do not estimate a variance well.

## When this is overkill

| Situation | A lighter version |
|---|---|
| A throw-away experiment that nobody will read again | Write the dataset version and the number of repeats in the file name |
| A first look at a new idea on one document | Run one baseline and one candidate; call it a probe, not a result |
| A single-use script on data you created today | Keep the hash and skip the ledger |

It is not overkill for any number that will be used to decide, to report to the business, or to approve a change.

## Key takeaways

1. Seven rules and a one-page record give most of the trust; no new tool is needed to start.
2. The identity of a number is the dataset version, the ground-truth hash, the configuration, the repeats and the comparator.
3. Automate in order: hash with every run, refuse mismatches, list the worse documents, rebuild ground truth from records, check the pin.
4. Ask the same four questions in every review.
5. This approach makes errors visible; it does not remove them, and it is not approval.

---

Related: [[2. Core Idea: A Number Needs an Identity]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[9. Live Demo: The Eval Trust Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
