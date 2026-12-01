# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a DevOps engineer, a PM or BU liaison, a QA engineer, an auditor or a director asks about moving configuration from DEV to UAT to production. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION", "hypothesis" or "not verified", keep that wording: the limit is part of the answer. The facts were checked against the repository on 2026-11-27; the release kit scripts behind the production steps are local to each release and were not read in full, so statements about them are the release agent's description. Never add document values, job ids, ticket ids, table names or host names to an answer.

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### Config and where it lives

| Term | Meaning |
|---|---|
| Bundled profile | One JSON file in the service repository that describes one reading of a form (prompt, hints, schema, post-processing rules, layout). Its deployed copy is one item in the profile table |
| Classification profile | A profile for the document-class step. Pushed by its own script into a third table; that script skips existing profiles unless forced |
| Config versus code | Config is a value in a profile or a feature config and is changed by a push. Code is the program that reads it and is changed by a build and a deploy. A change can need either or both, and the order matters (code first) |
| Deployment values | Settings of the cluster and the pipelines (replicas, table names, secret ids, broker). They travel with the code pipelines, not with the config push |
| Feature config | A JSON per country, form, channel and feature that names the profile, the model and options. Deployed as one item per file in the feature-config table. Looked up by exact channel first, then the wildcard channel |
| Mirror and project copies | Copies of the service's profiles and policies kept in the evaluation workspace for experiments. They are never deployed and are synced after a merge, from the merged develop |
| Profile table, feature-config table | The two database tables that the running service reads for profiles and feature configs. Their real names stay out of documents |
| Service setting | A value read from the cloud's application-configuration service. Written by a different script; verify the effective value in the runtime log, not the written one |
| Source of truth | The git file on the merged branch. The database item is the running copy; they are equal only if someone pushed and nobody edited the item since |

### Environments and promotion

| Term | Meaning |
|---|---|
| Back-merge | After a promotion to uat or production, merging the target branch back into the lower branches so that histories do not diverge; done by the user |
| BLOCKED, NOTHING, REVIEW, SAFE | The four verdicts of the promotion check, tested in this order. BLOCKED: the target has commits the source lacks. NOTHING: the target already contains the source. REVIEW: a fast-forward works but commits of other tickets come along. SAFE: the target is an ancestor of the source and every commit belongs to the listed tickets |
| Clean checkout | A checkout of exactly the merged branch (or a pinned commit) with an empty `git status`, used as the source of a push. Never a feature branch or a ticket worktree |
| Drift | A difference between two environments, or between an environment and git, that nobody decided. Found by the parity and comparison scripts, not by reading code |
| DEV, UAT, PROD | The three environments, each with its own tables, login and branch (develop, uat, main). The environment of a push is chosen by the login, not by the script |
| Freeze rule | While a promotion pull request, a back-merge or a release is open, no other pull request completes into develop, uat or main |
| Parity | The state in which two things that should be equal are equal: image, config and input of a failing job against the job that passed. Proven before anyone assigns responsibility |
| Promotion | Moving the code of a lower branch to the next one (develop to uat, uat to main). Config is a separate step after it |
| SIT | An environment that appears in deployment definitions and in the deployment test harness; no workflow document describes it, so this series leaves it out |

### Push mechanics

| Term | Meaning |
|---|---|
| Backup | A local copy of the affected items taken immediately before a push, written by the snapshot script. Kept outside git because it is environment data |
| Constant version stamp | Every item written by the init scripts carries the same version text, so it cannot tell which commit produced an item |
| Dry run | The push scripts' `--dry-run`: prints each put with a payload preview and writes nothing. It shows scope and count, not whether the target is the right environment |
| Exported login | A cloud login exported into the shell session. It decides which environment every script and every test in that shell touches (Case AN) |
| Init scripts | The two push scripts for profiles and feature configs. Plain upserts: no backup, no read-back, no branch check, no environment argument, no delete |
| Pinned backup | The production backup taken once and hashed by the release kit; a second backup would capture a half-pushed state, so replacing it needs the user's decision |
| Read-back | Taking a second backup after a push and diffing it against the first; the proof that exactly the expected keys changed |
| Upsert | Write the whole item whether or not it exists. An upsert never deletes anything |

### Release and evidence

| Term | Meaning |
|---|---|
| Baseline | The same documents sent to production before the code deploy, scored the same way. Valid only if its run time is before "code deployed" |
| BU-reported case | A case reported by the business unit, promoted into a regression pack with its confirmed fields. In a release every such case of the sprint runs 3 times on UAT |
| d_AA, d_PU | The release agent's disagreement measures: the largest pairwise disagreement between UAT repeats per form, and the mean disagreement between production post and the UAT runs. We read them as fractions of compared cells; the kit script was not read |
| Frozen dataset | An immutable version of the ground truth. A release pins the newest frozen version by version, hash and counts, never a draft |
| Gate | A checkpoint G0 to G7 with exit evidence in the release record. A gate is passed only when its exit rows are filled |
| Noise band | The run-to-run disagreement of the same environment, estimated here only from the BU-case repeats |
| Release kit | A folder of scripts local to each release: preflight, backup, dry run, push, verify, rollback, the production regression test and a comparison. Git-ignored; its description is in a tracked file of the templates folder |
| Release record | The state file of a release: refs, dataset pins, backup, timeline, decisions, open items. There is no tracked tool that validates it yet |
| Stable-correct, stable-wrong, unstable | The classes of a UAT cell across three repeats: 3 of 3, 0 of 3, or in between |
| Verdict words | PASS, PASS WITH OPEN ITEMS and ROLLBACK RECOMMENDED in the release agent's G6; PASS, BLOCKED, FINDING (accepted), FINDING (open) and ROLLED_BACK in the release scenario guide. Different documents, different words |

### Rollback

| Term | Meaning |
|---|---|
| Leftover | An item the push created that a put-only restore would not remove. Stated as a hypothesis in this series; the demo models it |
| Rollback plan | The decision made before the push: restore point, who runs it, items to delete by hand, how it is proved |
| Rollback record | The repository's form filled when a rollback is considered or done |
| Rehearsal | Doing backup, change, read-back, restore and read-back in UAT with a harmless ticket, with each step timed |

## FAQ

### Concepts

**1. Why is a config change riskier than a code change?**
It is invisible in code review, it lives in shared mutable state, the last writer wins, and nothing compiles it. Details: [[1. Why Config Changes Hurt More Than Code Changes]].

**2. Which copy does the running service read?**
In the paths we read, the database copy of the profile and of the feature config. The file in git is the source, not what runs. How long a worker keeps a profile in memory was not verified: say "most likely from the next job".

**3. Is there a fallback from the database to the bundled file?**
Not in the extraction paths we read: a missing profile item raises an error. We state no precedence between the two beyond that. For classification: The classification profile table is read only while the service's classification table setting is non-empty; otherwise the files inside the image are used.

**4. What are the three questions before any push?**
Which commit is the source, what is there now, and how do I get back. They are written down before the push, in the change record of [[Appendix A: Templates]].

**5. What is the difference between "merged", "deployed" and "verified"?**
Merged is a git fact. Deployed means the code build and the config push reached that environment. Verified means a real job on that environment proved it. Page 1 treats the gap between them as the main risk.

### Pushing

**6. Does the push script take a backup?**
No. It also does not read back, check the branch, check a clean tree, accept an environment argument or delete anything. The procedure of [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] supplies all of that.

**7. How does the script know which environment to write to?**
It does not. The exported login and the default table names decide. Check the login before every push, and set it inline for one command rather than exporting it.

**8. What does `--dry-run` prove?**
Which items would be put and how many. It does not prove that the target is the environment you mean, that the code is live or that the checkout is the merged branch.

**9. What happens if I omit the filter on the feature-config push?**
Every country and form in the folder is uploaded. A typo in the filter uploads nothing and the script still exits 0 ("nothing to upload"), so read the count.

**10. Why back up immediately before the push and again after?**
The first is the restore point and the second is the read-back. The diff of the two lists the keys that changed; it should be exactly the keys you declared.

**11. Can I push from my ticket worktree if my change is the only one?**
No. The database items are shared by every ticket and session on that environment, and the branch holds its own view of the files. Push from a clean checkout of the merged branch, one ticket at a time.

**12. Is "Uploaded" in the script output evidence?**
No. A new form pushed with only the profile script printed success and the first real job failed (Case AJ). The evidence is the read-back, the comparison with git and one real job.

### Environments and promotion

**13. What does BLOCKED mean and what do I do?**
The target branch has commits the source lacks. Do not use Rebase and fast-forward; review the difference with the owner, or merge without fast-forward knowing that the histories stay different. A rebased copy of a commit is enough to cause it.

**14. Why can uat be ahead of develop?**
Work of another team may exist only on uat, and a merge style that rewrites commits leaves copies with new hashes. We do not assert the current state of the branches; run the promotion check.

**15. Is production read-only for the assistant?**
By rule and by a hook, the assistant does not run the production push and restore scripts. Whether the production login itself is a read-only cloud role was not verified from the repository. Treat it as procedural until DevOps confirms.

**16. Do the trace and snapshot scripts work against production?**
Their parsers accept `prod`; the release agent says they support only DEV and UAT. The sentence in the agent file is out of date against the scripts; whether they work with the production login was not tested.

### Release and gates

**17. What decides that a release is good enough?**
The user, on evidence: the regression gate, the BU gate of 3 of 3 per confirmed field, the production baseline and the G6 post-deployment comparison. The assistant prepares and recommends; it does not decide.

**18. Why is the post-deployment threshold called lenient?**
Our reading: the allowance uses a maximum over repeats while the comparison uses a mean, and the noise band is known only from the BU-case repeats. This is our reading of the text, not a statement in the agent file. See [[Appendix D: Release Gate Catalogue]].

**19. What if a document has no UAT repeats?**
The release agent writes "cannot tell run-to-run variation from a change": neither a regression nor a pass. Only BU-confirmed fields with 3 repeats decide pass or fail.

**20. Why must the baseline be taken before the code deploy?**
A baseline after the deploy measures the new code, so it cannot say what production did before. The run time must be earlier than "code deployed".

**21. Which verdict words do I use?**
Name the document you follow. The release agent's G6 uses PASS, PASS WITH OPEN ITEMS and ROLLBACK RECOMMENDED; the scenario guide uses PASS, BLOCKED, FINDING (accepted), FINDING (open) and ROLLED_BACK.

**22. May I write "flaky" or "no regression"?**
Not without proof. The release agent bans accident, flaky, model drift, not our fault, proven, verified and no regression unless the evidence supports them. An unexplained failure is "not identified" (Case AO).

### Rollback and limits

**23. How long does a rollback take?**
Unknown. No document or record we read states a time. Measure it in a rehearsal; do not quote a number.

**24. Does a restore remove items that the push created?**
Hypothesis: no, because a put-only restore does not delete. A keyword search of the kit's helper found a put call for the restore and no delete call; that is not a full read. Plan to delete such items by hand and prove it with a read-back, and ask DevOps.

**25. Is there an automatic rollback or a real item version?**
No. Both were planned and not built. Every item carries the same version text.

### Governance

**26. Who may change Jira statuses?**
Only the user confirms each status change, one step at a time in the fixed sequence REQUIREMENT DONE, In Progress, Dev Test, Dev Done. What happens to Jira after production is a team rule: the agent asks.

**27. What if the notes and the script disagree?**
The script wins, and the note gets a ticket (Case AT). Say "at the time of writing" when you quote either.

**28. Can I quote how many production pushes are pending?**
No. It changes daily and is not recorded in this series. Keep a dated list of merged and not pushed changes per environment.

**29. Does the demo prove the real scripts are safe?**
No. It models the procedure and the failures; every value is SIMULATION. It mirrors the real promotion check by comparing verdicts, and it models the push and restore, not the real database.

---

Related: [[2. Core Idea: Every Change Has a Source, a Gate and a Way Back]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix C: Command Reference]] | [[Appendix G: Common Mistakes]]

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]
