# 4. Ground Truth Governance

Navigation: Previous: [[3. The Data Layers]] | [[Home]] | Next: [[5. Metrics and Denominators]]

---

**Time:** 10 minutes.
**Say this:** "Ground truth is the reference every score depends on. If it can change silently, every past number becomes unverifiable. So we treat it like source code: a version is its parent plus a list of change records, the file is rebuilt by a tool, nobody edits it by hand, and a frozen version is never touched again. A mistake is fixed by a child version."

## The goal

Ground truth is the reference every score depends on. If it can change silently, every past number becomes unverifiable. So we treat ground truth like source code: versioned, reviewed, rebuilt by a tool, and frozen.

## The model in one paragraph

A version is its **parent's ground truth plus an ordered list of change records**. The ground-truth file is produced by a tool (`apply`) from the parent and the records. Nobody edits it by hand. A version is `draft` while changes are allowed, then `frozen` once approved. A frozen version is never edited: a mistake is fixed by a child version. The model and the only schema are in `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py`; the command line is `ocr_eval_mlflow/scripts/datasets/dataset_version.py`.

## The life of one version

```mermaid
stateDiagram-v2
  [*] --> legacy: old version, no ledger
  [*] --> draft: new
  draft --> draft: add-change, apply
  draft --> frozen: freeze (approval, every change confirmed by BU or owner rule)
  frozen --> [*]: never edited, fixed by a child version
```

| State | Meaning | Changes allowed | Use as gate evidence |
|---|---|---|---|
| `legacy` | Older version with no ledger | No, read-only history | Yes, as a pinned baseline |
| `draft` | Being built | Yes | No. Probe use only. |
| `frozen` | Approved. Ground-truth hash and change-list hash are pinned. | No | Yes |

## A change record

Every change names:

| Field | Meaning |
|---|---|
| `ticket` and `change_id` | Which ticket asked for it; the id starts with the ticket and counts up |
| `trigger` | Why: `bu_rule`, `gt_error`, `schema_change` or `policy_change` |
| `decision` | A recorded user decision that exists in that ticket's case file (read from the case, not typed again) |
| `field` and `op` | What changes and how (the seven operations below) |
| `expect_changed` | The exact number of cells (or documents) the change must touch. A different count stops the build. |
| `confirmation` | Who confirms it: `bu`, `owner_rule` or `pipeline_probe`, with a reference |
| `reason` | A sentence a reviewer can read |

## The seven operations

| Operation | What it does | What it needs | What reaches git |
|---|---|---|---|
| `set_if_blank` | Sets a value in cells of one field that are blank | `--value`; field must be on the public allow-list | The value (public fields only) |
| `replace_exact` | Replaces one exact value with another | `--from-value`, `--to-value`; public field | Both values (public fields only) |
| `drop_column` | Removes a column that is no longer extracted (schema change) | Field name only | The column name |
| `add_column` | Adds a new column, blank in every row | `--label` (the display label) | The column name and label |
| `fill_from_file` | Fills the blank cells of a column from a local two-row-header CSV | `--source` (bare file name) | The file name, its hash and the count |
| `replace_from_file` | Replaces existing cells of a column from such a file | `--source` | The file name, its hash and the count |
| `keep_documents` | Keeps only documents whose `FileName` contains a pattern; the others and their input files are removed from this version | Field `FileName` and `--value` (a name pattern) | The pattern and the count |

The two `_from_file` operations copy the source file into the version's git-ignored `ground_truth/sources/` folder and record its SHA-256. A source that is missing, changed, or has unknown file names stops the build. That is how customer-data columns enter the ground truth without a single value reaching git.

## One change, step by step

| Step | Command (options as in `dataset_version.py --help`) | What it checks |
|---|---|---|
| 1 | `list --dataset-dir <dataset>` | Pick the parent: the newest frozen version |
| 2 | `new --dataset-dir <dataset> --from <parent> --to <child>` | Parent must be frozen or legacy, must have no child yet; copies the parent inputs |
| 3 | `add-change --dataset-dir <dataset> --version <child> --ticket <T> --trigger ... --decision-key ... --field ... --op ... --expect-changed N --confirmation-kind ... --confirmation-ref ... --reason ...` | The decision exists in the case; a skipped field is refused |
| 4 | `apply --dataset-dir <dataset> --version <child>` | Rebuilds the file; the count of each change must match |
| 5 | `verify --dataset-dir <dataset> --version <child>` (or `--all`) | The file is reproducible from parent plus changes; hashes agree |
| 6 | `freeze --dataset-dir <dataset> --version <child> --approved-by <name>` | Needs the user's approval; every confirmation `bu` or `owner_rule`; runs verify |
| 7 | `case.py gt-update <T> --dataset ... --version ... --change-id ...` | Links the case to the change; `case.py validate` checks both directions |

`log --dataset-dir <dataset>` prints the changelog rendered from the ledgers.

## Rules the code enforces

1. **Linear chain.** One child per parent, built only on a frozen or legacy parent. A second child, or a child of a draft, is refused. The number only orders versions; ticket and reason live in the records.
2. **No hand edits.** `apply` writes the file. `verify` rebuilds the file from parent plus changes and compares bytes, so a hand edit is detected. A workspace hook (`agent_hooks.py`) additionally denies an agent's direct write to a dataset version file; that is a workspace rule, not part of the lineage code.
3. **Exact counts.** Each change declares how many cells it will change. This catches a pattern that matched more, or fewer, rows than intended.
4. **A recorded decision.** A change cannot be added without a user decision in the ticket. This is what makes "who decided" auditable.
5. **Freeze needs confirmed changes.** `frozen` requires every confirmation to be `bu` or `owner_rule`, and at least one change. A `pipeline_probe` alone, meaning the system's own output, can never freeze a version. This prevents scoring the system against itself.
6. **Frozen means frozen.** At freeze the ground-truth hash and the hash of the change list are pinned. `verify` fails if either changes afterwards, and if the input files differ from the parent's (only `keep_documents` may remove documents).
7. **Privacy by construction.** Values may enter the ledger only for fields on a short allow-list of public fields (enumerations and fixed titles). Customer-data fields are added as an empty column and filled from a git-ignored source file; the ledger records only the file name, its hash and the number of cells filled.
8. **A skipped field cannot be edited.** A value change on a field that the form's policy skips is refused (it would score nothing); `drop_column`, `add_column` and `keep_documents` are exempt.
9. **Encoding.** The file is always UTF-8 with a byte-order mark, so spreadsheet software shows Japanese correctly. `verify` fails without it.

## One document or many documents?

| Situation | Where it goes |
|---|---|
| One document of one ticket is wrong or newly confirmed | `bu_reported_cases` (promotion) |
| The ground truth of the main set is wrong or stale for many documents (a typo on every row, a BU rule change, a field added or dropped) | A new ground-truth version |

## Confirmation levels

| Level | Source | Can freeze? |
|---|---|---|
| `bu` | The business unit replied with the value | Yes |
| `owner_rule` | The owner states an explicit rule, recorded as a decision | Yes, and every report says the value is derived |
| `pipeline_probe` | The pipeline's own output, for example the same answer in 3 of 3 runs | No |

A disagreement between frozen ground truth and a reviewed truth on one document does not edit the frozen file. The owner's truth is recorded as a decision and the frozen file stays as it is (Case R).

## A real version chain (at the time of writing)

For one medical certificate form, the chain was: a legacy version, then four frozen versions.

| Version | Records | What happened |
|---|---|---|
| v4.0 | 1 (`set_if_blank`, `bu_rule`, 40 cells, confirmed by `bu`) | Blank cells of one field set to the BU default |
| v4.1 | 1 (`replace_exact`, `gt_error`, 44 cells, `owner_rule`) | A title typo corrected on every row (Case A) |
| v4.2 | 1 (`drop_column`, `schema_change`, 44 cells, `owner_rule`) | The title column dropped when the field was no longer extracted |
| v4.3 | 5 (two `add_column` of 44 cells, `fill_from_file` of 5 cells, `drop_column` of 44, `replace_from_file` of 3 cells; all `owner_rule`) | New fields added, filled from a git-ignored file, and corrected (Case O: ground-truth columns added through the ledger) |

Other datasets show the same operations at work: a request form received six new columns and two fills in one version, and a treatment-report dataset kept only the documents whose file name carries a marker with `keep_documents` (8 documents removed). Each step has a ticket, a decision, an exact count and a hash. Counts and field names are public; values are not.

## When the service also forces the field

Sometimes a deployed rule forces the same field that the ground truth describes (a `pin_by_pattern` or `set_constant` rule in the profile). A ground-truth change then makes the two disagree. Check the profile first and fix both under the same ticket. In Case A the chain was: wrong label, wrong rule written from it, forced wrong value, LOW confidence. Fixing the label alone would have left the rule in place; removing the pin (BU later said the field was not needed) and dropping the column finished the job.

## Using a version in an experiment

- Run `list` first. Use the version the plan names, not "latest" (Case BI).
- Baseline and candidate use the same version. The plan records the version and its `ocr_eval.gt_sha256`.
- To see the effect of a ground-truth change, score both arms on each version.
- A draft is never gate evidence.
- The Stop hook of the workspace runs `dataset_version.py verify --all`, so a modified frozen version is found at the end of a session, not at the next audit.

## Key takeaways

1. Ground truth has an author, a reason, a count and a hash; the ledger records all four for every change.
2. A frozen version is immutable; mistakes are fixed forward by a child version, never by an edit.
3. The system's own output never becomes ground truth on its own: `pipeline_probe` cannot freeze.
4. Customer values never reach git: the file-based operations record a file name, a hash and a count.
5. The same tool that builds the file also verifies it, and a wrong label may also sit in a deployed rule, so check both.

---

Related: [[3. The Data Layers]] | [[Appendix A: Templates]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]] | Package "AI Agent Harness Governance: Making an AI Coding Agent Follow a Workflow You Can Audit" (how the checks are machine-enforced)

Navigation: Previous: [[3. The Data Layers]] | [[Home]] | Next: [[5. Metrics and Denominators]]
