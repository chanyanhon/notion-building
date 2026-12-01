# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases and lessons of this series (pages 3 to 8) and from the repository's own rules (`docs/guide/metrics-and-privacy.md`, `docs/guide/uat-confidence.md`, `docs/lessons.md`, the project knowledge files and the BU Bugfix agent), told without ticket labels, job ids or values. Where a cause was not established, the row says so. Do not invent additional incidents, numbers or thresholds. Examples with numbers use the documented counts or are marked ILLUSTRATIVE. For definitions use [[Appendix D: Metric Dictionary]]; for gates [[Appendix E: Threshold and Gate Rules]]; for templates [[Appendix A: Templates]]; for questions [[Appendix B: Glossary and FAQ]].

---

## Measurement and denominators

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Quoting a form-wide LOW rate | A field that is LOW on every document disappears. Example in page 4: 50 LOW rows in one field and 2 percent elsewhere give a form-wide 4.5 percent | Report LOW per form-field pair: LOW divided by HIGH plus LOW of that pair, with the LOW count next to the rate |
| Quoting a rate without its count | A 100 percent LOW rate on three rows is weak evidence, and nobody can tell | Print numerator and denominator; mark "tiny n" and say "directional" below your sample limit |
| Mixing denominators for escaped HIGH-wrong | Over all rows it is a share of output; over HIGH rows it is 1 minus HIGH precision. People quote both as "the error rate" | Name the denominator in every sentence. The repository's definition is over all confidence rows |
| Reading a rate on a zero denominator as zero | The code returns `0.0` for HIGH precision with no HIGH rows and for LOW error recall with no wrong rows. A reader sees "0 percent recall" | Treat a rate with a zero denominator as "not defined", never as a real zero |
| Averaging three repeat rates | Runs of different size are weighted equally, and the average hides the spread | Pool the counts across the repeats, then divide, as the condition summary does; keep the min-to-max band separately |
| Mixing evaluated rows and all rows | A run reports both (documents with ground truth, and every document). Two people quote different numbers for the same run | State the population: evaluated rows for "how good is the routing", all rows for "what does the queue look like" |
| Reading high coverage and precision on a blank-heavy form as quality | Both empty is HIGH, so a form with many blank fields looks excellent while saying nothing about handwriting | Look at HIGH precision on non-empty rows next to the null correctness of the empty ones |
| Treating a missing confidence row or missing validator output as HIGH, or not counting it | A document where the validator returned nothing makes every non-empty primary value LOW; a missing label is neither. The signal looks better or worse than it is | Count missing validator output, rows with no label and documents with no ground truth as separate data-quality findings; gate missing validator output at zero |
| Calling a LOW row an error | A LOW row is not an error until a reviewer or a ground-truth comparison says so. In one baseline 179 of about 254 LOW rows had a right primary value | Split the LOW rows by who was right (page 6); without ground truth rely on the reviewer class |
| Treating missing ground truth as zero | Documents without a unique ground-truth row are not scored; counting them as wrong or as zero distorts every rate | Missing ground truth is "unavailable". Count the unscored documents and report them next to the rates |
| Calling a field wrong from an exact mismatch alone | Exact accuracy counts formatting differences as errors. The lessons file records this as a bug pattern in a report generator | Canonical decides. Use exact only as a diagnostic |

## Comparator and rules

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Comparing labels from the deployed service and from the experiment-side scorer | The service has a normalized tier and kana folding; the scorer does not. The same pair can be HIGH in one and LOW in the other (a case-only difference) | State which comparator made the labels in every report; do not compare labels across the two until they are reconciled |
| Letting fuzzy matching accept near misses | A one-character difference is not agreement. It turns review work into silent errors | Keep fuzzy as a diagnostic that labels a LOW as a near miss; it never makes a value HIGH |
| Arguing about a LOW without reading the match type | In Case S a width-only complaint was already `canonical` HIGH; the field was LOW for real characters, and no change shipped | Read the two raw values and the match type before touching a rule |
| Loosening the comparator to lower the LOW rate | It removes false alarms and caught errors together, and adds silent errors | Measure escaped HIGH-wrong next to the LOW rate and price both (page 5). Prefer improving a reader |
| Trusting HIGH on numeric fields | The normalized tier strips separators, so a value read as `1,250.00` and one read as `125,000` reduce to the same digits: HIGH, and wrong by a factor of one hundred | Check amounts with a field-specific rule or against ground truth, not only the confidence label |
| Adding comparator rules to fix a validator problem | In one snapshot only about 10 of 573 disagreeing pairs could be fixed by format rules; the rest were real disagreements | Split the LOW rows first. If the second reader is the weak one, change the reader (Case W) |
| Forcing a primary value with a rule copied from a wrong label | The validator read the image correctly, the values differed by one character and the field fell to fuzzy LOW in every result file (Case A) | Check the rule against the image; fix the label through a new dataset version; remove the rule |
| Putting a list or a number inside the pipeline | The service stringifies values before comparing; a non-text value breaks HIGH and LOW | Make contract changes at the API boundary; keep pipeline values as text |
| Inferring a default for a blank field, or special-casing checkboxes | There is no special rule for checkboxes: they compare as text. A filled default against a blank truth is a false alarm | Never infer a default; blank stays blank, and a blank in the truth is read as blank |
| Applying post-processing to the primary but not to the validator | The two readings differ in format and the pair is LOW for no reading reason | Apply the same rules to both lanes; the service runs the bundle's post-processing rules on the validator as well |
| Reading a width-only or format rule as a confidence win | Case X: the width rule helped exact accuracy and the text the consumer sees; the comparator already folds width, so no HIGH coverage gain was documented | Name the metric (exact or canonical, accuracy or confidence) before you claim a gain |

## Validator and models

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Swapping the validator before diagnosing | The weak part may be the formatting, a blank rule or a region, not the reader | Split LOW rows by who was right; change the validator when "primary right, validator wrong" dominates (Case W) |
| Scoring a validator at an effort the production call does not use | The accuracy and speed numbers do not transfer | Screen with the production validator call (same bundle, same service class) and set the effort explicitly |
| Assuming a parameter was sent | In Case W the reasoning effort was never sent for the new model family because the routing list did not know it. A zero effect is a result only after you prove the change applied | Check the routing and the run log; probe a tiny prompt; add a unit test for the routing |
| A whole-document profile with a reasoning validator and no explicit effort | Hidden reasoning shares the output budget with a many-field output; truncated JSON gave an empty validator result for every field (Case Y) | Set the reasoning effort explicitly, scaled to the field count; prefer schema-constrained output; count missing validator output |
| Fixing the symptom of an empty validator and calling it done | The first fix (loud truncation, more budget) was reverted after comparison with the experiment harness; the real cause was the schema-less path | Find why the two paths differ before you patch; the final status of the structural fix was unverified in the knowledge file |
| Choosing a cheap validator on price or one run | The cheaper models changed 201 and 228 of 2,662 cells between repeats; the stronger one 17 | Compare models with at least three repeats and per-cell majority |
| Letting a validator fill a default into a blank box | The truth leaves blank boxes blank (blank in all 44 documents of one form), so the default is a false LOW | Read blank boxes separately in the pairwise comparison; never infer a default |
| Taking screening latency as the latency gate | Six documents in parallel on a shared proxy give rough wall times | Take the latency gate from the full arms, with an identical execution contract |
| Running a matrix or validator-only run at concurrency 6 | A second-lane profile hung at 6; the owner's rule is concurrency 3 | Use concurrency 3 and treat anything above one as load evidence, not a baseline |
| Merging the code and forgetting the deployed configuration | The deployed feature-configuration item overrides the bundled profile; the model you think ran may not be the one that ran | Update the deployed items per environment, then confirm the validator model on a real job |
| Judging a validator by LOW rate alone | A LOW rate can fall because the reader improved or because errors now agree | Read HIGH precision, escaped HIGH-wrong and the caught-error count next to it |

## Change process

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Making several changes at once | You cannot attribute the result. In Case X the width rules and about twenty hints were bundled, so the gain of 17.9 points cannot be assigned to one | One hypothesis, one lever, one category |
| One run per side | Language-model runs are not deterministic; with no A/A you cannot call a change signal or noise. One contract-track change showed small shifts in LOW and HIGH-wrong counts across a 4,576-cell run and was not proven to be noise (Case F) | Run 1 + 1 first, then 3 + 3 after an audited improvement; keep the baseline band |
| Starting the extra repeats automatically | It spends time and money on a candidate that does not help | Stage them: audit the first pass, then run the other two of each |
| Tuning to the test set | Document-specific wording passes the sample and fails in production | Audit the candidate for document-specific wording before the extra repeats |
| Editing the whole-page prompt for one sparse field | A prompt edit regenerates the whole output; unrelated fields flip. In Case J three prompt variants either left the mark unread, added false positives or hurt four other fields | Use a second-lane crop for a single sparse field |
| Reading a zero difference as a result | The change may not have been in effect | Prove it in the run log or with a probe first |
| Changing a gate after seeing the result | The gate then says nothing | Write the gate list before the runs; a failed gate means the next lever or an owner-accepted trade-off in writing |
| Reporting a pass on one document, one run or a smoke as approval | The workspace rule: a smoke, one document or a local run is not DEV, UAT or production approval | Pass the per-document check, take latency and retries from the full arms, run the regression pass, validate in UAT |
| Not naming regressions | A verdict without named fields or documents cannot be audited | Name every field or document that got worse, with counts |
| Running the confidence tests with a cloud profile exported in the shell | The full test suite called real cloud services and 69 confidence and profile-router tests failed; after unsetting the variable there were none | Unset the profile variable before running the tests |
| Rerunning an old baseline before looking in the experiment tracker | The tracker holds run identifiers and artifacts; scratch folders get cleaned; a rerun repeats work and adds noise | Look in the tracker first; record run identifiers in the case |
| Continuing the same approach after the stop rule | The metrics guide stops at accuracy above 95 percent or three different approaches in a row gaining under 2 points; repeating the same approach does not advance the streak | Try a genuinely different lever, or stop |

## Business framing

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Presenting illustrative parameters as facts | Minutes per row, cost per reviewer hour and cost of a wrong value are not in the repository. A made-up number in a slide becomes a target | Label every invented number ILLUSTRATIVE; leave the cell empty until the owner supplies it |
| Treating a gate or a tool default as a business threshold | The condition default of 0.04 for escaped HIGH-wrong has no recorded rationale; it is an engineering limit | Write the business threshold in a decision record with an owner; quote the gate as a gate |
| Using one cost per wrong value for the whole form | A wrong value in a claim-critical field costs far more than in a descriptive field | Use per-field costs where the owner can give them; record the simplification where not |
| Quoting accuracy as proof of a small review load | Review volume depends on disagreement between readers, not on accuracy. Case W: accuracy unchanged, LOW rate down by about 6 points | Quote the LOW rate and the false-alarm share per form-field pair, with counts |
| Assuming reviewers fix every wrong value they see | The model then understates the wrong values left after review | Keep q as a parameter; measure it on a reviewed sample before using it |
| Promising a LOW rate target without checking capacity | Capacity can overrule cost: a plan with a lower total can still need more hours than the team has | Check reviewers needed against reviewers available first, then the total |
| Excluding a "useless" field from the KPI on telemetry alone | Constants, titles and routing fields are candidates for exclusion, never automatically useless | Record field usefulness and confidence acceptability as separate decisions; confirm with the BU before excluding |
| Letting engineers decide a consumer-facing behaviour | A choice such as the empty value of a field or a type change affects the consumer | Ask the owner and record the decision; if unavailable, take the safer default and list it as open |

## Reporting and communication

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Saying "HIGH means correct" | HIGH means two readers agreed. About 2 percent of HIGH rows were wrong in the documented upgrade | Say "the route is automatic only when two readers agree" and quote HIGH precision with its population |
| Not stating the comparator, dataset version and repeats | The number cannot be reproduced or compared | Put the comparator, ground-truth version, document count, repeats and session next to every number |
| Hiding the limits of a comparison | Case W has one baseline run against three candidate runs; the plan was interleaved 3 + 3 and the completion of three baseline arms could not be verified from the notes | State the limit in the record: how many runs, which session, what was not verified |
| Quoting latency across execution contracts | The ratio is meaningless when parallelism, concurrency, timeout, route or effort differ | Report "not comparable" unless the contract is identical |
| Quoting a stale confidence figure after a fix | In Case X the earlier confidence figure was not repeated after the change and the notes call it stale | Re-measure after the change, or say that the figure predates it |
| Putting document values into a ticket, chat, knowledge file or doc | Customer data does not belong in shared records | Keep values in the restricted review package; share counts, field names and hashes; use the redaction option for a wider audience |
| Naming real ticket, job or account identifiers in a shared page | Identifiers leak internal detail | Use case letters and generic descriptions |
| Calling a gain "the fix" when the cause was not established | Case Y's final structural status was unverified; Case I's evidence (0 of 60 after against 2 of 30 before in the same environment; 3 of 40 counting the other environment) was accepted by the owner, with a one-sided p of about 0.11 | Say what was shown, with the numbers, and what remains open |

## Ground truth

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Using an older frozen version | A manager snapshot pinned an older version in which a field was blank; the readings were scored "wrong" falsely | Run the dataset ledger per form and use the newest frozen version; an older pinned version needs a recorded decision |
| Editing a frozen ground truth | Frozen versions are immutable; an edit rewrites history behind past results | Create a new version; record a reading the owner confirms as reviewed truth (Case R) |
| Copying a typo from the ground truth into a rule | The rule forces a wrong value and the measurement and the system repeat the same mistake (Case A) | Verify the ground truth against the image before using it as a pin |
| Using self-authored pseudo ground truth without checking | A model-written answer carries the same biases as the model output | Re-verify it visually, as you would a model output |
| A key mismatch between cases and release files | Ground-truth keys of BU cases are file stems; release keys carry the original names, so documents do not pair | Normalise the key (including NFKC folding) when pairing |
| Scoring a list returned as a list against a text truth | The deployed API returns some fields as a list of strings while the truth keeps text; a scorer without list handling marks them wrong | Split both sides with the service's separators before comparing, as the evaluation policy now does |
| Counting a caught error or a false alarm against a wrong label | Every confidence metric inherits the label's mistake | Resolve the label first (image check, owner), then recount |
| Reporting a regression on the full dataset when only documents with ground-truth rows are scored | A form can have many documents but only a few with ground-truth rows; a reader assumes all were scored | State the number of scored documents; missing is "unavailable" |
| Assuming the ground truth fills blank boxes with a default | The frozen ground truth leaves blank boxes blank, so a reader that fills a default scores a false alarm | Keep blanks blank in the truth, in the prompt and in the validator |

## Key points

1. Most mistakes are about names, not numbers: the missing denominator, the missing comparator, the missing population, the missing count.
2. A change needs a hypothesis, a proof that it took effect, a measured noise band and a gate list written before the runs.
3. A validator problem is solved in the validator, a formatting problem in post-processing, a region problem in the region; split LOW rows by who was right before choosing.
4. Gates are not business thresholds, and illustrative numbers are not facts; both must be labelled in every report.
5. Ground truth is evidence that can be wrong. Version it, never edit a frozen file, and record owner truth as a decision.

---

Related: [[3. How HIGH and LOW Are Decided]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[7. Changing Confidence Safely]] | [[8. Case Studies: Numbers That Moved]] | [[Appendix D: Metric Dictionary]] | [[Appendix E: Threshold and Gate Rules]]

Back to [[Home]]
