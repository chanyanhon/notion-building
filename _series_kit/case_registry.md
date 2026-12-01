# Case registry (anonymised case letters)

One letter, one story, in every package. Add a case here before using its letter anywhere. No ticket ids, job ids, hostnames or values in this file.

Package codes: CE = confidence-and-review-economics; EX = extraction-pipeline-patterns; CG = config-release-governance; OB = observability-incident-triage; AH = ai-agent-harness-governance; MC = model-cost-latency-playbook; FO = form-country-onboarding; CC = contract-change-stakeholder-comms; BU = bu-bugfix-jira-workflow; OT = ocr-eval-trust-framework. repo-architecture-artifact-management (RA) uses no case letters (RA tells numbered incidents 1 to 8 instead). Pages: numbers are page numbers, `Home` is the home page, `A7` is Appendix G. Page lists come from `Case X` mentions and index tables; they are approximate for mentions in other prose.

| Letter | One-line story | Lever / bucket | Packages and pages where used |
|---|---|---|---|
| A | A wrong ground-truth label was copied into a pin rule and produced the very LOW it measured | Postprocess (remove the pin); dataset label | CE 1, 2, 3, A7; EX 6, 8, A7; OB 6, 8, A7; OT 1, 2, 4, 8, 10 |
|  B | A fix passed the reported document but made other release documents worse; a model switch fixed one document and failed the gate; shipped nothing | Model (rejected); full-set gate | CE 10; EX 1, 2, 7, 8, 9, 10, A7; CG 1, 8, 10; AH 7, 8, A7; MC 2, 5, A7; BU 1; OT 1, 6, 8, 10 |
|  C | A regression case scored zero fields because the policy skipped them; a pass on zero fields proves nothing | Evaluator policy; promotion check | CE (index only); EX 8; CG 5, 8, A7; AH 2, 4, 6, 7, 8, A7; FO 4, 10, A1, A2, A7; BU 6, 8, 10; OT 1, 3, 6, 8, 10 |
| D | Handwriting limit; single-field changes could not beat the human baseline; stopped by decision | Stop by decision | EX 1, 7, 8; OB 6, 8, A7; BU 8 |
| E | Not reproducible on the current build; nothing shipped; documented negative result | None (negative result) | EX 8, 10; OB 4, 6, 8, A7; CE 7 (told with the same facts; see Conflicts); BU 4, 6, 8, 10 |
|  F | Value right, consumer needs a list; shaped at the API boundary behind a config key (contract track) | Shape at the API boundary (config) | CE 7, A7; EX 8, 10, A7; OB 6, 8; AH 1, 8; CC Home, 1, 3, 6, 8, 9, 10, A6, A7; BU 8 |
| G | A crop band missed the table on one layout variant; config-only fix | Crop (config) | EX 4, 8, 9, A7; OB 6, 8; BU 8 |
| H | Wrong job id from the reporter; the stored original did not show the field; not reproduced; retest requested | Free check (no change) | EX 8, 10, A7; OB 1, 6, 8, 9, 10, A7; BU 1, 4, 6, 8, 10 |
| I | Intermittent validator-only suffix that local runs could not show; fixed through shared prompt rows and checked on real jobs | Shared prompt rows; real-job check | CE 7, A7; EX 7, 8; OT 6, 8 |
| J | Hand-drawn ring mark read as null; whole-page prompt edits were ineffective or contagious; a second-lane crop fixed it | Second-lane crop | CE 7, 8, A7; EX 5, 8, 9, A7; BU 8 |
| K | The validator did not run the bundle's rules like the primary lane; format-induced LOW | Code (run rules in the validator) | EX 6, 8, A7 |
| L | Era year misread; a newer model made it vanish; the prepared fix shipped nothing | Hint plus rule parameter (not shipped) | EX 6, 8, 10, A7 |
|  M | Field never null: tick box with a consumer default; new generic rule | New generic rule (code plus config) | EX 6, 8, A7; CC 1, A4 |
| N | One ticket with two bugs; split by owner | Ticket split | EX 8; BU 8 |
| O | Ground-truth columns added through a ledger | Dataset governance | EX 8; BU 6, 8; OT 4, 8 |
|  P | No OCR defect; the form has no such field | Contract change request | EX 8; CC 8, 10, A7; BU 8 |
|  Q | A model or settings change on another service was read once per warm container; the arm never ran the new model | Check the effective value in the runtime log | EX 8; CG 3, 8, A7; OB 1, 6, 8, 9, A7; MC 1, 3, 5, 7, 8, 9, 10, A1, A2, A4, A7; FO 7, 8, 9, A1, A2, A4, A6, A7; OT 7, 8 |
| R | Frozen ground truth and reviewed truth disagree on one document; owner truth recorded, ground truth not edited | Record a decision | CE 6, 7, 8, A7; EX 8; BU 6, 8; OT 4, 8 |
| S | Width-only difference already equal after normalisation; the real LOW cause was recognition; no change shipped | Diagnosis (no rule) | CE 1, 6, 8, 9, A7; EX 8; OT 5, 7, 8 |
|  T | Model change for dates created a list-separator format regression and a zero-day wording problem | Per-field `char_map`; hint wording judged on repeats | EX 6, 8; MC 3, 8, A4, A5, A7 |
| U | Handwritten digit boxes; hint rewrite on a whole-page prompt; net loss accepted by the owner | Hint (Lane A) | EX 8, 9, 10 |
| V | Lane B invented a name from leftover ink of an erased name; crop covered form art | Crop scope and hint | EX 4, 8; BU 8 |
|  W | Validator model upgrade lowered the LOW rate with gates passed | Model at the validator, staged repeats | CE Home, 1, 2, 4, 5, 6, 7, 8, 9, A7; EX 8; MC 2, 5, 8, 9, 10; BU 8; OT 8 |
|  X | Full-width versus half-width characters fixed by deterministic rule, not by wording | `char_map` / postprocess | CE 8, 9, A7; EX 6, 8; OB 6, 8; FO 2, 6, A1, A7; CC 8; OT 8 |
|  Y | Validator returned null for all fields: reasoning output truncated, silent error | Explicit reasoning effort; count missing output | CE 3, 6, 8, 9, A7; EX 8; OB 5, 6, 8, 9, A7; MC 4, 7, 9, A4, A7 |
|  Z | A region boundary tuned on one layout failed on another | Crop (band edge) | CE 6, 8, 9; EX 4, 8, A7; FO 1, 2, 6, 8, 9, A6, A7 |
| AA | Crossed-out date: whole-page rule failed; overfit wording replaced by generic rules | Hint (rejected), then generic wording | EX 1, 5, 8, A7 |
| AB | A/A control: rewording an unrelated row moved HIGH-wrong | A/A control | EX 1, 5, 8, A7; BU 5; OT 1, 6, 7, 8 |
| AC | Cursive digit fixed by a higher-DPI crop | Second-lane crop | EX 1, 4, 8, 10, A7 |
| AD | Crop top edge moved slightly and fixed the target | Crop coordinate | EX 4, 8, 10, A7 |
| AE | A crop ran, Lane B was null, and the merge kept the wrong Lane A value | Merge code change | EX 1, 3, 8, 9, 10, A7; OB 6, 8, A7; BU 4 |
| AF | A hint step conflicted with the field description: a kana name was converted instead of kept | Hint (config) | EX 5, 8, 10, A7 |
|  AG | The aggregate gain hid one printed-layout regression; accepted in writing | Per-document list | EX 2, 8, 10, A7; MC 5, A1, A5, A7; BU 5, 6, 8; OT 1, 7, 8, 10 |
| AH | A fixed-ratio crop failed on a different page shape | Narrow the crop scope | EX 4, 8, A7 |
|  AI | "Leave the other layout empty" had no effect; the layout could be computed from another field | `conditional_null` | EX 6, 8, A7; FO 1, 2, 6, 9, A4, A6, A7 |
|  AJ | New form pushed with the profile script only; first job failed on a missing feature config | Push both tables; real-job test | CG 1, 3, 6, 7, 8, 9, 10, A7; FO 1, 3, 9, 10, A2, A4, A6, A7 |
| AK | Feature branch pushed to shared DEV before its code; a flag changed live behaviour | Push only from a clean checkout of the merged branch; backup and diff | CG 1, 2, 3, 6, 7, 8, 9, 10, A7; BU 3 |
| AL | Decimal numbers crashed a rule only on the real database path | Test the real path | CG 1, 8, 9, 10 |
| AM | A UAT service pointed at the DEV broker and lacked a secret id (copied values) | Deployment-file audit plus runtime evidence | CG 4, 8, A7 |
| AN | A full test suite run with an exported cloud profile hit the real service | Run suites with the profile unset | CG 6, 8, 10, A7; OB 8, 10, A7; AH 2, 6, 7, 8, A7; BU 5 |
|  AO | A closed ticket failed again with identical image, config and input; cause not identified | Parity proof; write "not identified" | CG 5, 7, 8, A7; OB 2, 6, 8, A7; CC 6, 8, 9, A6, A7; BU 1, 4, 6, 8 |
| AP | The release copy of the ground truth lacked later fields; correct output scored wrong | Pin the newest frozen version with its hash | CG 5, 8, 10, A7; BU 6, 8; OT 1, 2, 8, 10 |
|  AQ | List fields returned as lists but scored as text | Rule out a scoring artifact first | CG 5, 8, 10, A7; CC 1, 4, 5, 8, 9, 10, A6, A7; OT 5, 7, 8 |
| AR | Rebase failed falsely on tracked files with a literal `*` in the name | Merge, do not retry | CG 4, 8, A7 |
| AS | API and worker on different builds; the schema showed a field, the data held null | Record both builds before blaming code or config | CG 1, 8, A7; OB 2, 8, 9 |
|  AT | Notes disagreed with the code, and the code was right | Verify notes against current code | CG 8, 10, A7; AH 1, 7, 8, A7; CC 8, A7 |
|  AU | The evaluation harness rendered images larger than production | Harness input parity | OB 5, 6, 7, 8, 9, A7; MC 5, 7, A7; FO 5, A7; BU 4, 5; OT 1, 2, 7, 8 |
| AV | A latency timer without its import caused HTTP 500 at submit | Code (untested timer) | OB 3, 8, 10, A7 |
| AW | An edited screenshot misled analysis; the stored original decided | Evidence: stored original | OB 8, 10, A7; BU Home, 1, 4 |
| AX | An expired job record; rerun on UAT with a new job id | Evidence: rerun | OB 8, 9, 10, A7; BU 1, 4 |
|  AY | A model outside the reasoning-prefix list ran at default effort | Config (model list) | OB 7, 8, A7; MC Home, 1, 4, 5, 8, 9, 10, A1, A4, A5, A7 |
| BA | Two replays of one ticket by two model classes with the same markdown; both skipped routine steps | Checklist, validator, hooks, commit-time check | AH 1, 3, 6, 7, 8, A7; BU 1, 8, 10 |
| BB | Experiment runs recorded with no written plan | Validator rule on runs without a plan | AH 1, 4, 8, 9, A7 |
| BC | A commit landed on the shared branch and was moved afterwards | Hook ask on protected branches; worktree per ticket | AH 1, 8, 9, A7; BU 3, 7, 8 |
| BD | A login expired, the trace never ran, no reason recorded | Skipped step needs a reason | AH Home, 1, 8, 9; BU 4 |
| BE | A multi-line commit message through the terminal was garbled into the git object | File-then-run rule (procedural) | AH 7, 8, A7 |
| BF | Checklist text pointed to a retired file; repeat count disagreed with the agent file; a built rule listed as not built | Compare text with code by hand | AH 1, 3, 4, 6, 7, 8, 9, A7; BU 5 |
| BG | A real gateway key was committed in a test config | Environment variables, example file, rotation | AH 5, 7, 8, 9, A7 |
| BH | A text matcher misses other spellings and non-shell tools; a false ask on edits that mention a command | Keep rules in agent text; pin classes in tests | AH 5, 6, 7, 8, 9, A7; BU 8, 10 |
| BI | The "newest dataset" was chosen by name, date or memory; a swapped pin format blinded the check | Lineage chain, pin in the plan, validator rule | AH 4, 7, 8, 9, A7; BU 5; OT 1, 3, 4, 8 |
| BJ | A cloud-sync client wrote older files over newer ones | Workspace moved out of the synced folder; commit by explicit path | AH 7, 8, A7; BU 7, 8 |
| BK | A release report with adjectives and unproven causes | Counts, run ids, dates; banned words without proof | AH 7, 8, A7 |
| BL | Scratch scripts and value notes left in the evidence folder | Layout rule; scratch in a temporary folder | AH 8, A7; BU 1, 2 |
|  BM | A comment built from a stored record showed the wrong response shape | Read through the API for shape-changing tickets | AH 8, A7; CC 5, A7 |
| BN | A trace tool wrote one fixed file name per ticket; the second job replaced the first | Label each output; copy before rerunning | AH 7, 8, A7; BU 4 |
| BO | Config from a feature branch entered the mirror before the merge and added silent failures | Sync after merge; rerun all suites | AH 7, 8, A7; BU 7, 8 |
| BP | A sweep for ticket identifiers missed a lower-case form | Case-insensitive sweep over everything | AH 7, 8, A7 |
| BQ | A private note still held a credential value that the lessons file says it does not record | Triage notes into reviewed docs and purge the source (manual) | AH 7, 8, A7 |
| CI | A bbox model whose name routes to the reasoning family makes box drawing skip silently (warning only), so review images vanish; a prefix update can switch off an unrelated role | Config (routing); re-check every role after a routing change | MC 3, 4, 8, A4, A5, A7 |
| CN | Validator screening showed 17 to 303 self-inconsistent cells per about 2662 and many retries and slow documents; one repeat cannot rank candidates | Method: at least 3 repeats, per-cell majority, retries and latency in the score | MC 1, 2, 5, 6, 7, 8, 10, A1, A4, A5, A7 |
| CO | A cheap model filled blank checkboxes with defaults, each creating a false LOW | Model (rejected); score blank fields on their own | MC 1, 2, 5, 8, 9, 10, A1, A5, A7 |
| CP | A newer reasoning-family class at default effort lost 1.69 points against the worst baseline repeat and failed the gates; effort not settable on that service | Model/effort (rejected); test effort explicitly | MC 4, 8, A1, A5, A7 |
| CQ | A proxy payload guard made primary extraction fail silently; the second lane covered and the arm looked like a model failure | Harness/infra; minimum primary-field-count check | MC 1, 4, 5, 8, 9, 10, A1, A2, A4, A5, A7 |
| CR | Offline pairing predicted the real full arm's LOW rate (3.7 vs 3.45 percent) | Method: offline pairing before a full arm | MC 8, 9, 10, A5 |
| CS | Harness concurrency 6 hung a focused-crop profile; cap of 3 | Execution contract: concurrency as a safety cap | MC 7, 8, 9, A1, A5, A7; OT 7, 8 |
| CT | A malformed model id made client creation fail in an exception handler; the classifier returned the fallback class in about 0.3 s with no error | Config test for model ids | MC 3, 8, 10, A4, A7 |
| CV | A third read on disagreeing cells lowered LOW but raised escaped HIGH-wrong by about 9 to 18 cells; not adopted | Gate on escaped HIGH-wrong | MC 5, 6, 8, A1, A5, A7 |
| CW | Effort medium was no better than low and about 24 percent slower | Effort chosen by measured accuracy at low | MC 6, 8, A5, A7 |
| CY | An owner accepted p95 +32 percent because target cells were fixed in every repeat | Recorded decision | MC 7, 8, A5, A7 |
| DA | After many iterations the last mismatches of one form were not all the model's: misreads, suspected ground-truth issues, a systematic misread, schema limits | Ground-truth review / data owner | FO 1, 2, 4, 6, 8, 10 |
| DB | The ground truth carried a constant document-type value on every row; pinned in postprocessing, not prompted | Postprocess (pin) | FO 2, 4, 6, 8, 9, 10 |
| DC | A resolution value in the profile gave 0.0 points because the active path never read it | Evidence (run log) / dead parameter | FO 1, 5, 6, 8, 9, 10 |
| DD | Two forms were renamed to match the deployed document type; keys in several stores moved in a clean cutover | Config / rename | FO 3, 5, 8 |
| DE | A second lane needed bundle copy, hash, source-freeze registration, test counts and a registry hash | Graduation / touch points | FO 3, 8 |
| DF | A field was split in two across many places; a wholesale profile copy dropped a production-only setting | Config / schema split | FO 4, 5, 8 |
| DG | A name-spacing convention of the ground truth was handled by an evaluator rule, not postprocessing | Evaluator policy | FO 4, 6, 8; OT 5 |
| DH | Ten iterations took one form from about 65 to about 92.5 percent; the note records the streak rule as met below target | Stop rule | FO 2, 6, 8, 10 |
| DN | A self-authored ground truth: the mismatches were its own errors (older note) | Ground-truth review | FO 8, 10 |
| DO | A model swap lowered a form and was reverted; the next delta was measured against the reverted record | Stop rule / journal | FO 6, 8, 9, 10 |
| DP | After a new frozen dataset version, pins and constants named the older set for weeks | Dataset pins | FO 7, 8, 10 |
| DQ | A frozen PH set replaced a BU-only set; gates re-based for tiny categories | Gates / small strata | FO 7, 8, 9 |
| DR | A wrong classification client generation reports generation_mismatch, not a wrong class | Environment / classification | FO 7, 8 |
| DT | A full-page hybrid design was rejected for the two-lane design: slightly lower common accuracy, about twice the latency | Design (rejected) | FO 6, 8 |
| EN | A first design put list types inside the pipeline (schema, bundle, confidence code, router map); rejected before experiments; work restarted at the API boundary | Design options with blast radius (rejected option written down) | CC 4, 6, 8, 10, A7 |
| EO | An audit comment table built from the stored job record showed text where the API returns a list; corrected with a new comment | Read through the result endpoint; correction is a new comment | CC 7, 8, 9, 10, A1, A2, A5, A6, A7 |
| EP | A compound item containing a separator was split into two list elements by the heuristic splitter | Name the failure class of the heuristic to the consumer | CC 1, 4, 5, 8, 9, 10, A2, A7 |
| EQ | "Remove the key to revert" holds for new jobs only; stored jobs keep their stored shape | State revert limits; ask the stored_jobs decision | CC 5, 6, 8, 9, 10, A4, A6, A7 |
| ER | Two facts in one string (date and a "not scheduled" text); a second field was added instead of a type change | New field (option D) | CC 8, A4, A7 |
| ES | Exact match unchanged within repeat noise but a few confidence cells flipped in every repeat; reported as open, not approved | Report the flip; no approval claim | CC 8, 9, 10, A6, A7 |
| ET | The owner sent the consumer notice after the change was live and verified | Notice follows evidence | CC 6, 7, 8, 9, 10, A1, A2, A6, A7 |
| EV | A local pipeline run cannot show a router-level shape change; use the shape probe against the real result endpoint | Local lane vs real endpoint | CC 5, 8, 10, A2, A6, A7 |
| EW | The same per-form config key was reused for a second and a third set of fields with no new code | Config reuse of the boundary design | CC 4, 8 |
| GA | The same hint scored 15 of 16 in one session and 6 of 16 in a later one; only a same-session, back-to-back baseline is comparable | Method: same-session baseline | BU 5, 8 |
| GB | Appending one sentence to a winning hint removed the win; change one thing at a time and keep every hint file | Hint (config); method | BU 5, 8 |
| GC | A hint reached 15 of 16 on the BU document while one release document fell from 8 of 8 to 0 of 8 on a whitespace-only difference; not effective | Hint; per-document check | BU 5, 8 |
| GN | Three rounds of diagnostic probing drifted between sessions and a release document regressed; nothing shipped | Method: probe is a hypothesis, stop by evidence | BU 8 |
| HA | A note said exact, canonical and normalised all count as correct; true of the deployed comparator only, not of the experiment scorer | Evidence: compare notes with code | OT 1, 2, 5, 7, 8, A2, A4, A7 |
| HB | One document reported on two tickets is promoted per field so it is run and counted once | Dataset governance (promotion per field) | OT 3, A2, A7 |
| HN | The same hint scored 15 of 16, then 6 of 16 in a later session on one document; compare only within one session | Method: same-session comparison | OT 6, 7, 8, A2, A7 |
| HO | A diagnostic probe took the reported document from 0 of 16 to 14 of 16 and 3 of 5 release documents from 8 of 8 to 0 of 8; a probe is a hypothesis | Method: probe is not a fix; full-set gate | OT 6, 8, A5, A7 |
| HP | An older arm was searched for in cleaned scratch folders and rerun although the tracking store already held it | Method: look in the store first | OT 7, 8, A2, A7 |

## Conflicts

1. Letter E. Resolved: one story. Not reproducible on the current build, value correct, nothing shipped; the field stays LOW because the validator reads one character differently. CE 07 row reworded; OB 08 evidence line names the LOW cause.
2. Letter I. Resolved: both counts are real. Before: 2 of 30 in the development environment plus 1 of 10 in the next one = 3 of 40; after: 0 of 60 and 0 of 10. The p of about 0.11 compares 2 of 30 with 0 of 60. EX 07, EX 08, CE 07 and CE A7 now state both counts.

Notes (not conflicts): Case F also appears in CE 07:64 and CE A7:62 as the contract-track change that was not proven to be noise without an A/A run; this is the same case. Case X is told in CE as bundled with about twenty hints (gain not attributable to the width rule alone) and in EX/OB as the deterministic rule; the two are consistent.

## Letters in use

A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y, Z,
AA, AB, AC, AD, AE, AF, AG, AH, AI, AJ, AK, AL, AM, AN, AO, AP, AQ, AR, AS, AT, AU, AV, AW, AX, AY,
BA, BB, BC, BD, BE, BF, BG, BH, BI, BJ, BK, BL, BM, BN, BO, BP, BQ,
CI, CN, CO, CP, CQ, CR, CS, CT, CV, CW, CY,
DA, DB, DC, DD, DE, DF, DG, DH, DN, DO, DP, DQ, DR, DT,
EN, EO, EP, EQ, ER, ES, ET, EV, EW,
GA, GB, GC, GN, HA, HB, HN, HO, HP

(AZ is skipped in every package; keep it unused.)

## Next free letters

EX, EY, EZ, FA, FB, FC, FD, FE, FF, FG
