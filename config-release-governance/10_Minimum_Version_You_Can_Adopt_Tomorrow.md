# 10. Minimum Version You Can Adopt Tomorrow

Navigation: Previous: [[9. Live Demo: The Release Gate Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]

---

**Time:** 3 minutes.
**Say this:** "You do not need a new tool to start. You need seven rules, one page of notes per push and the discipline to answer three questions in writing. Do that for a month, then decide which part to automate."

## The seven rules

1. **One source.** Config is pushed only from a clean checkout of the merged branch (`develop` for DEV, `uat` for UAT, one named commit for production). Never from a feature branch, a ticket worktree or an unsaved edit.
2. **Three answers before any push, in writing.** Which commit; what is there now; how do I get back (page 2).
3. **Backup right before the push, and again after.** The diff of the two is your read-back. Read the item counts.
4. **Dry run first, read it.** Check the key names and the item count against what you meant.
5. **Both pieces, one ticket at a time.** A form is the profile and its feature configs. Do not mix tickets between two backups.
6. **A real job proves it.** Printed success is not evidence. Record the job id (not the document values).
7. **No claim without evidence.** A smoke test or one document is not approval. Reports say "not checked" or "not identified" when that is true.

## The one-page push note

Copy this into the ticket or the release record before every push. It should take a few minutes (our estimate, not measured) and is the whole system in miniature. A longer template is in [[Appendix A: Templates]].

| Line | Fill in |
|---|---|
| Environment and login | Which environment, which login profile is active in this shell |
| Source | Branch, commit id of the clean checkout |
| Scope | Which profile ids, which `<country>#<form>` filters; confirm no filter is missing |
| Code live first? | Yes or no, and the deploy time; API and worker both |
| Backup before | Folder and item counts |
| Dry run | Output read, count as expected |
| Pushed | By whom, when, command |
| Backup after and diff | Only the expected keys changed |
| Real job | Job id |
| Way back | The backup folder; items the push created that a restore may not remove |

## Seven things to do this week

| Who | Action |
|---|---|
| Everyone | Unset the cloud login in any shell where you run tests; set it inline per command (Case AN) |
| AI engineer | Make the push note a habit for DEV; check that new forms have both pushes (Case AJ) |
| DevOps | Find out how the release kit's restore treats items that are not in the backup (page 7); write down the answer |
| QA | Confirm the release uses the newest frozen dataset and a scorer that splits list fields (Cases AP, AQ) |
| PM or BU liaison | Keep a dated list of changes that are merged but not pushed, per environment |
| Director | Ask for the rollback time to be measured once in UAT; do not accept a guess |
| Auditor | Ask for one release's backup folder, dry-run output, read-back diff and job id |

## The cheapest checks, in order of value

| Check | Cost (guidance; not measured) | Catches |
|---|---|---|
| Clean checkout and commit id in the note | A minute | Case AK |
| Item counts of the backup and the dry run | A minute | Wrong filter, empty backup, missing table (Case AJ) |
| Backup, push, backup, diff | Minutes (the scan time was not measured) | A silent overwrite, a hand edit between steps |
| One real job per ticket, per environment | Minutes | A missing feature config, a type problem on the real path (Cases AJ, AL) |
| `uat_promote_check.py` before a promotion | Seconds | A target that holds commits the source lacks |
| Read the note against the code when they disagree | Minutes | Stale rules (Case AT) |

## A month later: what to automate first

Guidance, not repository rules. Start with whatever hurt you: a script that wraps the push with the checks of page 6 (it should refuse a dirty or wrong-branch checkout, take the backups, run the diff and print a report); then a scheduled read-only comparison of each environment with git; then a recorded rollback rehearsal. The release agent's planned list points the same way: tooling that diffs a release against the pinned backup of production and pushes only in-scope, changed items. The demo in page 9 shows such a wrapper on synthetic data (SIMULATION).

## What this approach is not

- It is not an approval process by itself. It gives evidence; people approve.
- It is not atomic or versioned. Items still carry a constant version and a push can stop halfway.
- It does not detect a hand edit made after your read-back, or a change by someone else between your backup and your push.
- It does not replace the regression gate of page 5. A clean push of a bad change is still a bad change (Case B).
- It does not prove the rollback works. Only a rehearsal does.
- It is not a recommendation to automate everything on day one.

## When this is overkill

| Situation | A lighter version |
|---|---|
| A local scratch environment nobody else reads | Keep the clean checkout and the real job; skip the backups |
| A one-line change to a private test profile that you created today | Dry run and a real job are enough |
| A change that is a pure code release with no config | Page 5's gates still apply; the push note does not |

It is not overkill for any shared environment, and never for production: there the rules are the release agent's, not optional.

## Key takeaways

1. Seven rules and a one-page push note give most of the safety; no new tool is needed to start.
2. Answer which commit, what is there now, how to get back, before every push.
3. Backup before and after, dry run, real job: the proof is a diff and a job id, not printed success.
4. Unset the cloud login in shells that run tests; set it inline.
5. Automate the wrapper after a month of doing it by hand, and rehearse the rollback once.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix A: Templates]]

Navigation: Previous: [[9. Live Demo: The Release Gate Demo Repo]] | [[Home]] | Next: [[Appendix A: Templates]]
