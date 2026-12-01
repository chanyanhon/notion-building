# 6. The Experiment Protocol

Navigation: Previous: [[5. Metrics and Denominators]] | [[Home]] | Next: [[7. Comparators, Scorers and the Noise Rules]]

---

**Time:** 8 minutes. Show the diagram, spend two minutes on the staged repeats (steps 4 to 6), then read one gate verdict aloud.
**Say this:** "Most candidates fail, so we find that out with two runs, not six. Only a candidate that improved and passed an audit earns the extra repeats. Then we compare it with the worst baseline run, we name every document that got worse, and we report the pack of old bug cases separately."

## The goal

Decide whether a change is a real improvement, using as few runs as possible, and without being fooled by one document, by noise or by a different data version.

This page is the order of work. The measuring rules behind it (which comparator, how big the noise is, what makes two runs comparable) are on page 7.

## The protocol at a glance

```mermaid
flowchart TD
  A[1. Pin identity: dataset version and ground-truth hash] --> B[2. Check coverage: documents with ground truth, cells with a target value]
  B --> C[3. Parity: reproduce the reported value on the deployed config]
  C --> D[4. Stage 1: 1 baseline + 1 candidate, same session, interleaved]
  D --> E{Improved?}
  E -->|no| F[Negative result: record it, next lever]
  E -->|yes| G[5. Audit, no new runs: real outputs, no document-specific wording, expected regressions written down]
  G --> H[6. Stage 2: 2 more baseline + 2 more candidate = 3 + 3]
  H --> I[7. Read in order, name every worse document]
  I --> J[8. Gates against the worst baseline run, old bug cases reported separately]
  J --> K{Verdict}
  K -->|pass| L[Proceed]
  K -->|fail| M[Next lever, or an owner-accepted trade-off in writing]
  K -->|inconclusive| N[Measure more]
```

## Step by step

### 1. Pin identity
Name the dataset version and record its ground-truth hash in the plan. Baseline and candidate use the same version. Choose the version from the lineage (the newest frozen descendant), never by name, date or memory. The plan can carry the pin as `<dataset>:<version>`, and the case tooling checks it (page 3 and page 4). See [[2. Core Idea: A Number Needs an Identity]].

### 2. Check coverage
The input folder may hold more documents than the ground truth has rows. Run only documents that have ground-truth rows. State how many documents run, and how many ground-truth rows have a value for the target field. If that count is zero, the run proves only "no regression on blanks" and says nothing about recall. Say so. (Case C is the same idea one level down: a pass on zero scored fields proves nothing.)

### 3. Parity
Before changing anything, reproduce the reported value on the deployed configuration using the original document. If you cannot reproduce it, you cannot claim a fix.

### 4. Stage 1: one plus one
Run **one** baseline and **one** candidate, interleaved in the same session. Read the target field, the per-document flips and the gates as far as one run can show them. If there is no improvement, or a gate fails obviously, stop and record a negative result. Do not spend more runs on a candidate that already failed.

One run per arm cannot show noise, so this stage cannot give a verdict. It can only reject.

### 5. Audit (no new runs)
Only a candidate that improved gets this step. Check without new runs: are the improved outputs real, not empty or shifted? Does the change contain document-specific wording? Which regressions do you expect? Write the expectations down before you see the full result.

### 6. Stage 2: the extra repeats
Only after an improvement **and** a passed audit: run two more baseline repeats and two more candidate repeats, so that you have 3 + 3 in total. Never launch all six at the start, and never start stage 2 automatically.

| Stage | Runs | Earned by | Can show |
|---|---|---|---|
| 1 | 1 baseline + 1 candidate | Nothing: always first | A clear failure; a first look at flips |
| Audit | 0 | An improvement in stage 1 | Whether the gain is real |
| 2 | +2 baseline, +2 candidate (3 + 3) | Improvement and a passed audit | The baseline spread, the gates, a verdict |

For a defect that code or a test can show (a rule, a crash), the repository's agent rule uses a lighter plan: a failing-then-passing test, one end-to-end run on the reported document and a small regression sample; repeats only for the parts that depend on the model.

### 7. Read in this order
1. Target field: accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips.
2. Whole form: canonical accuracy and escaped HIGH-wrong.
3. Collateral damage, compared with the **spread of the baseline repeats** (the A/A check, page 7). It exists only after stage 2.
4. Latency mean and p95, retries, failures.
5. Name every document whose target field got worse, even when the aggregate improved.

### 8. Gates
Compare against the **worst** baseline run. Every candidate repeat must pass.

| Gate | Rule |
|---|---|
| Target recall | Not lost |
| Blank false positives | Not higher |
| Accuracy and HIGH precision | Not lower |
| HIGH coverage | Drop at most 2 points |
| Overall delta | At least -0.2 points |
| Escaped HIGH-wrong | Not higher |
| Regressions | Within the baseline noise |
| p95 latency | At most 25 percent higher |
| Retries | At most 5 percent |
| Failed documents | None |

A failed gate means the next lever, or an owner-accepted trade-off recorded in writing. An inconclusive result means measure more. The gate list is a repository rule (single copy in the metrics guide); the eKYC gates are a proposed baseline until a person tunes them.

### 9. The old bug cases, separately
The matrix reruns every promoted BU case after the frozen dataset and scores only the confirmed fields. Report that pass separately. No previously promoted case may get worse on its confirmed fields. After a promotion, read how many fields that pass scored: it must equal the number of confirmed fields (Case C).

## A gate verdict, worked (ILLUSTRATIVE numbers, not from a real run)

A candidate for one field on a form with 12 marked documents (one document is about 8 points). Three baseline and three candidate repeats.

| Check | Worst baseline | Candidate repeats | Result |
|---|---|---|---|
| Target field correct cells | 4 of 12 | 9, 9, 8 of 12 | pass |
| Blank false positives | 1 | 0, 1, 0 | pass (not higher) |
| Whole-form canonical accuracy | 0.938 | 0.945, 0.943, 0.946 | pass |
| HIGH coverage | 0.900 | 0.893, 0.897, 0.895 | pass (drop under 2 points) |
| Escaped HIGH-wrong (cells) | 13 (baseline 12, 13, 13) | 13, 15, 14 | **fail** in repeats 2 and 3 |
| Documents worse on the target field | n/a | 1 named, printed layout | write down |

Reading: the target improved and one gate failed. Before calling the candidate bad, ask whether any wording change moves escaped HIGH-wrong by itself. That is the A/A control of page 7 (Case AB). If the A/A shows the same shift, the failure is noise and the verdict is "inconclusive, measure more"; if not, it is a real cost and the owner decides.

## Why these design choices

| Choice | Reason |
|---|---|
| Worst baseline, not mean | A mean baseline hides a bad run. Beating the worst run is a stricter bar that is easy to explain. |
| Same session, back to back | Results drift between sessions (Case HN: the same hint scored 15 of 16, then 6 of 16 in a later session). |
| One-plus-one first | Most candidates fail. A single pass finds that out for a third of the cost of six runs. |
| Three repeats | Enough to see the spread and take a majority, not enough to estimate a variance well. Treat them as a guardrail. |
| Name every worse document | An aggregate can improve while specific documents break (Case B: the reported document was fixed, 7 of 13 release documents got worse). |
| Interleave arms | Conditions can change during a session. Interleaving spreads that effect over both arms. |
| A probe is not a fix | A probe that shows the model can read the value is a hypothesis (Case HO: 14 of 16 on the reported document, 3 of 5 release documents from 8 of 8 to 0 of 8). |

## Statistical honesty

- The gates are **guardrails**, not hypothesis tests. They are cheap and conservative, and they are tuned to our sample sizes.
- With many cells, some flip by chance. A flip that appears in the majority of repeats is a watch item. A cell that goes from right in every baseline repeat to wrong in every candidate repeat is a regression.
- Prefer effect size and named documents over p-values. Use an exact test only where the sample is a single document with many runs.
- When the failure class or cause is unclear, run a small probe: at least 8 runs per arm on one document, then an exact test (Fisher). A probe pass still needs the frozen-dataset A/B.
- Absence needs numbers. "0 of 60 after against 2 of 30 before" is a one-sided p of about 0.11 (Case I), so say what was shown and what stays open.

## When to stop iterating

Stop when canonical accuracy exceeds 95 percent, or when three consecutive, genuinely different approaches each gain less than 2 points. Repeating the same approach does not advance the streak. The iteration journal and the full rule are in the package "Form and Country Onboarding: From First Document to a Frozen Baseline" (page 6).

## Test levels, in one table

| Level | What | Not enough for |
|---|---|---|
| Contract smoke | One document: configuration, endpoint, response shape | Accuracy, parity, reports |
| Four-form matrix | Five documents per form per lane | Production distribution, approval |
| Controlled experiment | Same environment, immutable baseline, declared factors | DEV/UAT parity |
| Manager snapshot | Selected forms and lanes, then a package | Production approval |

Say which level you ran. A smoke test is not approval.

## Key takeaways

1. Stage the repeats: one baseline and one candidate first; the extra two each only after an improvement and an audit.
2. Compare with the worst baseline run and with the baseline's own spread, never with the mean.
3. Name every document that got worse, and report the old bug cases as their own pass.
4. A probe or a single-document pass is a hypothesis; a failed gate is an owner decision in writing, not a silent override.

---

Related: [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix E: Gate and Decision Rules]] | [[Appendix A: Templates]] | [[9. Live Demo: The Eval Trust Demo Repo]]

Navigation: Previous: [[5. Metrics and Denominators]] | [[Home]] | Next: [[7. Comparators, Scorers and the Noise Rules]]
