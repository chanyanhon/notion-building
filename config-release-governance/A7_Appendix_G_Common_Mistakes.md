# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (pages 1 to 8, told by letter, without ticket ids, job ids or values), from the release agent and the BU Bugfix agent, from reading the two push scripts, the snapshot, comparison and promotion scripts and the hook script, and from the demo's seven faults. A row that rests on an unverified statement says so. Marks: Case letters refer to [[8. Case Studies: Surprises We Met on the Way to Production]]; "demo" means the synthetic demo, where every value is SIMULATION. Never add document values, job ids, ticket ids, table names, account ids or host names when you use these rows in a ticket or a message.

---

## Source and layers

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Treating "merged" as "deployed" | The running service reads the database copy and the deployed build, not the file on develop; users see neither the change nor the bug | Say merged, deployed and verified separately; verify with a real job on that environment |
| Pushing only the profile for a new form | The feature config is a separate table and script; the first job fails with "feature config not found" (Case AJ) | Push both, read both tables back, run one real job |
| Pushing config before the code that reads it | A new key or rule type that the deployed code does not know is ignored or fails | Code first, then config; check the API and the worker are on the same build |
| Forgetting that API and worker are two deploy releases | One side stays behind; the schema shows a field and the stored data holds null (Case AS) | Record both builds as part of "code deployed" and compare them |
| Editing the database item by hand to fix it quickly | Git no longer equals the environment, and the next push silently overwrites the edit or keeps it | Change the file in git, merge, and push from a clean checkout |
| Assuming the bundled file is a fallback for a missing database item | In the paths we read there is none; a missing item raises an error | Check the item exists with the profile check before the first job |
| Assuming a cache or a setting is picked up instantly | A setting read once per warm container keeps the old value (Case Q); for profiles the cache duration was not verified | Say "most likely from the next job"; verify the effective value in the runtime log; force a cold start when the reader caches |
| Calling a mirror or project copy "deployed" | They are for experiments; nothing reads them in production | Sync them after the merge and name them as copies |
| Changing deployment values and expecting a config push to carry them | Replicas, broker and secret ids travel with the code pipelines | Use the pipeline; run the parity audit of the deployment files |
| Copying values from one environment's deployment file to another | A UAT service pointed at the DEV broker and another lacked a secret id (Case AM) | Audit the files with the structured script and collect runtime evidence |

## Push mechanics

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Believing "Uploaded" in the output | The scripts print success whatever the target or content; there is no read-back | Read back with a second backup and a diff, then run a real job |
| Pushing without a backup | There is no restore point; the old item is gone | Back up immediately before every push, one ticket at a time |
| Taking the backup long before the push | Someone else may have written in between; the restore point is stale | Back up immediately before; read the counts |
| Omitting `--filter` on the feature-config push | Every country and form in the folder is uploaded | Always pass the exact folder name; read the dry-run count |
| Typing the filter wrongly and trusting exit 0 | A filter that matches nothing prints "nothing to upload" and still exits 0 | Read the item count in the dry run; a zero is an error |
| Leaving out `--profile-id` on the profile push | A default profile id exists in the script; the wrong profile is pushed | Always name the profile; read the dry-run output |
| Using the push backup filter and the push filter as if they were the same | The backup filter is a substring of the item JSON; the push filter is an exact folder name | Use the same words, then compare the item counts both print |
| Diffing two empty folders and reading exit 0 as proof | An empty diff of empty backups proves nothing | Check the counts first; an empty first backup is right only for a new form |
| Reading a read-back diff that lists extra keys as noise | Extra keys mean another writer, or a filter wider than intended | Stop; find who wrote; decide before going on |
| Comparing feature configs to the working tree | Uncommitted edits are included and the comparison says "equal" | Pass the git ref you mean |
| Trusting the constant version text to say what is deployed | Every item carries the same version; it cannot identify a commit | Record the commit id of the checkout in the change record |
| Pushing several tickets between two backups | The restore point is shared and cannot be undone per ticket | One ticket at a time, a backup before each |
| Running a push while another session is pushing | No lock exists; the diff shows their change as yours | Ask or check; wait |
| Pushing profile and feature configs in a mixed order without a plan | A half-pushed state is real; there is no atomicity | Push in a stated order, read back both, keep the dry-run output |

## Environment and login

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Exporting a cloud login for the whole session | Every script and test in that shell uses it; a push lands in the wrong environment, or tests reach the real service (Case AN) | Set it inline for one command; unset before tests |
| Assuming the dry run shows the environment | It shows items, not the account | Check the active login with a read-only call before any write |
| Running the full test suite with a login exported | 69 tests reached the real service and failed in one case | Unset the login first; expect 0 failures |
| Pasting a profile name or a table name into a ticket | It names an account or a resource | Say "an SSO profile for the environment"; keep names in the project profile file |
| Assuming the production login is read-only at the cloud level | It was not verified; the rule is procedural | Ask DevOps; record the answer; until then say "by rule and by a hook" |
| Believing the release agent that trace and snapshot support only DEV and UAT | The scripts accept `prod`; the agent sentence is out of date | Read the script; say whether it was tested with the production login |

## Promotion and branches

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Pushing config from a feature branch or a ticket worktree | The branch holds another view of the files and overwrites another ticket's item (Case AK) | Push from a clean checkout of the merged branch |
| Skipping the promotion check | A promotion with extra commits on the target is not a fast-forward | Run it; read the verdict; BLOCKED, NOTHING, REVIEW, SAFE in that order |
| Offering Rebase and fast-forward after BLOCKED | It cannot work and rewrites commits | Review with the owner, or merge without fast-forward knowing the histories stay different |
| Thinking a rebased copy is "the same commit" | Same content, different hash: it counts as a commit only on the target | Look at the commits only on the target; use a merge style that keeps hashes |
| Retrying a rebase that failed with "would be overwritten" on a clean tree | Tracked files with a literal `*` in the name trip it every time (Case AR) | Use a merge when the diffs do not overlap |
| Completing another pull request while a promotion is open | The source or target changes and the fast-forward breaks | Freeze develop, uat and main until verification or back-merge |
| Not comparing the two heads after a promotion | A stale difference goes unseen | `git rev-parse origin/develop origin/uat` must show one hash; otherwise stop |
| Squashing the pull request `uat` to `main` when main has extra commits | History is rewritten and the next promotion is BLOCKED | Merge without fast-forward; back-merge `main` into `uat` and `develop` |
| Forgetting the back-merge | The branches diverge again | Make it a G7 row; the user performs it |
| Letting merged config changes wait for a push window without a dated list | A stale checkout is pushed, and the gap to the UAT evidence grows | Keep a dated list of merged and not pushed changes per environment; re-check the evidence date before the push |

## Regression gate and evidence

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing the dataset by name or by "newest at that moment" | A release copy of the ground truth lacked later fields; correct output was scored wrong (Case AP) | Pin the newest frozen version with its hash and counts; stop if a newer one appears |
| Using a draft dataset as gate evidence | It can change | Only frozen versions |
| Scoring lists as text | Several tickets looked wrong in UAT only because of list shape (Case AQ) | The policy scorer splits both sides; never mix its counts with the kit's cell comparison |
| Counting a pass on zero fields as a pass | The policy skipped the confirmed fields (Case C) | Check that the fields evaluated equal the confirmed fields |
| Making a repeat with `--resume` | It reuses saved results, creates no jobs and counts as zero repeats | A repeat is a separate run id with its own job ids; prove it in the inventory |
| Taking the production baseline after the code deploy | It measures the new code | The run time must be before "code deployed" |
| Declaring the release good because the aggregate is calm | A confirmed field can flip to wrong inside a calm aggregate | Clause 2: no confirmed field moves from correct to wrong |
| Reading a production-versus-UAT difference on an unrepeated document as a regression or as a pass | The noise band is known only from the BU-case repeats | Write "cannot tell run-to-run variation from a change" |
| Sending all documents to production without a canary | A bad token or a wrong form wastes the run and creates real jobs | One canary per form first; approved label and document set |

## Findings and reporting

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Re-running until green | It hides instability | Classify the cells; write the finding with proven, not proven, ruled out |
| Blaming the product before the scorer | The wrong score may come from the scorer, the ground-truth version, the scope or the file key | Rule out a scoring artifact first, offline, with no new jobs |
| Writing "flaky", "model drift" or "not our fault" | They assert a cause that was not proven | Write "not identified" and keep the parity proof (Case AO) |
| Assigning responsibility without a parity proof | Image, config and input may all match | Prove the image hash, config equals git and a trace first (scenario R09) |
| Quoting a number without a run id | It cannot be traced | Every number carries a run id and a date |
| Using adjectives instead of counts | The reader cannot verify | "wrong 4 of 4 UAT runs, one date" |
| Repeating a stale sentence from a note | The note was older than the code (Case AT) | The script wins; file a ticket on the note; say "at the time of writing" |
| Quoting a pending count of production pushes | It changes daily and is not recorded here | Describe the pattern; keep a dated list elsewhere |

## Rollback

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Having no rollback plan until something fails | Nobody knows who runs it, with which backup | Write the plan before the push (Appendix A, template 6) |
| Assuming a restore removes what the push created | Hypothesis: a put-only restore leaves new items in place; the demo models it | Name items to delete by hand; prove with a read-back; ask DevOps or rehearse |
| Quoting a time to roll back | No time is recorded anywhere | Say "unknown"; measure it in a rehearsal |
| Taking a second production backup after a partial push | It holds a half-pushed state | The pinned backup is taken once; replacing it needs the user's decision |
| Restoring a stale backup over later changes | Another ticket's item is overwritten | Compare the backup with the post-push state; allow a stale restore only deliberately |
| Rolling back without a changed config to undo | It only hides the cause (Case AO) | Prove parity first; roll back on named triggers |
| Rolling back code without checking the config fit | The old image may not read the current config | Re-verify the config against that image |
| Patching by hand because there was no backup | It worked once because someone knew the items (Case AK) | Take the backup; a patch becomes a restore |

## Approvals and governance

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing "approved" after a smoke test or one document | The claim has no evidence | The release verdict is the user's, on the gates |
| Letting the assistant run the production push or restore | A typed word does not protect against an agent that can type it | The user runs them in their own terminal; a hook denies the agent |
| Jumping Jira statuses | Jira enforces REQUIREMENT DONE, In Progress, Dev Test, Dev Done | One step at a time, each confirmed; never backwards |
| Taking a decision for the user when they are away | A consumer-facing choice is theirs | Take the safer default, mark it `default`, list it as an open item |
| Putting document values or ids into tickets, chat or git | Privacy | Only counts, hashes, field names and folders; values in the one approved exception only |
| Building a harness and calling it audited without a cold replay | Gaps appear only when a fresh session follows it | Replay a finished release in a new session and fix what it gets wrong |

---

Related: [[8. Case Studies: Surprises We Met on the Way to Production]] | [[Appendix A: Templates]] | [[Appendix E: Environment and Approval Rules]] | [[10. Minimum Version You Can Adopt Tomorrow]]

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
