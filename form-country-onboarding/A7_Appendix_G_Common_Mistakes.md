# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (told by letter in [[8. Case Studies: Onboarding Surprises]], without ticket ids, job ids or values), from the code and tests that define the loader, the scaffold and the stop rule (Appendix H), from the shared instructions and the guides in `docs/guide/`, and from the tool limits stated on pages 3, 5 and 7. A row that rests on a local note or on something we did not verify says so. Marks: Case letters refer to page 8; "gap" means a known tool limit, not a rule. Never add document values, job ids, ticket ids, account ids, table, bucket or host names when you use these rows in a ticket or a message.

---

## Intake and ground truth

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing the schema from a field list before opening the ground-truth file | Fields the file does not have, or the reverse; scoring that skips fields silently (page 2) | Open the file first; derive the schema from the key row; the manifest loader refuses a file that does not load |
| Not asking which fields the consumer really uses | Effort goes to fields nobody reads | Ask for the list at intake and record it in the plan |
| Accepting a ground truth confirmed by nobody | The first mismatches may all be errors of the authored file (Case DN) | Record who confirmed it; for a self-authored file say "pseudo-ground-truth" and reopen the image for every mismatch |
| Assuming every mismatch is a model error | Effort is spent on points the model cannot fix (Case DA) | Reopen the source image; give each mismatch a verdict: model, ground truth, schema or scoring |
| Editing a frozen ground truth | History is lost; hashes no longer match | A correction is a new child version with a trigger, a decision and a confirmation |
| Sending suspected ground-truth errors to nobody | They stay in the tail of the accuracy | Send them to the data owner; track the answer in the plan |
| Scoring a missing ground-truth value as zero | The metric punishes the model for a data gap | Leave unknown cells empty, record unmatched rows and unavailable fields, exclude them from denominators |
| Putting document values into chat, a ticket or a note | Customer data leaves the secure place | Counts, hashes, field names and aliases only |
| Converting an extensionless object to give it an extension | The bytes and the hash change | Rename by real format only; never convert or re-encode |
| Assuming a converter exists for a JP workbook | I found none in the current scripts folder; only the PH workbook converter exists | Plan the converter as work; re-read its output with the strict loader |

## Schema and policy

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Prompting a constant value | A prompt can be ignored (Case DB) | Pin it in postprocessing |
| Chasing name spacing with postprocessing guesses | The split cannot be inferred reliably | Use the policy's canonical name fields (Case DG) |
| Fixing full-width versus half-width characters by wording | The model normalises them on its own | A deterministic character rule (Case X) |
| Listing a field in the skip list and then reading a pass as evidence | A skipped column is never scored; a case can pass on zero fields (Case C) | Read fields evaluated after every policy change |
| Forgetting the key map when the ground truth names differ from the schema | Fields are compared against nothing | Add `gt_key_map` entries; normalise legacy combined columns before scoring (Case DF) |
| Hand-editing a copied bundle in the evaluation repository | The folder must hold the exact service bytes; a mirror test compares them | Change the service file by pull request, then mirror |
| Changing a bundle and not its hash in the policy | The sidecar no longer matches its source | Update `source_bundle_sha256` with the bundle |
| Copying a whole production profile over a draft | A production-only setting is dropped (Case DF) | Copy, then diff, and restore what is missing |

## Hardcodings and green checks

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Running a command without the country | Several tools default to `jp`; a run may read the JP configuration key | Pass the country on every command and write the command line in the plan |
| Using the scaffold for a different dataset family | The script cannot choose the family (gap) | Create the folders by hand, or extend the script |
| Reading "sync check PASS" as "the new project is in sync" | The check names the JP project and one release as module constants | State which project the check covers; decide drift for the new project separately |
| Using the default release validation for a new form | The default manifest is the JP four-form release and the path check is JP only | Use a manifest option or a loader for the new layout |
| Assuming the release builder will include the new form | It has a fixed four-form table (gap) | Record the gap; plan a builder or a hand-made manifest with the owner |
| Reading 0.0 points as converged | The parameter may be dead (Case DC) | Find the changed value in the run log; if absent, the record is void |
| Not checking what the harness feeds the model | Scores that production does not reproduce (Case AU) | Compare image size, resolution and file handling with production |
| Not reading the first generated report for first-form wording | Narratives may carry another form's names | Fix the shared generator, not the output |
| Assuming a form name can be changed in one place | The name is an identity used in the registry, policy file names, service keys and classification types (Case DD) | Rename once, then search for the old name everywhere |

## Iteration and the stop rule

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Changing several levers in one run | You cannot attribute the change | One lever, one record |
| Tuning before a baseline exists | You cannot tell a gain from noise | One honest baseline with set size and denominator first |
| Starting with prompt wording | Deterministic levers are cheaper and do not depend on compliance | Pin, rule, routing signal and scoring rule first (page 2) |
| Keeping a prompt instruction nobody measured | "Leave the other layout empty" had no effect (Case AI) | Compare mismatch counts before and after; use a deterministic signal from another field |
| Relabelling categories to build a streak | The stop rule depends on honest categories | Choose the category by the lever, never by the result |
| Using the same category twice and expecting a stop | Three distinct categories are required | Try a genuinely different lever; there is no "refinement" category |
| Applying the PH guide's "non-improving" wording to a form | It differs from the code (gain under 2 points, different approaches) | The code governs; report the difference |
| Forgetting that the delta is against the previous record | After a revert the next delta is measured against the reverted run (Case DO) | Write the revert and the basis in the journal; do not edit a stored delta |
| Treating a negative delta as "no streak" | The code counts it as under 2 | Read the code's rule, not the intuitive one |
| Quoting a percentage without the set size | One document is about 8 points on 12 marked documents | Put set size and denominator beside every number |
| Declaring the stop without a written reason | A stop that depends on how the delta is read cannot be audited | Fill the stop-rule decision record ([[Appendix A: Templates]] 6) |
| Treating the computed decision as the user's decision | The code gives advice; the human decides | Record who decided and why |

## Layout, regions and graduation

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calibrating one region on one layout | Empty (not wrong) predictions on the other layout (Case Z) | Check empty versus wrong by layout; widen the overlap generously |
| Assuming a fix for new-layout fields works on old-layout documents | Layout-exclusive fields behave differently | Read the remarks column; test both layouts |
| Graduating to a second lane without a touch-point list | A chain of red checks, one per forgotten place (Case DE) | List bundle copy, hash, source-freeze registration, test counts and registry hash first |
| Comparing latency across different execution contracts | The numbers are not comparable | Record the execution contract or say "not comparable" |
| Adopting a hybrid design without a same-condition A/B | A slower, slightly worse design may look attractive (Case DT, from a local note) | Test against the baseline and the narrow second lane under the same conditions |

## Datasets, releases and pins

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Remembering the newest version by name | After a new frozen version, pins and constants named the older set for weeks (Case DP) | Ask the lineage chain; update the active version; search for the old name |
| Running "latest" | The runner refuses it for PH on purpose | Pass an explicit version; use `--allow-older-version` only with a recorded reason |
| Renaming a dataset or its logical name | Run identity hashes use the logical dataset name and source version | Never rename them |
| Assuming no tool is needed for the first version | No tool creates the root version (gap) | Place the first version by hand; agree the lineage start with the owner |
| Mixing PH and JP release records | They use different schemas and places | Check the manifest schema of the loader you use |
| Ignoring the project copy of a release | Documents and hashes must agree with the registry | Compare the project copy with the registry manifest |

## Second country

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Copying the JP bundle path to a country whose service keeps the model elsewhere | A local bundle that nobody reads | PH has no local bundle on purpose; record where model and prompt live |
| Taking a deployed configuration version as proof of the served model | The service reads configuration once per warm container (Case Q) | Force cold starts; verify from provider events; label an unverified arm `asserted` |
| Applying per-category gates to categories of 3 to 5 documents | One document moves a category by 20 to 33 points (Case DQ) | Name the categories in the verdict; gate on the mean and the worst repeat |
| Trusting a category count from one file | The sources disagree | Re-count and date it |
| Quoting a gate value from memory | The local profile may be newer than the tracked example | Read the local profile; say which file |
| Assuming the PH project has an automatic drift check | The sync check does not cover it | Write the manual check or the risk |

## Classification

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Running the classification harness with defaults for a new country | The defaults are the JP dataset and this workspace's service checkout | Pass `--dataset-dir` and `--service-repo` |
| Reading `generation_mismatch` as a wrong class | The client asked an endpoint generation that the environment lacks (Case DR) | Read the environment table; fix the generation, not the label |
| Mixing confusion metrics with field accuracy | The numbers answer different questions | Report them apart, per source |
| Treating a wrongly classified document as a ground-truth edit | It is a classification case | Add it through the case tool and verify |
| Skipping the dry run | A large run against the wrong profile or dataset | `--dry-run` first |

## Service side and claims

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Pushing only the bundled profile | The first job fails on a missing feature config (Case AJ) | Push both stores; run one real job |
| Committing on `develop` or `main` of a service repository | Breaks the repository rule | Use a `fix/` or `feat/` branch from a freshly pulled `develop` |
| Running experiments inside the service repository | The service layer holds no experiment files | Run them from the evaluation side |
| Writing to the database without asking | A shared system changes | Ask first; the write is a separate action |
| Calling a smoke or a local run an approval | No approval claim is allowed | Say "directional" and name the evidence level |
| Ending a session with a dirty service repository on a feature branch | The next session starts in an unknown state | Leave it on `develop` |

## Records and process

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Not writing the knowledge file | The next onboarding repeats the surprise | Write facts, bugs, attempts and open questions the same day |
| Deleting a stale statement | History is lost | Mark it superseded with the date |
| Creating ticket notes in `docs/` | Notes belong with the case | Use the case record and hand-off note |
| Forgetting the workspace map after adding a folder or script | The map is the single source of truth for folders and owners | Update `.github/workspace-map.json` and the scripts catalog |
| Deleting an ignored folder to tidy up | Ignored folders have no git history | Keep them; copy what must survive a disk loss |
| Using a different Python than the repository's virtual environment | Missing packages and wrong results | Use the evaluation repository's virtual environment |

---

Related: [[8. Case Studies: Onboarding Surprises]] | [[Appendix A: Templates]] | [[Appendix D: Onboarding Checklist]] | [[Home]]

Navigation: Previous: [[Appendix F: Workshop Exercise Answer Key]] | [[Home]] | Next: [[Appendix H: Source Map and Where to Look in the Repository]]
