# Appendix E: Gate and Decision Rules

Navigation: Previous: [[Appendix D: Metric Dictionary]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to decide what to do on a pass, a fail or an inconclusive result, and when to ask the user. Do not change thresholds yourself. The authoritative text for the gates is `docs/guide/metrics-and-privacy.md` (section "Gates for a candidate fix"); where this page and that file differ, the file wins and this page has a bug. Every number in an example is ILLUSTRATIVE.

---

## Gates against the worst baseline

Rule from the metrics guide: compare every candidate repeat with the **worst** baseline repeat. Use 3 baseline and 3 candidate repeats, staged: one baseline and one candidate first, and the other two of each only after an audited improvement. Every candidate repeat must pass.

| # | Gate | Rule | Direction |
|---|---|---|---|
| 1 | Target recall | Not lost | Higher is better |
| 2 | Blank false positives | Not higher | Lower is better |
| 3 | Accuracy | Not lower | Higher is better |
| 4 | HIGH precision | Not lower | Higher is better |
| 5 | HIGH coverage | Drop at most 2 points | Higher is better |
| 6 | Overall delta | At least -0.2 points | Higher is better |
| 7 | Escaped HIGH-wrong | Not higher | Lower is better |
| 8 | Regressions | Within the spread of the baseline repeats | Named, not hidden |
| 9 | p95 latency | At most 25 percent higher | Lower is better |
| 10 | Retries | At most 5 percent of documents | Lower is better |
| 11 | Failed documents | None | Lower is better |

Accuracy means canonical accuracy. HIGH precision, HIGH coverage and escaped HIGH-wrong come from the confidence rows; say which comparator produced the HIGH and LOW labels ([[7. Comparators, Scorers and the Noise Rules]]). The metric keys are in [[Appendix D: Metric Dictionary]].

### Where each threshold comes from

| Item | Kind | Source |
|---|---|---|
| The eleven gates above and their thresholds (2 points, -0.2 points, +25 percent, 5 percent) | Repository rule | `docs/guide/metrics-and-privacy.md`; applied by the BU Bugfix agent, phase 2 |
| 3 + 3 repeats, staged | Repository rule | Same file |
| Stop rule (above 95 percent, or three different approaches each under 2 points) | Repository rule | Same file |
| eKYC gates | Proposed baseline, kept in that project's bugfix profile until a human tunes them | Same file |
| "One document is 8 points with 12 marked documents" | Arithmetic from the metrics guide | Same file |
| Five documents per form is directional | Repository rule (evidence classes) | Same file |
| Worst baseline instead of average | Series guidance (the reasoning is on page 6) | This presentation |
| A/A control for a wording edit | Series guidance | Page 7 |
| Consistent regression (right in every baseline repeat, wrong in every candidate repeat) versus watch list | Series guidance | Page 6 |
| The demo's gate set and its tolerances | Demo choice (SIMULATION) | `eval_trust_demo/gates.json`; see [[Appendix H: Demo Repo Location and Mapping to Production]] |

Do not present a series guidance item as a repository rule, and do not present a demo choice as either.

## Outcomes and what to do

| Outcome | Meaning | Next step |
|---|---|---|
| PASS | Every gate passed in every candidate repeat, and no document is unexplainably worse | Proceed to the PR, with the result table and the per-document table |
| FAIL | At least one gate failed | Try the next lever, or get an owner-accepted trade-off recorded in writing |
| INCONCLUSIVE | The difference is inside the noise band | Measure more (repeats, cells, an A/A control), never a looser story |
| NOT COMPARABLE | Different ground truth, dataset version, evaluation policy, document set or execution contract (`NOT_COMPARABLE` from the workbench) | Make the conditions equal, or score both arms on each version |
| UNAVAILABLE | At least one comparability identity is missing; it wins over a mismatch | Record the missing identity, then rerun or recover it. Never treat it as equal |
| BLOCKED | A document is incomplete, identity drifts, the provider stripped images or the response was truncated | Fix the cause. Never turn a blocked result into zeros |

## Per-document check (before any PASS)

List every document whose target field got worse, even when the aggregate improved. Name them in the verdict and give the failure class: whitespace only, dropped, substituted, extra, empty. A document right in every baseline repeat and wrong in every candidate repeat is a consistent regression; a majority-only flip goes to the watch list. The table is template 5 in [[Appendix A: Templates]].

## An accepted trade-off record (ILLUSTRATIVE)

A regression the owner accepts is a recorded decision, not a footnote.

```
Decision key: accept_regression_<field>     Decided by: owner (user)     Date: <date>
Question: the candidate raises the target field from 9 to 12 of 12 documents and one document
          (printed layout) goes from 3 of 3 to 1 of 3. Accept?
Choice: accept, because <reason in one sentence>; follow-up lever <named>
Evidence: run ids <...>; per-document table attached
Where it is written: the PR description and the message to the business unit, in calm, factual wording
```

## Reading the result, in order

1. Target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips.
2. Whole form: canonical accuracy, escaped HIGH-wrong.
3. Collateral damage against the baseline spread (and the A/A control when one exists).
4. Latency, retries, failures, only if the execution contract is equal.

## Stop conditions for iteration

Stop when canonical accuracy exceeds 95 percent, or when three consecutive genuinely different approaches each gain less than 2 points. Repeating the same approach does not advance the streak. A refinement of the same approach after the streak triggers is allowed, but it does not replace trying a new lever.

## Escalation when a field stays wrong

When a field still fails after a second lane, higher resolution and two hint attempts, run at most three rounds of the diagnostic loop: view, adjust, predict without the diagnostic field, audit, repeat or stop. A probe pass is a hypothesis, not a fix (Case HO). After three rounds, or when the cause lies outside wording, record a negative result and ask the owner.

## What to ask the user

Always ask, and record the answer, for:

- Which dataset version to use when a newer frozen version exists (decision key `dataset_version`).
- Widening the document set (it means labelling more documents).
- Removing a field from the evaluation skip list (it changes the scoring of the frozen release).
- Freezing a ground-truth version.
- Accepting a regression or a failed gate as a trade-off.
- Any consumer-facing choice: empty value, type change, behaviour for stored jobs.

If the user is unavailable, take the safer default, record it as a default, and list it as an open item.

## What never to do

- Compare arms across ground-truth versions, or across comparators.
- Use a draft version as gate evidence.
- Fill an expected value from the pipeline's own output.
- Edit a frozen version, a manifest or a snapshot that a run used.
- Loosen a gate after a failure.
- Report a smoke test or a local run as DEV, UAT or production approval.
- Publish document values, keys or tokens.

## Honest limits of the gates

- The gates are guardrails for a small number of repeats, not a significance test. The final call uses named documents and judgement.
- Five documents per form is directional. One document is a large step on small sets, so report counts next to rates.
- A pass is local evidence. Production has its own verification.

---

Related: [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix A: Templates]] | [[Appendix D: Metric Dictionary]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
