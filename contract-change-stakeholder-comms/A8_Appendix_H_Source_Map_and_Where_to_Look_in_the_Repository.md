# Appendix H: Source Map and Where to Look in the Repository

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this appendix says where each fact of this package lives in the workspace, who owns that place, and whether the file is tracked in git or only on a local disk. Paths were checked at the time of writing; the repository wins when a path or a fact has moved. Read a file before you quote it. Never copy a document value, a ticket id, a job id, a comment or page id, a site name, a host name or an account id from the local folders into a page; this appendix names folders, not their contents. The service repository is independent: its paths are relative to `OCR_AWS/vision-document-ocr-service`, written as `SVC:` below.

---

## Legend

| Mark | Meaning |
|---|---|
| Tracked | In the workspace git repository (one branch, no remote unless the user adds one) |
| Template tracked, content local | The folder's contents are git-ignored; a README or `_templates/` folder is tracked |
| Local | Git-ignored, no history, not backed up by git; do not delete |
| Service repo | An independent repository with its own remote; change only on a fix or feature branch with the user's approval; not part of the workspace git |
| Docs only | Generated or written outside the repository (this package lives in `notion/`, which is not tracked) |

Owners (from `.github/copilot-instructions.md`): the service repository owns deployed pipeline code and JSON config; `ocr_eval_mlflow` runs experiments and owns forms, policies and bundles; `ocr_eval_projects` registers projects and keeps the bug-fix tooling and the case templates; `ocr_eval_workbench` snapshots, compares and reports; the user owns every consumer-facing decision.

## Map by chapter

| Chapter | What to read | Path | Status | Owner |
|---|---|---|---|---|
| 1 Why right values still get rejected | Scenario library: contract change, output actually correct | `ocr_eval_projects/projects/vision_document_ocr/cases/_templates/scenarios/S02_contract_change.md`, `S16_output_actually_correct.md` | Template tracked | `ocr_eval_projects` |
| 1 | Symptom-to-scenario table | `docs/guide/tickets-and-cases.md` | Tracked | Workspace docs |
| 2 Core idea | The shared rules on decisions, values and approvals | `.github/copilot-instructions.md` | Tracked | Workspace |
| 2 | The docstring that states the design | `SVC: app/pipeline/response_shape.py` | Service repo | Service |
| 3 Choosing the track | Triage table and Phase 0 contract line | `.github/agents/bu-bugfix.agent.md` (Phase 0) | Tracked | Workspace |
| 3 | The three tracks and the classify step | `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (`TRACKS`, `PHASE_STEPS`) | Tracked | `ocr_eval_projects` |
| 3 | Neighbouring scenarios: waiting for BU, feature request, LOW confidence, reopened, parity | `.../cases/_templates/scenarios/S07`, `S12`, `S17`, `S18`, `S25` (file names start with that id) | Template tracked | `ocr_eval_projects` |
| 4 Design options | Phase 0 contract line (options, blast radius, boundary preference) | `.github/agents/bu-bugfix.agent.md` | Tracked | Workspace |
| 4 | Where the confidence step converts values to text | `SVC: app/pipeline/features/confidence.py` (search `str(`) | Service repo | Service |
| 4 | A rejected alternative and its reasons, per form | `ocr_eval_projects/projects/vision_document_ocr/knowledge/forms/<form>.md` | Local | `ocr_eval_projects` |
| 5 Mechanics | The key | `SVC: app/pipeline/resources/feature_configs/<country>#<form>/*#general_genai_extraction.json` (`response_list_fields`) | Service repo | Service |
| 5 | Executor collects the names into metadata | `SVC: app/pipeline/executor.py` | Service repo | Service |
| 5 | The marker in the result object | `SVC: app/pipeline/context.py` (`to_dict`) | Service repo | Service |
| 5 | The worker stores the result | `SVC: app/worker/tasks.py` | Service repo | Service |
| 5 | The router shapes the stored result | `SVC: app/routers/ocr.py` (`check_result`) | Service repo | Service |
| 5 | The helper and its separator expression | `SVC: app/pipeline/response_shape.py` | Service repo | Service |
| 5 | The response schema (value typed as any value) | `SVC: app/schemas/ocr.py` (`FieldDetail`) | Service repo | Service |
| 5 | The scorer's copy of the separators | `ocr_eval_mlflow/src/ocr_eval_mlflow/evaluation/policies.py` | Tracked | `ocr_eval_mlflow` |
| 5 | Tests of the helper, the marker and the config | `SVC: tests/test_response_list_fields.py`, `tests/test_feature_config.py` | Service repo | Service |
| 5 and Appendix C | The shape probe | `ocr_eval_mlflow/scripts/run/api_result_shape_probe.py` | Tracked | `ocr_eval_mlflow` |
| 5 and Appendix C | The compare tool | `ocr_eval_projects/scripts/bugfix/list_contract_compare.py` | Tracked | `ocr_eval_projects` |
| 6 Decisions | Argument parser, deciders, replace-on-repeat | `ocr_eval_projects/scripts/bugfix/case.py`, `ocr_eval_projects/src/ocr_eval_projects/case_workflow.py` (`DECIDERS`, `add_decision`) | Tracked | `ocr_eval_projects` |
| 6 | What `validate` checks on the contract track | `case_workflow.py` (`validate_workflow`) | Tracked | `ocr_eval_projects` |
| 6 | The four keys and the expected-value levels | `.../scenarios/S02_contract_change.md`, `.github/agents/bu-bugfix.agent.md` (Phases 1 and 6); `ocr_eval_projects/src/ocr_eval_projects/cases.py` (`EXPECTED_VALUE_STATUS`) | Template tracked | `ocr_eval_projects` |
| 6 | The first reply of a session and "Stop and ask when" | `.github/agents/bu-bugfix.agent.md` | Tracked | Workspace |
| 7 Message set | Jira comment template and variants | `.../cases/_templates/evidence/jira_comment_draft.md` | Template tracked | `ocr_eval_projects` |
| 7 | BU message and manager email drafts | `.../evidence/bu_message_and_manager_email_draft.md` | Template tracked | `ocr_eval_projects` |
| 7 | The audit-evidence exception | `.../evidence/jira_comment_uat_audit.md`; `.github/agents/bu-bugfix.agent.md` (Phase 9); `docs/local-data-map.md` (rule 1) | Tracked and template tracked | Workspace |
| 7 | Field-names page procedure | `.../evidence/confluence_page_update.md`; agent Phase 5; the `confluence` key of the project profile | Template tracked; the profile is local | `ocr_eval_projects` |
| 7 | Status flow and gates | agent Phase 4 and Phase 8; `case_workflow.py` (`JIRA_STATUS_SEQUENCE`, `jira_gate`) | Tracked | Workspace |
| 7 | Correcting a published comment | `.../scenarios/S19_correct_published_record.md` | Template tracked | `ocr_eval_projects` |
| 8 Case studies | Parity proof, wording and matrix | `.../scenarios/S25_uat_regression_parity_proof.md`; `.../evidence/parity_proof_report.md` | Template tracked | `ocr_eval_projects` |
| 8 | Form-level stories (attempts, gotchas) | `ocr_eval_projects/projects/vision_document_ocr/knowledge/` | Local | `ocr_eval_projects` |
| 9 and Appendix F | Nothing from the repository: the data is invented. Read page 5 and page 7 for the mechanics and structures used | this package | Docs only | You |
| 10 Minimum version | The checklist steps the six rules map to | `case_workflow.py` (`PHASE_STEPS`); `docs/guide/tickets-and-cases.md` | Tracked | `ocr_eval_projects` |

## Local-only places and what to do with them

| Place | What it holds | Rule |
|---|---|---|
| `ocr_eval_projects/projects/vision_document_ocr/cases/<TICKET>/` | The case record, handoff and evidence of one ticket | Local; not published; do not read or quote a real case in a series page |
| `.../knowledge/` | Lessons per project and form | Local; written after each ticket; a source of leads, not proof; verify against code |
| `.../bugfix_profile.json` | Site, page and job-environment settings, including the field-names page mapping | Local; its example file is tracked; never copy identifiers |
| `.../deployments/`, `.../releases/` | Releases and their evidence | Template tracked, content local |
| `~/ocr_runtime/<project_id>/` | Runtime data and run outputs, including probe output | Outside git and the synced folder; holds document values; never publish |
| `/tmp/<ticket>_scratch/` | Scratch scripts and value notes | Disposable; never the case folder |

Where each index lives: `docs/local-data-map.md` explains every git-ignored folder; `.github/workspace-map.json` is the source of truth for folders and owners (markdown can be stale).

## How to verify a claim in five minutes

| Claim to check | Open | Look for |
|---|---|---|
| Removing the key reverts new jobs only | `SVC: app/routers/ocr.py` | The set of list fields is built from the stored result (`responseListFields`), not from the config |
| Confidence compares text | `SVC: app/pipeline/features/confidence.py` | `str(` on the primary and the validator value before the comparison |
| The validator checks only an empty decision list | `case_workflow.py`, `validate_workflow` | The contract-track rule that fires only when `p1_decisions` is done and the list is empty |
| The four keys are free text | `.../scenarios/S02_contract_change.md` | "names are free text" |
| The compare tool is tied to one form | `list_contract_compare.py`, `analyse_run` | The hard-coded pipeline subfolder |
| The two separator expressions | `response_shape.py` and `policies.py` | The comment "same separators"; search the tests for an equality check (none found at the time of writing) |
| A Jira comment ends with a fixed line | `.../evidence/jira_comment_draft.md` | "No status transition was made" |
| The audit exception is documented in the agent only | Agent Phase 9 against `.github/copilot-instructions.md` | The shared rules list "Jira comment" under ask-before and say never publish values in Jira |
| Meaning of the "transition field" | The agent text | It is named, not defined; ask the owner |

## Known gaps in this map

- The shared rules and the agent text word the Jira audit exception differently; both are cited so the reader sees the tension.
- Paths inside the service repository can move with a refactor; search for the symbol names given above if a path fails.
- Real case folders and the worked-example handoff named in the agent file were not read for this package.

---

Related: [[Appendix C: Command Reference]] | [[5. Mechanics: How a List Field Reaches the Consumer]] | [[6. Decisions to Record and Who Makes Them]] | [[Appendix D: Decision Catalogue]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
