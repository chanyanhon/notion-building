# 6. Pushing Config Safely: Backup, Dry-Run, Read-Back

Navigation: Previous: [[5. The Release Workflow: Gates from Scope to Close]] | [[Home]] | Next: [[7. Rollback and Its Honest Limits]]

---

**Time:** 8 minutes.
**Say this:** "The two push scripts are plain upserts. They do not take a backup, do not read back, do not check the branch, do not know which environment they hit and stamp every item with the same version. All safety comes from the procedure around them: backup, dry run, push from a clean checkout, read back, real job. If you remember one sentence: the script prints 'Uploaded', and that sentence proves nothing."

## What the init scripts do and do not do

We read both scripts in the service repository (`init_dynamodb.py` and `init_feature_config.py`) at the time of writing.

| Question | `init_dynamodb.py` (profile) | `init_feature_config.py` (feature configs) |
|---|---|---|
| What does it write? | One item per run: the profile file named by `--profile-id` | One item per file under the country and form folders, or all of them |
| How does it write? | A put of the whole item (upsert) | A put of the whole item (upsert) |
| Scope option | `--profile-id` (one profile). A default profile id exists in the script, so omit it only on purpose | `--filter <country>#<doc_type>` (an exact folder name). Without it every country and form in the folder is uploaded |
| Dry run | `--dry-run`: prints each put with a 120 character payload preview, writes nothing | `--dry-run`: the same idea, with a shorter preview |
| Default without `--dry-run` | Real write | Real write |
| Other options | `--table-name`, `--region`, `--config-root`, `--create-table` | The same four |
| Item attributes | `enabled` always true; `version` always the text "1.0"; floats stored as decimals | The same |
| Environment argument | None. The credentials and the default table names decide the target | None |
| Backup before writing | No | No |
| Read-back after writing | No | No |
| Delete of stale items | No (no delete call exists in the scripts) | No |
| Check of git branch, commit or clean tree | No | No |
| Reminder | Prints a reminder that feature configs are a separate table and script | None |

Consequences in plain words: the target is whatever login is active; the content is whatever the checkout in your hands holds; a mistake in either is accepted silently; and the "version" cannot tell you which commit produced an item. The scripts create the connection with the default credential chain, so the exported login (or the default one) is the only environment selector.

A note on filters, because they are easy to mix up: the push filter is an exact folder name (`jp#some_form`), while the backup filter (below) is a substring that must appear anywhere in an item's JSON. Use the same words, then check the item counts both print.

## The procedure that compensates

This is the procedure of the bug-fix agent for DEV and UAT, and the release agent for production, with our additions marked guidance.

| Step | Action | Evidence kept |
|---|---|---|
| 0 | Answer the three questions of page 2 in writing: source commit, current state, way back | The case or release record |
| 1 | Make sure the code the config needs is already live in that environment | Deploy time, and both releases (API and worker) on the same build |
| 2 | Take a clean checkout of the merged branch: `origin/develop` for DEV, `origin/uat` for UAT, the pinned commit for production. Never a feature branch or a ticket worktree | The commit id of the checkout |
| 3 | Check nobody else is pushing to that environment; if another session is, wait and ask | A note in the record |
| 4 | Back up the affected items immediately before the push (`config_snapshot.py backup`) | The backup folder and its item counts |
| 5 | Dry run of the profile push, then of the feature-config push | The dry-run output, read for the right keys and the right count |
| 6 | The push, one ticket at a time, with approval | The command and its output |
| 7 | Read back: backup again with another label, and `diff` the two folders | A diff that lists only the expected keys |
| 8 | Compare with git: `check_dynamodb.py --compare-local` for a profile, `compare_deployed_config.py` for feature configs | Exit codes 0 |
| 9 | One real job on that environment, job id recorded | The job id |
| 10 | Sync the mirror and project copies from the merged branch | The checker output |

Production adds the release kit: a backup pinned once, a dry run that pins the config commit, a push run by the user with a typed confirmation word, and a verify step that must print `VERIFY PASSED`. Those scripts are local to each release and were not read for this series; the behaviour above is the release agent's description of them.

## The backup and the read-back in detail

`config_snapshot.py backup --env <dev|uat|prod> --ticket <id> --filter <text> --label <word>`:
- scans both config tables of the environment named in the project's profile file (the profile table and the feature-config table);
- keeps the items whose canonical JSON contains the filter text, for example a profile id or `<country>#<form>`;
- writes one file per table into a folder named from the label, the environment and a timestamp, under the case's evidence folder;
- prints only the item counts and file paths; it reads, never writes to the cloud.

`config_snapshot.py diff <left> <right>` compares two backup folders by item key and prints three lists: only in the left, only in the right, and changed. It never prints values. It exits 0 when all three are empty and 1 otherwise.

Three habits follow from this behaviour (guidance):
1. **Read the counts.** A backup of a brand new form returns zero items; that is correct, and it also tells you that nothing in the backup can restore that form's state (page 7).
2. **Diff before and after.** A read-back diff that shows exactly the keys you meant to change is proof. A diff that shows other keys means someone else wrote in between, or your filter was wider than you intended.
3. **Do not diff against nothing.** A diff of two empty folders exits 0 and proves nothing; check the counts first.

`check_dynamodb.py --compare-local` checks a profile item: it exists, the key matches the profile id, `enabled` is true, the version is not empty, the payload is not empty and is a dictionary or valid JSON, and then compares with the local file and names the first differing top-level keys. It covers profiles only. It has no argument for the cloud login; the exported login decides. `compare_deployed_config.py --profile <login> --country <c> --doc-type <d> [--git-ref <ref>]` covers the feature configs of one form and every profile they reference. Without `--git-ref` it reads the working tree, uncommitted edits included.

## The sequence

```mermaid
sequenceDiagram
  participant U as User or assistant with approval
  participant C as Clean checkout of the merged branch
  participant S as Snapshot script
  participant I as Init scripts
  participant E as Environment tables
  U->>C: update and check the commit id
  U->>S: backup before (filter, label)
  S->>E: scan, read only
  S-->>U: counts and backup folder
  U->>I: dry run (profile, then feature configs)
  I-->>U: lines "would put", nothing written
  U->>I: real push, one ticket
  I->>E: put whole items
  U->>S: backup after (new label)
  S->>E: scan, read only
  U->>S: diff before and after
  S-->>U: only the expected keys
  U->>E: one real job, record the job id
```

## Cases

**Case AJ: pushed, printed success, first job failed.** Only the profile script ran. Nothing in the script output said the new form was unusable. The read-back of the profile table looked perfect. Only a real job exposed the missing feature config. What would have caught it: a checklist line "both tables", and the real job in step 9.

**Case AK: a flag changed under live code.** A feature branch pushed to shared DEV changed one post-processing flag. With a before and after backup the diff would have listed the changed profile key at once. What would have caught it: step 2 (clean checkout) and step 7 (the diff of the whole payload).

**Case AN: the test suite that was not a test.** A full test suite run in a shell that had a cloud login exported made 69 tests reach the real service and fail; with the login unset the same test file had 0 failures. The lesson for pushes is the mirror image: the exported login steers every script in that shell, so set it inline per command and unset it before tests (page 8).

## What the procedure still does not give you

- No atomicity: a push of several items can stop halfway, and a half-pushed state is real.
- No lock: a second person can write between your backup and your push; the diff may show their change as yours.
- No detection of a hand edit made after your read-back.
- No proof that the running service has picked the value up; only a real job (and, for services that cache settings, the runtime log) proves that.
- Step 4 is a scan of the whole table. We did not measure its duration; do not promise it will be quick.

## Key takeaways

1. The init scripts are upserts without backup, read-back, branch check, environment argument or real version; the login and the checkout are the only guards.
2. Take a backup immediately before the push and a second one after; the diff of the two is the proof.
3. Push from a clean checkout of the merged branch, one ticket at a time, profile and feature configs both.
4. Printed success is not evidence; a real job on that environment is.
5. Know the limits: no lock, no atomicity, no hand-edit detection.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[7. Rollback and Its Honest Limits]] | [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[5. The Release Workflow: Gates from Scope to Close]] | [[Home]] | Next: [[7. Rollback and Its Honest Limits]]
