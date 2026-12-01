# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]]

> AI reader note: use this page to tell a user where the demo repo is, how to run it, how it relates to the real tools, and what it deliberately leaves out. Do not claim the demo is the production code, and do not claim that every demo check has a production counterpart: the privacy scanner has none. The production facts on this page come from reading the scripts and their source modules.

---

## Where it is

All values in the demo output are SIMULATION: synthetic and invented.

The demo repo is the folder `artifact_map_demo` next to these pages, in the workspace at `notion/repo-architecture-artifact-management/artifact_map_demo/`. It is a plain folder of files with no dependencies and no network access. To share it, copy the folder. It is not a git repository of its own and has no remote.

## What you need

- Python 3. The 53 tests pass on Python 3.12 and on 3.14.
- A shell. The commands in this series were written for macOS and Linux (`sed -i.bak`, `cp -R`, `grep`).
- Nothing else. No packages, no accounts, no data.

## Layout

```
artifact_map_demo/
  README.md                  what it is, how to run it, mapping, limits
  EXPECTED_OUTPUT.md         real output of every command, captured by tools/capture_expected.py
  demo_workspace/            the synthetic workspace the tools check (37 files, see below)
  tools/
    common.py                hashing, a small gitignore subset, argument helpers, exit-code convention
    check_mirror.py          originals against their mirror, SHA-256
    check_project_copies.py  project copies against owners and registry hashes
    check_workspace_map.py   the map against the folder tree
    check_privacy.py         tracked files against id, key, ticket and value patterns
    check_docs.py            freshness and dead path references
    run_health_checks.py     runs the five; --pre-commit runs the cheap three
    plant.py                 injects one named fault into a copy of the workspace
    capture_expected.py      regenerates EXPECTED_OUTPUT.md from real runs
  tests/test_artifact_map_demo.py    53 unittest tests
```

`demo_workspace/` has the four boxes (`service_layer`, `experiment_layer`, `project_layer`, `analysis_layer`), a `docs/` folder, a map (`.workspace-map.json`), an ignore file (`.demo_gitignore`) and a local-only folder (`.local/`). Of its 37 files, 31 count as tracked and 6 as local only. The full tree is in [[9. Live Demo: The Artifact Map Demo Repo]].

Nothing is generated when you run the tools, except that `plant.py` creates a copy where you tell it to (use `/tmp/...`) and Python may leave `__pycache__` folders, which the tools ignore. Delete the copies to start again.

## Run the checks

```
python3 -m unittest discover -s tests -v
python3 tools/run_health_checks.py --today 2026-11-26
```

Expected: `Ran 53 tests ... OK`, then a table of five `PASS` rows and `OVERALL: PASS`. The tests never modify `demo_workspace/`; they work on temporary copies. One test fails when `EXPECTED_OUTPUT.md` is out of date, so the output on the pages of this series is checked mechanically.

## How the demo maps to production

The demo is a model of the rules, not a copy of the code. Production paths are relative to the workspace root.

| Demo tool | Production tool | Same idea | Difference |
|---|---|---|---|
| `tools/check_mirror.py` | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` (`--check`, `--write`), and the mirror test in the experiment package | Every original JSON file has a byte-identical mirror, compared by SHA-256; `--write` refreshes the mirror from the original | Production compares the `bundled_profiles` and `feature_configs` folders of the service repository with `ocr_eval_mlflow/config`, and prints one JSON status line (optionally a full report with `--manifest`). The demo prints one line per problem, with the rule and the fix. Production `--write` only copies and never deletes, and fails if parity is still not reached; the demo `--write` also removes extra mirror files |
| `tools/check_project_copies.py` | `ocr_eval_projects/scripts/sync_project_config.py` (default check, `--write`) | Copies equal their editable owners; a registry records hashes; `--write` refreshes copies from owners and never edits an owner | Production compares `forms`, `policies` and `bundles` of one project with `ocr_eval_mlflow/config`, checks that each registry bundle exists with the recorded hash, and checks release manifests. The demo has one registry per project and no release manifests. The demo message also says whether the copy was edited by hand or the owner moved on; production messages were not compared line by line |
| `tools/check_workspace_map.py` | `ocr_eval_projects/scripts/check_workspace_map.py` over `.github/workspace-map.json` | The map is the single source of truth for folders; every folder is registered; the git flag and the restricted flag are checked | Production has no options, checks the map's own `last_verified` against `max_age_days`, requires the fields `role`, `status`, `scope`, `data`, `git`, `purpose`, checks key files, forbidden name fragments at the root, registered repository roots and extra listed roots, and asks git (`git check-ignore`) whether a path is ignored. The demo requires an `owner`, has a `last_verified` date and optional `max_age_days` per entry, and simulates the ignore rules itself. Production compares exact paths, so a registered child does not hide an unregistered parent (see the limits below) |
| `tools/check_docs.py` | `ocr_eval_projects/scripts/check_docs.py` | Pages carry `last_reviewed`; more than 30 days is stale; backticked paths must exist | Production has no options. It also lints the skill, the agent files (length, pinned model, hook scripts), the local knowledge files (90-day window, required section) and the case handoffs. The demo checks `docs/` only, and takes `--today` and `--max-age-days` |
| `tools/check_privacy.py` | **No production equivalent** | The rule "tracked files hold counts, hashes and ids, never values, keys or personal data" | Production states the rule in prose and enforces it by layout (ignored folders, the map's restricted flag). The docs linter rejects ticket-like file names in `docs/` but does not read file content. The pre-publish scan of tracked files and history is manual. The demo makes the rule executable on content, and shows the one property a real scanner needs: it never prints what it finds |
| `tools/run_health_checks.py` | The list in `docs/maintenance.md` (three test suites, `sync_project_config.py`, `check_workspace_map.py`, `check_docs.py`, `case.py validate`) | One run of every check before a session ends | Production has no single wrapper and no single exit code; each command is run on its own. The demo also does not run test suites |
| `tools/run_health_checks.py --pre-commit` | `ocr_eval_projects/scripts/hooks/pre-commit`, installed by `install_git_hooks.sh` | A cheap subset on every commit, with a message that names what is not run | The production hook runs `check_docs.py`, `check_workspace_map.py` and `case.py validate` for two projects. It does not run the mirror check, `sync_project_config.py` or the tests. The demo subset is `workspace-map`, `privacy`, `docs`. The demo only illustrates a hook (see the README); it never installs one |
| `tools/plant.py` | **No production equivalent** | Test a check by breaking the thing it should protect | This page found no tool in the production workspace that injects faults into a copy. Use it for training and for testing your own checks |
| `.workspace-map.json` | `.github/workspace-map.json` | A map entry per folder with status and git flag | Different schema name (`artifact-map-demo/v1` and `ocr-workspace-map/v1`) and different fields |
| `.demo_gitignore` | The workspace `.gitignore` | Ignore contents, re-include the guide and templates | The demo supports `*`, `?`, `!` and a trailing `/` only; real git has more |
| `registry.json` | The profile registry of the project | Records which copy came from which owner, with a hash | The demo records the hash of the copy's owner file; the production registry records bundles and profile ids |

Not in the demo at all: the service repositories and their worktrees (`service_worktree.py`), the case checklist (`case.py`), the dataset version ledger (`dataset_version.py`), and the agent files. They are described in [[6. Git Strategy for Two Kinds of Repositories]] and [[Appendix C: Command Reference]].

## Differences and limits of the demo

- **Tracked means "not matched by `.demo_gitignore`", not "known to git".** The tools never run git. A real hook should use `git ls-files`, and a real map check should ask git, as the production check does.
- **The ignore rules are a subset.** Wildcards inside one path segment, `!` and a trailing `/`. There is no `**` and there are no character classes.
- **Only JSON files are mirrored,** and the folder pairs are fixed in `MIRROR_PAIRS` in `tools/common.py`. Production has two resource folders and the pair list lives in the script.
- **The privacy patterns are examples.** They find UUID-shaped ids, ticket-like ids, 12-digit numbers, long tokens after `key`, `token` or `secret`, and the lines of a local value list. They cannot know whether a value is truly sensitive. They do not scan binary files or git history.
- **The pre-commit subset skips two checks on purpose.** That is the blind spot of [[9. Live Demo: The Artifact Map Demo Repo]]. The production hook has the same blind spot.
- **One gap in the map check.** If an entry of a nested folder, such as `analysis_layer/reports`, is registered, the top-level folder `analysis_layer` counts as registered even when its own entry is deleted. The production check compares exact paths and does not have this gap. See Exercise 3 in [[Appendix F: Demo Repo Exercise]].
- **The age checks use a date you can fix.** The demo pages carry `last_reviewed: 2026-11-20`, so a clean workspace starts to fail the 30-day rule after 2026-12-20 unless you pass `--today 2026-11-26`.
- **One owner per box is a convention in the demo.** The owner strings (`service team`, `project leads`) are labels. Nothing checks that they are real people or teams.

## How to adapt it to your own repo

Start small. The demo tools are a template, not a product.

| Step | What to do | Where |
|---|---|---|
| 1 | Copy `tools/` into your repo. Keep `common.py`, which holds the shared helpers | your repo's tools folder |
| 2 | Write your map: one entry per top-level folder with path, owner, status, git flag and date. Start from the template in [[Appendix A: Templates]] | your `.workspace-map.json` or a similar file |
| 3 | Set your mirror pairs: the original folder and its derived copy | `MIRROR_PAIRS` in `tools/common.py` |
| 4 | Set your project copies: the registry file and its entries (copy, owner, hash) | one `registry.json` per project, found by `check_project_copies.py` |
| 5 | Replace the ignore-file reading with `git ls-files` and `git check-ignore` | `tracked_files` and `IgnoreRules` in `tools/common.py` |
| 6 | Adapt the privacy patterns to your own identifiers. Add your own local list of forbidden values, kept outside git | `RULES` and `TICKET_ALLOWLIST` in `tools/check_privacy.py` |
| 7 | Decide your freshness window and which folders hold pages | `check_docs.py` and `max_age_days` in the map |
| 8 | Run `run_health_checks.py` by hand for a week. Then install the cheap subset as a git hook (the README shows a two-line hook) and run the full check before every push or release | `.git/hooks`, or the hook mechanism of your repo |
| 9 | Plant faults in a copy to test that each check complains. Add a function and a row to `FAULTS` in `tools/plant.py` and a test for every new check | `tools/plant.py`, `tests/` |

Three rules when you adapt it:

1. **Change the check, not the fault.** If a check stops complaining about a planted fault, the check is broken.
2. **Keep the output masked.** A check that prints the secret it found is a second leak.
3. **Keep the full check.** Do not make the hook slower to close the blind spot. Add a second gate that runs before a push or a release.

## Data note

Every value in the demo is invented. Folder names, owners, ids, hashes and documents are synthetic, and the "document values" in `.local/document_values.txt` are made-up vendor names. Do not replace them with real data, and do not paste real output from your own workspace into the demo or into these pages.

---

Related: [[9. Live Demo: The Artifact Map Demo Repo]] | [[Appendix F: Demo Repo Exercise]] | [[Appendix C: Command Reference]] | [[5. One Source of Truth and Drift Checks]]

Back to [[Home]]
