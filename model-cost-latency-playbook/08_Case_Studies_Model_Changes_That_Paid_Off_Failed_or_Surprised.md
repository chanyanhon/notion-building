# 8. Case Studies: Model Changes That Paid Off, Failed or Surprised

Navigation: Previous: [[7. Latency, Concurrency and the Execution Contract]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[9. Live Demo: The Model Selection Demo Repo]]

---

**Time:** 10 minutes.
**Say this:** "Eleven cases told in full and eight short ones from model changes on these forms. Some paid off, some failed a gate, and several surprised us because the model that ran was not the model we thought, or the setting we thought we had set was not applied. Each case is told in the same way: what we saw, what it taught, and what we do now. Every result is 'on these forms, this data, at that time'. None of them is a ranking of models, and the model names stay out of the page; they are in Appendix D."

## How the cases are told

Letters are the ones used across the series. Letters CI and CN onward belong to this series; earlier letters are reused when the story is the same. No ticket numbers, document values or model names appear. Models are described by class. All figures are recorded results from small frozen sets (6 to 44 documents per form), so a few points are noise-sensitive. Latency values are harness only.

## Case AY: a new model family ran at default effort

**Situation.** A validator study screened ten model classes. The effort was meant to be low for all.

**What happened.** The newest model generation was not in the routing list of reasoning prefixes. The service routed it like a classic model: temperature sent, effort not sent, so the provider default effort applied. The results labelled "low" for that family were really "default". A small probe of reasoning tokens showed it: 67 at default, 33 at low, 46 at medium and 57 at high on a tiny prompt (one probe, not a statistic).

**Lesson.** An unknown model name falls to the default family silently. Verify that effort is applied, from a probe or a log, for each family before you compare.

**What we do now.** The prefix is in the list (verified in code) and a unit test pins that the new family routes as reasoning. After the fix, the same class at low effort scored as well as at medium (97.5 against 97.6 percent validator-only) and was faster, so the rule "use low if validator-only accuracy at low is at least 96 percent" was met.

## Case CN: screening ranks noise and retries as well as accuracy

**Situation.** Validator-only screening on the same 71 frozen documents (about 2,662 cells per repeat, 3 repeats; two expensive classes got 2).

**What happened.** Accuracy ranged from 88.1 to 97.5 percent. The number of cells that changed between repeats ranged from 17 to 303. The cheapest class changed 201 cells and was slow under load. A premium-priced class and a weak class had 39 and 85 retries and ran about 87 to 137 s per document in the 6-way parallel screening setup (rough, shared proxy).

**Lesson.** A few points of accuracy mean little next to run-to-run noise. Retries and time per document are part of the score.

**What we do now.** At least 3 repeats and a per-cell majority before comparing models; retries and latency in the scorecard. The screening script itself was scratch outside the repository; only the method is documented (page 5).

## Case CO: a cheap model fills in a blank box

**Situation.** Ground truth never fills a blank checkbox with a default: three such fields were blank in 44 of 44 documents.

**What happened.** One cheap class wrote a default into those boxes. On one field it scored about 30 percent where another class scored about 95 percent. Each wrong default created a false LOW.

**Lesson.** Blank-field behaviour is a separate property. A model can score well overall and still make the confidence step worse.

**What we do now.** Score blank fields on their own line in the scorecard and look at them before the headline accuracy.

## Case W: a validator upgrade lowered the LOW rate with the gates passed

**Situation.** The confidence step compares a strong primary with a validator; about 65 to 69 percent of LOW cells were "primary right, validator wrong". Format-only comparator fixes covered about 10 of 573 disagreeing pairs.

**What happened.** The best class from screening replaced the old validator at low effort. Full arms: baseline 1 run, candidate 3 runs, on three forms (2,611 cells per run), plus the pass over promoted bug cases.

| Metric | Baseline validator | Candidate (3 runs) |
|---|---|---|
| LOW rate | 9.73% | 3.45%, identical in all 3 |
| HIGH precision | 97.62% | 97.98 to 98.02% |
| Escaped HIGH-wrong (cells) | 56 | 50 to 51 |
| LOW, main right and validator wrong | 179 | 9 to 10 |
| Total latency mean / p95 | 20.3 s / 24.8 s | 16.8 to 17.8 s / 20.3 to 25.2 s |
| Failed documents, validator retries | 0, 0 | 0, 0 |

**Lesson.** When the weak reader is the validator, change the validator, not the comparator. All gates passed. The candidate's validator was also more accurate than the primary on those fields (97.2 against 95.0 percent), so remaining LOW cells are mostly real difficulty.

**Limit.** The baseline was one run; the candidate three. Gains in LOW cells do not prove fewer wrong HIGH values, which is why the escaped HIGH-wrong row is in the gate.

## Case CR: offline pairing predicted the real arm

**Situation.** A full arm costs many model calls. Pairing saved primary outputs with saved validator-only outputs recomputes HIGH and LOW for free.

**What happened.** The offline pairing predicted a LOW rate of 3.7 percent where the real full arm gave 3.45, and it reproduced two older real arms within noise.

**Lesson.** The ladder (page 5) works: screen cheaply, pair offline, then pay for a few full arms. The committed code is the four-cell pairing analysis in the workbench (both right, primary only, validator only, both wrong, with rescue rate, shared-error Jaccard and phi correlation); the simulation script was scratch.

**Limit.** Three agreeing numbers on three forms are not a law. Keep the real arm as the decider.

## Case CP: a newer reasoning-family class at default effort failed the gates

**Situation.** A PH model candidate was tested against the baseline classic model, three repeats for the baseline and one arm for the candidate.

**What happened.** Baseline normalised accuracy 80.20 percent (repeats 80.13 to 80.23, so a noise floor of about 0.1 point on 61 documents). The candidate at default effort scored 78.79 percent; against the worst baseline repeat the overall delta was -1.69 points and two categories fell by more than the -2 point limit. Not adopted. A probe showed default behaving like medium (107 reasoning tokens at default, 83 at low, 117 at medium; one probe). The deployed PH service tree read here had no `reasoningEffort` key in the config handler, so effort could not be set through the config until a code change.

**Lesson.** The default effort is a hidden parameter. If you cannot set it, you cannot test the cheap setting. A low-effort arm was still pending at the time of writing.

## Case Q: the arm never ran the new model

**Situation.** PH reads its model config per channel from a remote document, and only fetches when its cached copy is empty.

**What happened.** Each warm container kept its first load. A candidate arm served the old model for its whole window (6 config loads in 4 hours; the containers loaded before the deploy took all candidate traffic). Differences between arm and baseline equalled repeat noise.

**Lesson.** A deployed config version is a permit; the log is the licence plate. Prove the served model from the logs before an arm counts.

**What we do now.** Force cold starts, then run the read-only model check, which reads the model events in a window and returns MODEL_CONFIRMED, MIXED, OTHER_MODEL or NO_EVENTS (exit code 0 only for MODEL_CONFIRMED). The matrix runner requires an expected model and a stated verification method.

## Case CQ: an incident arm that looked like a model failure

**Situation.** A main-model experiment: the current other-family primary against two newer classes of that family (one also at a lower thinking setting), with the validator fixed.

**What happened.** A payload guard on the proxy answered 413 for a large input (about 5.2 MB); the proxy surfaced it as a 500, the retries failed twice, and the pipeline silently fell back to second-lane fields only. In one form 18 of 44 documents lost their main extraction, with an empty error list. Two arms were contaminated and wall times (28, 26, 96 and 69 minutes) were not model properties.

**Lesson.** A pipeline that degrades without an error makes a failed arm look like a bad model.

**What we do now.** Record the count of primary fields per document and require a minimum (the recorded check used at least 20) before trusting an arm.

## Case CS: concurrency six hung a profile

**Situation.** Validator-only runs on a profile with focused crops.

**What happened.** At document concurrency 6 one profile hung; 3 documents at concurrency 1 took 34 s. The owner set a rule: validator-only and matrix runs use 3 only.

**Lesson.** Concurrency is a safety cap and part of the execution contract (page 7), not a free speed-up. It is a harness rule, not a measured property of the service.

## Case CT: a model-id typo returned a quick, empty answer

**Situation.** Classification reads its model from a profile file.

**What happened.** A model id with its dots and hyphen missing made client creation fail inside an exception handler. The service returned the fallback class in about 0.3 s with an empty class name and no visible error.

**Lesson.** Fast and empty is a symptom. Validate model ids in a config test. The class-default string in the config module is still the typo form at the time of writing; the profile value wins.

## Case T: a role swap fixed accuracy and moved the format

**Situation.** The strong reasoning class became the primary on three forms and the cheaper other-family class became the validator.

**What happened.** Three baseline and three candidate runs on 63 documents: canonical accuracy up on all three forms, HIGH precision and coverage equal, escaped HIGH-wrong not higher, 0 failures. The owner accepted that the gains sit in LOW cells. Follow-up regressions were format-level: a full-width comma where the ground truth uses the ideographic one (the confidence step ignores punctuation, so it stayed HIGH), and "0日" for unused months (the share of cells with the unwanted wording differed greatly between three wordings on one repeated probe).

**Lesson.** A model swap shifts output conventions. Test list separators and zero-value wording. The fixes were a per-field `char_map` and wording judged on repeats; medium effort was no better and about 24 percent slower (Case CW).

## Smaller cases used on other pages

| Case | Story in brief | Lesson |
|---|---|---|
| CV | A third call on disagreeing cells halved LOW in an offline model but raised escaped HIGH-wrong | LOW and HIGH-wrong trade off; the gate decides; not adopted |
| CW | Reasoning effort medium gave no gain over low on the fix and was about 24 percent slower | Set effort by measured accuracy at low first |
| CY | An arm with p95 +32 percent was accepted by the owner because the target cells were fixed in every repeat | Record who accepted what |
| CI | A bbox model whose name routes to the reasoning family makes box drawing skip silently (a warning only), so review images vanish; a prefix update can switch off an unrelated role | After any routing change, re-check every role |
| B | A model switch fixed the reported document but failed the gate on the other release documents; nothing shipped (told in the earlier series) | Full set and the bug-report pass decide |
| AG | An aggregate gain hid one printed-layout regression; accepted in writing (told in the earlier series) | List every document whose target field got worse before PASS |
| AU | The older harness rendered images about 1.33 times larger than production | Harness input must equal production input |
| Y | A whole-document reasoning validator returned all-null values when its output was truncated | Count missing output; the current code raises on truncation (a project note still says unverified) |

## Case index

Every case letter used anywhere on pages 1 to 10 and the appendices (A1 to A8), with the story and the pages where it is told or used.

| Case | One-line story | Pages |
|---|---|---|
| AG | An aggregate gain hid one printed-layout regression | 5, 8, A1, A5, A7 |
| AU | The evaluation harness rendered images larger than production | 5, 7, 8, A7 |
| AY | A model outside the reasoning-prefix list ran at default effort | 1, 4, 5, 8, 9, 10, A1, A4, A5, A7 |
| B | A model switch fixed the reported document but failed the gate on the others | 2, 5, 8, A7 |
| CI | A bbox model in the reasoning family silently skips box drawing | 3, 4, 8, A4, A5, A7 |
| CN | Screening showed 17 to 303 self-inconsistent cells and retries; cheap models were unstable | 1, 2, 5, 6, 7, 8, 10, A1, A4, A5, A7 |
| CO | A cheap model filled blank boxes with defaults, creating false LOW | 1, 2, 5, 8, 9, 10, A1, A5, A7 |
| CP | A newer reasoning-family class at default effort lost 1.69 points and failed the gates; effort not settable | 4, 8, A1, A5, A7 |
| CQ | A proxy guard made primary extraction fail silently; the arm looked like a model failure | 1, 4, 5, 8, 9, 10, A1, A2, A4, A5, A7 |
| CR | Offline pairing predicted the LOW rate of the real arm within noise | 8, 9, 10, A5 |
| CS | Harness concurrency 6 hung a focused-crop profile; cap 3 | 7, 8, 9, A1, A5, A7 |
| CT | A model-id typo returned the fallback class in about 0.3 s | 3, 8, 10, A4, A7 |
| CV | A third read lowered LOW and raised escaped HIGH-wrong; not adopted | 5, 6, 8, A1, A5, A7 |
| CW | Effort medium was no better than low and about 24 percent slower | 6, 8, A5, A7 |
| CY | An owner accepted p95 +32 percent for fixed target cells | 7, 8, A5, A7 |
| Q | An arm never ran the new model because warm containers kept the old config | 1, 3, 4, 5, 7, 8, 9, 10, A1, A2, A4, A7 |
| T | A role swap raised accuracy and moved list-separator and zero-day wording | 3, 8, A4, A5, A7 |
| W | A validator upgrade lowered the LOW rate with the gates passed | 2, 5, 8, 9, 10 |
| Y | A truncated reasoning validator returned all-null values | 4, 7, 8, 9, A4, A7 |

## Key takeaways

1. The model that runs is not always the model you named: unknown family, cached config and a silent fallback each produced a misleading arm.
2. Screening ranks noise and retries as well as accuracy; use 3 repeats and read blank-field behaviour on its own.
3. When the validator is the weak reader, change the validator; the full arm, with gates, decides.
4. A model swap shifts formats; test separators and wording, and judge wording on repeats.
5. Every result here is on these forms, this data, at that time; none is a ranking.

---

Related: [[3. The Model Roles in the Pipeline]] | [[5. Evaluating a Model Change]] | [[6. Cost and Call Counts]] | [[7. Latency, Concurrency and the Execution Contract]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. Latency, Concurrency and the Execution Contract]] | [[Model, Cost and Latency Playbook: Choosing and Changing Models Without Guessing]] | Next: [[9. Live Demo: The Model Selection Demo Repo]]
