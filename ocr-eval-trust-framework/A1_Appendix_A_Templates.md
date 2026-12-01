# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a developer asks to write a plan, a verdict, a run record, an A/A record or a ground-truth change. Fill every field. Use placeholders or synthetic values only; never put document values, job ids, real ticket ids or hashes of real data into a template that leaves the workspace. Every number in a template is ILLUSTRATIVE.

---

## How to use this page

| Template | When | Pages that explain it |
|---|---|---|
| 1. Run identity block | Next to every number you publish | [[2. Core Idea: A Number Needs an Identity]] |
| 2. Experiment plan | Before the first run of a candidate | [[6. The Experiment Protocol]] |
| 3. Ground-truth change record | Before a ledger change is written | [[4. Ground Truth Governance]] |
| 4. Gate verdict | After stage 2 | [[6. The Experiment Protocol]], [[Appendix E: Gate and Decision Rules]] |
| 5. Per-document regression table | Before any PASS | [[7. Comparators, Scorers and the Noise Rules]] |
| 6. A/A record | When the candidate is a wording edit or the noise level is in doubt | [[7. Comparators, Scorers and the Noise Rules]] |
| 7. Execution-contract record | Whenever latency or retries are quoted | [[7. Comparators, Scorers and the Noise Rules]] |
| 8. BU case promotion checklist | Before and after a promotion | [[3. The Data Layers]] |
| 9. Scope-file note | When a case confirms only some fields | [[3. The Data Layers]] |
| 10. Ground-truth version decision | When a label looks wrong | [[4. Ground Truth Governance]] |

## 1. Run identity block

Put this next to every number you publish. The short form (the identity line) is on page 2.

```json
{
  "dataset": "<dataset folder name>",
  "dataset_version": "<version>",
  "gt_sha256": "<64 hex characters>",
  "gt_scope_sha256": "<hash, only for partial BU ground truth, otherwise null>",
  "code_commit": "<git commit of the service or pipeline>",
  "config_hash": "<hash of the bundle or profile>",
  "evaluation_policy": "<policy file name and hash; the policy decides what a match is>",
  "comparator": "experiment scorer (canonical decides) | deployed service (exact, canonical, normalised = HIGH)",
  "model": "<model and reasoning effort>",
  "role": "baseline | candidate",
  "repeat": 1,
  "session": "<date and label; baseline and candidate share it>",
  "document_set": "<n documents, hash of the sorted file names>",
  "execution_contract": "see template 7",
  "metric_definitions": "see Appendix D"
}
```

Run tags the tools write for you: `ocr_eval.gt_sha256`, `ocr_eval.gt_scope_sha256`, `ocr_eval.dataset_kind`, `ocr_eval.bu_snapshot_id`, `ocr_eval.bu_snapshot_hash`, `ocr_eval.ticket`, `ocr_eval.role`. The matrix `dataset_hash` covers the inputs only. The ground-truth identity is `gt_sha256`.

## 2. Experiment plan

```
Ticket: <ID>              Track: accuracy | contract | defect
Goal: <one sentence, one target field>
Dataset pin: <dataset>:<version>    gt_sha256: <hash>
Newer frozen version exists? yes | no   If yes: the owner chose <this one | the newer one> (decision key dataset_version)
Coverage: documents run <n> of <N>; ground-truth rows with a target value <k>
          What this proves: <...>   What it cannot prove: <...>
Skip list: target or confirmed fields in the policy skip list: none | <names, owner asked>
BU pack: promoted cases for this form <list of IDs>; rerun automatically: yes | no (why)
Variants: baseline = <exact config>; candidate = <ONE change>
Repeats: stage 1 = 1 + 1 (same session, interleaved); stage 2 = 3 + 3 only after an improvement and a passed audit
Contract: document concurrency 1 | other (load evidence, say why); provider route <route>
Gates: <list from Appendix E, plus any form-specific gate>
Reuse check: earlier arms found in the tracking store: <run ids | none>; rerun needed because <...>
Decisions needed from the owner: <list>
Approver: <name>    Approved on: <date>
```

## 3. Ground-truth change record

The fields of one change, using synthetic demo values (the ticket `TKT-2` is synthetic).

```json
{
  "change_id": "TKT-2-1",
  "ticket": "TKT-2",
  "trigger": "gt_error",
  "decision": { "case": "TKT-2", "key": "title_typo", "by": "user" },
  "field": "docTitle",
  "op": "replace_exact",
  "from_value": "INVOCE",
  "to_value": "INVOICE",
  "expect_changed": 60,
  "confirmation": { "kind": "owner_rule", "ref": "owner rule" },
  "reason": "typo on every row"
}
```

What each operation needs (from the ledger model; the production tool is `dataset_version.py add-change`):

| `op` | Needs | Never carries | Example use |
|---|---|---|---|
| `set_if_blank` | `value` | `from_value`, `to_value` | Fill a public constant field that is blank |
| `replace_exact` | `from_value`, `to_value` | `value` | Correct a typo that sits on many rows |
| `drop_column` | the field name only | any value | The field is no longer extracted |
| `add_column` | `label` (the display name) | any value | A new field; the column starts blank |
| `fill_from_file` | `source` (a bare file name) and its recorded hash | any value | Fill a few cells from a git-ignored source file |
| `replace_from_file` | `source` and its recorded hash | any value | Overwrite cells from a git-ignored source file |
| `keep_documents` | field `FileName` and `value` (a file-name pattern) | `from_value`, `to_value` | Keep only the documents of one layout |

Rules:
- `trigger` is one of `bu_rule`, `gt_error`, `schema_change`, `policy_change`. `confirmation.kind` is one of `bu`, `owner_rule`, `pipeline_probe`.
- A value may be written to the ledger only for a field on the public allow-list (`set_if_blank`, `replace_exact`). Customer-data columns use `add_column` plus `fill_from_file`: the values stay in a git-ignored source file and the ledger records its name, hash and cell count.
- `expect_changed` must equal the real count. A mismatch stops the build.
- A field in the form's policy skip list is refused by `add-change`, except for the schema operations `drop_column`, `add_column` and `keep_documents`.
- The decision (`by: user`) must already exist in the ticket's case record.
- A version with any `pipeline_probe` confirmation cannot be frozen. Only `bu` and `owner_rule` confirmations can.

## 4. Gate verdict

```
Ticket: <ID>     Dataset: <dataset>:<version>     gt_sha256: <hash>
Runs: baseline <ids>; candidate <ids>; same session: yes | no
Identity check: same ground truth, same documents, same policy, same contract: yes | no
Comparator used for HIGH/LOW labels: <experiment scorer | service>
Noise floor: baseline repeats differ on up to <n> of <N> cells (template 6 if an A/A was run)

| Gate | Worst baseline | Tolerance | Candidate repeat 1 / 2 / 3 | Verdict |
|---|---|---|---|---|
| ... | ... | ... | ... | PASS / FAIL |

Documents worse (target field): see template 5
BU pack: promoted cases worse: <none | IDs>; confirmed fields scored: <n> of <n>
Accepted trade-offs: <each one a recorded decision, with the decider and the date>
Verdict: PASS | FAIL | INCONCLUSIVE | NOT COMPARABLE        Next step: <...>
Statement: local evidence, not production approval
```

## 5. Per-document regression table

Print this before any PASS, even when the aggregate improved. One row per document whose target field got worse.

```
| Document (id or hash) | Baseline correct | Candidate correct | Failure class | Expected? | Decision |
|---|---|---|---|---|---|
| <doc 1> | 3 of 3 | 0 of 3 | substituted | no | owner: next lever |
| <doc 2> | 3 of 3 | 1 of 3 | whitespace only | yes (written in the plan) | owner: accepted, date <...> |
```

- Failure classes: whitespace only, dropped, substituted, extra, empty.
- A document that goes from right in every baseline repeat to wrong in every candidate repeat is a consistent regression. A majority-only flip goes to the watch list: reported, not gated.
- A row with "no" under Expected and no decision means the verdict is not PASS.
- No document values in this table. Ids, counts and classes only.

## 6. A/A record

Use it when the candidate is a wording edit, or when you doubt the noise level.

```
Form: <form>     Field set: <target field and collateral fields>
Dataset pin: <dataset>:<version>     Same session as the baseline: yes | no
Arm A  (baseline repeats): metric = <v1>, <v2>, <v3>    spread = <max - min>
Arm A' (control repeats):  metric = <v1>, <v2>, <v3>    spread = <max - min>
   Control change: <an edit that should change nothing, for example a reworded unrelated row>
Metrics read: escaped HIGH-wrong (cells) | HIGH coverage | accuracy | cells flipped between repeats
Noise band: <lowest to highest value seen in A and A'>
Candidate result inside the band?  yes -> INCONCLUSIVE, measure more | no -> a real effect
Cell consistency (optional): run_variance.py on the repeats
Conclusion: <one sentence>
```

An ILLUSTRATIVE entry: baseline 12, 13, 13 against control 14, 14, 17. A candidate at 14 sits inside the band, so a gate failure at 14 is noise.

## 7. Execution-contract record

Two runs are comparable on latency and retries only when every line is equal.

```
Parallelism (lanes in parallel): <yes | no>
Document concurrency: <1 = baseline | n = load evidence>
Request timeout (s) / maximum retries: <t> / <r>
Provider route: <route name, not a host name>
Image detail and rendering size: <value; same as the deployed service? yes | no>
Temperature: <value>     Reasoning effort: <value>
Effective model value seen in the run log: <value>   (not the intended value)
Environment: local | dev | uat
Contract hash recorded by the tool: <hash | "not recorded">
Comparable with run <id>?  yes | no | cannot tell (UNAVAILABLE)
```

The workbench compares six checks (form, dataset release, evaluation hash, document set hash, field policy hash, execution contract hash) and answers `PASS`, `NOT_COMPARABLE` (all present, at least one differs) or `UNAVAILABLE` (at least one missing). A missing check is never treated as equal.

## 8. BU case promotion checklist

- [ ] The expected value is BU-confirmed, or derived by a recorded owner rule (and every report says it is derived).
- [ ] Only the confirmed fields are listed (`--fields`), unless the whole row was verified.
- [ ] The document is the original from storage, not a copy BU edited.
- [ ] The confirmed field is not in the form's evaluation skip list (the tool refuses it when `--fields` is given).
- [ ] If the same document belongs to another ticket, each ticket confirms its own, different fields. A further document of one ticket uses `--additional-document`.
- [ ] After promotion, a run on the BU pack scored exactly as many fields as were confirmed (`evaluation.fields_evaluated`).
- [ ] On the broken build the case fails; on the fix it passes.
- [ ] A snapshot was frozen once for the batch. An unchanged case set writes no new snapshot.
- [ ] Tuned-on cases are reported separately (with and without).

## 9. Scope-file note

Write this in the case or review note whenever a pack mixes fully and partly confirmed cases.

```
Snapshot id: <id>     set_hash: <hash>     Cases: <n>   Tickets: <n>   Documents: <n>
Scope file: ground_truth_scope.json, schema ocr-gt-scope/v1; gt_scope_sha256 <hash>
Documents with a scope: <n>      Confirmed fields in total: <n>
Shared documents (one document, several tickets): <n>; each ticket confirms its own fields; no field confirmed twice
Fields scored by the BU pass: <n>   (must equal the confirmed fields; none may be in the skip list)
Cases promoted before a schema change: the header is the union by field key; empty cells are not a claim
```

Shape of the scope file (synthetic names): `{"schema": "ocr-gt-scope/v1", "documents": {"doc_a": ["fieldOne"], "doc_b": ["fieldOne", "fieldTwo"]}}`. The tool writes it next to the merged ground truth when a snapshot is materialised; it is not edited by hand.

## 10. Ground-truth version decision

```
Is the problem one document of one ticket?   -> promote to the BU pack
Is it wrong or stale on many documents?      -> new ground-truth version
Does a deployed rule force the same field?   -> fix both under the same ticket
Is the confirmation bu or owner_rule?        -> may freeze
Is it a pipeline probe only?                 -> stays draft
Is the field in the policy skip list?        -> ask the owner before changing the skip list; the ledger refuses the change
Is a newer frozen version available?         -> show it to the owner; record the dataset_version decision
```

---

Related: [[2. Core Idea: A Number Needs an Identity]] | [[4. Ground Truth Governance]] | [[6. The Experiment Protocol]] | [[7. Comparators, Scorers and the Noise Rules]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Gate and Decision Rules]]

Back to [[Home]]
