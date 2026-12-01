# 1. Why Triage Takes Days When It Should Take Minutes

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Evidence Before Theory]]

---

**Time:** 3 minutes.
**Say this:** "Most of the days in a triage are not spent finding the bug. They are spent waiting for a job id, searching the wrong environment, analysing a cropped copy, discovering that the logs have gone, or arguing about a theory before anybody opened the trace. Each of these is a process failure, not a technical one, and each has a cheap fix."

## The situation in one picture

A BU report arrives. It is short: a screenshot, a sentence such as "it failed again", sometimes a job id. The pipeline behind it has an API, a queue, a worker, two model lanes, a validator and a job table. Every one of those leaves traces, but only for a limited time, only in the environment where the job ran, and only if someone asks for the right job.

The repository documents no time-box for this first step. The title of this series says "in minutes" as an aspiration. Where this series gives a target, it is labelled ILLUSTRATIVE guidance.

## Five slowdowns

| # | Slowdown | What it looks like | What it costs |
|---|---|---|---|
| 1 | No usable job id | A screenshot only, or an id that belongs to another document | Hours of waiting for a reply, then a trace of the wrong job |
| 2 | Wrong environment | The search runs in DEV; the job ran in UAT or production | A false "not found" and a wrong theory about expiry |
| 3 | Edited image | The sender cropped or resized the picture before attaching it | Analysis of a different input than the service received |
| 4 | Expired evidence | Logs and the stored result are gone when someone looks | The original run can never be re-read; only a new run can be |
| 5 | Theory before evidence | "It must be the model" before the trace is open | A fix for something that was not broken, or an arm that never ran the intended model |

### Slowdown 1: no usable job id

ILLUSTRATIVE vignette. A reviewer writes that a date on a form "came out wrong again" and attaches a photo. There is no job id. The engineer asks for one; the answer takes a day; the id that arrives belongs to a different form. In Case H the sender quoted a wrong job id: the document stored for that id did not show the field the report described. The trace was found, but it described another document; the sender's own image was read correctly in all ten repeated runs, and the report was closed as not reproduced pending a retest with a real id.

The repository rule: put the job id in the case record at once, because DEV and UAT logs and job records expire. Check that the stored original shows the field the sender described before any analysis.

### Slowdown 2: wrong environment

ILLUSTRATIVE vignette. An engineer searches DEV for a job id and gets "no events". The conclusion "the logs expired" is wrong: the job ran in UAT. The bug-fix agent states the hint plainly: "a UUID not in DEV is often UAT". The trace tool also prints "try another environment: dev, uat or prod; DEV logs expire" and exits with code 2 when it finds nothing. Absence of events in one environment proves nothing about the others.

### Slowdown 3: the edited image

ILLUSTRATIVE vignette. A sender crops a form to show "the problem area" and attaches the crop. The engineer opens the crop and sees a clear value. The service received the full page, where the same value sits in a small box near a stamp. The agent's rule is that the S3 original is the golden source, because the sender may crop or edit the image and mislead the analysis. Compare the sender's copy with the original by hash and by dimensions, and write down any difference.

### Slowdown 4: expired evidence

ILLUSTRATIVE vignette. A report arrives on a Monday about a job from the previous week. The trace tool finds nothing and the stored-result read prints "job record not found (records expire in DEV)". No retention period for DEV or UAT logs and job records is documented in the repository; the only statement is that they expire. The agent's remedy for an expired UAT record is to rerun the sender's document through the UAT API and record the new job id; it is never skipped.

### Slowdown 5: theory before evidence

Case Q is the cleanest example. A model change for a PH ID-card flow was deployed as a configuration version and read back correctly. Two arms of a comparison were run. The differences between the arms were the size of the differences between repeats of the same arm. The cause was in the logs all along: the configuration is read once per warm container, and the containers that served the whole candidate window had started before the new version existed. The new model name never appeared in any log line. About six configuration loads were logged in four hours. The first hypothesis ("the new model is no better") was wrong because the arm had never run the new model.

## The same report, before and after

ILLUSTRATIVE. The table shows the first message of a report as it often arrives, and the same report when the first hour follows the series.

| | Often arrives as | After the first hour |
|---|---|---|
| Identity | "The date was wrong again" | One job id, one environment, one time of call |
| Input | A photo of the form | The stored original, with file name, size and SHA-256, compared with the photo |
| Evidence | A theory ("the new model") | A saved trace, a stored result, a config snapshot |
| Status | Open, owner unclear | A bucket and track proposed, or one specific question sent to the reporter |
| Record | A chat thread | A case record that an auditor can read without seeing a document value |

The difference is not effort. It is that every item in the right column can be produced by a read-only step, in the same order, by anyone on the team.

## Who feels each slowdown

| Slowdown | Felt first by |
|---|---|
| No usable job id | The PM or BU liaison, who owns the reply |
| Wrong environment | The engineer, who sees a false "not found" |
| Edited image | QA, who cannot reproduce what the engineer saw |
| Expired evidence | The auditor and the director, who cannot be shown the original run |
| Theory before evidence | Everyone, because the wrong fix is shipped or an experiment arm is wasted |

## What the five have in common

None of them needs a clever tool. Each needs one recorded check at the start: a job id in the case, an environment named, a hash of the original, a trace saved the same day, a model name read from the log before an arm counts.

```text
Slow triage  = waiting + searching + analysing the wrong thing + arguing
Fast triage  = the same four artifacts, collected in the same order, every time
```

## Key takeaways

1. A triage is slow mostly because of process gaps (id, environment, input, expiry, theory), not because the bug is hard.
2. No time-box for triage is documented; "in minutes" is an aspiration, and targets in this series are ILLUSTRATIVE.
3. Absence of events in one environment proves nothing about the others.
4. The sender's copy of an image is a lead; the stored original is the evidence.
5. Expiry has no documented period: capture the trace the day the report arrives.

---

Related: [[2. Core Idea: Evidence Before Theory]] | [[4. The Triage Procedure from Job ID to Track]] | [[Appendix A: Templates]] | [[Appendix G: Common Mistakes]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Evidence Before Theory]]
