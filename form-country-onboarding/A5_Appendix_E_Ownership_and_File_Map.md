# Appendix E: Ownership and File Map

Navigation: Previous: [[Appendix D: Onboarding Checklist]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]

> AI reader note: use this page to answer "where does this file live, who owns it, is it in git, and how may it change" for a form or country onboarding. Paths are relative to the workspace root and were checked against the file system and the workspace map at the time of writing (2026-11-27). `MLF` = `ocr_eval_mlflow`, `PRJ` = `ocr_eval_projects`, `WB` = `ocr_eval_workbench`, `SVC` = `OCR_AWS/vision-document-ocr-service`. Owner means the place whose copy is the source of truth, as the workspace map and the shared instructions state it; where the map and a README disagree, the code and the map win and the disagreement is named. Never write document values, job ids, ticket ids, account ids, table or bucket names, or host names into an answer built from this page.

---

## The ownership rule in four lines

[REPOSITORY RULE] (shared instructions and workspace map)
- The service repositories under `OCR_AWS/` own the deployed pipeline code and JSON config. They change by pull request only. No experiment and no experiment file lives there. Never edit the eKYC service (`OCR_AWS/ekyc_id_card_ocr`) without its owner: it serves more than one country.
- `MLF` runs experiments, owns `config/{forms,policies,bundles}` and mirrors the service's profiles byte for byte.
- `PRJ` registers projects, keeps config copies (checked by the sync tool), bug-fix profiles and tooling; its cases, knowledge, releases and deployments are local only, with tracked templates.
- `WB` snapshots, compares, analyses and reports; it has no config of its own. `archive_backup_OCR_eval` is history only.

```mermaid
flowchart LR
  SVC[Service repository: deployed profiles and feature configs] -->|mirror sync| MLF[MLF config: mirrors, forms, policies]
  MLF -->|sync check, JP project only| PRJ[PRJ project folder: copies, profiles, local knowledge]
  MLF -->|datasets and manifests| REL[Releases: registry manifest and project copy]
  WB[WB: audit, run, record, read] --> MLF
  PRJ --> REL
```

Direction matters: for a deployed form the service is the source and MLF mirrors it; for a draft form the first draft is local and reaches the service by pull request (guidance, page 3).

## Which folder for which step

| Step (page 3) | Primary folder | Owner | Git |
|---|---|---|---|
| 0 Intake | `MLF/datasets/_templates/` (checklist), the dataset version's `input/` and `ground_truth/` | MLF (data), user | Templates tracked; `input/` and `ground_truth/` git-ignored |
| 1 Read the ground truth | `WB/scripts/audit_gt.py` with `WB/src/ocr_eval_workbench/gt_audit.py`; loader in `MLF/src/ocr_eval_mlflow/evaluation/ground_truth.py` | WB (audit), MLF (loader) | Tracked |
| 2 Scaffold | `MLF/scripts/setup/init_form.py`, `MLF/src/ocr_eval_mlflow/onboarding/scaffold.py`, `MLF/config/forms/registry.json` | MLF | Tracked |
| 3 Draft bundle and policy | `MLF/scripts/util/import_legacy_form.py`, `MLF/scripts/run/onboard_json.py`, `MLF/config/bundles/`, `MLF/config/policies/` | MLF | Tracked |
| 4 Sync project copy | `PRJ/scripts/sync_project_config.py`, `PRJ/src/ocr_eval_projects/parity.py`, `PRJ/projects/<project>/config/` | PRJ copy, MLF owner | Tracked |
| 5 Baseline run | `WB/scripts/run_workflow.py`, `MLF/src/ocr_eval_mlflow/experiments/`, runtime under `~/ocr_runtime/<project_id>/` | MLF runs, WB drives | Code tracked; runtime outside the repository |
| 6 Iterate | `MLF/scripts/run/record_iteration.py`, `WB/scripts/record_iteration.py`, `WB/scripts/read_iteration_journal.py`, `MLF/src/ocr_eval_mlflow/onboarding/iteration.py` | MLF (schema), WB (reading) | Code tracked; the journal file is where you put it (local knowledge or case folder) |
| 7 Stop or continue | `convergence_decision` in `iteration.py` | MLF | Tracked |
| 8 Graduate | `MLF/config/bundles/`, `MLF/config/policies/`, `MLF/migration/source_freeze.json`, then the service repository | MLF, then SVC | Tracked; service by pull request |
| 9 Freeze and validate | `MLF/scripts/datasets/dataset_version.py`, `MLF/scripts/datasets/validate_release.py`, `MLF/scripts/datasets/create_official_four_form_release.py` | MLF | Tracked code; version data git-ignored |
| 10 Register and pin | `MLF/dataset_registry/<dataset_id>/<release>/manifest.json`, `PRJ/projects/<project>/releases/`, `MLF/scripts/datasets/register_mlflow_dataset.py` | MLF, PRJ | Registry tracked; project `releases/` local only |
| 11 Service side | `SVC/app/pipeline/resources/{bundled_profiles,feature_configs,classification}` | The service owner | Independent repository, its own remote |
| 12 Record knowledge | `PRJ/projects/<project>/knowledge/` (templates in `docs/templates/knowledge/`), `.github/workspace-map.json`, `docs/guide/scripts-catalog.md` | PRJ (local), workspace | Knowledge local; map and catalog tracked |

## Files of one form, by name

For a JP form called `<form>` with a dataset folder `<dataset>`. The first column is the file; the others tell who changes it and whether it is in git.

| File or folder | Holds | Owner | In git? | How it changes |
|---|---|---|---|---|
| `MLF/config/forms/registry.json` | The form registry: form name, short name, dataset name, default bundle, documents per form, country | MLF | Yes | Written by the scaffold (a duplicate name is rejected) or by hand |
| `MLF/config/forms/onboarding/<form>.json` | The onboarding stub the scaffold writes (empty sample documents and schema fields, default evaluation block) | MLF | Yes when it exists | Written by the scaffold; the folder does not exist until a form has been scaffolded (not present at the time of writing) |
| `MLF/config/bundles/<form>.<profile>.unified.json` | The bundle: the exact service source JSON, byte for byte | The service (source), MLF (copy) | Yes | After the service file exists, by the mirror sync; the scaffold names the file but does not write it |
| `MLF/config/policies/<form>.v2.json` | The evaluation policy sidecar: key map, skip list, name fields, thresholds, source bundle hash, overrides | MLF | Yes | By hand; a changed bundle needs its hash updated here |
| `MLF/config/bundled_profiles/`, `MLF/config/feature_configs/` | Byte mirrors of the service's deployed profiles and feature configs | The service | Yes | `MLF/scripts/util/sync_ocr_aws_config_mirror.py`; guarded by a test that compares bytes |
| `MLF/migration/source_freeze.json` | The registered bundle count and hashes (touched when a second lane is added) | MLF | Yes | By hand, with test counts (Case DE) |
| `MLF/datasets/vision_document_ocr/jp/<dataset>/versions/<version>/` | The version's `input/`, `ground_truth/`, `lineage.json`, `mlflow_dataset_manifest.json`, README, changelog | MLF | Manifests and lineage are not ignored; `input/` and `ground_truth/` are git-ignored | New versions only by `dataset_version.py` (children only); the first version by hand after the scaffold (gap) |
| `MLF/datasets/<family>/<country>/<dataset>/bu_reported_cases`, `discovered_cases`, `synthetic_cases` | BU cases, discovered cases, synthetic cases (names as in the JP request-form dataset at the time of writing) | MLF | Snapshots and ledgers yes; discovered cases local only | By the case tool and the dataset tool |
| `MLF/dataset_registry/ocr_forms_four/<release>/manifest.json` | The official four-form release record (JP) | MLF | Yes | By the release builder; checked by `validate_release.py` |
| `PRJ/projects/vision_document_ocr/config/{bundles,forms,policies,workbench}` | The project's copies of the above, and the profile registry owned by the project | PRJ (copy), MLF (owner of forms, policies, bundles) | Yes | `sync_project_config.py --write`; it never deletes |
| `PRJ/projects/vision_document_ocr/releases/` | The project's release copies (manifest, ground-truth map, descriptor, changelog) | PRJ | No (templates tracked) | By hand from the templates; must agree with the registry on documents and hashes |
| `PRJ/projects/vision_document_ocr/knowledge/forms/<form>.md` | Facts, bugs faced, attempts, open questions (four sections) | PRJ | No | By hand, after every session; stale entries are marked, not deleted |
| `PRJ/projects/vision_document_ocr/bugfix_profile.json` and `bugfix_profile.example.json` | Company identifiers and gates (local file) and the sanitised tracked copy | PRJ | Example yes, real file no | Copy the example, fill the placeholders |
| `SVC/app/pipeline/resources/bundled_profiles/` and `feature_configs/` | The deployed profile and the per-country-and-form feature config | The service owner | Yes, in the service repository | Pull request from a `fix/` or `feat/` branch off a freshly pulled `develop` |
| `SVC/app/pipeline/resources/classification/` | The classification profile and the forward-forms config | The service owner | Yes, in the service repository | Pull request; the form name must match the document type |

## Files of a country project (PH as the worked structure)

| File or folder | Holds | Owner | In git? |
|---|---|---|---|
| `PRJ/projects/ekyc_id_card_ph/project.json`, `README.md`, `bugfix_profile.example.json` | Project context (country, lanes, classification, namespace), the readme, the sanitised profile | PRJ | Yes |
| `PRJ/projects/ekyc_id_card_ph/config/` (`bundles/README.md`, `categories.json`, `forms/registry.json`, `policies/README.md`, `service_document_types.json`, `workbench/`) | No local bundle on purpose; categories and forms lists (they lag the dataset README; see below) | PRJ | Yes |
| `PRJ/projects/ekyc_id_card_ph/{cases,knowledge,prompt_iteration,migrations,data}` | Local work (tracked READMEs and templates only) | PRJ | No |
| `MLF/config/policies/ph_id_card.v2.json` | The PH policy: metadata skip columns, per-category applicability, plugin name | MLF | Yes |
| `MLF/src/ocr_eval_mlflow/evaluation/ph_ekyc.py` | The PH scoring plugin | MLF | Yes |
| `MLF/datasets/ekyc_id_card/ph/id_card/versions/<version>/` | `input/<CATEGORY>/`, the ground-truth file, `source_mapping.csv`, `release_manifest.json` | MLF | The release manifest and README are not ignored (checked with git); `source_mapping.csv`, the ground-truth file and `input/` are git-ignored |
| `MLF/src/ocr_eval_mlflow/datasets/ph_release.py` | The fail-closed loader and the version-chain commands | MLF | Yes |
| `MLF/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` | The PH matrix runner with the project-id check | MLF | Yes |
| `OCR_AWS/ekyc_id_card_ocr/` | The deployed eKYC service, with its configuration in a CDK app-config folder; the model and prompt live there | The service owner (shared across countries) | Independent repository |

Two disagreements to know (at the time of writing): the PH category count differs between the dataset README and the project's category file and registry (page 7: the sources disagree; re-count), and the datasets README still describes a classification `versions/` folder that does not exist (the folder wins).

## Local-only and outside the repository

[REPOSITORY RULE] (`docs/local-data-map.md`). Ignored does not mean backed up: ignored folders have no git history, so do not delete them and keep a separate copy of what you need to survive a disk loss.

| Location | Holds | Note |
|---|---|---|
| `PRJ/projects/<project>/{cases,deployments,knowledge,releases,migrations,prompt_iteration,data}` | Tickets, releases, lessons, prompt iterations, images | Tracked README or `_templates/` explains each |
| `MLF/datasets/**/{input,ground_truth,predictions,selected_inputs,archive}` and csv, xlsx, zip files | Customer data | Never committed |
| `PRJ/projects/*/bugfix_profile.json` | Company identifiers | The example is tracked |
| `MLF/config/env/endpoints.local.json` | Endpoint per environment | The example is tracked |
| `~/ocr_runtime/<project_id>/` | MLflow store and artifacts, runs, reports, catalogs | Set `OCR_EVAL_PROJECT_ID` first; never open the SQLite file directly |
| `/tmp/<ticket>_scratch/` | Scratch scripts and value notes | Disposable; copy results you need into the evidence folder |
| `OCR_AWS/`, `archive/`, `archive_backup_OCR_eval/`, `notion/`, `docs/archive/` | Independent repositories, history, this series | Not part of the workspace repository |

## Git rules per place

[REPOSITORY RULE] (shared instructions)

| Place | Branch rule | Push and review |
|---|---|---|
| Workspace repository (`MLF`, `PRJ`, `WB`, `docs`, `.github`) | One branch, `main`; start with a clean `git status`; commit at milestones; never amend or rewrite history; tag before anything destructive | No push without approval; no remote unless the user adds one |
| Each `OCR_AWS/*` repository | Only on a `fix/` or `feat/` branch from a freshly pulled `develop`; never commit on `develop` or `main`; leave the repository on `develop` at session end | Push and pull requests only after approval |
| Ignored folders | No history | Do not delete; never stash, restore, reset or clean work you did not create |

Asked before: push, pull request create or abandon, a database write, a deploy, a delete, a ticket comment or status change, an email, loading or unloading a scheduler. [REPOSITORY RULE]

## Where a new file goes (decision table)

[GUIDANCE]

| You have... | Put it in | Not in |
|---|---|---|
| A new form's schema, policy, bundle draft | `MLF/config/` | The service repository (until the pull request) |
| An experiment script or a run | `MLF/scripts/` or `WB/scripts/`, runtime under `~/ocr_runtime/` | `OCR_AWS/` |
| A new dataset version | The dataset tool (children), or by hand for a first version | An edit of a frozen version |
| A lesson about this form | `PRJ/projects/<project>/knowledge/forms/<form>.md` | `docs/` (tool lessons go to `docs/lessons.md`) |
| A ticket's progress | The case folder's record and hand-off note | `docs/README.md` |
| A scratch script or value dump | `/tmp/<ticket>_scratch/` | The case's `data/` folder (original and one-row ground truth only) |
| A new folder or script | Update `.github/workspace-map.json` and the scripts catalog | Anywhere unlisted |

---

Related: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix D: Onboarding Checklist]] | [[Appendix F: Workshop Exercise Answer Key]] | [[Appendix H: Source Map and Where to Look in the Repository]]

Navigation: Previous: [[Appendix D: Onboarding Checklist]] | [[Home]] | Next: [[Appendix F: Workshop Exercise Answer Key]]
