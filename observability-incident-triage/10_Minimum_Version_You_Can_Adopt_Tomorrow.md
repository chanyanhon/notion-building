# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Trace Triage Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need our tooling to start. You need seven habits and one page of notes per report. Tomorrow morning, when the next report arrives, do these things in this order. The tools in this series make the habits faster; they do not make them possible. I will also tell you what this approach is not, and when it is more than you need."

## The seven rules

| # | Rule | What it costs | What it prevents |
|---|---|---|---|
| 1 | Ask for the job id, the environment and the time of the call, copied from the response | One message | Hours lost on a wrong id or the wrong environment (Case H) |
| 2 | Write the id and the environment into the case note at once | One line | Expiry: DEV and UAT records expire, with no documented period (Case AX) |
| 3 | Save the trace of that job the same day, in every environment where it might live | A filter on the job id | A false "not found"; a theory built on nothing |
| 4 | Fetch the stored original, record its hash and size, and compare with the reporter's copy | A download and a hash | Analysis of an edited screenshot (Case AW) |
| 5 | Snapshot the deployed config before anything changes | One read-only copy | "It worked yesterday" with nothing to compare |
| 6 | Write the bucket and the track only with the evidence next to it, or write "unknown" with what was checked | A table row | Fixes for what was not broken (page 6) |
| 7 | Reproduce on the deployed config with the original bytes before changing anything; for a defect, write a failing test first | Repeats | A shipped fix that never saw the failure |

If your service has no job id in every log line, rule 3 becomes your first engineering task: inject the id into every record once, at request start and at worker start.

## The one-page note

Copy this into any ticket or document. Keep values out of it: field names, counts, hashes and ids only.

```text
Report:        <date, who, which field, what was expected (name, not value)>
Environment:   <dev | uat | prod>, job id <id>, time of call <time>
Trace saved:   <yes/no, where, events found, retries, waits, failed segments>
Original:      <file name, size, SHA-256, matches reporter's copy yes/no>
Config:        <snapshot taken yes/no, which build>
Bucket/track:  <bucket, track, or "unknown" and what was checked>
Repro:         <N of N repeats on the deployed config, or the failing test>
Decision:      <who, when, what; no-ship counts as a decision>
```

Appendix A holds the longer templates.

## A first week

| Day | Do |
|---|---|
| 1 | Start the one-page note for every report; add the job id question to the first reply |
| 2 | Agree where traces and originals are stored, and who may read them |
| 3 | Pick one recent report and rebuild its timeline from the logs using page 5 |
| 4 | Agree the first-hour targets as a team (page 4 shows ILLUSTRATIVE ones; none is documented in the repository) |
| 5 | Review three notes: is every bucket backed by evidence, and is every "unknown" explained? |

## Two checks that cost almost nothing

- Add one regression test for every observability change that touches a request path (Case AV: a latency timer without its import returned HTTP 500 at submit).
- Run the test suite in a shell without a cloud profile exported (Case AN: with a profile exported, the suite reached the real service).

## What this approach is not

| It is not | Because |
|---|---|
| A guarantee of a fast answer | No time-box is documented; "in minutes" is an aspiration. It guarantees the same first hour every time |
| A monitoring or alerting system | It starts from a report with a job id; it does not detect incidents |
| A replacement for platform telemetry | Broker, cluster and autoscaling metrics are not application events |
| A way to read document values | By design the logs hold none; the stored result does, and its values stay out of notes and tickets |
| A statistical latency method | A p95 from five documents is the maximum; use it as a screen |
| An approval | A trace, a smoke or one repeat is not a DEV, UAT or production approval |
| A reason to blame a model or a provider | Wording follows the evidence: "not caused by a change in our code or configuration", nothing stronger |

## When this is overkill

- A single developer who owns the service and the document, and can read the log in one sitting; a short note is enough.
- A reproducible local bug with a failing test; the trace and the original add nothing to it.
- A prototype with no deployed environment, no reporters and no expiring evidence.
- A one-off question ("how long did this run take?") that is answered by one event.

Even then, keep rules 2 and 4: the id in the note and the original with its hash cost a minute and are the two things that cannot be recovered later.

## Key takeaways

1. Seven rules, one page of notes: job id, environment, trace, original with hash, config snapshot, bucket with evidence, reproduction.
2. The order is the method; the tooling only speeds it up.
3. "Unknown" with a list of what was checked beats a guess.
4. This is a triage method, not monitoring, not an approval and not a time guarantee.
5. If it is overkill for your case, keep the job id and the original's hash; they cannot be rebuilt afterwards.

---

Related: [[4. The Triage Procedure from Job ID to Track]] | [[6. Root-Cause Buckets and the Evidence Each Needs]] | [[8. Case Studies: Incidents and What the Evidence Showed]] | [[Appendix A: Templates]] | [[Appendix E: Triage Decision Rules]]

Navigation: Previous: [[9. Live Demo: The Trace Triage Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
