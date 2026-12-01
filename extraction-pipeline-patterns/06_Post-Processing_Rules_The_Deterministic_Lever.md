# 6. Post-Processing Rules: The Deterministic Lever

Navigation: Previous: [[5. Prompts and Hints: What Works and What Does Not]] | [[Home]] | Next: [[7. The Escalation Loop: Seeing What the Model Sees]]

---

**Time:** 8 minutes (5 minutes in the core path if you choose this page).
**Say this:** "A rule is the only lever with no variance. The same input gives the same output every time, on every document, in every run. It cannot see the image, so it cannot repair a misread. It can fix a format, a constant, an exclusive layout or a missing default. If the right answer can be computed from what the model already returned, compute it. Do not ask the model to obey."

## What the rule engine is

Every bundled profile carries an ordered list `postprocess_rules`. Each entry has three parts: `type`, `fields` and `params`. The engine (`postprocess_engine.py`) runs the list top to bottom and returns a new dictionary; the input is not changed. The behaviours below are read from the code, not from the notes.

| Behaviour | What the code does |
|---|---|
| Order is semantics | Rules run strictly in list order. A later rule sees the values that an earlier rule produced. |
| `fields` | A list of field names. If it is null, the rule targets every key that is present. |
| No new keys (mostly) | A rule only touches keys that already exist in the result. Two types write a key on purpose: the era date rule writes its target date field, and the objectives rule writes its output field. |
| Unknown type | A rule `type` that is not registered raises an error at run time. A typo is loud, not skipped. |
| Registered types | 23 at the time of writing. Re-count in the registry (`_RULE_HANDLERS`) before you quote it. |
| Used by bundled profiles | 21 of the 23 appear in at least one bundled profile today. `pin_by_pattern` and `set_constant` appear in none. |

A rule is config (a JSON entry, reverted by a push). A new rule type is code: a function plus one line in the registry, then a build and a deployment (page 3).

## Where the rules run

Each reader applies the rules of its own bundle, to its own raw values.

```mermaid
flowchart LR
  A["Lane A raw fields"] --> RA["Lane A bundle rules"]
  B["Lane B raw fields"] --> RB["Lane B bundle rules"]
  RA --> M["Merge: Lane B replaces Lane A for override fields"]
  RB --> M
  M --> OUT["Fields to consumer"]
  VA["Validator re-read, primary lane"] --> RVA["Same bundle rules"]
  VB["Validator re-read, secondary lane"] --> RVB["Secondary bundle rules"]
  RVA --> CMP["Compare with the extracted value"]
  RVB --> CMP
```

Three consequences:
1. A rule that exists only in Lane A's profile does nothing for a value that Lane B produced. If Lane B owns a name field and Lane A's profile joins name parts with an ideographic space, Lane B's profile needs its own rule or the values arrive in a different format.
2. The validator runs the bundle's rules too, so the primary reading and the validator reading are put in the same format before they are compared. Before the validator ran them, a format difference alone could make a field LOW (Case K, a defect that touched every form).
3. Rules run before the merge. A rule on a Lane A field cannot see the Lane B value that will replace it later.

## The rule families

The catalogue in [[Appendix D: Post-Processing Rule Catalogue]] lists every type with its parameters, an invented example and its trap. This table groups the real registry by purpose. The examples are invented.

| Family | Real rule types | Typical use | Invented example |
|---|---|---|---|
| Whitespace and spacing | `strip_whitespace`, `normalize_whitespace`, `ideographic_spacing`, `strip_cjk_inner_spaces`, `strip_trailing_cjk_note` | Stray spaces, spaces the model inserted between characters, a trailing annotation | "ab  cd " becomes "ab cd" |
| Characters and width | `char_map`, `unicode_normalize` | Full-width versus half-width brackets, one separator character replaced by another, NFKC folding | Full-width brackets around "x" become half-width brackets |
| Lookups | `value_map`, `slash_split_value_map`, `null_if_in`, `code_normalize` | Map free wording to a canonical label, drop "N/A" strings, compact an ID | "yes" becomes "Y" |
| Patterns | `regex_replace`, `pin_by_pattern` | Reorder or strip with a regular expression; pin a fixed title that has a few variants | "12 / 3 / 2025" becomes "12/3/2025" |
| Dates | `era_date_convert`, `pad_slash_date`, `confusable_date_normalize` | Convert era text to an ISO date; zero-pad a slash date; repair look-alike digits in a day-first date | "2025/2/7" becomes "2025-02-07" |
| Cross-field | `conditional_null`, `presence_to_label`, `policy_backdating`, `fna_objectives` | Null a field because another field says it cannot apply; turn a mark into a label; derive a value from tick boxes | Null the old-layout fields when a field that exists only on the new layout is present |
| Defaults and constants | `default_if_empty`, `set_constant` | The consumer must never get null; a field that always holds one literal | Empty tick box becomes "No" |
| ID repair | `hk_id_normalize` | Repair look-alike letters in an ID value only if the repaired value matches the ID pattern | "O" read inside a number part becomes "0" |

Two notes on the table:
- Four types (`confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives`) are specific to one product line. They are rules because the logic is deterministic, not because they are general.
- The most used types in the bundled profiles are the plain ones: `value_map`, `regex_replace` and `char_map`. The exotic rules are rare.

## Rule or hint: how to choose

| Question | If yes |
|---|---|
| Can the right output be computed from the model's own output or from another field? | Rule |
| Is it a format, a width, a separator, a constant or an exclusive layout? | Rule |
| Does the model need to see something it does not see now? | Not a rule: crop, DPI, second lane or model (page 4) |
| Is the value wrong in its characters, not in its form? | Not a rule: a rule cannot make a wrong character right |
| Does the consumer require a non-null value by business agreement? | Default rule, with the owner's decision recorded |

A hint is a request, and the model follows it some of the time. A rule is a function. That is why page 5 says that "leave empty if" does not work and a rule does.

## Case X: format by rule, not by prompt

A treatment-status form came back from the model with full-width brackets where the consumer expected half-width ones, and the opposite in a few other fields. The model also converted an ideographic space to a plain space even when the prompt said to keep it. The prompt had explicit instructions and the model still normalised the characters. A `char_map` entry per field list fixed all of them, with no variance and no effect on any other field. The same experience repeated on later forms: when the model keeps normalising a character, map it back in a rule instead of arguing with the model.

## Case AI: exclusivity computed from another field

The same form exists in two layouts with mutually exclusive field sets. The prompt said to leave the other layout's fields empty. It had no effect: the model filled whatever it could read, and almost every document had both sets filled. A `conditional_null` rule used the presence of one field that exists only on the new layout (a telephone number) as the layout signal, and nulled the old-layout fields when it was present. Exact accuracy on the form rose from 83.0 to 86.4 percent in that experiment. Lesson: the signal was already in the output. A rule that reads it needs no extra model call and no hint.

## Case M: a default that the consumer required

A tick-box field was null whenever the only box was unticked. The consumer needed the field never to be null, with "empty" meaning the other choice. A prompt or schema change would have moved every field of the call and would still have needed a null default. The change was a generic `default_if_empty` rule: it replaces null or a whitespace-only string with a literal and leaves every non-empty value alone. The choice was reasoned rather than run as an A/B: on the 44-document set the rule was expected to take the correct cells from 6 to 44 of 44 with no document worse. Three real DEV jobs confirmed the behaviour after deployment. Because the rule type did not exist, this was code plus config (page 3), with the usual deployment order.

## Traps

| Trap | What happens | Case |
|---|---|---|
| A pin copied from ground truth | A `pin_by_pattern` rule wrote the canonical title from a ground truth that had a typo on every row. The validator read the image and returned the right title, so every document was LOW: the rule created the LOW it was meant to prevent. That was before the validator applied the bundle rules; today the validator would run the same pin, both readers would agree on the wrong title, and the cell would be HIGH and wrong. Removing the pin fixed it. | Case A |
| Rules only help the lane that owns them | A rule in Lane A's profile does not fix Lane B's value, and the validator needs the same rule to agree with the primary | Case K |
| A default creates false positives | `default_if_empty` fills blanks. If the ground truth keeps those cells blank, every filled blank counts as a wrong value. Use it only when the business says so | Case M |
| Era conversion cannot repair a lost marker | The rule converts era text the model read verbatim. If the raw year lost its era marker (a handwritten letter read as a digit), the rule cannot parse it and the model's own value stays | Case L |
| Era rule accepts any day from 1 to 31 | The parser checks day against 1 to 31 only, so a day that does not exist in that month passes | read from the code |
| Order matters | `conditional_null` reads the current value of its trigger field. If a `char_map` or `value_map` runs after it, the trigger saw the old value | read from the code |
| `regex_replace` touches every target string | A broad pattern changes fields you did not think about, because `fields` null means every key | read from the code |
| Numbers from the database | Config values loaded from the database arrive as decimals; the era rule casts the base years to integers where it uses them, and the same care is needed in any new rule | read from the code |
| A model swap creates new format regressions | After a primary model swap, a separator character appeared in list fields; a per-field `char_map` removed it | Case T |
| Format-only rules move HIGH and LOW little | In one validator study, format-only differences explained only a small share of the disagreements between primary and validator. A rule fixes the format; it does not make the model agree | one study |

## What a rule costs and what to check

A rule costs nothing at run time and adds no model call. Its risk is silent over-reach. For every new rule:
1. Say which fields it targets and in which lanes and validators it must exist.
2. Run the whole set, not the reported document, and list every cell that changed. A good rule changes only the cells you expected.
3. Check blank documents: did a rule start filling or nulling cells that the ground truth keeps the other way?
4. Check that no value in the rule's parameters was copied from a ground truth you have not confirmed.
5. For a derivation across fields (for example "earliest of two dates"), design a generic rule type with a per-form switch, default off, instead of a form-specific hack.

## Key takeaways

1. A rule is deterministic and cheap, and it cannot see the image: it fixes form, constants, exclusivity and defaults, never a misread character.
2. Rules run in list order, and each lane and each validator runs the rules of its own bundle before the merge.
3. If the right answer can be computed from the output, write the rule; do not prompt for it.
4. A rule can create the problem it measures: a pin copied from ground truth made every document LOW.
5. Check the whole set and the blank documents after every rule, and re-count types and usage in the registry before quoting them.

---

Related: [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix D: Post-Processing Rule Catalogue]]

Navigation: Previous: [[5. Prompts and Hints: What Works and What Does Not]] | [[Home]] | Next: [[7. The Escalation Loop: Seeing What the Model Sees]]
