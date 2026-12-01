# 5. Evaluating a Model Change

Navigation: Previous: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Home]] | Next: [[6. Cost and Call Counts]]

---

**Time:** 7 minutes.
**Say this:** "We evaluate a model change on a ladder, cheapest rung first. A weak candidate should die on the cheap rungs, and a strong one has to survive the expensive ones. Every rung has the same three questions: did the model we meant actually run, is the difference bigger than the noise of the same setup, and did anything else get worse? And we are honest about which rungs have a committed tool and which were scratch work."

## The ladder

The ladder below is the recorded practice of the validator study, the bug-fix procedure and the experiment guide. Rungs 1 and 2 are what made the study cheap; rungs 3 and 4 are the gate.

| Rung | What it answers | Cost | Tool status |
|---|---|---|---|
| 1. Validator-only screening | Which candidates read the fields well, how stable they are, how long they take | Low: one role, frozen documents, no primary, no confidence step | Method documented; the scripts were scratch files outside the repository |
| 2. Offline pairing | What the LOW rate and escaped HIGH-wrong would be if this validator ran next to the saved primary outputs | Very low: no model calls | The 2x2 correctness analysis is committed; the LOW/HIGH simulation script was scratch |
| 3. Full arms with gates | Does the whole pipeline improve, and what else moves | Medium: baseline and candidate on the pinned frozen set plus the bug-report cases | Committed matrix runner and MLflow tracking |
| 4. Staged repeats | Is the gain real and larger than the noise | Medium to high | Rule in the bug-fix procedure; not machine-enforced |
| 5. Real DEV jobs | Does the deployed config behave like the harness | Low | Procedure |
| 6. UAT repeats | Same documents, deployed UAT | Medium | Procedure |
| 7. Production post-check | Does production match UAT within the UAT noise | Low | Release procedure (see the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises") |

### Rung 1: validator-only screening

The production validator call is run on its own: same bundle, same service class, no primary extraction and no confidence step. Documents are frozen ones, scored against frozen ground truth with the canonical comparator. In the recorded study, about 2662 cells per repeat over 71 documents; three repeats, and two expensive candidates got two. Metrics: accuracy, cells that change across repeats, pairwise "A right and B wrong" counts, time per document and retries. Two recorded insights are worth keeping. The study found the lever in the validator model, not the comparison rules (Case W). And the first screening was run at the wrong effort for the newest family because of the routing gap (Case AY): screening is only as true as the call path.

### Rung 2: offline pairing

Pair the saved primary outputs with the saved validator outputs and recompute HIGH and LOW. In the recorded study the simulation predicted a LOW rate of 3.7 percent where the real full arm gave 3.45 percent, and it reproduced two older real arms within noise. The committed part is `OutcomeCounts` in `ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py`: four cells (both correct, primary only correct, validator only correct, both wrong) and derived rates (validator rescue rate, primary rescue rate, shared-error Jaccard, phi correlation). The analysis refuses evidence that is not comparable. It is a correctness analysis; it does not by itself compute HIGH or LOW.

### Rung 3 and 4: full arms and staged repeats

```mermaid
flowchart TD
  A["Plan: pinned frozen set, gates, variants, repeats"] --> B["Run 1 baseline and 1 candidate, same session, interleaved"]
  B --> C{"Improvement and no obvious gate failure?"}
  C -->|no| D["Negative result: stop, next lever"]
  C -->|yes| E["Audit the raw outputs: gain real, no overfit wording"]
  E --> F["Run the 2 extra repeats of each: 3 + 3"]
  F --> G["Gates against the WORST baseline run"]
  G --> H["Per-document list: every document that got worse"]
  H --> I{"All gates pass?"}
  I -->|yes| J["PASS with named regressions, if any"]
  I -->|no| K["Next lever, or a trade-off accepted by the owner in writing"]
```

The staged rule (bug-fix procedure, Phase 2): run one baseline and one candidate first; read the first pass; if it shows no improvement or an obvious gate failure, stop and record a negative result; only after an audited improvement run the other two repeats of each. Never start 3 + 3 automatically.

The gates, versus the worst baseline run (`docs/guide/metrics-and-privacy.md`): target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents. The text does not say whether "retry rate" is per call or per document: write your definition into the plan. The eKYC gates in its bug-fix profile are a proposed baseline until a human tunes them.

Further rules from the procedure: use the dataset version the plan names, never "latest"; rerun the bug-report cases automatically with the matrix (`--bu-cases auto`) and require that no promoted case gets worse on its confirmed fields; before "PASS", list every document whose target field got worse, even when the aggregate improved (Case AG is the earlier example); stop iterating when accuracy exceeds 95 percent or three different approaches in a row each gain under 2 points.

## Prove the model that ran

| Service | Evidence | Verdicts |
|---|---|---|
| JP service | The `llm_call_completed` event carries model, role, family and (reasoning only) effort; the client-init line shows the default model and family | Read the events for the arm's time window |
| eKYC service | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` reads the model events and the config-load marker in a window; read-only; writes value-free evidence | MODEL_CONFIRMED (events exist and all name the expected model), MIXED, OTHER_MODEL, NO_EVENTS; exit code 0 only for MODEL_CONFIRMED |
| eKYC matrix | `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` requires `--expected-model` and `--model-verification` (`cloudwatch` or `asserted`); `--expected-effort` is optional | Refuses to run without them |

Also assert that the primary produced fields: record the primary field count of each document and block an arm with too few (Case CQ). Case Q is the reason for this section: a deployed configuration is a permit, not a licence plate.

## Noise: A/A and stability

- Repeats of the identical setup differ cell by cell. The spread of the baseline repeats is the noise band for "regressions within noise". One recorded form had roughly 440 of 4576 confidence cells flip between repeats of the same variant; another pair of develop repeats differed on 5 fields.
- Compare models with at least three repeats and a per-cell majority; in the recorded study the other candidates changed between 43 and 303 of 2662 cells between repeats, the most stable changed 17 (Case CN).
- Interleave baseline and candidate in the same time window. Provider speed varies by time of day; two baselines hours apart differed on about 30 unrelated cells. Do not edit a profile while a run reads it.
- Prompt wording is noisy even at temperature 0. Judge a wording on a repeated probe (for example 15 documents times 6 repeats), not on one run. Three wordings of one hint gave very different counts of unwanted zero-wording cells on a repeated probe (the project notes record the figures in different forms, so none is quoted here).
- With small sets, a handful of documents per form is directional only.

## Pitfalls on the ladder

| Pitfall | Example | Control |
|---|---|---|
| Harness input differs from production | An old evaluation runner rendered images about 1.33 times larger than production (Case AU) | Send the original uploaded bytes and the production page size |
| A model fills blanks | Default filled into blank boxes created false LOW (Case CO) | Score blank-field behaviour on its own |
| LOW goes down but HIGH-wrong goes up | A third read on disagreeing cells roughly halved the modelled LOW rate but raised escaped HIGH-wrong by about 9 to 18 cells; not adopted (Case CV) | Gate on escaped HIGH-wrong, not on LOW alone |
| A pass on a subset | One reported document fixed, release documents worse (Case B) | Full set and the bug-report pass |
| Latency compared across setups | Different concurrency, timeout or retries | Execution contract (page 7) |

## What is committed and what is not

Committed: the matrix runner, MLflow tracking, the 2x2 pairing analysis, the comparability check (page 7), the eKYC model check and snapshot scripts, the repeat orchestrator (`scripts/run/repeat_condition.py` in `ocr_eval_mlflow`) and the variance analyser (`scripts/run/run_variance.py` in the same repository). Not committed: the validator-only screening scripts and the LOW/HIGH simulation. Do not cite them as repository tools; the demo (page 9) rebuilds the ideas on invented models.

## Key takeaways

1. Use a ladder: screen the role alone, simulate offline, run gated arms, repeat in stages, then verify on deployed environments.
2. Stop early: a candidate that fails the first pass is a recorded negative result, not a reason to spend the other repeats.
3. Prove the served model and effort from the call events before any arm counts; also assert that the primary produced fields.
4. Judge differences against the A/A noise band and the worst baseline run; list every document that got worse.
5. Name which tools are committed and which were scratch; do not present a scratch result as a repeatable procedure.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix E: Model Decision and Gate Rules]]

Navigation: Previous: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Home]] | Next: [[6. Cost and Call Counts]]
