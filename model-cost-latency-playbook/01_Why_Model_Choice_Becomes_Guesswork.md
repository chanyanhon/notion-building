# 1. Why Model Choice Becomes Guesswork

Navigation: Home: [[Home]] | Next: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]]

---

**Time:** 3 minutes.
**Say this:** "Nobody here picks a model by throwing a dart. We pick it from a headline, a colleague's remark or a quick test on a few documents. Then one of four things goes wrong, and each one is quiet: the setting we think we changed was never applied, the new model never ran, a failure was swallowed, or the numbers were measured under different conditions. This series is about making those four things visible before we decide."

## The situation

The extraction service calls language models in six different jobs: reading the form, reading a focused crop, double-checking the first reading, double-checking the crop, drawing boxes on review images, and classifying the file. Each job can use a different model, a different effort setting and a different timeout. A model change is a configuration change, so it is cheap to make and easy to make without proof.

What a change moves is not one number. It moves accuracy, how stable the answers are from run to run, how long a document takes, and what the calls cost. A headline benchmark speaks to the first of these at best, and not for our forms.

Model labels in this series are classes (Model class A, B, D, J and so on). They follow the research notes of this package and are mapped to real names only in [[Appendix D: Model Role and Setting Catalogue]], "at the time of writing". Every recorded figure below is "on these forms, this data, at that time". None of it is a ranking.

## Five vignettes

### Vignette 1: the label says low, the run says default (Case AY)

A study compared ten candidate validator models. The plan said "effort low". The newest family of candidates was not listed in the service's table of reasoning families, so the service treated them as ordinary models: it sent no effort at all and the provider used its own default. The study labelled those runs "low". A small probe of the reasoning-token counts (a single probe, so indicative) showed the difference: about 67 tokens at the provider default against about 33 at low. The routing table was fixed in code and covered by a unit test. The lesson: an unknown model name does not fail; it silently takes the default path. Page 4 shows the routing rule.

### Vignette 2: the model that never ran (Case Q)

A candidate model for the eKYC service was deployed through the remote configuration, and an experiment arm was started. The service reads that configuration once per warm container. Containers that were already warm kept the old model for the whole arm. The arm-to-arm differences were the size of the repeat noise, which is what two runs of the same model look like. The fix was to force fresh containers and to confirm the served model in the logs before an arm counts. A repository script (`ekyc_model_check.py`) now gives a verdict from the log events: MODEL_CONFIRMED, MIXED, OTHER_MODEL or NO_EVENTS. A deployed configuration version is a permit; the log line is the licence plate.

### Vignette 3: fast on paper, slow in practice (Case CN)

In the validator study two candidates scored well on accuracy. In the recorded runs they also had many retries (39 and 85 retries in their runs) and took roughly 87 and 137 seconds per document with six documents in parallel on a shared proxy. Those timings are rough and say as much about the proxy that day as about the models. The point is that accuracy alone would have shortlisted both, and a retry count and a time per document removed them. The model that won also had no retries in the same setup.

### Vignette 4: the quiet fallback (Case CQ)

During an experiment with a different primary model, a proxy-side payload guard rejected large inputs. The primary extraction call failed, the service retried, and then the segment came back with empty fields and an error string rather than an exception. The other lane's fields carried the document, and the error count of the run showed nothing wrong. For one form a large share of the documents went this way, as recorded in a project note. The arm looked like "the model extracts fewer fields". The repair is a check, not a model change: count the fields the primary actually produced, and block the arm when the count is too low.

### Vignette 5: the default that fills blanks (Case CO)

A cheap candidate validator wrote a default into blank checkboxes. The frozen ground truth leaves those boxes blank, so every filled default was a disagreement and became a LOW confidence cell. On one such field, as recorded, the candidate scored about 30 percent against about 95 percent for another candidate. Its overall accuracy would not have shown this clearly. The lesson: look at blank-field behaviour on its own, because a model's habits can create work for reviewers.

## What the vignettes have in common

| Vignette | What looked true | What was true | What would have shown it |
|---|---|---|---|
| 1 (Case AY) | Effort was low | The provider default ran | Call event for the model and a reasoning-token probe |
| 2 (Case Q) | The new model was deployed | Warm containers served the old one | Model events in the logs for the arm's window |
| 3 (Case CN) | The candidate was accurate | It was also slow and retried a lot | Retries and time per document beside accuracy |
| 4 (Case CQ) | The run had no errors | The primary had failed and another lane covered | Primary field count per document |
| 5 (Case CO) | The candidate scored well overall | It created false LOW on blank boxes | Blank-field accuracy scored on its own |

In every row the number that misled was easy to read and the number that would have corrected it was one more column to record. That is the whole case for the scorecard on page 2.

## Where guesswork enters

| Axis | Typical guess | What goes wrong | Where this series answers |
|---|---|---|---|
| Accuracy | "It scores higher on a public test" | Different forms, handwriting, scans; no frozen reference | Page 5 |
| Stability | "We ran it once and it was fine" | Repeats of one setup differ cell by cell; a single run ranks noise | Pages 2 and 5 |
| Latency | "It felt fast" | Different concurrency, proxy load and timeouts; no execution contract | Page 7 |
| Cost | "It is the cheap one" | No cost per document is recorded; call counts per document were never written down | Page 6 |
| Setting | "We set effort low" | The setting reached the model or it did not; unknown names take the default path | Page 4 |
| Identity | "We deployed the new model" | The runtime may still serve the old one | Pages 4 and 5 |

## What is not in the repository

The honest list is part of the problem, and the series does not hide it.
- No cost per document, per form or per month is recorded anywhere. Prices per million tokens exist for ten candidates in one knowledge file and not for the other models. Page 6 builds an ILLUSTRATIVE estimate from call counts.
- No production latency percentiles are recorded. Latency numbers in the repository come from a local harness over a shared proxy.
- The screening and simulation scripts used in the validator study were scratch files outside the repository. The method is documented; it is not reproducible from committed code.
- The older notes still present earlier roles as current (a stale-document example, page 3) and one note says a model family is not routed as reasoning (it is now, and a unit test covers it). Code wins over notes.

## What this series does about it

It treats a model as a role-fit decision (page 2), shows the roles and where each is configured (page 3), shows the mechanics that decide what the model actually receives (page 4), and gives a ladder from cheap screening to gated arms to rollback (page 5). Pages 6 and 7 cover cost and latency honestly, including what is not measured. Page 8 tells the cases. The demo (page 9) lets you break each of the five vignettes on invented models labelled SIMULATION.

## Key takeaways

1. A model change is a configuration change: cheap to make, easy to make without evidence, and capable of moving four things at once (accuracy, stability, latency, cost).
2. Four failure patterns are silent: a setting not applied, a model that never ran, a failure that was swallowed, and numbers from different conditions.
3. Accuracy alone shortlists models that retries, wall time or blank-field habits then rule out.
4. The repository does not record cost per document or production latency; say so, and label any estimate ILLUSTRATIVE.
5. Every recorded result is "on these forms, this data, at that time", never a ranking.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[8. Case Studies: Model Changes That Paid Off, Failed or Surprised]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]]
