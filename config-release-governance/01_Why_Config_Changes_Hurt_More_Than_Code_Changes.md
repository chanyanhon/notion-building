# 1. Why Config Changes Hurt More Than Code Changes

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]]

---

**Time:** 3 minutes.
**Say this:** "A code change goes through a build, a test run and a deploy that somebody owns. A config change is a JSON file that someone copies into a shared database with a script. It has no build, no version and no lock, and most likely the next document processed reads it. That is why a one-line config change can hurt more than a hundred lines of code."

## The situation in one picture

The extraction service reads its behaviour from two kinds of items in a database: a profile (prompt, hints, schema, post-processing rules) and a feature config (which profile, which model, which channel). Both are written from JSON files in git by small scripts. The files are reviewed in a pull request. The copy that the service actually reads is not reviewed by anyone; it is whatever the last script run put there.

| | A code change | A config change |
|---|---|---|
| Where the running copy lives | An image built by a pipeline from a branch | A row in a shared table per environment |
| How it gets there | Build and deploy, owned by a pipeline | A script run by a person with a cloud login |
| Review | Pull request, tests, build | The pull request reviews the file, not the row |
| Version | Image tag | The scripts write the constant "1.0" in every item |
| Undo | Redeploy the previous image | Restore a backup, if somebody took one |
| Who else is affected | Everyone after the deploy | Everyone after the push, on that environment, most likely from the next job (not load-tested) |

The service repository has no step that pushes config to the database in any of its pipeline files (we searched the pipeline definitions for the push scripts and found none). Config reaches the database only when a person runs a script.

## Five reasons config is riskier

1. **The review sees the file, not the state.** A merged pull request proves the JSON in git is acceptable. It does not prove the database holds that JSON. Nothing keeps them equal. A hand edit, a push from another branch or a missed push all leave git looking healthy.
2. **The state is shared and the last writer wins.** The init scripts write whole items with a put. Two tickets that touch the same profile do not merge; the second push replaces the first.
3. **There is no compile step.** A wrong value type or a missing item fails when a job first reads it, not when you push.
4. **Every environment is a separate copy.** DEV, UAT and production each have their own tables. A change that is in one is not in the others unless someone pushed it there.
5. **The environment is chosen by the login.** The init scripts have no environment argument. The cloud login and the default table names decide where the write lands (page 6).

## Five vignettes

**Case AJ: the second script was forgotten.** A new form was pushed to DEV with the profile script only. The profile item existed. The first real job failed with "feature config not found", because the feature config lives in a separate table with a separate script, and the profile is reached through it. Rule: a form is pushed only after both scripts have run, and the profile script itself prints a reminder about the second one.

**Case AK: the branch that was pushed before its code.** A feature branch with new keys in a profile was pushed to the shared DEV table while the deployed service still ran the older develop code. The new keys were inert. One changed post-processing flag was not: it would have changed the behaviour of live jobs, and the items had to be patched back by hand. Rule: push only from a clean checkout of the merged branch, never from a feature branch or a ticket worktree, and compare the full payload with develop, not only the new keys.

**Case AL: the number that failed only on the real database.** The database hands numbers to the code as decimals. Local JSON and hand-built test data hide this. A rule that formats an integer crashed only on the real database path. The first fix was a narrow cast in the one rule; the read path of both stores on current develop also converts decimals (verified in the code at the time of writing, while the lessons file still describes the older state). Rule: run the local smoke against the real database copy at least once before calling a new form tested.

**Case B: the fix that passed its own document.** A fix passed the reported document three times out of three, but on the full release set 7 of 13 documents got worse and the gate failed. Config looked fine in review; the damage showed only in the regression run. Rule: the gate for a release is the full set against a pinned baseline, not the ticket's document.

**Case AS: code and data out of step.** A result schema showed a field, but the stored data held null for it. The API and the worker are two separate deploy releases from one repository, rolled independently, and one of them was behind. Rule: before blaming code or config, check that both releases run the same build.

## What these have in common

| Symptom | What was missing |
|---|---|
| Works in DEV, fails in UAT (Case AJ) | A record of what was pushed where |
| One ticket's change vanishes or leaks (Case AK) | One source and one clean checkout |
| Passes tests, fails on the real database (Case AL) | A check on the real path |
| Ticket passes, release gets worse (Case B) | A gate on the whole set |
| Field is null in the data (Case AS) | A check that the parts are the same version |

## One change, four copies

Take one edit to a hint in one profile. Follow it:

| Step | Where the change exists | Who can see it |
|---|---|---|
| Edited and committed | A branch in the service repository | Anyone who reads the branch |
| Merged | The develop branch | Everyone, and it is reviewed |
| Pushed to DEV | The profile item in the DEV table | Only whoever reads that table or runs a job |
| Promoted and pushed to UAT, then production | Two more items, one per environment | The same: only a read of that environment shows it |

After the merge, one file has become four copies that no tool keeps equal. Each later step is a separate decision by a person, and a skipped step leaves no trace in git. This is why the series asks for evidence at each step and not for trust.

## Questions to ask your own team today

| Question | If the answer is "I do not know" |
|---|---|
| Which commit does each environment's config come from right now? | You have drift you cannot see; start with a read-only comparison (page 4) |
| Who last pushed to each environment, and from which branch? | A feature-branch push may be live (Case AK) |
| Where is the backup taken before the last push? | There is no way back; see page 7 |
| Does a merged change wait somewhere for a production push window? | Merged does not mean deployed; list the waiting changes with the date each was merged |

## What a team should expect

The aim is not to make config changes slow. It is to make three things cheap: knowing what is deployed, proving what you pushed, and going back. The rest of this series builds that: page 2 gives the model, pages 3 and 4 the layers and environments, page 5 the release gates, page 6 the push mechanics and pages 7 and 8 the limits and cases.

## Key takeaways

1. Config is state in shared tables, not code in a build; nothing keeps git and the database equal except the procedure.
2. A pull request reviews a file; it does not prove what the database holds.
3. The init scripts write whole items, keep no version and take no environment argument, so the last writer and the login decide.
4. A ticket's own test does not protect a release; the whole set against a baseline does (Case B).
5. Every surprise on the next pages has the same shape: an unrecorded difference between what git says and what an environment holds.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[3. The Config Layers and What Each One Needs]] | [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix G: Common Mistakes]]

Navigation: Home: [[Home]] | Next: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]]
