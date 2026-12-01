# Appendix C: Command Reference

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Event and Field Catalogue]]

> AI reader note: this page lists the real commands that matter for triaging one job (the job trace, the config backup and diff, the PH model check, the PH app-config snapshot, the case tool steps that record a triage), a generic read-only pattern for the original-document store and for a log search, and every command of the trace triage demo. Use only the commands and options listed here. If a user asks for an option that is not here, say you could not verify it and point to the script's `--help`. Production commands were verified on 2026-11-27 by READING their argument parsers and docstrings; none was run for this page, because they need cloud credentials and some write local evidence files or a scratch file that holds document values. Demo commands were all run. Placeholders such as `<job-id>`, `<sso-profile>`, `<log-group>` and `<bucket>` are deliberate: the real values live in the project's `bugfix_profile.json` and are not repeated in this series. Never paste document values, job ids, bucket, table or log-group names or host names from a command's output into chat, tickets or documents.

---

## Conventions

- Paths of production scripts are relative to the workspace root. The triage scripts live in `ocr_eval_projects/scripts/bugfix/` and run with the project Python, `ocr_eval_mlflow/.venv/bin/python` (`PY` below). Each script reads `ocr_eval_projects/projects/<project>/bugfix_profile.json` for the environments (single sign-on profile, region, log group, job table, config tables).
- Exit codes: `0` success. A script that ends with an uncaught exception (an expired sign-on session, an unknown profile) exits `1` with a traceback. `argparse` errors exit `2`. `SystemExit("text")` exits `1`. Where a script uses another convention, the entry says so.
- Two columns decide whether to run a command: **Changes anything?** and **Who runs it**. The marks:
  - **Read-only**: reads files or the cloud and prints. Nothing is written except where the entry says so.
  - **Writes local files**: reads the cloud, writes a local folder: the case evidence folder (git-ignored) or a scratch folder under `/tmp`. A scratch file can hold document values; treat it as private.
  - **WRITES to the cloud**: changes shared state. No command of the triage procedure does this. Config pushes belong to the release procedure of the config series and are not listed here.
- Commands that read AWS need a valid single sign-on session: `aws sso login --profile <sso-profile> --no-browser`; the user opens the URL. If the session has expired, ask the user to log in and wait; never skip the step silently and never disable certificate verification.
- Production access is read-only by procedure: the agent text calls the production profile a read-only role, and this series did not verify what the role permits in the cloud. The rule is "read-only commands only; no production write of any kind".
- The environment is chosen by `--env` (`dev`, `uat`, `prod` for the OCR scripts; `dev`, `uat` for the PH model check; `dev` only for the PH app-config snapshot) and, for the generic commands below, by the profile you pass. Check which profile is active before any command.

### Which command, when

| You want to know | Run | Changes anything? | Who runs it |
|---|---|---|---|
| What did one job do, stage by stage? | `trace_job.py --env E --job ID --ticket T` | Writes local files (events file); reads logs | Assistant, after the user logs in |
| What is the full stored result of that job? | `trace_job.py ... --result` | Writes a scratch file under `/tmp` with document values; reads one job-table item | Assistant; keep the file private |
| What does the original document look like, and what is its hash? | `aws s3 ls`, `aws s3 cp`, then a hash tool (generic pattern below) | Writes the downloaded file into the case `data/` folder | Assistant, read-only on the store |
| What was deployed at the time of the report? | `config_snapshot.py backup --env E --ticket T --filter F` | Writes local files; scans both config tables | Assistant |
| What changed between two snapshots? | `config_snapshot.py diff LEFT RIGHT` | Reads local files only | Assistant |
| Which model did the PH service really use in a window? | `ekyc_model_check.py --expected-model M --since-minutes N` | Read-only (writes evidence only with `--ticket`) | Assistant, after the user logs in |
| Which PH config version is deployed, and what does it name? | `appconfig_snapshot.py --ticket T --label L` | Writes local files; reads AppConfig | Assistant |
| Search the logs by something other than a job id | `aws logs filter-log-events ...` (generic pattern below) | Read-only (prints) | Assistant; do not paste the output |
| Record the triage | `case.py update`, `case.py step` | Writes the local case record | Assistant |
| Practice all of the above on invented data | `run_demo.py ...` (demo) | Nothing outside the demo folder | Anyone |

## Production commands

### A. `ocr_eval_projects/scripts/bugfix/trace_job.py`: one job's trace

Purpose: read the log events that contain one job id, save them to the case evidence folder and print counts of six markers. With `--result` also read the complete stored result from the job table (the log line with the result is truncated). Method: [[4. The Triage Procedure from Job ID to Track]], [[3. What We Can See: Telemetry and Job Records]].

```
PY ocr_eval_projects/scripts/bugfix/trace_job.py --env <dev|uat|prod> --job <job-id> --ticket <TICKET> [--result] [--label <name>] [--days N]
```

| Option | Meaning | Default |
|---|---|---|
| `--env` | `dev`, `uat` or `prod` (required) | none |
| `--job` | Job id; used as a quoted text filter, so every record that contains the id matches (required) | none |
| `--ticket` | Case key; names the evidence folder (required) | none |
| `--project` | Project folder under `ocr_eval_projects/projects/` | `vision_document_ocr` |
| `--days` | Search window in days. A window, not a retention period | `30` |
| `--label` | Suffix of the events file, so two jobs of one ticket do not overwrite each other | none |
| `--result` | Also read the stored result from the job table and save it under `/tmp/<ticket>_scratch/` | off |

What it does: queries the environment's log group with the single sign-on profile and region of the project profile, pages through all matches, sorts by time and writes the message texts, one per line, to `cases/<TICKET>/evidence/job_events_<env>[_<label>].txt`. It prints a JSON summary: `environment`, `events`, `first_event_utc8` (the first event shown at UTC+8), and `markers`: for each of six patterns a `count` and the `first` match. The six patterns are the `[Segmenter]` line with `page:`, `lane_merge_completed`, the `Validation complete: HIGH=.. LOW=.. total=..` line, the `Pipeline completed: job=.. elapsed=..s` line, the `[extraction_secondary]/<crop>: N fields in Xs` line and the words `ERROR`, `Traceback` or `Exception`. Retries, waits, failed segments by name and truncation are not counted: read the events file for them (page 5).

With `--result` it reads one item of the job table by key (a read), saves the full result to `/tmp/<ticket>_scratch/job_result_<job-id>.json` and prints only `saved`, `path`, `fields` and `non_null`. If the record is gone it prints `saved: false` with the reason "job record not found (records expire in DEV)".

Changes anything? Writes local files; reads logs (and one job-table item with `--result`). It never writes to the cloud. Who runs it: the assistant, after the user has logged in. A second run with the same environment and label overwrites the events file.

Exit codes: `0` events found and summarised. `2` no events: it prints `[NOT FOUND] no events for <job-id> in <env> (try another environment: dev, uat or prod; DEV logs expire)`. An expired sign-on session or an unknown profile ends with a traceback and exit `1`. The PH eKYC service has no job id in its lines: use the two PH scripts below instead.

### B. `ocr_eval_projects/scripts/bugfix/config_snapshot.py`: backup and diff of the deployed config

Purpose: keep a dated copy of the deployed profile and feature-config items that match a filter, and compare two copies by key. It stores configuration only, never customer data. Method: [[2. Core Idea: Evidence Before Theory]].

```
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py backup --env <dev|uat|prod> --ticket <TICKET> --filter <substring> [--label before]
PY ocr_eval_projects/scripts/bugfix/config_snapshot.py diff <left-folder> <right-folder>
```

| Command and option | Meaning | Default |
|---|---|---|
| `--project` (before the subcommand) | Project folder | `vision_document_ocr` |
| `backup --env` | `dev`, `uat` or `prod` (required) | none |
| `backup --ticket` | Case key (required) | none |
| `backup --filter` | A substring that must appear in the item's JSON, for example a country-and-form key (required) | none |
| `backup --label` | Part of the folder name | `before` |
| `diff LEFT RIGHT` | Two backup folders (each holds `*.json` files) | none |

`backup` scans each config table named in the project profile (a full paged scan, read-only), keeps the items whose canonical JSON contains the filter, writes one JSON file per table into `cases/<TICKET>/evidence/config_<label>_<env>_<timestamp>/` and prints one line per table with the item count. `diff` prints JSON with three key lists, `only_left`, `only_right` and `changed`: key names only, never values.

Changes anything? `backup` writes local files and reads the cloud; `diff` reads local files only. Exit codes: `backup` `0`; `diff` `0` when nothing differs, `1` when any list is non-empty. A table scan can take a while; its length was not measured.

### C. `ocr_eval_projects/scripts/bugfix/ekyc_model_check.py`: which model did the PH service use

Purpose: for the PH eKYC service, count the `primary_model` events and the configuration-load lines in a time window and print a value-free verdict. Run it before trusting an experiment arm and again after the runs: the service reads its app config once per warm container, so a deployed version proves nothing. Method: case Q on [[8. Case Studies: Incidents and What the Evidence Showed]].

```
PY ocr_eval_projects/scripts/bugfix/ekyc_model_check.py --expected-model <model-name> (--since-minutes N | --start-ms MS [--end-ms MS]) [--env dev|uat] [--ticket <TICKET> --label <name>]
```

| Option | Meaning | Default |
|---|---|---|
| `--expected-model` | The model the arm should have used (required) | none |
| `--since-minutes` | Window ending now | `0` |
| `--start-ms`, `--end-ms` | Window as epoch milliseconds; one of `--since-minutes` or `--start-ms` is required | `0` |
| `--env` | `dev` or `uat` | `dev` |
| `--ticket`, `--label` | With a ticket, also write `evidence/model_check_<label>.json` | none, `check` |

It calls the AWS command line (`aws logs filter-log-events`, so the `aws` program must be on the path) for the PH project's log group with two filters, `primary_model` and `"getAppConfig resp content"`, and prints a JSON summary: `verdict`, `expected_model`, `primary_model_events` (counts per model name), `events_total`, `config_loads` (time, container suffix, whether the load names the expected model), `containers` (first and last time and event count per 8-character stream suffix) and `window`. Verdicts: `MODEL_CONFIRMED` (events exist and all name the expected model), `MIXED` (the expected model and others both appear), `OTHER_MODEL` (the expected model never appears), `NO_EVENTS`.

Changes anything? Read-only; with `--ticket` it writes one local file. Exit codes: `0` only for `MODEL_CONFIRMED`; `2` for every other verdict; a failed read prints "[BLOCKED] CloudWatch read failed (is the SSO session valid?)" and exits `1`; missing window options exit `1` with a message.

### D. `ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py`: the PH app config as deployed

Purpose: back up the hosted app-config version the DEV PH service reads, with a small record (version, SHA-256, the configured model and reasoning effort, the recent deployments). It never writes to AWS. A deployed version does not prove which model served a run: use script C for that.

```
PY ocr_eval_projects/scripts/bugfix/appconfig_snapshot.py --ticket <TICKET> --label <name> [--version N]
```

| Option | Meaning | Default |
|---|---|---|
| `--ticket` | Case key (required) | none |
| `--label` | Part of the file name (required) | none |
| `--version` | A hosted version number | the version of the newest deployment |
| `--env` | Only `dev` is accepted | `dev` |

It lists the latest deployments (the first five are kept), downloads the chosen hosted version through the AWS command line, writes `evidence/appconfig_dev_<label>.json` (the hosted JSON) and `appconfig_dev_<label>.record.json`, and prints the record. Changes anything? Writes local files; read-only in AWS. Exit `0`; a failed read prints "[BLOCKED] AWS read failed (is the SSO session valid?)" and exits `1`.

### E. `ocr_eval_projects/scripts/bugfix/case.py`: the steps that record a triage

The case record (`cases/<TICKET>/case.json`, local and git-ignored) is where a triage is written down. Only the subcommands a triage uses are listed. Every one of them writes only the case record, never the cloud.

```
PY ocr_eval_projects/scripts/bugfix/case.py [--project <project>] new <TICKET> --environment <env> --job-uuid <job-id> --form <form> --field <field>
PY ocr_eval_projects/scripts/bugfix/case.py update <TICKET> [--root-cause <bucket>] [--track accuracy|contract|defect] [--status <status>] [--environment <env>] [--job-uuid <job-id>] [--note "<text>"]
PY ocr_eval_projects/scripts/bugfix/case.py step <TICKET> <step-id> <pending|done|skipped|n_a> [--reason "<text>"] [--evidence "<text>"]
PY ocr_eval_projects/scripts/bugfix/case.py next <TICKET>
PY ocr_eval_projects/scripts/bugfix/case.py show <TICKET>
```

| Subcommand | What it does |
|---|---|
| `new` | Creates the case (environment defaults to `unknown`); prints the path |
| `update` | Sets fields; `--note`, `--pr` and `--run` are appended; prints the path |
| `step` | Marks one checklist step; `--evidence` takes a job id, file name or hash, never a document value |
| `next` | Prints the phase checklist and the next mandatory step; says when a step needs the user's approval |
| `show` | Prints the whole case as JSON |
| `list`, `validate` | Board of all cases; validation of every case (prints PASS or FAIL) |

Values accepted as built: `--root-cause` one of `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`; `--track` one of `accuracy`, `contract`, `defect`; `--status` one of `intake`, `triaged`, `experimenting`, `pr_open`, `deployed_dev`, `deployed_uat`, `waiting_bu_retest`, `closed`, `wont_fix`. The steps of the triage phase are `p0_git`, `p0_context`, `p0_jira`, `p0_trace`, `p0_document`, `p0_config` and `p0_classify`; `p1_decisions` records the consumer-facing decisions that follow. The `how` text of the checklist names the command for each (`trace_job.py` for `p0_trace`, the object-store commands for `p0_document`, `config_snapshot.py backup` for `p0_config`, `case.py update --root-cause --track` for `p0_classify`). The classification step is a hypothesis until its proof exists (page 6): record `unknown` and the list of what was checked until then.

Exit codes: `0`; `2` when a command that needs a case runs for a ticket that has none (it prints how to create one). Decisions, plans and the later phases are outside this appendix.

### F. Read the original document: generic read-only pattern (placeholders)

The stored original is the golden source: a reporter may crop or edit the image they attach. The agent text prescribes read-only list and copy commands against the original-document store of the UAT account; the bucket and the sign-on profile come from `bugfix_profile.json` (`environments.<env>.s3_bucket`, `sso_profile`).

```
aws s3 ls s3://<bucket>/<prefix><job-id>/ --profile <sso-profile> --region <region>
aws s3 cp s3://<bucket>/<prefix><job-id>/<file> <case-folder>/data/ --profile <sso-profile> --region <region>
file <downloaded-file>
shasum -a 256 <downloaded-file>
```

| Placeholder | Meaning |
|---|---|
| `<prefix>` | One prefix per bug type: the extraction input prefix for OCR extraction bugs, the classification input prefix for classification bugs; if one is empty, try the other, then ask |
| `<job-id>` | The folder name is the job id; it holds one image file |
| `<case-folder>` | `ocr_eval_projects/projects/<project>/cases/<TICKET>` (private, git-ignored) |

Notes. The object usually has no file extension: run `file` and rename the downloaded copy to the matching extension (rename only, never convert or re-encode). The hash command is the series' suggestion (any SHA-256 tool works; the agent text only says to record the SHA-256). Record file name, size and SHA-256 in the case, never the content. If a reporter's copy exists, keep it beside the original and compare hash and dimensions. Never use `--no-verify-ssl`. For a production ticket the same commands run with the production bucket and profile, read-only. All four commands are read-only on the store; `aws s3 cp` writes the one local file.

### G. Search the logs by something other than a job id: generic read-only pattern (placeholders)

The trace script filters by a quoted job id. For anything else (a window, an error class, a model name) the same call can be made with the AWS command line, as script C does.

```
aws logs filter-log-events --log-group-name <log-group> --start-time <epoch-ms> [--end-time <epoch-ms>] --filter-pattern '"<text>"' --profile <sso-profile> --region <region> --output json
```

Results are paged (`nextToken`); the script follows up to 200 pages. A filter pattern with quotes matches the exact text. The output contains log messages and can contain values: filter it, count it, and do not paste it. This pattern was derived from the calls in scripts A and C; it was not run for this page.

### What this page could not verify

- None of the production commands was run: they need credentials, and some write local files that hold document values. Their behaviour comes from reading the code and the agent text.
- Whether the scripts work against the production profile was not tested: `trace_job.py` and `config_snapshot.py` accept `--env prod`.
- How long a table scan or a log search takes, and what the production role permits in the cloud, was not measured or checked.
- The retention of DEV and UAT logs and job records has no documented numeric value: they expire.
- The exact `aws` options of F and G beyond those in the agent text and the scripts (for example `--output`) are standard AWS command line options, not repository facts.

## Demo commands

All demo commands run from the `trace_triage_demo/` folder with the standard library only, and change nothing outside the demo folder (the optional `gen` writes into the folder you name, `work/demo` by default). Use `python3 -B` so that no `__pycache__` folders are written. The entry point is `python3 -B tools/run_demo.py <subcommand>`; each tool also runs directly (`python3 -B tools/trace.py ...`) with the same options. Output is deterministic. **SIMULATION: every id, value and timing is invented.**

Exit codes of the demo: `0` ok, supported hypothesis, clean trace, comparable and gates pass; `1` a latency gate failed (or `check_parity.py` found a difference, or `capture_expected.py --check` found the file out of date); `2` bad usage (unknown name, missing option, `--scenario` and `--logs` both or neither, `run_demo.py` with no subcommand) or a trace that was not found; `3` inconclusive (`detect` with no trace or only PARTIAL evidence; `latency compare` NOT_COMPARABLE or UNAVAILABLE).

### Which demo command, when

| You want to see | Run | Exit codes |
|---|---|---|
| The twelve situations | `run_demo.py scenarios` | 0 |
| A timeline rebuilt from completion events | `run_demo.py trace --scenario NAME [--result]` | 0, 2 |
| What the real trace tool prints | `run_demo.py trace --scenario NAME --markers` | 0, 2 |
| Hypotheses from the evidence | `run_demo.py detect --scenario NAME` | 0, 3, 2 |
| A masked report | `run_demo.py report --scenario NAME` | 0, 2 |
| Detection on every scenario | `run_demo.py matrix` | 0 |
| Trace, then detect | `run_demo.py triage --scenario NAME` | 0, 2, 3 |
| Nearest-rank p95 and the n=5 trap | `run_demo.py latency p95 --values ...` | 0, 2 |
| Per-stage latency | `run_demo.py latency stages --scenario NAME` or `--run NAME` | 0, 2 |
| Two runs compared | `run_demo.py latency compare --base A --cand B` | 0, 1, 3, 2 |
| Log files you can open | `run_demo.py gen --scenario NAME --out FOLDER` | 0, 2 |
| Demo tables against the real code | `check_parity.py` | 0, 1, 2 |

### Data-source options (trace, detect, report, latency stages)

| Option | Meaning | Default |
|---|---|---|
| `--scenario NAME` | Generate the situation in memory | none |
| `--logs FOLDER` | Read a folder written by `gen` (it holds `<env>.jsonl`, `jobs_<env>.json` and `intake.json`) | none |
| `--seed N` | Seed for `--scenario` | `11` |
| `--job ID` | The job to read | The id in the data set's `intake.json` |
| `--env NAME` | The environment file: `dev`, `uat`, `prod` or `harness`, depending on the data set | The intake's environment, else `dev` |

Exactly one of `--scenario` and `--logs` is required; otherwise `error: choose exactly one of --scenario or --logs` and exit `2`. A folder that does not exist prints `error: --logs: <path> is not a folder` and exits `2`. Another seed changes the numbers and the ids but not the shape of the situation.

### `run_demo.py scenarios`, `matrix`, `gen`

`scenarios` takes no options and prints the twelve situations, whether a job id is reported for each, and the nine simulated latency runs. `matrix` takes no options and runs `detect` on every scenario (see the table below). Both ignore `--help` and run. `gen --scenario NAME [--out FOLDER] [--seed N]` writes `<env>.jsonl` (one CloudWatch-style event per line with `timestamp`, `logStreamName` and `message`), `jobs_<env>.json` (the simulated job records) and `intake.json` (the job to read and the reporter's claim) and prints how many events and files it wrote; `--out` defaults to `work/demo` inside the demo folder (git-ignored). An unknown scenario prints the valid names and exits `2`.

The twelve scenarios: `healthy`, `truncated_validator`, `retry_storm`, `queue_backlog`, `build_skew`, `silent_segment_failure`, `cold_start_model_cache`, `expired_logs`, `wrong_environment`, `wrong_job_id`, `high_semaphore_wait`, `harness_pdf_wrap`. Two details: the harness job of `harness_pdf_wrap` is in a second environment file named `harness` (`--env harness`); `wrong_environment` holds the job in `uat` only.

### `run_demo.py trace`

Reads one job and rebuilds the timeline: start = end minus `duration_s`; there are no start events.

| Option | Meaning | Default |
|---|---|---|
| data-source options | see above | |
| `--result` | Also read the stored job record and print counts only (fields, non-null, null, confidence HIGH and LOW, validator values null, pipeline errors) | off |
| `--markers` | Print what the real tool prints instead: a JSON summary with the six marker counts | off |
| `--full` | Add the list of every event (end time, name, duration, status) | off |
| `--events-out FILE` | Write the job's records, one per line, like the real tool's events file | none |

Default output sections: stages (reconstructed), lanes, model calls by role, segments, segmenter lines, confidence, bbox detection, final status. Exit `0` found; `2` not found (prints the real `[NOT FOUND]` text) or bad usage.

### `run_demo.py detect`

| Option | Meaning | Default |
|---|---|---|
| data-source options | see above | |
| `--claim-doc-type NAME` | The form the reporter describes; rule R02 compares it with the logged `doc_type` | the intake's claim |
| `--expect-model NAME` | PH-shaped logs: the model the arm should have used (rule R09) | the intake's expected model |
| `--expect-family gpt4\|reasoning\|gemini` | The family the validator should run in (rule R11) | none (rule R11 does not run) |
| `--against ID` | A second job whose `[Segmenter]` page size is compared (rule R10) | the intake's `compare` job, when it has one |
| `--against-env NAME` | The environment of that second job | the job's environment |

Exit `0`: at least one SUPPORTED hypothesis, or a found trace with no red flag. `3`: inconclusive (no trace, or only PARTIAL hypotheses). `2`: bad usage. The 14 rules (R01 is the "trace found" check; R02 to R15 are hypotheses) are in the next table. A hypothesis cannot be built without evidence lines.

| Rule | Hypothesis | Candidate `root_cause` | Fires in scenario |
|---|---|---|---|
| R02 | The job id may belong to another document than the one reported (logged `doc_type` differs from the claim) | `data_gt` | `wrong_job_id` |
| R03 | The reasoning validator ran out of output budget | `config`, `code`, `model` | `truncated_validator` |
| R04 | A segment failed, was swallowed, and the job ended done with empty fields | `code`, `infra` (by error category) | `silent_segment_failure`, `retry_storm` |
| R05 | Retries across several jobs: a rate-limit or provider window | `infra` | `retry_storm` (PARTIAL for a job without a retry) |
| R06 | The job waited for a worker | `infra` | `queue_backlog` |
| R07 | Model calls queued on the per-process limits | `infra`, `config` | `high_semaphore_wait` |
| R08 | Jobs in one file were run by different builds | `infra` | `build_skew` |
| R09 | The expected model did not serve every request (PH-shaped logs) | `infra` | `cold_start_model_cache` |
| R10 | The two runs did not see the same pixels | `unknown` | `harness_pdf_wrap` |
| R11 | A model is routed to another family than intended | `code` | none (tests only; needs `--expect-family`) |
| R12 | A worker died mid-job and the job was re-run or marked (a retry number on `worker_started`, recovery lines, or result status `stale`); PARTIAL with one sign, SUPPORTED with two | `infra` | none (tests only) |
| R13 | A pipeline step failed | `code`, `infra` | none (tests only) |
| R14 | Lane B returned nothing for its fields | `code`, `config`, `crop_region` | none (tests only) |
| R15 | A degraded step that does not fail the job (PARTIAL only) | `unknown` | none (tests only) |

The thresholds marked `[demo]` are the demo's choices: R07 needs both a waiting share of the summed call time of at least 25 percent and a largest single semaphore wait of at least 1.0 second; R05 needs at least 3 jobs and 30 percent of the file with retries; R08 needs at least 2 jobs per shape. The page-size ratio of R10 is 4/3 with a tolerance of 0.02.

### `run_demo.py report`

Options: the data-source options, `--claim-doc-type`, `--expect-model`. Prints the masked report: aliases for ids (`job-A`), the four-artifact checklist with "NOT DONE (outside this tool)" for the original and the config snapshot, the trace summary as counts, the hypotheses with at most four evidence lines each, the conclusion, and what to ask the reporter. A `Masker` is applied to the whole text. Exit `0` always (also when no trace was found: the checklist then says so); `2` for bad usage.

### `run_demo.py triage`

Runs the trace with `--result` and then `detect` with the same options. Output is "STEP 1: the trace" and "STEP 2: hypotheses". Exit: the exit code of `detect` when the trace was found; `2` when it was not (the second step still runs and prints what exists).

### `run_demo.py latency`

| Subcommand | Options | What it does |
|---|---|---|
| `runs` | none | Lists the nine simulated runs with their execution contract: `base5`, `cand5_same`, `cand5_conc4`, `base5_nocontract`, `cand5_otherset`, `base30`, `cand30_same`, `cand30_slow`, `cand30_retries` |
| `stages` | the data-source options or `--run NAME` | Table per stage: n, mean, median, p90, p95, p99, max. With `--scenario` the contract is "UNAVAILABLE (production logs carry no execution contract per job)"; with `--run` the contract is shown. `--run` wins when both are given |
| `compare` | `--base NAME`, `--cand NAME` (both required) | Identity items, per-run table, then the verdict; the delta and two gates only when comparable |
| `p95` | `--values N N ...` (required), `--swap OLD NEW` | Nearest-rank p95: `index = ceil(0.95 * n) - 1` of the sorted values; with `--swap` the same documents with one value replaced; the table of which value is p95 by n |

`compare` verdicts: `PASS` (all six identity items equal: a delta is printed with the contract), `NOT_COMPARABLE` (at least one differs: no delta), `UNAVAILABLE` (at least one is missing: no delta; a missing value is never read as equal). Gates, evaluated only for a comparable pair: p95 of the candidate at most +25 percent against the baseline, and at most 5 percent of documents with a retry. A run with n below 20 carries the warning that p95 equals the maximum. Exit codes: `0` comparable and both gates pass; `1` comparable and a gate fails; `3` NOT_COMPARABLE or UNAVAILABLE; `2` bad usage (unknown run name, which lists the valid names). `runs`, `stages` and `p95` exit `0`.

### Helpers

| Command | What it does | Exit |
|---|---|---|
| `python3 -B tools/capture_expected.py` | Re-runs every command of `EXPECTED_OUTPUT.md` and rewrites the file (the only demo command that writes outside `work/`) | 0 |
| `python3 -B tools/capture_expected.py --check` | Prints PASS or FAIL without writing | 0 PASS, 1 out of date |
| `python3 -B tools/check_parity.py [--workspace ROOT]` | Parses the real service and workspace source with `ast` and compares event names, components, stages and dimensions, reasoning prefixes and budgets, the six trace markers, the `root_cause` list and the tracks. Prints `info:` lines for emitted events the demo does not generate, then PASS or the differences | 0 parity, 1 a difference, 2 no checkout found |

`check_parity.py` finds the workspace root three levels above the demo folder by default. It imports nothing and runs nothing from the real code.

### The tests

```
python3 -B -m unittest discover -s tests
```

110 tests, about 7 seconds, exit `0` when all pass.

### Small oddities of the demo

- `scenarios` and `matrix` ignore `--help` and run; `triage --help` prints the help of `trace`.
- `latency compare` prints `VERDICT: PASS` even when a gate line below it says FAIL: the verdict is about comparability, the exit code (`1`) is the gate.
- `report` exits `0` even when no trace was found; `detect` exits `3` and `trace` exits `2` in that case.
- `latency stages` takes `--run` over `--scenario` without a warning when both are given.
- `detect --scenario cold_start_model_cache` exits `0` for the verdict `MIXED`; the real `ekyc_model_check.py` exits `2` for every verdict except `MODEL_CONFIRMED`. The demo's exit code means "a hypothesis is supported", not "the model was confirmed".
- `detect --job <unknown id>` on a scenario that has other jobs reports "no trace" (exit `3`), the same as an expired job.
- To compare a harness job, give its environment: `trace --scenario harness_pdf_wrap --env harness --job sim-job-0032`; `detect --scenario harness_pdf_wrap` finds the second job through the intake note.
- Exception texts are never printed: each failure is reduced to a category (`truncated_output`, `rate_limit`, `timeout`, `connection`, `server_error`, `bad_request`, `other`).

---

Related: [[Appendix F: Demo Repo Exercise]] | [[Appendix H: Demo Repo Location and Mapping to Production]] | [[4. The Triage Procedure from Job ID to Track]] | [[9. Live Demo: The Trace Triage Demo Repo]]

Navigation: Previous: [[Appendix B: Glossary and FAQ]] | [[Home]] | Next: [[Appendix D: Event and Field Catalogue]]
