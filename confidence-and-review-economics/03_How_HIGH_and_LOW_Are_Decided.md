# 3. How HIGH and LOW Are Decided

Navigation: Previous: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[Home]] | Next: [[4. The Four Outcomes and the Metrics That Describe Them]]

---

**Time:** 6 minutes.
**Say this:** "HIGH is decided by a short, ordered list of equality tests on the two readings: exact, then canonical, then a normalised comparison. Fuzzy matching never makes a value HIGH. It only tells the reviewer that a LOW was a near miss. Because the rules are code, we can state them exactly, and we can test them."

## The pieces

| Piece | What it is | Where it lives |
|---|---|---|
| Primary reader (lane A) | Extracts every field of the form; its value is the one the consumer gets | The deployed service, extraction feature |
| Validator | A second, independent read of the same document. It uses the same form bundle (schema, prompt, hints) and runs the same post-processing rules as the primary lane, so both emit values in the same format | The confidence-validation feature of the service |
| Comparator | Compares the two readings per field and returns a label and a match type | `app/pipeline/confidence/comparison.py` in the service repository |
| Second lane (lane B, optional) | A segmented, high-resolution re-read of a few hard fields, with its own validator | Configured per form (`secondary_override_fields`) |
| Review images | For LOW fields, annotated page images for the reviewer | Confidence feature, review-image step |

The validator model and its reasoning effort are configuration, not code: they are read from the confidence feature configuration of the profile, with a service-level default as the last fallback. The validator runs in parallel with extraction (a prefetch step), so it adds little wall time when the two take similar time. Changing the validator is therefore a configuration change plus, in one documented case, a small code change (see page 7).

## The decision flow

```mermaid
flowchart TD
  A[Two readings of one field, converted to text] --> B{Both empty?}
  B -->|yes| H1[HIGH exact]
  B -->|no| C{Identical text?}
  C -->|yes| H2[HIGH exact]
  C -->|no| D{Equal after canonical rules?}
  D -->|yes| H3[HIGH canonical]
  D -->|no| E{Equal after normalised rules?}
  E -->|yes| H4[HIGH normalized]
  E -->|no| F{Fuzzy score at or above threshold?}
  F -->|yes| L1[LOW fuzzy]
  F -->|no| L2[LOW none]
```

HIGH has three doors: exact, canonical, normalised. LOW has two labels, fuzzy and none, and both route to a reviewer. The label HIGH or LOW is a function of the match type only.

## The comparator, step by step (service code)

All values are first converted to text. A missing value (null) becomes the empty string, so null and empty are the same reading.

| Step | Rule | Example (synthetic values) | Result |
|---|---|---|---|
| 1 | Both readings empty | null and empty | HIGH, exact |
| 2 | Identical text | `ABC` and `ABC` | HIGH, exact |
| 3 | **Canonical**: apply the same rules to both sides and compare | `2026/01/15` and `2026-01-15` | HIGH, canonical |
| 4 | **Normalised**: more aggressive; lower case, remove all whitespace, remove listed punctuation | `ABC Clinic` and `abc clinic` | HIGH, normalized |
| 5 | **Fuzzy**: token-sort ratio on the normalised text, threshold 85 | `AAAAAABBBBBB` and `AAAAAABBBBBC` (score about 91.7) | **LOW**, fuzzy |
| 6 | Otherwise | `10` and `100` (score 80) | LOW, none |

What the canonical step does (symmetric, so both sides are treated the same way):

| Rule | Detail |
|---|---|
| Unicode normalisation (NFKC) | Full-width letters and digits become half-width; width-only differences disappear |
| Dates | Variants such as year, month, day separated by slash, dot, hyphen or the kanji markers become `YYYY-MM-DD`; a month/day/year form with a two-digit year is expanded to four digits |
| Time of day | Padding differences and a space before a morning or afternoon marker are ignored |
| Name fields | Internal whitespace removed (the service holds a short, fixed list of such fields) |
| Middle dot fields | Dot variants unified (a short, fixed list of fields) |
| Reading (kana) fields | A field whose name ends with the kana suffix folds hiragana into katakana before comparing, because both spell the same reading |

What the normalised step does on top: lower case, remove all whitespace, and remove a fixed list of punctuation characters (period, comma, hyphen, slash, round brackets and the common Japanese brackets and marks). Other symbols, such as an apostrophe, an ampersand, a currency sign, an underscore or a colon, are kept. Because it applies to every field, many small formatting differences that the canonical step does not cover still end as HIGH.

One consequence is worth knowing: because separators are stripped, two numbers that differ only in where the separators or the decimal point sit can become equal. A value read as `1,250.00` and a value read as `125,000` both reduce to the same digits, so the pair is HIGH even though the amounts differ by a factor of one hundred. This is a real way for a wrong value to escape as HIGH. If a numeric field matters, check it with a field-specific rule or with ground truth, not only with the confidence signal.

What the comparator does **not** do: it does not convert Japanese era years, it does not repair a wrong reading, and it does not treat a one-character difference as agreement, however small (unless the difference is only case, whitespace or a listed punctuation mark, which the normalised tier ignores). A one-character difference in a long value is a "near miss" and goes to review.

## What fuzzy matching is for

Fuzzy matching is a diagnostic. It cannot make a value HIGH. It splits the LOW rows into "close" (fuzzy) and "far" (none), and the service returns the score with each field. A reviewer, or an engineer triaging LOW rows, can see at a glance that a LOW is a one-character difference rather than a different value. This is also why a fix that makes values differ by one character (for example a rule that forces a wrong value) shows up as fuzzy LOW (Case A).

## Blank handling

| Primary | Validator | Result | Reason |
|---|---|---|---|
| empty | empty | HIGH | Both agree there is no value |
| value | empty | LOW | The validator saw nothing; review |
| empty | value | LOW | The primary saw nothing, the validator did; review |
| value | value, different | LOW or HIGH | Depends on the match steps above |

A checkbox or any other field has no special rule: it is compared as text like every other field. If the validator fills a default into a blank box while the ground truth leaves it blank, the result is a false alarm. The project knowledge file records this for blank yes/no boxes that are empty in all 44 documents of one form. Never infer a default for a blank field. If the validator returns nothing at all for a document, every non-empty primary value becomes LOW (Case Y), which is why "missing validator output" is a tracked data-quality count.

## Lists, types and shapes

The service stringifies the values before comparing. A field that the API later shapes into a list for the consumer is compared as text inside the pipeline; the list shape is applied afterwards, when the result is returned. Consequently, a change that puts a non-text value (a list or a number) inside the pipeline would break HIGH and LOW, and contract changes are made at the API boundary instead. The evaluation side handles lists differently: when it scores a predicted list against ground truth it splits both sides with the same separators as the service, so a list is never wrong only because of its shape.

## Lane B: the second reader for hard fields

For a form with a second lane, the fields listed in `secondary_override_fields` (or all fields of the second profile if the list is absent) are compared a second time: the value in the output against the lane B validator's reading of the same fields. That comparison **replaces** the first one for those fields. Every other field keeps the lane A result. This keeps the main lane untouched and gives hard fields (small handwriting, tick boxes) a reader that sees a higher-resolution crop.

## What the consumer receives

Per field the result carries: the value, the label (`HIGH` or `LOW`), the match type, the fuzzy score and the validator's reading. A field that did not go through the confidence step carries only its value, and missing confidence is never read as HIGH. For LOW fields, review images are produced when the profile enables them and storage is configured: the review image shows a box around the region found by a detection step, on whole pages (or a two-part layout for one form). If detection fails, no image is produced rather than a guessed box.

## Known gap: two comparators

The experiment package has its own scorer for confidence runs run through the standalone pipeline. It is shorter: exact, then canonical (Unicode normalisation, date to `YYYY-MM-DD` with four-digit years, name and middle-dot rules taken from the evaluation policy), then LOW. It has no normalised tier, no kana folding and no time-of-day rules. The same two comparators, applied to synthetic pairs on 2026-11-27:

| Pair (synthetic) | Service | Experiment scorer |
|---|---|---|
| `2026/01/15` and `2026-01-15` | HIGH canonical | HIGH canonical |
| `ABC Clinic` and `abc clinic` | HIGH normalized | LOW |
| `A B` and `AB` (any field) | HIGH normalized | LOW unless the field is a listed name field |
| Hiragana and katakana of one reading, kana field | HIGH canonical | LOW |
| `10` and `100` | LOW | LOW |

The project reporting note says that exact, canonical and normalised matches all count as agreement. The service code does this; the experiment scorer and the ground-truth comparison in the evaluation policy count only exact and canonical, and keep the normalised match as a separate diagnostic. Until the two are reconciled, state which comparator produced the labels (the deployed service, or the standalone experiment scorer) whenever you compare confidence numbers across runs, and do not compare labels from one against labels from the other.

## Key takeaways

1. HIGH comes from three equality tests in order (exact, canonical, normalised); fuzzy and "none" both mean LOW.
2. Fuzzy is a diagnostic that labels near misses; it never promotes a value to HIGH.
3. Null and empty are the same reading; both empty is HIGH; one empty and one filled is LOW; there is no special rule for checkboxes or lists.
4. A second lane replaces the comparison for its own fields only, leaving the rest of the form unchanged.
5. The service comparator and the experiment scorer are not identical. Record which one made the labels before comparing numbers.

---

Related: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[4. The Four Outcomes and the Metrics That Describe Them]] | [[6. What Drives LOW: A Root-Cause Taxonomy]] | [[Appendix D: Metric Dictionary]]

Navigation: Previous: [[2. Core Idea: Confidence Is a Routing Signal, Not a Guarantee]] | [[Home]] | Next: [[4. The Four Outcomes and the Metrics That Describe Them]]
