# 4. The Triage Procedure from Job ID to Track

Navigation: Previous: [[3. What We Can See: Telemetry and Job Records]] | [[Home]] | Next: [[5. Reading a Trace: Timelines, Latency and Red Flags]]

---

**Time:** 6 minutes.
**Say this:** "This is the order, and the order is the point. Record the job id. Name the environment. Save the trace. Fetch the original and hash it. Snapshot the config. Only then classify. The repository documents no time-box for any of it, so I will not invent one; I will show you an illustrative budget that is clearly labelled as ours. And I will show what we ask the reporter, because half the delay is in that message."

## Where the procedure lives

The ordered steps are Phase 0 of the BU Bugfix agent (`.github/agents/bu-bugfix.agent.md`). Each step is a checklist item in the ticket's case record (`p0_git`, `p0_context`, `p0_jira`, `p0_trace`, `p0_document`, `p0_config`, `p0_classify`), and the case tool refuses to finish a session while the record is invalid. This page explains the steps that matter for triage; later phases (plan, experiment, deploy) belong to the companion presentation on the bug-fix workflow.

## The steps

| Step | Action | Tool or source | What you record | Read-only |
|---|---|---|---|---|
| 1 | Put the job id in the case record at once | `case.py` | The id, in the private case folder only | yes |
| 2 | Find the environment; ask if unknown | The reporter, then the trace tool | Environment name; "a UUID not in DEV is often UAT" | yes |
| 3 | Save the trace | `trace_job.py --env <env> --job <id> --ticket <T> --result [--label <name>]` | Events file in the evidence folder; marker counts; counts of fields and non-null fields | yes |
| 4 | Read the trace | The events file | Features and channel, profile ids, page size and crops, per-crop times, lane-merge counts, HIGH and LOW totals, errors and retries | yes |
| 5 | Fetch the original (mandatory) | Read-only list and copy from the original-document store | File name, size, SHA-256, extension; hash and size compared with the reporter's copy | yes |
| 6 | Snapshot the deployed config | `config_snapshot.py backup --env <env> --ticket <T> --filter <country>#<form> --label before` | A canonical copy in the evidence folder; later `diff` shows key names only | yes |
| 7 | Classify the root cause and set the track | `case.py update <T> --root-cause <bucket> --track accuracy\|contract\|defect` | Bucket and track | no (writes the case record only) |
| 8 | Reproduce before any change | Accuracy and contract: the reporter's value on the deployed config. Defect: a failing unit test on the base branch | Repeat counts, test name | yes for the reproduction |

Notes on the steps:
- Step 3: use one `--label` per job when a ticket has several jobs; otherwise the second run overwrites the first events file. The `--days` option is a search window (default 30), not a retention period.
- Step 3: `--result` saves the full stored result to `/tmp/<ticket>_scratch/job_result_<id>.json` (ticket lower-cased, dash removed); copy it into `evidence/`. If the trace finds nothing, the tool prints `[NOT FOUND]` with the hint to try another environment and exits with code 2. If the stored result is missing, it prints "job record not found (records expire in DEV)".
- Step 3: if the single sign-on session has expired, ask the user to log in and wait. The step may be skipped only if the user says so, with a recorded reason.
- Step 4: the tool's marker summary counts six patterns only: the segmenter page line, `lane_merge_completed`, the validation line, the pipeline completed line, the secondary-lane segment lines and error words (`ERROR`, `Traceback`, `Exception`). The `[V3] ... FAILED` line is logged at ERROR level, so the generic error count includes it, but the summary never names it: a count of 1 does not say which segment failed or why. It does not count retries, waits or truncation as such. Read the events file for those.
- Step 5: if the original-store prefix is empty, try the other prefix, then ask. Rename an extension-less object by its real format (rename only, never convert or re-encode); the SHA-256 is unchanged by a rename. All analysis uses the original; the reporter's copy is kept as `<name>_bu_copy`.
- PH is different: its DEV logs carry provider events and one configuration-load line per cold start, with no job id, so the trace tool does not apply; the model-check and app-config snapshot scripts replace it.
- Case folder layout: the case folder holds the record, the handoff, the data folder (original and a one-row ground-truth file only) and the evidence folder. Scratch scripts and any file holding document values go to a scratch folder under `/tmp`.

```mermaid
flowchart TD
  S["Report arrives"] --> J["Record job id and environment"]
  J --> T["Save trace and stored result"]
  T --> F{"Events found?"}
  F -->|no| X["Try another environment, else rerun the document on UAT and use the new id"]
  X --> T
  F -->|yes| O["Fetch original and hash it"]
  O --> M{"Original shows the reported field and matches the reporter's copy?"}
  M -->|no| Q["Ask the reporter for the file or a correct id"]
  M -->|yes| C["Snapshot deployed config"]
  C --> B["Classify bucket and track"]
  B --> R["Reproduce on deployed config or write a failing test"]
```

## What to ask the reporter

This is series guidance, built from the steps above; it is not a form in the repository.

1. The job id, copied from the response of the call, not retyped.
2. The environment and the time of the call.
3. The field that looks wrong, as a name, and what was expected (the value goes into a private record, not the ticket thread).
4. The original file, not a screenshot, if they hold it.
5. Whether the same file fails again, and how often.
6. Whether anything changed on their side since the last good run.

Appendix A holds the intake form.

## Time-boxes: none documented

The repository documents no time-box for Phase 0. The only time-like rules are to trace the day the ticket arrives, to cap the field-diagnostic loop at three rounds, and to kill a probe run that takes about three times the normal time. The table below is series guidance, ILLUSTRATIVE, and has not been measured.

| Stage | ILLUSTRATIVE target |
|---|---|
| Job id and environment recorded | 5 minutes |
| Trace and stored result saved | 10 minutes |
| Original fetched and hashed | 10 minutes |
| Config snapshot saved | 5 minutes |
| First bucket proposed, or a specific question sent to the reporter | 10 minutes |

If a stage cannot meet its target, the right move is to record why and ask, not to skip the stage.

## Reproduce before fix

An accuracy or contract report is reproduced on the deployed config before anything changes: the reporter's value is produced again from the original bytes at the production page size. A defect is reproduced by a failing unit test on the base branch. A fix that never saw the failure is a guess. Case E is the negative example: the report did not reproduce on the current build, nothing was shipped, and the result was recorded as a documented negative result. The proof was the repeat count on the deployed build, not an opinion.

## Key takeaways

1. The order is: job id, environment, trace, original and hash, config snapshot, classification, reproduction.
2. Every step before classification is read-only; the original, not the reporter's copy, is the input.
3. The trace tool counts only six markers; retries, waits and truncation need reading, and a failed segment shows up only as an unnamed error count.
4. No time-box is documented; targets in this series are ILLUSTRATIVE and unmeasured.
5. Reproduce on the deployed config (or with a failing test) before any change.

---

Related: [[3. What We Can See: Telemetry and Job Records]] | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[Appendix C: Command Reference]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[3. What We Can See: Telemetry and Job Records]] | [[Home]] | Next: [[5. Reading a Trace: Timelines, Latency and Red Flags]]
