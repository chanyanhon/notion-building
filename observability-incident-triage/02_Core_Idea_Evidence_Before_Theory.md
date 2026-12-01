# 2. Core Idea: Evidence Before Theory

Navigation: Previous: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[Home]] | Next: [[3. What We Can See: Telemetry and Job Records]]

---

**Time:** 4 minutes.
**Say this:** "Do not ask what is wrong yet. Ask what we have. Four artifacts come first, always in the same order: the trace of one job id, the original file with its hash, the config that was deployed, and the stored result. A theory is allowed only after those four exist. The triage is a funnel: symptom, then evidence, then a root-cause bucket, then a track. Each step narrows the question and each step leaves something you can show an auditor."

## The idea

A theory is cheap and an artifact is not, so teams spend their first hour on theories. The idea of this series is to reverse the order. The first hour produces artifacts. The theory that survives the artifacts is the root cause.

## The four first artifacts

| # | Artifact | What it answers | How it is collected (read-only) | Where it is kept |
|---|---|---|---|---|
| 1 | The trace of one job id | Did the job run, in which environment, on which path, how long did each stage take, did anything fail or retry | `trace_job.py --env <dev\|uat\|prod> --job <id> --ticket <T>` | The case's evidence folder (git-ignored) |
| 2 | The original file with its hash | Is this the document the reporter means, and is the reporter's copy the same file | Read-only listing and copy from the original-document store, then a SHA-256 | The case's data folder, hash recorded in the case |
| 3 | The deployed config snapshot | What the service was configured to do at the moment of the report | `config_snapshot.py backup --env <env> --ticket <T> --filter <country>#<form> --label before` | The case's evidence folder |
| 4 | The stored result | What the service actually returned for that job, field by field, with confidence | `trace_job.py ... --result` (a read of the job record) | A scratch folder outside git, because it holds document values |

ILLUSTRATIVE example of the four on one report. A reviewer says a handwritten date field "came out wrong" on a claim form. The engineer records the job id and environment (artifact 1 starts), saves the trace and the stored result, fetches the original and notes its size and hash, and snapshots the config for that country and form. After these four steps, which are read-only, the questions are concrete: does the original show the field the reviewer means, did the lane that reads that crop run, what was the page size, and what does the stored result hold for that field. No theory was needed to get here.

Artifact 4 exists because the trace cannot hold the answer. The service log truncates the final worker success line, so the full field list is never in the logs. The stored result is a separate read. The tool prints only counts of fields and non-null fields, never values.

## The funnel

```mermaid
flowchart TD
  A["Symptom: a report with a screenshot or a sentence"] --> B["Collect the four artifacts"]
  B --> C{"Job found and original matches the report?"}
  C -->|no| D["Ask the reporter: wrong id, wrong environment or edited image"]
  C -->|yes| E{"Reproduced on the deployed build and config?"}
  E -->|no| F["Bucket: not_reproducible or data_gt, with repeat counts as proof"]
  E -->|yes| G["Name the bucket: config, postprocess, code, data_gt, model, infra"]
  G --> H{"Track"}
  H --> I["accuracy: change config or rules"]
  H --> J["contract: shape the value at the API boundary"]
  H --> K["defect: failing test first, then code"]
```

The diagram is the whole method. Page 4 fills in the steps, page 5 teaches the trace, page 6 lists the evidence each bucket needs.

## Buckets and tracks are different things

The case tool accepts a root cause from this list: `unknown`, `config`, `prompt`, `postprocess`, `crop_region`, `model`, `code`, `data_gt`, `infra`, `not_reproducible`. It accepts a track from this list: `accuracy`, `contract`, `defect`. The bug-fix agent's table groups prompt and crop under config and treats a contract problem as root cause `code` with track `contract`. The bucket says where the cause lives; the track says which workflow fixes it. A model or infra finding has no track in this workflow: it goes to the owner of the model or the platform.

## Evidence is not a verdict

The funnel allows a stop that is not a fix. If the evidence does not support any bucket, the honest output is "unknown" with a list of what was checked. Case AO is the example. A closed ticket that had passed UAT failed again in repeated runs. The image, the config and the input all matched the earlier pass, and the cause stayed unknown. The record says what was proven (the inputs were identical) and what was not (why the output changed). That record is more useful than a guess, and it is exactly what the funnel is built to produce.

## One example where the order mattered

Case AS. A response schema showed a field, but the data for that field was null. The tempting theories are a code bug or a config gap. The evidence order from the workspace lessons is different: first the job's log lines (did the step run and succeed), then the stored result (which keys are actually present), then the image build history (which branch was built; feature branches can be built and deployed by hand). The API release and the worker release are two separate deployments, and nothing enforces the same image tag on both. The working explanation was a skew between the two, not a defect in the field. Nobody can read the live pod image tag from the sandbox, so the cause could only be inferred from the three artifacts, and the case says so.

## Who decides what

| Decision | Who | Evidence they need |
|---|---|---|
| The environment and the job are the right ones | The engineer with the reporter | Trace found, original matches the report |
| A bucket and a track | The engineer, recorded in the case | The four artifacts and, for a change, a reproduction |
| A consumer-facing choice (empty value, type change, stored jobs) | The user, asked and recorded | Options with their reach; never decided by the assistant alone |
| "Not reproducible, no change shipped" | The user | Repeat counts on the deployed build |
| Anything that writes (push, deploy, table write, ticket comment) | The user, after an explicit approval | Not part of triage; the ask-before list of the workspace rules applies |

Triage itself writes nothing outside the case folder. That is why the first hour can start before anyone approves anything.

## What this model does not give you

It does not make the telemetry complete. Some facts are never logged: document values, per-field timing, provider-side queueing. It does not give you a time-box either; the repository documents none. It gives a repeatable order and a record of what was and was not seen. Page 3 lists the gaps.

## Key takeaways

1. Collect four artifacts before any theory: the trace, the original with its hash, the deployed config, the stored result.
2. The funnel is symptom, evidence, bucket, track; each step can end with "ask the reporter" or "unknown".
3. A bucket says where the cause lives; a track says which workflow fixes it. They are different lists.
4. The trace cannot hold the final result; the stored result is a separate read, and its values stay out of chat, tickets and notes.
5. An evidence-based "unknown" is a valid outcome; a guess is not.

---

Related: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[3. What We Can See: Telemetry and Job Records]] | [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]]

Navigation: Previous: [[1. Why Triage Takes Days When It Should Take Minutes]] | [[Home]] | Next: [[3. What We Can See: Telemetry and Job Records]]
