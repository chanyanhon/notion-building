# 1. Why a Multi-Component Repo Feels Overwhelming

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]]

---

**Time:** 3 minutes.
**Say this:** "If this workspace feels complicated, you are not slow. It really has many moving parts. The problem is not the number of parts. The problem is that, without a rule, you cannot tell which part owns which file."

## The honest count

Open the workspace root and count what you can see (at the time of writing, 2026-11-26):

| Kind | Count | Examples |
|---|---|---|
| Tracked packages in one workspace repository | 3 | `ocr_eval_mlflow` (runs experiments), `ocr_eval_projects` (projects, cases, checkers), `ocr_eval_workbench` (snapshots and reports) |
| Independent service repositories | 2 | `OCR_AWS/vision-document-ocr-service`, `OCR_AWS/ekyc_id_card_ocr` |
| Tracked support folders | 2 | `docs`, `.github` |
| Registered projects | 2 | a Japanese document project and a Philippine ID card project |
| Custom agents | 3 | a read-only guide, a bug-fix agent, a UAT-to-production release agent |
| Guide pages for workflows | 10 | `docs/guide/` |
| Ticket scenarios with templates | 25 | `ocr_eval_projects/projects/<project>/cases/_templates/` |
| Folders that exist on disk but are not in git | many | cases, knowledge, releases, deployments, dataset inputs, runtime data, `archive*`, `notion` |

Add three places outside the repository: the runtime folder `~/ocr_runtime/<project_id>/`, scratch folders in `/tmp`, and a secure mount for source documents. A newcomer sees all of these at once.

## The ten questions every newcomer asks

1. Where is the truth for a deployed profile?
2. Can I run an experiment in this folder?
3. What do I commit, and what do I never commit?
4. Why is my case folder not in git?
5. Which copy of this config do I edit?
6. Which dataset version is the newest?
7. Why do I have two checkouts of the service repository?
8. Where do my notes about this ticket go?
9. Who owns this file, and who must approve a change?
10. How do I know the documentation is still true?

Every one of these is a question about **ownership and location**. None is about OCR. That is why the layout needs a theory and not just a folder listing.

## What the confusion costs

These are real incidents, told without names or numbers that identify a customer. Page 8 tells the full stories.

| Symptom | What it cost | Page that explains the rule |
|---|---|---|
| A cloud-sync folder wrote old file versions over newer ones | Committed refactors appeared reversed on disk; time lost to false conflicts | [[8. Case Studies: Incidents That Shaped the Layout]] |
| The same profile existed in several places and one was older | A byte-for-byte mirror test failed for reasons nobody could explain at first | [[5. One Source of Truth and Drift Checks]] |
| Dataset version pins were stale in four places | Regression runs used an old ground truth for weeks | [[5. One Source of Truth and Drift Checks]] |
| A real key was committed in a test config | A rotation and an access review, because git history keeps everything | [[7. Privacy by Layout]] |
| A full test suite quietly talked to a real cloud account | 69 test failures that nobody understood, caused by one exported environment variable | [[8. Case Studies: Incidents That Shaped the Layout]] |
| `git stash` or `git clean` was considered while private data sat in ignored folders | A risk of unrecoverable loss, because ignored folders have no history | [[6. Git Strategy for Two Kinds of Repositories]] |

## A picture of the problem

```mermaid
flowchart LR
  Q[A newcomer with a question] --> A{Is the answer in a file?}
  A -->|yes| B[Which of the many copies?]
  A -->|no| C[Which folder should it live in?]
  B --> D[No rule: guess]
  C --> D
  D --> E[Silent drift, leaks, lost work]
```

The rest of this document replaces "guess" with "look it up": a short theory (page 2), four boxes (page 3), a catalogue (page 4), and checkers (page 5).

## A concrete example: one innocent edit

An engineer wants to change a hint for one field of a form. Without a rule, the file looks like this to them:

- a profile file in the service repository (what runs in production),
- a byte copy of that profile in the experiment package,
- an evaluation bundle with a similar name in the same package,
- a project copy of that bundle,
- a registry entry that stores a hash of the project copy.

Which one do they edit? With the rules in this document the answer is fixed: the evaluation bundle has one editable owner, the mirror is never edited by hand, the project copy is overwritten by a sync script, and the registry hash is checked. Page 2 follows this exact chain.

## Key takeaways

1. The workspace has many parts on purpose: separate owners, separate blast radius, separate git histories.
2. The ten newcomer questions are all about ownership and location, not about OCR.
3. Past incidents (sync overwrite, drift, stale pins, a committed key, test contamination) each came from a missing owner, home or checker.
4. The cure is a small, repeatable theory, not a bigger folder listing.

---

Related: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]] | [[3. The Four Boxes]] | [[Appendix B: Glossary and FAQ]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Artifact Has One Owner, One Home and One Checker]]
