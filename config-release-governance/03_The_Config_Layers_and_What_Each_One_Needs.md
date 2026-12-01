# 3. The Config Layers and What Each One Needs

Navigation: Previous: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[Home]] | Next: [[4. The Three Environments and the Promotion Path]]

---

**Time:** 6 minutes.
**Say this:** "'Config' is not one thing. There are at least seven places a setting can live, and each needs its own push. The running service reads only the database copies of the profile and the feature config; the JSON in git is the source, not what runs. So the first question for any change is: which layer is this, and what must I deploy for it?"

## The layers

| Layer | Source in git | Deployed copy | Written by | Needs a code build? |
|---|---|---|---|---|
| Bundled profile (prompt, hints, schema, post-processing rules, layout) | `app/pipeline/resources/bundled_profiles/<profile_id>.json` in the service repository | One profile item per profile id in the profile table of the environment | `init_dynamodb.py --profile-id <id>` | Only if the change uses a rule type or key the deployed code does not know |
| Feature config (which profile, model, channel, options) | `app/pipeline/resources/feature_configs/<country>#<doc_type>/<channel>#<feature_id>.json` | One item per file in the feature-config table; key `<country>#<doc_type>` plus `<channel>#<feature_id>` | `init_feature_config.py --filter <country>#<doc_type>` | Same as above |
| Classification profiles | `app/pipeline/resources/classification/` | A third table keyed by profile id; read only while the table setting is non-empty, otherwise files inside the image are used | `push_classification_profiles.py` | Same as above |
| Service settings overrides | Not in the profile folders | The cloud's application-configuration service, read by the service | `init_appconfig.py` (bootstrap of the application, environment and hosted configuration; later updates not verified here) | Not for a value; yes for a new setting |
| Deployment values (replicas, table names, secret ids, broker) | `helm/values.<env>.yaml` and `devsecops/*.yml` | The cluster, at deploy time | The code pipelines | It is part of the build and deploy |
| Workspace mirror and project copies | `ocr_eval_mlflow/config/{forms,policies,bundles}`, project config copies | Not deployed; used by experiments | `sync_ocr_aws_config_mirror.py` and `sync_project_config.py` (`--check` or `--write`) | No |
| Code (API and worker) | The service repository | Two separate deploy releases | The code pipelines in the deploy tool | It is the build |

The mirror and project copies belong to the repository architecture series; see "Repository Architecture and Artifact Management" for owners and checkers. The rule that matters here: they are synced from develop after a merge, never from a feature branch (page 6).

## What the running service reads

```mermaid
flowchart LR
  J[Job starts] --> F[Resolve feature config in the database]
  F -->|exact channel item| P[Profile id from the feature config]
  F -->|else wildcard channel item| P
  F -->|neither exists| E1[Error: feature config not found]
  P --> L[Load profile item from the database]
  L -->|item missing| E2[Error: config not found]
  L -->|item found| X[Run extraction with that profile]
```

What we verified in the code (at the time of writing, on develop):
- The extraction path builds the database-backed stores. A missing profile item raises an error; in the paths we read there is no fallback from the database to the bundled file. The classification path differs: The classification profile table is read only while the service's classification table setting is non-empty; otherwise the files inside the image are used.
- Feature config lookup tries the exact channel first and the wildcard channel (`*`) second. If neither exists it raises an error naming the key. The feature config carries the profile id and, optionally, a secondary profile id and its own table and region.
- Items are converted from database decimals to plain numbers when read.
- The read code we saw does not check the `enabled` attribute that the scripts write.
- Files-backed stores exist for local development and evaluation. They are not what the deployed request path builds.

What we did not verify: how long a profile stays cached inside a running worker. The executor keeps a small cache inside one executor object, and the request and task code create the executor when they run, so a push most likely applies from the next job; we did not load-test that. Say "most likely from the next job", not "instantly".

So the JSON in git is the source and the database item is the running copy. They are equal only if someone pushed and nobody edited the item since.

## What to deploy for which change

| Change type | What to deploy | Where to verify |
|---|---|---|
| Edit a hint, rule parameter or prompt in an existing profile | Push the profile item | Read back the profile (`check_dynamodb.py --compare-local`, or a before and after snapshot diff), then one real job |
| Change a model, a channel option or the profile reference in a feature config | Push the feature configs of that country and form | Compare feature configs with the deployed items (`compare_deployed_config.py`), then one real job |
| New form | Code if it needs new rules or schema handling, then both pushes | Both tables read back; the `feature_configs/<country>#<doc_type>/` folder exists; one real job (Case AJ) |
| New rule type or new key the code reads | Code build and deploy of API and worker first, then the config | Both deploy releases on the same build; then read-back and a real job |
| Classification change | Push the classification profile | That script skips existing profiles unless forced; read back, then one real job |
| New or changed service setting | The settings service, plus a cold start if the reader caches | The effective value in the runtime log, not the written value (Case Q) |
| Cluster or pipeline setting | The code pipeline | The parity audit (page 4) |
| Mirror or project copy | Sync after the merge | `--check` and the test suites |

## Order of operations after a merge

1. Merge the pull request into develop (squash).
2. Deploy the code of the merged develop: API and worker are two separate releases; check both ran.
3. Take a clean checkout of the merged branch. Never use a feature branch or a ticket worktree.
4. Back up the affected items, dry-run, push, read back (page 6).
5. Verify with a real job on that environment and record the job.
6. Sync the mirror and project copies from the merged develop and run the test suites.

Code first, config second, is the order in the bug-fix procedure and the release agent. The reason: new code must tolerate old config for the window between the two. The release agent also recommends testing both orders locally, and the rollback, if time allows, and recording "not tested" if not.

## Why not from a feature branch or a ticket worktree

A branch holds its own view of the files. The items in the database are shared by every ticket and every session on that environment. A push from a branch replaces another ticket's item with an older or different version of the same file. The environment you push to is chosen by the login, not by the branch, so the branch discipline is the only guard (Case AK). The same logic applies to the feature-config script: without `--filter` it uploads every country and form in the folder, so an unfiltered push from the wrong checkout touches all of them.

## Cases

**Case AJ: one form, two tables.** Pushing a form means two scripts and two tables. After the profile alone, the first job failed on the missing feature config. The profile script now ends with a printed reminder; the checklist item is "the feature-config folder for this country and form exists and was pushed".

**Case Q: the value written is not the value in effect.** For a different service of ours, a model switch went through the settings service. The value was written and read back correctly, but warm containers had read it once and kept it, so the comparison between two arms measured repeat noise. Rule: verify the effective value in the runtime log, and force a cold start when the reader caches.

## Key takeaways

1. There are at least seven places a setting lives; each has its own source, copy and push.
2. The running service reads the database copies of the profile and the feature config; git is the source, not what runs.
3. A form needs both the profile and the feature config; a missing feature config fails at the first job.
4. Deploy code first, then config, from a clean checkout of the merged branch; verify with a real job.
5. A value is live only when the runtime proves it, not when the script printed success.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix C: Command Reference]]

Navigation: Previous: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[Home]] | Next: [[4. The Three Environments and the Promotion Path]]
