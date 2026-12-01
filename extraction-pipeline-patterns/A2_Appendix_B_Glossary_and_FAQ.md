# Appendix B: Glossary and FAQ

Navigation: Previous: [[Appendix A: Templates]] | [[Home]] | Next: [[Appendix C: Command Reference]]

> AI reader note: use the glossary to define terms and the FAQ to answer the questions that an AI engineer, a PM or BU liaison, a QA engineer, a reviewer manager or a director asks about tuning a document-extraction pipeline. Use the definitions as written; do not invent new ones. Where an answer says "at the time of writing", "ILLUSTRATIVE", "SIMULATION" or "not verified", keep that wording: the answer depends on the state of the repository on 2026-11-27, counts change, and the demo effect sizes are invented. If a term or question is not here, say so, and point to the chapter that covers it. Rule types and their parameters are in [[Appendix D: Post-Processing Rule Catalogue]]; the lever order and the stop rules are in [[Appendix E: Lever Decision Rules]].

---

## Glossary

Terms are grouped. Within a group they are alphabetical.

### The pipeline

| Term | Meaning |
|---|---|
| Bundled profile | One self-contained JSON file in the service repository that describes one reading of a form: nine top-level keys (`profile`, `runtime`, `postprocess`, `schema`, `postprocess_rules`, `layout`, `hints`, `prompt`, `features`). At the time of writing there are 25 (Chapter 3) |
| Config versus code | Config is a value in a profile or a feature config (a hint, a rule entry, a crop box, a DPI, a model name, the two second-lane keys); it is reverted by a push. Code is the merge, the rule engine, the response shaping or a new rule type; it needs a pull request, tests, a build and a deployment |
| Failed-crop protection | In the lane merge, the fields of a crop whose model call raised an error are protected: only a non-null Lane B value is applied to them, and a null never clears Lane A. A failed call is not "the cell is empty" |
| Feature config | A JSON per country and form per feature (extraction, confidence validation). It names the profile, the model, the effort and optionally the second lane |
| Lane | One run of the extraction service over the whole input, driven by one bundled profile. Lane A and Lane B are the same service class built twice with different bundles |
| Lane A (primary) | The form's main profile. Whole-page for most forms; some forms are segmented into regions |
| Lane B (secondary) | An optional second profile of the same class that reads a few high-resolution crops for a few fields. Switched on by `secondary_profile_id` and `secondary_override_fields` in both feature configs |
| Lane merge | The step after both lanes: for each field in the override scope, Lane B's value replaces Lane A's value even when it is null, except for fields of failed crops. Keys outside the scope are never touched |
| Layout | The profile key that holds the grid or the custom regions with normalised boxes and the DPI. Empty for whole-page profiles |
| Layout variant | A different printed arrangement of the same form (for example a table that sits higher on one variant). A crop calibrated on one variant can miss another |
| Override fields | The list in `secondary_override_fields` (the same list in both feature configs). If absent, all schema fields of the second profile |
| Postprocess rule | One entry `{type, fields, params}` in the ordered `postprocess_rules` list of a profile. The engine runs the list top to bottom on a copy of the fields |
| Region, band, crop | A part of the page that is rendered at a chosen DPI and sent to the model as one segment. A crop is a region of Lane B; a band is a wide strip of the page |
| Segment merge | Inside one lane, several segments are combined: the first non-null value in segment order wins; a field is null only if every segment returned null |
| Segmented profile | A profile that asks the model per region, with hints per segment and per field. The keys under `hints` decide which fields a segment is asked for |
| Validator | A second reader that re-reads the document with the same bundle (its own model) and feeds the HIGH and LOW decision. It runs the bundle's postprocess rules before the comparison |
| Whole-page profile | A profile with no segment hints and a prebuilt user prompt; one model call per page. The per-field text lives inside that prompt |

### The levers

| Term | Meaning |
|---|---|
| Blast radius | The set of fields and forms a change can move: every field of a whole-page prompt, only the named fields of a rule, only the override fields of a second lane, every form on a code path |
| Hint | The per-field text of a segmented profile, or a row of the whole-page prompt. The cheapest lever to write and the least repeatable one |
| Lever | One kind of change: hint or prompt, postprocess rule, crop or region or DPI, second lane, model or effort, code |
| Lever ladder | The order in which the BU Bugfix procedure pulls levers: hint, rule, crop, second lane, model, code; after free checks. A default, not a law |
| Pin | A rule that forces a canonical value when a pattern matches (`pin_by_pattern`), or an unconditional constant (`set_constant`). A pin copied from unconfirmed ground truth creates the problem it measures |
| Schema description | The text next to a field in the schema. It is sent to the model, so it is a third place where a field is described, next to the hint and the system prompt |
| Shared prompt | A prompt whose text is regenerated for every field of the call (a whole-page prompt). An edit moves cells that have nothing to do with the target |

### Measurement and stopping

| Term | Meaning |
|---|---|
| A/A control | A baseline against a harmless edit or a repeat of itself. It shows the size of "no real change" |
| Baseline | The current deployed behaviour, run on the same frozen set in the same session as the candidate |
| Blank false positive | A cell whose ground truth is blank and that the pipeline filled. A default rule or a contaminating hint creates them |
| BU pack (case pack) | The cases already promoted from earlier business-unit reports of a form, with their confirmed fields. The matrix reruns them separately; no promoted case may get worse on its confirmed fields |
| Candidate | The variant under test: exactly one change compared with the baseline |
| Contagion | A change to a shared prompt that moves other fields, often reproducibly (the same cells flip each time) |
| Control arm | In the probe: the profile as it is, without the diagnostic field. Pass rates always come from this arm |
| Convergence rule (form onboarding) | At the time of writing, per the project's notes (not re-verified in the repository files for this page), iteration stops when exact accuracy exceeds 95 percent, or when 3 consecutive iterations, each using a genuinely different approach, each gain less than 2 percentage points |
| Diagnostic probe | `ocr_eval_mlflow/scripts/run/field_diagnostic_probe.py`: runs a control arm and a diagnostic arm interleaved, at least 8 runs per arm, on one document and one profile. Method in `ocr_eval_mlflow/docs/field-diagnostic-probe.md` |
| Empty-versus-wrong signature | Wrong reads scatter across documents; empty reads cluster on one layout variant. A cluster of empty cells points at a crop edge or a lane merge, not at perception |
| Escalation loop | The loop for a field that still fails after Lane B, higher DPI and two hint attempts: view, adjust, predict without the field, audit, repeat or stop. At most 3 rounds |
| Escaped HIGH-wrong | A cell that is wrong and HIGH (both readers agree on a wrong value). The gate says it must not be higher than the baseline |
| Failure class | The probe's label for how a read differs from the expected value: `exact`, `empty`, `whitespace_only`, `dropped_chars`, `extra_chars`, `substituted`, `mixed`, `unknown` |
| Fisher exact test | The two-sided test the probe uses to compare control and diagnostic arms. The flag `diagnostic_changes_behaviour` is set when each arm has at least 8 runs and p is below 0.10 |
| Frozen dataset | A dataset version that is immutable; baseline and candidate use the same version. New business-unit cases go to a separate pack |
| Gate | A rule in the procedure that guards against a regression relative to the worst baseline run (for example: p95 latency at most +25 percent). A gate is not a business threshold |
| Hint drift | The same hint text scoring differently in different sessions. A candidate and its baseline are comparable only in the same session, back to back |
| Negative result | A written outcome that a lever did not work, with the levers tried and the question put to the owner. An outcome, not a failure |
| Observer effect | The diagnostic field changes what the model reads. The reported-document gain of the viewing aid is not a gain of the control |
| Overfitting (hint) | A hint that passes only because it contains characters, names or digits from the reported document |
| Per-document regression | A cell (document, field) that was right in every baseline repeat and is wrong in every candidate repeat. Listed before any PASS |
| Spread of the baseline repeats | The minimum to maximum of a metric across the baseline repeats. It is the noise band against which a candidate is judged |
| Staged repeats | Run baseline once and candidate once first (1 + 1). Only if the first pass improves and was audited, run the extra repeats for 3 + 3 in total. Never launch 3 + 3 automatically |
| Stop-and-ask list | The conditions in the BU Bugfix agent file under which the agent stops and asks the user (Appendix E) |

---

## Frequently asked questions

### Levers and order

**1. Which lever do I pull first?** Run the free checks first (logs, a diff of the deployed config against git, whether the image shows the field, one document as a smoke test). Then follow the ladder: hint or prompt, rule, crop or region or DPI, second lane, model or effort, code. If the symptom is clearly a format problem, go straight to a rule. The symptom table in Chapter 2 names the owning layer.

**2. Why is a hint on a whole-page prompt not "cheap"?** It is cheap to write and wide in effect: the model regenerates every field of the call from the whole text, so an edit can move unrelated cells, and the same cells can flip each time. A crop hint touches only the crop's fields. A second-lane crop leaves the whole-page prompt alone.

**3. When is a rule better than a hint?** When the right output can be computed from what the model already returned or from another field: a format, a width, a separator, a constant, an exclusive layout, a default the consumer requires. A hint is a request that the model follows some of the time; a rule is a function with no variance.

**4. Why can a rule not fix a misread character?** A rule works on text and cannot see the image. If the characters are wrong, a rule cannot make them right. Likewise an era conversion cannot repair a year that lost its era marker.

**5. When do I need a second lane?** When one sparse field needs a different view (a higher DPI, a tighter crop) and edits to the whole-page prompt are ineffective or contagious. It is config: two keys in both feature configs plus a second profile. Give it its own postprocess rules and a hint review.

**6. Is changing the model a normal lever?** It is lever 5, after levers 1 to 4. It moves every field of the lane, needs owner approval and a full-set run. In one documented case a switch fixed the reported document and regressed 7 of 13 release documents.

### Pipeline and merge

**7. Does each lane run its own postprocess rules?** Yes. Each lane applies the rules of its own bundle to its own raw values before the merge, and the validator applies the rules of its bundle before the comparison. A rule that exists only in Lane A's profile does nothing for a Lane B value.

**8. What happens when Lane B returns null for an override field?** The null replaces Lane A's value. The trusted reader wins even when it returns nothing, so a Lane A value that Lane B did not confirm is not kept. Only the fields of crops that failed with an error are protected: for them only a non-null Lane B value is applied.

**9. Is an older measurement of the merge still valid?** Not for comparison. An older merge applied only non-null overlay values. Results measured before the change were produced with the old rule and are not comparable with new runs; only the direction is stated in Chapter 8.

**10. How many rule types exist and which are unused?** At the time of writing the registry holds 23 rule types. 21 are used by at least one of the 25 bundled profiles; `pin_by_pattern` and `set_constant` are used by none. Re-count before you quote it (Appendix D shows how).

**11. Is there a rule that splits a comma separated list into a list?** No. The only splitting rule is `slash_split_value_map`: it splits a string on a separator (default `/`), maps each token through a lookup and rejoins it into a string. List shaping is not a rule: the API shapes the listed fields into a list at the result endpoint, driven by `response_list_fields` in the feature config. Inside the pipeline everything stays text.

**12. Does a DPI change always help?** No. DPI belongs to the layout. A whole-page profile has an empty layout, so a DPI value on it has no region to apply to (Chapter 4). A higher DPI on a crop costs image size and latency, and a taller crop can bring in distractors.

### Measuring and stopping

**13. How many runs do I need before I believe a hint?** The probe needs at least 8 runs per arm, and the procedure replicates to 16 before believing a pass. The A/B is staged: 1 baseline and 1 candidate first, 3 plus 3 only after an improvement and an audit. One run is a lottery ticket.

**14. What is an A/A control and why do I need one?** It runs the baseline against a harmless edit. In one case rewording an unrelated row moved the count of wrong-but-HIGH values from 12, 13 and 13 to 14, 14 and 17. Without the spread you would reject a change that did nothing.

**15. Why does the same hint score well on Monday and badly on Wednesday?** Results drift between sessions: in one case the same hint scored 15 of 16 and later 6 of 16. Compare a candidate with its baseline in the same session, back to back, and keep every hint file with its hash.

**16. Why does "leave this empty if ..." not work?** The model fills what it can read. In a measured case, on a form with two exclusive layouts, the instruction changed nothing. Compute the exclusivity with a rule that reads another field.

**17. Can I ship the diagnostic field of the probe?** No. It is a viewing aid, never part of a prediction, schema or profile file. It changes behaviour (observer effect). In one case it fixed the reported document and broke the release documents.

**18. Is a pass in the probe an approval?** No. A probe pass is a hypothesis. A shipped change still needs the plan, the frozen-dataset A/B, the gates and the BU pack. A smoke, one document or a local run is never DEV, UAT or production approval.

**19. How many escalation rounds are allowed?** At most 3, with the user told at the start of each. Stop earlier when the cause lies outside wording (the merge, the validator, a different model). Then record a negative result and ask: keep as a known failure with LOW confidence, change the lever, or ask the owner about a model change.

**20. What does a per-document regression list add to an aggregate?** It shows who paid for the gain. In one case +7 documents hid 2 printed-layout documents that regressed or stayed empty. Name every regressing document and its class; an accepted regression is a written decision.

**21. Can a result from a local run prove the production behaviour?** Not always. A rare, validator-only effect (3 of 40 real jobs in one case) did not appear in local runs; the proof was real jobs after the deploy. Latency of a sequential probe is not comparable with a matrix run.

**22. What if I cannot reproduce the bug on the current base?** Reproduce on the current base and its current model first. In one case the unchanged base already read the document correctly, the owner decided not to ship, and the fix commits were kept under a tag. Shipping nothing can be the right result.

### Hints, rules and the demo

**23. How do I word a hint?** Use general wording and one change at a time. State where (positional), define the blank answer, never copy characters, names or digits from a real document, and check the description and the other sentences for conflicts. Appendix A has the hint record.

**24. Why do I need the hash of a hint?** A profile edited during a run contaminates it, a harness that reads a modified worktree profile can mislabel arms, and a tried wording must be findable. Hash the file with the same method every time (for example `shasum -a 256 <file>`).

**25. Can I trust the numbers of the lever simulator?** No for effect sizes. **SIMULATION: effect sizes are invented.** The demo shows how levers, rules, the merge and the verdict logic behave. Its thresholds (one cell of allowance, floors of 2 and 5 points) are demo choices, not repository thresholds. 17 of the 23 rule types are implemented in it.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix E: Lever Decision Rules]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
