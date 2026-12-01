# 3. The Data Layers

Navigation: Previous: [[2. Core Idea: A Number Needs an Identity]] | [[Home]] | Next: [[4. Ground Truth Governance]]

---

**Time:** 8 minutes.
**Say this:** "Different data answers different questions, so we keep it in separate layers. The benchmark stays still. BU-reported bugs are captured at once and frozen into snapshots. Two switches decide which cells count: the scope of a case and the policy skip list. And the newest dataset version is found in a chain, never by name or memory."

## Why layers

Different data answers different questions, and mixing them destroys the meaning of both. The benchmark must stay still so that scores are comparable over time. BU-reported bugs must be captured at once so they cannot come back. These two needs conflict, so we keep them in separate layers.

## The layers

| Layer | What it is | Question it answers | Mutable? |
|---|---|---|---|
| Frozen version | A dataset version: inputs plus ground truth | How good are we on the benchmark? | No. A mistake is fixed by a child version. |
| BU reported cases | One folder per BU case: the document, the confirmed value, a reference file | Did we break something a BU already reported? | New cases are added, existing ones are not changed |
| Snapshot | A frozen list of BU cases with references and hashes | Which exact cases did this run use? | No |
| Official release | A published set of approved versions, pointed to by a registry manifest | Which dataset did we show management? | No |
| Evaluation policy | Per-form rules: which columns are scored, name and whitespace conventions | What counts as correct? | Reviewed change only |

## Folder layout

```
datasets/<family>/<country>/<dataset>/
  versions/<version>/
    input/                          customer documents, git-ignored
    ground_truth/                   labels, git-ignored
    lineage.json                    tracked: parent, status, change records
    mlflow_dataset_manifest.json    tracked: hashes
  bu_reported_cases/
    <TICKET>/
      input/                        the BU document, git-ignored
      ground_truth/                 the confirmed row, git-ignored
      case_ref.json                 tracked: hashes and provenance
    snapshots/<YYYYMMDD>[_k].json   tracked: frozen case list and content hash
dataset_registry/<dataset_id>/<release>/manifest.json   official releases
```

Only manifests, hashes and code are tracked in git. Inputs, ground truth, predictions and evidence are customer data and stay out of git. Package "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains the full tracked-versus-local map.

## How the layers connect

```mermaid
flowchart LR
  subgraph DSET[dataset]
    V[versions: frozen inputs and ground truth]
    subgraph BU[bu_reported_cases]
      T[TICKET folders]
      S[snapshots: frozen list and hash]
    end
  end
  V -->|benchmark runs| M1[Runs scored on the frozen set]
  T --> S
  S -->|materialize, hashes verified| M2[Runs scored on the BU pack]
  M1 -. reported separately, never mixed .- M2
```

## The BU pack in five steps

All steps go through one case tool, `ocr_eval_projects/scripts/bugfix/case.py`.

| Step | Command | What it guarantees |
|---|---|---|
| 1. Confirm | `case.py update <T> --expected-value-status bu_confirmed` (or `owner_confirmed`) | Only a confirmed expected value can be promoted |
| 2. Promote | `case.py promote <T> --input <doc> --ground-truth <csv> [--fields a,b] [--tuned-on]` | Refuses duplicates by SHA-256, unconfirmed cases and malformed ground truth |
| 3. Snapshot | `case.py snapshot <form>` | Freezes the list of promoted cases as `snapshots/<YYYYMMDD>`; a second one on the same day gets a suffix |
| 4. Materialize | `case.py materialize <snapshot.json> --out <dir> [--exclude-tuned-on]` | Verifies every hash and builds a runner input root |
| 5. Run | The matrix runner, with 3 repeats and the case role tag | The run records the snapshot id and hash |

Details that matter:
- A snapshot is created on demand, once per batch of promotions, not after each promote. Each snapshot stores a `set_hash` of its case set. If the current set is equal to the newest snapshot, the tool reuses it and writes nothing.
- The matrix runner's default (`--bu-cases auto`) runs the frozen dataset first, then the newest BU snapshot of each form, in a separate output folder. It freezes a new snapshot only when newer promoted cases exist, and never in a dry run. `--bu-cases off` skips the pass; `--official-snapshot` never runs it.
- Never edit or delete a snapshot that a run used. A changed expectation is a new promotion in a new snapshot.
- `--tuned-on` marks a case that drove a fix. Report BU results with and without tuned-on cases, because a case you fixed for will pass.

## Partial ground truth: scope

BU usually confirms one or two fields of a document, not the whole row. So a promoted case carries a **scope**: the list of confirmed fields. `materialize` writes a scope file (schema `ocr-gt-scope/v1`, document to fields) next to the merged ground-truth CSV, and the loader then returns only those fields for that document.

- An empty cell that BU did not confirm is **not** an expected blank. It is "unknown" and is ignored.
- An expected blank that BU did confirm is a real value: a prediction there counts as a blank false positive.
- Without a scope, the whole row counts as confirmed. Use that only for a fully verified row.
- Never fill an unconfirmed cell from system output.

### One document, several tickets (Case HB)

A bug report was split over two tickets on the same document, one per field. The second ticket was promoted with `--fields` for its own fields only. The image is stored once (the reference names the ticket that holds it), the new ticket adds only a ground-truth row, and `materialize` merges the confirmed fields of both tickets into one row, so the document is run and counted once. The tool refuses the cases that would double count: no `--fields` (a duplicate document), a field already confirmed by another ticket, and a document that was promoted as a whole row.

## The evaluation policy can switch scoring off

A form's evaluation policy has a skip list (`gt_skip_columns`). A column in that list is removed from scoring before any metric is computed, and a BU scope does not override it. If a confirmed field is in the skip list, the case can never catch its own bug (Case C: the BU pass scored zero fields, on the broken build and on the fix).

What the tools do about it, and what they do not:

| Check | Where | What it covers |
|---|---|---|
| Promote refuses a confirmed field that the policy skips | `case.py promote` | Only when the confirmed fields are named with `--fields` |
| The ledger refuses a value change on a skipped field | `dataset_version.py add-change` | Every operation except `drop_column`, `add_column` and `keep_documents` |
| You read how many fields the BU pass scored | The run metric `evaluation.fields_evaluated` | Always: it is the only check that sees the whole row |

After every promotion, compare `evaluation.fields_evaluated` of the BU run with the number of confirmed fields. If it is lower, ask the user before un-skipping: un-skipping also changes the scores of frozen releases.

## Choosing a version

- The newest version is never chosen by folder name, sort order, file time or memory (Case BI).
- Versions form a linear parent chain. The newest is the last **frozen** descendant. A legacy version (no ledger) is read-only history and shows as `legacy`.
- A plan pins `<dataset>:<version>`, where `<dataset>` is the dataset folder name. The order matters: a swapped pin once made the "newer version" check blind.
- If a newer frozen version exists than the one the plan names, show it and let the owner choose: the pinned one, the newest frozen, or a draft (a draft is for a probe only and is never gate evidence).

### The pin check is machine-enforced

| Step | What happens |
|---|---|
| `case.py plan <T> ... --dataset-version <dataset>:<version>` | Records the pin and prints a WARNING when a newer frozen version exists |
| `case.py validate` | Fails with a problem when a newer frozen version exists and no decision with the key `dataset_version` is recorded |
| `case.py decide <T> dataset_version --question ... --choice ... --decided-by user` | Records the owner's choice and clears the problem |

How "newer" is decided (`ocr_eval_projects/src/ocr_eval_projects/dataset_pin.py`): a version is newer when it is a frozen descendant of the pinned one through the parent links. Drafts and unrelated branches are ignored, so the check fires only when a real successor exists. Honest limits: the check proves that a decision exists, not that it was wise, and it cannot tell a swapped pin from a pin for a dataset without a ledger.

### The chain today (at the time of writing)

`dataset_version.py list --dataset-dir <dataset>` prints version, status, parent and tickets. Counts of the current datasets:

| Dataset (generic) | Legacy versions (no ledger) | Frozen chain | Newest frozen |
|---|---|---|---|
| A medical certificate form | three | v4.0, v4.1, v4.2, v4.3 | v4.3 |
| A medical treatment report form | one | v2.0, v2.1 | v2.1 |
| A request form | one | v2.0, v2.1 | v2.1 |

Older datasets also exist (legacy versions without a ledger), so this table is not the full list. Run the command; do not trust this table past the date of the page.

## Key takeaways

1. Benchmark and BU pack are separate layers and are reported separately, with and without tuned-on cases.
2. A snapshot makes the BU pack reproducible by hash; an unchanged case set writes no new snapshot.
3. Scope and the policy skip list decide which cells count; always read how many fields were scored.
4. Version selection is a lookup in the chain, not a guess, and a newer frozen version without a recorded decision makes `case.py validate` fail.
5. Several tickets on one document share one stored image and are counted once.

---

Related: [[4. Ground Truth Governance]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | Package "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" (promotion in the ticket flow) | Package "Form and Country Onboarding: From First Document to a Frozen Baseline" (classification data has no versions or snapshots)

Navigation: Previous: [[2. Core Idea: A Number Needs an Identity]] | [[Home]] | Next: [[4. Ground Truth Governance]]
