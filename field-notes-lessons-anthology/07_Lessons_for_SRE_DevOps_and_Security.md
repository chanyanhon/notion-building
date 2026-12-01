# 7. Lessons for SRE, DevOps and Security

Navigation: Previous: [[6. Lessons for QA and Evaluation]] | [[Home]] | Next: [[8. Cross-Package Themes, Tensions and Case Index]]

---

**Time:** 5 minutes.
**Say this:** "If you run what we ship, you need seven controls. Before a push: test the real path, push both config stores, and keep proof that is a diff and a real job (the three questions are in chapter 3). After it: know which model and which build actually ran. When something fails: four artifacts before any theory, and a latency number only with its setup. And always: a key that was committed once leaves a lesson, never a value. All seven are cheap, and most are a habit plus a one-page note."

## Who this chapter is for

Main readers: SRE, DevOps and security reviewers (perspectives S and A). Secondary readers: engineers who push config, directors who approve a release, and new engineers who join an on-call rota. Cards L34 to L40 use the five-field format of [[1. How to Use This Anthology]]. Cards L28 to L33 are in [[6. Lessons for QA and Evaluation]]. The three questions before a push (which commit, what is there now, how do I go back) are lesson L05 in [[3. Lessons for Directors, Managers and Auditors]]; the cards here cover the rest of the release path.

## The seven cards at a glance

| Id | Lesson in one line | Control layer | Case |
|---|---|---|---|
| L34 | Test the real path: local files and a clean shell hide what the database and the real login do | habit, script | AL, AN |
| L35 | A form needs both config stores and a real job before it is called deployed | template, habit | AJ |
| L36 | The proof of a push is a diff and a job, not printed success | habit, script | AK, AJ |
| L37 | A deployed version is not proof of what ran: check the served model and both builds | script, habit | Q, AS |
| L38 | Collect four artifacts before any theory | template, script | Q, AU, AO |
| L39 | A latency number is meaningful only with its setup | template, code | CS |
| L40 | A committed key leaves a lesson, never a value | habit, review | BG |

```mermaid
flowchart LR
  A["Before a push: L05 and L35"] --> B["During the push: L36"]
  B --> C["After the push: L37"]
  C --> D["When it fails: L38, L39"]
  E["Always: L34, L40"] -.-> A
  E -.-> D
```

## L34. Test the real path

- **Lesson.** Numbers, logins and deploy order behave differently on the real database and the real environment than in local files, so test on the real path and run test suites in a clean shell.
- **Why.** In Case AL a post-processing rule crashed only when the profile came from the database, which returns numbers as decimals; local files and hand-built test data hold plain numbers, so every test passed. In Case AN a full test suite run with an exported cloud profile reached the real service and failed only in that shell.
- **Control (habit, script).** Run the local smoke against the database copy at least once before a new form is called tested, and test with a decimal-bearing fake. Unset the cloud login in shells that run tests and set it inline for the commands that need it. At the time of writing the read code of both stores converts decimals; the lessons file still tells the older story, so read the code before you quote it.
- **Evidence.** Package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", takeaway 3 and Case AL; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 4; package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 7; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lesson 22. Cases AL, AN.
- **Perspective.** S (main); E, Q.

## L35. A form needs both config stores and a real job

- **Lesson.** The running service reads the database copies of the profile and of the feature config; a form is deployed only when both are pushed and a real job has run.
- **Why.** In Case AJ a new form was pushed with the profile script only. The profile loaded, the first real job failed with a missing feature config, and the form had been reported as ready before any job ran.
- **Control (template, habit).** A checklist line "both scripts run, both read back" and a rule to deploy code first and config second, from a clean checkout of the merged branch. The profile script now prints a reminder, which is a small script control on top of the habit.
- **Evidence.** Package "Config and Release Governance", page "3. The Config Layers and What Each One Needs", takeaways 2 to 4; page "8. Case Studies: Surprises We Met on the Way to Production", Case AJ; the repository lessons file, section on the config push and rollback.
- **Perspective.** S (main); E, N.

## L36. The proof of a push is a diff and a job

- **Lesson.** Take a backup immediately before and after the push; the diff of the two plus a real job on that environment is the proof, and printed success is not.
- **Why.** The init scripts are upserts without backup, read-back, branch check, environment argument or real version; the login and the checkout are the only guards. They have no lock and no atomicity, and a hand edit is not detected. Case AK shows the cost: a feature branch was pushed before its code was live, and a backup before and a diff after would have exposed the changed flag.
- **Control (habit, then script).** Do the backup, dry run and read-back by hand for a month, then wrap them in a script. Push from a clean checkout of the merged branch, one ticket at a time, both stores. In Case AK a feature branch had been pushed before its code was live; a backup immediately before and a diff after would have shown the changed flag.
- **Evidence.** Package "Config and Release Governance", page "6. Pushing Config Safely: Backup, Dry-Run, Read-Back", takeaways 1 to 5; page "10. Minimum Version You Can Adopt Tomorrow", takeaways 3 and 5; page "8. Case Studies: Surprises We Met on the Way to Production", Case AK. Cases AK, AJ.
- **Perspective.** S (main); A.

## L37. A deployed version is not proof of what ran

- **Lesson.** A deployed config version is a permit, not a proof: read the served model from the logs and record the API build and the worker build before you blame code or config.
- **Why.** In Case Q a model change on another service was read once per warm container, so the arm never ran the new model and the differences between arms were as large as the differences between repeats. In Case AS the schema showed a field while the stored data held null, because the API and the worker were separate releases and nothing forces the same image on both.
- **Control (script, habit).** Force cold starts, then run the read-only model check; only a confirmed verdict makes an arm count (the check exits 0 only for the confirmed verdict). Record "code deployed (API and worker)" as a gate and compare both builds.
- **Evidence.** Package "Observability and Incident Triage", page "8. Case Studies: Incidents and What the Evidence Showed", Cases Q and AS; package "Model, Cost and Latency Playbook", page "8. Case Studies: Model Changes That Paid Off, Failed or Surprised", takeaway 1 and Case Q; package "Form and Country Onboarding", page "7. A Second Country and Classification: What Changes", takeaway 3; package "Config and Release Governance", page "8. Case Studies: Surprises We Met on the Way to Production", Case AS.
- **Perspective.** S (main); E, Q.

## L38. Collect four artifacts before any theory

- **Lesson.** Before you theorise, collect the trace of one job, the original file with its hash, the deployed config snapshot and the stored result; "the model" is the tempting wrong first theory.
- **Why.** In Cases Q, AU and AO the first theory was the model and the evidence pointed to the arm, the input or an open question. In Case AO the evidence-based answer was "unknown", with a list of what was proven identical.
- **Control (template, script).** A one-page triage note with the four artifacts and the bucket. The workspace has read-only tools for the trace and for the config snapshot; use them, and keep stored values out of notes and chat. If the full method is too much, keep the job id and the hash of the original: they cannot be rebuilt later.
- **Evidence.** Package "Observability and Incident Triage", page "2. Core Idea: Evidence Before Theory", takeaways 1 and 5; page "8. Case Studies: Incidents and What the Evidence Showed", takeaway 2; page "10. Minimum Version You Can Adopt Tomorrow", takeaway 5. Cases Q, AU, AO.
- **Perspective.** S (main); E, N.

## L39. A latency number is meaningful only with its setup

- **Lesson.** Report a latency with its sample size, method, window and execution contract; a missing contract means "not comparable", never "equal".
- **Why.** A p95 on 5 documents is the maximum (nearest-rank), queueing raises the p95 without slowing any call, and concurrency above one measures load rather than a baseline. In Case CS a harness concurrency of 6 hung a focused-crop profile; the owner's cap is 3.
- **Control (template, code).** Write the contract (concurrency, timeout, retries, route) next to every latency figure; the code separates a missing value (unavailable) from a different one (not comparable) and checks missing first. Every latency in the repository is harness-only; production percentiles are not recorded there.
- **Evidence.** Package "Observability and Incident Triage", page "7. Latency and the Execution Contract", takeaways 2 to 5; package "Model, Cost and Latency Playbook", page "7. Latency, Concurrency and the Execution Contract", takeaways 3 to 5 and the row on harness concurrency above 3.
- **Perspective.** S (main); D, E.

## L40. A committed key leaves a lesson, never a value

- **Lesson.** When a key has been committed, record the lesson and the procedure, not the value; keep keys in environment variables.
- **Why.** In Case BG a real development gateway key was found in a test configuration in a service repository's history. It was tracked as a "quick reference" for all environments, it was assumed low risk because it was for development, and no hook caught secrets. The cost was a rotation and notification checklist.
- **Control (habit, review).** Keys come from environment variables; the tracked configuration holds nulls; a committed example file documents the variable names; reviewers flag any key, password or token in configuration. The rotation checklist: revoke, update local environment files, tell the team, check build-pipeline secrets, flag the repository to secret scanners. No scanner is installed at the time of writing, so this stays a manual control. Memory notes sit outside repository checks and can still hold a credential (Case BQ).
- **Evidence.** Package "Repository Architecture and Artifact Management", page "8. Case Studies: Incidents That Shaped the Layout", Incident 3; package "AI Agent Harness Governance", page "7. Lessons from Running Agents on Real Tickets", lessons 23 and 25; the repository lessons file, section on security and secrets (an optional secret-scanner hook is listed there as hardening). Cases BG, BQ.
- **Perspective.** A (main); S.

## What to ask in your next review

| Question | Lesson |
|---|---|
| Did we test on the real database and in a clean shell? | L34 |
| Are both stores pushed, and did a real job run? | L35, L36 |
| Which model and which API and worker builds served this? | L37 |
| Do we have the four artifacts, or only a theory? | L38 |
| Under which contract was this latency measured? | L39 |
| Where do keys live, and who rotates them? | L40 |

## Key takeaways

1. Test the real path: the database, the real login and a clean shell behave differently from local files.
2. A form needs both stores and a real job; printed success is not evidence.
3. A deployed version does not prove the served model or the build: check logs and record the API and worker builds.
4. Collect the trace, the original with its hash, the config snapshot and the stored result before any theory; "unknown" with a list of checks is a valid answer.
5. Latency needs its contract, and a key committed once teaches a lesson without ever recording the value.

---

Related: [[2. Core Idea: A Lesson Is a Control You Can Adopt]] | [[6. Lessons for QA and Evaluation]] | [[8. Cross-Package Themes, Tensions and Case Index]] | [[Appendix C: Tool and Command Index]] | [[Appendix E: Decision Checklists]]

Navigation: Previous: [[6. Lessons for QA and Evaluation]] | [[Home]] | Next: [[8. Cross-Package Themes, Tensions and Case Index]]
