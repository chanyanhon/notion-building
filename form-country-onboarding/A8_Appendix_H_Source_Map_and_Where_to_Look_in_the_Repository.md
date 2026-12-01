# Appendix H: Source Map and Where to Look in the Repository

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: use this page to find the file behind a claim in this document, to see whether that file is tracked or local, and to know who owns it. Every path below was checked to exist on 2026-11-27. Paths are relative to the workspace root. The repository is the authority: when a page and a file disagree, the file wins and the disagreement is a documentation bug to report. Counts, versions and gate values change; read the file, and write the date next to any number you quote. Never copy document values, job identifiers, account identifiers or secrets from any of these files into a page, a chat or a ticket. Several sources are local only and not available to every reader; the table says which.

---

## Legend

| Code | Meaning |
|---|---|
| T | Tracked in the workspace repository (one branch, no remote unless the user adds one) |
| L | Local only: git-ignored, no history, exists on one machine. A template next to it may be tracked |
| S | In the service repository: an independent repository with its own remote; changes by pull request |
| MLF, PRJ, WB, SVC | The evaluation repository folder `ocr_eval_mlflow`, the project folder `ocr_eval_projects`, the workbench folder `ocr_eval_workbench`, the service repository folder under `OCR_AWS` |

Owners follow `.github/workspace-map.json` (the single source of truth for folders) and the ownership rules in `.github/copilot-instructions.md`.

## Where to look, chapter by chapter

| Page | What to read | Path | T / L / S | Owner |
|---|---|---|---|---|
| 1 Why it takes longer | Repository-level lessons and the tool gaps in the scaffold | `docs/lessons.md`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/scaffold.py` | T | Workspace docs, MLF |
| 2 Core idea | The manifest loader that refuses an unreadable ground truth; the stop rule | `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/intake.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/contracts.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` | T | MLF |
| 3 Lifecycle | The new-form path and the evidence ladder; the ownership and git rules | `docs/guide/forms-datasets.md`, `docs/guide/experiments.md`, `docs/guide/overview.md`, `.github/copilot-instructions.md` | T | Workspace docs |
| 3 Lifecycle | What each owner holds | `.github/workspace-map.json`, `docs/local-data-map.md` | T | PRJ (the map checker) |
| 3 Lifecycle | The bundle folder rule (exact service bytes) and its sidecar rule | `ocr_eval_mlflow/config/bundles/README.md`, `ocr_eval_mlflow/config/policies/README.md` | T | MLF |
| 3 Lifecycle | The service resources a form needs | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/` (bundled profiles, feature configs, classification) | S | Service owner |
| 3 Lifecycle | The second-lane touch points | `ocr_eval_mlflow/migration/source_freeze.json`, `ocr_eval_projects/projects/vision_document_ocr/config/workbench/profile_registry.json` | T / L | MLF, PRJ |
| 4 Ground truth | The strict loader and the scope file | `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`, `ocr_eval_mlflow/tests/test_ground_truth_scope.py` | T | MLF |
| 4 Ground truth | The two-row templates and the intake checklist | `ocr_eval_mlflow/datasets/_templates/` | T | MLF |
| 4 Ground truth | The policy: key map, skip list, name fields, scaffold defaults | `ocr_eval_mlflow/config/policies/`, `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/policies.py`, `ocr_eval_mlflow/tests/test_evaluation_policies.py` | T | MLF |
| 4 Ground truth | Canonical matching of names and dates | `ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py` (function `canonicalize`) | T | MLF |
| 4 Ground truth | The metadata-only audit | `ocr_eval_workbench/scripts/audit_gt.py`, `ocr_eval_workbench/src/ocr_eval_workbench/gt_audit.py`, `ocr_eval_workbench/tests/test_gt_audit.py` | T | WB |
| 4 Ground truth | The one converter in the workspace | `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` | T | MLF |
| 4 Ground truth | The data itself: inputs and ground truth of every dataset version | `ocr_eval_mlflow/datasets/<family>/<country>/<dataset>/versions/<version>/` | L for `input/` and `ground_truth/`; T for ledgers and manifests | MLF |
| 5 Hardcodings | Country default `jp` | `ocr_eval_mlflow/src/ocr_eval_mlflow/config/forms.py`, `ocr_eval_mlflow/scripts/setup/init_form.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/config/ocr_aws_feature_config.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/lanes/ocr_aws_local.py` | T | MLF |
| 5 Hardcodings | Project and release constants | `ocr_eval_projects/src/ocr_eval_projects/parity.py`, `ocr_eval_projects/scripts/sync_project_config.py`, `ocr_eval_projects/tests/test_config_parity.py` | T | PRJ |
| 5 Hardcodings | JP-bound release tools | `ocr_eval_mlflow/scripts/datasets/validate_release.py`, `ocr_eval_mlflow/scripts/datasets/create_official_four_form_release.py` | T | MLF |
| 5 Hardcodings | Classification defaults | `ocr_eval_mlflow/scripts/run/run_classification.py` | T | MLF |
| 6 Iteration | The journal, the eight categories, the stop rule | `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` | T | MLF |
| 6 Iteration | What the tests cover | `ocr_eval_mlflow/tests/test_onboarding.py` (the two iteration tests) | T | MLF |
| 6 Iteration | The record and read tools | `ocr_eval_mlflow/scripts/run/record_iteration.py`, `ocr_eval_workbench/scripts/record_iteration.py`, `ocr_eval_workbench/scripts/read_iteration_journal.py`, `ocr_eval_workbench/src/ocr_eval_workbench/iteration_journal.py` | T | MLF, WB |
| 6 Iteration | The stop rule in words and the gates | `docs/guide/metrics-and-privacy.md` | T | Workspace docs |
| 6 Iteration | The older plateau wording | `docs/guide/ekyc-ph.md` (Mode 1) | T | Workspace docs |
| 6 Iteration | The PH iteration templates | `ocr_eval_projects/projects/ekyc_id_card_ph/prompt_iteration/_templates/` | T (templates); L (the real iteration files) | PRJ |
| 7 Second country | The PH project file, example profile and gates | `ocr_eval_projects/projects/ekyc_id_card_ph/project.json`, `ocr_eval_projects/projects/ekyc_id_card_ph/bugfix_profile.example.json` | T | PRJ |
| 7 Second country | The real PH bug-fix profile | `ocr_eval_projects/projects/ekyc_id_card_ph/bugfix_profile.json` | L | PRJ |
| 7 Second country | The PH loader, runner and scoring plugin | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/ph_release.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ph_ekyc.py`, `ocr_eval_mlflow/config/policies/ph_id_card.v2.json` | T | MLF |
| 7 Second country | Their tests | `ocr_eval_mlflow/tests/test_ph_release.py`, `ocr_eval_mlflow/tests/test_ekyc_matrix.py`, `ocr_eval_mlflow/tests/test_ph_ekyc_policy.py` | T | MLF |
| 7 Second country | The model-evidence scripts | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`, `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py`, `ocr_eval_projects/tests/test_ekyc_checks.py` | T | PRJ |
| 7 Second country | The PH guide | `docs/guide/ekyc-ph.md` | T | Workspace docs |
| 7 Classification | The dataset layout, the labels file and the ledger | `ocr_eval_mlflow/datasets/vision_document_ocr/jp/classification/` | L for inputs and labels; T for the ledger | MLF |
| 7 Classification | The loader, scoring and the endpoint table | `ocr_eval_mlflow/src/ocr_eval_mlflow/classification/`, `ocr_eval_mlflow/src/ocr_eval_mlflow/classification/endpoint.py` | T | MLF |
| 7 Classification | The tests | `ocr_eval_mlflow/tests/test_classification.py`, `ocr_eval_mlflow/tests/test_classification_endpoint.py`, `ocr_eval_projects/tests/test_cls_cases.py` | T | MLF, PRJ |
| 7 Classification | The case-tool commands and the adopt logic | `ocr_eval_projects/scripts/bugfix/case.py`, `ocr_eval_projects/src/ocr_eval_projects/cls_cases.py` | T | PRJ |
| 7 Classification | The deployed classification config | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/classification/` | S | Service owner |
| 8 Cases | Local knowledge notes behind the cases | `ocr_eval_projects/projects/<project>/knowledge/` | L | PRJ |
| 8 Cases | Pins and stale-version lessons | `docs/lessons.md` | T | Workspace docs |
| 9 Workshop | Everything in page 4 and page 6, plus the real stop-rule code used for the answer key | `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/ground_truth.py`, `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/iteration.py` | T | MLF |
| 10 Minimum version | The knowledge-note template and the dataset intake checklist | `docs/templates/knowledge/README.md`, `ocr_eval_mlflow/datasets/_templates/intake_checklist.md` | T | Workspace docs, MLF |
| A, D | Templates for intake, new dataset versions and lineage | `ocr_eval_mlflow/datasets/_templates/new_dataset_version.md`, `ocr_eval_mlflow/datasets/_templates/lineage.template.json`, `ocr_eval_projects/projects/vision_document_ocr/releases/_templates/`, `ocr_eval_projects/projects/vision_document_ocr/cases/_templates/` | T | MLF, PRJ |
| C | Command definitions | the scripts named in [[Appendix C: Command Reference]] | T | MLF, PRJ, WB |
| E | The ownership map and the local-data map | `.github/workspace-map.json`, `docs/local-data-map.md`, `docs/maintenance.md` | T | PRJ, workspace docs |

## Registry, releases and version chains

| Question | Where the answer is | T / L |
|---|---|---|
| Which forms are registered, with which country? | `ocr_eval_mlflow/config/forms/registry.json` | T |
| What did the scaffold write for a form? | The onboarding stub goes to `config/forms/onboarding/<form>.json` under the evaluation repository. That folder does not exist in this checkout at the time of writing, because no form was scaffolded here; read `ocr_eval_mlflow/src/ocr_eval_mlflow/onboarding/scaffold.py` for the contract and `ocr_eval_mlflow/config/forms/README.md` for the registry | T |
| Which official releases exist? | `ocr_eval_mlflow/dataset_registry/` (one folder per dataset id, one per release) | T |
| Which versions exist and who is the parent? | `dataset_version.py list` for the ledger versions; `ph_release list` for the PH versions | T (tools) |
| What does a version ledger look like? | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py` (its models are the only schema), `ocr_eval_mlflow/tests/test_dataset_lineage.py` | T |
| What do the PH versions contain? | `ocr_eval_mlflow/datasets/ekyc_id_card/ph/id_card/versions/` | L for inputs and ground truth; T for manifests |
| Where is the project copy of a release? | `ocr_eval_projects/projects/<project>/releases/` | L (templates are tracked) |

## Sources that disagree with the code (at the time of writing)

| Source | What it says | What the code says | Which wins |
|---|---|---|---|
| `docs/guide/ekyc-ph.md`, Mode 1 | A plateau is three consecutive non-improving candidates | Above 95 percent exact, or at least 4 records with the last three each under 2 points and three distinct categories | The code |
| Older and newer docs on the PH category count | 11 plus one, 12, or 13 | The frozen set's own README and manifest are the data truth; the config files lag | Re-count and date it |
| `ocr_eval_mlflow/datasets/README.md` | A classification `versions/v1` path | The classification dataset folder has no versions | The folder |
| Notes written about the retired repository | Paths such as `forms/<form>/` and `config/unified/` | None of them exists in the current workspace | History only |
| `docs/guide/forms-datasets.md` | New versions are created "only by `dataset_version.py`" | The tool creates children only; a root comes from the scaffold plus hand placement | The tool's limit (gap) |

Retired material: the folder `archive_backup_OCR_eval` is history only; do not use its paths as current.

## How to re-verify a claim

1. Open the file in the table; read the function or the argparse block, not a summary of it.
2. For counts and versions, list the folder or run the read-only list command and write the date.
3. For a stop-rule or loader claim, call the real code on invented data in a scratch folder, as the recipe at the end of [[Appendix F: Workshop Exercise Answer Key]] does.
4. If a page and a file disagree, report the disagreement to the owner of the page; do not edit the file to match the page.

Related: [[Appendix E: Ownership and File Map]] | [[Appendix C: Command Reference]] | [[Home]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]
