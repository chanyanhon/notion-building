# Observability and Incident Triage: From a Job ID to a Root Cause in Minutes

> Paste this page as the Notion HOME page. Create the sub-pages first (files 01 to 10, A1 to A8), then replace each "[[Page title]]" with an @mention of that page so Notion builds the backlinks.

**Owner:** <your name>
**Last reviewed:** 2026-11-27 (facts checked against the repository on this date; the repository wins if they disagree)
**Audience:** AI engineers who triage BU reports, SRE and DevOps who own the telemetry, PMs and BU liaisons who write the first message, QA who decide reproduce or report, auditors who read the evidence trail, and the director who asks "when will we know"
**Length:** 30 minutes (core path) or about 61 minutes of talking plus the 75-minute exercise (about 2 hours 15)

---

## The idea in one sentence

A BU report becomes an answer quickly only when the first hour collects the same four artifacts every time (the trace of one job id, the original file with its hash, the deployed config, the stored result), and only then lets anyone name a root-cause bucket; "in minutes" is the aspiration of the title, not a documented target.

## Who this is for

You may recognise these problems:
- A report arrives as a screenshot and a sentence ("it failed again") with no job id, or with a job id that belongs to another document.
- Nobody is sure whether the job ran in DEV, UAT or production, and the search starts in the wrong place.
- The image in the ticket was cropped by the sender; the analysis ran on the copy, not on the file the service received.
- The logs or the job record expired before anyone looked.
- Three people hold three theories (the model, the config, the code) and nobody has opened the trace.
- A job ends "done" with empty fields, and no error appears anywhere the reporter can see.
- Two latency numbers are compared and they came from different concurrency, a different provider route or a different reasoning effort.
- A closed ticket passes in UAT and fails again, and nobody can say what changed.

## Two ways to present this

| Path | Pages | Time |
|---|---|---|
| Core path | 1, 2, 3, 4, 5, the demo walk-through from 9, and 10 | 30 minutes |
| Extended path | All numbered pages, plus Appendix F as a hands-on exercise | about 61 minutes of talking plus the 75-minute exercise (about 2 hours 15) |

Core path timing: page 1 (3 min), page 2 (4 min), page 3 (5 min), page 4 (6 min), page 5 (6 min), page 9 shortened to the three key commands (3 min), page 10 (3 min). That is 30 minutes. The extended path adds page 6 (6 min), page 7 (8 min), page 8 (10 min) and the rest of page 9 (7 min), which is 31 minutes more.

## Perspective table

Read the page that answers your question first.

| You are | Your main question | Start here | Then |
|---|---|---|---|
| Director or manager | How fast can we answer a BU report, and who decides when the evidence is not enough? | [[2. Core Idea: Evidence Before Theory]] | [[1. Why Triage Takes Days When It Should Take Minutes]], [[8. Case Studies: Incidents and What the Evidence Showed]] |
| PM or BU liaison | What do we need from the reporter so the first hour is not wasted? | [[1. Why Triage Takes Days When It Should Take Minutes]] | [[Appendix A: Templates]], [[Appendix B: Glossary and FAQ]] |
| AI engineer | How do I read a trace and decide between config, code, data and model? | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | [[6. Root-Cause Buckets and the Evidence Each Needs]], [[Appendix D: Event and Field Catalogue]] |
| SRE or DevOps | Which events exist, which are missing, and what can the logs not tell me? | [[3. What We Can See: Telemetry and Job Records]] | [[Appendix D: Event and Field Catalogue]], [[7. Latency and the Execution Contract]] |
| QA | When is a report reproduced, and when is it proven not reproducible? | [[4. The Triage Procedure from Job ID to Track]] | [[Appendix E: Triage Decision Rules]], [[Appendix F: Demo Repo Exercise]] |
| Auditor | Which evidence exists for a triage verdict, and does it contain document values? | [[2. Core Idea: Evidence Before Theory]] | [[Appendix E: Triage Decision Rules]], [[Appendix G: Common Mistakes]] |
| New joiner | What is one job id good for and in which order do I use it? | [[3. What We Can See: Telemetry and Job Records]] | [[4. The Triage Procedure from Job ID to Track]], [[9. Live Demo: The Trace Triage Demo Repo]] |

## Contents

| # | Page | What you get | Time |
|---|---|---|---|
| 1 | [[1. Why Triage Takes Days When It Should Take Minutes]] | Five slowdowns (no usable job id, wrong environment, edited image, expired evidence, theory before evidence) with vignettes | 3 min |
| 2 | [[2. Core Idea: Evidence Before Theory]] | The four first artifacts, the funnel from symptom to bucket to track | 4 min |
| 3 | [[3. What We Can See: Telemetry and Job Records]] | Logs, latency events by family, the job record, what is missing, retention, access, a "question to where to look" table | 5 min |
| 4 | [[4. The Triage Procedure from Job ID to Track]] | The ordered Phase-0 steps with tools and outputs, what to ask the reporter, reproduce before fix | 6 min |
| 5 | [[5. Reading a Trace: Timelines, Latency and Red Flags]] | Anatomy of a synthetic trace, what each number means, red flags, the "done with null fields" trap | 6 min |
| 6 | [[6. Root-Cause Buckets and the Evidence Each Needs]] | The case tool's root-cause values, the evidence each needs, misclassifications, the three tracks, proof of non-reproduction | 6 min |
| 7 | [[7. Latency and the Execution Contract]] | Stage times, nearest-rank p95, the contract, NOT_COMPARABLE, the n=5 trap, harness versus production | 8 min |
| 8 | [[8. Case Studies: Incidents and What the Evidence Showed]] | Incidents told by letter, each with the evidence that decided it, and the case index | 10 min |
| 9 | [[9. Live Demo: The Trace Triage Demo Repo]] | A runnable synthetic demo: generate logs, trace, detect, compare latency, report | 10 min (3 min on the core path) |
| 10 | [[10. Minimum Version You Can Adopt Tomorrow]] | A short rule set and a checklist that needs no tooling | 3 min |
| A | [[Appendix A: Templates]] | Reporter intake form, triage log, evidence checklist, root-cause note, latency comparison record, non-reproduction note | reference |
| B | [[Appendix B: Glossary and FAQ]] | Terms and frequent questions, including honest limits | reference |
| C | [[Appendix C: Command Reference]] | Real commands, marked read-only or writing, and the demo commands | reference |
| D | [[Appendix D: Event and Field Catalogue]] | Every emitted latency event with its fields, and the log line families | reference |
| E | [[Appendix E: Triage Decision Rules]] | Decision flow, stop-and-ask rules, what to record, the proof matrix | reference |
| F | [[Appendix F: Demo Repo Exercise]] | Hands-on exercises on the demo | reference |
| G | [[Appendix G: Common Mistakes]] | Known mistakes by category and what to do instead | reference |
| H | [[Appendix H: Demo Repo Location and Mapping to Production]] | Demo layout and how it maps to the real tools | reference |

## Three kinds of statement

This document separates three kinds of statement, because mixing them is how teams end up believing a habit is a rule.
- **Repository rule**: written in an agent file, a script or a document of the workspace, and checkable there. Pages say "the bug-fix agent's Phase 0" or name the script.
- **Series guidance**: our advice in this series. It is labelled "guidance". No triage time-box is documented in the repository; any target in this series is labelled ILLUSTRATIVE.
- **Demo choice**: a decision made only for the synthetic demo. It is labelled "SIMULATION".

## Ground rule for this document

This document contains no customer data. Only folder names, script names, event names, field names, counts and synthetic values appear. Do not add document values, job IDs, ticket IDs, pull request numbers, commit hashes, account IDs, log group, table or bucket names, host names, profile names of the cloud login, or secrets when you edit it. Every trace shown is SYNTHETIC: built from the real event names and field names, with invented values. Cases are told as letters (Case H and so on) with generic descriptions. Every number in a worked example is ILLUSTRATIVE unless the page says it comes from the repository.

## Companion presentations

- "BU Bugfix Workflow: Traceable Fixes, No Repeat Bugs" explains the ticket-level path from a BU report to a merged fix. Its Phase 0 is the triage this document explains in depth; this document does not repeat the later phases.
- "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" explains how config and code reach each environment. Page 4 of this document asks "which environment" and "which build"; that document explains how to know.
- "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk" explains the HIGH and LOW counts that appear in the trace.
- "Extraction Pipeline Patterns: Two Lanes, Crops, Hints and the Cheapest Lever First" explains the lanes, crops and validator that the events in page 5 describe.
- "Trustworthy Evaluation: Ground Truth Governance and A/B Gates" explains the nearest-rank p95 and the latency gate used on page 7.
- "Repository Architecture and Artifact Management: One Owner, One Home, One Checker" explains where the case folders, evidence folders and scratch folders live and why.

## Suggested reading order

Read pages 1 to 10 in order. Appendices A to H are reference material. If you only have ten minutes, read page 2 and the table "question to where to look" in page 3. If a report is on your desk now, read page 4 and fill in Appendix A, section "Reporter intake form".

## For AI assistants reading this workspace

Pages 1 to 10 are the presentation. Appendices A to H are the detailed reference. When answering a question about an event or a field, prefer [[Appendix D: Event and Field Catalogue]]; for a decision, [[Appendix E: Triage Decision Rules]]; for commands, [[Appendix C: Command Reference]]; for warnings, [[Appendix G: Common Mistakes]]. The authoritative sources in the repository are `.github/agents/bu-bugfix.agent.md` (Phase 0), `ocr_eval_projects/scripts/bugfix/trace_job.py` and `ocr_eval_projects/src/ocr_eval_projects/bugfix.py` (trace markers), the project's `bugfix_profile.json` (environments and access), and, in the service repository, `app/core/latency_logging.py`, `app/pipeline/llm_service.py`, `app/pipeline/executor.py`, `app/worker/tasks.py`, `app/core/job_store.py` and `app/routers/ocr.py`. If this document and those files disagree, the repository files win, and the disagreement is a documentation bug to report. Do not invent events, fields, thresholds, retention periods or time-boxes: none is documented for retention or triage time. Never write document values, job IDs, account IDs, log group names or secrets into any page.
