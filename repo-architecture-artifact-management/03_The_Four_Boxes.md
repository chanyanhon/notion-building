# 3. The Four Boxes

Navigation: Previous: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[Home]] | Next: [[4. The Artifact Catalogue]]

---

**Time:** 8 minutes.
**Say this:** "The workspace is four boxes with one job each, plus a documentation box and an archive. When you are unsure where something goes, ask which box's job it is. The answer is almost always obvious."

## The boxes at a glance

| Box | Folder | Job in one line |
|---|---|---|
| 1. Service layer | `OCR_AWS/` (two independent repositories) | Deployed pipeline code and production configuration |
| 2. Experiment layer | `ocr_eval_mlflow/` | Run experiments, track them, own editable evaluation config and datasets |
| 3. Project and case layer | `ocr_eval_projects/` | Register projects, hold tickets (cases), knowledge, releases, checkers and bug-fix tooling |
| 4. Analysis layer | `ocr_eval_workbench/` | Select runs, build snapshots, compare, report |
| Support | `docs/`, `.github/` | Rules, guides, workspace map, custom agents |
| Archive | `archive/`, `archive_backup_OCR_eval/` | History only; never part of any workflow |

`ocr_eval_mlflow`, `ocr_eval_projects`, `ocr_eval_workbench`, `docs` and `.github` share **one** git repository (the workspace repository). `OCR_AWS/` is outside it: each service repository has its own git history, its own branches and its own remote.

## What flows where

```mermaid
flowchart LR
  subgraph B1[Box 1 Service layer]
    SVC[Deployed code and profiles]
  end
  subgraph B2[Box 2 Experiment layer]
    MIR[Mirror of profiles]
    CFG[Editable config and datasets]
    RUN[Runners and MLflow runs]
  end
  subgraph B3[Box 3 Project and case layer]
    CP[Project config copies]
    CASE[Cases and knowledge]
    CHK[Checkers and tooling]
  end
  subgraph B4[Box 4 Analysis layer]
    SNAP[Snapshots and reports]
  end
  SVC -->|byte mirror| MIR
  CFG -->|sync script| CP
  CP --> RUN
  RUN -->|runs tagged by ticket and project| SNAP
  CASE --> SNAP
  CHK -.guards.-> CP
  CHK -.guards.-> MIR
```

Read the arrows as "this box supplies that box". There is no arrow from the analysis box to anything else: it reads and reports, it never writes back into config.

## Box 1: Service layer (`OCR_AWS/`)

| Question | Answer |
|---|---|
| Purpose | The deployed extraction and classification service and its production profiles |
| Owns | Original profiles and feature configs, service code, service tests |
| Never does | Experiments, experiment files, customer sample documents committed to git |
| Example artifact | A bundled profile for one form |
| Who changes it, how | The service owner, by pull request from a `fix/` or `feat/` branch cut from a freshly pulled `develop` |

One of the two repositories serves two markets; it is never edited without its own owner. The workspace repository does not track `OCR_AWS/` at all (the folder is git-ignored), so a mistake there cannot be "fixed" by a workspace commit.

## Box 2: Experiment layer (`ocr_eval_mlflow/`)

| Question | Answer |
|---|---|
| Purpose | Run A/B experiments on frozen datasets with MLflow tracking |
| Owns | `config/forms`, `config/policies`, `config/bundles` (editable owner), the byte mirror of service profiles, dataset versions and their ground-truth lineage, `dataset_registry` release manifests |
| Never does | Edit the original service profiles (it keeps a mirror), keep runtime data inside the repository, track customer inputs or ground-truth values in git |
| Example artifact | A dataset version folder with a tracked `lineage.json` and ignored `input/` and `ground_truth/` |
| Who changes it, how | Engineers, by commit to the workspace repository; dataset versions only through `scripts/datasets/dataset_version.py` |

Runtime data (the MLflow store, run outputs, caches) lives in `~/ocr_runtime/<project_id>/`, outside both the repository and the cloud-sync folder.

## Box 3: Project and case layer (`ocr_eval_projects/`)

| Question | Answer |
|---|---|
| Purpose | Hold everything specific to one project and one ticket, and guard consistency |
| Owns | Per-project `project.json`, config copies, the profile registry, `cases/` (one `case.json` and one `handoff.md` per ticket), `knowledge/`, `releases/`, `deployments/`, tooling in `scripts/bugfix`, and the checkers in `scripts/` |
| Never does | Run experiments (box 2 does), store customer values in `case.json` |
| Example artifact | A case record with a machine-checked phase checklist |
| Who changes it, how | The engineer or agent on the ticket, with `case.py` commands; checker scripts by reviewed commit |

Most of its folders are local only. The tracked part is code, templates, `README.md` files and sanitized `*.example.json` files.

## Box 4: Analysis layer (`ocr_eval_workbench/`)

| Question | Answer |
|---|---|
| Purpose | Turn runs into comparable snapshots and reports |
| Owns | Snapshots, comparisons, report builders, a dashboard |
| Never does | Keep a config copy of its own; it reads bundles and registry from the project layer |
| Example artifact | An immutable snapshot of selected runs |
| Who changes it, how | Engineers, by commit; generated output goes to the runtime folder, not into the repository |

## Support and archive

- `.github/copilot-instructions.md` holds the rules every agent loads; `.github/workspace-map.json` is the single source of truth for folder ownership; `.github/agents/` holds one file per role. `docs/` holds living documentation, reviewed within 30 days.
- `archive/` and `archive_backup_OCR_eval/` are history. They are git-ignored and registered in the map as archive.

## Why four boxes and not one repository

| Reason | Effect |
|---|---|
| Blast radius | A change to evaluation code cannot alter production config; production config changes only through the service repository's review |
| Ownership | Each box has a different owner and approval path |
| Independent git | Service repositories have their own remotes, branches and release rhythm; they must not be switched or rebased by a workspace command |
| Privacy | The box that handles customer-shaped data (datasets, cases) can be ignored by default, and the box that holds code can be shared |
| Replaceability | The analysis box can be rewritten without touching how runs are made |

## Example: where does this go?

| You want to... | Box | Folder |
|---|---|---|
| Change a prompt hint for a form | 2 (editable owner), then re-sync copies | `ocr_eval_mlflow/config/bundles/` |
| Record why a ticket was closed without a fix | 3 | `cases/<TICKET>/handoff.md` and the knowledge file |
| Compare two runs and make a report | 4 | `ocr_eval_workbench/` scripts; output in the runtime folder |
| Fix a defect in service code | 1 | A `fix/` branch in a worktree of the service repository |
| Note a tooling gotcha | Support | `docs/lessons.md` |

## Key takeaways

1. Four boxes, one job each: service, experiment, project and case, analysis; plus support and archive.
2. Only the service layer is a separate git repository; it is never edited from a workspace commit.
3. The experiment box owns editable config; the project box holds checked copies and the case records.
4. The analysis box has no config of its own and never writes back.
5. When unsure where something goes, ask which box's job it is.

---

Related: [[4. The Artifact Catalogue]] | [[6. Git Strategy for Two Kinds of Repositories]] | [[Appendix D: Artifact Catalogue Table]]

Navigation: Previous: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[Home]] | Next: [[4. The Artifact Catalogue]]
