# Appendix A: Templates

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]

> AI reader note: use these templates when a user asks to record a config change, check a push before it happens, describe a backup, report a read-back, write a release verdict, plan a rollback or record a promotion decision. Fill every `<placeholder>`. Never invent a value: a count that comes from a script output is marked `[MEASURED]`, a limit that comes from the release agent or a script is marked `[REPOSITORY RULE]`, advice of this series is `[GUIDANCE]`, a statement we could not verify is `[HYPOTHESIS]`, and an invented example value is `[ILLUSTRATIVE]`. Templates 1 to 3 and 7 are guidance of this series; the repository has its own forms for a release (release record, scope matrix, approval log, decision log, post-deployment report, rollback record) in the `_templates` folder of the project's deployments folder, and templates 5 and 6 are built on those. Never put document values, job ids, ticket ids, table names, account ids or host names into a filled template that leaves your machine. Counts, hashes, field names and folder names are fine.

---

## How to use the templates

| Tag | Meaning | Who may fill it |
|---|---|---|
| `[MEASURED]` | A count or hash that a script printed, copied with the command that printed it | The person who ran the command |
| `[REPOSITORY RULE]` | A rule written in an agent file, a template of the repository or a script; copy it, do not edit it | Copy from [[Appendix D: Release Gate Catalogue]] or [[Appendix E: Environment and Approval Rules]] |
| `[GUIDANCE]` | Our advice in this series; a team may change it | The owner of the change |
| `[HYPOTHESIS]` | A statement about behaviour we did not verify, with the check that would settle it | Leave the marker until the check is done |
| `[ILLUSTRATIVE]` | An invented value that shows how a field is filled | Anyone, but never as evidence |
| `<placeholder>` | Text to replace | The author |

Order of use for one change that goes to one environment: the change record (1) is opened first, the promotion decision record (7) is filled when code branches are promoted, the pre-push checklist (2) is worked through immediately before the push, the backup manifest (3) is written when the backup is taken, the read-back diff report (4) after the push. The release verdict (5) closes a production release. The rollback plan (6) is written before the push, not during an incident.

Keep filled templates next to the ticket or the release record, which are local and git-ignored. Do not paste them into a shared prompt or a public page.

## 1. Change record

One per change (one ticket, one logical change). It answers the three questions of [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] before anything is pushed. `[GUIDANCE]`

```markdown
# Change record: <ticket label>, <form or area>

Prepared by: <name>     Date: <YYYY-MM-DD>     Status: DRAFT | APPROVED | PUSHED | VERIFIED | ROLLED_BACK

## What changes
- Layer(s) (page 3): bundled profile | feature config | classification profile | service setting | deployment values | code | mirror or project copy
- Profile ids touched: <ids>
- Feature-config folders touched: <country>#<doc_type> | none
- Keys or fields changed: <names only, no values>
- Code the config depends on: none | <feature or rule type> (needs a build first)
- Both deploy releases (API and worker) on that build: yes | no | not applicable

## Question 1: which commit is the source
- Merged branch: develop | uat | main | pinned commit
- Commit id of the clean checkout: <id>     Checkout clean: yes | no
- Pull request merged: yes | no     Merge type: <type>

## Question 2: what is there now
- Environment: dev | uat | prod
- Backup folder: <path>     Items in profile table: <n> [MEASURED]     Items in feature-config table: <n> [MEASURED]
- Item does not exist yet (new form): yes | no  (an empty backup is correct for a new form and holds nothing to restore)
- Equal to git before the push: yes | no | not checked   (command and exit code: <...>)

## Question 3: how do we get back
- Rollback plan: see the rollback plan (template 6) <path>
- Items the push creates: <keys or none>

## Gate and approvals
- Previous environment verified with a real job: <job id> | not applicable
- Evidence that this change does not touch another ticket's items: <diff or note>
- Approved by: <name>, <date>, for exactly: <step, commit id, scope>
- Another session pushing to this environment now: no | yes, waiting

## After the push
- Read-back diff report: <path>     Real job on this environment: <job id>     Mirror and project copies synced: yes | no
```

Notes:
- "Approved for exactly" matters: an approval for a DEV push does not cover UAT, and an approval of a dry run does not cover the push.
- The status `VERIFIED` is set only after the real job. `[REPOSITORY RULE]` (bug-fix procedure: both code and config live, then one real job).

## 2. Pre-push checklist

Work it top to bottom in the shell that will run the push. Every line is a yes, a no or a recorded value; a blank line is a no. Steps follow page 6. `[GUIDANCE]` unless marked.

```markdown
# Pre-push checklist: <ticket label>, <environment>

Run by: <name>     Date and time: <...>

## A. Is the target the one I mean
[ ] The login active in this shell is the one for <environment> (checked with a read-only call, not by memory)
[ ] No other environment's login is exported in this shell
[ ] The tables named in the dry-run output are the tables of <environment>   (names stay out of chat and tickets)
[ ] Nobody else is pushing to this environment now (asked or checked)

## B. Is the source the one I mean
[ ] Clean checkout of the merged branch: origin/develop (DEV) | origin/uat (UAT) | pinned commit (PROD) [REPOSITORY RULE]
[ ] Not a feature branch and not a ticket worktree [REPOSITORY RULE]
[ ] `git status` is empty and the commit id is recorded: <id>
[ ] The code this config needs is live in this environment, API and worker both [REPOSITORY RULE]
[ ] The profile file exists in the checkout; the feature-config folder for the country and form exists

## C. Is the scope the one I mean
[ ] The profile push names one profile id (`--profile-id`)
[ ] The feature-config push has `--filter <country>#<doc_type>`; without it every country and form would be uploaded
[ ] The dry run printed the expected number of items: profile <n>, feature configs <n>
[ ] A filter typo prints "nothing to upload" and exits 0; the count above is not zero

## D. Can I come back
[ ] Backup taken immediately before the push (label `before`), counts recorded: <n> and <n>
[ ] The rollback plan names the items the push creates and who deletes them by hand if needed
[ ] For production: the backup is pinned once and hashed; the config commit is pinned by the dry run [REPOSITORY RULE]

## E. After the push (do not skip)
[ ] A second backup with another label; the diff lists only the expected keys
[ ] The profile check against the local file exits 0 (profile only; feature configs have their own comparison)
[ ] Feature configs compared with the same git ref (not the working tree) exits 0
[ ] One real job on this environment; job id recorded: <id>
[ ] Mirror and project copies synced from the merged branch and the checkers run
```

Notes:
- The push scripts print a success line; none of lines E is covered by it.
- If a line is "no", stop and ask; do not push and fix later.

## 3. Backup manifest

The snapshot script writes the item files and prints counts; it does not write a manifest. Write this by hand, or let a wrapper write it (the demo's safe wrapper does). The production release kit pins one backup and hashes it; that is the release agent's description and was not read as code. `[GUIDANCE]` for the form, `[REPOSITORY RULE]` for pinning once.

```markdown
# Backup manifest: <label> of <ticket label or release id>

Taken by: <name>     Date and time (UTC): <...>     Environment: dev | uat | prod
Command: <backup command with its filter and label, no values>
Filter text: <profile id or country#form>     (a substring of the item JSON, not an exact key)
Checkout commit at the time: <id>     Login used: <role, not the profile name>

| Table | Items kept | Items scanned | File |
|---|---|---|---|
| Profile table | <n> [MEASURED] | not printed | <file name> |
| Feature-config table | <n> [MEASURED] | not printed | <file name> |

Folder hash (sha256 of the item files): <hash>     (production backups: pinned once; replacing it needs the user's decision)
Held in: <path, outside git>
Contains document values: no (items are configuration)     Contains secrets: no | check before sharing

## What this backup can and cannot restore
- Items present now and changed by the push: restorable from this backup.
- Items the push will create (new form, new profile): not in this backup. [HYPOTHESIS: a put-only restore leaves them in place; confirm with DevOps]
- Taken after a partial push: do not use as the restore point; mark it `suspect`.
```

## 4. Read-back diff report

Written after the push. The diff compares two backup folders by item key and never prints values, so the report holds keys and counts. A diff that is empty because both folders are empty proves nothing. `[GUIDANCE]`, built on the behaviour of the snapshot script's `diff` (`[REPOSITORY RULE]`: exit 0 when all three lists are empty, 1 otherwise).

```markdown
# Read-back diff report: <ticket label>, <environment>

Run by: <name>     Date and time (UTC): <...>
Before folder: <path>     Items: profile <n>, feature configs <n> [MEASURED]
After folder: <path>      Items: profile <n>, feature configs <n> [MEASURED]
Counts checked before reading the diff (both non-zero or an empty first backup explained): yes | no

| List | Keys | Expected? |
|---|---|---|
| Only in before | <keys or none> | <yes/no; a key here means an item disappeared> |
| Only in after | <keys or none> | <yes/no; new form: expected> |
| Changed | <keys or none> | <yes/no> |

Expected keys declared in the change record: <list>
Unexpected keys: none | <list>     (unexpected means someone else wrote in between, or the filter was wider than intended)

## Compared with git
- Profile check against the local file: exit <code>
- Feature configs against git ref <ref>: exit <code>     (0 identical, 1 differences, 2 cannot read)

## Real job
- Environment: <env>     Job id: <id>     Result: <outcome in words, no values>
- Both code and config live at the time of the job: yes | no

## Verdict for this push
VERIFIED | NOT VERIFIED: <reason>     Next step: <none | restore | investigate>
```

## 5. Release verdict

Two documents use two sets of verdict words ([[Appendix D: Release Gate Catalogue]]). Name the document you follow. Fill the evidence rows from the release record, not from memory. The repository's own forms are the pre-deployment report and the post-deployment report; this template is the one-page front sheet. `[GUIDANCE]` for the sheet, words and rules `[REPOSITORY RULE]`.

```markdown
# Release verdict: <release id>

Verdict document followed: release agent (G6 words) | release scenario guide (report words)
Verdict: <one word from the chosen set>     Decided by: <the user's name>     At (UTC): <...>

## Evidence (each row: value, run id or artifact, "not checked" is allowed)
| Item | Value | Evidence |
|---|---|---|
| Dataset pins per form | <frozen version, ground-truth hash, n of N with ground truth> | <run inventory> |
| BU-reported cases | <n cases>, each <3 of 3 | findings> | <gate sheet> |
| Production baseline taken before the code deploy | yes | no | <run id, run time, deploy time> |
| Config backup pinned and hashed | <hash> | <path> |
| Config commit pinned by the dry run | <id> | <dry-run summary> |
| Push run by the user | <date, who> | <push log> |
| Config read-back | VERIFY PASSED | FAILED | <verify output> |
| Post run label `post` complete | yes | no | <run id> |
| d_AA per form | <value> | <how computed> |
| d_PU per form | <value> | <how computed> |
| Clause 1: d_PU <= d_AA + max(1 pp, 2 cells) | holds | fails | <numbers> |
| Clause 2: no confirmed field correct to wrong | holds | fails | <cells> |
| Clause 3: flips <= ceil(d_AA x stable cells) | holds | fails | <numbers> |
| Documents without UAT repeats | "cannot tell run-to-run variation from a change" | <n> |
| Monitoring (errors, 30 minutes against the hour before) | <result> | not done: <reason, owner> |

## Open items
- <finding, owner, decision id>

## Wording check (the release agent's banned words without proof)
[ ] No "accident", "flaky", "model drift", "not our fault", "proven", "verified", "no regression" without evidence
[ ] Every number traces to a run id
[ ] No approval is claimed from a smoke test, one document or a local run
```

Notes:
- The release agent's G6 words are PASS, PASS WITH OPEN ITEMS and ROLLBACK RECOMMENDED. The scenario guide's report words are PASS, BLOCKED, FINDING (accepted), FINDING (open) and ROLLED_BACK. Do not mix them in one report.
- A verdict is the user's decision; the assistant prepares the table and a recommendation.

## 6. Rollback plan

Written before the push and kept with the change record or the release record. The repository's rollback record (trigger, decided by, scope, backup used, dry-run summary, restore result, re-verify result, post-rollback check, follow-up) is filled only if a rollback is considered or done; this plan is what you decide in advance. `[GUIDANCE]` for the plan; the triggers and who runs what are `[REPOSITORY RULE]`.

```markdown
# Rollback plan: <ticket label or release id>

Written by: <name>     Date: <...>     Reviewed by: <name>
Scope of this release: config | code | both     Environment: <env>

## Triggers (any one starts the discussion; the user decides)
- Verify failed | a confirmed field regressed against the baseline (after sending that document twice more) | a new error pattern | failed jobs | other: <...>

## Config rollback
- Restore point: <backup folder and hash>     Taken at: <time>     One ticket wide: yes | no (shared with <tickets>)
- Who runs the restore: <the user | the assistant after approval in DEV or UAT>     If unreachable: <name>
- Restore is a dry run first: yes     Typed confirmation (production): the kit's own word
- Items the push CREATES (not in the backup): <keys or none>
- Delete items the push created by hand: <who, with which tool, approved by whom, proved by a read-back that lists the key as absent>   [HYPOTHESIS: the restore only puts backed-up items; ask DevOps how the restore treats items that are not in the backup, or rehearse it in UAT]
- After the restore: read back, compare with the backup, re-run the verify, run the same documents with label `rollback`

## Code rollback
- Previous image: <identifier>     Who redeploys: <the user>     Config fit with that image re-checked: yes | no
- Do not assume the old image reads the new config, or the new image the old config

## Communication
- Director: <who tells, what>     BU and PM: <tickets affected>     DevOps: <backup folder, pinned commit>     Jira: comment per ticket, one status step at a time, after approval

## Not known (fill after a rehearsal)
- Time to roll back, config: <unknown | measured in a rehearsal on <date>>
- Time to roll back, code: <unknown | pipeline length>
- Rehearsal done: no | yes, date <...>, found: <...>
```

Notes:
- Never write a number for "time to roll back" that was not measured. The repository records none.
- A plan for a new form always has an item in the line "Items the push creates".

## 7. Promotion decision record

Fill it when `develop` is promoted to `uat` (or `uat` to `main`) and keep it with the case or release record. The four verdicts are the ones of the promotion check; the algorithm is in [[4. The Three Environments and the Promotion Path]]. `[GUIDANCE]` for the form, `[REPOSITORY RULE]` for the verdicts and actions.

```markdown
# Promotion decision record: <source> to <target>

Run by: <name>     Date and time (UTC): <...>
Tickets expected in this promotion: <list>     Fetched before the check: yes | no (--no-fetch)

## Check output
- Commits only on the target (`source..target`) [MEASURED]: <n>
- Commits the promotion carries (`target..source`) [MEASURED]: <n>
- Of those, commits of tickets not on the list: <n>
- Verdict: BLOCKED | NOTHING | REVIEW | SAFE     Exit code: <0 or 1>
- Last line of the content difference: <text without values>

## Decision (the user decides)
| Verdict | Action in the procedure | Chosen |
|---|---|---|
| SAFE | Pull request completed with Rebase and fast-forward | <yes/no> |
| REVIEW | List the other tickets' commits; the user accepts or waits | <accept | wait> |
| BLOCKED | No rebase and fast-forward; review the difference with the owner, or merge without fast-forward knowing the histories stay different | <owner review | merge no fast-forward | stop> |
| NOTHING | Nothing to promote; go on to the config push | <yes> |

Merge type chosen: <type>     Why: <reason>
Pull request created: no | yes (after approval)

## Freeze
- No other pull request completes into develop, uat or main until this one completes: <started at, ended at>
- After completion: the two heads (`origin/develop`, `origin/uat`) show the same hash: yes | no | not applicable (then stop and tell the user)
- Back-merge needed: no | yes, by the user: <date>

## Open items
- <list>
```

Notes:
- BLOCKED is tested before NOTHING, NOTHING before REVIEW, so a target with extra commits is never reported as "nothing to do".
- A rebased copy of a commit counts as a commit only on the target (same content, different hash). The demo reproduces this.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[7. Rollback and Its Honest Limits]] | [[Appendix E: Environment and Approval Rules]]

Navigation: Previous: [[10. Minimum Version You Can Adopt Tomorrow]] | [[Home]] | Next: [[Appendix B: Glossary and FAQ]]
