# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the release gate demo lives, which demo tool mirrors which production tool or rule, and where the demo is NOT faithful. Use it to answer "does the demo prove X about our real environments?" The answer is almost always no: it shows how the checks, the push, the rollback and the gate behave on invented data; nothing in it was measured on a real environment (SIMULATION). The mapping was verified on 2026-11-27 by reading the production files named below, and the promotion check was compared with the real library by running the demo's parity tool. Three things are NOT mappings to repository tools and must never be presented as such: the safe push wrapper is a demo choice (there is no wrapper in the repository), the restore tool is a model of a hypothesis (the real restore script of the release kit was not read), and the gate formula comes from the text of the release agent file (the kit scripts that compute it were not read). Re-verify after any change to the scripts named here.

---

## Where it is

The demo is the folder `release_gate_demo/` inside the folder of this series (`notion/config-release-governance/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except `tools/check_parity.py`, which reads the real file `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` when you ask it to (and builds temporary git repositories in a temporary folder).

## What you need

- Python 3 (tested on 3.12.4). Only the standard library; no `pip install`, no network, no cloud login, no credentials. `check_parity.py` also needs `git` on the path.
- A wide terminal (150 columns or more).
- Use `python3 -B` to avoid writing `__pycache__` folders. Run all commands from the `release_gate_demo/` folder. State lives in `work/` (git-ignored; override with `--work` or `DEMO_WORK`).

## Layout

```
release_gate_demo/
  README.md                 what is real and what is a demo choice, the run guide, limits
  EXPECTED_OUTPUT.md        real captured output of 46 commands in 38 moments, plus the 20 steps of the walkthrough, with exit codes
  tools/
    run_demo.py             entry point; walkthrough of 20 steps
    common.py               exit codes, canonical JSON, item_key, diff_items (mirror the real helpers), ENV_BRANCH
    store.py                fake environment: whole-item put, constant version stamp, no delete method
    gitsim.py               branches as commit lists, content-derived commit ids, rebased copies, merges, checkout with uncommitted edits
    seed.py                 the synthetic world: tickets Z, A, B, C, seven promotion histories, two hand edits
    promote_check.py        the promotion check
    push.py                 init-script-like push
    snapshot.py             backup and diff
    safe_push.py            the safe wrapper (demo choice)
    job.py                  simulated strict service job, lenient local run, simulated code deploy
    parity.py               envs, git, check
    rollback.py             restore with leftovers and stale checks (demo choice)
    gate.py                 the regression gate
    faults.py               seven fault injections
    check_parity.py         optional: demo verdicts against the real uat_promote.assess
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
  tests/test_demo.py        106 unittest tests, deterministic
```

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 106 tests ... OK` and `PASS`, exit code 0. `EXPECTED_OUTPUT.md` was captured on Python 3.12; commit ids come from the commit content and nothing depends on the date, so the output is the same on any day, but a different Python minor version is untested. If `--check` prints FAIL after you changed nothing, say which Python version you use rather than regenerating the file.

The optional parity check:

```
python3 -B tools/check_parity.py
```

Run on 2026-11-27 it compared seven promotion histories with the real `assess`: all verdicts, the numbers of commits only on the target, promoted commits and other-ticket commits agreed (the exact output is in [[9. Live Demo: The Release Gate Demo Repo]], moment 9), exit code 0. It prints SKIPPED and exits 3 if the real file or git is not found, and exits 1 on a mismatch. It compares verdict logic only, not advice text or the content-difference line.

## How the demo maps to production

Paths are relative to the workspace root; the service scripts are in `OCR_AWS/vision-document-ocr-service/scripts/`.

| Demo | Production | How faithful |
|---|---|---|
| `tools/promote_check.py` | `ocr_eval_projects/scripts/bugfix/uat_promote_check.py` and `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` (`assess`, `render_description`) | Verdict order BLOCKED, NOTHING, REVIEW, SAFE; commits only on the target are `source..target`, promoted are `target..source`; "other ticket" only when a list is given; exit 0 for SAFE and REVIEW and 1 for the others; description cut to 4000 characters, at most 40 promoted commits listed. Verified by reading and by `check_parity.py`. Differences: ticket tags are letters (`TKT-A`), the real pattern wants digits; the advice texts differ (the real BLOCKED text names an owning team); the demo's defaults are `develop` and `uat`, the real ones `origin/develop` and `origin/uat`; no fetch |
| `tools/gitsim.py` | `git` (log ranges, fast-forward, merge, checkout) | A model: commit ids are derived from content, a rebased copy keeps its subject and content with a new id, `ff` stands for a pull request completed with Rebase and fast-forward. It does not model pull requests, approvals or the false rebase error of Case AR |
| `tools/push.py` | `init_dynamodb.py` and `init_feature_config.py` | Whole-item put; profile push with `--profile-id` (a default exists); feature push with `--filter` as an exact folder name and all folders without it; `--dry-run` with a 120-character (profile) and 100-character (feature) preview and no write; constant version `1.0`; `enabled` true; the reminder line after the profile push; no backup, no read-back, no branch check, no delete, no environment argument. Verified by reading both scripts. Differences: `--login` is a demo device (the real scripts have none); no `--table-name`, `--region`, `--config-root`, `--create-table`; item shapes are simplified; the demo exits 1 when no feature config matches, the real script exits 0 |
| `tools/store.py` | The profile table and the feature-config table | A model: JSON files, whole-item put, no delete method, one constant version stamp. No conditional writes, no throttling, no eventual consistency, no decimals |
| `tools/common.py` (`canonical_json`, `item_key`, `diff_items`) | `ocr_eval_projects.bugfix.canonical_json`, `item_key`, `diff_items` | The same logic (a profile item is keyed by its profile id, a feature item by `pk|sk`; diff by key, never values) |
| `tools/snapshot.py` | `ocr_eval_projects/scripts/bugfix/config_snapshot.py` | `backup` keeps the items whose canonical JSON contains the filter text; `diff` compares by key, prints only keys, exits 0 or 1. Verified by reading. Differences: a repeatable `--filter`, no timestamp in the folder name, a manifest file, the demo diff prints the profile table and the feature table separately (the real one merges both tables into one set of three lists), the real script scans a real table |
| `tools/parity.py check` | `check_dynamodb.py --compare-local` | The same checks in spirit (item exists, key, `enabled`, version, payload, equality with the file); profiles only |
| `tools/parity.py git` | `compare_deployed_config.py` (`--git-ref`, working tree without it) | Environment against a ref; differing key names and a short hash, never values. The real script covers the feature configs of one form and the profiles they reference and exits 0, 1 or 2; the demo covers everything and exits 0 or 1 |
| `tools/parity.py envs` | None | **No real counterpart.** The repository has no environment-against-environment audit for the config tables; the nearest is `ocr_eval_mlflow/scripts/audit/verify_dev_uat_parity.py`, which compares static deployment files, not table items. The demo audit is an idea, not a tool |
| `tools/job.py` | A real job on the environment (and `trace_job.py` for its trace) | Invented rules: a profile item present and enabled, integer keys really integers, needed code live, both feature configs present. The `local` mode stands for a lenient local run. `trace_job.py` is not modelled |
| `tools/safe_push.py` | **No repository tool.** The procedure of page 6 (and the release agent's G5 steps in outline) | **A demo choice.** The nine steps map to page 6 as follows: 1 login (the "environment and login" line of the push note), 2 clean checkout (procedure step 2), 3 scope (the exact filter and both tables), 4 code first (procedure step 1), 5 dry run (step 5), 6 backup (step 4), 7 push (step 6), 8 read-back (step 7 and part of 8), 9 one real job (step 9). Not in the wrapper: "check nobody else is pushing" (step 3), the sync of the mirror and project copies (step 10), the ticket-at-a-time rule, and every approval |
| `tools/rollback.py` | The release kit's `06_rollback.sh` (restore of the pinned pre-push backup after a dry run, typed confirmation) and the bug-fix agent's restore | **A model of a hypothesis.** The real script was not tested (its header was read by a reviewer); the demo implements a put-only restore, which leaves items the push created. The stale-backup check and the `--delete-leftovers` step are demo choices |
| `tools/gate.py` | The release agent's phase G6 (`.github/agents/uat-to-prod-deploy.agent.md`) | The three clauses as written: `d_PU <= d_AA + max(1 percentage point, 2 cells)`, no BU confirmed field from stable-correct to wrong, flips `<= ceil(d_AA x stable cells)`; UAT cells classed stable-correct, stable-wrong, unstable; the recheck rule for a confirmed flip; the "cannot tell run-to-run variation from a change" line. **The formula comes from the agent's text; the kit scripts behind it were not read.** The unit of `d` and "stable cells" are our readings |
| `tools/faults.py` | Case AJ (missing feature config), AK (wrong branch), AL (a type that passes locally and fails on the real path: same family), and the procedure of pages 3, 6 and 7 | Reconstructions of the shape of each failure, not replays. `stale_backup`, `filter_omitted`, `pushed_before_code` and `leftovers_after_restore` have no lettered case |
| `tools/run_demo.py walkthrough` | The path of pages 4 to 7 | A story of 20 steps; the real release has more steps and approvals |
| `tools/check_parity.py` | `ocr_eval_projects/src/ocr_eval_projects/uat_promote.py` | Runs the real `assess(..., fetch=False)` on temporary git repositories and compares verdicts and counts |

Not modelled at all: the pull request itself (`open_pr.py`: a dry run by default, `--confirm` creates it; page 4 and Appendix C), the release kit's pinned backup and pinned commit (`PINNED_BACKUP`, `CONFIG_SHA`), its typed confirmation words and its verify step (`VERIFY PASSED`), `trace_job.py`, the deployment test suite, Jira, and the AWS login itself.

## Honest gaps: read before quoting the demo

1. **The safe wrapper is a demo choice, not a repository tool.** There is no script that takes a backup, shows a diff, checks the branch and reads back in one run. Page 6 describes the procedure; page 10 says to build a wrapper after a month of doing it by hand. If someone asks "which command do we run?", the answer is the init scripts plus the snapshot script plus a person, not `safe-push`.
2. **The restore is a hypothesis.** The release kit's restore script was not tested. The kit's own script header (read by a reviewer, not tested) says items that did not exist at backup time are not deleted; treat as documented, not proven. Whether it removes items that are not in the backup is unknown; the demo's answer ("no") is a plausible reading of upsert-only scripts, not a fact. Time to roll back is unknown and unmeasured.
3. **The gate formula comes from the release agent text.** The kit scripts that compute `d_AA`, `d_PU` and the stable cells are local to each release and were not read. The demo implements the arithmetic as the agent file writes it, with our reading of the unit and of "stable cells". The worked example uses 390 stable cells (the example of page 5), the `pass` scenario 394; both give a flip limit of 6.
4. **The promotion check is the only piece verified against the real code at runtime.** Everything else is mapped by reading.
5. **Environment-against-environment parity has no real tool.** `parity envs` shows the idea; the real checks compare an environment with git.
6. **The branch rule per environment is a demo choice.** The demo pushes `dev` from `develop`, `uat` from `uat` and `prod` from `main`; the release agent pins one commit for production.

## Differences and limits of the demo

| Topic | Demo | Production | Consequence |
|---|---|---|---|
| Store | JSON files, whole-item put, no delete method | Cloud tables | No conditional writes, throttling, consistency or scan cost; a table scan duration is unknown |
| Caching in a running service | The job reads the store directly | A worker may keep a profile for some time (not verified) | A push "applies from the next job" is a hypothesis (page 3) |
| Items | A few keys per item, invented | Real profiles and feature configs | The diff and hash lines show shapes, not content |
| Writers | One at a time; two staged cases | Several people and sessions | A second writer is only staged by hand; the wrapper cannot see one that overwrites an item it is about to overwrite anyway |
| Rollback | A put-only restore model | Unknown script behaviour; the kit's header (read by a reviewer, not tested) says nothing is deleted: documented, not proven | Ask DevOps; rehearse once in UAT |
| Gate | Arithmetic on invented counts | The kit computes from run results | The demo shows the rule's shape and its leniency, not a real regression |
| Approvals | None | The user approves each push, merge and restore | A PASS or VERIFIED in the demo is never approval |
| Environments | Three fake stores; `--login` stands for the login | One SSO login per environment, chosen outside the script | The real scripts have no environment argument: the demo's `--login` is a device |
| Jira, pull requests, deploy pipelines | Not modelled (`git ff` stands for a pull request) | Real | The demo cannot say anything about statuses or pipelines |
| Data | 4 tickets, 3 forms, 2 countries, a handful of items | Real forms | Small on purpose, so the story fits on a screen |

## How to adapt it to your own process

The point of adapting is to ask "what would this check do on a change shaped like ours?", never to produce a number to quote.

1. **Copy the folder** and work in the copy.
2. **Describe your world.** In `tools/seed.py` set the tickets, the files per ticket (`profile_payload`, `extraction_config`, `validation_config`, `form_files`), the code feature that one ticket needs (`NEW_CODE`) and the promotion histories (`SCENARIO_TICKETS`, `SCENARIO_NOTES`, `scenario_repo`). Use only invented names; never put real profile ids, table names or document values in it.
3. **Describe what a job needs.** In `tools/job.py` set `REQUIRED_FEATURES`, `INT_PROFILE_KEYS` and `INT_FEATURE_KEYS` to the rules your real service enforces (confirm them by reading the service code, as page 3 did).
4. **Describe your branches.** `ENV_BRANCH` in `tools/common.py` maps each environment to the branch it is pushed from; change it if your release pins a commit.
5. **Add your own faults** as functions in `tools/faults.py` that take the work folder and return True when the fault reproduced and was caught as designed, and register them in the `FAULTS` dictionary.
6. **Update the tests and the expected output deliberately.** Many of the 106 tests assert the invented numbers of the original world; rewrite the assertions you need, then regenerate `EXPECTED_OUTPUT.md` with `python3 -B tools/capture_expected.py` and keep the SIMULATION sentence.
7. **Label everything.** Keep "SIMULATION" in every output that shows an invented value, and say in any page that quotes it which parts are demo choices.

## Never load real data

The demo needs shapes, not content. Do not put real profile ids, table names, host names, ticket ids, job ids, document values or credentials into the demo folder, its tests or its expected output. If you adapt the world, keep the adapted copy out of version control if it contains anything you do not want to publish.

## Data note

All data in the demo is synthetic. Ticket letters (`TKT-A` and so on), form names (`form_a`), countries (`c1`, `c2`) and every item are invented; no real form, customer, ticket, environment or table is represented. The ticket letters are not the case letters of page 8.

---

Related: [[9. Live Demo: The Release Gate Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
