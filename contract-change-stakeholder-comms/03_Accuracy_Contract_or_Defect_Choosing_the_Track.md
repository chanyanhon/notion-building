# 3. Accuracy, Contract or Defect: Choosing the Track

Navigation: Previous: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[Home]] | Next: [[4. Design Options and Blast Radius]]

---

**Time:** 5 minutes.
**Say this:** "Before any design, name the track. Accuracy means the value is wrong against the document. Defect means deterministic code is wrong. Contract means the value is right and the shape or type is wrong for the consumer. The test is one question: compare the stored value with the original document first. If you cannot answer, ask; do not classify by guess."

## The three tracks

The case record allows exactly three tracks (`accuracy`, `contract`, `defect`). The bug-triage table in the bug-fix agent maps a symptom to a bucket and a track.

| Symptom (repository triage table) | Bucket | Where the fix lives | Track |
|---|---|---|---|
| Value wrong, config or postprocess can fix it | config, postprocess | Bundled profile, feature config | accuracy |
| Deterministic code is wrong | code | Service or pipeline code | defect (or accuracy when it changes extraction quality) |
| Value right, shape or type wrong for consumers | code (contract) | API boundary plus a feature-config switch | contract |
| Ground truth wrong, model limit, infrastructure | data_gt, model, infra | Not a code ship | none |

Track is set with `case.py update <TICKET> --root-cause <bucket> --track accuracy|contract|defect`; the checklist step is `p0_classify`.

## A decision tree (series analysis, not a repository rule)

```mermaid
flowchart TD
  A["Ticket: the field is wrong"] --> B{"Does the stored value equal the S3 original?"}
  B -->|no| C["Accuracy or defect: stop here"]
  B -->|yes| D{"What does the consumer say?"}
  D -->|"Needs another JSON type or structure"| E["Contract track"]
  D -->|"Expects another format convention"| F["Works as designed: ask BU to confirm the expectation"]
  D -->|"Value right, confidence LOW"| G["Known validator limit: not a contract issue"]
  D -->|"Passed before, fails now, same inputs"| H["Parity proof: not a contract issue"]
  D -->|"Unclear"| I["Ask the question first: waiting for BU"]
  E --> J["Write 2 or 3 design options with blast radius"]
```

Four rules sit behind the tree.
1. The S3 original is the golden source. BU may crop or edit the screenshot they attach. All analysis uses the original, recorded by file name, size and hash.
2. A different convention (spacing, era notation) is a requirement, not a contract defect. If BU confirms a new rule, the ticket becomes accuracy or contract by what changes.
3. "Not recognised" is not a track. Compare the stored value with the image (Case F).
4. When unsure which track, ask BU one specific question. Do not fill an expected value from pipeline output.

## Neighbouring scenarios that look like contract tickets

The workspace keeps a scenario library for ticket types. These are the ones that are often confused with a contract change.

| Scenario | What it is | Why it is not a contract change |
|---|---|---|
| Output actually correct | Trace and original show the returned value equals the form; complaint is a different expectation | Nothing to ship; calm wording "works as designed", never "BU is wrong" |
| Value correct but confidence LOW | The validator reads it differently | Relaxing the comparison raises the risk of a wrong value labelled HIGH |
| Waiting for BU clarification | Two behaviours, expected value unclear | One specific question in Jira; later steps stay open |
| Feature request or refactor | No job; new field, schema change, model change | Can still be contract when it changes shape or schema |
| Reopened ticket, check drift | Closed ticket reported again | Compare build, profile, configs and input |
| Pass in UAT, later failure with identical inputs | Parity question | Proof matrix, not a shape change |

If BU changes the expectation after "output actually correct", the ticket becomes contract or accuracy: open a new case or continue the same one with a recorded decision.

## What a contract case looks like in the record

For the contract scenario the case fields are `track=contract`, `root_cause=code` and `expected_value_status=bu_confirmed`. The status path is the standard full flow, with these differences.

| Step | Difference for contract |
|---|---|
| `p0_classify` | Write 2 or 3 design options with blast radius before coding; record them in `handoff.md` |
| `p1_decisions` | Ask and record every consumer-facing choice |
| `p2_baseline` and `p2_candidate` | Shape probe first, then the compare tool, then the A/B on the official release |
| `p3` | Two commits when both exist: code with tests (off by default), then the config that switches it on |
| `p5_confluence` | Done, not skipped: update the form's field-name page |
| `p7_uat_test` | Read the retest job through the API result, not the stored record |

A ticket with no job can still be contract. Then the trace and document steps are `n_a`, and the field-name page is updated whenever a field is added, removed or renamed or an output type changes.

## SIMULATION: three triage lines

| Ticket text (invented) | Stored value vs original | Track |
|---|---|---|
| "Name list field not recognised" | Equal; consumer needs one element per name | contract |
| "Date is wrong" | Differs from the original | accuracy |
| "Field should show the other spacing" | Equal; BU prefers another convention | works as designed until BU confirms the rule |

## Honest limits

The tree is guidance. The repository enforces only that the track is one of three values. Nothing checks that you compared the stored value with the original before choosing; the agent text asks for it, and the record can only show the evidence you attach.

## Key takeaways

1. Three tracks exist: accuracy, defect and contract; the contract test is "value right, shape or type wrong for the consumer".
2. Compare the stored value with the S3 original before choosing; "not recognised" can be a shape problem.
3. A convention difference, a LOW label and a parity failure are not contract changes.
4. A contract ticket changes the checklist: options first, decisions recorded, probe and compare, the field-name page, and a UAT read through the API.
5. When the track is unclear, ask one specific question instead of guessing.

---

Related: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[4. Design Options and Blast Radius]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]]

Navigation: Previous: [[2. Core Idea: Shape at the Boundary, Record the Decision, Say Only What Is Proven]] | [[Home]] | Next: [[4. Design Options and Blast Radius]]
