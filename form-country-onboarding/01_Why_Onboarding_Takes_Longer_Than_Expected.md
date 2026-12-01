# 1. Why Onboarding Takes Longer Than Expected

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]]

---

**Time:** 3 minutes.
**Say this:** "Adding a form looks like three jobs: write a schema, write a prompt, run the numbers. In practice the time goes to five surprises that all have the same cause: we assumed something about the ground truth, the layout, the code path or the other store, and we did not check it. This series gives an order of work that finds those assumptions early."

## What the plan looks like, and what happens

A new form or a new country is usually planned like this: get documents, get the expected values, write the schema, tune the prompt until the accuracy is good, deploy. The plan is short because every step looks like one action. Each step hides a check.

| Planned step | What it hides | Where this series covers it |
|---|---|---|
| "Write the schema" | The schema must come from the real ground truth columns, not from the field list in a spec | Page 4 |
| "Tune the prompt" | Most early gain comes from deterministic rules; some errors are not the model's | Pages 2 and 6 |
| "Run the numbers" | Every run reads defaults (country, dataset family, project) that may belong to the first form | Page 5 |
| "Stop when good" | "Good" needs a written rule, or the loop never ends | Page 6 |
| "Deploy" | The service has its own stores and a second script; the evaluation repository does not deploy | Page 3 |
| "Do the second country" | The same discipline, but a different lane, scoring plugin and set of automated checks | Page 7 |

## Five surprises

Each surprise is a real pattern from this workspace, told without values. Page 8 tells them in full.

| # | Surprise | Case | What it cost |
|---|---|---|---|
| 1 | After many iterations, the last mismatches were not all model errors. A review of the remaining mismatches of one form found mostly genuine misreads, a few suspected ground-truth problems, a systematic misread from one scan, and schema limits (one field for several dates) | Case DA | Effort spent on fields the model could not fix; a list sent to the data owner |
| 2 | Two layouts of one form had fields that exist in only one of them. An instruction in the prompt to leave the other layout's field empty changed nothing; a deterministic rule keyed on another field fixed it | Case AI | A wasted prompt iteration |
| 3 | Region boundaries calibrated on one layout produced EMPTY predictions on the other. The signal was "empty", not "wrong" | Case Z | A confusing score drop on part of the set |
| 4 | A profile parameter (a higher image resolution) showed 0.0 points of change. The path did not read it; the run log still showed the old value | Case DC | A false "converged" signal |
| 5 | A new form was pushed to the service with the profile script, and the first real job failed: the feature config lives in a second store with a second script | Case AJ | A failed job after "it works locally" |

## The common cause

| Surprise | The unchecked assumption | The early check |
|---|---|---|
| 1 | Every mismatch is a model error | Reopen the source image for each mismatch before deciding which side is wrong |
| 2 | A prompt instruction is followed | Compare mismatch counts before and after; if equal, the instruction was ignored |
| 3 | One calibration fits every layout | Look for empty values clustered on one layout variant |
| 4 | A parameter in the profile is used | Find the new value in the run log |
| 5 | The local run proves the deployed run | Check both service stores and run one real job |

The checks are cheap. The cost comes from finding them late: after ten iterations, after a deploy, or after a report was shown.

## Why this is a workspace problem, not a talent problem

- The pieces live in different places. The evaluation repository owns the form registry, the policy and the dataset skeleton; the service repository owns the deployed profile and feature config; the project folder owns local copies and notes. No single command creates all of them (page 3).
- Several defaults belong to the first project. The scaffold, the matrix runner and the config readers default the country to `jp`; the release validation and the sync check are written for one project (page 5).
- The tools stop at the skeleton. The scaffold script registers the form and creates empty folders; it does not write the bundle, the policy or the knowledge file (page 3).
- Notes age. Older notes use paths of a retired repository; the code and the current docs do not always agree with each other (page 6, stop-rule wording).

## What a lifecycle gives you

| Without an order of work | With it |
|---|---|
| Schema written from a spec, fixed later | Schema derived from the real ground truth first |
| Prompt tuned on whatever fails first | Deterministic levers first, one lever per iteration, journal per step |
| "Good enough" is an opinion | A written stop rule that the code computes |
| Second country starts from zero | A checklist of what is shared and what differs |
| Deploy discovered at the end | Service-side steps named and owned from the start |

## When this is too much

A throw-away proof of concept with a handful of documents does not need a release ledger, a registry entry and a project copy. A flat folder, a ground truth whose mismatches you verify against the images, and one baseline run can be enough. Use the full lifecycle when the form will be deployed, when a business unit will report bugs on it, or when a second person will continue the work. Page 10 gives the smallest version that still avoids the five surprises.

## Key takeaways

1. Onboarding is slow because each simple step hides a check, not because the steps are hard.
2. Five patterns repeat: not all mismatches are model errors, instructions can be ignored, calibration can be layout-specific, parameters can be dead, and the service has a second store.
3. The cheap early checks are: reopen the image, compare counts, look for empty values by layout, find the value in the log, run one real job.
4. Defaults and tool limits in this workspace favour the first project; a new form or country must pass its choices explicitly.
5. Use the full lifecycle for deployed forms and a minimal version for throw-away experiments.

---

Related: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[8. Case Studies: Onboarding Surprises]] | [[Appendix G: Common Mistakes]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]]
