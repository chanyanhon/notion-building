# 8. Case Studies: Levers That Worked, Failed or Shipped Nothing

Navigation: Previous: [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Home]] | Next: [[9. Live Demo: The Lever Simulator Demo Repo]]

---

**Time:** 10 minutes (pick three cases for a short talk: G, B and L cover config, a stop and a shipped-nothing).
**Say this:** "Eleven stories, each with the symptom, the layer that owned it, what was tried and what happened. Some shipped, some shipped nothing, and one was stopped on purpose. Notice what decided the outcome: almost never the wording. It was the layer, the per-document list, and a rule for stopping."

Every case is anonymised: letters only, generic field descriptions, no document values. Numbers come from the project's own records, are labelled as one case, and are not a promise for the next one. The case index at the end of this page covers every letter used in this document.

Overview of the eleven cases (AC and AD share one section):

| Case | Outcome class | Lever that decided it |
|---|---|---|
| G | Config was enough | Crop band edge |
| AE | Code was needed | Merge rule |
| F | Code and config, contract | Shaping at the API boundary |
| B | Model limit, stopped | Nothing allowed worked |
| L | Shipped nothing | A newer model made the bug vanish |
| U | Trade-off accepted by the owner | Hint on a whole-page prompt |
| J | Contagion; crop beat wording | Second lane crop |
| A | Pin copied from a wrong ground truth | Removing a rule |
| AC and AD | Geometry beat wording | Resolution, one coordinate |
| W | Validator model, passed the gates | Model at the validator |

## Case G: config was enough (crop miss on a layout variant)

**Symptom:** three table fields came back empty with HIGH confidence in a production job. **Layer:** crop. The second lane's band missed a layout where the table sits higher, and the second lane's null replaced a correct whole-page value. **Lever:** the band's top edge moved from 0.66 to 0.55 of the page height; the crop grew from 733 to 1540 pixels. **Result:** in that experiment the table cells improved slightly, no other cell got worse out of thousands compared, and the reported document read correctly. The profile came from the database, so no build was needed. A parity test now asserts that both known layouts fall inside the band. **Lessons:** a crop calibrated on one layout is a latent bug. Empty with HIGH plus a crop that shows only other sections means look at the crop first. (Page 4.)

## Case AE: code was needed (the merge)

**Symptom:** a small mark was wrong on a customer image and false values appeared on blank documents. **Layer:** the merge. A second lane with a 300 DPI crop existed and returned nothing for the mark, but the older merge applied only non-null overlay values, so the wrong whole-page value stayed. No hint, crop or model change could reach that. **Lever:** a merge change in code so that the trusted reader's value, null included, replaces the first lane's value, with protection for crops that failed. **Result (qualitative):** in the experiment that tested it, accuracy on the three mark fields rose clearly and blank false positives fell to zero. The older numbers were measured with the old merge and are not comparable with new runs, so only the direction is stated here. The owner accepted a small increase in mean latency; one combined-type document got worse while several improved. **Lessons:** config alone was not enough; before changing hints, ask which layer drops the value. (Page 3.)

## Case F: the value was right, the consumer needed a list

**Symptom:** a disease-name field held newline-separated text; the consumer needed a list. **Layer:** contract. **Options weighed:** a list type in the schema plus a split rule in the bundle plus a shared-code change (rejected: wide blast radius, and the confidence step compares text), against shaping at the API boundary behind a feature-config key (chosen). **Result:** on 44 documents the value was a list in 44 of 44 outputs against 0 of 44 before, in 3 of 3 interleaved repeats; exact match to ground truth stayed at 42 or 43 of 44. About 440 confidence cells flipped between repeats within each variant, and only 6 flipped the same way in all three repeats; they were reviewed. **Lessons:** reshape at the boundary, keep the pipeline in text, and ask the owner the consumer-facing questions (empty is `[]` or null, stored jobs keep text) and record the answers.

## Case B: a model limit stopped the work

**Symptom:** a handwritten institution name came back one character short (a narrow middle character). **Everything tried:** a Lane A hint, a Lane B crop (worse on release documents than the whole page), hint variants, a character-listing diagnostic field (the observer effect, page 7), and a model switch. The model switch read the reported document 3 of 3 but made the target field worse on 7 of 13 release documents (4 went from 3 of 3 to 0 of 3), HIGH-wrong rose and p95 rose. **Result:** the gate failed; nothing shipped; the field stays LOW and goes to review. Later, a primary model change on `develop`, made for another ticket, made the reported document read correctly. **Lessons:** a perception limit of the model family is information for the owner. The probe made the stopping evidence credible: five hint variants, none good on both the reported and the release documents.

## Case L: shipped nothing, and that was right

**Symptom:** hospitalisation dates came out with the wrong decade at HIGH confidence, because a handwritten era letter was read as a digit. **Prepared fix (on the old model):** a generic hint on two raw fields plus an opt-in parameter for the era rule. On the old model the reported document went from 0 of 8 to 8 of 8, a full 3-plus-3 run showed no cell worse. **What happened next:** `develop` moved. A newer, stronger primary model landed. Rerun on the rebased branch, the unchanged `develop` already read the era 8 of 8. The owner decided not to ship. The fix commits were kept under a tag. **Lessons:** reproduce the bug on the current base and its current model before spending A/B runs. Era conversion cannot repair a raw year that lost its marker. Three other production reports in that period were also already fixed on `develop`; they shipped nothing too. (Page 6.)

## Case U: a trade-off accepted by the owner

**Symptom:** handwritten bank boxes: a code one digit off, an account number short by one digit (two neighbouring identical digits merged). **Layer:** a whole-page prompt, so every edit touches every field. **Lever:** two hint rewrites. The first fixed the code and left the account at 0 of 8; the second asked the model to count digits and fixed all five target fields, 8 of 8 and 16 of 16 on replication. **Result:** across the other cells of the main set, 4 were lost and 2 gained out of 270 (1 baseline and 2 candidate runs; the same six cells moved in both candidate runs; no A/A control); the BU pack had no case worse. The owner accepted a net of minus 2 cells as a recorded decision. Only two documents carried handwritten bank values, so recall was not proven. **Lessons:** an accepted regression is a written decision with numbers, not a silent drop; a small sample cannot prove recall.

## Case J: contagion, and the crop was the lever

**Symptom:** a hand-drawn ring mark came back null although the ring was visible (3 of 3). **Ladder:** a schema-description change fixed the reported document and added blank false positives and lowered accuracy; a mild prompt row did nothing; a literal-mark row fixed it and made four unrelated fields worse; a combination lowered accuracy and flipped another field from 3 of 3 to 0 of 3. Every Lane A edit was either ineffective or contagious (page 5; the A/A in Case AB showed how big plain noise is). **Lever:** a second lane crop for the mark. **Result:** the reported image read right 3 of 3 with HIGH confidence, accuracy stayed within the baseline range, and p95 rose by about 18 percent, which was accepted. **Lessons:** when edits to a shared prompt move other fields, stop editing it; give the field its own reader.

## Case A: a pin copied from a wrong ground truth

**Symptom:** a title field was LOW on every local result for the form (1638 of 1638). **Cause:** the ground truth had a typo on every row; a `pin_by_pattern` rule rewrote the extracted title to that wrong canonical value, while the validator read the image and returned the right title. **Lever:** remove the pin. **Result:** in the A/B on 44 documents, the field went from HIGH 0 of 44 to 44 of 44 in 3 of 3 repeats, with no document worse. Then the business said the title was not needed, and the field was removed from the forms. **Lessons:** a rule can create the LOW it was meant to prevent; never copy a pin from ground truth you have not confirmed. (Page 6.)

## Case AC and Case AD: geometry beat wording

**Case AC:** a cursive digit in a date of birth was misread in about half of the runs on the whole-page lane. Hint-only rounds were worse than baseline (2 of 8 against 5 of 8 on one comparison). A second lane with one 300 DPI crop read it 20 of 20. A first version returned null for a document without the expected era name, so the hint had to define the null branch. **Case AD:** a claimant name was one character wrong and LOW because the crop cut the top of the helper line that the hint steps depend on. One number moved, the crop's top edge from 0.29 to 0.26. The full pipeline went from 0 of 5 to 24 of 25 in that test; no field got worse. **Lessons:** when a hint fails, look at what the crop shows, and check that the crop contains what the hint refers to. (Page 4.)

## Case W: the lever at the validator

**Symptom:** a large share of LOW flags were false alarms: the validator model was wrong where the primary was right. **Lever:** a change of the validator model only, with staged repeats (1 plus 1, then 3 plus 3). **Result:** the LOW rate fell from about 9.7 to about 3.5 percent and the false-alarm LOW cells from 179 to about 9 or 10, with HIGH precision not lower and all gates passing. **Lessons:** a lever at the validator changes the review queue without touching extraction; format-only fixes would have explained only a small part of it. The metrics belong to "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk".

## Patterns across the cases

| Pattern | Cases |
|---|---|
| The layer decided it, not the wording | G, AE, F, AC, AD |
| A crop or a second reader beat a prompt edit | J, AC, AD, G |
| Shared-prompt edits moved other fields | J, AA, AB, U |
| A rule created or removed the problem | A, M, X, AI, K |
| Stopped or shipped nothing, by evidence | B, D, L, E, H |
| The owner accepted a trade-off in writing | U, AG, B |
| Reproduce on the base first | L, E, H |

## Case index

Letters are shared with the other presentations in this series. "Told in" gives the page of this document where the story is told; "series" means the story is told in another presentation and used here as a reference only. The column lists the pages where the story is told, not every page that mentions the letter.

| Case | One-line story | Lever | Result | Told in |
|---|---|---|---|---|
| A | Wrong ground-truth label copied into a pin rule produced the LOW it measured | Postprocess (remove the pin) | HIGH 0 of 44 to 44 of 44 | 6, 8 |
| B | Handwritten name one character short; model switch fixed the reported document and hurt release documents | Model (rejected), probe loop | Gate failed; shipped nothing; LOW kept | 1, 2, 7, 8 |
| C | A regression case scored zero fields because the policy skipped them | Evaluator policy | Fields scored after un-skipping | series |
| D | Handwriting limit; single-field changes could not beat the human baseline | Stop by decision | Deferred to a verifier idea; LOW routes to review | 1, 7 |
| E | Not reproducible on current `develop` | None | Shipped nothing; documented negative result | 8 |
| F | Value right, consumer needs a list | Shape at the API boundary behind a config key | List in 44 of 44 against 0 of 44 | 8 |
| G | Table band missed one layout variant | Crop (config) | Empty HIGH fixed, no cell worse | 0, 4, 8 |
| H | Wrong job id from the reporter; not reproduced | Free check | Retest requested; nothing shipped | 8 (index) |
| I | Intermittent validator-only suffix; local runs could not show it | Shared prompt rows; real-job check | 3 of 40 before (2 of 30 in the development environment), 0 of 60 after | 7 |
| J | Hand-drawn ring mark null; Lane A edits ineffective or contagious | Second lane crop | Reported image 3 of 3 HIGH | 5, 8 |
| K | Validator did not run the bundle's rules like the primary lane | Code (run rules in the validator) | Primary unchanged; format-induced LOW removed | 6 |
| L | Era year misread; newer model made it vanish | Hint plus rule parameter (not shipped) | Shipped nothing | 6, 8 |
| M | Field never null: tick box with consumer default | New generic rule (code plus config) | 6 to 44 of 44 expected (reasoned, not run); 3 real DEV jobs confirmed | 6 |
| N | One ticket with two bugs; split by owner | Ticket split | Two cases | series |
| O | Ground-truth columns added through a ledger | Dataset governance | New frozen version | series |
| P | No OCR defect; the form has no such field | Contract change request | Owner asked whether a new output is wanted | series |
| Q | AppConfig read once per warm container; every arm needs a model check | Check the effective model | Model checked per arm | series |
| R | Frozen ground truth and reviewed truth disagree on one document | Record a decision | Owner truth recorded; ground truth not edited | series |
| S | Width-only difference already equal after normalisation; real LOW cause was recognition | Diagnosis | Rule not needed | series |
| T | Model change for dates created a list-separator format regression and a zero-day wording problem | Per-field `char_map`, hint wording judged on repeats | Separator fixed by rule | 6 |
| U | Handwritten digit boxes; hint rewrite on a whole-page prompt | Hint (Lane A) | Targets 8 of 8; net minus 2 cells accepted by the owner | 8 |
| V | Lane B invented a name from leftover ink of an erased name; crop covered form art | Crop scope and hint on form art | Fixed on both layouts | 4 |
| W | Validator model upgrade | Model at the validator, staged repeats | LOW rate about 9.7 to about 3.5 percent; gates passed | 8 |
| X | Full-width versus half-width characters fixed by rule, not prompt | `char_map` | Deterministic, no side effects | 6 |
| Y | Validator returned null for all fields: reasoning truncation swallowed by a silent error | Explicit reasoning effort | Fixed | series |
| Z | Region boundary tuned on one layout failed on another | Crop (band edge 0.42 to 0.30) | Exact accuracy 90.1 to 91.3 percent | 4 |
| AA | Crossed-out date: whole-page rule failed; overfit wording replaced by generic rules | Hint (rejected), then generic wording | 0 of 5 with about 74 cells shifted; generic version shipped | 1, 5 |
| AB | A/A control: rewording an unrelated row moved HIGH-wrong | A/A control | 14, 14, 17 against 12, 13, 13 | 1, 5 |
| AC | Cursive digit fixed by a 300 DPI crop | Second lane crop | 20 of 20 | 1, 4, 8 |
| AD | Crop top edge moved from 0.29 to 0.26 | Crop coordinate | 24 of 25 against 0 of 5 | 4, 8 |
| AE | Lane B null did not replace a wrong Lane A value | Merge code change | Direction only (old numbers not comparable) | 1, 3, 8 |
| AF | A hint step conflicted with the description: a kana name was converted instead of kept | Hint (config) | 3 of 3 HIGH, was 3 of 3 LOW | 5 |
| AG | The aggregate gain hid one printed-layout regression | Per-document list | Regression accepted in writing | 2 |
| AH | Fixed-ratio crop failed on a different page shape | Narrow the crop scope | Second lane kept to the fields that need it | 4 |
| AI | "Leave the other layout empty" had no effect; the layout could be computed from another field | `conditional_null` | Exact accuracy 83.0 to 86.4 percent in that experiment | 6 |

Letters from the series that this document does not use may still appear in the companion presentations.

## Key takeaways

1. Ask which layer drops or changes the value before you choose a lever: the merge, the crop, the model and a rule are different owners.
2. Geometry and a second reader beat wording for perception problems; wording fails there.
3. A model switch can fix the reported document and still fail the gate; the per-document list is what shows it.
4. Reproduce on the current base and model first: sometimes the right result is to ship nothing.
5. Write every accepted trade-off and every stop as a decision with its numbers.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[4. Regions, Crops and Resolution]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[9. Live Demo: The Lever Simulator Demo Repo]]

Navigation: Previous: [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Home]] | Next: [[9. Live Demo: The Lever Simulator Demo Repo]]
