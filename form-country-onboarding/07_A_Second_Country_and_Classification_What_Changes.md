# 7. A Second Country and Classification: What Changes

Navigation: Previous: [[6. Iteration, Journals and the Stop Rule]] | [[Home]] | Next: [[8. Case Studies: Onboarding Surprises]]

---

**Time:** 7 minutes.
**Say this:** "A second country keeps the discipline and changes the machinery. The journal, the stop rule, the strict ground-truth loader and the frozen sets are the same. The lane, the scoring plugin, the config store and the set of automated checks are different, and the checks that exist were written for the first country. Classification is a different kind of onboarding: labels first, no field accuracy."

## What stays and what changes

The second country in this workspace is the Philippine eKYC ID-card project (called PH below); the first is the Japanese forms project (JP). All rows were read in the repository at the time of writing.

| Topic | JP forms | PH ID cards |
|---|---|---|
| Unit of work | One form, one dataset folder per form | One dataset (`id_card`); the category is the first path segment under `input/` |
| Lanes allowed (project file) | local, `ocr_aws_local`, `ocr_aws_dev`, `ocr_aws_uat` | `ocr_aws_dev` only |
| Execution | In-repository lanes, service code run locally | HTTP calls to the deployed service: submit, then poll |
| Scoring | Default plugin: exact, normalized, canonical and fuzzy matches; skip list; name-field rules | Plugin `ph_ekyc_normalized_v1`: NFKC, case-folded, whitespace and commas removed; per-category field applicability |
| Bundle | A byte mirror of the service's bundled profile | No local bundle; model and prompt live in the service's configuration |
| Config risk | Feature-config and profile records | A configuration read once per warm container |
| Release record | A manifest in the dataset registry plus the project copy | A release manifest inside the version folder |
| Drift check | `sync_project_config.py` covers it | Not covered |
| Data classification (project file) | restricted | highly_restricted |
| Runner | Matrix and workbench runners | `python -m ocr_eval_mlflow.experiments.ekyc_matrix` |

Shared: the two-row ground-truth contract, the iteration journal and its stop rule (page 6), immutable frozen versions, one lever per iteration, the rule that a smoke is never approval, and the rule that no experiment runs inside the service repository.

## The PH structure

| Piece | What it is |
|---|---|
| Project folder | `ocr_eval_projects/projects/ekyc_id_card_ph/`: tracked `project.json`, `README.md`, `bugfix_profile.example.json`, `config/`; local `bugfix_profile.json`, `cases/`, `knowledge/`, `prompt_iteration/`, `data/` |
| Dataset | `ocr_eval_mlflow/datasets/ekyc_id_card/ph/id_card/versions/<version>/` with `input/<CATEGORY>/`, a ground-truth file, a source mapping and a release manifest. The version list at the time of writing: a smoke set, a raw full set, a BU-only reference set and the frozen set |
| Policy | `ocr_eval_mlflow/config/policies/ph_id_card.v2.json`, which skips the five metadata columns and removes fields that do not apply to a category |
| Runtime data | `~/ocr_runtime/ekyc_id_card_ph/`, outside the repository |

The runner refuses to start unless the environment variable `OCR_EVAL_PROJECT_ID` equals the PH project id, because that variable selects the runtime and the MLflow store. That is a hardcoding used as a guard (page 5).

### Categories: the sources disagree

How many categories PH has depends on which file you read: older guides say 11 plus an unclassified one, the frozen set's README and the project README name 13, and the project's category file and form registry list 12. The registry and the project file are the references; re-count in the files when you need the number, and write the date next to it. This series avoids a firm count because the counts have drifted before.

### The frozen set and the pin

- The loader (`datasets/ph_release.py`) fails closed: the manifest schema, the frozen status, the dataset id, every file hash and size, the ground-truth hash and the document set must all match.
- The newest version is decided by the parent chain, never by name or file time; two frozen children of one parent is an error. Commands: `python -m ocr_eval_mlflow.datasets.ph_release list`, `newer --pinned <version>`, `latest --from <version>`.
- The runner requires `--dataset-version` ("never latest"). Running an older version needs `--allow-older-version <reason>`; the reason is tagged on the MLflow run.
- Case DP: after a new frozen version replaced the BU-only set, the profile, a README and some constants still named the old set for weeks. After a new frozen version, update the active version in the bug-fix profile and search for the old name; never fix a document by name alone.
- Case DQ: the frozen set replaced a BU-only set, and the gates were re-based because categories have 3 to 5 documents: one document moves a category by 20 to 33 points, so per-category results are named in the verdict but do not block.

### Gates: a proposed baseline

The tracked example of the bug-fix profile carries the PH gates (the metrics guide calls them a proposed baseline until a human tunes them). Repeats default to 3.

| Gate | Value in the example file |
|---|---|
| Mean accuracy change | not lower than -1.0 point |
| Worst repeat | not lower than -1.5 points |
| Failed documents | at most 0 |
| Retry rate | at most 0.05 |
| p95 latency increase | at most 25 percent |
| Category mean drop (not blocking) | 10 points |
| BU-case regressions | 0 allowed |
| Stop rule | The code's rule, in words (page 6) |

The local profile may have newer values than the tracked example; the example is the sanitised copy. Read the local file before you quote a gate.

### Configuration cached per container

The service reads its configuration once per warm container. A deployed configuration version therefore does not prove which model served a run. Before an arm counts: force cold starts, then verify the model from provider events. The runner has `--expected-model` (required) and `--model-verification cloudwatch|asserted`; `cloudwatch` needs `--model-verification-ref`, and `asserted` labels an unverified arm honestly. The workspace has `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` and `appconfig_snapshot.py` for the evidence (their existence was confirmed at the time of writing; options are in Appendix C). Case Q: a comparison arm never ran the new model because the change had not reached the warm container; the arm was void.

## What a new country needs (series guidance)

| # | Item | Note |
|---|---|---|
| 1 | A project folder with project file, README, example profile, config folders | Data classification, lanes and secure mounts go in the project file |
| 2 | A dataset family and country folder, one frozen version with hashes | No tool creates the root version of a new dataset (page 3) |
| 3 | A converter from the business unit's spreadsheet to the two-row file | Record unmatched rows and unavailable fields; never score missing ground truth as zero |
| 4 | A policy with metadata skip columns and per-category applicability | Read the evaluated-field count |
| 5 | A lane adapter and a runner with a hard project-id check | Pass the country explicitly everywhere (page 5) |
| 6 | An answer to "how do I know which model served this run" | Cache behaviour, cold start, verification |
| 7 | A decision on drift: the sync check does not cover the new project | A separate decision, not automatic |
| 8 | Gates and a stop rule, written before the first iteration | Small categories make per-category gates advisory |

Do not copy the JP bundle path to a country whose service keeps its model and prompt elsewhere; PH has no local bundle on purpose.

## Classification onboarding

Classification onboards a label set, not a field schema. Everything below was read in `docs/guide/forms-datasets.md` and the code it names.

| Piece | Fact |
|---|---|
| Dataset | One folder, `ocr_eval_mlflow/datasets/vision_document_ocr/jp/classification/`: `input/<internal_code>/<file>`, `ground_truth/labels.csv`, and the tracked ledger `bu_cases.json` (hashes and codes, no values). No versions or snapshots |
| Labels | Columns exactly `file, class_code, internal_code, source, ticket, sha256, added_date`; `internal_code` is the scored label; the label of a document is the folder it sits in |
| Sources | `source` says where a document came from; ticket documents use `bu_case`; results are reported per source |
| Run | `scripts/run/run_classification.py` (options include `--dataset-dir`, `--source`, `--exclude-source`, `--profile`, `--service-repo`, `--output-dir`, `--dry-run`, `--mlflow`); the service's own code classifies, the harness labels, scores and tracks |
| Endpoint check | `scripts/run/classification_endpoint_check.py --env dev\|uat\|prod`: submits documents to the deployed endpoint and exits 1 on any miss or error; `--dry-run` sends nothing; production needs `--allow-prod` |
| Metrics | Confusion and accuracy per source; never mixed with field accuracy |

Order (series guidance): labels first (folder equals label), then a `--dry-run`, then a run, then the endpoint check after a deploy.

Two limits to state honestly:
- The harness is JP-bound by default: the default dataset is the JP classification folder and the default service repository is the checkout in this workspace. A new country passes `--dataset-dir` and `--service-repo` and brings its own labels. At the time of writing there is no PH classification dataset; PH categories come from the folder, and a wrongly classified PH document is a classification case, not a ground-truth edit.
- The endpoint client has two generations of the result endpoint, set per environment in a table in `classification/endpoint.py` (at the time of reading: dev on the newer one, uat and prod on the older). A wrong generation reports `generation_mismatch`, never a wrong class (Case DR). Read the table before you trust a pass or a fail.

BU-confirmed misclassifications are added with the case tool (`cls-promote`, then `cls-verify`; a document already present becomes a BU case with `cls-adopt`). The confirmation rule is the same as for extraction. These commands come from the guide; the case tool itself was not opened for this page.

## Honest limits

| Limit | Meaning |
|---|---|
| PH has no automated drift check | A green sync check says nothing about PH (page 5) |
| Gates are a proposal | A human tunes them; they are not repository law |
| Per-category numbers are coarse | 3 to 5 documents per category |
| PH new-category onboarding is only partly traced | It touches configuration, a prompt table and a dataset; the whole path was not traced for this page |

## Key takeaways

1. A second country keeps the ground-truth contract, the journal and the stop rule; it changes the lane, the scoring plugin, the config store and which checks are automated.
2. PH runs only against the deployed service, with a hard project-id check, an explicit frozen version and a model-verification option.
3. A cached configuration means a deployed version is not proof of the model that answered (Case Q); verify before an arm counts.
4. Category counts and gate values are time-sensitive; the sources disagree, so re-count and date them (Case DP, Case DQ).
5. Classification onboards labels per source; its defaults are JP-bound and the endpoint client has two generations (Case DR).

---

Related: [[6. Iteration, Journals and the Stop Rule]] | [[8. Case Studies: Onboarding Surprises]] | [[Appendix C: Command Reference]] | [[Appendix E: Ownership and File Map]]

Navigation: Previous: [[6. Iteration, Journals and the Stop Rule]] | [[Home]] | Next: [[8. Case Studies: Onboarding Surprises]]
