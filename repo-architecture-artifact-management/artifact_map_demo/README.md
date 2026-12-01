# Artifact Map Demo

A small, dependency-free toolkit (Python 3 standard library only, no network) that makes one idea runnable:

> Every artifact has one owner, one home and one checker. Derived copies are checked, not trusted. Private data stays local.

Everything here is synthetic: invented folder names, invented vendors, invented ids. Nothing is real, and nothing here should be replaced with real data.

## What is in this repo

```
artifact_map_demo/
  README.md
  EXPECTED_OUTPUT.md        real captured output of every command below
  demo_workspace/           the synthetic workspace the tools check
    service_layer/            originals: profiles/, feature_configs/
    experiment_layer/         config/ (mirror of the service files, plus forms/ and policies/),
                              datasets/ (manifest.json tracked, contents ignored), tests/
    project_layer/            projects/invoice_project/: config/ copies + registry.json,
                              cases/ (local only, template tracked), knowledge/ (local only)
    analysis_layer/           reports/ (ignored, README tracked)
    docs/                     guide pages with last_reviewed front matter
    .workspace-map.json       the map: path, owner, status, git, last_verified, max_age_days
    .demo_gitignore           decides what counts as "tracked" for the tools
    .local/                   ignored: list of synthetic document values
  tools/
    check_mirror.py           service originals vs mirror, SHA-256
    check_project_copies.py   owner file vs project copy, plus registry.json hashes
    check_workspace_map.py    map vs the real folder tree
    check_privacy.py          scans tracked files for ids, keys and document values
    check_docs.py             freshness and dead path references
    run_health_checks.py      runs all five; --pre-commit runs the cheap three
    plant.py                  injects one named fault into a COPY of the workspace
    capture_expected.py       regenerates EXPECTED_OUTPUT.md from real runs
    common.py                 hashing, ignore rules, argument helpers
  tests/test_artifact_map_demo.py   53 unittest tests
```

## Run it (about 5 minutes)

From the `artifact_map_demo/` folder. Use `--today 2026-11-26` to get exactly the output in `EXPECTED_OUTPUT.md` (the age checks compare against today's date).

**1. Clean pass.**

```
python3 tools/run_health_checks.py --today 2026-11-26
```

Five rows, all `PASS`, exit code 0.

**2. Drift.** Edit a mirror file in a copy and see the mirror check block it.

```
python3 tools/plant.py drift --out /tmp/ws_drift
python3 tools/run_health_checks.py --workspace /tmp/ws_drift --today 2026-11-26
python3 tools/check_mirror.py --workspace /tmp/ws_drift --write      # repair: refresh the mirror
```

**3. Leak.** A UUID and a ticket-like id in a tracked doc. Note that the output names file, line and rule but never the value.

```
python3 tools/plant.py leak --out /tmp/ws_leak
python3 tools/run_health_checks.py --workspace /tmp/ws_leak --today 2026-11-26
```

**4. Stale doc.**

```
python3 tools/plant.py stale-doc --out /tmp/ws_stale
python3 tools/run_health_checks.py --workspace /tmp/ws_stale --today 2026-11-26
```

**5. Unregistered folder.**

```
python3 tools/plant.py unregistered-folder --out /tmp/ws_orphan
python3 tools/run_health_checks.py --workspace /tmp/ws_orphan --today 2026-11-26
```

**6. The pre-commit subset, and its blind spot.** The cheap subset catches the leak but not the drift. That is why the full check runs before a push.

```
python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ws_leak --today 2026-11-26    # exit 1
python3 tools/plant.py drift --out /tmp/ws_blind                                               # fresh, unrepaired drift
python3 tools/run_health_checks.py --pre-commit --workspace /tmp/ws_blind --today 2026-11-26   # exit 0 (!)
python3 tools/run_health_checks.py --workspace /tmp/ws_blind --today 2026-11-26                # exit 1: the full check sees it
```

`python3 tools/plant.py --list` shows all ten faults and which check catches each. `plant.py` refuses an `--out` that is not empty, and never modifies `demo_workspace/`.

Run the tests:

```
python3 -m unittest discover -s tests -v
```

## Output format and exit codes

One line per problem, starting with a tag, then the rule and how to fix it:

```
[CHANGED] experiment_layer/config/profiles/invoice_profile.json: rule=mirror-equals-original: sha256 9c37a88d9890 (mirror) != a3e2f95d3709 (original). Fix: ...
```

The last line of every tool is the status word.

| Tool | 0 | 1 | 2 |
|---|---|---|---|
| `check_mirror.py` | `PASS` | `BLOCKED` | bad usage |
| `check_project_copies.py`, `check_workspace_map.py`, `check_privacy.py`, `check_docs.py` | `PASS` | `FAIL` | bad usage |
| `run_health_checks.py` | all passed | a check failed | bad usage |
| `plant.py` | planted | not used | bad usage or unsafe `--out` |

## What each check enforces

| Check | Rules |
|---|---|
| mirror | Every original `*.json` in `service_layer/profiles` and `service_layer/feature_configs` has a byte-identical mirror file; no extra mirror files. `--write` refreshes the mirror, never an original. |
| project-copies | Copy equals owner; registry hash equals owner hash; no unregistered file in a project `config/` folder. The message says whether the copy was edited by hand or the owner moved on. |
| workspace-map | Schema, enums, non-empty owner, unique and existing paths; `git: ignored` entries have no tracked files and `git: tracked` entries have no ignored files; restricted-data folders would ignore a new file; no unregistered top-level folder; no Markdown at the root; `last_verified` within `max_age_days` (an entry may override the default). |
| privacy | Tracked files only: `uuid`, `key-like`, `ticket-id`, `twelve-digit`, `document-value`. Values are masked as `[masked, N chars]`. Standard names such as `SHA-256` and `UTF-8` are allowed. |
| docs | `last_reviewed` front matter no older than 30 days (`--max-age-days`); every backticked path that contains a `/` exists; fenced code is ignored. |

The ignore file uses a small subset of git syntax: `folder/*`, then `!folder/README.md` or `!folder/_templates/` to keep a few files tracked. As in git, a file inside an ignored folder cannot be re-included.

## Mapping to the production tools

The demo is a model of the rules, not a copy of the code.

| Demo | Production counterpart | Difference |
|---|---|---|
| `check_mirror.py` | `ocr_eval_mlflow/scripts/util/sync_ocr_aws_config_mirror.py` (check, or explicit sync) | Production builds a JSON inventory report from `bundled_profiles` and `feature_configs`; the demo prints one line per problem |
| `check_project_copies.py` | `ocr_eval_projects/scripts/sync_project_config.py` (`--write`) | Production also checks registry and release drift; the demo has one registry per project |
| `check_workspace_map.py` | `ocr_eval_projects/scripts/check_workspace_map.py` over `.github/workspace-map.json` | Production has more fields (repo roots, extra roots, forbidden name fragments); the demo adds the ignore-rule and restricted-folder checks |
| `check_docs.py` | `ocr_eval_projects/scripts/check_docs.py` | Production also lints agent files, knowledge files and handoffs |
| `check_privacy.py` | the written rule "never publish document values, ids or credentials" | The workspace states this as a rule; the demo makes it executable |
| `run_health_checks.py --pre-commit` | `ocr_eval_projects/scripts/hooks/pre-commit` | The production hook runs the docs check, the map check and case validation, not the test suites or the config sync check |

Illustration of a hook in your own repo (not installed by the demo):

```
#!/usr/bin/env sh
python3 "$(git rev-parse --show-toplevel)/artifact_map_demo/tools/run_health_checks.py" --pre-commit
```

## Limits

- The tools check structure, hashes and patterns. They do not know whether a value is truly sensitive; the privacy patterns are examples to adapt.
- "Tracked" is computed from `.demo_gitignore`, not from git. A real hook should use `git ls-files`.
- Only JSON files are mirrored; the folder pairs are configured in `MIRROR_PAIRS` in `tools/common.py`.
- The pre-commit subset deliberately skips the mirror and copy checks (see step 6).

## Change it to fit your team

- Mirror pairs: `MIRROR_PAIRS` in `tools/common.py`.
- Privacy rules: `RULES` and `TICKET_ALLOWLIST` in `tools/check_privacy.py`.
- New faults: add a function and a row to `FAULTS` in `tools/plant.py`, then add it to `EXPECTED_FAILURES` in the tests.
- After a change in behavior, run `python3 tools/capture_expected.py` to refresh `EXPECTED_OUTPUT.md`; a test fails if it is out of date.
