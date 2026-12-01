# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake, and to diagnose a problem they describe. Each row has what went wrong, why it hurts, and what to do instead. Case letters point to the Case index on page 8. Numbers in rows are ILLUSTRATIVE unless a case says they come from the repository.

---

## Ground-truth mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 1 | Editing the ground-truth file by hand | Nobody can say what changed, when or why. Past scores become unverifiable. | Record a change, rebuild with the tool, verify the hash. |
| 2 | Fixing a mistake inside a frozen version | The pinned hash no longer matches the runs that used it. | Create a child version. |
| 3 | Filling an expected value from the pipeline's own output | You score the system against itself. | Use the BU value, or an explicit owner rule recorded as a decision. Say the value is derived. |
| 4 | Copying a ground-truth value into a configuration rule without checking it | A wrong label becomes a wrong rule that produces the error it was meant to measure (Case A). | Verify the label first. When ground truth changes, check the profile for rules that force the same field. |
| 5 | Treating an unconfirmed empty cell as an expected blank | Correct predictions on unknown cells are scored as false positives. | Use a scope: only confirmed fields count. |
| 6 | Putting customer values in a ledger, a ticket or a note | Data leak. | Use a git-ignored source file with `add_column` and `fill_from_file`; record its name, hash and count. |
| 7 | Using a self-authored pseudo-ground truth without re-checking it | It carries your own mistakes. | Re-verify it visually, like model output. |
| 8 | Saving the file without the byte-order mark | Spreadsheet software shows Japanese text as garbage. | Let the tool write the file. `verify` fails without the mark. |
| 9 | Freezing a version that holds a `pipeline_probe` confirmation | The system would be scored against itself. | Get a `bu` or `owner_rule` confirmation first; the tool refuses otherwise. |
| 10 | Guessing `--expect-changed` | The count exists to catch a pattern that matched more or fewer rows than intended. | Count first, then record. A mismatch stops the build. |
| 11 | Changing a confirmed field that sits in the policy skip list | The field was never scored, so the change proves nothing, and the ledger refuses it. | Ask the owner whether the skip list may change; it also changes the frozen release's scoring (Case C). |
| 12 | Believing frozen and reviewed truth must agree | A reviewer may find a label the frozen version got wrong (Case R). | Record the disagreement as a decision, then fix through a new version if many rows are affected. |

## Version and identity mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 13 | Choosing the "newest" version by folder name, sort order or memory | You may compare against the wrong data (Case BI). | Read the chain with `dataset_version.py list`: the newest is the last frozen descendant of the pin. |
| 14 | Swapping dataset and version in a pin, or pinning a dataset without a ledger | The newer-version check goes blind. | Pin `<dataset folder>:<version>` and read it by eye. |
| 15 | Comparing arms scored on different ground truth | The difference is the label, not the change. | Score both arms on each version. |
| 16 | Comparing runs from different sessions | Results drift (Case HN). | Run baseline and candidate back to back, interleaved. |
| 17 | Using a draft version as gate evidence | A draft can still change. | Freeze first, or label the run a probe. |
| 18 | Leaving stale pins in profiles and documents after a new version | People keep using the old set for weeks. | After a new frozen version, update the active-version setting and search for the old name. |
| 19 | Using a release copy of ground truth that lacks later fields | Correct output is scored wrong (Case AP). | Compare the copy with the newest frozen version before scoring. |
| 20 | Assuming the pin check proves the right choice | It proves a `dataset_version` decision exists, not what it chose. | Read the recorded choice. |
| 21 | Quoting a score without its identity | Nobody can reproduce or reject it. | Print the identity line next to the number (page 2). |

## Experiment mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 22 | Trusting the reported document | Other documents may break (Case B). | Run the release set and name every document that got worse. |
| 23 | Launching all six runs at once | You spend six runs on a candidate that fails in one. | One baseline and one candidate first, then the rest after an audited improvement. |
| 24 | Changing more than one thing in a variant | You cannot tell which change caused the effect. | One change per variant. |
| 25 | Document-specific wording in a hint | It overfits to one document. | General wording only. |
| 26 | Running every document in the input folder | Documents without ground truth prove nothing. | Run only documents with ground-truth rows. State how many have a target value. |
| 27 | Reading only the aggregate | Aggregates hide named regressions (Case AG). | Read the target field, then the whole form, then the collateral, then name the documents. |
| 28 | Believing a probe pass is a fix | A probe changes behaviour (Case HO). | Treat it as a hypothesis. Run the frozen-dataset A/B. |
| 29 | Iterating the same approach again and again | The same approach does not advance the stop rule. | Try a genuinely different lever. |
| 30 | Expecting a stochastic model to give the same counts after a fix | HIGH and LOW counts move even at temperature 0 (Case AB). | Diff the targeted fields only, and judge against the baseline spread. |
| 31 | Skipping the A/A control for a wording edit | Any edit may move HIGH-wrong into the noise band. | Run an A/A control and read the band first. |
| 32 | Rerunning an arm that already exists | Time and provider load are wasted (Case HP). | Look in the tracking store by ticket tag, role tag and dataset-version label before any rerun. |
| 33 | Searching scratch folders for older runs | They are cleaned and hold nothing after a day. | Use the tracking client or `ticket_runs_summary.py`. |
| 34 | Using intended settings instead of the effective ones | The arm may never have run the new model (Case Q). | Read the effective value from the run log and put it in the identity. |
| 35 | Using a harness that renders larger images than production | A gain on the harness is not a gain on the service (Case AU). | Match input size and image detail to the deployed service. |

## Metric and reporting mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 36 | Saying "exact, canonical and normalised all count as correct" | True only of the deployed service comparator (Case HA). In experiment scoring and ground-truth correctness, canonical decides; exact and normalised are diagnostics. | Say which comparator made the label, and use canonical for correctness. |
| 37 | Deciding correctness by exact mismatch alone | A width-only difference is exact-wrong and canonical-right (Case S). | Canonical decides; exact only diagnoses. |
| 38 | Comparing HIGH and LOW labels from the service with labels from the experiment scorer | The two accept different tiers. | Compare only labels made by one comparator. |
| 39 | Quoting a rate without its denominator or count | A 100 percent rate on three rows is weak evidence. | Show the count and the denominator. |
| 40 | Computing the LOW rate over a form-wide denominator | It is diluted by other fields. | `LOW / (HIGH + LOW)` per form-field pair, with the LOW count beside it. |
| 41 | Treating a LOW row as an error | LOW is a routing signal; it is not an error until a reviewer or ground truth says so. | Quote the LOW false positive rate and its LOW denominator. |
| 42 | Mixing the two escaped HIGH-wrong denominators | Over all rows and over HIGH rows give different numbers. | State which denominator you use. |
| 43 | Treating missing ground truth as zero | It makes the score look worse than it is. | Missing is unavailable. |
| 44 | Comparing latency under different execution contracts | The numbers measure the contract. | Say "not comparable"; treat concurrency above 1 as load evidence. |
| 45 | Treating `UNAVAILABLE` as equal, or as a pass | A missing identity hides a mismatch. | Record the missing identity; `UNAVAILABLE` wins over `NOT_COMPARABLE`. |
| 46 | Blaming the pipeline when a list field looks wrong | The scorer may have compared the list as text (Case AQ). | Rule out a scoring artifact first. |
| 47 | Calling a smoke test or a local run approval | BU and production test elsewhere. | Say what was verified and where. Say "not production approval". |

## BU pack mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 48 | Promoting a case without reading how many fields the BU pass scored | A confirmed field in the skip list is never scored, so the case scores nothing (Case C). | After promotion, `evaluation.fields_evaluated` must equal the number of confirmed fields. |
| 49 | Promoting without `--fields` when BU confirmed only some fields | The whole row counts, with unknown cells scored as blanks. | Always pass the confirmed fields unless the whole row is verified. |
| 50 | Editing or deleting a snapshot that a run used | The run can no longer be reproduced. | A changed expectation is a new promotion in a new snapshot. |
| 51 | Mixing the BU pack and the benchmark in one number | Tuned-on cases inflate the score. | Report them separately, with and without tuned-on cases. |
| 52 | Never checking that the regression case can fail | The case protects nobody. | On the broken build it must fail; on the fix it must pass. |
| 53 | Confirming the same field twice for one shared document | The field counts twice and its owner is unclear (Case HB). | Each ticket confirms its own fields; the document runs once. |
| 54 | Promoting a copy that BU edited instead of the original | The input is not what production saw. | Take the original from storage. |

## Decision and communication mistakes

| # | Mistake | Why it hurts | Do this instead |
|---|---|---|---|
| 55 | Accepting a regression silently | It reappears as a surprise later. | Record it as a decision and write it in the PR and the BU message in calm, factual wording. |
| 56 | Looser gates after a fail | You hide the signal. | Measure more, or get an owner-accepted trade-off in writing. |
| 57 | Reporting only the good case | Peers cannot trust the result. | Report negative results too, with evidence. |
| 58 | Deciding a consumer-facing choice alone | Empty value, type change or stored-job behaviour belongs to the owner. | Ask, record, and list unanswered items as open. |
| 59 | Editing frozen ground truth in place to add columns | A frozen version never changes (Case O). | Add the columns through ledger operations, each with a confirmation level. |
| 60 | Chasing an intermittent bug with one run | One run cannot show a rate (Case I). | Compare counts over enough runs, for example 0 of 60 against 2 of 30, and say it is a rate. |

---

Related: [[Appendix E: Gate and Decision Rules]] | [[8. Case Studies: Numbers That Lied]] | [[5. Metrics and Denominators]] | [[7. Comparators, Scorers and the Noise Rules]]

Back to [[Home]]
