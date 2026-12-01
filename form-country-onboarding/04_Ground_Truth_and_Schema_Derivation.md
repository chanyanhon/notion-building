# 4. Ground Truth and Schema Derivation

Navigation: Previous: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Home]] | Next: [[5. Auditing for Hardcodings]]

---

**Time:** 4 minutes.
**Say this:** "Open the ground truth file first. Row one has labels, row two has the field keys, and the keys are your schema. Look for constants, empty columns, label-only columns and layout-exclusive fields before you write one line of schema. Then decide, in the policy, which columns are scored."

## The two-row convention

The strict loader in the evaluation repository reads a ground-truth CSV like this.

| Rule | Detail |
|---|---|
| Encoding | UTF-8, with or without a byte-order mark (the loader reads `utf-8-sig`) |
| Header | At least two rows. Row 0 holds labels, row 1 holds field keys. Both rows must have the same length |
| Keys | Field keys must be unique. A key named `FileName` must exist (the file key is a parameter, `FileName` by default) |
| Rows | Every data row must have as many cells as the key row; the file key must not be empty; a file name may appear only once |
| Result | A mapping from document name to {field key: value}; the file key itself is not a field |
| Option | `drop_unkeyed_columns` (off by default) ignores columns whose key is empty; used for exports that carry label-only status columns |

Writing a ground-truth file by the dataset tool (`apply`) always produces UTF-8 with a byte-order mark, and `verify` fails without it. That convention is for spreadsheet programs that otherwise show non-Latin text wrongly.

## What the manifest loader adds

```mermaid
flowchart LR
  C[Ground-truth CSV] --> L[Strict two-row loader]
  L --> S[Optional scope file]
  S --> M[Mapping: document to fields]
  M --> P[Policy: key map, skip list, name fields]
  P --> E[Scoring]
  L -->|bad header or rows| X[Error, nothing is scored]
```

The onboarding manifest has required keys (form name, profile id, ground-truth CSV, sample documents, schema fields, evaluation policy, hypothesis). When the manifest is loaded, the sample documents must exist and the ground truth must load through the strict loader and have at least one data row; schema field names must be unique. That is the code form of "read the ground truth before the schema": a manifest cannot be accepted without a readable file.

## Optional scope file

A file named `ground_truth_scope.json` next to the CSV limits which fields are scored per document. Its schema is `ocr-gt-scope/v1`: a `documents` object that maps a document name to a non-empty list of field names. Unknown documents or fields are errors. This is how a business unit's partial confirmation works: only the fields they confirmed are scored. Every scorer iterates the keys of the loaded mapping, so the scope applies everywhere at once.

## Reading the file before the schema

Do this with the file, in this order. The metadata-only audit script prints shape and coverage without printing values.

1. List the key row. Which keys are metadata (file name, source path, category, status) and which are form fields?
2. Look for constants. A column with the same text on every row is a tag, not an extraction: pin it in postprocessing (Case DB).
3. Look for sparse columns. A column that is empty on most rows may be optional, or exclusive to one layout.
4. Look for label-only columns (a label, no key). Decide whether to drop them with the loader option.
5. Check the field-definition sheet, if one exists. Its remarks column may say "only in the new format" or "only in the old format". Layout-exclusive fields change how you write hints and routing.
6. Ask the consuming team which fields they really use. Optimisation can then target those, and the others are reported but not chased.
7. Check names. The ground truth may use a different key than the schema (a key map in the policy bridges them) or an older combined column that the schema has since split (Case DF).

## Worked example (SIMULATION)

An invented ground-truth file with four documents. Labels in row 0, keys in row 1.

```
Label row,Form title,Holder name,Issue date,Issue date (as printed),Remark
FileName,formTitle,holderName,issueDate,issueDateRaw,remark
a.jpg,Sample form,Name A,2020-03-01,R2.3.1,
b.jpg,Sample form,Name B,2021-07-15,R3.7.15,
c.jpg,Sample form,Name C,,,
d.jpg,Sample form,Name D,2019-12-31,H31.12.31,see note
```

| Column | Decision | Reason |
|---|---|---|
| `FileName` | File key | Not a scored field |
| `formTitle` | Constant tag: pin in postprocessing | Identical on every row |
| `holderName` | Scored field | Four distinct values |
| `issueDate` | Scored field | One blank is a valid expected value |
| `issueDateRaw` | Shadow field: scored or not is a policy choice | It mirrors the date as printed, used to convert eras |
| `remark` | Sparse optional field | Empty on three of four rows |

The schema candidates are the five columns after the file key. The decisions on scoring go in the policy, not in the file.

## The policy: what is scored

Each form has a policy sidecar in the evaluation repository's `config/policies/` folder. Its `evaluation` block holds the choices that touch ground truth.

| Key | Meaning |
|---|---|
| `gt_key_map` | Maps ground-truth header names to schema names; empty for most forms |
| `gt_skip_columns` | Columns that are never scored; at least the file key may be listed |
| `canonical_name_fields` | Name fields where spacing conventions are ignored in matching |
| `fuzzy_threshold` and `fuzzy_medium_threshold` | Fuzzy match thresholds (the scaffold writes 90.0 and 85.0 as defaults) |

Name spacing conventions belong here, not in postprocessing guesses. In one form the ground truth always put a space between two name parts even when the handwriting had none; the fix was an evaluator rule (Case DG). In the default plugin the exact match is strict equality (`predicted == ground_truth`), and `canonical_name_fields` affects only the canonical match (and the fuzzy score computed from canonical values), so a whitespace policy rule leaves `exact_pct` unchanged.

Skipped columns need care. A field listed in `gt_skip_columns` is never scored, so a business unit's confirmed value sitting in a skipped column proves nothing, and a regression case can pass on zero fields (Case C). After every change to the skip list, read how many fields were evaluated.

## Converters

A spreadsheet from a business unit is usually not in the two-row format. The workspace has one converter for one source: `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` turns a PH BU workbook into the canonical two-row CSV (unavailable values become blank, dates become date-only, file names are normalised for matching). I found no current converter for a JP form workbook in the scripts folder; a new form's converter is work to plan. Converter output must be re-read with the strict loader.

## Mismatches that are not the model's

Reopen the source image for every mismatch before deciding which side is wrong. In one form, a review of the remaining mismatches found genuine misreads, a few suspected ground-truth problems that went to the data owner, and schema limits such as one field for several dates (Case DA). A frozen ground truth is never edited; a correction is a new child version with a recorded reason (page 3, step 9).

## Key takeaways

1. The ground truth is read first: row 0 labels, row 1 keys, unique keys, a file key, equal row lengths.
2. Constants, sparse columns, label-only columns and layout-exclusive fields are found by reading the file, and each changes what you write next.
3. The policy decides what is scored: key map, skip list, name-field conventions. Read the evaluated-field count after every change.
4. Scoring conventions go to the evaluator policy; deterministic constants go to postprocessing.
5. Reopen the image for each mismatch; some of the last points are ground truth or schema, not the model.

---

Repository terms such as `gt_skip_columns` are explained in [[Appendix B: Glossary and FAQ]].

Related: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[5. Auditing for Hardcodings]] | [[Appendix A: Templates]] | [[Appendix F: Workshop Exercise Answer Key]]

Navigation: Previous: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Home]] | Next: [[5. Auditing for Hardcodings]]
