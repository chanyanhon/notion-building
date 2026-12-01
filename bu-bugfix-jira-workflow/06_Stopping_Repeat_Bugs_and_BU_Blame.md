# 6. Stopping Repeat Bugs and BU Blame

Navigation: Previous: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Home]] | Next: [[7. Architecture in Four Boxes]]

---

**Time:** 6 minutes.
**Say this:** "A fix is not finished when the BU document reads right. It is finished when that document is a permanent test, when the next change has to pass it, and when we can show BU, in plain facts, what we tested. Blame has no place in that: we write down what we proved and what we did not."

Facts on this page come from the agent file, the case tool and the dataset tool at the time of writing. The repository wins over this page if they differ.

## The goal

Once a BU-reported bug is fixed, it must stay fixed, and we must be able to prove what we tested. There are two audiences: the next engineer, who must not break an old ticket, and BU, who must get a factual answer instead of an argument.

## Eight mechanisms at a glance

| # | Mechanism | What it prevents | Where it lives |
|---|---|---|---|
| 1 | Dataset promotion | A fixed bug that nothing tests again | `case.py promote`, step `p6_dataset` |
| 2 | BU snapshots | An old test list that changes under a run | `case.py snapshot`, `case.py materialize` |
| 3 | Regression pack rerun | A new fix that breaks an old ticket | the matrix runner, `--bu-cases auto` |
| 4 | Gates against the worst baseline run | Noise read as improvement | Phase 2 of the agent file, step `p2_gates` |
| 5 | Parity before blame | Fixing or blaming without proof | Phase 0 and 2, scenario S25 |
| 6 | Expected-value provenance | A "confirmed" value nobody confirmed | `expected_value_status` in `case.json` |
| 7 | Ground-truth versions | A wrong main-set label copied into rules | `dataset_version.py`, step `p6_gt_update` |
| 8 | UAT promote check and freeze rule | A promotion that carries unlisted commits | `uat_promote_check.py`, step `p7_uat` |

```mermaid
flowchart LR
  A[Fix verified on DEV] --> B[Expected value confirmed]
  B --> C[promote: one case, confirmed fields only]
  C --> D[snapshot: frozen list with hashes]
  D --> E[Every later experiment reruns the pack]
  E --> F{Any promoted case worse?}
  F -- yes --> G[Gate fails: name the case]
  F -- no --> H[Pack pass recorded in the verdict]
```

## 1. Dataset promotion

Every BU bug that has a confirmed value becomes a permanent case in a separate set, `bu_reported_cases`, next to the frozen benchmark. The frozen benchmark is never edited. Only the fields BU confirmed are scored, so a one-document case with one confirmed field scores that field and nothing else.

The procedure, once per ticket after the fix is verified (step `p6_dataset`):

1. Settle the expected value and its status (mechanism 6 below).
2. Build a one-row ground-truth file in the case's `data/` folder with the form's two header rows: confirmed cells filled, every other cell empty. An expected blank is a valid confirmed value.
3. `case.py promote <ticket> --input <original> --ground-truth <csv> --fields <confirmed,fields> [--tuned-on]`. Use `--tuned-on` because the case drove a fix. Without `--fields` the whole row would count as confirmed.
4. Two tickets on one document are allowed: the image is stored once and the confirmed fields are merged per document. A field confirmed twice, a missing `--fields` or a whole-row owner is refused (Case O tells a related split).
5. Record a `dataset_feeding` decision and mark `p6_dataset` done. Only the small tracked records (the case reference and the snapshot) are committed; inputs and ground truth stay out of git.

A wrong-document-class ticket has no field ground truth. It goes into the single classification dataset through `case.py cls-promote` instead and reruns with the classification runner (scenario S11 in the repository).

### The scoring trap: a pass on zero fields

A promoted case can be silently useless. The form's evaluation policy may skip a column, so a confirmed field is never scored. In Case C the regression case scored zero fields on the base build and on the fix: a pass that proved nothing.

Two controls now exist. First, `case.py promote --fields` refuses a confirmed field that the form policy skips. Second, after the first promotion read `fields_evaluated` in the BU run's summary: it must equal the number of confirmed fields. If it does not, the case is not added: record it as blocked in the `dataset_feeding` decision, and ask before removing the column from the policy, because that also changes the frozen release's scores.

## 2. BU snapshots

`case.py snapshot <form>` freezes the current list of promoted cases as a manifest with references and hashes, no data. An unchanged case set reuses the newest snapshot and writes nothing. A run records the snapshot id and its hash as tags. A snapshot that a run used is never edited or deleted: a changed expected value is a new promotion in a new snapshot. `case.py materialize` rebuilds a runner input folder from a snapshot and verifies every hash first.

## 3. The regression pack rerun

The matrix runner reruns the newest snapshot after the frozen dataset (`--bu-cases auto`, the default). The pass is scored separately, on confirmed fields only, in its own output folder. Before the first run of a new ticket the plan states which earlier tickets this change can affect (same form or shared field), because the pack shows how they behave on the baseline. The verdict then reports the pack separately: no promoted case worse on its confirmed fields.

Limits to say out loud: a ticket that was not promoted is not in the pack; an empty pack or a skipped pass is reported as such, not as a pass. If the project id is not set, the pass is skipped with an informational line.

## 4. Gates against the worst baseline run

The agent file lists ten gates at the time of writing: target recall not lost; blank false positives not higher; accuracy and HIGH precision not lower; HIGH coverage drop at most 2 points; overall delta at least minus 0.2 points; escaped HIGH-wrong not higher; regressions within noise; p95 latency at most 25 percent worse; retries at most 5 percent; no failed documents. The eKYC project reads its own `gates` from its profile, so check the project before quoting a number. Comparing with the worst baseline repeat means normal run-to-run noise does not look like improvement. The method is on page 5 and in the package "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

A per-document list comes before any PASS: name every document whose target field got worse, even when the aggregate improved (Case AG). An accepted regression is a recorded decision and is written into the PR description and the BU message in factual wording, as out of scope.

## 5. Parity: reproduce before you fix

Before changing anything, reproduce the BU value on the deployed config using the stored original, not the copy attached to the ticket. If you cannot reproduce it, you cannot claim a fix. Case H shows why: the job id quoted by the reporter belonged to a document that did not show the field.

## 6. Say where the expected value came from

`expected_value_status` has four values in the code: `unknown`, `pending_bu`, `bu_confirmed`, `owner_confirmed`. Only the last two let a case join the pack.

| Status | Meaning | Joins the pack? |
|---|---|---|
| `unknown` | nobody stated the value | no |
| `pending_bu` | a value derived by an explicit owner rule, waiting for BU | no |
| `bu_confirmed` | BU stated the value in the ticket | yes |
| `owner_confirmed` | the workspace owner stated or confirmed it; BU confirmation not needed | yes, and every report says "owner-confirmed" |

Never fill a cell from system output on your own. If no one gave a value, derive it only by an explicit owner rule, record that rule as a decision, and say in every report that the value is derived.

## 7. Ground-truth versions (step `p6_gt_update`)

Use this only when a ticket shows that the main set's ground truth is wrong or stale on many documents. One document of one ticket stays in `bu_reported_cases` (Case R: owner truth recorded, frozen ground truth not edited).

- A version is its parent's ground truth plus ordered change records. It is built by `dataset_version.py` (`new`, `add-change`, `apply`, `verify`, `freeze`, `list`, `log`) and never edited by hand; a hook denies direct writes to those files.
- States: `draft` (changes allowed, probe use only) and `frozen` (hashes pinned). Freezing needs every confirmation to be `bu` or `owner_rule`: a pipeline probe alone cannot freeze. A draft is never gate evidence.
- `new`, `add-change`, `apply` and `freeze` each ask the user. Reports carry counts and value classes only.
- A mistake in a frozen version is fixed by a child version.
- Never compare two arms across versions. Pin the version in the plan (`case.py plan --dataset-version`); a newer frozen version prints a warning (the plan is still saved), and `case.py validate` fails until the user's choice is recorded, also when the newer version appears after the plan was written. Case AP is the cost of choosing a dataset by name or memory.
- The step is `n_a` with a reason unless the ground truth is the problem. Governance in depth: "Trustworthy Evaluation: Ground Truth Governance and A/B Gates".

## 8. UAT promote check and the freeze rule

UAT is the last, batched step (Phase 7). Before anything is pushed, the agent asks whether to promote develop to uat now and runs the read-only check `uat_promote_check.py --repo <service> --tickets <list>`. It fetches origin, counts commits only on uat, lists what would be carried and prints a verdict (exit code 0 for SAFE and REVIEW, 1 otherwise):

| Verdict | Meaning | What the agent does |
|---|---|---|
| `SAFE` | uat is an ancestor of develop; every commit belongs to the listed tickets | proposes the PR with **Rebase and fast-forward** |
| `REVIEW` | still fast-forwardable, but commits of other tickets would go too | lists them; the user accepts or waits |
| `BLOCKED` | uat has commits that develop lacks | no fast-forward offer; review the diff with the owner |
| `NOTHING` | uat already contains develop | go to the DynamoDB step |

Freeze rule: while a promotion PR or a back-merge PR waits for approval, no other PR may complete into develop or uat, or the fast-forward breaks. After completion, both branch heads must show the same hash. The release side is told in "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises".

## The BU blame protocol

BU says "still wrong". The protocol keeps the answer factual.

| Step | Action | Wording rule |
|---|---|---|
| 1 | Check the stored original against the BU copy (hash, size, dimensions) | "The stored document shows..." |
| 2 | Reproduce on the deployed build with the original, repeated | state repeat counts, not opinions |
| 3 | Compare with the earlier pass: build, config backups, input hash | list what is identical |
| 4 | If all controlled inputs match, repeat on UAT and on a pinned local run and ask the platform side (scenario S25) | "not identified" is allowed |
| 5 | If anything differs, it is drift: say which item differs | no guessing about intent |
| 6 | Post the result; for a retest, the audit table (Phase 9) shows value, confidence and validator value for the reported fields only | no timings, no other fields |

What it never says: "flaky", "user error", "BU edited it" without a hash difference. Cases: H (wrong job id), E (not reproducible, nothing shipped), AO (failed again, cause not identified). The Phase 9 audit comment is the one approved place where real values appear, only in that Jira comment, never in git or notes. The trace side is covered in "Observability and Incident Triage: From a Job ID to a Root Cause in Minutes"; the wording of contract changes in "Contract Changes and Stakeholder Communication: Right Value, Right Shape, Right Message".

## What this does not do

It does not prove recall from one document. It cannot find a bug no one reported. A pack that grows without review gets slower; at the time of writing no pruning rule exists in the code.

## Key takeaways

1. Promote every confirmed BU case, with only the confirmed fields, and check that those fields are actually scored (Case C).
2. Snapshots are immutable; every later experiment reruns the newest one and reports it separately.
3. Record where the expected value came from: BU, owner, or derived; only the first two join the pack.
4. A ground-truth change is a new version with a recorded confirmation, never a silent edit (Cases AP, R).
5. Blame is replaced by a protocol: stored original, repeats, parity, and "not identified" when that is the truth (Cases H, E, AO).

---

Related: [[2. Core Idea: One Ticket, One Folder]] | [[3. The Ticket Lifecycle]] | [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Appendix E: Decision and Approval Rules]] | [[Appendix B: Glossary and FAQ]]

Navigation: Previous: [[5. Planning and Experiments: Levers, Gates and Staged Repeats]] | [[Home]] | Next: [[7. Architecture in Four Boxes]]
