# 5. Prompts and Hints: What Works and What Does Not

Navigation: Previous: [[4. Regions, Crops and Resolution]] | [[Home]] | Next: [[6. Post-Processing Rules: The Deterministic Lever]]

---

**Time:** 8 minutes (5 minutes in the core path).
**Say this:** "A hint is the cheapest lever and the least repeatable one. On a shared prompt it moves other fields. A prompt that says 'leave this empty if' does nothing. The same wording can score well on Monday and badly on Wednesday. So: general wording, one change at a time, a control run, and a record of every attempt with a hash."

## Where text goes to the model

| Profile type | Where the per-field text lives | What one edit touches |
|---|---|---|
| Whole-page | Inside one prebuilt user prompt | The whole prompt: every field of that call |
| Segmented | In `hints`, per segment and per field; plus instruction lines and the field descriptions in the schema | Only the fields of that segment (for a crop: only the crop) |

The model also sees the field descriptions in the schema, because the schema builds the structured response. A field can therefore be described in three places: the schema description, the hint or prompt row, and a system rule. When these disagree, the model has to pick, and it does not always pick the one you meant.

## What a good hint looks like

Hints in the repository follow patterns. The wording below is invented; real hints name real documents and must never be copied into documents like this one.

| Pattern | Invented example | Why it works |
|---|---|---|
| Positional | "The date is in the third column of the table; ignore the stamp date in the header row." | Layout is positional; the model needs to know where, not what |
| Scope with a null branch | "Return the year only if it is written; otherwise return nothing." | The model needs a defined empty answer, otherwise it guesses |
| Mark class and blank class | "Any pen mark on the box (circle, tick, slash) means selected; printed art is ignored; no mark means empty." | An ambiguous mark needs a rule, set by the owner |
| Step order | "First read the helper line, then write the name that fits it." | Gives the model a sequence for a hard reading |
| Short and general | "Read to the very last character." | A one-sentence hint fixed a dropped last character in one case |

## The general wording rule

A hint must not contain characters, names or digits copied from the reported document. A hint that names the document is overfitting: it can pass the reported case and fail the next one.

**Case AA (second half).** One wording for a crossed-out date reached 10 of 10 on the reported document. It used example digits taken from that document. It was replaced by generic candidate-and-latest rules (an invented paraphrase: "the last handwritten date is the current one; a crossed-out date is ignored"). The generic version was less spectacular and shipped. A result that depends on the document's own digits is not a fix.

## Prompt contagion on a shared prompt

At temperature 0 the model still generates the whole answer from the whole text. Any change in the shared text regenerates every field of that call. In one case, four prompt variants each failed a gate (a missed target document, blank false positives, or unrelated fields shifted), and the same fields flipped in the same way each time (Case J). The effect can be deterministic: the unrelated cells moved reproducibly, not randomly.

Consequences:
- Fixing one sparse field in a whole-page prompt is the wrong lever. A second-lane crop (config only) leaves the whole-page prompt alone.
- Every edit to a shared prompt needs the whole-form numbers, not only the target.
- Any edit moves some cells, so you need to know the normal size of the movement.

## The A/A control

An A/A control runs the baseline against a harmless edit, to learn what "no real change" looks like.

**Case AB (one case).** Rewording a row unrelated to the target changed the count of wrong-but-HIGH values to 14, 14 and 17 across three repeats, against 12, 13 and 13 for the untouched baseline. A gate that said "no more HIGH-wrong than the baseline" would have failed a change that did nothing. The practical rule: repeat the baseline (the staged 1+1, then 3+3 protocol in "Trustworthy Evaluation: Ground Truth Governance and A/B Gates"), take the spread of the baseline repeats as noise, and compare the candidate against the worst baseline run and against the spread. A prompt edit that moves things within that spread is not a finding.

## Why "leave empty if" fails

The sentence "leave field X empty if layout Y" looks like a lever. In one measured case, on a form with two mutually exclusive layouts, the instruction changed nothing: 100 percent of documents still filled both sets of fields. The model fills what it can read. The fix was deterministic: a postprocess rule that nulls the other layout's fields when a field that only exists on one layout (a telephone number, in that form) is present (a case from a form onboarding; page 6). The general lesson: if the correct output depends on a rule that can be computed from other fields, compute it. Do not ask the model to obey it. In the same family, constants and metadata should be set by rule, not prompted.

## Conflicts between sentences

**Case AF (one case).** A name written in kana came back converted to other characters. The cause was inside the hint itself: an earlier ticket had added a step "the kanji must fit the helper reading", and the schema description said "in kanji". For a kana-written name the model followed the step and converted. The fix was a hint change only: return kana names as written; apply the kanji-fit step only to kanji names; description changed to "exactly as written". Before the fix the reported document was LOW 3 of 3 times, after the fix HIGH 3 of 3.

Lessons: an earlier fix leaves hint residue that can cause the next bug, and a Lane B hint review is part of every change to that lane. The hint was in a profile item that the database serves, so the fix needed a per-environment profile push.

Check list for a hint review: is the description consistent with the steps; does a hint step depend on something the crop does not contain; is there a defined answer for blank; is there document-specific wording.

## Hints that cannot fix perception

If the model cannot see a stroke, no sentence will make it see. In one case a hint for a handwritten digit worked on one day (12 of 12) and two days later did not (cause unproven; provider drift is one candidate). The model's reasoning in the failing run showed it saw no top stroke. The field was moved to a stronger primary model, and the final label still depended on the validator reading it as well. Perception problems belong to levers 3 to 5 (crop, second lane, model), not to lever 1.

## Hint drift between sessions

The same hint text scored 15 of 16 in one session and 6 of 16 in another. Appending one sentence to a winning hint removed the win in one case. Practical consequences:
- Judge a wording on a repeated probe (at least 8 runs on the reported document and several runs on the release documents), never on one run.
- Compare arms in the same session and time window.
- A wording that wins once is a candidate, not a result.

## Keep the hint, the hash and the log

The probe records `hint_sha256` for the diagnostic hint, and the procedure asks that each hint attempt is kept in a file with its hash noted. Reasons: a profile edited during a run contaminates it; a harness that reads a modified worktree profile can mislabel "no hint" rows; and a tried-and-failed wording must be findable so it is not tried again. Appendix A has a hint record template.

## When to leave the prompt alone

| Situation | Better lever |
|---|---|
| One sparse field on a whole-page prompt | Second-lane crop, whole-page prompt untouched |
| The right characters but a wrong format | Postprocess rule |
| Resolution-bound mark or stroke | Crop or DPI |
| A relation between fields (exclusive layouts) | Conditional rule |
| A constant | Rule, not prompt |

## Key takeaways

1. Know where the text lives: whole-page prompt (every field moves), crop hint (only the crop), schema description (also sent to the model).
2. Use general wording; a hint that passes only because of the document's own characters is overfitting.
3. Run an A/A control and compare with the spread of baseline repeats before judging a prompt edit.
4. "Leave empty if" does not work; compute exclusivity and constants in a rule.
5. Record every hint attempt with a hash, check descriptions and steps for conflicts, and judge wording on repeats, not on one run.

---

Related: [[4. Regions, Crops and Resolution]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[Appendix A: Templates]]

Navigation: Previous: [[4. Regions, Crops and Resolution]] | [[Home]] | Next: [[6. Post-Processing Rules: The Deterministic Lever]]
