# Appendix E: Model Decision and Gate Rules

Navigation: Previous: [[Appendix D: Model Role and Setting Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "may I change this model", "which gates apply", "what must I prove before I trust an arm", "who decides a trade-off", "what is a repository rule and what is only our advice", "when do I roll back" and "what does the demo choose differently". It keeps three kinds of statement apart: rules written in the repository (the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md`, the shared instructions `.github/copilot-instructions.md`, the metrics and experiments guides under `docs/guide/`, the release agent `.github/agents/uat-to-prod-deploy.agent.md`, and the code of the matrix runner, the comparability check and the model check), guidance of this series, and choices made only for the demo. All were read on 2026-11-27. The decision flow below is a reading order built by this series; it is not an algorithm in the repository. The repository has no cost gate, no stability gate and no definition of "retry rate"; where this page names one, it says whose choice it is. Never add document values, job ids, ticket ids, account ids, table, bucket or log-group names, host names or URLs when you use these rules in a note.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in code, a config file, a script, an agent file or a guide, and checkable there | `[RULE]` |
| Series guidance | Our advice; a team may change it | `[GUIDANCE]` |
| Demo choice | Made only for the demo; every number is SIMULATION | `[DEMO]` |

A fourth mark is used where a figure comes from a project note: `[RECORDED]` (copied, not recomputed; a decision of that project at that time, not a rule for all).

## 2. The decision flow

```mermaid
flowchart TD
  P["Change proposed: role, model class, effort"] --> W["Write the plan: gates, variants, repeats, rollback"]
  W --> F{"Family and effort path checked for the new name?"}
  F -->|no| F1["Check routing and the call event first"]
  F1 --> F
  F -->|yes| S["Cheap rungs: validator-only screening, offline pairing"]
  S --> R1["Run 1 baseline and 1 candidate, same session"]
  R1 --> I{"Improvement and no obvious gate failure?"}
  I -->|no| N["Record a negative result and stop"]
  I -->|yes| A["Audit raw outputs; then the 2 extra repeats of each"]
  A --> G{"All gates pass against the worst baseline run?"}
  G -->|no| T{"Owner accepts a named trade-off in writing?"}
  T -->|no| N
  T -->|yes| D["Deploy in order: code, profile, feature configs; backup pinned first"]
  G -->|yes| D
  D --> V["Prove the served model from logs, then post-check on the same documents"]
  V --> X{"Verification failed or a confirmed field regressed?"}
  X -->|yes| B["Rollback by the release procedure: config restore, then code if needed"]
  X -->|no| C["Close with counts, run ids and dates"]
```

How to read it:
- Everything up to "Deploy" is read-only or runs on frozen data; nothing in it writes to a shared environment.
- The two exits "negative result" and "rollback" are finished outcomes, not failures of the process.
- The question about the family and effort path comes first because a wrong path makes every later number a measurement of something else (Case AY).
- The deploy box compresses the release procedure; its own gates are in the series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises".

## 3. Repository rules `[RULE]`

### 3.1 Gates and staged repeats

| # | Rule | Source |
|---|---|---|
| 1 | Gates are judged against the WORST baseline run, not the best or the mean | Metrics guide; BU Bugfix agent, Phase 2 |
| 2 | The gate list: target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least -0.2 points; escaped HIGH-wrong not higher; regressions within baseline noise; p95 at most +25 percent; retry rate at most 5 percent; no failed documents | The same |
| 3 | Staged repeats: run one baseline and one candidate first, same session, interleaved; read the first pass; if it shows no improvement or an obvious gate failure, stop and record a negative result; only after an audited improvement run the other 2 repeats of each (3 + 3); never start 3 + 3 automatically | BU Bugfix agent, Phase 2 (text; not machine-enforced here) |
| 4 | Read in order: target field, whole form (canonical accuracy, escaped HIGH-wrong), collateral against the spread of the baseline repeats | The same |
| 5 | Rerun the bug-report cases automatically with the matrix (`--bu-cases auto`, the default) and read that pass separately; no promoted case may get worse on its confirmed fields | The same; matrix runner argparse |
| 6 | Before "PASS", list every document whose target field got worse, even when the aggregate improved (Case AG) | The same |
| 7 | Use the dataset version the plan names, not "latest"; a draft is never gate evidence | The same; release agent |
| 8 | Stop iterating when accuracy exceeds 95 percent or three different approaches in a row each gain under 2 points | Metrics guide |
| 9 | Canonical accuracy is the decision metric; exact, normalized and fuzzy are diagnostics; missing ground truth is unavailable, never zero | Metrics guide |
| 10 | Five documents per form is directional only | Metrics guide; experiments guide |

### 3.2 Evidence of which model ran

| # | Rule | Source |
|---|---|---|
| 11 | The eKYC matrix refuses to start without `--expected-model` and `--model-verification` (`cloudwatch` or `asserted`); `--expected-effort` is optional and recorded | `ekyc_matrix.py` argparse |
| 12 | The model check returns MODEL_CONFIRMED only when events exist and every event names the expected model; MIXED when the expected model and others appear; OTHER_MODEL when the expected model never appears; NO_EVENTS when nothing was logged; exit code 0 only for MODEL_CONFIRMED | `ekyc_checks.py`; `ekyc_model_check.py` |
| 13 | A deployed configuration version does not prove which model served a run | Docstring of the snapshot script |
| 14 | A condition is BLOCKED, never scored as zero, when a document is incomplete, a lane has logical errors, identity hashes drift, the provider strips images or the response is truncated | Experiments guide |
| 15 | Experiments run in the evaluation repositories and are tracked in MLflow with ticket, role and project tags; never inside the service repository | Experiments guide |

### 3.3 Comparing runs: the execution contract and verdict words

| # | Rule | Source |
|---|---|---|
| 16 | The matrix runner records an `execution_contract` with four keys: `parallel` (default true), `document_concurrency` (default 1), `request_timeout_s` (default 120.0), `max_retries` (default 3) | Matrix runner |
| 17 | The guides list a wider contract of eight items (parallelism, document concurrency, timeout, retries, provider route, image detail, temperature, reasoning effort); a missing value in the baseline makes latency "not comparable" in words | Experiments and metrics guides |
| 18 | The comparison code checks six items per pair: form, dataset release, evaluation hash, document-set hash, field-policy hash, execution-contract hash. A missing or empty item gives UNAVAILABLE, a different item gives FAIL, all equal gives PASS. A seventh entry, `identity_scope`, is derived (PASS only if form and dataset release both pass) | `comparability.py` |
| 19 | Final status: any UNAVAILABLE gives UNAVAILABLE (missing wins); else any FAIL gives NOT_COMPARABLE; else PASS | The same |
| 20 | Concurrency above one in the harness is load evidence, not a baseline | Experiments guide |
| 21 | The pairing analysis counts four cells (both correct, primary only correct, validator only correct, both wrong) and derives rescue rates, shared-error Jaccard and phi; it refuses evidence that is not comparable | `paired_analysis.py` |

### 3.4 Decisions, approvals, deploy and rollback

| # | Rule | Source |
|---|---|---|
| 22 | Consumer- or BU-facing decisions (an accepted regression, an output type) are asked of the user and recorded; if the user is unavailable, take the safer default, record it as a default and list it as an open item | Shared instructions |
| 23 | Ask before push, pull request, database write, deploy, delete, Jira comment or status change, email, scheduler load | Shared instructions |
| 24 | A smoke, one document or a local run is not DEV, UAT or production approval | Shared instructions |
| 25 | Frozen datasets and snapshots are immutable; a new case goes to the bug-reported cases | Shared instructions |
| 26 | Release order for a combined change: code, then profile, then feature configs; the pre-push backup is pinned once (a second backup would capture a half-pushed state); the push and the restore are run by the user in their own terminal; a restore needs a dry run first | Release agent, G5 and G6 |
| 27 | Rollback triggers (any): verification failed, a regression against the baseline on a confirmed field, a new error pattern, failed jobs. Config: the user runs the restore of the pinned backup; code: redeploy the previous image, then re-verify config compatibility; the choice is the user's | Release agent, G6 |
| 28 | Post-deploy check: same documents with label `post`; PASS when the production-versus-UAT disagreement is within the UAT repeat noise plus a stated margin and no confirmed field moves from stable-correct to wrong; a confirmed-field flip is re-sent twice before any rollback talk | Release agent, G6 |
| 29 | The evaluation repository's config mirror must equal the service profiles byte for byte after every merge; after a model change update the policy sidecar hash and the test expectations; rerun all suites | Shared instructions; `sync_project_config.py` |
| 30 | Reporting words: counts, run ids and dates; no "model drift", "flaky", "proven", "verified" or "no regression" without proof | Release and deployment guide |

### 3.5 eKYC gates

| # | Rule | Source |
|---|---|---|
| 31 | The eKYC bug-fix profile carries its own gates (accuracy delta at least -1 point; category-level deltas at least -2 points; 0 failed documents; retries at most 5 percent; p95 at most +25 percent of a recorded baseline; 3 repeats; compare with the worst baseline repeat). The metrics guide calls them a proposed baseline until a human tunes them | eKYC project note `[RECORDED]`; metrics guide |

## 4. What the repository does not define `[RULE]` gaps

| Missing | Consequence | Who must decide |
|---|---|---|
| The definition of "retry rate" (per call or per document) | The 5 percent gate can be passed or failed by definition | The plan author writes it into the plan |
| Any cost gate or price per document | Cost cannot fail a gate; it is an owner decision | The owner; record the price used and its date |
| Any stability gate (flipping cells between repeats) | The "regressions within baseline noise" gate is the only guard | The plan author; report the flip count |
| A rule for a failed primary segment (no equivalent was found of the guard that protects Lane A from a failed Lane B crop) | A silent fallback can look like a model failure (Case CQ) | Assert a primary field count in the run |
| Production latency percentiles | Harness numbers cannot be called production | DevOps monitoring; say "harness only" |
| The remaining four items of the eight-item contract in the runner | Provider route, image detail, temperature and effort may differ between runs without a NOT_COMPARABLE; whether the pipeline identity hash covers them was not confirmed | Record them in the plan; check by hand |

## 5. Series guidance `[GUIDANCE]`

| # | Guidance | Why |
|---|---|---|
| G1 | Name the role and the key chain before you change a model (Appendix D); a change to the wrong key moves nothing | The validator ignores `runtime`; Lane B reads its own bundle |
| G2 | Check the family and effort path of the new name before the first run: sent, ignored or not settable | Unknown names take the default path silently (Case AY, Case CP) |
| G3 | Climb the ladder from the cheap rung: validator-only screening, offline pairing, then full arms | A weak candidate should die early (Case CR) |
| G4 | Use at least 3 repeats and a per-cell majority to compare models; report the cells that flip | Stability gaps are larger than most accuracy gaps (Case CN) |
| G5 | Score blank-field behaviour on its own line | A model that fills defaults creates false LOW (Case CO) |
| G6 | Assert a minimum primary field count per document and block the arm below it | A silent fallback hides a failed primary (Case CQ) |
| G7 | Run baseline and candidate interleaved in the same time window; do not edit a profile while a run reads it | Provider speed varies by time of day |
| G8 | Judge a prompt wording on a repeated probe, not one run | Wordings of one hint gave very different results at temperature 0 |
| G9 | Write the gates, the p95 method, the retry-rate definition and the rollback in the plan before the run | The gate text leaves definitions open |
| G10 | Record price, price date, tokens per call and calls per document with every run | Cost is the least measured axis |
| G11 | Gate on escaped HIGH-wrong, not on LOW alone | A third read lowered LOW and raised escaped HIGH-wrong (Case CV) |
| G12 | Set effort by measured accuracy at low first; try medium only if low fails | Medium was no better and slower on one fix (Case CW) |
| G13 | Keep harness concurrency at the owner's cap and label any load arm separately | Concurrency above the cap hung a profile once (Case CS) |
| G14 | After any routing or prefix change, re-check every role, not only the one you meant (box drawing, classification) | A prefix update can switch off an unrelated role (Case CI) |
| G15 | After a model swap test list separators, widths and zero-value wording | The swap moved output conventions (Case T) |
| G16 | A documented exception is a decision with a name, a date and the evidence | An accepted p95 gap needs a record (Case CY) |

## 6. Recorded project decisions `[RECORDED]`

These are what the JP project decided on its own evidence. They are not rules for another project and may be superseded.

| Decision | Evidence class | Source |
|---|---|---|
| Use effort `low` when validator-only accuracy at low is at least 96 percent; otherwise ask the owner | A study result (97.5 percent at low, 97.6 at medium for one class) | Project knowledge file |
| Keep reasoning effort at `low` for the primary; medium was tried and discarded | Owner rule | Form knowledge page |
| Validator-only and matrix runs use document concurrency 3 only | Owner rule after a hang at 6 | Project note |
| The primary-field-count check used a threshold of at least 20 fields | One experiment | Project note |
| A third read on disagreeing cells was modelled and not adopted | Offline model | Case handoff |
| p95 +32 percent in one arm was accepted for fixed targets | Owner acceptance | Form knowledge page |

## 7. Demo choices `[DEMO]`

The demo (page 9, [[Appendix H: Demo Repo Location and Mapping to Production]]) mirrors the repository rules above and adds choices the repository does not make. Every number there is SIMULATION or ILLUSTRATIVE.

| Demo choice | Value in the demo | Repository status |
|---|---|---|
| Cost gate | A candidate may raise cost per document by at most 30 percent | None in the repository; an owner would set it |
| Minimum repeats | 3 per arm | Matches the 3 + 3 rule after the first pass |
| Retry rate definition | Retries divided by calls | Not defined in the repository |
| Failed document definition | A document with at least one call that ended in error (truncated or out of retries) | Not defined in the repository |
| Accuracy epsilon | 0 | A demo simplification |
| Seeds | Fixed baseline and candidate start seeds | Demo only; with other seeds a clean candidate can read as within noise |
| Target recall | Not modelled | It is a repository gate |
| Verdict words of the A/A check | PASS, FAIL, INCONCLUSIVE | INCONCLUSIVE is a demo word; the repository words for comparison are PASS, NOT_COMPARABLE, UNAVAILABLE |
| Models and routing prefixes | Invented models M1 to M6 and synthetic prefixes | The routing RULE mirrors the service; the names do not exist |

A demo PASS is not an approval, and a demo gate value is not a recommendation for production.

## 8. Quick decision table `[GUIDANCE]` over `[RULE]`

| Situation | Do this |
|---|---|
| A model name is new to the service | Run the routing rule on the name; read the unit test; probe effort; only then plan the arm |
| First pass shows no gain | Record a negative result; do not run the other repeats |
| First pass improves | Audit the raw outputs, list per-document flips, then run the 2 extra repeats of each |
| One gate fails | Next lever, or a written trade-off accepted by the owner; never a quiet ship |
| Two runs differ in concurrency, timeout or retries | Say NOT_COMPARABLE for latency; compare accuracy only if the other identity items match |
| A contract item is missing | Say UNAVAILABLE; fill the item or do not compare |
| An arm shows few primary fields | Block the arm; look for a failed primary before you judge the model |
| The eKYC arm's model is unverified | Force fresh containers; run the model check; count the arm only on MODEL_CONFIRMED |
| Verification fails after deploy | Rollback triggers apply; the user restores the pinned backup; the choice is the user's |
| A consumer-facing choice appears | Ask the user and record the decision |

## Key points

1. Gates are judged against the worst baseline run, and repeats are staged: 1 + 1 first, 3 + 3 only after an audited improvement.
2. Prove the served model before a number counts; a deployed config version is a permit, not evidence.
3. The code says UNAVAILABLE for a missing identity item and NOT_COMPARABLE for a different one, and missing wins.
4. The repository defines no cost gate, no stability gate and no retry-rate definition: write them in the plan.
5. Rollback is a config restore by the user through the release procedure, with a pinned backup and a dry run.

---

Back to [[Home]] | Related: [[5. Evaluating a Model Change]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix A: Templates]]
