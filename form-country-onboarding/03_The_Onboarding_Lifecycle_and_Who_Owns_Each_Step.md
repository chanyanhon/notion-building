# 3. The Onboarding Lifecycle and Who Owns Each Step

Navigation: Previous: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[Home]] | Next: [[4. Ground Truth and Schema Derivation]]

---

**Time:** 5 minutes.
**Say this:** "Onboarding is thirteen steps with three kinds of owner: the evaluation repository, the project folder, and the service repository. The evaluation side can run most of it by itself. The service side moves only by pull request, and the last mile has gaps that no tool closes today. Know which step is yours before you start."

## The steps

Steps are numbered 0 to 12, thirteen in all. "Tool" means a script exists in the workspace; "manual" means the step is done by hand or by a document. Paths are relative to the workspace root. `MLF` is the evaluation repository folder, `PRJ` the project registry folder, `WB` the workbench folder and `SVC` the service repository folder.

| # | Step | What happens | Owner of the artifact | Tool or manual |
|---|---|---|---|---|
| 0 | Intake | Scope (form, country, lanes); documents through an approved channel; hash, duplicate, extension and category checks; ground truth confirmed; consumer-facing decisions asked of the user | The user and the workspace | Manual, with a checklist template in the dataset templates folder |
| 1 | Read the real ground truth | Open the file, list the columns, find constants, empty columns and layout-exclusive fields; metadata-only audit | MLF (data), WB (audit tool) | Tool: `ocr_eval_workbench/scripts/audit_gt.py` |
| 2 | Scaffold | Register the form; create the empty version folders; write an onboarding stub | MLF | Tool: `ocr_eval_mlflow/scripts/setup/init_form.py` |
| 3 | Draft bundle and policy | Convert a legacy form or draft from a manifest; write the policy sidecar | MLF | Tools: `import_legacy_form.py`, `onboard_json.py`; the policy file by hand |
| 4 | Sync the project copy | Copy forms, policies and bundles into the project folder; check drift | PRJ (copy), MLF (owner) | Tool: `ocr_eval_projects/scripts/sync_project_config.py` (JP project only, page 5) |
| 5 | Baseline run | One-document smoke, then a matrix or controlled experiment | MLF runs, WB drives | Tools: `ocr_eval_workbench/scripts/run_workflow.py smoke`, the matrix runners |
| 6 | Iterate, one lever at a time | Record each iteration | MLF (schema), WB (reading) | Tools: `record_iteration.py`, `read_iteration_journal.py` |
| 7 | Stop or continue | The code computes the decision per record | MLF | Computed inside the record step |
| 8 | Graduate if needed | Whole-document to segmented profile, or add a second lane | MLF config, then SVC | Manual, same-condition A/B |
| 9 | Freeze and validate | A new immutable dataset version, or an official release; validate | MLF | Tools: `dataset_version.py`, `validate_release.py` (limits below) |
| 10 | Register and pin | Release manifest, project copy, metadata-only MLflow registration; plans pin `<dataset folder>:<version>` | MLF and PRJ | Tool: `register_mlflow_dataset.py`; copies by hand |
| 11 | Service side | Bundled profile, feature configs and classification config by pull request; database push separate and approved; release through the release agent | The service owner | Manual, by pull request |
| 12 | Record knowledge | Per-form knowledge file; workspace map and scripts catalog when folders or scripts were added | PRJ (local only) | Manual, with templates |

## The flow

```mermaid
flowchart TD
  I[0 Intake] --> G[1 Read ground truth]
  G --> S[2 Scaffold]
  S --> D[3 Draft bundle and policy]
  D --> Y[4 Sync project copy]
  Y --> B[5 Baseline run]
  B --> L[6 Iterate]
  L --> C{7 Stop rule}
  C -->|continue| L
  C -->|stop| H[8 Graduate if needed]
  H --> F[9 Freeze and validate]
  F --> P[10 Register and pin]
  P --> V[11 Service side by pull request]
  V --> K[12 Record knowledge]
```

## Three owners, three kinds of change

| Owner | Holds | How it changes | Git |
|---|---|---|---|
| Evaluation repository | Form registry, policies, bundle copies, datasets, release manifests, the scaffold and iteration code | Commits on the workspace branch; mirrors of the service files refreshed by a sync script | Workspace repository, one branch, no remote unless the user adds one |
| Project folder | Project file, config copies, bug-fix profile example; local cases, knowledge, releases, deployments | Copies checked by the sync tool; local files written by hand | Tracked templates; the local folders are git-ignored and have no history |
| Service repository | The deployed profiles, feature configs, classification config | Pull request from a `fix/` or `feat/` branch off a freshly pulled `develop`; never directly on `develop` | Independent repository with its own remote |

The shared rules add: experiments are never run inside the service repository, and a push, a database write or a deploy is asked before it is done.

## Where the lifecycle has gaps

These are known tool limits, not rules. Plan around them.

| Gap | What it means | What to do |
|---|---|---|
| The scaffold returns a bundle path but does not write the bundle | After `init_form.py` the bundle file does not exist | Draft the bundle (step 3), then deploy it by pull request, then refresh the mirror (guidance: draft locally, deploy by pull request, then mirror; the bundle README says the folder holds exact service bytes, so the order matters) |
| The scaffold cannot choose the dataset family | It scaffolds under the default family; the eKYC family cannot be selected with the script | Create the eKYC-style folders by hand or extend the script |
| No tool creates the root version of a new dataset | The dataset tool only creates children of an existing version | Place input and ground truth by hand in the scaffold's first version; ask the owner how its lineage starts |
| Sync and release tools are bound to one project and four JP forms | A green sync check says nothing about a new country project | Treat drift for a new project as a separate decision |
| Adding a second lane touches more than the mirror | Bundle copy, bundle hash in the policy, source-freeze registration, test counts, project registry hash (Case DE) | List these touch points before you graduate |
| The service has two stores for a form | A pushed profile without its feature config fails on the first job (Case AJ) | Push both and run one real job |

## Renames and identity

The form name is an identity used in many places: the registry, policy file names, feature-config keys, classification document types. Two forms in this workspace were renamed to match the deployed document type. In one, the old database keys were deleted after the new ones were pushed (a clean cutover, no aliases) (Case DD). Rename once, then search for the old name everywhere.

## Key takeaways

1. Thirteen steps, numbered 0 to 12; the evaluation side runs most of them, the service side moves only by pull request.
2. Three owners: the evaluation repository, the project folder (local files have no git history), the service repository.
3. Know the tool gaps: no bundle written by the scaffold, no dataset family option, no root dataset version tool, project-bound sync and release checks.
4. A form needs both service stores before it is called deployable (Case AJ).
5. Graduating to a second lane has a maintenance checklist; write it down before you start (Case DE).

---

Related: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[4. Ground Truth and Schema Derivation]] | [[Appendix D: Onboarding Checklist]] | [[Appendix E: Ownership and File Map]]

Navigation: Previous: [[2. Core Idea: Ground Truth First, Then Schema, Then Levers]] | [[Home]] | Next: [[4. Ground Truth and Schema Derivation]]
