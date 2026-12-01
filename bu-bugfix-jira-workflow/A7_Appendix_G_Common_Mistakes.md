# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake, and to diagnose a problem they describe. Each row has what went wrong, why it hurts, and what to do instead. Rows are grouped by category. A row marked (repo) restates a repository rule written in the agent file, a script or the shared rules; a row marked (guidance) is our advice in this series. Every example is generic: no ticket, job or document identifiers appear here on purpose.

---

## Intake and evidence

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 1 | Analysing the screenshot BU attached (repo) | BU may have cropped or edited it. You test something different from production. | Download the original from storage. Record file name, size and SHA-256. Compare with the BU copy; keep the BU copy under its own name. |
| 2 | Skipping the original download because the ticket already has an image (repo) | The step `p0_document` is mandatory; the BU image is never the golden source. | Always download the stored original, even when an image is supplied. |
| 3 | Converting or re-encoding the downloaded original (repo) | The bytes you test are no longer the bytes production saw. | Rename only: give the file the extension that matches its real format; the hash does not change. Record the extension. |
| 4 | Waiting days before reading the trace (repo) | DEV and UAT logs and job records expire. | Capture the trace and the stored result on the day the ticket arrives. |
| 5 | Not knowing which environment the job ran in (repo) | You trace the wrong system and find nothing. | Ask. A job missing in DEV is often in UAT. |
| 6 | Overwriting one trace file when a ticket has several jobs (repo) | The first job's evidence is lost. | Save each job under its own label. |
| 7 | Reading field values from the last log line of a job (repo) | The service log truncates the final success line, so the field list is incomplete. | Read the complete stored result with the trace tool's result option and keep it in `evidence/`. |
| 8 | Using the job-id trace tool on the PH project (repo) | PH DEV logs carry no job id, so there is nothing to join on. | Use the PH model-check and app-config snapshot tools instead. |
| 9 | Skipping the trace silently when SSO has expired (repo) | The step is marked done with nothing behind it. | Ask the user to log in and wait; skip only with a reason, and say so. |

## Planning and decisions

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 10 | Running experiments before writing a plan (repo) | You cannot justify the cost or the conclusion afterwards. | Write and approve the plan first. Validation refuses recorded runs with no plan. |
| 11 | Using "latest" dataset (repo) | Baseline and candidate may use different data. | Pin the dataset version in the plan and use the same version for both arms. |
| 12 | Running every document in the input folder (repo) | Some have no ground truth, so they prove nothing. | Run only documents that have ground-truth rows; state n of N and how many have a target value. |
| 13 | Not counting ground-truth rows with a target value (repo) | With zero such rows the run proves only "no regression on blanks", not recall. | State the count and what it can and cannot prove; rely on the reported document for the fix. |
| 14 | Omitting the BU-pack coverage statement (repo) | You do not know which earlier tickets your change can affect. | List the promoted cases of the form, counts only, and say the matrix reruns them automatically. |
| 15 | Starting with the expensive lever (repo) | Model or code changes cost more and carry more risk than a hint. | Cheapest lever first: hint, postprocess, crop or DPI, second lane, model or effort, code. |
| 16 | Choosing what an empty value looks like yourself (repo) | Downstream systems may break. | Ask the user and record the decision. |
| 17 | Putting code changes in a config PR (repo) | A config rollback would drag the code with it. | Code and config are separate commits; code is off by default and config switches it on. |
| 18 | Skipping the two to three design options on a contract change (repo) | You pick the first shape and its blast radius is unknown. | Write 2 or 3 options with blast radius; prefer the API boundary behind a per-form switch. |

## Experiments and gates

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 19 | Trusting a pass on one or two documents (repo) | It could be chance. | Run staged repeats and check every document whose target field got worse. |
| 20 | Launching the 3 + 3 repeats automatically (repo) | Wasted cost on a candidate that already failed. | Run one baseline and one candidate first; spend the extra repeats only after an audited improvement. |
| 21 | Believing a result from a different session (repo) | Results drift between sessions; the same wording scored very differently on different days. | Compare a candidate and its baseline in the same session, back to back. |
| 22 | Changing more than one thing in a variant (repo) | You cannot tell which change caused the effect. | One change per variant, one change per probe round. |
| 23 | Document-specific wording in a hint (repo) | It overfits to this document and is contagious on others. | General wording only; keep the hint in a file and record its hash. |
| 24 | Adding "one more sentence" to a winning hint (repo) | One appended sentence can remove the win. | Change one thing at a time and keep every hint file. |
| 25 | Treating a diagnostic-probe pass as a fix (repo) | The probe changes behaviour (observer effect) and is only a hypothesis. | Run the normal plan, the frozen A/B, the gates and the BU pack before shipping anything. |
| 26 | Waiting for a stuck probe run (repo) | A run with no result after about three times the normal time is stuck. | Kill it and note it; do not wait. |
| 27 | A regression hidden by an improved average (repo) | One document gets worse unnoticed. | List every document whose target field got worse; record the decision if it is accepted and write it into the PR and the BU message. |
| 28 | Comparing against the best baseline run (repo) | Noise looks like improvement. | The gates use the worst baseline run, and the regressions are judged against the baseline spread. |
| 29 | Rerunning an old arm without looking in the tracker first (repo) | Scratch folders are cleaned; the arm may already exist with its artifacts. | Look it up in the experiment tracker by ticket tag; rerun only when the dataset version, code or config differs, and say why. |
| 30 | Assuming an arm runs the setting you changed (guidance) | A cached or warm container can keep the old model, so the arm never ran what you think. | Check the effective value in the runtime log before reading any result. |

## Dataset and ground truth

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 31 | Filling the expected value from the system's own output (repo) | You score the system against itself. | Use the BU value, or the owner's confirmation; otherwise an explicit owner rule, recorded as derived. |
| 32 | Calling a derived value "BU-confirmed" (repo) | The claim is false and a later reader trusts it. | A derived value stays `pending_bu`; reports say "derived". An owner-confirmed value is labelled owner-confirmed. |
| 33 | Promoting a case without `--fields` (repo) | The whole row counts as confirmed, including cells nobody checked. | List only the fields BU or the owner confirmed. |
| 34 | Promoting a field the form policy skips (repo) | The case scores zero fields and can never catch its own bug. | Check `fields_evaluated` on the BU pass; remove a field from the skip list only after asking the user, because it also changes the frozen release scoring. |
| 35 | Editing ground truth, lineage or manifests by hand (repo) | The ledger and the files disagree; the hook denies the write. | Use the version tool: new, add-change, apply, verify, freeze. |
| 36 | Freezing a version with an unconfirmed change (repo) | A probe or guess becomes permanent truth. | Freeze only when every record is BU or owner-rule confirmed and the user says so; otherwise it stays a draft and is an open item. |
| 37 | Using a draft version as gate evidence (repo) | A draft can still change. | Draft is for a probe only; gates use a frozen version. |
| 38 | Editing or deleting a snapshot a run used (repo) | The run can no longer be reproduced. | A changed expected value is a new promotion in a new snapshot. |
| 39 | Freezing a snapshot after every promote (repo) | Many near-identical snapshots. | Freeze once per batch; an unchanged case set reuses the newest snapshot. |
| 40 | Sending a classification ticket down the field path (repo) | There is no field ground truth for a wrong document class. | Use the classification promote and verify commands and the classification run source. |

## Git and worktrees

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 41 | Working in the main service checkout (repo) | Parallel sessions switch each other's branch. | One worktree per ticket; the main checkout stays on `develop`. |
| 42 | Using `--force`, removing or resetting a worktree another session owns (repo) | You destroy someone's work. | Stop and ask. Never stash, restore, reset or clean what you did not create. |
| 43 | Committing on `develop`, the base or a protected branch (repo) | Bypasses review; the hook asks. | Commit on the fix branch only. |
| 44 | Rebasing or force-pushing a pushed branch (repo) | You rewrite what others may have pulled. | Rebase only while unpushed; afterwards merge the base in and re-test. |
| 45 | Touching a colleague's branch (repo) | You change work you do not own. | Stop and ask. |
| 46 | Mixing tooling changes with ticket changes in one workspace commit (repo) | The history cannot be read or reverted per purpose. | Tooling in separate commits from ticket milestones; never amend. |
| 47 | Bypassing the pre-commit checks (repo) | A broken state gets committed. | Fix the failure; never bypass without approval. |
| 48 | Writing a feature branch's config into the mirror (repo) | The mirror now disagrees with `develop` and tests fail later. | Sync the mirror and project copies only after the merge, from `develop`. |

## Deployment and tracker status

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 49 | Pushing config to the shared store from a fix branch (repo) | Overwrites another ticket's profile or feature config. | Push only after the PR is merged, from a clean checkout of the merged branch, one ticket at a time. |
| 50 | Pushing without a backup and a dry run (repo) | No way back and no preview. | Back up the items to `evidence/`, dry-run, push, read back and diff. |
| 51 | Verifying on DEV when only the code or only the config is live (repo) | The test proves nothing about the change. | Both live and the read-back diff clean, then one real job. |
| 52 | Moving the tracker status two steps at once (repo) | The tracker refuses, and the record is wrong. | One step at a time: `In Progress`, `Dev Test`, `Dev Done`, each confirmed. |
| 53 | Setting `Dev Done` for DEV alone (repo) | It claims UAT evidence that does not exist. | Only after our own UAT retest and `p8_dev_done`. |
| 54 | Skipping the promotion pre-check or offering fast-forward on `BLOCKED` (repo) | Commits that exist only on `uat` can be lost. | Run the read-only check; `SAFE` allows rebase-and-fast-forward, `REVIEW` needs an answer, `BLOCKED` needs the owner. |
| 55 | Completing another PR during the promotion freeze (repo) | It changes the source or the target and breaks the fast-forward. | Hold other merges into `develop` and `uat` until the promotion and back-merge are done; then check both heads match. |
| 56 | Asking BU to retest for us (repo) | The BU retest belongs to the PM. | We retest in UAT ourselves with a real job. |

## Communication and privacy

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 57 | Putting document values in tracker comments, chat, notes or commits (repo) | Data leak. | Field names, counts, hashes and format classes. The Phase 9 comment is the single approved exception. |
| 58 | Copying the Phase 9 values anywhere else (repo) | The exception becomes a leak. | They stay in that one comment; the closing PM comment has no values. |
| 59 | Building the audit table from the stored record for a reshaped field (repo) | The record shows text where the API returns a list, so BU sees the wrong shape. | Read the job through the API in the format the consumer sees. |
| 60 | Saying "fixed" after a local test (repo) | BU tests UAT or production. | Say what was verified and where; say "not production approval". |
| 61 | Blaming wording in a BU message or PR (guidance) | It starts an argument and hides the facts. | Calm, factual wording: what was reported, what we found, what changed, what is out of scope. |
| 62 | Sending the manager email or BU message from the agent (repo) | The step is draft-only. | Save the drafts in `evidence/`; the user sends them only for an official escalation. |
| 63 | Writing ticket or job identifiers into shared or series text (guidance) | Identifiers can be traced back to real tickets and customers. | Case letters only; counts, hashes and field names. |

## Process and records

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 64 | Skipping a step silently (repo) | Nobody knows it was skipped. | Mark it `skipped` or `n_a` with a reason. |
| 65 | Ignoring a step marked `[approval]` (repo) | You act on a shared system without a yes. | Stop and ask; a hook may also ask, but do not rely on it. |
| 66 | Ending a session while `validate` or the docs check fails (repo) | Inconsistent records survive; the stop hook blocks once. | Fix the failure, then finish. |
| 67 | Fixing something that does not reproduce (repo) | Unneeded change and risk. | Record the evidence and close as "no change needed" or ask BU for a fresh example. |
| 68 | Treating the checklist as proof (guidance) | Evidence is optional text and "decided by" is self-declared. | Read the evidence behind `done`; the checklist shows consistency, not truth. |
| 69 | Putting notes, scripts or logs in `data/` (repo) | `data/` holds only the original and the one-row ground truth. | Scratch goes outside the repo; evidence goes in `evidence/`. |
| 70 | Creating ticket or session files in the docs folder (repo) | They get lost and clutter the repository state. | Ticket state lives in the case folder; lessons go in the knowledge note. |
| 71 | Closing the loop only in chat (guidance) | The next person cannot find it. | Update the case, `handoff.md` and the knowledge note. |

---

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]
