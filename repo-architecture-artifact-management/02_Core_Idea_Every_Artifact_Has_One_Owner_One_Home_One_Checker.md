# 2. Core Idea: Every Artifact Has One Owner, One Home and One Checker

Navigation: Previous: [[1. Why a Multi-Component Repo Feels Overwhelming]] | [[Home]] | Next: [[3. The Four Boxes]]

---

**Time:** 5 minutes.
**Say this:** "For every file that matters we can answer three questions in one line: who decides what is true, where the original lives, and which script would tell us if a copy is wrong. If we cannot answer all three, that file is a risk."

## The idea

An **artifact** is anything we produce or depend on: a profile, a dataset version, a case record, a document, a script, a rule. Each artifact gets a triple.

| Part | Question it answers | Example |
|---|---|---|
| Owner | Who decides what is true, and who approves a change? | The service team owns the deployed profile; the experiment package owns the editable evaluation config |
| Home | Where does the one original live? | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/bundled_profiles/` |
| Checker | What proves that every copy still equals the original? | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py --check` |

If a triple is incomplete, the artifact is either unowned (nobody fixes it), homeless (found in many places) or unchecked (drift stays invisible).

## The three rules

1. **One source of truth.** Every fact has one home. Other places link to it, or hold a derived copy.
2. **Derived copies are checked, not trusted.** A copy is allowed (offline runs, reproducibility) only if a script compares it to the original and fails loudly.
3. **Private stays local; only hashes, counts and IDs are tracked.** Customer values never enter git. The repository tracks code, config, templates and manifests. A manifest says "this document has this hash", never "this is the document".

Rules 1 and 2 are the subject of pages 3 and 5. Rule 3 is the subject of page 7.

## Worked example: one deployed profile and all its copies

The service repository holds a profile that production uses. Follow it through the workspace.

| Step | Where | What it is | Who changes it | Checker |
|---|---|---|---|---|
| 1 | `OCR_AWS/vision-document-ocr-service/app/pipeline/resources/bundled_profiles/` | The original (the deployed pipeline profile) | The service owner, by pull request only | The service repository's own tests and review |
| 2 | `ocr_eval_mlflow/config/bundled_profiles/` | A byte-for-byte mirror, about two dozen files | Nobody by hand; `sync_ocr_aws_config_mirror.py --write` copies it | `--check` of the same script, and `tests/test_ocr_aws_config_mirror.py` |
| 3 | `ocr_eval_mlflow/config/bundles/` | Evaluation bundles (overlays and policies kept apart from the mirror on purpose) | The experiment package owner | Reviewed with the experiment code |
| 4 | `ocr_eval_projects/projects/<project>/config/bundles/` | A project copy for reproducibility and offline runs | Nobody by hand; `sync_project_config.py --write` overwrites it | `sync_project_config.py` (default is check) |
| 5 | `ocr_eval_projects/projects/<project>/config/workbench/profile_registry.json` | A registry that stores a hash of each project bundle | The project | `registry_drift` inside `sync_project_config.py` |
| 6 | The service's runtime table in the cloud | The copy the running service reads | Pushed by a script, only after approval | A read-back diff after the push |

Two details matter.

- The mirror (step 2) and the evaluation bundles (step 3) are **different artifacts** that sit in the same package. The mirror holds the deployed shape. The bundles hold evaluation overlays. The mirror's own README says it is kept apart so provenance can tell source files from overlays.
- The project copy checker is wired to one project at the time of writing (the Japanese document project). The other project does not have the same copy pairs. Know the scope of a checker before you trust its PASS.

```mermaid
flowchart TD
  S[Original: service repo profile] -->|sync script write| M[Mirror in experiment package]
  M -. byte compare test .-> S
  E[Editable owner: forms, policies, bundles] -->|sync_project_config write| P[Project copy]
  P -. drift check .-> E
  P --> R[Registry with bundle hash]
  R -. registry check .-> P
  S -->|approved push script| D[Runtime table]
```

Solid arrows mean "copied from". Dotted arrows mean "checked against". Every solid arrow has a dotted arrow beside it.

## What "owner" means in practice

The owner is not the person who last touched the file. It is the role whose approval is required. Two examples from this workspace:

- The original profiles belong to the service repository. The workspace owns the **copies**. Changes reach the original only through a pull request in that repository.
- The identity-card service repository serves two markets. It is never edited without its own owner, because a change would reach both.

## Counter-example: a missing checker

A dataset version was pinned by name in a profile, a README, a guide and a constants file. Nobody owned the "which version is current" fact. When a new frozen version appeared, the four places went stale one by one, and regression runs used an older ground truth for weeks. The fix made the version chain itself the owner (a `lineage.json` ledger per version, queried by `dataset_version.py list`), and added a rule to grep for the old name after a new version. The lesson: a fact with many hand-edited homes will drift.

## Key takeaways

1. Give every artifact an owner, a home and a checker. If one is missing, write it down as a known gap.
2. A copy is fine; an unchecked copy is not.
3. Mirror files are never edited by hand: you change the original and re-sync.
4. Know what a checker covers. A PASS only speaks about the pairs the script compares.
5. Private values stay local; tracked files hold only hashes, counts, IDs and field names.

---

Related: [[3. The Four Boxes]] | [[5. One Source of Truth and Drift Checks]] | [[Appendix A: Templates]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[1. Why a Multi-Component Repo Feels Overwhelming]] | [[Home]] | Next: [[3. The Four Boxes]]
