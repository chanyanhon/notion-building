# 4. The Three Environments and the Promotion Path

Navigation: Previous: [[3. The Config Layers and What Each One Needs]] | [[Home]] | Next: [[5. The Release Workflow: Gates from Scope to Close]]

---

**Time:** 6 minutes.
**Say this:** "There are three environments, each with its own tables, its own login and its own branch. A change moves DEV, then UAT, then production, and at each step the same two questions are asked: is the source what we think, and is the target what we think? The promotion check answers the first for the code branches with four verdicts. The parity and read-back checks answer the second for config. Neither is automatic; a person runs them."

## The three environments

| | DEV | UAT | PROD |
|---|---|---|---|
| Purpose | A ticket is verified here first | Batched tickets are retested and regressed here | Real traffic |
| Code branch | develop | uat | main, reached by a pull request from uat |
| Config source for the push | A clean checkout of the merged develop | A clean checkout of uat after the promotion | One commit, pinned by the dry run |
| Who pushes config | The assistant after approval, or the user | The same, one ticket at a time | The user only |
| Backup before the push | Case evidence folder (snapshot script) | Case evidence folder (snapshot script) | One backup per release, pinned once |
| Login | A cloud login profile for the environment | The same for UAT | The same for production; the assistant only reads |

The branch and source rows are the procedures of the bug-fix agent (DEV and UAT) and the release agent (production). The deploy definitions in the service repository are started by hand: the four environment pipeline files for deployment have no automatic trigger, and the continuous-integration file triggers on develop. The deploy definitions also include a SIT environment, the values folder has a SIT file and the deployment test harness accepts "sit"; none of the workflow documents describe SIT, so this series treats it as out of scope.

## Access model

- Each environment has its own entry in the project's `bugfix_profile.json` under `environments`: account, SSO profile, region, log group, bucket and the two config tables. The values are read from that file; they are not copied into chat or documents.
- A person signs in with the environment's SSO profile (`aws sso login --profile <profile> --no-browser`) and opens the printed URL. A session can expire in the middle of a run.
- The environment is chosen only by that login (and the default table names). None of the init scripts has an environment argument.
- Production is read-only for the assistant by rule: the push and restore scripts are denied to it by a hook, and the release agent sends test documents to production only for an exact, approved run. Whether the production login itself is a read-only role at the cloud level cannot be verified from the repository: the bug-fix agent describes the production profile as a read-only role, while the release agent lists a dedicated read-only monitoring profile among its planned improvements. Treat the rule as procedural until the role is checked with DevOps.
- `trace_job.py` and `config_snapshot.py` accept `--env prod`. The release agent says they support only DEV and UAT; that sentence is out of date against the scripts.

## Is the target what we think? Parity and drift checks

| Check | What it compares | Writes? | Output |
|---|---|---|---|
| `check_dynamodb.py --compare-local` | One profile item against the local JSON; also checks the key, the `enabled` flag, a non-empty version and payload | No | Exit 1 on any error |
| `compare_deployed_config.py` | The feature configs of one country and form, and every profile they reference, against git (a ref or the working tree) | No | Exit 0 identical, 1 differences, 2 cannot read; long values shown as length and a short hash |
| `config_snapshot.py backup` then `diff` | Items in both tables before and after a push | Local files only | Counts, and keys that were added, removed or changed; never values |
| `verify_dev_uat_parity.py` | Static deployment files of DEV and UAT, without contacting the cloud or the cluster | No | A structured audit result |
| Component cross-check (release gate G2) | Code head, deployment files, tables against git, and a trace of one UAT job | No | Rows in a form; "not checked" is allowed |

Caution: if `compare_deployed_config.py` runs from a working tree and no `--git-ref` is given, it compares the working tree, including uncommitted edits. Use `--git-ref` with the ref you mean.

Drift we met (generic): hand edits in production are possible because writes are manual, so the release agent compares the release files with a backup of live production and not only with git. A static audit of DEV and UAT deployment files found a UAT service pointing at the DEV message broker and a UAT service without an explicit secret id, both most likely from copied values (Case AM). Notes say the files were corrected afterwards; we did not re-audit them for this page, and whether the corrected files are what runs in the cluster needs runtime evidence, which the audit marked as pending.

## The promotion check: develop to uat

`uat_promote_check.py` is read-only. It fetches origin (unless `--no-fetch`), then:

1. Lists the commits on the target that the source lacks (`source..target`). The target is `origin/uat`, the source `origin/develop`.
2. Lists the commits the promotion would carry (`target..source`) and the last line of the content difference.
3. Finds ticket keys in the commit subjects. If you pass `--tickets`, commits whose keys do not intersect that list are "other ticket" commits.
4. Gives a verdict in a fixed order.

```mermaid
flowchart TD
  A[Fetch and list both sides] --> B{Target has commits the source lacks}
  B -->|yes| BL[BLOCKED]
  B -->|no| C{Source has commits the target lacks}
  C -->|no| N[NOTHING]
  C -->|yes| D{Commits of tickets not on the list}
  D -->|yes| R[REVIEW]
  D -->|no| S[SAFE]
```

| Verdict | Meaning | Exit code | Action in the bug-fix procedure |
|---|---|---|---|
| BLOCKED | The target has commits the source lacks | 1 | No rebase and fast-forward. Review the difference with the owner, or merge without fast-forward knowing the histories stay different. Create the pull request only if the user asks |
| NOTHING | The target already contains the source | 1 | Nothing to promote; go on to the config push |
| REVIEW | Fast-forward is possible, but commits of other tickets come along | 0 | List them and ask the user to accept or wait |
| SAFE | The target is an ancestor of the source and every commit belongs to the listed tickets | 0 | Offer a pull request with "Rebase and fast-forward" |

The order matters: BLOCKED is tested before NOTHING, NOTHING before REVIEW. The ticket test only runs if you pass tickets. The description written by `--write-description` is cut to 4000 characters (the limit of the pull request field) and lists at most 40 promoted commits.

Why can uat be ahead of develop? At the time of writing the workspace overview noted that uat can hold commits that develop lacks and that a back-merge decision was open; run the check for the current state. In general git terms, a merge style that rewrites commits also leaves copies with new hashes; if such a copy exists on one branch only, the next check sees it as a commit only on the target. We do not assert the current state of the branches here; run the check.

## Freeze rule and back-merge

While a develop to uat pull request or a back-merge request is open, no other pull request completes into develop or uat (the bug-fix agent's rule). The release agent adds main: from the first pull request until verification, no other pull request completes into develop, uat or main. After a completed promotion, `git rev-parse origin/develop origin/uat` must show the same hash, otherwise stop. For production, the release agent says: if main has commits that uat lacks, the pull request uat to main uses a merge without fast-forward, never a squash; afterwards main is merged back into uat and develop, by the user.

A repository hazard: tracked files with a literal `*` in the name (the wildcard feature configs) can make a rebase fail with a false "would be overwritten" message (Case AR). Use a merge when the diffs do not overlap.

## Key takeaways

1. Each environment has its own tables, login and branch; the environment is chosen by the login, never by a script argument.
2. Promote develop to uat only after `uat_promote_check.py`: BLOCKED, NOTHING, REVIEW, SAFE, tested in that order.
3. Config parity is checked by read-only scripts that a person must run; nothing runs them for you.
4. Production is read-only for the assistant by rule; the role itself was not verified here.
5. Freeze the target branches while a promotion or release is open, and compare the two heads afterwards.

---

Related: [[3. The Config Layers and What Each One Needs]] | [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix E: Environment and Approval Rules]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[3. The Config Layers and What Each One Needs]] | [[Home]] | Next: [[5. The Release Workflow: Gates from Scope to Close]]
