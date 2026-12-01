# Appendix C: Tool and Command Index

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Lesson Catalogue]]

> AI reader note: this page is a pointer table, not a command reference. For each of the eleven other packages of the series it names the main tools and commands and the page that documents them. It adds no command, option or script of its own: every option named here appears in the cited Appendix C of that package, and you must use that page for the full syntax, options, exit codes and outputs. This anthology package has no tool or script. Every path was checked with `test -e` from the workspace root at the time of writing; the release kit scripts of the release package could not be checked (see "Not verified"). Nothing was run to write this page. Never run a command that writes to a cloud store, a git remote, a ticket system or a shared folder "to see what happens": read the effect column first. If a tool is not on this page, say it is not documented here and open the cited package.

---

## How to read this page

Paths are relative to the workspace root. Each package documents its own tools in a page titled "Appendix C: Command Reference"; the pointer names the package and that page. Effects are the effects stated in the cited page.

| Mark | Meaning |
|---|---|
| Read-only | Reads files or the cloud and prints; writes nothing except where the entry says so |
| Writes local | Writes a local folder, a case record, a run folder or tracking data under the runtime folder; no shared system changes |
| Calls models | Sends requests to a model or a deployed service; costs money and time |
| WRITES shared | Changes shared state: a config table, a pull request, a git remote |
| Never run by the agent | The cited package says the user runs it (production writes); the assistant may only prepare and verify read-only |

Commands that read the cloud need a valid login that the user opens; never skip a failed login silently and never switch off certificate checking. Environment names are DEV, UAT and PROD.

## Quick view: the commands that change shared state

| Tool | Path | Effect | Who runs it, per the cited package |
|---|---|---|---|
| Profile push | `OCR_AWS/vision-document-ocr-service/scripts/init_dynamodb.py` | WRITES shared unless run with its dry-run option | The user. Never run by the agent for PROD; for DEV and UAT only after the approvals of the bug-fix procedure |
| Feature-config push | `OCR_AWS/vision-document-ocr-service/scripts/init_feature_config.py` | WRITES shared unless run with its dry-run option | Same as above |
| Release kit push and restore (`04_push_config.sh`, `06_rollback.sh`) | local to each release; not in the workspace | WRITES shared (typed confirmation words) | The user; the release agent's hook denies the agent. Never run by the agent |
| Deployment test | `OCR_AWS/vision-document-ocr-service/scripts/test_deployment.py` | Creates real jobs on the environment | The user; against PROD only for an exact, approved run. Never run by the agent for PROD |
| Pull-request script | `ocr_eval_projects/scripts/bugfix/open_pr.py` | Writes shared only with its confirm option; otherwise a dry run | Ask the user first |
| Ground-truth freeze | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` (freeze) | Writes local ledgers; needs the user's approval | The user approves; the other writing subcommands also ask |
| Git hooks | `ocr_eval_projects/scripts/install_git_hooks.sh` | Writes into the git hooks folder | The user, once per clone |

## 1. Repository Architecture and Artifact Management

Package "Repository Architecture and Artifact Management", page "Appendix C: Command Reference". Method page: "5. One Source of Truth and Drift Checks". Demo: `repo-architecture-artifact-management/artifact_map_demo/tools/run_health_checks.py`.

| Tool | Path | Effect |
|---|---|---|
| Project config copy check | `ocr_eval_projects/scripts/sync_project_config.py` | Read-only; its write option overwrites drifted copies |
| Service config mirror check | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` | Read-only with its check option; a write option exists |
| Workspace map check | `ocr_eval_projects/scripts/check_workspace_map.py` | Read-only |
| Docs freshness check | `ocr_eval_projects/scripts/check_docs.py` | Read-only |
| Case records check | `ocr_eval_projects/scripts/bugfix/case.py` (validate) | Read-only |
| Dataset ledger check | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` (verify) | Read-only |
| Service worktrees | `ocr_eval_projects/scripts/bugfix/service_worktree.py` | Show is read-only; add and remove write git state |
| Commit-time check | `ocr_eval_projects/scripts/install_git_hooks.sh` | Writes the hook |

## 2. Confidence and Review Economics

Package "Confidence and Review Economics", page "Appendix C: Command Reference". Method page: "7. Changing Confidence Safely". Workflow guide: `docs/guide/uat-confidence.md`. Demo: `confidence-and-review-economics/confidence_economics_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Capture a UAT confidence snapshot | `ocr_eval_mlflow/scripts/uat/capture_snapshot.py` | Reads the UAT job table; writes a snapshot folder |
| Validate a snapshot | `ocr_eval_mlflow/scripts/uat/validate_snapshot.py` | Reads the snapshot folder |
| Build a review queue | `ocr_eval_mlflow/scripts/uat/build_review_queue.py` | Writes local |
| Analyse UAT confidence | `ocr_eval_mlflow/scripts/uat/analyze_uat_confidence.py` | Reads the cloud table; writes an output folder (called by the capture script) |
| Repeat a condition | `ocr_eval_mlflow/scripts/run/repeat_condition.py` | Calls models; writes run folders and tracking data |
| Run primary and validator bundles | `ocr_eval_mlflow/scripts/run/run_json_confidence.py` | Calls models; writes local; its dry-run option only writes a plan |
| Measure disagreement between repeats | `ocr_eval_mlflow/scripts/run/run_variance.py` | Writes local |
| Check the absolute gates | `ocr_eval_mlflow/scripts/mlflow/aggregate_condition.py` | Writes a summary and a tracking run |

## 3. Extraction Pipeline Patterns

Package "Extraction Pipeline Patterns", page "Appendix C: Command Reference". Method pages: "7. The Escalation Loop: Seeing What the Model Sees" and "2. Core Idea: Pull the Cheapest Lever First and Measure Every Document". Demo: `extraction-pipeline-patterns/lever_simulator_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Field diagnostic probe | `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` | Writes a local folder outside the workspace repository; calls models; its raw file holds document values |
| Smoke matrix | `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` | A dry run writes a plan; a real run calls a model or endpoint |
| Deployed config comparison | `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py` | Read-only |
| Deployed profile check | `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py` | Read-only with its compare-local option |
| Profile structure check | `OCR_AWS/vision-document-ocr-service/scripts/validate_all_profiles.py` | Read-only |
| Bundle audits | `ocr_eval_mlflow/scripts/audit/validate_bundles.py`, `ocr_eval_mlflow/scripts/audit/validate_feature_config_profiles.py` | Read-only audits |

## 4. Config and Release Governance

Package "Config and Release Governance", page "Appendix C: Command Reference". Method pages: "6. Pushing Config Safely: Backup, Dry-Run, Read-Back" and "4. The Three Environments and the Promotion Path". Demo: `config-release-governance/release_gate_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Promotion check, develop to UAT | `ocr_eval_projects/scripts/bugfix/uat_promote_check.py` | Read-only (it fetches from the remote unless told not to) |
| Config backup and diff | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | Backup reads both config tables and writes local files; diff reads local files |
| Profile push | `OCR_AWS/vision-document-ocr-service/scripts/init_dynamodb.py` | WRITES shared; see the quick view |
| Feature-config push | `OCR_AWS/vision-document-ocr-service/scripts/init_feature_config.py` | WRITES shared; see the quick view |
| Deployed profile check | `OCR_AWS/vision-document-ocr-service/scripts/check_dynamodb.py` | Read-only |
| Deployed config comparison | `OCR_AWS/vision-document-ocr-service/scripts/compare_deployed_config.py` | Read-only |
| Deployment test | `OCR_AWS/vision-document-ocr-service/scripts/test_deployment.py` | Creates real jobs; the user runs it |
| Pull-request script | `ocr_eval_projects/scripts/bugfix/open_pr.py` | Dry run by default; writes with its confirm option |
| Release kit, steps 02 to 06 | local to each release | Not in the workspace; the page restates the release agent's text. Push and restore: never run by the agent |

## 5. Observability and Incident Triage

Package "Observability and Incident Triage", page "Appendix C: Command Reference". Method page: "4. The Triage Procedure from Job ID to Track". Demo: `observability-incident-triage/trace_triage_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Trace one job | `ocr_eval_projects/scripts/bugfix/trace_job.py` | Reads logs; writes a local events file; with its result option also reads one job record and writes a private scratch file with document values |
| Config snapshot | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | Backup writes local files; diff reads local files |
| App config snapshot | `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | Reads the app config; writes local files |
| Served-model check | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` | Read-only; evidence file only with a ticket option |
| Record the triage | `ocr_eval_projects/scripts/bugfix/case.py` (update, step) | Writes the local case record |

## 6. AI Agent Harness Governance

Package "AI Agent Harness Governance", page "Appendix C: Command Reference". Method pages: "4. The Checklist as a State Machine" and "5. Hooks, Approvals and Privacy Rules". Demo: `ai-agent-harness-governance/mini_harness_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| Checklist and record | `ocr_eval_projects/scripts/bugfix/case.py` (next, step, plan, decide, validate) | next and validate are read-only; step, plan and decide write the local case record |
| Agent hook script | `ocr_eval_projects/scripts/hooks/agent_hooks.py` | Asks or denies before a tool call; a guard rail, not a security boundary |
| Commit-time check | `ocr_eval_projects/scripts/install_git_hooks.sh` | Writes the hook; the user runs it once per clone |
| Docs and agent-file check | `ocr_eval_projects/scripts/check_docs.py` | Read-only |
| Workspace map check | `ocr_eval_projects/scripts/check_workspace_map.py` | Read-only |
| Project config copy check | `ocr_eval_projects/scripts/sync_project_config.py` | Read-only |
| The agents themselves | `.github/agents/bu-bugfix.agent.md`, `.github/agents/uat-to-prod-deploy.agent.md`, `.github/agents/workspace-guide.agent.md` | Agent definitions (text), shared rules in `.github/copilot-instructions.md` |

## 7. Model, Cost and Latency Playbook

Package "Model, Cost and Latency Playbook", page "Appendix C: Command Reference". Method page: "5. Evaluating a Model Change". Demo: `model-cost-latency-playbook/model_selection_demo/tools/run_demo.py`.

| Tool | Path | Effect |
|---|---|---|
| 2x2 model arms | `ocr_eval_mlflow/scripts/run/run_factor_matrix.py` | Its dry-run option writes local plans; its execute option calls models and writes tracking data |
| Matrix runner | `ocr_eval_mlflow/scripts/run/run_smoke_matrix.py` | Calls models; writes local files and tracking data |
| Primary plus validator run | `ocr_eval_mlflow/scripts/run/run_json_confidence.py` | Calls models; writes local |
| PH model arm | `ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/ekyc_matrix.py` | Its dry-run option prints a plan; a real run calls the deployed service |
| Served-model check | `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py` | Read-only |
| Config snapshot | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | Backup writes local files; diff reads local files |
| App config snapshot | `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py` | Writes local; reads the app config |
| Pair complementarity | `ocr_eval_workbench/scripts/build_pair_complementarity.py` | Writes one local file |

## 8. Form and Country Onboarding

Package "Form and Country Onboarding", page "Appendix C: Command Reference". Method page: "3. The Onboarding Lifecycle and Who Owns Each Step". This package has a workshop, not a demo.

| Tool | Path | Effect |
|---|---|---|
| Ground-truth shape audit | `ocr_eval_workbench/scripts/audit_gt.py` | Read-only; prints no cell values |
| Register a form | `ocr_eval_mlflow/scripts/setup/init_form.py` | Writes local |
| Draft a bundle from a manifest | `ocr_eval_mlflow/scripts/run/onboard_json.py` | Dry run is read-only; otherwise writes the bundle |
| Import an old-repository form | `ocr_eval_mlflow/scripts/util/import_legacy_form.py` | Writes local |
| Convert a PH ground-truth workbook | `ocr_eval_mlflow/scripts/util/convert_ph_bu_ground_truth_xlsx.py` | Writes local |
| One-document smoke | `ocr_eval_workbench/scripts/run_workflow.py` | Calls a service or model; writes run output |
| Iteration journal | `ocr_eval_mlflow/scripts/run/record_iteration.py`, `ocr_eval_workbench/scripts/read_iteration_journal.py` | Record writes the journal; read is read-only |
| Dataset versions | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` | List, log and verify are read-only; the rest write local ledgers |
| Release validation | `ocr_eval_mlflow/scripts/datasets/validate_release.py` | Read-only |
| Register a release in MLflow | `ocr_eval_mlflow/scripts/datasets/register_mlflow_dataset.py` | Writes a tracking run |
| Classification | `ocr_eval_mlflow/scripts/run/run_classification.py`, `ocr_eval_mlflow/scripts/run/classification_endpoint_check.py` | See the cited page |
| PH release lookup | `ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/ph_release.py` | Read-only (list, newer, latest) |

## 9. Contract Changes and Stakeholder Communication

Package "Contract Changes and Stakeholder Communication", page "Appendix C: Command Reference". Method pages: "6. Decisions to Record and Who Makes Them" and "5. Mechanics: How a List Field Reaches the Consumer". This package has a workshop, not a demo.

| Tool | Path | Effect |
|---|---|---|
| Case record and decisions | `ocr_eval_projects/scripts/bugfix/case.py` (next, decide, plan, update, step, validate) | next and validate read; the rest write the local case record |
| Response-shape probe | `ocr_eval_mlflow/scripts/run/api_result_shape_probe.py` | Reads an input folder; writes one output file with document values; touches no real job store |
| Baseline against candidate | `ocr_eval_projects/scripts/bugfix/list_contract_compare.py` | Reads inputs; writes two files in its output folder |
| Other scripts named in the agent text | `ocr_eval_projects/scripts/bugfix/trace_job.py`, `ocr_eval_projects/scripts/bugfix/uat_promote_check.py`, `ocr_eval_projects/scripts/bugfix/config_snapshot.py`, `ocr_eval_projects/scripts/bugfix/open_pr.py`, `ocr_eval_projects/scripts/bugfix/service_worktree.py`, `ocr_eval_projects/scripts/bugfix/ticket_runs_summary.py` | The cited page says its options were not re-read; use the packages on triage, release and the bug-fix workflow |

## 10. BU Bugfix Workflow

Package "BU Bugfix Workflow", page "Appendix C: Command Reference". Method page: "3. The Ticket Lifecycle". Its Appendix C documents the demo tool only: `bu-bugfix-jira-workflow/bugfix_workflow_demo/tools/case.py` (changes nothing outside the demo folder). The production counterpart is `ocr_eval_projects/scripts/bugfix/case.py`, documented in the Appendix C of the agent harness package and of the contract package.

## 11. Trustworthy Evaluation

Package "Trustworthy Evaluation", page "Appendix C: Command Reference". Method pages: "4. Ground Truth Governance" and "6. The Experiment Protocol". Demo: `ocr-eval-trust-framework/eval_trust_demo/tools/abgate.py` (with `ledger.py` and `synth.py` in the same folder).

| Tool | Path | Effect |
|---|---|---|
| Ground-truth versions | `ocr_eval_mlflow/scripts/datasets/dataset_version.py` | List, log and verify are read-only; new, add-change, apply and freeze write local ledgers and each asks the user; never edit ground truth by hand |
| Ticket and BU pack | `ocr_eval_projects/scripts/bugfix/case.py` (decide, plan, promote) | Writes the local case record and the regression pack |
| Release validation | `ocr_eval_mlflow/scripts/datasets/validate_release.py` | Read-only |
| Ground-truth shape audit | `ocr_eval_workbench/scripts/audit_gt.py` | Read-only |
| Field diagnostic probe | `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py` | See the extraction package entry above |
| Project config copy check | `ocr_eval_projects/scripts/sync_project_config.py` | Read-only |

## Where the series documents its method for each tool group

| You want to | Package and page |
|---|---|
| Keep copies equal and the layout honest | Package "Repository Architecture and Artifact Management", page "5. One Source of Truth and Drift Checks" |
| Backup, dry run and read-back before a push | Package "Config and Release Governance", page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back" |
| Trace a job and collect the four artifacts | Package "Observability and Incident Triage", page "4. The Triage Procedure from Job ID to Track" |
| Keep an agent on the checklist | Package "AI Agent Harness Governance", page "4. The Checklist as a State Machine" |
| Prove a model change | Package "Model, Cost and Latency Playbook", page "5. Evaluating a Model Change" |
| Version the ground truth | Package "Trustworthy Evaluation", page "4. Ground Truth Governance" |
| Record who decided a contract choice | Package "Contract Changes and Stakeholder Communication", page "6. Decisions to Record and Who Makes Them" |

The lessons these tools serve are in [[Appendix D: Lesson Catalogue]]; the checklists that say when to run them are in [[Appendix E: Decision Checklists]].

## Not verified

- The release kit scripts of the release package are local to each release and are not in the workspace; their names and behaviour are the release agent's description as restated in the cited page.
- No tool on this page was run to write it; the effects are those stated in the cited Appendix C pages and, for the options named here, were found in the scripts' sources (the check was a text search, not a run).
- Demo commands were not re-run here; the demo entry files exist at the paths given.
- Counts, option lists and exit codes are deliberately not repeated: they change, and the cited page is the reference.
