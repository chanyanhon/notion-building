# 7. Privacy by Layout

Navigation: Previous: [[6. Git Strategy for Two Kinds of Repositories]] | [[Home]] | Next: [[8. Case Studies: Incidents That Shaped the Layout]]

---

**Time:** 7 minutes.
**Say this:** "We do not rely on people remembering what is private. The folder layout decides. Real files are ignored, templates are tracked, and the things that must be traceable are stored as counts, hashes and IDs. If a path is ignored, it is private by construction."

## The rule in one line

Code, configuration, templates, manifests and hashes are tracked. Everything else lives locally. Customer or patient values never go to git, tickets, pull requests, knowledge files or docs.

## Tracked versus local

| Kind of artifact | Tracked in git | Local only (git-ignored) |
|---|---|---|
| Code and tests | All three experiment-side packages | Caches, virtual environments |
| Configuration | Forms, policies, bundles, the byte mirror, project copies | The real environment files, the local endpoints file |
| Datasets | Manifests, ledgers (hashes, counts, parent chain), templates | Inputs, ground truth, predictions, raw pages, archives, spreadsheets |
| Ticket work | Case templates and the scenario guide | Every case folder: checklist, handoff, evidence |
| Knowledge | Templates (kept outside the knowledge folder) | The knowledge files for each project and form |
| Releases and deployments | Templates only | The release and deployment folders |
| Company identifiers (account ids, hosts, page ids, SSO profile names) | A sanitized `*.example.json` next to the real file | The real `bugfix_profile.json`, the local endpoints file |
| Runs and reports | Nothing | The runtime folder outside the repository |
| Secrets | `.env.example` files | `.env` and `.env.*` files |
| Other repositories, archives, this documentation series | Nothing | Ignored by the workspace repository |

`docs/local-data-map.md` is the index. Each ignored folder has a tracked `README.md` or `_templates/` folder that explains it.

## Templates tracked, real files ignored

The trick is the ignore pattern. Ignore the **contents** of a folder, then re-include the guide and the templates:

```text
ocr_eval_projects/projects/*/cases/*
!ocr_eval_projects/projects/*/cases/README.md
!ocr_eval_projects/projects/*/cases/_templates/
```

Why `cases/*` and not `cases/`: git cannot re-include a file when its parent folder itself is ignored. With `folder/*` the folder stays visible to git, so the `README.md` and `_templates/` exceptions work. The same pattern is used for migrations, prompt iterations and releases. Deployments ignore each release subfolder (`deployments/*/`) and re-include `deployments/_templates/`. Datasets ignore by kind (`input/`, `ground_truth/`, `predictions/`, `*.csv`, `*.xlsx`, `*.zip`) and then re-include `datasets/_templates/`.

Two details worth copying:

- The knowledge templates live in `docs/templates/knowledge/`, **outside** the knowledge folder, because the docs linter date-checks every file inside the knowledge folder.
- Confirm a rule with `git check-ignore -v <path>` and preview what would be added with `git add -n .`.

## Why runtime lives outside the repository

Runs, the experiment-tracking store, caches, reports and snapshots live under `~/ocr_runtime/<project_id>/`, and `OCR_EVAL_PROJECT_ID` selects the project. Three reasons, in order of how much the documentation supports them:

1. **Customer data and run outputs must not sit where git commands act.** The security notes say: runtime data lives outside the workspace.
2. **The workspace moved out of a cloud-synced folder** after the sync service wrote old file versions over newer ones (page 8). Runtime data, which holds customer inputs and databases, is not placed in any synced folder either.
3. **The experiment store is a database file.** The rule is never to open it directly but through the tracking client or the viewer; keeping it outside the repository removes the temptation to commit it (database files are also ignored by pattern).

Per-ticket scratch goes to `/tmp/<ticket>_scratch/` or to the runtime folder and is disposable once numbers are copied into the case evidence.

## What tracked files may contain

| Allowed in tracked files | Not allowed |
|---|---|
| Counts and percentages | Document values, patient or customer data |
| Hashes of documents and versions | Customer file names (one superseded manifest of customer file names is kept local for that reason) |
| Field names | Ticket labels and job ids in documentation (they belong in the local case handoff) |
| Run ids (also fine in local records) | Account ids, host names, page ids, tokens, keys |
| Folder and script names | Raw predictions, screenshots, images |

A dataset manifest lists hashes of documents, not the documents. A ground-truth correction is recorded in the ledger as an operation, a source description, a row count and a hash; the corrected values stay in the ignored `ground_truth/sources/` folder. That is how "we can prove what changed" and "nothing private is in git" hold together.

The documentation has an internal difference you should know about: the data map says run ids and job ids are "fine anywhere", while the shared rules say job ids do not belong in tracked documentation or agent files. Practical reading: **local records may hold them; tracked files should not.**

## The one approved place for values

There is a single approved place where customer values may appear: the **audit comment** drafted in the last phase of a release, and written to the ticketing system, never to git. Local, restricted-audience report packages can also include approved values; the report tool has an option to redact them for a wider audience. The rule for everything else is the same: counts, hashes, field names and IDs.

## Secrets and company identifiers

- Environment files hold secrets. `.env` and `.env.*` are ignored; `!.env.example` re-includes the template. Examples sit next to the real files (`ocr_eval_mlflow/.env.example` and another for the eKYC environment).
- Company identifiers sit in `bugfix_profile.json` and `ocr_eval_mlflow/config/env/endpoints.local.json`. Tracked copies (`bugfix_profile.example.json`, `endpoints.example.json`) hold `<placeholders>`. Tests use fake values from `conftest.py`.
- A template is copied, then the copy is filled in. The template itself stays placeholders only.

## Pre-publish scan

Before the first push of any repository, scan **all tracked files, not only new ones**, for:

- ticket labels and the names of tickets inside file names (the docs linter rejects ticket-like **file names** in `docs/`, but it does not scan file content);
- cloud account ids, internal host names, job UUIDs, ticketing and wiki page ids, personal e-mail addresses.

Then remember that history counts. If sensitive files were ever tracked, a clean first commit with the old history kept as a bundle **outside** the repository is safer than deleting files in a later commit. Removing a remote locally does not unpublish anything: set the hosted repository to private or delete it. The scan is a manual step today; there is no automated content scanner in the hook.

```mermaid
flowchart LR
  subgraph Local[Local only]
    IN[Inputs, ground truth, predictions]
    CASE[Cases, evidence, knowledge, releases]
    RT[Runtime folder: runs, tracking store]
    ENV[.env, real profile, endpoints file]
  end
  subgraph Tracked[Tracked in git]
    CODE[Code and tests]
    CFG[Config and mirror]
    TPL[Templates and examples]
    MAN[Manifests: hashes, counts, ledgers]
  end
  IN -->|hash and count| MAN
  CASE -->|template shapes| TPL
  ENV -->|placeholders| TPL
  RT -. never copied .-> Tracked
  MAN --> SCAN{Pre-publish scan}
  CODE --> SCAN
  CFG --> SCAN
  TPL --> SCAN
```

## Practical checklist

1. Is the new folder in the map, with a git value of tracked, ignored or mixed?
2. If it holds real data, does the ignore rule use `folder/*` plus re-includes for the guide and templates?
3. Does `git check-ignore -v <path>` confirm it, and does `git add -n .` show only what you expect?
4. Is there a tracked template or README that explains the folder?
5. Do manifests and ledgers hold hashes and counts only?
6. Is every secret and company identifier in an ignored file with a tracked example?
7. Does runtime output go outside the repository and outside any synced folder?
8. Did you copy only structured results (counts, field names, ids) into the case evidence?
9. Before a first push: did you scan all tracked files and the history?
10. Does the user know that ignored folders have no backup (page 8)?

## Key takeaways

1. Privacy is a property of the layout: ignored path means private path.
2. Ignore contents (`folder/*`), re-include the guide and templates, and verify with `git check-ignore -v`.
3. Tracked files hold counts, hashes, field names and IDs; values stay in ignored folders or in one approved place.
4. Runtime data and secrets live outside the repository, and the workspace lives outside a synced folder.
5. Scan tracked files and history before the first push; today that scan is manual.

---

Related: [[3. The Four Boxes]] | [[4. The Artifact Catalogue]] | [[8. Case Studies: Incidents That Shaped the Layout]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[6. Git Strategy for Two Kinds of Repositories]] | [[Home]] | Next: [[8. Case Studies: Incidents That Shaped the Layout]]
