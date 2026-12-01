# 7. Rollback and Its Honest Limits

Navigation: Previous: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Home]] | Next: [[8. Case Studies: Surprises We Met on the Way to Production]]

---

**Time:** 8 minutes.
**Say this:** "Rollback here is a manual procedure that depends on a backup somebody took before the push. It is not automatic, it has not been rehearsed as far as the repository shows, and we do not know how long it takes. There is also a question we cannot answer from the repository: does a restore remove what the push created? Say that out loud before a release, not during an incident."

## What exists

| Rollback of | What the repository describes | Who acts |
|---|---|---|
| Config in DEV or UAT | Restore the items backed up into the case evidence just before the push, or revert in git and redeploy (the bug-fix agent's words). The lessons file adds: take the git version again (`git checkout origin/main -- <profile path>`) and push it | The assistant with approval, or the user |
| Config in production | The user runs the restore script of the release kit after a dry run, with a typed confirmation word; then reads back, re-runs the verify, and runs the same documents with the label `rollback` | The user only; a hook denies the agent |
| Code | Redeploy the previous production image in the deploy tool, then re-verify that the config still fits that image; do not assume | The user |
| A ticket in the release | A fix already in uat that must go needs a revert pull request and a new UAT cycle (finding option B) | The user decides |

The restore script, the verify script and the typed words belong to the release kit, which is local to each release and which this series did not read. Everything about their behaviour is the release agent's description.

## What does not exist

| Idea | Status |
|---|---|
| Automatic rollback | Not built |
| A `--rollback-to-git-version` option, a metadata block with a commit id, draft and active status, a version table, an export before every push | Planned in July, not built; the init scripts have none of these options |
| A real item version | No; every item carries the same constant text |
| A delete helper | No script deletes items; the lessons file says to use the raw cloud command line for old keys |
| Point-in-time recovery | Considered and noted as whole-table only; not part of the procedure |
| A rollback drill | The release agent says to test both deploy orders and the rollback path "if time allows", otherwise record "not tested". We found no record that it was done |
| Config tooling that diffs a release against the pinned production backup and pushes only changed in-scope items | Listed as a planned improvement |

## A question we cannot answer: what does a restore leave behind?

The init scripts only put items. A backup holds the items that existed, matching the filter, at backup time. Two cases follow from that, as a hypothesis (we did not test the restore script; its header was read, see below):

| Situation | A restore that only puts the backed-up items would... |
|---|---|
| An existing item was changed by the push | Put the old content back. This works |
| The push created a new item (a new form's feature configs, a new profile) | Leave the new item in place, because it is not in the backup and nothing deletes it |

If the second row is true, rolling back a new form leaves the new form live and half-reverted. A rollback plan for a release that adds items must therefore name the items to delete by hand, who deletes them, and how that is proved (a read-back that lists the key as absent). Ask DevOps this week how the kit's restore treats items that are not in the backup; the answer decides your plan. Case AJ shows the situation: a first push of a new form creates items, and a backup of that form taken before the push would be empty. The kit's own script header (read by a reviewer, not tested) says items that did not exist at backup time are not deleted; treat as documented, not proven.

## Why the backup is pinned and taken once

The release agent pins the production backup once. A second backup, taken after a partial push, would hold a half-pushed state and a restore from it would restore the damage. Replacing a pinned backup needs an explicit option and the user's decision. For DEV and UAT, the habit is a backup labelled `before` immediately before each push, one ticket at a time, so each restore point is one ticket wide. Two tickets pushed between two backups share a restore point and cannot be undone separately.

## When to roll back: decision criteria

The release agent's triggers (any one): the verify step failed; a regression against the baseline on a confirmed field; a new error pattern; failed jobs. The decision is the user's, and the agent fills a rollback record if a rollback was considered or done. Before the discussion starts, the rules ask for two things: a confirmed-field flip is checked by sending that document twice more to production, and production is compared with UAT only inside the noise band of page 5.

```mermaid
flowchart TD
  T[Trigger seen] --> V{Verify failed or failed jobs?}
  V -->|yes| D[User decides: config, code or both]
  V -->|no| F{Confirmed field flipped to wrong?}
  F -->|yes| R2[Send that document twice more to production]
  R2 --> F2{Still wrong?}
  F2 -->|yes| D
  F2 -->|no| K[Record as noise, keep monitoring]
  F -->|no| E{New error pattern?}
  E -->|yes| D
  E -->|no| K
  D --> C{Scope}
  C -->|config| RC[Restore pinned backup, dry run first]
  C -->|code| RD[Redeploy previous image, re-check config fit]
  C -->|both| RB[Config and code, then re-verify]
  RC --> RV[Read back, verify, run same documents with label rollback]
  RD --> RV
  RB --> RV
```

## How long does a rollback take?

We do not know. No document or record we read states a time to roll back. The steps are known (user login, dry run, restore, read back, verify, a run of the documents), but the run of the documents sends real production jobs and its duration was not recorded; a code rollback depends on the length of the deploy pipeline. Do not quote a number to a director. Measure it in a rehearsal.

## Rehearsal advice (guidance)

1. Rehearse in UAT with a harmless ticket: backup, change, read back, restore, read back again. Time each step.
2. Include an item that the push creates, and check whether the restore leaves it behind. This answers the question above.
3. Test both orders on a local copy: old code with new config, new code with old config. This is the agent's own suggestion for G5.
4. Keep the release record's rollback plan in the pull request description; the description has room for a rollback line.
5. Write down who can run the production restore, who approves, and what to do if that person is unreachable.

## Communication during a rollback (guidance)

| Who | What to tell them | What to leave out |
|---|---|---|
| Director | Trigger, scope (config, code or both), who decided, the state now | Adjectives, guesses about cause |
| BU and PM | Which tickets are affected, which environment, what to retest | Document values |
| DevOps | The backup folder and its hash, the pinned commit, the dry-run summary | Anything not recorded |
| Jira | A calm factual comment per ticket after approval, one status step at a time | Values, blame |

Record the rollback in the rollback record: trigger, who decided and when, scope, backup folder and hash, dry run, restore result, re-verify result, the post-rollback check, follow-up owner.

## Cases

**Case AK: the near-miss that was patched by hand.** The changed flag in shared DEV was patched back by a one-off script on two items. It worked because someone knew exactly which items. A backup taken right before the push would have made it a restore.

**Case AO: nothing to roll back to.** A closed ticket that passed UAT failed in later repeated runs while image, config and input matched. A rollback would not have helped: there was no changed config to undo. The rule: prove parity first (page 5); rolling back without a cause only hides the cause.

## Key takeaways

1. Rollback is manual: restore a pinned backup (config), redeploy the previous image (code), by the user in production.
2. Automatic rollback, item versions, a delete helper and a rehearsal record do not exist.
3. We do not know whether a restore removes items the push created; plan the manual delete for new forms.
4. The decision is the user's, on named triggers; time to roll back is unknown until you measure it.
5. Rehearse once in UAT, including an item the push creates, before you need it.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix A: Templates]]

Navigation: Previous: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Home]] | Next: [[8. Case Studies: Surprises We Met on the Way to Production]]
