# Appendix D: Release Gate Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Environment and Approval Rules]]

> AI reader note: this is the single list of the production release gates G0 to G7, with for each gate its purpose, its exit evidence, who approves, what blocks it and which form holds the evidence; the threshold formulas of the regression and post-deployment checks; and the verdict words of the two documents that use them. Everything about the gates comes from the release agent (`.github/agents/uat-to-prod-deploy.agent.md`), the documents of the release folder templates and `docs/guide/releases-and-deployments.md`, read on 2026-11-27. These are repository rules; where this page gives a reading or an opinion it says "our reading" or "guidance". The release kit scripts behind the steps were NOT read as code (section 8 says exactly what was read). Do not claim that a gate "passed" for a real release unless the release record has its exit rows filled. Never add document values, job ids, ticket ids, pull request numbers, table names, account ids or host names.

---

## 1. Three kinds of statement

| Kind | Meaning | Marked as |
|---|---|---|
| Repository rule | Written in the release agent, a template of the release folder or the release guide | "the release agent says", `[RULE]` |
| Series guidance | Our advice, which a team may change | "guidance", `[GUIDANCE]` |
| Demo choice | Made only for the synthetic demo | "SIMULATION" or "demo choice" |

## 2. The gates at a glance

| Gate | Purpose | Who approves or decides | Main blocker | Form that holds the evidence |
|---|---|---|---|---|
| G0 Intake and git state | Name the release, open the record, confirm health checks | The user answers the four-line start reply | Health checks fail, or the workspace is not clean and the user has not decided | Release record |
| G1 Scope and readiness | Know which commits and which config go to production | The user: unlisted commits, merge type, config scope per item | A commit of no listed ticket; a production-only commit that conflicts; develop-only work that would be promoted | Scope and ticket matrix, release record |
| G2 UAT regression gate | Pin the data, run the evidence, take the baseline | The user approves the run plan and its cost | A newer frozen dataset than the pin; fewer than 3 runs; a repeat that would reuse saved results | Run inventory, BU gate sheet, component cross-check |
| G3 Findings | Explain every BU field that is not 3 of 3 | The user chooses option A, B, C or D | The scorer not ruled out; production better than UAT on a confirmed field | Finding (one per field), decision log |
| G4 Reports and go/no-go | Show the evidence; the user releases or not | The user marks the report FINAL and records go or no-go | A report with adjectives, banned words or numbers without a run id | Pre-deployment report, decision log, approval log |
| G5 Deployment | Code live, config pushed, read back | The user: pull request and merge type, code deploy, config push | The backup is not pinned, or the config commit differs from the pinned one | Checklist, dry-run summary, push log, verify output |
| G6 Post-deployment | Production behaves like UAT, or roll back | The user records the verdict | VERIFY FAILED, a confirmed-field regression, a new error pattern, failed jobs | Post-deployment report, rollback record |
| G7 Closeout | Back-merge, record lessons, re-check health | The user performs the back-merges | Health checks fail again; worktrees or files not cleaned | Lessons entry, closeout |

Rule `[RULE]`: a gate is passed only when its exit rows are filled in the release record. The release record is the state file; a machine check of it is a planned improvement, not built.

## 3. Gate by gate

### G0: Intake and git state

| Item | Content |
|---|---|
| Purpose | Fix the release id and baseline of the repositories; confirm the tools and tests are healthy before the release starts |
| Evidence required | A release folder and release record opened with refs and tool version; health checks recorded (the three test suites, the config-copy check, the workspace-map check and the docs check); the scorer commit for list fields confirmed present |
| Who approves | The user, by answering the four-line start reply: scope (tickets, forms), gates to run, decisions needed, approvals needed |
| What blocks | A dirty workspace repository the user has not accepted; a failing health check reported but not understood |
| Rules `[RULE]` | Never commit on the service repository's develop, main or uat; any change to the service repository goes to a feature branch and a pull request to develop, with approval |

### G1: Scope and readiness (read-only)

| Item | Content |
|---|---|
| Purpose | Establish exactly what would reach production |
| Evidence required | The preflight output: commits `origin/main..origin/uat`, production-only commits, a test merge, develop-only commits (must not be promoted; named), infrastructure files changed (expected none), config files changed. Every commit mapped to a ticket. Per ticket: case validated, UAT job, Jira status. Affected forms and which have a dataset. The config push scope decided per item, with the release files compared against the backup of live production |
| Who approves | The user: any commit of an unlisted ticket, the merge type, whether out-of-scope config items (other countries) are pushed |
| What blocks | A commit that belongs to no listed ticket; production-only commits (they force "Merge, no fast-forward", never a squash); develop-only work that would be promoted; a form of another country without its owner's approval |
| Rule `[RULE]` | Rebase and fast-forward only when `uat` contains all of `main`; the push scripts push all profiles and all feature configs of the chosen ref, so scope is decided, not assumed |

### G2: UAT regression gate

| Item | Content |
|---|---|
| Purpose | Show that the newest frozen data still passes on UAT, that every BU-reported case passes 3 of 3, and that a production baseline exists before the deploy |
| Evidence required | Dataset pins (version, ground-truth hash, documents with ground truth, n of N); the run inventory with distinct job ids per repeat and reused results equal to 0; the full release set run once on UAT; every promoted BU case run 3 times (separate run ids); the production baseline run before "code deployed"; the component cross-check rows or "not checked" |
| Who approves | The user approves the run plan: documents, forms, repeats, cost counted as jobs; each production send needs its own approved label and document set |
| What blocks | A newer frozen dataset than the one pinned; a draft used as evidence; a result resting on fewer than 3 runs; a repeat made with `--resume`; a baseline taken after the code deploy |
| Rules `[RULE]` | The policy-based scorer is authoritative for the gate; the kit's own cell comparison is for production-versus-UAT cell differences and is labelled so; counts from the two are not mixed in one table. One canary document per form before any full production send |

Component cross-check rows `[RULE]` (the template lists these; unchecked rows say "not checked"): code deployed in UAT against `origin/uat`; infrastructure files against production; profile table and feature-config table of UAT against git; models of the last good UAT job; segmenter settings; the image hash against the case's original; the scorer commit; the dataset version.

### G3: Findings

| Item | Content |
|---|---|
| Purpose | Turn a BU field that is not 3 of 3 into a decision, not into a re-run until green |
| Evidence required | In order: scoring artifact ruled in or out (list shape, ground-truth version, scope or key mismatch, expected blank against predicted value, skipped columns of the policy), the repeat classification (stable-wrong, stable-correct, unstable), parity (image hash, config equals git, trace of a failing job against the real UAT job, commits since that touch the form), a production baseline of that document with at least 3 runs, a local reproduction only if approved. Then a written finding: proven, not proven, ruled out, impact against production |
| Who approves | The user chooses: A accept and keep the ticket open, B block the ticket or release (a fix already in `uat` needs a revert pull request and a new UAT cycle), C test a change in DEV first (a separate bug-fix session), D delay |
| What blocks | The scorer not ruled out; production better than UAT on a confirmed field (a regression: recommend block) |
| Rule `[RULE]` | A Jira comment or status change about a finding needs approval |

### G4: Reports and go/no-go

| Item | Content |
|---|---|
| Purpose | Present the evidence so that the user can decide |
| Evidence required | The pre-deployment report: separate tables for UAT and for production, every number traceable to a run id, no banned words. Optional: production baseline against UAT. A review of the report by a second model, stored as the review file |
| Who approves | The user marks the report DRAFT as FINAL and records `go` or `no-go` in the decision log |
| What blocks | An adjective in place of a count; "proven", "verified" or "no regression" without proof; a hypothesis not labelled as one |
| Rule `[RULE]` | A pre-deployment report is not a production approval; it ends with one verdict and the approver's name |

### G5: Deployment

| Item | Content |
|---|---|
| Purpose | Put code and config into production in the right order and prove it |
| Evidence required | A freeze from the first pull request until verification; the pull request `uat` to `main` merged with the merge type of G1, checked that `origin/main` contains `origin/uat`; the code deploy time and who; the production backup pinned once and hashed; the dry run reviewed and the config commit pinned; the push run by the user; VERIFY PASSED for the pinned commit |
| Who approves | The user: the pull request and its merge, the code deploy (in the deploy tool), the config push (typed confirmation) |
| What blocks | A second backup replacing the pinned one without the user's decision; a config commit different from the pinned one; a push from a ticket worktree or a feature branch; code not yet live |
| Rules `[RULE]` | Code first, then config. The agent never runs the push or restore scripts; a hook denies them. Before go-live, if time allows, test both deploy orders and the rollback path locally; otherwise record "not tested" |

### G6: Post-deployment verification and rollback

| Item | Content |
|---|---|
| Purpose | Decide whether production behaves like UAT |
| Evidence required | The same documents run with label `post`; the cell comparison on the pinned ground truth; `d_AA`, `d_PU`, the three clauses (section 4); monitoring of errors for 30 minutes against the hour before (production monitoring is assigned to DevOps, or recorded "not done: reason, owner"); the verdict; a rollback record if a rollback was considered |
| Who approves | The user records the verdict and decides on rollback |
| What blocks | Rollback triggers (any one): VERIFY FAILED, a regression on a confirmed field against the baseline, a new error pattern, failed jobs |
| Rule `[RULE]` | A confirmed-field flip: send that document twice more to production before any rollback discussion |

### G7: Closeout

| Item | Content |
|---|---|
| Purpose | Keep what was learned and leave the repositories consistent |
| Evidence required | Back-merge pull requests (`main` into `uat` and `develop`) requested; lessons recorded; health checks run again; the workspace repository clean |
| Who approves | The user performs the back-merges |
| What blocks | Health checks failing again; a worktree created by the agent removed without asking |
| Rule `[RULE]` | Only worktrees the agent created are removed, after asking. A cold replay of a finished release as acceptance test of the agent is recommended in the agent file, and was not done for this series |

## 4. Threshold formulas

All from the release agent's G6 `[RULE]`; the arithmetic is ILLUSTRATIVE unless it says otherwise.

| Quantity | Definition in the agent text | Our reading `[GUIDANCE]` |
|---|---|---|
| `d_AA` | The largest pairwise disagreement between the UAT repeats, per form | A fraction of compared cells; the unit is not defined in the text |
| `d_PU` | The mean disagreement between production post and the UAT runs | Same unit |
| Stable-correct, stable-wrong, unstable | UAT cells across 3 repeats: 3 of 3, 0 of 3, in between | "Stable cells" in clause 3 is not defined; we read it as cells that do not change between repeats, right or wrong |

PASS needs all three clauses:

| Clause | Formula | Plain words |
|---|---|---|
| 1 | `d_PU <= d_AA + max(1 percentage point, 2 cells)` | Production post may differ from UAT by no more than the UAT noise plus a floor of 1 point or 2 cells |
| 2 | No BU-confirmed field moves from stable-correct to wrong | A confirmed field is not allowed to flip, whatever the aggregate says |
| 3 | Stable-correct to wrong flips `<= ceil(d_AA x number of stable cells)` | Flips are limited to what the noise would produce |

ILLUSTRATIVE worked example (the same one as page 5): 400 cells compared; UAT repeats disagree in at most 6 cells so `d_AA` = 1.5 percent; production post disagrees with UAT in 9 cells on average so `d_PU` = 2.25 percent. Clause 1: allowance 1.5 + max(1.0, 0.5) = 2.5 percent, so it holds. Clause 3 with about 390 stable cells allows ceil(0.015 x 390) = 6 flips.

Other numeric rules `[RULE]` that decide a gate:

| Rule | Where |
|---|---|
| Every BU-confirmed field correct 3 of 3; 2 of 3 or fewer is a finding | G2 |
| A pass on zero fields proves nothing; the number of fields evaluated must equal the number of confirmed fields | Bug-fix procedure; Case C |
| At least 3 production runs of a document before "same as production" | G3 |
| Monitoring window: 30 minutes against the hour before | G6 |
| A pull request description is cut to 4000 characters | G5 |
| The production send token lasts 15 minutes; the script refreshes it | G2 |

Honest limits `[RULE]`, accepted by the user in a past release: the noise band comes only from the BU-case repeats; a difference on a document without repeats is written "cannot tell run-to-run variation from a change". Our reading `[GUIDANCE]`: because `d_AA` is a maximum and `d_PU` a mean, clause 1 is lenient by construction, and a noisy band lets more flips through. The demo shows this (scenario `lenient_noise`, SIMULATION). Whether to require repeats of a fixed subset is open.

## 5. Verdict vocabularies

| Where | Words | Used for |
|---|---|---|
| Release agent, G6 | PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED | The post-deployment verdict, recorded in the post-deployment report and decided by the user |
| Release scenario guide (`release_scenarios.md`), "verdict words used in reports" | PASS, BLOCKED, FINDING (accepted), FINDING (open), ROLLED_BACK | The verdict that ends a pre-deployment report; the scenario table also uses WRONG for a BU gate sheet |
| BU gate sheet cells | OK, WRONG, EXPECTED-BLANK-OK | One cell per ticket run; an expected blank is a confirmed value |
| Promotion check | BLOCKED, NOTHING, REVIEW, SAFE | develop to uat only; exit 0 for SAFE and REVIEW, 1 for BLOCKED and NOTHING |
| Verify step | VERIFY PASSED, VERIFY FAILED | The config read-back at G5, per the kit's header text |
| Release record status | DRAFT, IN_PROGRESS, DEPLOYED, VERIFIED, ROLLED_BACK, CLOSED | The state of the release |
| Finding status | open, accepted, blocked, fixed | One finding |

The two release vocabularies overlap (PASS) but are not the same: BLOCKED belongs to the scenario guide and the promotion check, and means different things in each; ROLLBACK RECOMMENDED and ROLLED_BACK are different facts. Say which document you follow. We do not map one set to the other.

## 6. Scenarios and which gates they use

From the release scenario guide `[RULE]` (R01 to R10); the guide lists the templates for each.

| Scenario | Gates in practice |
|---|---|
| R01 Normal release | All, G0 to G7 |
| R02 Hotfix, single ticket | A shorter scope; skipping the broad cross-check only if the user records it in the decision log; the BU gate stays 3 of 3 |
| R03 Blocked: a BU ticket still wrong in UAT | G2 to G4 with a finding; the verdict BLOCKED for the ticket or the release |
| R04 Regression gate failed | G2 and G4; accepted regression needs a written owner decision; the threshold is variance-based |
| R05 Config-only release | No code row; backup pinned, dry run, read-back diff; no pull request `uat` to `main` unless config JSON is in the repository diff |
| R06 Code-only release | The config row says "none"; still verify with real jobs |
| R07 Other country touched | The owner of the other country is asked before the pull request; BLOCKED promotion verdicts apply |
| R08 Rollback | G6 and the rollback record: restore the pinned backup, read back, re-verify, record who approved |
| R09 Post-release failure with identical config | Parity proof against the pinned backup before anyone assigns responsibility (Case AO) |
| R10 Dry run or rehearsal | Tools `01` to `03` only; the release record is marked DRAFT; no approval-log entries for a push |

## 7. Stop-and-ask conditions

The release agent stops and asks when `[RULE]`: a commit belongs to no listed ticket; a production-only commit conflicts; develop-only work would be promoted; a newer frozen dataset exists than the pinned one; a form has no dataset or belongs to another country; a result rests on fewer than 3 runs; a repeat would reuse saved results; a BU field is wrong in UAT and the scorer is not ruled out; production behaves better than UAT on a confirmed field; the backup is not pinned or the config commit differs from the pinned one; any write to production, Jira, a shared branch or the database; the user is unavailable for a decision (the safer default is taken, marked `default`, and listed as an open item).

## 8. What was and was not read

| Part | Status |
|---|---|
| The release agent file | Read in full on 2026-11-27 |
| The release guide and the forms and scenario guide in the deployments templates folder (including the description of the kit) | Read |
| The hook script that asks before or denies actions | Read |
| The kit's shell scripts and Python helpers (preflight, backup, dry run, push, verify, rollback, production test, comparison) | NOT read as code. Their names, typed confirmation words and behaviour are the release agent's and the kit description's text. A keyword search of the restore helper found one put call and no delete call; this is a lead for the leftover hypothesis of [[7. Rollback and Its Honest Limits]], not a verification |
| The kit script that computes `d_AA` and `d_PU` | NOT read; the unit of `d` and "stable cells" are readings |
| A real release folder | Not opened for evidence; no numbers from a real release are quoted here |
| Whether the production login is read-only at the cloud level | Not verifiable from the repository |

Discrepancies found in the sources (do not repeat the stale sentence): the release agent says the trace and snapshot scripts support only DEV and UAT, and the scripts accept `prod`; its list of planned improvements still lists a production section of the project profile file, which exists now; rollback automation, a tracked release tool with a state file and a report check are planned, not built.

---

Related: [[5. The Release Workflow: Gates from Scope to Close]] | [[Appendix A: Templates]] | [[Appendix E: Environment and Approval Rules]] | [[9. Live Demo: The Release Gate Demo Repo]]

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Environment and Approval Rules]]
