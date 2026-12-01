# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need the whole lifecycle tomorrow. You need eight habits and one page of paper: open the ground truth first, pass every choice explicitly, get a baseline, keep a journal, write the stop rule before you start, reopen the image for every mismatch, check both service stores, and write down what each green check does not cover. The tools make it faster; the habits make it correct."

## Eight rules, no tooling

| # | Rule | Check that it was done | Case |
|---|---|---|---|
| 1 | Read the ground truth before you write the schema | The plan lists the columns, the constants, the sparse columns and the layout-exclusive fields | Case DB |
| 2 | Pass every choice explicitly: country, dataset, project, version, service repository | The command line is written in the plan | Case DC |
| 3 | Get one honest baseline before any lever | One run, with its set size and denominator | Case DH |
| 4 | One lever per iteration, one record per iteration, an allowed category for each | A journal with hypothesis, category and number | Case DO |
| 5 | Write the stop rule first: above 95 percent exact, or at least 4 records whose last three each gain under 2 points with three different approach categories | The rule is in the plan, with the set size next to it | Case DH |
| 6 | Reopen the source image for every mismatch before deciding which side is wrong | Each mismatch has a one-word verdict: model, ground truth, schema or scoring | Case DA, Case DN |
| 7 | Treat the service as a second place with a second store; push nothing without both, and run one real job | A real job result is attached | Case AJ |
| 8 | Write down what each green check does not cover | One line per check in the plan | Case C |

## The one page

Copy this into a text file or a Notion page. Fill it before the first run and update it at every record. The fields are series guidance, not a repository format.

```
Form / country:            <name> / <country>
Documents and set size:    <n> documents, <n> scored fields; denominator = <fields or documents>
Ground truth file:         <path>   read on <date>
Columns: file key / metadata / constants / sparse / layout-exclusive: <lists>
Explicit choices:          country=<x> family=<x> project=<x> version=<x> service repo=<x>
Baseline:                  <number>, run <id>, <date>
Stop rule:                 above 95 percent exact, or at least 4 records whose last three each gain under 2 points with three different approach categories
Journal (one line each):   v<N> | <category> | <hypothesis> | <exact %> | <delta> | <log shows the change? y/n>
Mismatch verdicts:         <field/doc>: model | ground truth | schema | scoring
Checks and what they do not cover: <check>: <not covered>
Service side:              profile pushed? feature config pushed? one real job? <y/n each>
Decision:                  stop / continue, by whom, why, date
```

## If you have the tools

The minimum version maps onto the workspace tools without changing the habits.

| Habit | Tool (verified to exist; see Appendix C) |
|---|---|
| Read the ground truth | The strict loader; the metadata-only audit in the workbench |
| Journal and stop rule | `record_iteration.py` (the code fills the delta and the decision) |
| Explicit choices | The scaffold's options and the runner's options |
| Frozen dataset | The dataset tool for child versions (it cannot create a root version) |

Case DP shows the cost of an unchecked pin: after a new frozen version, the profile, a README and some constants kept naming the old dataset for weeks. Case C shows the cost of an unread check: a regression case passed while scoring zero fields.

## What this approach is not

| It is not | Why |
|---|---|
| An approval | A smoke, one document or a local run is never DEV, UAT or production approval; approval is a separate decision with its own evidence |
| A statistical result | A five-document smoke is directional; with 12 marked documents one document is about 8 points |
| A replacement for the business unit | It does not say which fields the consumer needs; ask for that list at intake |
| A deployment procedure | The service side moves by pull request, and a database push is asked before it is done |
| A guarantee of a correct ground truth | It tells you to reopen the image; it cannot fix a wrong label, and a frozen ground truth is corrected only by a new version |
| A rule set the repository enforces | Series guidance (the eight habits) is not repository law; the stop rule, the loader contract and the allowed categories are |

## When this is overkill

- A throw-away proof of concept with a handful of documents that nobody will deploy or maintain does not need a release ledger, a registry entry, a project copy or an MLflow run per iteration. A flat folder, a ground truth whose mismatches you verify against the images, and one baseline run can be enough; an older note describes such a case where the first mismatches were all errors of a self-authored ground truth (Case DN; the note is from the retired repository and was not re-verified).
- A one-hour question ("does this model read this field at all?") needs one run and one sentence, not a journal.
- Skip the full lifecycle until one of three things is true: the form will be deployed, a business unit will report bugs on it, or a second person will continue the work. Then the minimum version above is the floor, and the lifecycle on page 3 is the next step.

## Upgrade path

| When | Add |
|---|---|
| The form goes to a service | Pages 3 and 5: both stores, the service pull request, the hardcoding audit |
| More than one person iterates | The journal tool and the stop rule in code (page 6) |
| A business unit reports bugs | A frozen dataset with child versions (page 4) and the bug-fix workflow |
| A second country | Page 7: the lane, the plugin, the config cache, the drift decision |
| A classification need | Page 7: labels per source and the endpoint check |

## Key takeaways

1. Eight habits and one page are enough to avoid the five onboarding surprises; tools make them cheaper, not different.
2. Write the stop rule and the set size before the first run, and use the journal for every change.
3. Reopen the image for every mismatch; write down the verdict.
4. Write down what each check does not cover; a check covers only what it names.
5. Use the minimum version for throw-away work and the lifecycle for anything deployed, reported on or shared.

---

Related: [[1. Why Onboarding Takes Longer Than Expected]] | [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix A: Templates]] | [[Appendix D: Onboarding Checklist]]

Navigation: Previous: [[9. Workshop: Paper Exercises]] | [[Home]] | Next: [[Appendix A: Templates]]
