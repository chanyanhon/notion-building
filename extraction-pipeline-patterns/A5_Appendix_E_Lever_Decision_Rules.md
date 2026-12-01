# Appendix E: Lever Decision Rules

Navigation: Previous: [[Appendix D: Post-Processing Rule Catalogue]] | [[Home]] | Next: [[Appendix F: Demo Repo Exercise]]

> AI reader note: use this page to answer "which lever next", "may I start the escalation loop", "when do I stop", "is this change allowed to ship" and "who decides this number". It separates three kinds of statement: rules written in the repository (the BU Bugfix agent file `.github/agents/bu-bugfix.agent.md`, the probe procedure `ocr_eval_mlflow/docs/field-diagnostic-probe.md`, the service code), guidance of this series (an interpretation, marked as such) and choices of the lever simulator demo (not repository thresholds). The wording of the gates and of the stop-and-ask list follows the agent file as read on 2026-11-27; the agent file wins if it differs. Entry and exit conditions in section 4 combine a repository rule with a short reading of it; where a condition is this series' reading, the table says so. A pass on one document, one run or a local probe is not approval for DEV, UAT or production, and the effect sizes of the simulator are invented (SIMULATION).

---

## 1. The one-paragraph version

Pull the cheapest lever that could own the symptom, one change at a time, and judge it on every document, not on the reported one. Run the free checks first, then a one-document smoke, then the full set. Run baseline and candidate once each; only an improvement that survives an audit earns the extra repeats (3 plus 3), and never automatically. If a field still fails after the second lane, a higher DPI and two hint attempts, run the escalation loop for at most 3 rounds. Stop when a gate fails, when the cause lies outside wording, or when the rounds are used; write the stop down and ask the owner. Stopping is an outcome.

## 2. Where each statement comes from

| Statement | Source | Status |
|---|---|---|
| Lever order: prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code | BU Bugfix agent, Phase 1 | Repository rule |
| Free checks first (logs, config diff), then a one-document smoke, then the full set | BU Bugfix agent, Phase 1 | Repository rule |
| Bundle tickets on the same form into one experiment; code changes never ride in a config PR | BU Bugfix agent, Phase 1 | Repository rule |
| Escalation loop trigger: the field still fails after Lane B, higher DPI and two hint attempts | BU Bugfix agent, Phase 1 | Repository rule |
| At most 3 rounds, user told at the start of each; diagnostic field never shipped | BU Bugfix agent, Phase 1 | Repository rule |
| At least 8 runs per arm; Fisher exact test; observer-effect flag when p is below 0.10 | Probe code and probe doc | Repository rule (tool default) |
| One batch of 8 first; replicate to 16 and 5 release documents x 8 runs only for an improved candidate | BU Bugfix agent, Phase 1 | Repository rule |
| A stuck run (no result after about three times the normal time, about 12 seconds per call) is killed | BU Bugfix agent, Phase 1 | Repository rule |
| Staged repeats: 1 + 1 first; 3 + 3 in total only after improvement and audit; never automatic | BU Bugfix agent, Phases 1 and 2 | Repository rule |
| The gate list against the worst baseline run | BU Bugfix agent, Phase 2; the same list is in `docs/guide/metrics-and-privacy.md` | Repository rule (eKYC gates in its bugfix profile) |
| Per-document check before any PASS; an accepted regression is a recorded decision | BU Bugfix agent, Phase 2 | Repository rule |
| The stop-and-ask list | BU Bugfix agent, last section | Repository rule |
| Baseline and candidate use the same dataset version; a draft is never gate evidence | BU Bugfix agent, Phase 2 | Repository rule |
| Convergence for onboarding a form: more than 95 percent exact accuracy, or 3 different approaches in a row each gaining less than 2 points | Project notes on form onboarding; not found in the agent file or the guide files read for this page, so not re-verified | Unverified here; applies to onboarding a form, not to BU tickets |
| "Cheapest" means cheapest to try and to undo with the least collateral | This series (Chapter 2) | Guidance |
| The entry and exit sentences in section 4 beyond the rules above | This series | Guidance |
| One cell of regression allowance, floors of 2 and 5 points, a 2-point first-pass gain, the noise band as minimum to maximum | The demo (`tools/ab.py`) | Demo choice, not a repository threshold |
| Business thresholds (an acceptable LOW rate, minutes per reviewed row) | Not in the repository | Owner's decision |

## 3. Decision flow

```mermaid
flowchart TD
  S["Symptom reported"] --> F["Free checks: logs, config diff, image shows the field, one-document smoke"]
  F --> OK{"Report matches the image and the form?"}
  OK -->|no| Q1["Stop: ask the reporter or the owner"]
  OK -->|yes| W["Worksheet: first stage where the value is wrong"]
  W --> B{"Which layer owns it?"}
  B -->|format| R["Lever 2: postprocess rule"]
  B -->|wrong place| H["Lever 1: hint"]
  B -->|crop or layout| C["Lever 3: crop, region, DPI"]
  B -->|sparse field, Lane A edits contagious| L["Lever 4: second lane"]
  B -->|merge, contract| K["Lever 6: code plus tests"]
  B -->|perception, model| M["Lever 5: model or effort, owner approval"]
  R --> T["Staged test: 1 + 1"]
  H --> T
  C --> T
  L --> T
  K --> T
  M --> T
  T --> G{"First pass improves, no obvious gate failure?"}
  G -->|no| N["Negative result, next lever"]
  G -->|yes| A["Audit, then 3 + 3 and per-document list"]
  A --> P{"All gates pass, every regression named or accepted?"}
  P -->|yes| V["Verdict PASS: not an approval"]
  P -->|no| N
  N --> E{"Lane B, higher DPI and two hints failed?"}
  E -->|yes| X["Escalation loop, at most 3 rounds"]
  E -->|no| B
  X --> Z["Candidate or stop and ask the owner"]
```

The second diagram shows the escalation loop and its stop rule.

```mermaid
flowchart TD
  T["Trigger met, user told"] --> V["1. View: control and diagnostic, 8 or more runs each"]
  V --> H["2. Adjust: one general hint change, file and hash"]
  H --> P["3. Predict without the field: one batch of 8"]
  P --> Q{"Clearly better than the same-session baseline?"}
  Q -->|no| D["Drop it, write the round down"]
  Q -->|yes| A["4. Audit, then 16 runs and 5 release documents x 8 runs"]
  A --> R{"Any release document worse?"}
  R -->|yes| D
  R -->|no| C["Candidate: normal plan, staged A/B, gates, BU pack"]
  D --> N{"Round 3 done, or cause outside wording?"}
  N -->|no| V
  N -->|yes| S["Stop: negative result, ask the owner"]
```

## 4. Entry and exit conditions per lever

"Entry" says when the lever is the right next step. "Exit: stop here" says when the change is accepted for the staged test. "Exit: next" says what to do when it does not work. Rows marked (series) are this series' reading of the repository rules.

| Lever | Entry condition | What to run | Exit: stop here | Exit: next lever |
|---|---|---|---|---|
| Free checks | Always first | Logs, a diff of the deployed config against git, is the image the right one, one document as a smoke test | The report does not match the image or the form has no such field: stop and ask | The report is real: worksheet, then a lever |
| 1. Hint or prompt | The model sees the field but reads another place, or lacks a defined null branch, or a step is missing (series) | One general-wording change, kept in a file with its hash; control run; judge on repeats in one session | The candidate improves the target on every document in the set and the A/A spread explains the rest | Whole-page prompt contagion or no gain: a crop hint, a rule, or a second lane. After two failed hint attempts: next |
| 2. Postprocess rule | The right output can be computed from the model's own output or from another field (format, width, separator, constant, exclusive layout, required default) | Write the entry, list every cell it changes on the whole set, check blank documents | Only the expected cells change; no blank-expected cell is filled | The characters themselves are wrong: a rule cannot fix them; go to a crop, DPI or second lane |
| 3. Crop, region, DPI | Empty reads cluster on one layout variant, a mark or stroke is resolution-bound, or the crop cuts what the hint refers to (series) | One edge, one margin or one DPI at a time; render the crop for every layout; cross-tabulate empty against wrong by layout | The reported document and every layout variant read; latency cost accepted | The model still cannot read it, or Lane A edits are contagious: second lane |
| 4. Second lane | One or a few sparse fields need a separate high-DPI reader and Lane A edits are ineffective or contagious (series) | `secondary_profile_id` and `secondary_override_fields` in both feature configs (same list), the second profile with its own hints and rules | Target fixed, other fields unchanged by construction, p95 within the gate | The failure persists after Lane B, higher DPI and two hints: escalation loop |
| 5. Model or effort | Perception is the cause and levers 1 to 4 were tried; owner approves | A full-set run against the baseline, the per-document list, the gates | Every gate passes and the per-document list is clean or accepted in writing | A gate fails: stop and ask the owner; the field stays LOW if that is the decision |
| 6. Code | The cause is the merge, the response shape, decoding or a new rule type; no JSON change can reach it | Reproduce first (a failing test on the base), design options with blast radius, tests, then a PR | Failing test now passes, the regression sample and the A/B pass | Shared pipeline code needed: stop and ask (owner decision) |
| Escalation loop | The field still fails after Lane B, higher DPI and two hint attempts | The diagnostic probe, at most 3 rounds | A candidate that wins the single pass and the audit and does not regress a release document | After 3 rounds or a cause outside wording: negative result, ask the owner |

## 5. Staged repeats

| Step | Rule |
|---|---|
| First pass | Run baseline once and candidate once (1 + 1), same session, interleaved, same dataset version |
| Read it | Target field (accuracy, recall, blank false positives, HIGH precision and coverage, per-document flips), then the whole form, then collateral, then latency |
| No improvement, or an obvious gate failure | Stop. Record a negative result and go to the next lever. Do not spend the remaining repeats |
| Improvement | Audit it: outputs are real (not empty or shifted), no document-specific wording, expected regressions written down |
| Extra repeats | Run the 2 extra repeats each for 3 + 3 in total. Never launch 3 + 3 automatically |
| After the extra repeats | Compare with the worst baseline run and with the spread of the baseline repeats (the A/A check) |
| Screening limit | With fewer than 3 repeats per side the spread is unknown, so a first pass can screen but never give PASS or FAIL (the demo enforces this; in the repository the first pass is a go or stop decision) |

## 6. Gates against the worst baseline run

Quoted from the agent file (`gates` in the eKYC bugfix profile). They guard against regression; they are engineering gates, not business thresholds.

| Gate | Limit |
|---|---|
| Target recall | Not lost |
| Blank false positives | Not higher |
| Accuracy and HIGH precision | Not lower |
| HIGH coverage | Drop at most 2 points |
| Overall delta | At least -0.2 points |
| Escaped HIGH-wrong | Not higher |
| Regressions | Within noise |
| p95 latency | At most +25 percent |
| Retries | At most 5 percent |
| Failed documents | None |
| BU pack | No promoted case worse on its confirmed fields |
| Per-document list | Every document whose target got worse is named, even when the aggregate improved |

A failed gate means the next lever, or an owner-accepted trade-off in writing. Inconclusive means measure more. An accepted regression is a recorded decision with its numbers, written into the PR description and the message to the reporter in calm, factual wording.

## 7. The escalation loop in rules

| Rule | Value |
|---|---|
| Trigger | Still failing after Lane B (second lane), higher DPI and two hint attempts |
| Applies to | The accuracy track and segmented profiles (a whole-page profile has no per-segment hints to inject into; Chapter 7) |
| Rounds | At most 3. The user is told at the start of each round |
| Runs | At least 8 per arm on the reported document; the probe refuses fewer unless `--allow-small-n` (wiring only, never quote) |
| One change per round | One hint or prompt change, general wording only, text in a file with its hash |
| First pass | The control arm only, one batch of 8 on the reported document, compared with the same-session baseline; a result that is not clearly better is dropped |
| Extras | Only for an improved candidate: audit, then 16 runs on the reported document and 5 release documents of the same form, 8 runs each, compared per document |
| Not effective | A pass on the reported document with a regressing release document |
| Stop | After 3 rounds, or when the cause is outside wording (merge, validator, a different model) |
| Outcome of a stop | A negative result; ask the user: keep as a known failure with LOW confidence, change the lever, or ask the owner about a model change |
| What a pass is | A hypothesis; a shipped change still needs the plan, the frozen-dataset A/B, the gates and the BU pack |
| Record each round | Hint hash, number of runs, exact rates, failure classes, regressing documents; no values from the raw file |

## 8. The stop-and-ask list

The conditions under which the agent stops and asks the user, from the agent file, in plain words:

| Stop and ask when | Why |
|---|---|
| Hashes differ from the manifest | The inputs are not the ones the plan names |
| A variant changes more than one thing | You will not know which change worked |
| A gate is unverified | You cannot call it a pass |
| The fix needs shared pipeline code | Wide blast radius: an owner decision |
| A result rests on one or two documents | One document is a hypothesis |
| The job is in no environment | There is nothing to reproduce against |
| A colleague's branch would be touched | Not yours to change |
| A consumer-facing decision is unrecorded | The choice (empty is null or a list, a type change, stored jobs) is the owner's |
| The checklist shows an approval step | The step needs a human |
| Anything would write to the database, a shared branch, an issue tracker or email | Needs confirmation |
| A newer dataset version exists than the one the plan names | Ask which one; arms must use one version |
| `dataset_version.py verify` fails | The dataset is not verified |
| Two arms would use different dataset versions | They are not comparable |
| A ground-truth change collides with another ticket's change on the same field | Needs an owner |

Two further stops from the same file: a reused worktree with modified tracked files, and a worktree or branch that another session owns. Never stash, restore, reset or clean work you did not create.

## 9. Stop rules at a glance

| Rule | Where |
|---|---|
| First pass shows no improvement or an obvious gate failure: stop | Staged repeats |
| 3 escalation rounds used: stop | Escalation loop |
| Cause outside wording: stop | Escalation loop |
| A gate fails: next lever or an owner-accepted trade-off | Gates |
| Inconclusive: measure more, do not ship | Gates |
| Bug does not reproduce on the current base and model: ship nothing, record it | Chapter 8 (Cases E, H, L) |
| Onboarding a form: more than 95 percent exact accuracy, or 3 different approaches in a row each under 2 points (not re-verified, see section 2) | Project notes on form onboarding |
| Report does not match the image, or the form has no such field | Free checks |

## 10. Who decides

| Decision | Owner |
|---|---|
| Accepting a regression or a trade-off | The workflow or form owner, in writing (a recorded decision) |
| Consumer-facing choices (empty value, type change, behaviour for stored jobs) | The user, recorded; if the user is unavailable, the safer default is recorded as a default and listed as an open item |
| Changing a model | The owner, after a full-set run |
| Changing a gate | A decision with an owner; an agent never changes a gate alone |
| A business threshold (acceptable LOW rate, cost of a wrong value) | The business owner; not in the repository |
| Push, PR, database write, deploy, Jira or email actions | Ask first; the user confirms |

## 11. Demo choices that must not be read as repository rules

| Demo choice | Repository fact |
|---|---|
| One regression cell is tolerated as "look at it"; two or more fail | The repository says every regression is named and an accepted one is a written decision; it sets no count |
| Floors of 2 points (rest of the form) and 5 points (one field, blank false positives) | The repository gates are those of section 6 |
| First pass continues on a gain of at least 2 points | The repository says: continue only if the first pass improves and survives the audit |
| Noise band is minimum to maximum of baseline repeats | The repository says to compare with the worst baseline run and with the spread of the baseline repeats |
| Effect sizes | **SIMULATION: effect sizes are invented** |

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix F: Demo Repo Exercise]]

The gates and staged repeats are defined in the companion presentation "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

Back to [[Home]]
