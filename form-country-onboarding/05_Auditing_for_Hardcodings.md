# 5. Auditing for Hardcodings

Navigation: Previous: [[4. Ground Truth and Schema Derivation]] | [[Home]] | Next: [[6. Iteration, Journals and the Stop Rule]]

---

**Time:** 6 minutes.
**Say this:** "Every tool in this workspace was written for the first project, and some still carry its names. Before you trust a green check or a 0.0 delta on a new form or country, ask what the tool assumed. The audit is a list of places where a default can silently pick the wrong world."

## What a hardcoding is

A hardcoding is a value that a tool uses without being told: a country, a dataset family, a project id, a default manifest, a file pattern. It is harmless while there is one project. With a second form or country, it produces a result that looks valid and answers the wrong question.

## Classes to audit

Series guidance: the classes are general. The current examples below were read in the code at the time of writing.

| Class | Question | Typical symptom |
|---|---|---|
| Country default | Does every command pass the country, or does it fall back to a default? | A run reads the first country's feature config |
| Dataset family and folder | Is the folder under the right family and country? | The scaffold creates folders where the loader does not look |
| Project constant | Does the tool take a project argument, or is the project a module constant? | A check passes because it checked another project |
| Release tooling | Does it cover the new form, or a fixed list of forms? | "Release valid" without the new form |
| Form assumptions | Does any code assume one form's model, file type or prompt file? | A crash on the first run of the new form |
| Dead parameter | Does the changed profile value reach the active path? | A 0.0 point change (Case DC) |
| Identity and keys | Is the form name equal to the deployed document type, and used consistently? | A renamed form with stale keys (Case DD) |
| Harness parity | Does the harness feed the model what production feeds it? | Scores that production does not reproduce (Case AU) |
| Generated narratives | Does a report carry wording from the first form? | A deck with another form's field names |

## Current defaults in the workspace

Read in the code at the time of writing. Files change; re-run the search in step 1 of the audit below.

| Where | What is assumed |
|---|---|
| Form registry definition (`config/forms.py`) | `country` defaults to `jp`, both in the dataclass and when loading a registry entry |
| Scaffold and `init_form.py` | `country` defaults to `jp`; the scaffold has a dataset-family parameter (default `vision_document_ocr`) that the script never passes, so the script cannot scaffold an eKYC-family dataset |
| Matrix runner (`experiments/matrix.py`) | With `--project-config`, the country comes from the project file unless `--country` is given; without it, the default is `jp` |
| Feature-config reader and the local service lane | `country` defaults to `jp`; the feature-config key therefore reads as the JP key unless you pass the country |
| Classification runner (`run_classification.py`) | The default dataset is the JP classification folder and the default service repository is the service checkout in this workspace; `--dataset-dir` and `--service-repo` override them |
| Sync check (`sync_project_config.py`) | Takes only `--write`; the project id and the release id are module constants in the parity module. Some parity functions (`registry_drift`, `release_manifest_paths`) accept a project argument, but the command line passes none, so it checks one project and one release |
| Release validation (`validate_release.py`) | The default manifest is the JP four-form release; it checks that source folders start under the JP dataset path |
| Official release builder | A fixed form-to-source table (imported from a freeze helper); the release id and paths have defaults; the dataset id is a literal |
| PH dataset loader (`datasets/ph_release.py`) | Knows its own manifest schema and the fixed dataset name `id_card` |

The PH runner is the opposite case, deliberately strict: it refuses to start unless the environment variable for the project id equals the PH project id, and it requires an explicit dataset version ("never latest").

## How to audit a new form or country

1. Search for the defaults before the first run: search the source folders for the literal country code and for the project id and release id constants. The list above is a starting point, not a complete one.
2. Pass every choice explicitly: country, dataset family, project id, dataset version, service repository. Write the command line in the case or plan.
3. Check the effective value, not the intention. After a run, find the country, profile, bundle hash and model in the run's recorded manifest or log.
4. For every profile parameter you change, find the new value in the run log (Case DC). If you cannot, the change did not take effect, and the result says nothing about it.
5. Check what each green check covers. A sync check that passes covers the project its constant names. A release validation covers the forms it lists.
6. Compare the harness input with the deployed input: image size, resolution, file handling (Case AU).
7. Read the first generated report for wording from another form.

## Worked mini-audit (SIMULATION)

An invented new country "X" with two ID card types, served by an HTTP service.

| Step | Command shape | Hidden assumption | Fix |
|---|---|---|---|
| Scaffold the form | `init_form.py` with the form options | Family `vision_document_ocr`, country `jp` unless `--country` is given | Pass `--country`; create the family folders by hand if the script cannot |
| Run the matrix | The experiment runner without `--country` | Country becomes `jp` | Pass the country on every run |
| Check config | `sync_project_config.py` prints PASS | It covers the JP project only | State in the case that drift for project X is not checked |
| Release check | `validate_release.py` with defaults | JP four-form manifest | Use a manifest option or write a loader for the new layout |
| Parameter change | A resolution value changed, delta 0.0 | The active path may not read it | Find the value in the log; if absent, the iteration is void |

## Cases to keep in mind

- Case DC: a higher resolution in the profile did nothing on the whole-document path. The run log still named the old value. The zero was not convergence.
- Case DD: a form renamed to match the deployed document type. The name lives in the registry, policy file names, service keys and classification types, so one rename touches several stores. Search for the old name after the change.
- Case DF: a field split across schema, hints, regions, postprocessing, tests and the deployed profile; a wholesale profile copy dropped a production-only setting and it had to be restored. Copy, then diff.
- Case AU: the evaluation harness rendered images larger than production did, so scores did not transfer. The fix is input parity.

## Key takeaways

1. A hardcoding is a default that answers the first project's question; audit them before you trust a result on a new form or country.
2. In this workspace the country, dataset family, project id, release id and classification dataset have JP or first-project defaults; pass every choice explicitly.
3. A passing check covers only what it names; write down what it does not cover.
4. A profile change that does not appear in the run log did not happen; a 0.0 delta is then "dead parameter", not "converged".
5. Renames and splits touch several stores; search for the old name and diff the copied file.

---

Related: [[4. Ground Truth and Schema Derivation]] | [[6. Iteration, Journals and the Stop Rule]] | [[Appendix D: Onboarding Checklist]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[4. Ground Truth and Schema Derivation]] | [[Home]] | Next: [[6. Iteration, Journals and the Stop Rule]]
