# 2. Core Idea: A Number Needs an Identity

Navigation: Previous: [[1. Why Our Numbers Cannot Be Trusted]] | [[Home]] | Next: [[3. The Data Layers]]

---

**Time:** 5 minutes.
**Say this:** "An accuracy figure is not a property of the model. It is a function of the data, the labels, the comparator, the configuration and the number of repeats. So every number we publish carries its identity. If two numbers differ in any part of the identity, we do not compare them, we score both arms on the same inputs."

## The idea

An accuracy figure is a function of many inputs, not a property of the model. Two numbers can only be compared when every input except the one you are testing is the same. So every number we publish carries its **identity**: the inputs that produced it.

## The identity of a number

| Part | Question it answers | How we record it |
|---|---|---|
| Dataset and version | Which documents? | Dataset folder name plus version, for example `<dataset>:<version>`. Never "latest". |
| Ground-truth hash | Which labels? | SHA-256 of the ground-truth file, stored as the run tag `ocr_eval.gt_sha256` |
| Scope | Which cells were scored? | For partial ground truth, the run tag `ocr_eval.gt_scope_sha256`: only BU-confirmed fields count |
| BU snapshot | Which BU cases? | Run tags `ocr_eval.bu_snapshot_id` and `ocr_eval.bu_snapshot_hash`, with `ocr_eval.dataset_kind` set to `bu_reported_cases` |
| Code and configuration | What was tested? | Commit, bundle hash, model, reasoning effort |
| Comparator | What counted as correct? | Which match rule decided (canonical in experiment scoring; see page 5 and Case HA) |
| Repeats and session | How many times, when? | Repeat count, run IDs, and a rule that arms run back to back in one session |
| Execution contract | Under what load and input? | Parallelism, timeout, retries, provider route, image detail (needed before any latency comparison; Case AU) |
| Metric definition | Measured how? | Metric name and denominator, defined once in a single place |

The tag names above are written by the run-tagging module of the experiment package (read from the environment of the run). The matrix runner's own `dataset_hash` covers the input files only; the ground-truth identity is the `gt_sha256` tag.

If any part is missing or differs between two runs, the comparison is **not comparable**. We say so, we do not interpret it.

## Four questions every number must answer

1. **Against what?** Dataset version and ground-truth hash.
2. **With what?** Code, configuration, model.
3. **How many times?** Repeats, and the spread between them.
4. **Measured how?** Metric, comparator and denominator.

## The identity line (guidance)

The series asks that every figure in a ticket comment, a report or a slide is followed by one line that can be pasted back into a search. A format that works (ILLUSTRATIVE values, the real hashes are 64 characters, we show eight):

```
dataset=<dataset>:v2.1  gt=3fa91c2e  scope=none  bundle=b81d07aa  model=<model>  effort=<level>
repeats=3+3  comparator=canonical  contract=concurrency1,timeout<value>,retries<value>
```

| Part of the line | Where it comes from |
|---|---|
| `dataset`, `gt` | The plan's pin and the run tag `ocr_eval.gt_sha256` |
| `scope` | `none` when the whole row counts; otherwise the first characters of `ocr_eval.gt_scope_sha256` |
| `bundle`, `model`, `effort` | The profile or bundle that the run used |
| `repeats` | Baseline repeats plus candidate repeats |
| `comparator` | The metric family you quote (for example `quality.canonical_micro`) |
| `contract` | The execution contract of the run (page 7) |

If you cannot fill a part of the line, write "unknown" in it. An unknown part is information: it tells the reader what the number cannot prove.

## Why the hash matters

A version name is a label that someone can reuse. A hash cannot be reused by accident. When a run reports a number, we look at the `gt_sha256` tag, not at the folder name.

A real example of the difference: a release copy of a ground-truth file lacked fields that a later frozen version had added. The folder name looked right. Correct output scored wrong until the plan pinned the newest frozen version with its hash (Case AP).

## What happens when identity differs

```mermaid
flowchart LR
  A[Baseline run: gt hash A] --> C{Same identity?}
  B[Candidate run: gt hash B] --> C
  C -->|yes| D[Compare with gates]
  C -->|no| E[Refuse: not comparable]
  E --> F[Score both arms on each version instead]
```

To see the effect of a ground-truth change, score **both arms on each version**. Never compare an old baseline against a new candidate on new data.

## A small, concrete example

In the demo repo ([[9. Live Demo: The Eval Trust Demo Repo]]) the same set of synthetic predictions scores about 0.77 on ground truth v1.0 and about 0.97 on v1.1 (SIMULATION; the exact values are in the demo's EXPECTED_OUTPUT.md). The pipeline did not change. One wrong title on every row of v1.0 cost about 20 points. Without the ground-truth hash on the run, nobody could tell.

The same pattern in the real work: a wrong title on every row of a form's ground truth made one field LOW on every document, because a rule had been written from that label (Case A). The score changed when the label changed, not when the model changed. The identity would have shown it: a different `gt_sha256`.

## Where the identity breaks in practice

| Situation | Part of the identity that is missing | What to do |
|---|---|---|
| "Accuracy is 91 percent" in a chat message | Everything | Ask for the identity line |
| A baseline from last month against a candidate from today | Session and often version | Rerun the baseline with the candidate |
| A harness run with larger images than production | Execution contract | Align the input first (Case AU) |
| A report quoting "correct" from two sources | Comparator | State which rule decided each number (Case HA) |
| A BU pass that scores the same on broken and fixed builds | Scope and skip list | Read how many fields were scored (page 3) |

## Key takeaways

1. An accuracy figure is a function of the data, the labels, the scope, the code, the comparator, the repeats and the execution contract, not a property of the model.
2. The ground-truth hash, not the folder name, is the identity of the labels.
3. If any part of the identity differs, the answer is "not comparable"; to see the effect of a data change, score both arms on each version.
4. A one-line identity next to every published figure is the cheapest control we have.
5. An unknown part of the identity is information: it names what the number cannot prove.

---

Related: [[3. The Data Layers]] | [[Appendix A: Templates]] | [[Appendix B: Glossary and FAQ]] | Package "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" (the same idea for what is deployed)

Navigation: Previous: [[1. Why Our Numbers Cannot Be Trusted]] | [[Home]] | Next: [[3. The Data Layers]]
