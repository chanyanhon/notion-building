# 1. Why Tuning an Extractor Goes Wrong

Navigation: Previous: [[Home]] | Next: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]]

---

**Time:** 3 minutes.
**Say this:** "Nobody tunes badly on purpose. The five failures on this page all feel like progress while you are doing them. The reported document gets better, the run looks good, and the problem shows up a week later in somebody else's document. The rest of this talk is the method that prevents it."

## The situation

A pipeline reads a form with a language model and returns fields. A business user reports that one field on one document is wrong. An engineer opens the profile, finds the hint for that field, changes a sentence, runs the document, sees the right value, and opens a pull request. This is the normal path. It works often enough to feel safe, and that is exactly why the same five failures keep coming back.

## Failure 1: Fix the reported document, break others

The reported document is one sample. A change that fixes it is a change that moved the reading of one field on one image. Whether it moved other fields on other images is a separate question that nobody asked, because the reported document is the only one in front of you.

**Vignette (Case AA, one case).** A date field with a crossed-out entry and a small correction under a stamp was read wrongly. The first idea was a rule added to the whole-page prompt. On the reported document it scored 0 of 5, so it did not even fix the case, and in the same run about 74 unrelated cells changed their reading. Both facts were visible only because the whole set was run, not just the reported document. The rule was rejected.

Why the other cells moved: a prompt is one text. At temperature 0 the model still regenerates the whole answer from the whole text. Change a sentence about one field and every field is generated again from a slightly different context. Page 5 covers this contagion in detail.

## Failure 2: Prompt wording roulette

When a hint does not work, the next idea is another wording. Then another. Each attempt takes a few minutes and feels cheap. Three things go wrong:

- Each wording is judged on one run, and one run is noise. In one documented case the same hint scored 15 of 16 in one session and 6 of 16 in another.
- Nobody records which wordings were tried, so the same idea comes back under different words.
- Wording is the one lever that cannot fix perception. If the model cannot see a thin stroke at the current resolution, a more polite sentence does not help.

**Vignette (Case AC, one case).** A cursive digit in a date of birth was read as a different digit in about half of the runs on the whole-page lane. Hint-only rounds were worse than the baseline. The field was fixed by a 300 DPI crop, with no change to the wording; the crop read it correctly in every one of the 20 runs of that test. The lever was resolution, and the hours spent on wording were wasted.

## Failure 3: Fixing in the wrong layer

A symptom can be owned by five different layers: the hint, a deterministic rule, the crop, the lane merge, or the model. If you fix a format problem with a hint you get a lever that works on most documents and quietly fails on the rest. If you fix a null that came from the merge with a better crop, nothing changes at all.

**Vignette (Case AE, one case).** A small mark was wrong on a customer image. A second lane with a high-resolution crop already existed. The crop ran and returned nothing, but the merge kept the whole-page value, which was wrong. More hints and a better crop could not help, because the cause was the merge rule: the second lane's null did not replace the first lane's value. The fix was code, and the current merge lets the second lane win even when it returns null (page 3). Config alone was not enough.

## Failure 4: No baseline noise

Run the same document with the same profile twice. The two outputs are usually not identical, because the provider and the model are not perfectly deterministic. If you never measured this spread, every difference between a baseline run and a candidate run looks like an effect.

**Vignette (Case AB, one case).** In one test, rewording a row that had nothing to do with the target field moved the count of wrong-but-HIGH values to 14, 14 and 17 across three repeats, against 12, 13 and 13 for the untouched baseline. A change that "does nothing" produced a movement as large as many real fixes. A candidate must be compared with the spread of repeated baselines, not with one baseline run. This repeated no-op comparison is called an A/A control (page 5).

## Failure 5: No stop rule

Some fields are limited by what the model can read. A narrow handwritten character, a dropped stroke, a 5 that looks like a 6. Without a rule that says "stop and ask", the work continues: one more hint, one more model, one more crop. Each round costs time and each win is one lucky run.

**Vignette (Case B and Case D).** In Case B, every allowed lever failed on a handwritten name that was one character short. A different model read the reported document correctly, but 7 of 13 release documents got worse, so the gate failed and nothing shipped. In Case D, a single-field change could not beat the human baseline on a handwritten surname, and the owner decided to leave the field to a later verifier design and let the LOW flag route it to review. Stopping was the right outcome in both.

## What these five have in common

| Failure | The hidden assumption | What the method adds |
|---|---|---|
| Fix the reported document, break others | One document is enough evidence | Measure every document, list every regression by name |
| Wording roulette | A new wording is a new experiment | Record every attempt; judge on repeats, not one run |
| Wrong layer | Every symptom is a prompt problem | A symptom-to-lever table; cheapest lever that can reach the cause |
| No baseline noise | The baseline is a single number | Repeat the baseline and use its spread |
| No stop rule | More effort always helps | Stop after a fixed number of rounds and ask the owner |

## How to notice that you are in one of them

| Sign in the work | Probably failure |
|---|---|
| "It works on the reported document" is the only evidence in the pull request | 1 |
| The third wording of the same hint is being tried | 2 |
| The fix needs a longer and longer explanation of why the model "should" obey | 2 or 3 |
| A crop was added and some fields are now empty on one kind of scan | 3 |
| The candidate is compared with one baseline run | 4 |
| Everyone agrees the field is "almost there" after the second week | 5 |

## Key takeaways

1. Fixing the reported document is a hypothesis; the proof is every other document staying the same or better.
2. A wording change is the cheapest lever and also the one that touches the most fields and is the least repeatable.
3. A symptom has an owning layer; a lever in the wrong layer does nothing or does damage.
4. Measure the noise of the baseline before you believe a difference.
5. "Stop and ask" is a result, not a failure: a limit of the model is information for the owner.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]]

Navigation: Previous: [[Home]] | Next: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]]
