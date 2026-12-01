# 4. Evidence First: Intake, Trace, Original and Parity

Navigation: Previous: [[3. The Ticket Lifecycle]] | [[Home]] | Next: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]]

---

**Time:** 7 minutes.
**Say this:** "Before we touch a hint, a rule or a model, we collect evidence, and we collect it on day one, because logs and job records expire. We read the trace. We download the original document that the job stored, not the screenshot in the ticket. We reproduce the wrong value on the deployed config. Only then do we name a cause. If we cannot reproduce it, the correct result is a written 'not reproduced', not a fix."

## Why evidence comes first

Phase 0 has seven steps and none of them changes anything. They exist so that every later claim ("the cause is the crop", "it is fixed") rests on something a second person can look at.

| Step | What it proves | Output in the case |
|---|---|---|
| p0_git | Work happens in an isolated worktree on `fix/<ticket>`; the workspace repo is clean | Worktree path, branch and base commit in the evidence text |
| p0_context | The profile, the project knowledge and the form's knowledge file were read | A done mark |
| p0_jira | The ticket and all its comments were read | A done mark; the current Jira status |
| p0_trace | What the service did for the job | A trace file and the stored result in `evidence/` |
| p0_document | The original document and its hash | File name, size, SHA-256, extension |
| p0_config | The deployed config before any change | A "before" backup in `evidence/` |
| p0_classify | Root cause and track | `root_cause` and `track` in the record |

## The trace

Put the job id (a UUID) in the case at once. DEV and UAT logs and job records expire, so the trace is run on the day the ticket arrives (Case AX is what happens otherwise: the record had expired and the document had to be rerun on UAT, with a new job id).

Tool: `trace_job.py`. Options (verified in the script): `--env dev|uat|prod` and `--job` and `--ticket` are required; `--days` (default 30) sets how far back to look; `--label` names the events file; `--result` also reads the complete stored result from the job table and saves it to a scratch folder; `--project` selects the project. It is read-only against the cloud: it writes the raw events to `evidence/job_events_<env>[_<label>].txt`, prints only marker counts, and exits with code 2 when no events are found (try the other environment).

Why `--result`: the service log truncates the final "Task succeeded" line, so the trace never holds the full field list. The stored result holds all `fields` and the `confidenceResults`. Read values and confidence from that file, not from the log line. Copy it into `evidence/` (git-ignored). Never quote the values in chat, Jira or knowledge.

For a ticket with more than one job, add `--label <name>` per job. Without it the events file has one fixed name per ticket and the second run replaces the first (Case BN).

What to write down (without values): which features and channel ran, the profile ids, the page size the segmenter saw and the crops, per-crop timings, how many fields the lane merge returned, and what the final value looked like in kind (empty, wrong format, wrong content). For the PH project the DEV logs are provider events without a job id, so `trace_job.py` does not apply; two other scripts (`ekyc_model_check.py`, `appconfig_snapshot.py`) are used instead.

If the login to the cloud service has expired, the agent asks the user to log in and waits. By the agent's rule the step may be skipped only if the user says so; the machine only checks that a reason exists. Record it: `case.py step <TICKET> p0_trace skipped --reason ...`. A login that expired and a trace that was never run, with no reason recorded, is Case BD.

The series "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes" goes deep on reading the trace.

## The original document is the golden source

BU often crops or edits the image they attach. The job, however, stored the file that was uploaded. That stored file is the evidence (Case AW: an edited screenshot misled the analysis; the stored original decided).

The step `p0_document` is mandatory even when Jira or the user already supplied an image.

1. List and copy the original from the UAT storage with read-only commands, using the job UUID as the folder name. Classification tickets and extraction tickets use two different prefixes; if one is empty, try the other, then ask. Never turn off certificate checks.
2. The stored object usually has no file extension. Run `file` on it and rename it with the extension of its real format (rename only, never convert or re-encode). The hash does not change by renaming.
3. Record the file name, size, SHA-256 and extension in the case. Do not quote the contents anywhere.
4. If a Jira or user copy exists, keep it as `<name>_bu_copy`, compare hash and dimensions with the original, and note any difference (cropped, resized, re-encoded).
5. All analysis, smokes and experiments use the original. For a PROD ticket the PROD storage is used instead.

Layout rule from page 2: `data/` holds only the original and `ground_truth_partial.csv`. Write that one-row ground truth (two header rows, confirmed cells filled, everything else empty) as soon as the expected value is confirmed.

## Parity: reproduce before you fix

Parity means: send the original uploaded bytes, at the production page size, through the deployed config, and see the BU value. Only then is a change a fix and not a guess.

| Parity item | Why |
|---|---|
| The original bytes, not an edited copy | The BU copy may hide or create the problem (Case AW) |
| Production page size | The evaluation harness once rendered images larger than production did (Case AU) |
| The deployed config, snapshotted read-only | You need the "before" for the diff and the rollback |
| The same environment | A job id that is not in DEV is often in UAT; ask if unknown |

Config snapshot: `config_snapshot.py backup --env <env> --ticket <TICKET> --filter <country>#<form> --label before` (read-only).

## Classify the root cause and set the track

| Bucket | Typical evidence | The fix lives in | Track |
|---|---|---|---|
| config | misread, crop misses the field, hint wording | profile or feature config JSON | accuracy |
| postprocess | formatting only | postprocess rules | accuracy |
| code | merge or lane logic, decoding, crash, wrong type | Python plus a unit test | defect (or accuracy) |
| data_gt | ground truth wrong, illegible, wrong document type | ground truth or BU decision | none |
| model, infra | timeouts, provider change | operations, not this workflow | none |
| code (contract) | value right, shape or type wrong for the consumer | API boundary plus a feature-config switch | contract |

Config is not always enough. In Case AE a crop ran, the second lane returned null, and the old merge kept the first lane's wrong value: the fix was code.

Two tracks start differently:
- **Contract track.** Write two or three design options with their blast radius before any code. Prefer shaping at the API boundary behind a per-form config key, because the confidence step compares text and non-text values inside the pipeline break HIGH and LOW. Ask the consumer-facing decisions. The series "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message" has the detail.
- **Defect track.** Reproduce first: write a failing unit test on the base branch and, if possible, run the BU document through the local service. Record the failure before any fix.

## When the bug does not reproduce

If the original on the deployed or current config gives the right value, the outcome is a negative result with evidence, not a change. In Case E nothing was shipped and the note was written down. In Case H the reporter's job id showed a different document; the right job did not reproduce, and a retest was requested. The scenario list (S04, S16) has the matching closing states: closed with our own UAT job id as proof.

The harder version is a pass that later fails again with identical code, config and input (Case AO, scenario S25). The workflow answer is to take a fingerprint at every UAT pass (build, config backup hashes, document hash, job id, repeat counts), and, when it fails later, capture the same items again, diff them and repeat the document. All controlled inputs equal means the cause is outside our change; any difference is drift. The wording stays factual and never blames.

## Key takeaways

1. Phase 0 changes nothing and proves everything: trace, original, config before, root cause, track.
2. Run the trace on the day the ticket arrives; use `--result` for the full field list and `--label` for more than one job (Cases AX, BN).
3. The stored original, not the attached screenshot, is the evidence; record hash and extension, compare any BU copy (Case AW).
4. Parity first: same bytes, production page size, deployed config; if it does not reproduce, write "not reproduced" (Cases E, H).
5. Set the track now: contract needs options and consumer decisions first; defect needs a failing test first.

---

Related: [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Appendix C: Command Reference]] | [[Appendix D: Reference Example, the 30-Step Workflow]]

Navigation: Previous: [[3. The Ticket Lifecycle]] | [[Home]] | Next: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]]
