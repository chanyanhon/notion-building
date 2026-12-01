# 8. Case Studies: Onboarding Surprises

Navigation: Previous: [[7. A Second Country and Classification: What Changes]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]

---

**Time:** 10 minutes.
**Say this:** "Each case is a surprise that cost an iteration or a deploy, told without values. Look for the unchecked assumption in each one, and for the cheap early check that would have found it. The cases come from local knowledge notes and the repository documents; where a story comes only from an older note, the case says so."

## How to read the cases

Each case has the same parts: what happened, what it cost, the cause, the lever or rule, and where the series uses it. Letters are anonymised; no ticket, job or document value appears. Numbers are rounded and come from a local note at the time of writing unless a case says otherwise. Cases are grouped by the lifecycle step where the surprise showed up.

| Group | Cases |
|---|---|
| Ground truth and review (steps 0 and 1) | DA, DN |
| Layout and regions (step 6) | Z |
| Iteration and stop (steps 6 and 7) | DC, DO |
| Graduation (step 8) | DE |
| Pins and the service side (steps 10 and 11) | DP |
| A second country and classification | DQ, Q, DR |

## Ground truth and review

### Case DA: the last mismatches were not all the model's

- **What happened.** After many iterations, a review of one form's remaining mismatches found mostly genuine misreads, a few suspected ground-truth problems, one systematic misread from a single scan, and schema limits (one field holding several dates).
- **Cost.** Effort spent on points the model could not fix; the suspected ground-truth items went to the data owner.
- **Cause.** The assumption that every mismatch is a model error.
- **Lever or rule.** Reopen the source image for each mismatch; send suspected ground-truth problems to the owner; a frozen ground truth is corrected only by a new version.
- **Used on.** Pages 1, 2, 4, 6, 10.

### Case DN: a self-authored ground truth was the error

- **What happened.** One form's ground truth had been written by a reviewer from the documents themselves. The first baseline looked high, and the few mismatches were all errors in that authored ground truth, found by reopening the source image. After the fixes the small set scored fully.
- **Cost.** Small, because the images were reopened before any lever was pulled.
- **Cause.** A pseudo-ground-truth is a model of the document, not an independent expectation.
- **Lever or rule.** Reopen the image for every mismatch before deciding which side to fix; say in the plan whether the ground truth is independent.
- **Source note.** From an older note of the retired repository; not re-verified in the current workspace.
- **Used on.** Pages 8, 10.

## Layout and regions

### Case Z: a region calibrated on one layout failed on the other

- **What happened.** A form with an old and a new layout had a table region whose edge was calibrated on one layout. On the other, predictions came back empty, not wrong.
- **Cost.** A score drop on part of the set that looked like a model problem.
- **Cause.** One boundary does not fit every layout variant.
- **Lever or rule.** Look for empty values clustered on one layout; widen the overlap of the band generously instead of assuming one box fits all. Check the empty-versus-wrong pattern against the layout suffix of each document.
- **Used on.** Pages 1, 2, 6.

## Iteration and stop

### Case DC: 0.0 points from a parameter nobody read

- **What happened.** A higher image resolution was put in the profile. The result moved by 0.0 points. The whole-document path did not read the value, and the run log still showed the old one.
- **Cost.** An iteration, and a false "converged" signal.
- **Cause.** A parameter present in the profile is not necessarily used by the active path.
- **Lever or rule.** For every changed parameter, find the new value in the run log. If it is absent, the record is void, whatever the code's stop rule says: the code counts a 0.0 as a low gain.
- **Used on.** Pages 1, 5, 6, 10.

### Case DO: a revert and a rebound against the previous record

- **What happened.** A model swap lowered one form by about five points and was reverted. The next iteration (a segmented layout) rose by about seven points against the reverted record, and about one and a half against the best kept run. The form's note says the three-small-gains rule was met at the tenth iteration, below the 95 percent target (Case DH).
- **Cost.** An argument about whether to stop.
- **Cause.** The code compares each record with the previous record, so after a revert the next delta is measured against the reverted run. The note's rows also name levers, not categories, and the journal file is not in the workspace.
- **Lever or rule.** The note and the code reading differ; write the revert in the journal, say which basis you use, and treat a stop that depends on the reading as a human decision with a written reason (page 6).
- **Used on.** Pages 6, 10.

## Graduation

### Case DE: the second lane needed more than the mirror sync

- **What happened.** Adding a focus-crop lane to one form needed a bundle copy, the bundle's hash in the policy, a registration in the source-freeze file, raised bundle counts in several tests and a new hash in the project registry.
- **Cost.** A chain of red checks, each pointing at one forgotten touch point.
- **Cause.** The mirror sync copies service files; it does not know the other places that count or hash bundles.
- **Lever or rule.** Write the maintenance checklist before you graduate; run all test suites after the config edit.
- **Contrast.** In Case DT, a full-page hybrid design was tested against the two-lane design and rejected (about 0.35 points lower on the common fields and about twice the latency); the narrow focus lane was adopted as a candidate.
- **Used on.** Pages 3, 6, 8.

## Pins and the service side

### Case DP: the pin that named the old dataset for weeks

- **What happened.** After a new frozen dataset version replaced the older one, the bug-fix profile, a README, a guide reference and some constants all still named the older version for weeks.
- **Cost.** Runs and statements on a set that was no longer the active one.
- **Cause.** The newest version was remembered or copied by name instead of asked from the parent chain.
- **Lever or rule.** Ask the chain (the listing command), update the active version in the profile, search for the old name, never fix a document by name alone; a pinned older version needs a recorded reason.
- **Used on.** Pages 7, 8, 10.

## A second country and classification

### Case DQ: a frozen PH set and gates that had to be re-based

- **What happened.** A frozen 61-document set replaced a BU-only set as the evaluation set. With 3 to 5 documents per category, one document moves a category by 20 to 33 points.
- **Cost.** Per-category gates would have blocked on noise.
- **Cause.** A gate designed for large strata applied to tiny ones.
- **Lever or rule.** Per-category results are named in the verdict but do not block; the hard gates use the mean and the worst repeat over repeats; the gates are a proposal until a human tunes them.
- **Used on.** Pages 7, 8.

### Case Q: the arm that never ran the new model

- **What happened.** A model-comparison arm was run after a configuration change that had been deployed. The service reads its configuration once per warm container, so the arm served the old model.
- **Cost.** A void arm and the time of the repeats.
- **Cause.** A deployed version was taken as proof of the served model.
- **Lever or rule.** Force cold starts, verify the model from provider events, and label an unverified arm `asserted` in the runner.
- **Used on.** Pages 7, 8.

### Case DR: a wrong client generation is not a wrong class

- **What happened.** The classification endpoint client has two generations of the result endpoint, set per environment. On an environment that lacks the newer one, a unified-style request gets an extraction answer without a class.
- **Cost.** None as an incident: the client reports `generation_mismatch` instead of a miss. This is a design case, not a failure.
- **Cause.** The deployment of the newer endpoint is per environment.
- **Lever or rule.** Read the environment table before you trust a pass or fail; keep confusion metrics apart from field accuracy.
- **Used on.** Pages 7, 8.

## Case index

Every letter used on pages 1 to 10, with the pages where it appears. Page 8 is listed for every letter because this index sits on it. The appendices cite some of the same letters and are not counted here.

| Letter | One-line story | Pages |
|---|---|---|
| DA | The last mismatches of one form were not all the model's: misreads, suspected ground-truth issues, a systematic misread, schema limits | 1, 2, 4, 6, 8, 10 |
| DB | The ground truth carried a constant document-type value on every row; it was pinned in postprocessing, not prompted | 2, 4, 6, 8, 9, 10 |
| DC | A resolution value in the profile showed 0.0 points because the path never read it | 1, 5, 6, 8, 9, 10 |
| DD | Two forms were renamed to match the deployed document type; keys in several stores moved; clean cutover | 3, 5, 8 |
| DE | A second lane needed bundle copy, hash, source-freeze registration, test counts and a registry hash | 3, 8 |
| DF | A field was split in two across many places; a wholesale profile copy dropped a production-only setting | 4, 5, 8 |
| DG | A name-spacing convention of the ground truth was handled by an evaluator rule, not postprocessing | 4, 6, 8 |
| DH | Ten iterations took one form from about 65 to about 92.5 percent; the note records the streak rule as met below target | 2, 6, 8, 10 |
| DN | A self-authored ground truth: the mismatches were its own errors (older note) | 8, 10 |
| DO | A model swap lowered a form and was reverted; the next delta was against the reverted record | 6, 8, 9, 10 |
| DP | After a new frozen version, pins and constants named the older set for weeks | 7, 8, 10 |
| DQ | A frozen PH set replaced a BU-only set; gates re-based for tiny categories | 7, 8, 9 |
| DR | A wrong classification client generation reports generation_mismatch, not a wrong class | 7, 8 |
| DT | A full-page hybrid design was rejected for the two-lane design: slightly lower common accuracy, about twice the latency | 6, 8 |
| AI | "Leave the other layout empty" had no effect; the layout was computed from another field | 1, 2, 6, 8, 9 |
| Z | A region boundary tuned on one layout failed on another | 1, 2, 6, 8, 9 |
| AJ | A new form pushed with the profile script only; the first job failed on a missing feature config | 1, 3, 8, 9, 10 |
| X | Full-width versus half-width characters fixed by a deterministic rule, not wording | 2, 6, 8 |
| C | A regression case scored zero fields because the policy skipped them | 4, 8, 10 |
| AU | The harness rendered images larger than production did | 5, 8 |
| Q | A configuration read once per warm container; the arm never ran the new model | 7, 8, 9 |

## What the cases have in common

| Surprise | Unchecked assumption | Cheap early check |
|---|---|---|
| DA, DN | Every mismatch is a model error | Reopen the image |
| Z | One calibration fits all layouts | Empty values by layout |
| DC | A profile value is used | Find it in the run log |
| DO | The delta is against the best run | Read the code and write the basis |
| DE | The sync copies everything | A written touch-point list |
| DP | The newest version is the one I remember | Ask the chain, search the old name |
| DQ | Gates scale to tiny strata | Count documents per stratum |
| Q | A deployed config is the served config | Cold start and verify |
| DR | A failed check means a wrong answer | Read the environment table |

## Key takeaways

1. Most onboarding surprises are one unchecked assumption: that the mismatch is the model's, the layout is uniform, the parameter is used, the pin is current, the config is the served one.
2. The cheap checks are a few minutes each: reopen the image, look at empties by layout, find the value in the log, ask the chain, verify the served model.
3. The stop rule has a caveat (the delta is against the previous record); a stop that depends on the reading needs a written reason.
4. Graduating, renaming and splitting touch many stores; list the touch points before you start.
5. Small strata and small sets make gates and percentages coarse; say the set size next to every number.

---

Related: [[1. Why Onboarding Takes Longer Than Expected]] | [[6. Iteration, Journals and the Stop Rule]] | [[9. Workshop: Paper Exercises]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[7. A Second Country and Classification: What Changes]] | [[Home]] | Next: [[9. Workshop: Paper Exercises]]
