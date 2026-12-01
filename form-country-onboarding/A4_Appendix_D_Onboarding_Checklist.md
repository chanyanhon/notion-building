# Appendix D: Onboarding Checklist

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Ownership and File Map]]

> AI reader note: use this checklist to answer "is this form or country onboarding done, and what proves it" and to plan the order of work. It has the thirteen lifecycle steps of page 3 (numbered 0 to 12). Each step has an owner, the artifact it leaves, the evidence that closes it and the command, where a command exists. Commands were read in the scripts' argument definitions at the time of writing (2026-11-27) and are listed in full in [[Appendix C: Command Reference]]; this page only names the shape. A command marked READ changes nothing; a command marked WRITES changes files, a registry or a journal. Rules marked [REPOSITORY RULE] come from code, tests or repository documents; steps and evidence marked [GUIDANCE] are advice of this series. A box is checked only when its evidence exists. Never put document values, job ids, ticket ids or account ids into the evidence column.

---

## How to read the checklist

| Column | Meaning |
|---|---|
| Owner | Who holds the artifact (page 3 and [[Appendix E: Ownership and File Map]]) |
| Artifact | The file or record the step leaves behind |
| Evidence | What you can show to close the step: a count, a hash, an exit code, a file name |
| Command | The verified command shape; `MLF` = `ocr_eval_mlflow`, `PRJ` = `ocr_eval_projects`, `WB` = `ocr_eval_workbench`, `SVC` = the service repository. Run MLF scripts from the `ocr_eval_mlflow` folder with `PYTHONPATH=src` and its virtual environment |

Do the steps in order. Steps 5 to 7 repeat as a loop; the loop ends by the stop rule of page 6. A step that has no tool is marked "manual": the evidence is then a note or a file you wrote.

## Overview

| # | Step | Owner | Artifact | Evidence in one line |
|---|---|---|---|---|
| 0 | Intake | User, MLF | Intake record, plan | Counts, hashes, confirmation source, decisions asked |
| 1 | Read the ground truth | MLF, WB | Audit output, schema sheet | Strict loader passes; audit saved |
| 2 | Scaffold | MLF | Registry entry, empty version folders, onboarding stub | Registry lists the form; folders exist |
| 3 | Draft bundle and policy | MLF | Draft bundle, policy sidecar | Manifest dry-run valid; policy reviewed |
| 4 | Sync project copy | PRJ, MLF | Project config copy | Sync check exit 0, with its coverage written down |
| 5 | Baseline run | MLF, WB | Run record, baseline number | One baseline with set size and denominator |
| 6 | Iterate, one lever at a time | MLF, WB | Journal records | One record per iteration; log shows the change |
| 7 | Stop or continue | MLF, user | Stop-rule decision | Code decision plus written human decision |
| 8 | Graduate if needed | MLF, then SVC | Second lane or segmented profile | Same-condition A/B; touch-point list done |
| 9 | Freeze and validate | MLF | Frozen version, release manifest | Verify passes; validation exits 0 |
| 10 | Register and pin | MLF, PRJ | Registry manifest, project copy, MLflow dataset | Hashes agree; pin written |
| 11 | Service side | Service owner | Pull request, approved pushes, real job | Both stores present; one real job succeeds |
| 12 | Record knowledge | PRJ, workspace | Knowledge file, map, catalog | Files updated the same day |

## Step 0: Intake

Owner: the user and the workspace. Artifact: the intake record and the onboarding plan ([[Appendix A: Templates]] 1 and 2).

- [ ] Scope written: form or forms, country, lanes. [GUIDANCE]
- [ ] Decisions that face the consumer asked and recorded (empty value, type change, behaviour for stored jobs, which branch continues); if the user was unavailable, the safer default is recorded as a default and listed as open. [REPOSITORY RULE: shared instructions]
- [ ] The fields the consuming team really uses asked for. [GUIDANCE]
- [ ] Source and approval recorded; no personal data outside the secure mount. [REPOSITORY RULE: dataset intake checklist]
- [ ] SHA-256 and size of every file recorded; duplicates checked by hash. [REPOSITORY RULE: intake checklist]
- [ ] Extension and real format checked; extensionless objects renamed by real format, never converted or re-encoded. [REPOSITORY RULE]
- [ ] Category or form assigned; a wrongly classified document is a classification case, not a ground-truth edit. [REPOSITORY RULE]
- [ ] Ground truth confirmed by the business unit or the owner; unknown cells stay empty; an expected blank is a valid value; no fake ground truth in a scored set. [REPOSITORY RULE]
- [ ] Counts only in chat, tickets and notes; no values. [REPOSITORY RULE]

Evidence: the intake record with counts and hashes. Command: none (manual; a checklist template exists in `MLF/datasets/_templates/intake_checklist.md`).

## Step 1: Read the real ground truth

Owner: MLF (data and loader), WB (audit tool). Artifact: audit output; schema derivation sheet ([[Appendix A: Templates]] 3).

- [ ] The file opens through the strict two-row loader: two header rows, unique keys, a `FileName` key, equal row lengths, at least one data row. [REPOSITORY RULE: loader, manifest loader]
- [ ] Metadata-only audit run and saved. READ.
- [ ] Constants, sparse columns, label-only columns and layout-exclusive fields listed. [GUIDANCE]
- [ ] The field-definition sheet's remarks column read for layout-exclusive fields. [GUIDANCE]
- [ ] Policy choices written: key map, skip list, name-field conventions; fields evaluated read after every change. [REPOSITORY RULE: a skipped column is never scored]
- [ ] If the file came from a spreadsheet: a converter step planned and its output re-read with the strict loader. [GUIDANCE]

Evidence: the loader reports no error; the audit file name; the schema sheet with the file name and the read date.
Command (READ): `ocr_eval_workbench/scripts/audit_gt.py --gt-csv <file> [--document-key FileName] [--expected-document <name> ...] [--required-field <key> ...]`. A PH workbook converter exists (`MLF/scripts/util/convert_ph_bu_ground_truth_xlsx.py`, WRITES a CSV); no current converter for a JP workbook was found at the time of writing.

## Step 2: Scaffold

Owner: MLF. Artifact: a registry entry, the version folders with `.gitkeep` files, an onboarding stub. [REPOSITORY RULE: scaffold code]

- [ ] Country passed explicitly (the default is `jp`). [REPOSITORY RULE: default in the code; page 5]
- [ ] Dataset family decided; the script cannot choose it (default `vision_document_ocr`), so a different family is created by hand or by extending the script. [REPOSITORY RULE: gap]
- [ ] Form name equals the deployed document type (renames break keys in several stores). [GUIDANCE, Case DD]
- [ ] The registry now lists the form; a duplicate form name or short name is rejected. [REPOSITORY RULE: scaffold, test]
- [ ] Written down: the scaffold returns a bundle path but does not write the bundle, a policy, a knowledge file or the project copy. [REPOSITORY RULE: gap]
- [ ] How the root version of the dataset starts (input, ground truth, lineage) agreed with the owner. [REPOSITORY RULE: gap; no tool creates a root version]

Evidence: the registry entry; the folder listing; the onboarding stub path.
Command (WRITES): `ocr_eval_mlflow/scripts/setup/init_form.py --form-name <f> --short-name <s> --dataset-name <d> --dataset-version <v> --profile-id <p> [--country <c>] [--bundle-filename <name>] [--documents-per-form N]`.

## Step 3: Draft the bundle and the policy

Owner: MLF. Artifact: a draft bundle and the policy sidecar in `MLF/config/policies/`.

- [ ] Manifest keys present: form name, profile id, ground-truth CSV, sample documents, schema fields, evaluation policy, hypothesis; sample documents exist. [REPOSITORY RULE: manifest loader]
- [ ] Schema field names unique and derived from the real key row. [REPOSITORY RULE and GUIDANCE]
- [ ] Draft bundle built from the manifest and its dry run valid. READ with `--dry-run`.
- [ ] Policy sidecar written (key map, skip list, name fields, thresholds, source bundle hash). By hand.
- [ ] Order for a new form written down: draft locally, deploy by pull request, then mirror (the bundle folder holds exact service bytes). [GUIDANCE; gap]
- [ ] Constants identified for pinning; layout-exclusive fields have a routing signal. [GUIDANCE, Cases DB, AI]

Evidence: the dry-run output (validity and profile id); the policy file path.
Commands: `ocr_eval_mlflow/scripts/run/onboard_json.py --manifest <file> --output-bundle <file> [--dry-run]` (WRITES the bundle unless `--dry-run`); `ocr_eval_mlflow/scripts/util/import_legacy_form.py` (WRITES a manifest; for an older form, with its required options in Appendix C).

## Step 4: Sync the project copy

Owner: PRJ holds the copy, MLF owns the originals. Artifact: `PRJ/projects/<project>/config/`.

- [ ] The sync check run, and what it covers written down: the JP project only; for another project nothing is checked. [REPOSITORY RULE: the script takes only `--write`; project and release are module constants]
- [ ] If the copy drifts, the owner's file is copied over it by `--write`; the write never deletes files. [REPOSITORY RULE: parity code]
- [ ] For a new country project: a drift decision recorded (hand check or not checked). [GUIDANCE]

Evidence: exit code and output of the check; the coverage sentence.
Commands: `ocr_eval_projects/scripts/sync_project_config.py` (READ); the same with `--write` (WRITES).

## Step 5: Baseline run

Owner: MLF runs, WB drives. Artifact: a run record and one baseline number.

- [ ] Explicit choices written in the plan and used in the command: country, dataset, project id, version, service repository. [GUIDANCE]
- [ ] `OCR_EVAL_PROJECT_ID` set before the run; for PH it must equal the PH project id (hard check). [REPOSITORY RULE]
- [ ] One document first (a smoke); a smoke is never approval. [REPOSITORY RULE]
- [ ] Then a small matrix or a controlled experiment with the same environment and the same document set. [REPOSITORY RULE: experiments guide]
- [ ] Set size and denominator written next to the baseline. [GUIDANCE]
- [ ] No experiment run inside the service repository. [REPOSITORY RULE]

Evidence: the run key; set size; baseline number; the effective country, bundle hash and model read from the run record. Commands: `ocr_eval_workbench/scripts/run_workflow.py smoke --input <path> [...]` (one document); `python -m ocr_eval_mlflow.experiments.ekyc_matrix ...` for PH (options in Appendix C). Both write run output under the runtime folder.

## Step 6: Iterate, one lever at a time

Owner: MLF (journal schema), WB (reading). Artifact: one journal record per iteration ([[Appendix A: Templates]] 5).

- [ ] The cause class named before the edit (prompt, schema, image preparation, provider or model, postprocess, ground truth, orchestration). [GUIDANCE]
- [ ] Deterministic levers considered before prompt wording. [GUIDANCE]
- [ ] Exactly one lever changed; one of the eight approach categories chosen honestly. [REPOSITORY RULE: allowed values]
- [ ] Every changed profile value found in the run log; if not, the record is void. [GUIDANCE, Case DC]
- [ ] Mismatches reopened against the source image before deciding which side is wrong. [GUIDANCE, Cases DA, DN]
- [ ] Same condition and same document set as the baseline; a candidate is compared with the worst baseline run. [REPOSITORY RULE: experiments and metrics guides]
- [ ] Record appended; the code fills the id, the delta and the decision. [REPOSITORY RULE]

Evidence: the journal file with the new record. Commands: `ocr_eval_mlflow/scripts/run/record_iteration.py --journal ... --form-name ... --label ... --hypothesis ... --exact-pct ... --approach-category ... --condition-run-key ... --baseline-run-key ...` (WRITES); `ocr_eval_workbench/scripts/read_iteration_journal.py --journal <file> --form-name <form>` (READ).

## Step 7: Stop or continue

Owner: MLF computes, the user decides. Artifact: the stop-rule decision record ([[Appendix A: Templates]] 6).

- [ ] The code decision read: stop above 95 percent exact; or at least 4 records, the last three each with a delta under 2 (negative counts) and three different categories. [REPOSITORY RULE: `convergence_decision` and its tests]
- [ ] If a document words the rule differently (the PH guide's "three consecutive non-improving candidates"), the code governs and the difference is reported. [REPOSITORY RULE]
- [ ] After a revert, the basis for the next step is written (previous record or best kept run). [GUIDANCE, Case DO]
- [ ] A stop below target hands the open items to an owner. [GUIDANCE]

Evidence: the record's decision field and the written decision. Command: none beyond Step 6; the decision is computed when the record is appended.

## Step 8: Graduate if needed

Owner: MLF configuration, then the service repository. Artifact: a segmented profile or a second lane.

- [ ] Same-condition A/B against the whole-document baseline; latency compared only under a recorded execution contract. [REPOSITORY RULE: experiments guide]
- [ ] Maintenance touch points listed before the change: bundle copy, bundle hash in the policy, source-freeze registration, test counts, project registry hash. [GUIDANCE, Case DE; the list comes from a local note and the exact test names were not verified]
- [ ] All three test suites and the sync check re-run after the config edit. [REPOSITORY RULE: finish-every-session routine]
- [ ] A copied profile diffed against the deployed one; production-only keys not dropped. [GUIDANCE, Case DF]

Evidence: the A/B run keys; the touch-point list with each item ticked; green checks.

## Step 9: Freeze and validate

Owner: MLF. Artifact: an immutable dataset version or an official release.

- [ ] A frozen version is never edited; corrections go to a child version with a recorded trigger, decision and confirmation. [REPOSITORY RULE]
- [ ] The version verified (UTF-8 with a byte-order mark for ground truth written by the tool). [REPOSITORY RULE]
- [ ] Freeze approved by the user (`--approved-by`). [REPOSITORY RULE: tool option]
- [ ] Release validation run with the right manifest, and what it covers written down: JP four-form by default; the cache path is checked under the JP dataset path. [REPOSITORY RULE]
- [ ] For a new form: the release builder's fixed four-form table does not list it; the gap is recorded. [REPOSITORY RULE: gap]

Evidence: verify output; exit code 0 of the validation (PASS); the frozen status in the manifest.
Commands: `ocr_eval_mlflow/scripts/datasets/dataset_version.py new|add-change|apply|verify|freeze|list|log --dataset-dir <family/country/dataset> ...` (`new`, `add-change`, `apply`, `freeze` WRITE; `verify`, `list`, `log` READ); `ocr_eval_mlflow/scripts/datasets/validate_release.py [--manifest <file>]` (READ).

## Step 10: Register and pin

Owner: MLF and PRJ. Artifact: the registry manifest, the project copy, a metadata-only MLflow dataset.

- [ ] The manifest in `MLF/dataset_registry/<dataset_id>/<release>/manifest.json`; the project copy agrees on documents and ground-truth hashes. [REPOSITORY RULE]
- [ ] Metadata-only MLflow registration. WRITES (to the tracking store).
- [ ] Plans pin `<dataset folder>:<version>`; the newest version is asked from the lineage chain, never from a name or a file time; the active version updated everywhere it is named. [REPOSITORY RULE and GUIDANCE, Case DP]
- [ ] For PH: the version listing commands used, and an older version run only with a recorded reason. [REPOSITORY RULE: loader and runner]

Evidence: matching hashes; the listing output; the pin in the plan. Commands: `ocr_eval_mlflow/scripts/datasets/register_mlflow_dataset.py --release-manifest <file> [--tracking-uri ...]` (WRITES); `python -m ocr_eval_mlflow.datasets.ph_release list|newer --pinned <v>|latest --from <v>` (READ).

## Step 11: Service side

Owner: the service owner. Artifact: a pull request in the service repository, approved pushes, one real job.

- [ ] Branch `fix/` or `feat/` from a freshly pulled `develop`; never committed on `develop` or `main`. [REPOSITORY RULE]
- [ ] Both stores present: the bundled profile and the feature config for the country and form; classification config if the form is classified. [REPOSITORY RULE and Case AJ]
- [ ] A database push is a separate, approved action; push and pull request only after approval. [REPOSITORY RULE]
- [ ] Mirror refreshed after the service file exists; the mirror test passes. [REPOSITORY RULE]
- [ ] One real job run and its result read (counts and field names, no values). [GUIDANCE, Case AJ]
- [ ] Release by the release agent, not by this checklist. [REPOSITORY RULE]
- [ ] For a cached configuration (PH): cold start forced and the served model verified before an arm counts. [REPOSITORY RULE and GUIDANCE, Case Q]

Evidence: the pull request exists (number kept out of shared text); the job's status; mirror check result. Command: `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --source-root <dir> --mirror-root <dir> --check|--write`. A passed checklist is not a release approval.

## Step 12: Record knowledge

Owner: PRJ (local), workspace (map and catalog). Artifact: the form's knowledge file and map updates.

- [ ] `PRJ/projects/<project>/knowledge/forms/<form>.md` written: facts, bugs faced, attempts, open questions; dated; newest first; superseded statements marked, not deleted. [REPOSITORY RULE: knowledge template]
- [ ] Lessons about tools go to `docs/lessons.md`, not to the form file. [REPOSITORY RULE]
- [ ] Folder or script added: workspace map updated (`last_verified`); scripts also the scripts catalog. [REPOSITORY RULE]
- [ ] Health checks run; commit with a message that says what and why; the pre-commit hook not bypassed. [REPOSITORY RULE]

Evidence: the updated files; check output. Commands (READ): `ocr_eval_projects/scripts/check_workspace_map.py`, `ocr_eval_projects/scripts/check_docs.py`, `ocr_eval_projects/scripts/bugfix/case.py validate`; the catalog is regenerated by `ocr_eval_projects/scripts/build_scripts_catalog.py` (WRITES).

## Classification add-on (when the work includes labels)

[REPOSITORY RULE] for the files and options; the order is [GUIDANCE].

- [ ] Labels first: the folder of a file is its label; `labels.csv` columns exactly `file, class_code, internal_code, source, ticket, sha256, added_date`.
- [ ] A dry run first, then the run, then the endpoint check after a deploy.
- [ ] For a new country: `--dataset-dir` and `--service-repo` passed; the defaults are JP.
- [ ] The environment table of the endpoint client read before a pass or fail is trusted (Case DR).
- [ ] Confusion metrics kept apart from field accuracy.

Commands: `ocr_eval_mlflow/scripts/run/run_classification.py [--dry-run] [--mlflow]` (writes run output); `ocr_eval_mlflow/scripts/run/classification_endpoint_check.py --env <dev|uat|prod> [--dry-run]` (submits documents unless `--dry-run`; production needs `--allow-prod`).

## When is a form "done"

There is no single repository test for "done". The honest sentence is a list [GUIDANCE]:
- the baseline and the last record are in the journal with set size and denominator;
- the stop decision is written, by a named person, with its reason;
- the dataset version is frozen and validated, and the registry and project copies agree;
- the service has both stores and one real job succeeded;
- the knowledge file says what is known and what is open;
- the page says what it does not cover, and no approval is claimed.

---

Related: [[3. The Onboarding Lifecycle and Who Owns Each Step]] | [[Appendix A: Templates]] | [[Appendix C: Command Reference]] | [[Appendix E: Ownership and File Map]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Ownership and File Map]]
