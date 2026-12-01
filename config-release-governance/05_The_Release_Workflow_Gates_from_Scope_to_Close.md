# 5. The Release Workflow: Gates from Scope to Close

Navigation: Previous: [[4. The Three Environments and the Promotion Path]] | [[Home]] | Next: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]]

---

**Time:** 6 minutes.
**Say this:** "A production release is eight gates, G0 to G7. Each gate has exit evidence written in a release record, and a gate is passed only when its rows are filled. The user, not the assistant, decides release or no release, and runs every production write. The rules here are the release agent's rules; the scripts behind them are a local kit that this series did not read."

## The gates

| Gate | Question it answers | Exit evidence |
|---|---|---|
| G0 Intake and git state | Which release, which tickets, are the health checks green? | Release folder and record opened; health checks recorded; the four-line reply (scope, gates, decisions, approvals) |
| G1 Scope and readiness (read-only) | Which commits go to production and which ticket owns each? | Scope matrix complete; every commit mapped or decided; merge type chosen; config push scope decided |
| G2 UAT regression gate | Does the newest frozen dataset still pass on UAT, and does every BU-reported case pass 3 of 3? | Dataset pins; run inventory with distinct job ids; component cross-check rows or "not checked"; production baseline taken before the code deploy |
| G3 Findings | A BU ticket is still wrong: why, and what do we do? | A finding and a decision for every field that is not 3 of 3 |
| G4 Reports and go/no-go | What does the evidence say, and does the user release? | Report approved as final by the user; go or no-go in the decision log |
| G5 Deployment | Are code and config live, and equal to what we planned? | Pull request merged and verified; code deployed; backup pinned and hashed; dry run reviewed; push by the user; verify passed for the pinned commit |
| G6 Post-deployment | Did production behave like UAT, and do we roll back? | Post run complete; verdict recorded and decided by the user |
| G7 Closeout | What do we keep and merge back? | Back-merge requests; lessons recorded; health checks run again |

```mermaid
flowchart LR
  G0[G0 Intake] --> G1[G1 Scope]
  G1 --> G2[G2 UAT regression]
  G2 --> G3[G3 Findings]
  G3 --> G4{G4 Go or no-go}
  G4 -->|no-go| X[Stop or delay]
  G4 -->|go| G5[G5 Deploy: code first, then config]
  G5 --> G6{G6 Post run}
  G6 -->|pass| G7[G7 Close]
  G6 -->|trigger| RB[Rollback decision by the user]
  RB --> G7
```

## The principles that override habit

The release agent opens with seven principles, learned in a real release.
1. Report only what the evidence shows: counts, run ids and dates, not adjectives. An unexplained failure is "not identified". Words banned without proof: accident, flaky, model drift, not our fault, proven, verified, no regression.
2. The user decides: release or not, accepting a finding, delaying a ticket.
3. Measure before you blame the product: the wrong score may come from the scorer, the ground-truth version, the scope or the file key.
4. Production writes belong to the user.
5. Customer data stays local.
6. Never edit a script while it runs, and never overwrite another tool's evidence.
7. Do not infer a result from another result; a row not checked says "not checked".

## The artifacts

One folder per release, local and git-ignored (only the templates are tracked), with subfolders for intake, pre-deployment evidence, reports, deployment, post-deployment and closeout, plus the release's own copy of the script kit. Raw results and backups live outside the repository. The release record is the state file; there is no tracked tool that validates it yet, and the agent lists such a tool as planned, not built.

## The regression gate

- **Dataset identity.** Use the newest frozen dataset version of each affected form, never a draft and never "the newest at that moment". Pin version, ground-truth hash and counts in the record. Case AP: a release copy of the ground truth lacked fields added later, so correct output was scored wrong. The snapshot runner stops in that case unless the user accepts the older ground truth.
- **Scoring.** The policy scorer decides. The endpoint returns list fields as lists of strings while ground truth holds text; the scorer splits both sides. Case AQ: several tickets looked wrong in UAT only because of list shape. The kit's own cell comparison is for production versus UAT differences and is not mixed into the same table.
- **Runs.** The full release set once on UAT. Every BU-reported case of the sprint three times, each repeat a separate run id with its own job ids. A resumed run reuses saved results, creates no new jobs and counts as zero repeats. Pass rule: every confirmed field correct 3 of 3; 2 of 3 is a finding.
- **Baseline.** The same documents are sent to production before the code deploy, with the same scoring. A baseline taken after the deploy is not a baseline: its run time must be before "code deployed".

## Findings: a BU ticket that is still wrong

In order, and never "re-run until green": scoring artifact? Repeat (stable-wrong, stable-correct, unstable). Parity: same image hash, config equal to git, trace of a failing job against the real UAT job. Production baseline of that document with at least 3 runs. Local reproduction only if approved. Then a written finding and options: accept and keep open, block the ticket or release, test a change in DEV first, delay.

Case C: a BU regression case scored zero fields because the form's policy skipped them. A pass on zero fields proves nothing, so the procedure checks the number of fields evaluated. Case AO: a closed ticket that had passed UAT later failed again in repeated runs; image, config and input matched, and the cause was not identified at the time of writing. The release agent's answer is a rule, not a cause: prove parity before assigning responsibility (release scenario R09).

## Post-deployment comparison (G6)

After the push and the verify, the same documents go to production with the label `post`. Per document and field, cells are compared on the pinned ground truth. UAT cells are classed stable-correct (3 of 3), stable-wrong (0 of 3) or unstable. Then:

- `d_AA`: the largest pairwise disagreement between the UAT repeats, per form.
- `d_PU`: the mean disagreement between production post and the UAT runs.
- PASS when all three hold: (1) `d_PU <= d_AA + max(1 percentage point, 2 cells)`; (2) no BU-confirmed field moves from stable-correct to wrong; (3) stable-correct to wrong flips do not exceed `ceil(d_AA x number of stable cells)`.
- A confirmed-field flip: send that document twice more to production before any rollback talk.

The agent text does not define the unit of `d`. Clause (3) multiplies it by a cell count, so we read `d` as a fraction of compared cells; the kit script was not read. ILLUSTRATIVE example, form A: 400 cells compared. UAT repeats disagree in at most 6 cells: `d_AA` = 1.5 percent. Production post disagrees with UAT in 9 cells on average: `d_PU` = 2.25 percent. The allowance is 1.5 + max(1.0, 0.5) = 2.5 percent, so (1) holds. With about 390 of the 400 cells counted as stable (when UAT repeats disagree in 6 cells, at most 9 cells can be unstable), (3) allows ceil(0.015 x 390) = 6 flips. "Stable cells" is not defined in the agent text either; here it means cells that do not change between repeats, whether right or wrong.

Honest limits, stated in the agent file and accepted by the user in a past release: the noise band comes only from the BU-case repeats; the rest of the set runs once on UAT. A production-versus-UAT difference on a document without repeats is written "cannot tell run-to-run variation from a change"; it is neither regression nor pass. Our own reading: because the band uses a maximum and the comparison a mean, the rule is lenient by construction. A decision whether to require repeats of a fixed subset is open.

## Verdict words: two documents

| Where | Words |
|---|---|
| The release agent, G6 (post-deployment verdict) | PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED |
| `release_scenarios.md` (verdicts in reports) | PASS, BLOCKED, FINDING (accepted), FINDING (open), ROLLED_BACK |

They overlap but are not the same. Say which document you follow in the report. In both, the report ends with one verdict and the approver's name, and a smoke test, a single document or a local run is never claimed as approval.

## Jira and the user's approvals

Status moves are the user's decisions, one step at a time, in the fixed sequence of the workflow (REQUIREMENT DONE, In Progress, Dev Test, Dev Done). What happens to Jira after production is a team rule: the agent asks. The user also approves the run plan and its cost, each production document send, the pull request and its merge type, the code deploy, the config push and any restore.

## Key takeaways

1. Eight gates; a gate is passed only when its exit rows are filled in the release record.
2. The user decides release or not and runs every production write; the assistant prepares and verifies.
3. Pin the newest frozen dataset, take the production baseline before the code deploy, and repeat every BU case 3 times as separate runs.
4. PASS needs the post-versus-UAT disagreement within the UAT noise band plus no confirmed field flipping to wrong; the noise band is known only from repeats.
5. Report counts and run ids; "not checked" and "not identified" are acceptable entries, adjectives are not.

---

Related: [[4. The Three Environments and the Promotion Path]] | [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]] | [[Appendix D: Release Gate Catalogue]] | [[Appendix E: Environment and Approval Rules]]

Navigation: Previous: [[4. The Three Environments and the Promotion Path]] | [[Home]] | Next: [[6. Pushing Config Safely: Backup, Dry-Run, Read-Back]]
